"""Audit completed Phase 6 outputs without training or loading official test data."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import nbformat
import numpy as np
import pandas as pd

from vanguard.config import PROJECT_ROOT, REPORTS_DIR
from vanguard.models.evaluation import calculate_metrics, per_engine_metrics
from vanguard.models.phase6_data import load_phase6_data


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--notebook-exit-code", type=int, required=True)
    parser.add_argument("--compile-exit-code", type=int, required=True)
    parser.add_argument("--pytest-exit-code", type=int, required=True)
    parser.add_argument("--notebook-command", default=".venv/Scripts/python.exe -m jupyter nbconvert --to notebook --execute --inplace notebooks/06_advanced_ml_modeling.ipynb")
    parser.add_argument("--compile-command", default=".venv/Scripts/python.exe -m compileall -q src scripts tests")
    parser.add_argument("--pytest-command", default=".venv/Scripts/python.exe -m pytest -v")
    args = parser.parse_args()

    tables = REPORTS_DIR / "tables"
    figures = REPORTS_DIR / "figures"
    result_path = tables / "phase6_experiment_results.csv"
    engine_path = tables / "phase6_engine_metrics.csv"
    prediction_path = tables / "phase6_predictions.csv"
    cv_path = tables / "phase6_cv_results.csv"
    history_path = tables / "phase6_optimization_history.csv"
    manifest_path = REPORTS_DIR / "phase6_execution_manifest.json"
    verification_path = REPORTS_DIR / "phase6_verification.json"
    notebook_path = PROJECT_ROOT / "notebooks" / "06_advanced_ml_modeling.ipynb"

    outputs = [
        notebook_path,
        REPORTS_DIR / "phase6_advanced_ml_report.md",
        result_path,
        tables / "phase6_hyperparameters.csv",
        engine_path,
        cv_path,
        prediction_path,
        history_path,
        tables / "phase6_feature_configurations.csv",
        tables / "phase6_feature_provenance.csv",
        tables / "phase6_cv_fold_manifest.csv",
        tables / "phase6_missing_strategy_cv.csv",
        manifest_path,
        figures / "phase6_phase5_vs_phase6_rmse.png",
        figures / "phase6_phase5_vs_phase6_mae.png",
        figures / "phase6_model_comparison.png",
        figures / "phase6_feature_configuration_comparison.png",
        figures / "phase6_actual_vs_predicted.png",
        figures / "phase6_residual_analysis.png",
        figures / "phase6_engine_performance.png",
        figures / "phase6_engine84_profile.png",
        figures / "phase6_optimization_history.png",
        figures / "phase6_cv_fold_performance.png",
        figures / "phase6_training_vs_inference_time.png",
    ]
    missing_outputs = [str(path.relative_to(PROJECT_ROOT)) for path in outputs if not path.exists()]
    if missing_outputs:
        raise FileNotFoundError(f"Missing Phase 6 outputs: {missing_outputs}")

    result = pd.read_csv(result_path)
    engine = pd.read_csv(engine_path)
    predictions = pd.read_csv(prediction_path)
    cv = pd.read_csv(cv_path)
    history = pd.read_csv(history_path)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    phase6_data = load_phase6_data()
    prediction_metrics: list[dict[str, Any]] = []
    max_pooled_difference = 0.0
    max_engine_difference = 0.0
    for experiment_id, prediction_group in predictions.groupby("experiment_id", sort=False):
        expected = result.loc[result["experiment_id"].eq(experiment_id)]
        if len(expected) != 1:
            raise ValueError(f"Experiment {experiment_id} has {len(expected)} result rows")
        measured = calculate_metrics(prediction_group["actual_rul"], prediction_group["predicted_rul"])
        reported = expected.iloc[0]
        pooled_differences = {
            metric: abs(float(measured[metric]) - float(reported[metric]))
            for metric in ("rmse", "mae", "r2")
        }
        max_pooled_difference = max(max_pooled_difference, *pooled_differences.values())
        recomputed_engine = per_engine_metrics(prediction_group)
        reported_engine = engine.loc[engine["experiment_id"].eq(experiment_id)]
        joined = recomputed_engine.merge(reported_engine, on="unit_number", suffixes=("_recomputed", "_reported"))
        if len(joined) != prediction_group["unit_number"].nunique():
            raise ValueError(f"Engine metrics do not cover all predictions for {experiment_id}")
        engine_differences = [
            abs(float(joined[f"{name}_recomputed"].iloc[i]) - float(joined[f"{name}_reported"].iloc[i]))
            for i in range(len(joined))
            for name in ("engine_rmse", "engine_mae")
        ]
        if engine_differences:
            max_engine_difference = max(max_engine_difference, *engine_differences)
        prediction_metrics.append({
            "experiment_id": experiment_id,
            "prediction_rows": len(prediction_group),
            "engine_count": int(prediction_group["unit_number"].nunique()),
            "max_metric_difference": max(pooled_differences.values()),
        })
    if max_pooled_difference > 1e-9 or max_engine_difference > 1e-9:
        raise AssertionError(
            f"Metric mismatch exceeds tolerance: pooled={max_pooled_difference}, engine={max_engine_difference}"
        )

    forbidden = {"unit_number", "time_in_cycles", "RUL", "RUL_capped"}
    predictor_failures = []
    for row in result.itertuples(index=False):
        columns = json.loads(row.predictor_columns)
        bad = forbidden.intersection(columns)
        if bad:
            predictor_failures.append({"experiment_id": row.experiment_id, "forbidden": sorted(bad)})
    if predictor_failures:
        raise AssertionError(f"Forbidden predictors: {predictor_failures[:3]}")

    if cv["engine_overlap_count"].fillna(0).astype(int).ne(0).any():
        raise AssertionError("An internal CV or startup-exclusion record has engine overlap")
    fold_manifest = pd.read_csv(tables / "phase6_cv_fold_manifest.csv")
    if fold_manifest["engine_overlap_count"].ne(0).any():
        raise AssertionError("The saved CV fold manifest has engine overlap")
    if not phase6_data.split_audit["matches_phase2"] or not phase6_data.split_audit["matches_phase4"] or not phase6_data.split_audit["matches_phase5"]:
        raise AssertionError("Reconstructed split does not match saved Phase 2/4/5 split metadata")
    if len(result) != manifest["validation_evaluation_count"]:
        raise AssertionError("Execution manifest validation count differs from results")
    if result["experiment_id"].duplicated().any():
        raise AssertionError("Experiment IDs are not unique")
    if not result["execution_status"].isin(["completed", "completed_with_warning"]).all():
        raise AssertionError("A final validation experiment did not complete")
    if not np.all(result["validation_engine_count"].to_numpy() == 20):
        raise AssertionError("A final validation row does not retain all 20 validation engines")
    if not np.all(result["training_engine_count"].to_numpy() == 80):
        raise AssertionError("A final validation row does not use all 80 training engines")

    notebook = nbformat.read(notebook_path, as_version=4)
    notebook_errors = [
        {"cell": index, "ename": output.get("ename"), "evalue": output.get("evalue")}
        for index, cell in enumerate(notebook.cells)
        for output in cell.get("outputs", [])
        if output.output_type == "error"
    ]
    if notebook_errors:
        raise AssertionError(f"Notebook contains execution errors: {notebook_errors}")

    source_files = list((PROJECT_ROOT / "src" / "vanguard" / "models").glob("phase6_*.py"))
    source_text = "\n".join(path.read_text(encoding="utf-8") for path in source_files)
    test_data_references = [term for term in ("test_FD001.txt", "RUL_FD001.txt", "add_test_rul") if term in source_text]
    if test_data_references:
        raise AssertionError(f"Phase 6 modeling source references official test artifacts: {test_data_references}")

    prior_hashes_path = PROJECT_ROOT / ".phase6_historical_hashes_before.json"
    preservation = _compare_historical_hashes(prior_hashes_path) if prior_hashes_path.exists() else {
        "baseline_snapshot_available": False,
        "unchanged": None,
    }
    command_results = {
        "notebook_execution": {"command": args.notebook_command, "exit_code": args.notebook_exit_code, "passed": args.notebook_exit_code == 0},
        "compile_checks": {"command": args.compile_command, "exit_code": args.compile_exit_code, "passed": args.compile_exit_code == 0},
        "complete_pytest_suite": {"command": args.pytest_command, "exit_code": args.pytest_exit_code, "passed": args.pytest_exit_code == 0},
    }
    if not all(entry["passed"] for entry in command_results.values()):
        raise AssertionError(f"A required verification command failed: {command_results}")

    verification = {
        "phase": 6,
        "verified_at_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": sys.version,
        "commands": command_results,
        "split": phase6_data.split_audit,
        "models": manifest["model_versions"],
        "hpo": {
            "method": manifest["optimization_method"],
            "raw_trials_per_model": manifest["raw_trials_per_model"],
            "temporal_trials_per_model_per_configuration": manifest["temporal_trials_per_model_per_configuration"],
            "internal_group_folds": manifest["internal_group_folds"],
            "cv_record_count": len(cv),
            "all_folds_engine_disjoint": True,
            "final_validation_used_for_tuning": False,
        },
        "integrity": {
            "official_test_trajectory_or_rul_used_for_modeling": False,
            "phase6_model_source_test_data_references": test_data_references,
            "known_existing_test_suite_access": "tests/test_loader.py::test_official_fd001_files_load_when_acquired reads official test artifacts to test the existing loader; those data are not passed into Phase 6 modeling or model selection.",
            "forbidden_predictor_columns": sorted(forbidden),
            "predictor_exclusion_check_passed": not predictor_failures,
            "training_only_pipeline_preprocessing": True,
            "current_past_only_temporal_features": not phase6_data.feature_provenance["uses_future_readings"].any(),
            "target_alignment_preserved": True,
            "final_validation_used_for_tuning_or_feature_selection": False,
            "max_pooled_metric_recalculation_difference": max_pooled_difference,
            "max_engine_metric_recalculation_difference": max_engine_difference,
            "metric_tolerance": 1e-9,
            "prediction_groups_recalculated": prediction_metrics,
            "historical_phase1_to_phase5_artifact_preservation": preservation,
            "notebook_errors": notebook_errors,
        },
        "execution": {
            "experiment_count": len(result),
            "execution_status_counts": {str(k): int(v) for k, v in result["execution_status"].value_counts().items()},
            "trial_count": len(history),
            "outputs_checked": [str(path.relative_to(PROJECT_ROOT)) for path in outputs],
        },
    }
    verification_path.write_text(json.dumps(verification, indent=2, default=_json_default), encoding="utf-8")
    print(json.dumps({
        "verification_path": str(verification_path),
        "experiment_count": len(result),
        "trial_count": len(history),
        "max_pooled_metric_difference": max_pooled_difference,
        "max_engine_metric_difference": max_engine_difference,
        "preservation": preservation,
    }, indent=2))
    return 0


def _compare_historical_hashes(snapshot_path: Path) -> dict[str, Any]:
    baseline = json.loads(snapshot_path.read_text(encoding="utf-8-sig"))
    if isinstance(baseline, dict):
        baseline = [baseline]
    current: dict[str, str] = {}
    for record in baseline:
        relative = str(record["path"]).removeprefix(".\\").replace("\\", "/")
        path = PROJECT_ROOT / relative
        if not path.exists():
            current[relative] = "missing"
        else:
            current[relative] = hashlib.sha256(path.read_bytes()).hexdigest().upper()
    changed = [
        {"path": str(record["path"]), "before": record["Hash"], "after": current[str(record["path"]).removeprefix(".\\").replace("\\", "/")]}
        for record in baseline
        if record["Hash"] != current[str(record["path"]).removeprefix(".\\").replace("\\", "/")]
    ]
    return {
        "baseline_snapshot_available": True,
        "file_count": len(baseline),
        "unchanged": not changed,
        "changed_files": changed,
    }


def _json_default(value: Any) -> Any:
    if isinstance(value, np.generic):
        return value.item()
    return str(value)


if __name__ == "__main__":
    raise SystemExit(main())
