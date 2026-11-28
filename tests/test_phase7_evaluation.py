"""Unit and integration tests for Phase 7 independent test evaluation and explainability."""

import json
from pathlib import Path
import numpy as np
import pandas as pd
import pytest
from sklearn.pipeline import Pipeline

from vanguard.config import RAW_CMAPSS_DIR, REPORTS_DIR
from vanguard.models.phase7_evaluation import (
    PHASE7_MODELS_DIR,
    PHASE7_RESULTS_DIR,
    build_f2_predictor_list,
    compute_evaluation_metrics,
    compute_nasa_score,
    load_and_verify_test_dataset,
    load_phase6_best_hyperparameters,
    prepare_test_terminal_features,
)


def test_nasa_scoring_function_known_values():
    """Verify standard NASA asymmetric scoring function against analytical values."""
    # Case 1: Exact predictions (d = 0 -> penalty = 0)
    assert compute_nasa_score([100.0, 50.0], [100.0, 50.0]) == pytest.approx(0.0)

    # Case 2: Overestimation (late prediction penalty)
    # d = +10 -> exp(10/10) - 1 = exp(1) - 1 ≈ 1.718281828
    assert compute_nasa_score([50.0], [60.0]) == pytest.approx(np.e - 1.0, rel=1e-5)

    # Case 3: Underestimation (early prediction penalty)
    # d = -13 -> exp(13/13) - 1 = exp(1) - 1 ≈ 1.718281828
    assert compute_nasa_score([50.0], [37.0]) == pytest.approx(np.e - 1.0, rel=1e-5)

    # Case 4: Asymmetry check: +20 error penalized more harshly than -20 error
    score_late = compute_nasa_score([50.0], [70.0])   # exp(2) - 1 ≈ 6.389
    score_early = compute_nasa_score([50.0], [30.0])  # exp(20/13) - 1 ≈ 3.655
    assert score_late > score_early


def test_nasa_scoring_function_rejects_mismatched_lengths():
    """Verify error when inputs have different lengths."""
    with pytest.raises(ValueError, match="Lengths do not match"):
        compute_nasa_score([10.0, 20.0], [10.0])


def test_official_test_dataset_loading_and_counts():
    """Verify test_FD001.txt and RUL_FD001.txt match official NASA C-MAPSS specifications."""
    test_df, rul_ref = load_and_verify_test_dataset()
    assert test_df["unit_number"].nunique() == 100
    assert len(test_df) == 13096
    assert len(rul_ref) == 100
    assert (rul_ref > 0).all()


def test_f2_predictor_list_count_and_ordering():
    """Verify the 150 F2 predictors match Phase 6 ordering and count."""
    predictors = build_f2_predictor_list()
    assert len(predictors) == 150
    assert predictors[:3] == ["op_setting_1", "op_setting_2", "op_setting_3"]
    assert "sensor_1__rolling_mean__w5" in predictors
    assert "sensor_21__rolling_slope__w20" in predictors

    # Check match against Phase 6 experiment results
    exp_path = REPORTS_DIR / "tables" / "phase6_experiment_results.csv"
    if exp_path.exists():
        df = pd.read_csv(exp_path)
        sub = df.loc[df["experiment_id"] == "phase6_final__xgboost__F2_temporal_means_slopes__RUL__training_median_imputation"]
        if len(sub) > 0:
            p6_cols = json.loads(sub.iloc[0]["predictor_columns"])
            assert predictors == p6_cols


def test_test_terminal_features_extraction():
    """Verify extraction of terminal cycle features for all 100 test engines."""
    test_df, _ = load_and_verify_test_dataset()
    predictors = build_f2_predictor_list()
    terminal_meta, x_test_terminal = prepare_test_terminal_features(test_df, predictors)

    assert len(terminal_meta) == 100
    assert len(x_test_terminal) == 100
    assert list(x_test_terminal.columns) == predictors
    assert terminal_meta["unit_number"].tolist() == list(range(1, 101))


def test_phase6_hyperparameters_loaded():
    """Verify loading Phase 6 selected hyperparameters for XGBoost F2."""
    params = load_phase6_best_hyperparameters()
    assert isinstance(params, dict)
    assert "max_depth" in params
    assert "learning_rate" in params
    assert "n_estimators" in params
    assert params["max_depth"] == 6


def test_compute_evaluation_metrics_keys():
    """Verify evaluation metrics calculation dictionary schema."""
    y_true = np.array([50, 60, 70, 80])
    y_pred = np.array([52, 58, 75, 76])
    metrics = compute_evaluation_metrics(y_true, y_pred)

    required_keys = [
        "rmse", "mae", "r2", "nasa_score", "median_absolute_error",
        "max_absolute_error", "min_absolute_error", "error_std",
        "pct_within_10", "pct_within_20", "pct_within_30"
    ]
    for k in required_keys:
        assert k in metrics
        assert isinstance(metrics[k], float)


def test_final_model_loading_and_inference():
    """Verify saved Phase 7 model artifacts can be loaded and produce valid predictions."""
    import joblib
    import xgboost as xgb
    pipeline_path = PHASE7_MODELS_DIR / "final_xgboost_pipeline.joblib"
    booster_path = PHASE7_MODELS_DIR / "final_xgboost_model.json"
    manifest_path = PHASE7_MODELS_DIR / "feature_manifest.json"

    assert pipeline_path.exists()
    assert booster_path.exists()
    assert manifest_path.exists()

    pipeline = joblib.load(pipeline_path)
    assert isinstance(pipeline, Pipeline)

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["predictor_count"] == 150

    dummy_input = pd.DataFrame(np.ones((2, 150)), columns=manifest["predictor_columns"])
    pred = pipeline.predict(dummy_input)
    assert len(pred) == 2
    assert np.all(np.isfinite(pred))


def test_test_predictions_file_integrity():
    """Verify saved test predictions table structure and engine alignment."""
    pred_path = PHASE7_RESULTS_DIR / "test_predictions.csv"
    assert pred_path.exists()
    df = pd.read_csv(pred_path)
    assert len(df) == 100
    assert df["unit_number"].tolist() == list(range(1, 101))
    assert not df["predicted_rul"].isna().any()
    assert not df["prediction_error"].isna().any()


def test_shap_artifacts_consistency():
    """Verify SHAP global importance artifacts have valid dimensions and features."""
    shap_path = PHASE7_RESULTS_DIR / "shap_global_importance.csv"
    assert shap_path.exists()
    df = pd.read_csv(shap_path)
    assert len(df) == 150
    assert (df["mean_abs_shap"] >= 0).all()
    # Check top feature is non-zero
    assert df.iloc[0]["mean_abs_shap"] > 0
