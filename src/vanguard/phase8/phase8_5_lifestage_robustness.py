"""Phase 8.5: fine-grained life-stage evaluation of the frozen Phase 7 champion.

The execution order is deliberate: all causal test predictions and frozen conformal
bounds are written and hashed before the official test RUL file is opened.
No model fitting, calibration fitting, or tuning is performed here.
"""
from __future__ import annotations

import hashlib
import json
import logging
from pathlib import Path
from typing import Callable

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

from vanguard.config import PROJECT_ROOT, RAW_CMAPSS_DIR, ID_COLUMN, CYCLE_COLUMN
from vanguard.data.loader import load_cmapss_file, load_rul_reference
from vanguard.models.phase7_evaluation import build_f2_predictor_list, compute_nasa_score
from vanguard.phase8.phase8_2_prediction_intervals import ConformalCalibrator, compute_winkler_score
from vanguard.preprocessing.feature_engineering import engineer_temporal_features

LOGGER = logging.getLogger("VANGUARD.Phase8.5")
CHAMPION_REL = Path("models/phase7/final_xgboost_pipeline.joblib")
CALIBRATOR_REL = Path("models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib")
CHAMPION_SHA256 = "9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce"
CALIBRATOR_SHA256 = "d9ed1aa5e07209da642cf1e626dc11a30cf51411f9c0d1dfc4c562b5b98b7709"
EXPECTED_RAW = {
    "data/raw/CMAPSS/train_FD001.txt": None,
    "data/raw/CMAPSS/test_FD001.txt": None,
    "data/raw/CMAPSS/RUL_FD001.txt": None,
}
BOOTSTRAP_ITERATIONS = 2000
BOOTSTRAP_SEEDS = tuple(range(42001, 42011))
MASTER_SEED = 42
STAGES = (
    ("Stage 1: Terminal Imminent", 0.0, 10.0),
    ("Stage 2: Late Critical", 11.0, 30.0),
    ("Stage 3: Mid-Late Advisory", 31.0, 50.0),
    ("Stage 4: Mid-Life Operational", 51.0, 100.0),
    ("Stage 5: Early-Life Healthy", 100.0, np.inf),
)
EXPECTED_TERMINAL_COUNTS = (7, 18, 8, 34, 33)
EXPECTED_TRAJECTORY_COUNTS = (17, 315, 554, 2308, 9902)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def file_fingerprint(path: Path) -> dict[str, object]:
    stat = path.stat()
    return {"path": str(path), "size_bytes": stat.st_size, "sha256": sha256(path)}


def assign_life_stage(rul: np.ndarray | pd.Series) -> np.ndarray:
    values = np.asarray(rul, dtype=float).ravel()
    if not np.isfinite(values).all() or (values < 0).any():
        raise ValueError("RUL values must be finite and non-negative")
    return np.select(
        [values <= 10, (values >= 11) & (values <= 30),
         (values >= 31) & (values <= 50), (values >= 51) & (values <= 100), values > 100],
        [STAGES[0][0], STAGES[1][0], STAGES[2][0], STAGES[3][0], STAGES[4][0]],
        default="UNASSIGNED",
    )


def _metric_values(y: np.ndarray, pred: np.ndarray, lo90: np.ndarray, hi90: np.ndarray,
                   lo95: np.ndarray, hi95: np.ndarray) -> dict[str, float]:
    err = pred - y
    abs_err = np.abs(err)
    penalties = np.where(err < 0, np.exp(-err / 13.0) - 1.0, np.exp(err / 10.0) - 1.0)
    return {
        "n": int(len(y)),
        "mae": float(np.mean(abs_err)),
        "rmse": float(np.sqrt(np.mean(err ** 2))),
        "medae": float(np.median(abs_err)),
        "bias": float(np.mean(err)),
        "nasa_penalty_sum": float(np.sum(penalties)),
        "coverage_90_pct": float(np.mean((y >= lo90) & (y <= hi90)) * 100),
        "mean_width_90": float(np.mean(hi90 - lo90)),
        "winkler_90": float(np.mean(compute_winkler_score(lo90, hi90, y, 0.10))),
        "coverage_95_pct": float(np.mean((y >= lo95) & (y <= hi95)) * 100),
        "mean_width_95": float(np.mean(hi95 - lo95)),
        "winkler_95": float(np.mean(compute_winkler_score(lo95, hi95, y, 0.05))),
    }


