"""Unit, integration, and software consistency tests for the VANGUARD Dashboard Inference Adapter.

Verifies:
1. Model and calibrator loading.
2. 150 F2 temporal feature construction and zero future-cycle leakage.
3. Prediction determinism and non-negative physical lower clipping.
4. Conformal interval generation (90% and 95%) and monotonicity.
5. Strict software consistency against the frozen Phase 8.5 sealed predictions.
6. Input validation and error handling.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
import numpy as np
import pandas as pd
import pytest

from vanguard.app.data_service import (
    get_engine_trajectory,
    get_fleet_summary,
    get_trajectory_up_to_cycle,
    load_default_test_telemetry,
    validate_custom_telemetry,
)
from vanguard.app.inference import (
    CALIBRATOR_PATH,
    CHAMPION_MODEL_PATH,
    PredictionResult,
    classify_health_category,
    load_champion_model,
    load_conformal_calibrator,
    predict_engine_cycle,
    predict_trajectory_history,
)
from vanguard.config import CYCLE_COLUMN, ID_COLUMN, PROJECT_ROOT
from vanguard.models.phase7_evaluation import build_f2_predictor_list


@pytest.fixture(scope="module")
def telemetry_df() -> pd.DataFrame:
    """Load the default official test telemetry once for the test module."""
    return load_default_test_telemetry()


@pytest.fixture(scope="module")
def champion_model():
    """Load the champion model once for the test module."""
    return load_champion_model()


@pytest.fixture(scope="module")
def conformal_calibrator():
    """Load the conformal calibrator once for the test module."""
    return load_conformal_calibrator()


# ==============================================================================
# 1. MODEL AND CALIBRATOR LOADING TESTS
# ==============================================================================

def test_champion_model_loading_and_type(champion_model):
    """Verify champion pipeline loads and has expected steps."""
    from sklearn.pipeline import Pipeline
    assert isinstance(champion_model, Pipeline)
    assert "imputer" in champion_model.named_steps
    assert "model" in champion_model.named_steps


def test_conformal_calibrator_loading_and_quantiles(conformal_calibrator):
    """Verify calibrator loads with approved quantiles."""
    from vanguard.phase8.phase8_2_prediction_intervals import ConformalCalibrator
    assert isinstance(conformal_calibrator, ConformalCalibrator)
    assert 0.90 in conformal_calibrator.cal_norm_quantiles_
    assert 0.95 in conformal_calibrator.cal_norm_quantiles_
    assert conformal_calibrator.cal_norm_quantiles_[0.95] > conformal_calibrator.cal_norm_quantiles_[0.90]


def test_missing_model_checkpoint_raises_filenotfound():
    """Verify informative error if model path does not exist."""
    with pytest.raises(FileNotFoundError, match="missing at"):
        load_champion_model("models/phase7/non_existent_model.joblib")


def test_missing_calibrator_checkpoint_raises_filenotfound():
    """Verify informative error if calibrator path does not exist."""
    with pytest.raises(FileNotFoundError, match="missing at"):
        load_conformal_calibrator("models/phase8/non_existent_calibrator.joblib")


# ==============================================================================
# 2. FEATURE GENERATION AND ZERO FUTURE-LEAKAGE TESTS
# ==============================================================================

def test_exact_150_f2_predictor_count_and_order():
    """Verify the 150 F2 predictor columns match established schema."""
    predictors = build_f2_predictor_list()
    assert len(predictors) == 150
    assert predictors[:3] == ["op_setting_1", "op_setting_2", "op_setting_3"]
    assert "sensor_1" in predictors
    assert "sensor_1__rolling_mean__w5" in predictors
    assert "sensor_1__rolling_slope__w20" in predictors


def test_zero_future_leakage(telemetry_df, champion_model, conformal_calibrator):
    """Verify that predictions at cycle t are completely invariant to future cycles > t.
    
    Computing predictions with history [1..t] must yield identical results to
    computing predictions with history [1..t+50] sliced at cycle t.
    """
    engine_id = 1
    cycle_t = 25

    # 1. Prediction using trajectory up to cycle 25
    traj_up_to_25 = get_trajectory_up_to_cycle(telemetry_df, engine_id, cycle_t)
    res_isolated = predict_engine_cycle(
        traj_up_to_25, engine_id, cycle_t, model=champion_model, calibrator=conformal_calibrator
    )

    # 2. Prediction using full trajectory (31 cycles) evaluated at cycle 25
    full_traj = get_engine_trajectory(telemetry_df, engine_id)
    res_from_full = predict_engine_cycle(
        full_traj, engine_id, cycle_t, model=champion_model, calibrator=conformal_calibrator
    )

    assert res_isolated.predicted_rul == pytest.approx(res_from_full.predicted_rul, abs=1e-9)
    assert res_isolated.lower_95 == pytest.approx(res_from_full.lower_95, abs=1e-9)
    assert res_isolated.upper_95 == pytest.approx(res_from_full.upper_95, abs=1e-9)


# ==============================================================================
# 3. PREDICTION BEHAVIOR AND HEALTH CATEGORIZATION TESTS
# ==============================================================================

def test_prediction_output_structure_and_types(telemetry_df, champion_model, conformal_calibrator):
    """Verify PredictionResult container fields, types, and properties."""
    res = predict_engine_cycle(
        telemetry_df, 1, 31, confidence_level=0.95, model=champion_model, calibrator=conformal_calibrator
    )
    assert isinstance(res, PredictionResult)
    assert res.engine_id == 1
    assert res.selected_cycle == 31
    assert np.isfinite(res.predicted_rul)
    assert res.predicted_rul >= 0.0
    assert res.feature_count == 150
    assert res.health_category in ("Critical", "Warning", "Caution", "Nominal")


def test_deterministic_predictions(telemetry_df, champion_model, conformal_calibrator):
    """Verify that identical inputs produce bitwise identical predictions."""
    res1 = predict_engine_cycle(telemetry_df, 5, 50, model=champion_model, calibrator=conformal_calibrator)
    res2 = predict_engine_cycle(telemetry_df, 5, 50, model=champion_model, calibrator=conformal_calibrator)
    assert res1.predicted_rul == res2.predicted_rul
    assert res1.lower_95 == res2.lower_95
    assert res1.upper_95 == res2.upper_95


def test_health_category_classification_boundaries():
    """Verify the demonstration display category boundaries."""
    assert classify_health_category(5.0)[0] == "Critical"
    assert classify_health_category(15.0)[0] == "Critical"
    assert classify_health_category(15.01)[0] == "Warning"
    assert classify_health_category(45.0)[0] == "Warning"
    assert classify_health_category(45.01)[0] == "Caution"
    assert classify_health_category(90.0)[0] == "Caution"
    assert classify_health_category(90.01)[0] == "Nominal"
    assert classify_health_category(150.0)[0] == "Nominal"


# ==============================================================================
# 4. CONFORMAL INTERVAL BEHAVIOR TESTS
# ==============================================================================

def test_conformal_intervals_monotonicity(telemetry_df, champion_model, conformal_calibrator):
    """Verify interval ordering: lower <= predicted <= upper and width(95) > width(90)."""
    res = predict_engine_cycle(
        telemetry_df, 10, 40, confidence_level=0.95, model=champion_model, calibrator=conformal_calibrator
    )
    assert res.lower_95 <= res.predicted_rul
    assert res.predicted_rul <= res.upper_95
    assert res.lower_90 <= res.predicted_rul
    assert res.predicted_rul <= res.upper_90

    # 95% interval must be strictly wider than 90% interval
    width_95 = res.upper_95 - res.lower_95
    width_90 = res.upper_90 - res.lower_90
    assert width_95 > width_90
    assert res.lower_95 <= res.lower_90
    assert res.upper_95 >= res.upper_90


def test_unsupported_confidence_level_raises_error(telemetry_df):
    """Verify that unsupported confidence levels are rejected."""
    with pytest.raises(ValueError, match="Unsupported confidence level"):
        predict_engine_cycle(telemetry_df, 1, 10, confidence_level=0.80)


# ==============================================================================
# 5. SOFTWARE CONSISTENCY TEST AGAINST FROZEN SEALED PREDICTIONS
# ==============================================================================

def test_software_consistency_against_sealed_predictions(telemetry_df, champion_model, conformal_calibrator):
    """Verify that the dashboard inference adapter exactly reproduces the frozen Phase 8.5 sealed predictions.
    
    This is a software consistency audit: checks that F2 feature construction, pipeline predict,
    and conformal intervals match the verified sealed reference table.
    """
    sealed_path = PROJECT_ROOT / "results" / "phase8" / "phase8_5_sealed_test_predictions.csv"
    assert sealed_path.exists(), "Sealed predictions artifact missing"

    sealed_df = pd.read_csv(sealed_path)

    # Test on a representative sample of engines across diverse life stages
    test_engines = [1, 10, 31, 50, 72, 81, 100]

    for engine_id in test_engines:
        engine_rows = telemetry_df.loc[telemetry_df[ID_COLUMN] == engine_id]
        terminal_cycle = int(engine_rows[CYCLE_COLUMN].max())

        # Generate prediction via dashboard inference adapter
        res = predict_engine_cycle(
            telemetry_df, engine_id, terminal_cycle, confidence_level=0.95,
            model=champion_model, calibrator=conformal_calibrator
        )

        # Extract matching sealed reference for the terminal cycle
        sealed_row = sealed_df.loc[
            (sealed_df[ID_COLUMN] == engine_id) & (sealed_df[CYCLE_COLUMN] == terminal_cycle)
        ]
        assert len(sealed_row) == 1, f"Missing sealed prediction for engine {engine_id} at cycle {terminal_cycle}"

        expected_pred = float(sealed_row["predicted_rul"].iloc[0])
        expected_lo95 = float(sealed_row["lower_95"].iloc[0])
        expected_hi95 = float(sealed_row["upper_95"].iloc[0])

        assert res.predicted_rul == pytest.approx(expected_pred, abs=1e-5), \
            f"Prediction mismatch on engine {engine_id}"
        assert res.lower_95 == pytest.approx(expected_lo95, abs=1e-5), \
            f"Lower 95% bound mismatch on engine {engine_id}"
        assert res.upper_95 == pytest.approx(expected_hi95, abs=1e-5), \
            f"Upper 95% bound mismatch on engine {engine_id}"


# ==============================================================================
# 6. INPUT VALIDATION AND DATA SERVICE ERROR HANDLING TESTS
# ==============================================================================

def test_invalid_engine_id_raises_valueerror(telemetry_df):
    """Verify error on nonexistent engine ID."""
    with pytest.raises(ValueError, match="not found in active dataset"):
        get_engine_trajectory(telemetry_df, engine_id=999)


def test_invalid_cycle_raises_valueerror(telemetry_df):
    """Verify error on nonexistent cycle for an engine."""
    with pytest.raises(ValueError, match="No observations available"):
        get_trajectory_up_to_cycle(telemetry_df, engine_id=1, cycle=0)


def test_custom_telemetry_validation_valid(telemetry_df):
    """Verify custom telemetry validator accepts valid C-MAPSS telemetry."""
    sample_df = telemetry_df.loc[telemetry_df[ID_COLUMN] == 1].copy()
    is_valid, parsed_df, err = validate_custom_telemetry(sample_df)
    assert is_valid is True
    assert parsed_df is not None
    assert err is None
    assert len(parsed_df) == len(sample_df)


def test_custom_telemetry_validation_missing_columns():
    """Verify custom telemetry validator rejects missing sensor columns."""
    bad_df = pd.DataFrame({ID_COLUMN: [1, 1], CYCLE_COLUMN: [1, 2], "sensor_1": [10.0, 11.0]})
    is_valid, parsed_df, err = validate_custom_telemetry(bad_df)
    assert is_valid is False
    assert parsed_df is None
    assert "Missing required raw telemetry columns" in err


def test_custom_telemetry_validation_nan_values(telemetry_df):
    """Verify custom telemetry validator rejects NaN values."""
    bad_df = telemetry_df.loc[telemetry_df[ID_COLUMN] == 1].copy()
    bad_df.loc[0, "sensor_2"] = np.nan
    is_valid, parsed_df, err = validate_custom_telemetry(bad_df)
    assert is_valid is False
    assert "missing (NaN) values" in err


def test_trajectory_history_prediction(telemetry_df, champion_model, conformal_calibrator):
    """Verify batch trajectory prediction across all cycles."""
    hist_df = predict_trajectory_history(
        telemetry_df, engine_id=1, model=champion_model, calibrator=conformal_calibrator
    )
    assert len(hist_df) == 31
    assert "predicted_rul" in hist_df.columns
    assert "lower_95" in hist_df.columns
    assert "upper_95" in hist_df.columns
    assert (hist_df["lower_95"] <= hist_df["upper_95"]).all()
