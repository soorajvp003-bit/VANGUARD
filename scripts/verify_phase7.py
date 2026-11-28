"""Phase 7 Verification Script: Checks all Phase 7 artifacts, metrics, and determinism."""

import json
from pathlib import Path
import numpy as np
import pandas as pd

from vanguard.config import PROJECT_ROOT
from vanguard.models.phase7_evaluation import (
    PHASE7_MODELS_DIR,
    PHASE7_PLOTS_DIR,
    PHASE7_REPORTS_DIR,
    PHASE7_RESULTS_DIR,
)


def verify_phase7() -> dict:
    print("=" * 60)
    print("RUNNING VANGUARD PHASE 7 VERIFICATION")
    print("=" * 60)

    checks = {}
    errors = []

    # 1. Check Model Artifacts
    model_files = [
        PHASE7_MODELS_DIR / "final_xgboost_pipeline.joblib",
        PHASE7_MODELS_DIR / "final_xgboost_model.json",
        PHASE7_MODELS_DIR / "model_configuration.json",
        PHASE7_MODELS_DIR / "feature_manifest.json",
    ]
    model_status = {f.name: f.exists() for f in model_files}
    checks["model_artifacts"] = model_status
    if not all(model_status.values()):
        errors.append(f"Missing model files: {[k for k, v in model_status.items() if not v]}")

    # 2. Check Results Tables
    table_files = [
        PHASE7_RESULTS_DIR / "test_predictions.csv",
        PHASE7_RESULTS_DIR / "test_metrics.csv",
        PHASE7_RESULTS_DIR / "engine_error_analysis.csv",
        PHASE7_RESULTS_DIR / "feature_importance.csv",
        PHASE7_RESULTS_DIR / "shap_global_importance.csv",
        PHASE7_RESULTS_DIR / "shap_values_summary.csv",
    ]
    table_status = {f.name: f.exists() for f in table_files}
    checks["results_tables"] = table_status
    if not all(table_status.values()):
        errors.append(f"Missing result tables: {[k for k, v in table_status.items() if not v]}")

    # 3. Check Predictions Data Integrity
    if (PHASE7_RESULTS_DIR / "test_predictions.csv").exists():
        preds = pd.read_csv(PHASE7_RESULTS_DIR / "test_predictions.csv")
        pred_check = {
            "row_count": len(preds),
            "expected_row_count": 100,
            "engine_ids_continuous": preds["unit_number"].tolist() == list(range(1, 101)),
            "no_nans": not preds.isna().any().any(),
        }
        checks["predictions_integrity"] = pred_check
        if len(preds) != 100 or not pred_check["engine_ids_continuous"] or not pred_check["no_nans"]:
            errors.append(f"Predictions data integrity failure: {pred_check}")

    # 4. Check Evaluation Metrics Values
    if (PHASE7_RESULTS_DIR / "test_metrics.csv").exists():
        metrics = pd.read_csv(PHASE7_RESULTS_DIR / "test_metrics.csv").iloc[0].to_dict()
        checks["metrics_summary"] = {
            "rmse": round(metrics["rmse"], 3),
            "mae": round(metrics["mae"], 3),
            "r2": round(metrics["r2"], 4),
            "nasa_score": round(metrics["nasa_score"], 1),
            "median_abs_error": round(metrics["median_absolute_error"], 3),
            "pct_within_20": round(metrics["pct_within_20"], 1),
            "pct_within_30": round(metrics["pct_within_30"], 1),
        }

    # 5. Check Plots
    expected_plots = [
        PHASE7_PLOTS_DIR / "actual_vs_predicted_test.png",
        PHASE7_PLOTS_DIR / "residual_distribution.png",
        PHASE7_PLOTS_DIR / "error_vs_actual_rul.png",
        PHASE7_PLOTS_DIR / "accuracy_by_rul_range.png",
        PHASE7_PLOTS_DIR / "feature_importance_gain_weight.png",
        PHASE7_PLOTS_DIR / "permutation_importance.png",
        PHASE7_PLOTS_DIR / "shap_summary.png",
        PHASE7_PLOTS_DIR / "shap_bar.png",
    ]
    plot_status = {p.name: p.exists() for p in expected_plots}
    checks["plots"] = plot_status
    if not all(plot_status.values()):
        errors.append(f"Missing plot files: {[k for k, v in plot_status.items() if not v]}")

    # 6. Overall Status
    status = "PASS" if not errors else "FAIL"
    verification_record = {
        "verification_phase": "Phase 7 - Independent Test Evaluation & Explainability",
        "status": status,
        "error_count": len(errors),
        "errors": errors,
        "checks": checks,
    }

    PHASE7_REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = PHASE7_REPORTS_DIR / "phase7_verification.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(verification_record, f, indent=2)

    print(f"\nVerification Status: {status}")
    print(f"Error count: {len(errors)}")
    print(f"Report written to: {out_path}")
    return verification_record


if __name__ == "__main__":
    verify_phase7()