def _bootstrap_ci(values: np.ndarray, metric: Callable[[np.ndarray], float], *,
                  iterations: int = BOOTSTRAP_ITERATIONS) -> tuple[float, float]:
    """Percentile CI over engine clusters; `values` contains one row per engine."""
    n = len(values)
    if n < 2:
        return float("nan"), float("nan")
    # Deterministic use of the preregistered ten-seed schedule across B replicates.
    per_seed = int(np.ceil(iterations / len(BOOTSTRAP_SEEDS)))
    draws: list[float] = []
    for seed in BOOTSTRAP_SEEDS:
        rng = np.random.default_rng(seed)
        for _ in range(per_seed):
            idx = rng.integers(0, n, size=n)
            draws.append(float(metric(values[idx])))
            if len(draws) == iterations:
                break
        if len(draws) == iterations:
            break
    finite = np.asarray(draws, dtype=float)
    finite = finite[np.isfinite(finite)]
    if not len(finite):
        return float("nan"), float("nan")
    return float(np.quantile(finite, 0.025)), float(np.quantile(finite, 0.975))


def _terminal_metrics_with_ci(frame: pd.DataFrame) -> dict[str, object]:
    y = frame.actual_rul.to_numpy(float)
    p = frame.predicted_rul.to_numpy(float)
    result = _metric_values(y, p, frame.lower_90.to_numpy(float), frame.upper_90.to_numpy(float),
                            frame.lower_95.to_numpy(float), frame.upper_95.to_numpy(float))
    for metric, fn in {
        "mae": lambda a: np.mean(np.abs(a[:, 1] - a[:, 0])),
        "rmse": lambda a: np.sqrt(np.mean((a[:, 1] - a[:, 0]) ** 2)),
        "medae": lambda a: np.median(np.abs(a[:, 1] - a[:, 0])),
    }.items():
        arr = np.column_stack([y, p])
        low, high = _bootstrap_ci(arr, fn)
        result[f"{metric}_ci95_low"] = low
        result[f"{metric}_ci95_high"] = high
    return result


def _trajectory_cluster_bootstrap(frame: pd.DataFrame, metric: str, stage: str) -> tuple[float, float]:
    """Resample complete engine clusters, retaining all selected stage cycles."""
    grouped = [
        (group.predicted_rul.to_numpy(float) - group.actual_rul.to_numpy(float))
        for _, group in frame.groupby(ID_COLUMN, sort=False)
    ]
    n_engines = len(grouped)
    if n_engines < 2:
        return float("nan"), float("nan")
    per_seed = int(np.ceil(BOOTSTRAP_ITERATIONS / len(BOOTSTRAP_SEEDS)))
    draws: list[float] = []
    for seed in BOOTSTRAP_SEEDS:
        rng = np.random.default_rng(seed)
        for _ in range(per_seed):
            sampled = rng.integers(0, n_engines, size=n_engines)
            chunks = [grouped[idx] for idx in sampled]
            errors = np.concatenate(chunks)
            if metric == "mae":
                value = np.mean(np.abs(errors))
            elif metric == "rmse":
                value = np.sqrt(np.mean(errors ** 2))
            else:
                value = np.median(np.abs(errors))
            draws.append(float(value))
            if len(draws) == BOOTSTRAP_ITERATIONS:
                break
        if len(draws) == BOOTSTRAP_ITERATIONS:
            break
    return float(np.quantile(draws, .025)), float(np.quantile(draws, .975))



