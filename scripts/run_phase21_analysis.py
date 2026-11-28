"""Generate Phase 2.1 split, sensor, correlation, and outlier evidence."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from vanguard.analysis.correlations import (
    DEFAULT_SENSOR_PAIRS,
    assign_rul_stages,
    pooled_stage_correlations,
    pooled_stage_sensor_correlations,
    sensor_pair_correlations,
)
from vanguard.analysis.outliers import investigate_iqr_outliers
from vanguard.config import FIGURES_DIR, FEATURE_COLUMNS, RAW_CMAPSS_DIR, REPORTS_DIR, SENSOR_COLUMNS
from vanguard.data.loader import load_cmapss_file
from vanguard.preprocessing.features import ConstantFeatureFilter
from vanguard.preprocessing.rul import add_training_rul
from vanguard.preprocessing.scaling import FrameScaler
from vanguard.preprocessing.splitting import repeated_engine_splits, split_by_engine


def _write_json(path: Path, payload: object) -> None:
    path.write_text(json.dumps(payload, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def _plot_correlations(training: pd.DataFrame, engine_corr: pd.DataFrame, stage_corr: pd.DataFrame) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")
    order = ["early", "intermediate", "late"]
    fig, axes = plt.subplots(2, 2, figsize=(14, 10), constrained_layout=True)
    engine_corr = engine_corr.copy()
    stage_corr = stage_corr.copy()
    engine_corr["sensor_pair"] = engine_corr.sensor_1 + " / " + engine_corr.sensor_2
    stage_corr["sensor_pair"] = stage_corr.sensor_1 + " / " + stage_corr.sensor_2
    sns.boxplot(data=engine_corr, x="sensor_pair", y="pearson_r", ax=axes[0, 0])
    axes[0, 0].set_title("Whole-trajectory Pearson r by engine")
    axes[0, 0].set_xlabel("Sensor pair")
    axes[0, 0].tick_params(axis="x", rotation=25)
    sns.boxplot(
        data=stage_corr, x="sensor_pair", y="pearson_r", hue="degradation_stage",
        hue_order=order, ax=axes[0, 1],
    )
    axes[0, 1].set_title("Within-engine correlations by relative RUL third")
    axes[0, 1].set_xlabel("Sensor pair")
    axes[0, 1].tick_params(axis="x", rotation=25)
    staged = assign_rul_stages(training)
    sample = staged.sample(n=min(2500, len(staged)), random_state=42)
    for axis, (left, right) in zip(axes[1], DEFAULT_SENSOR_PAIRS[:2], strict=True):
        sns.scatterplot(
            data=sample, x=left, y=right, hue="degradation_stage", hue_order=order,
            alpha=0.35, s=12, linewidth=0, ax=axis,
        )
        axis.set_title(f"{left} vs {right}, stage-colored sample")
    fig.savefig(FIGURES_DIR / "phase21_sensor_correlation_distributions.png", dpi=160)
    plt.close(fig)

    matrices = pooled_stage_sensor_correlations(training)
    fig, axes = plt.subplots(1, 3, figsize=(21, 7), constrained_layout=True)
    for axis, stage in zip(axes, order, strict=True):
        sns.heatmap(matrices[stage], cmap="vlag", center=0, vmin=-1, vmax=1, ax=axis, cbar=stage == "late")
        axis.set_title(f"Pooled sensor correlation: {stage}")
    fig.savefig(FIGURES_DIR / "phase21_sensor_correlation_stage_heatmaps.png", dpi=160)
    plt.close(fig)


def _plot_outliers(training: pd.DataFrame, stage_summary: pd.DataFrame, flagged: pd.DataFrame) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")
    top_sensors = ["sensor_9", "sensor_14", "sensor_6", "sensor_8", "sensor_11"]
    stage_order = ["early", "intermediate", "late"]
    selected = stage_summary.loc[stage_summary.sensor.isin(top_sensors)]
    fig, axes = plt.subplots(1, 2, figsize=(14, 6), constrained_layout=True)
    sns.barplot(data=selected, x="sensor", y="outlier_fraction", hue="degradation_stage", hue_order=stage_order, ax=axes[0])
    axes[0].set_title("Pooled-IQR flag fraction by relative RUL stage")
    axes[0].set_ylabel("Flagged observations / stage observations")
    axes[0].tick_params(axis="x", rotation=30)
    target = flagged.loc[flagged.sensor.isin(["sensor_9", "sensor_14"])]
    if not target.empty:
        sns.scatterplot(data=target.sample(n=min(2500, len(target)), random_state=42),
                        x="time_in_cycles", y="RUL", hue="sensor", style="degradation_stage",
                        alpha=0.45, s=18, ax=axes[1])
    axes[1].set_title("Flagged sensor 9/14 observations over engine life")
    fig.savefig(FIGURES_DIR / "phase21_iqr_outliers_by_stage_and_cycle.png", dpi=160)
    plt.close(fig)

    engine = flagged.loc[flagged.sensor.isin(["sensor_9", "sensor_14"])]
    if not engine.empty:
        summary = engine.groupby(["unit_number", "sensor"], as_index=False).agg(
            flagged_rows=("time_in_cycles", "size"),
            first_cycle=("time_in_cycles", "min"),
            last_cycle=("time_in_cycles", "max"),
        )
        fig, axis = plt.subplots(figsize=(13, 5), constrained_layout=True)
        sns.boxplot(data=summary, x="sensor", y="flagged_rows", ax=axis)
        sns.stripplot(
            data=summary, x="sensor", y="flagged_rows", color="black",
            alpha=0.35, size=3, jitter=False, ax=axis,
        )
        axis.set_title("Per-engine counts of pooled-IQR flags")
        fig.savefig(FIGURES_DIR / "phase21_iqr_outlier_engine_counts.png", dpi=160)
        plt.close(fig)


def main() -> None:
    table_dir = REPORTS_DIR / "tables"
    table_dir.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    train_raw = load_cmapss_file(RAW_CMAPSS_DIR / "train_FD001.txt")
    test_raw = load_cmapss_file(RAW_CMAPSS_DIR / "test_FD001.txt")
    training = add_training_rul(train_raw)

    baseline = split_by_engine(train_raw)
    repeated = repeated_engine_splits(train_raw, n_splits=5, random_seed=42)
    split_payload = {
        "baseline": baseline.report,
        "repeated_splits": [split.report for split in repeated],
        "official_test": {
            "kept_separate": True,
            "engine_count": int(test_raw.unit_number.nunique()),
            "included_in_split_generation": False,
        },
        "repeated_split_count": len(repeated),
        "all_repeated_splits_have_zero_train_validation_engine_overlap": all(
            report["engine_overlap_count"] == 0 for report in (split.report for split in repeated)
        ),
    }
    _write_json(REPORTS_DIR / "repeated_split_report.json", split_payload)
    lines = [
        "# Repeated Engine-Level Split Comparison", "",
        f"Preserved baseline: seed {baseline.report['random_seed']}, "
        f"{baseline.report['train_engine_count']} train engines and "
        f"{baseline.report['validation_engine_count']} validation engines.",
        "The baseline remains the project preprocessing split.", "",
        "| Split | Seed | Train engines | Validation engines | Train rows | Validation rows | Overlap |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    all_splits = [("Baseline", baseline.report), *[(f"Repeat {i}", s.report) for i, s in enumerate(repeated, 1)]]
    for label, report in all_splits:
        lines.append(
            f"| {label} | {report['random_seed']} | {report['train_engine_count']} | "
            f"{report['validation_engine_count']} | {report['train_observation_count']} | "
            f"{report['validation_observation_count']} | {report['engine_overlap_count']} |"
        )
    lines += ["", "Full train and validation engine ID lists for every split are in `repeated_split_report.json`.",
              "All five repeated splits use complete engine groups; the official test data is not passed to the splitter."]
    (REPORTS_DIR / "repeated_split_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    baseline_training = add_training_rul(baseline.train)
    constant_filter = ConstantFeatureFilter(SENSOR_COLUMNS, enabled=True).fit(baseline_training)
    table_rows = []
    for sensor in SENSOR_COLUMNS:
        tr, te = training[sensor], test_raw[sensor]
        table_rows.append({
            "sensor": sensor,
            "train_unique_values": int(tr.nunique()), "train_std_ddof0": float(tr.std(ddof=0)),
            "train_constant": bool(tr.nunique() <= 1),
            "test_unique_values": int(te.nunique()), "test_std_ddof0": float(te.std(ddof=0)),
            "test_constant": bool(te.nunique() <= 1),
            "train_min": float(tr.min()), "train_max": float(tr.max()),
            "test_min": float(te.min()), "test_max": float(te.max()),
        })
    constants = pd.DataFrame(table_rows)
    constants.to_csv(table_dir / "phase21_constant_sensor_investigation.csv", index=False)
    # Scaling is fitted only on the training partition. Constant training
    # channels map to zero on train; test values are transformed, never refit.
    for method in ("standard", "minmax"):
        scaler = FrameScaler(method, FEATURE_COLUMNS).fit(baseline_training)
        transformed_train = scaler.transform(baseline_training)
        transformed_test = scaler.transform(test_raw)
        for sensor in constant_filter.constant_features_:
            constants.loc[constants.sensor == sensor, f"{method}_scaled_train_unique"] = transformed_train[sensor].nunique()
            constants.loc[constants.sensor == sensor, f"{method}_scaled_test_unique"] = transformed_test[sensor].nunique()
    constants.to_csv(table_dir / "phase21_constant_sensor_investigation.csv", index=False)
    _write_json(REPORTS_DIR / "constant_feature_filter_metadata.json", constant_filter.metadata())
    retained = ConstantFeatureFilter(SENSOR_COLUMNS, enabled=False).fit(baseline_training)
    _write_json(REPORTS_DIR / "constant_feature_filter_disabled_metadata.json", retained.metadata())

    whole, within_stage = sensor_pair_correlations(training)
    pooled = pooled_stage_correlations(training)
    whole.to_csv(table_dir / "phase21_per_engine_sensor_correlations.csv", index=False)
    within_stage.to_csv(table_dir / "phase21_per_engine_stage_sensor_correlations.csv", index=False)
    pooled.to_csv(table_dir / "phase21_pooled_stage_sensor_correlations.csv", index=False)
    _plot_correlations(training, whole, within_stage)

    summary, by_stage, by_engine = investigate_iqr_outliers(training)
    summary.sort_values("outlier_count", ascending=False).to_csv(table_dir / "phase21_iqr_sensor_summary.csv", index=False)
    by_stage.to_csv(table_dir / "phase21_iqr_stage_summary.csv", index=False)
    by_engine.to_csv(table_dir / "phase21_iqr_engine_summary.csv", index=False)
    staged = assign_rul_stages(training)
    flagged_frames = []
    for row in summary.itertuples(index=False):
        mask = (staged[row.sensor] < row.lower_bound) | (staged[row.sensor] > row.upper_bound)
        flagged = staged.loc[mask, ["unit_number", "time_in_cycles", "RUL", "degradation_stage", row.sensor]].copy()
        flagged = flagged.rename(columns={row.sensor: "value"})
        flagged["sensor"] = row.sensor
        flagged["lower_bound"] = row.lower_bound
        flagged["upper_bound"] = row.upper_bound
        flagged_frames.append(flagged)
    flagged = pd.concat(flagged_frames, ignore_index=True)
    flagged.to_csv(table_dir / "phase21_iqr_flagged_observations.csv", index=False)
    _plot_outliers(training, by_stage, flagged)
    print(f"Generated Phase 2.1 analysis outputs under {REPORTS_DIR}")


if __name__ == "__main__":
    main()