def _jonckheere_terpstra_permutation(groups: list[np.ndarray], *, n_permutations: int = 10000) -> dict[str, float]:
    """One-sided permutation Jonckheere-Terpstra test for increasing stage values.

    Stage order is terminal (1) to early-life (5); the preregistered pattern
    expects error magnitude to increase with stage rank. Ties receive half weight.
    The permutation keeps each observed stage size fixed.
    """
    clean = [np.asarray(g, dtype=float).ravel() for g in groups if len(g)]
    if len(clean) < 2:
        return {"statistic": float("nan"), "pvalue": float("nan"), "permutations": 0}

    def statistic(parts: list[np.ndarray]) -> float:
        total = 0.0
        for i in range(len(parts) - 1):
            for j in range(i + 1, len(parts)):
                a, b = parts[i], parts[j]
                diff = b[:, None] - a[None, :]
                total += float(np.sum(diff > 0) + 0.5 * np.sum(diff == 0))
        return total

    observed = statistic(clean)
    pooled = np.concatenate(clean)
    sizes = [len(g) for g in clean]
    exceed = 0
    # Use the first preregistered seed for the permutation test; bootstrap seeds
    # remain assigned to the confidence-interval procedure.
    rng = np.random.default_rng(BOOTSTRAP_SEEDS[0])
    for _ in range(n_permutations):
        shuffled = rng.permutation(pooled)
        cursor = 0
        permuted = []
        for size in sizes:
            permuted.append(shuffled[cursor:cursor + size])
            cursor += size
        if statistic(permuted) >= observed:
            exceed += 1
    pvalue = (exceed + 1) / (n_permutations + 1)
    return {"statistic": observed, "pvalue": float(pvalue), "permutations": n_permutations}


def _verify_validation_manifest(root: Path) -> list[int]:
    expected = [1, 5, 11, 13, 19, 23, 31, 32, 34, 40, 45, 46, 54, 71, 74, 77, 78, 81, 84, 91]
    split_report = root / "data/processed/split_report.md"
    protocol = root / "reports/phase8/phase8_0_dataset_and_validation_strategy.md"
    for path in (split_report, protocol):
        if not path.exists():
            raise FileNotFoundError(f"Required partition provenance missing: {path}")
        content = path.read_text(encoding="utf-8")
        if not all(str(unit) in content for unit in expected):
            raise RuntimeError(f"Validation IDs not fully corroborated by {path}")
    return expected


def run_phase8_5(*, project_root: Path | str = PROJECT_ROOT) -> dict[str, object]:
    """Run Phase 8.5. This is an explicit execution entry point; importing is side-effect free."""
    root = Path(project_root).resolve()
    raw_dir = root / "data/raw/CMAPSS"
    results_dir = root / "results/phase8"
    figures_dir = root / "reports/figures/phase8"
    results_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    champion_path = root / CHAMPION_REL
    calibrator_path = root / CALIBRATOR_REL
    test_path = raw_dir / "test_FD001.txt"
    rul_path = raw_dir / "RUL_FD001.txt"
    train_path = raw_dir / "train_FD001.txt"
    protected_paths = [champion_path, calibrator_path, train_path, test_path, rul_path]
    before = {str(p.relative_to(root)): file_fingerprint(p) for p in protected_paths}
    if before[str(CHAMPION_REL)]["sha256"] != CHAMPION_SHA256:
        raise RuntimeError("Frozen Phase 7 champion SHA-256 mismatch")
    if before[str(CALIBRATOR_REL)]["sha256"] != CALIBRATOR_SHA256:
        raise RuntimeError("Frozen Phase 8.2 calibrator SHA-256 mismatch")
    validation_ids = _verify_validation_manifest(root)

    # Load only telemetry. No RUL reference is opened before prediction sealing.
    test_raw = load_cmapss_file(test_path)
    if len(test_raw) != 13096 or test_raw[ID_COLUMN].nunique() != 100:
        raise RuntimeError("Official test telemetry support mismatch")
    temporal = engineer_temporal_features(test_raw)
    predictors = build_f2_predictor_list()
    x = temporal.loc[:, predictors]
    model = joblib.load(champion_path)
    calibrator = ConformalCalibrator.load(calibrator_path)
    pred = np.asarray(model.predict(x), dtype=float).ravel()
    if len(pred) != len(temporal) or not np.isfinite(pred).all():
        raise RuntimeError("Sequential predictions are incomplete or non-finite")
    lo90, hi90 = calibrator.predict_normalized_conformal(pred, 0.90)
    lo95, hi95 = calibrator.predict_normalized_conformal(pred, 0.95)
    sealed = temporal[[ID_COLUMN, CYCLE_COLUMN]].copy()
    sealed["predicted_rul"] = pred
    sealed["lower_90"], sealed["upper_90"] = lo90, hi90
    sealed["lower_95"], sealed["upper_95"] = lo95, hi95
    prediction_path = results_dir / "phase8_5_sealed_test_predictions.csv"
    if prediction_path.exists():
        raise FileExistsError(f"Refusing to overwrite existing prediction artifact: {prediction_path}")
    sealed.to_csv(prediction_path, index=False, float_format="%.12g")
    prediction_sha = sha256(prediction_path)

    # Only after sealed predictions are durable do we open official test labels.
    rul_ref = load_rul_reference(rul_path).to_numpy(dtype=float)
    terminal = sealed.sort_values([ID_COLUMN, CYCLE_COLUMN]).groupby(ID_COLUMN, as_index=False).tail(1).copy()
    terminal = terminal.sort_values(ID_COLUMN).reset_index(drop=True)
    terminal["actual_rul"] = rul_ref
    terminal["life_stage"] = assign_life_stage(terminal.actual_rul)
    terminal["prediction_error"] = terminal.predicted_rul - terminal.actual_rul
    if len(terminal) != 100:
        raise RuntimeError("Terminal snapshot count is not exactly 100")

    # Reconstruct cycle-level RUL only after predictions are sealed.
    max_cycles = test_raw.groupby(ID_COLUMN)[CYCLE_COLUMN].max().to_dict()
    engine_rul = {int(eid): float(rul_ref[int(eid) - 1]) for eid in sorted(max_cycles)}
    trajectory = sealed.copy()
    trajectory["actual_rul"] = [max_cycles[int(eid)] + engine_rul[int(eid)] - float(cycle)
                                for eid, cycle in zip(trajectory[ID_COLUMN], trajectory[CYCLE_COLUMN])]
    trajectory["life_stage"] = assign_life_stage(trajectory.actual_rul)
    trajectory["prediction_error"] = trajectory.predicted_rul - trajectory.actual_rul

    rows: list[dict[str, object]] = []
    for stage, _, _ in STAGES:
        subset = terminal.loc[terminal.life_stage == stage]
        m = _terminal_metrics_with_ci(subset)
        rows.append({"population": "official_test_terminal_snapshots", "life_stage": stage, **m})
    terminal_df = pd.DataFrame(rows)
    penalty_total = terminal_df.nasa_penalty_sum.sum()
    terminal_df["fleet_nasa_penalty_share_pct"] = np.where(
        penalty_total > 0, terminal_df.nasa_penalty_sum / penalty_total * 100, 0.0)

    seq_rows: list[dict[str, object]] = []
    for stage, _, _ in STAGES:
        subset = trajectory.loc[trajectory.life_stage == stage]
        m = _metric_values(subset.actual_rul.to_numpy(float), subset.predicted_rul.to_numpy(float),
                           subset.lower_90.to_numpy(float), subset.upper_90.to_numpy(float),
                           subset.lower_95.to_numpy(float), subset.upper_95.to_numpy(float))
        for metric in ("mae", "rmse", "medae"):
            low, high = _trajectory_cluster_bootstrap(subset, metric, stage)
            m[f"{metric}_ci95_low"] = low
            m[f"{metric}_ci95_high"] = high
        seq_rows.append({"population": "official_test_sequential_cycles", "life_stage": stage, **m})
    seq_df = pd.DataFrame(seq_rows)

    # Confirmatory criteria are assessed only on terminal engine snapshots.
    medae = terminal_df.set_index("life_stage").medae.to_dict()
    s2, s3, s4, s5 = [medae[STAGES[i][0]] for i in (1, 2, 3, 4)]
    crit_851 = bool(s2 <= s3 < s4 < s5)
    crit_852 = bool(medae[STAGES[0][0]] <= 3.50)
    counts = tuple(int((terminal.life_stage == stage).sum()) for stage, _, _ in STAGES)
    crit_853 = bool(sum(counts) == 100 and counts == EXPECTED_TERMINAL_COUNTS)
    mae_order = [float(terminal_df.loc[terminal_df.life_stage == stage, "mae"].iloc[0]) for stage, _, _ in STAGES]
    medae_order = [float(terminal_df.loc[terminal_df.life_stage == stage, "medae"].iloc[0]) for stage, _, _ in STAGES]
    h5_mae_progression = bool(mae_order[0] <= mae_order[1] <= mae_order[2] < mae_order[3] < mae_order[4])
    spearman = spearmanr(np.arange(1, 6), medae_order)
    jt = _jonckheere_terpstra_permutation([terminal.loc[terminal.life_stage == stage, "prediction_error"].abs().to_numpy(float) for stage, _, _ in STAGES])
    stage1_width = float(terminal_df.loc[terminal_df.life_stage == STAGES[0][0], "mean_width_90"].iloc[0])
    stage5_width = float(terminal_df.loc[terminal_df.life_stage == STAGES[4][0], "mean_width_90"].iloc[0])
    late_life = terminal.loc[terminal.actual_rul <= 50]
    late_life_mae = float(np.mean(np.abs(late_life.prediction_error)))
    late_life_rmse = float(np.sqrt(np.mean(late_life.prediction_error ** 2)))

    # Per-engine first differences, jitter and life-stage boundary diagnostics.
    stability_rows = []
    for eid, group in trajectory.sort_values(CYCLE_COLUMN).groupby(ID_COLUMN):
        diff = group.predicted_rul.diff().dropna().to_numpy(float)
        actual_diff = group.actual_rul.diff().dropna().to_numpy(float)
        stability_rows.append({
            ID_COLUMN: int(eid), "cycle_count": int(len(group)),
            "mean_predicted_delta": float(np.mean(diff)) if len(diff) else np.nan,
            "std_predicted_delta": float(np.std(diff, ddof=1)) if len(diff) > 1 else np.nan,
            "mean_delta_error_from_minus_one": float(np.mean(diff + 1.0)) if len(diff) else np.nan,
            "max_abs_prediction_jump": float(np.max(np.abs(diff))) if len(diff) else np.nan,
            "jumps_over_30_count": int(np.sum(np.abs(diff) > 30.0)),
            "actual_rul_delta_deviation_count": int(np.sum(np.abs(actual_diff + 1.0) > 1e-9)),
        })
    stability_df = pd.DataFrame(stability_rows)

    metrics_path = results_dir / "phase8_5_lifestage_metrics.csv"
    trajectory_path = results_dir / "phase8_5_trajectory_stability.csv"
    verification_path = results_dir / "phase8_5_verification.json"
    report_path = root / "reports/phase8/phase8_5_lifestage_robustness_report.md"
    for path in (metrics_path, trajectory_path, verification_path, report_path):
        if path.exists():
            raise FileExistsError(f"Refusing to overwrite existing Phase 8.5 artifact: {path}")
    pd.concat([terminal_df, seq_df], ignore_index=True).to_csv(metrics_path, index=False)
    stability_df.to_csv(trajectory_path, index=False)

    # Diagnostic plots.
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.boxplot([terminal.loc[terminal.life_stage == stage, "prediction_error"] for stage, _, _ in STAGES],
               labels=[f"S{i}" for i in range(1, 6)])
    ax.axhline(0, linewidth=1)
    ax.set(title="Phase 8.5 — Terminal Test Error by Life Stage", xlabel="Life stage", ylabel="Predicted RUL − Actual RUL (cycles)")
    fig.tight_layout(); fig.savefig(figures_dir / "phase8_5_lifestage_error_intervals.png", dpi=180); plt.close(fig)

    fig, ax = plt.subplots(figsize=(12, 6))
    for eid in (1, 18, 23, 37, 57):
        g = trajectory.loc[trajectory[ID_COLUMN] == eid]
        if not g.empty:
            ax.plot(g[CYCLE_COLUMN], g.predicted_rul, label=f"Engine {eid}")
    ax.set(title="Phase 8.5 — Sequential Test Predictions (Selected Engines)", xlabel="Operating cycle", ylabel="Predicted RUL (cycles)")
    ax.legend(); fig.tight_layout(); fig.savefig(figures_dir / "phase8_5_sequential_trajectories.png", dpi=180); plt.close(fig)

    after = {str(p.relative_to(root)): file_fingerprint(p) for p in protected_paths}
    integrity = all(before[k]["sha256"] == after[k]["sha256"] and before[k]["size_bytes"] == after[k]["size_bytes"] for k in before)
    verification = {
        "phase": "8.5", "status": "EXECUTED", "master_seed": MASTER_SEED,
        "bootstrap_iterations": BOOTSTRAP_ITERATIONS, "bootstrap_seed_schedule": list(BOOTSTRAP_SEEDS),
        "validation_engine_ids_verified": validation_ids,
        "champion_training_population_note": "Final champion trained on all 100 train engines; validation cohort is not independent for this champion.",
        "prediction_sealed_before_test_labels": True,
        "sealed_prediction_artifact": str(prediction_path.relative_to(root)),
        "sealed_prediction_sha256": prediction_sha,
        "terminal_count": int(len(terminal)), "trajectory_count": int(len(trajectory)),
        "terminal_stage_counts": list(counts),
        "trajectory_stage_counts": [int((trajectory.life_stage == stage).sum()) for stage, _, _ in STAGES],
        "criteria": {"CRIT-8.5.1": crit_851, "CRIT-8.5.2": crit_852, "CRIT-8.5.3": crit_853,
                     "RQ5_H5_MAE_progression": h5_mae_progression,
                     "EXT-8.5.2_stage1_width_less_than_stage5": bool(stage1_width < stage5_width)},
        "phase7_late_life_reference": {"population": "official test terminal snapshots with actual RUL <= 50",
                                       "mae": late_life_mae, "rmse": late_life_rmse,
                                       "reference_mae": 6.8896, "reference_rmse": 10.7196},
        "spearman_stage_medae_rho": float(spearman.statistic),
        "spearman_stage_medae_pvalue": float(spearman.pvalue),
        "jonckheere_terpstra_abs_error_increasing": jt,
        "mae_by_stage": dict(zip([s[0] for s in STAGES], mae_order)),
        "protected_artifact_integrity_passed": integrity,
        "protected_files_before": before, "protected_files_after": after,
        "phase8_4_validation_discrepancy": "Not corrected or overwritten in Phase 8.5; historical Phase 8.4 validation claims remain qualified.",
    }
    verification_path.write_text(json.dumps(verification, indent=2), encoding="utf-8")
    report_lines = [
        "# VANGUARD Phase 8.5 — Fine-Grained Engine Life-Stage Robustness Report",
        "",
        "**Dataset:** NASA C-MAPSS FD001  ",
        "**Model:** Frozen Phase 7 XGBoost champion  ",
        "**Status:** Executed; see machine-readable verification record",
        "",
        "## Executive result",
        "",
        f"- CRIT-8.5.1 terminal MedAE progression: **{'PASS' if crit_851 else 'FAIL'}**",
        f"- CRIT-8.5.2 terminal MedAE <= 3.50 cycles: **{'PASS' if crit_852 else 'FAIL'}**",
        f"- CRIT-8.5.3 exact 100-engine cohort support: **{'PASS' if crit_853 else 'FAIL'}**",
        f"- RQ5-H5 MAE progression: **{'PASS' if h5_mae_progression else 'FAIL'}**",
        "",
        "## Terminal test snapshot metrics",
        "",
        terminal_df.to_markdown(index=False),
        "",
        "## Sequential test trajectory metrics",
        "",
        seq_df.to_markdown(index=False),
        "",
        "## Trajectory stability",
        "",
        stability_df.describe(include='all').to_markdown(),
        "",
        "## Statistical trend diagnostics",
        "",
        f"- Spearman rho (stage rank vs MedAE): {float(spearman.statistic):.8g}; p={float(spearman.pvalue):.8g}",
        f"- Jonckheere-Terpstra permutation statistic: {jt['statistic']:.8g}; one-sided p={jt['pvalue']:.8g}; permutations={jt['permutations']}",
        "",
        "## Data isolation and limitations",
        "",
        "All official test predictions and frozen normalized-conformal bounds were written to the sealed prediction CSV before the official RUL reference was loaded. The champion was trained on all 100 development engines; therefore the Phase 2 validation trajectories are not independent champion validation evidence and are excluded from confirmatory results.",
        "",
        "The Phase 8.4 validation-population discrepancy was not altered by this phase. Its historical validation sensor-ranking evidence remains qualified as documented in the methodological reconciliation addendum.",
        "",
        "## Integrity",
        "",
        f"Protected model and raw-data integrity after execution: **{'PASS' if integrity else 'FAIL'}**",
        f"Sealed prediction SHA-256: `{prediction_sha}`",
        f"See `{verification_path.relative_to(root)}` for complete hashes, cohort counts, and gate values.",
    ]
    report_path.write_text("\n".join(report_lines) + "\n", encoding="utf-8")
    if not integrity:
        raise RuntimeError("Protected model/raw-data integrity check failed after Phase 8.5 execution")
    return verification


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    print(json.dumps(run_phase8_5(), indent=2))
