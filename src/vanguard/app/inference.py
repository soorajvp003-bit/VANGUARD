"""Model inference adapter for the VANGUARD Streamlit application.

Connects the application interface to the frozen Phase 7 XGBoost champion model
and Phase 8.2 conformal prediction interval calibrator. Strictly uses the
existing 150 F2 temporal features without retraining, parameter changes, or
future-cycle information leakage.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline

from vanguard.config import (
    CYCLE_COLUMN,
    ID_COLUMN,
    PROJECT_ROOT,
)
from vanguard.models.phase7_evaluation import build_f2_predictor_list
from vanguard.phase8.phase8_2_prediction_intervals import ConformalCalibrator
from vanguard.preprocessing.feature_engineering import engineer_temporal_features

CHAMPION_MODEL_PATH = PROJECT_ROOT / "models" / "phase7" / "final_xgboost_pipeline.joblib"
CALIBRATOR_PATH = PROJECT_ROOT / "models" / "phase8" / "auxiliary" / "phase8_2_conformal_calibrator.joblib"

DISPLAY_CATEGORIES = [
    (15.0, "Critical", "#d9534f", "Immediate maintenance action advisory; imminent degradation regime."),
    (45.0, "Warning", "#f0ad4e", "Late-stage degradation; maintenance scheduling recommended."),
    (90.0, "Caution", "#fcf8e3", "Mid-life operation; accelerated sensor monitoring advisable."),
    (float("inf"), "Nominal", "#5cb85c", "Healthy early-life operating regime; nominal baseline wear."),
]


@dataclass(frozen=True)
class PredictionResult:
    """Structured container for single-engine RUL and conformal uncertainty estimates."""

    engine_id: int
    selected_cycle: int
    predicted_rul: float
    lower_90: float
    upper_90: float
    lower_95: float
    upper_95: float
    selected_confidence: float
    selected_lower: float
    selected_upper: float
    interval_width: float
    health_category: str
    health_color: str
    category_description: str
    model_name: str
    calibrator_name: str
    feature_count: int


def classify_health_category(predicted_rul: float) -> tuple[str, str, str]:
    """Map predicted RUL to illustrative demonstration categories.
    
    Disclaimer: These display categories are demonstration-oriented visual
    classifications, not validated maintenance thresholds or operational
    maintenance recommendations.
    """
    for threshold, label, color, desc in DISPLAY_CATEGORIES:
        if predicted_rul <= threshold:
            return label, color, desc
    return "Nominal", "#5cb85c", "Healthy operating regime."


def load_champion_model(path: Path | str = CHAMPION_MODEL_PATH) -> Pipeline:
    """Load the frozen Phase 7 XGBoost Champion Pipeline."""
    target_path = Path(path)
    if not target_path.exists():
        raise FileNotFoundError(f"Champion model checkpoint missing at: {target_path}")
    model = joblib.load(target_path)
    if not isinstance(model, Pipeline):
        raise TypeError(f"Expected scikit-learn Pipeline, found {type(model)}")
    return model


def load_conformal_calibrator(path: Path | str = CALIBRATOR_PATH) -> ConformalCalibrator:
    """Load the frozen Phase 8.2 Conformal Calibrator."""
    target_path = Path(path)
    if not target_path.exists():
        raise FileNotFoundError(f"Conformal calibrator checkpoint missing at: {target_path}")
    calibrator = ConformalCalibrator.load(target_path)
    return calibrator


def predict_engine_cycle(
    trajectory_history: pd.DataFrame,
    engine_id: int,
    cycle: int,
    confidence_level: float = 0.95,
    model: Pipeline | None = None,
    calibrator: ConformalCalibrator | None = None,
) -> PredictionResult:
    """Perform causal, leakage-safe RUL estimation and conformal interval generation.
    
    Parameters:
        trajectory_history: DataFrame containing engine observations up to or beyond `cycle`.
        engine_id: Integer physical engine identifier.
        cycle: Target operating cycle to evaluate.
        confidence_level: Conformal confidence level (0.90 or 0.95).
        model: Optional pre-loaded pipeline; loaded from disk if None.
        calibrator: Optional pre-loaded calibrator; loaded from disk if None.
        
    Returns:
        Structured PredictionResult dataclass instance.
    """
    if confidence_level not in (0.90, 0.95):
        raise ValueError(f"Unsupported confidence level: {confidence_level}. Must be 0.90 or 0.95.")

    # 1. Filter trajectory strictly up to selected cycle (Zero Future Leakage)
    engine_slice = trajectory_history.loc[
        (trajectory_history[ID_COLUMN] == engine_id) & (trajectory_history[CYCLE_COLUMN] <= cycle)
    ].sort_values(CYCLE_COLUMN).copy()

    if engine_slice.empty:
        raise ValueError(f"No telemetry observations available for engine {engine_id} at or before cycle {cycle}.")
    if cycle not in engine_slice[CYCLE_COLUMN].values:
        raise ValueError(f"Selected cycle {cycle} is not present in available history for engine {engine_id}.")

    # 2. Lazy load models if not provided
    if model is None:
        model = load_champion_model()
    if calibrator is None:
        calibrator = load_conformal_calibrator()

    # 3. Apply causal F2 temporal feature engineering
    # engineer_temporal_features uses only available history at or before each cycle
    temporal_df = engineer_temporal_features(engine_slice)

    # 4. Extract the exact row corresponding to the selected cycle
    cycle_row = temporal_df.loc[temporal_df[CYCLE_COLUMN] == cycle]
    if len(cycle_row) != 1:
        raise RuntimeError(f"Expected exactly 1 row for engine {engine_id} at cycle {cycle}, found {len(cycle_row)}.")

    # 5. Extract the exact 150 F2 predictor columns
    predictors = build_f2_predictor_list()
    x_input = cycle_row.loc[:, predictors].copy()

    # 6. Champion model prediction
    raw_pred = float(model.predict(x_input)[0])

    # 7. Physical non-negative RUL lower-bound clipping
    predicted_rul = float(np.maximum(0.0, raw_pred))

    # 8. Conformal prediction intervals
    pred_arr = np.array([predicted_rul], dtype=float)
    lo90, hi90 = calibrator.predict_normalized_conformal(pred_arr, 0.90)
    lo95, hi95 = calibrator.predict_normalized_conformal(pred_arr, 0.95)

    lower_90 = float(lo90[0])
    upper_90 = float(hi90[0])
    lower_95 = float(lo95[0])
    upper_95 = float(hi95[0])

    if confidence_level == 0.90:
        sel_lower, sel_upper = lower_90, upper_90
    else:
        sel_lower, sel_upper = lower_95, upper_95

    interval_width = float(sel_upper - sel_lower)

    # 9. Health category classification
    category, color, desc = classify_health_category(predicted_rul)

    return PredictionResult(
        engine_id=int(engine_id),
        selected_cycle=int(cycle),
        predicted_rul=predicted_rul,
        lower_90=lower_90,
        upper_90=upper_90,
        lower_95=lower_95,
        upper_95=upper_95,
        selected_confidence=float(confidence_level),
        selected_lower=sel_lower,
        selected_upper=sel_upper,
        interval_width=interval_width,
        health_category=category,
        health_color=color,
        category_description=desc,
        model_name="Phase 7 Final XGBoost Champion (F2 Features)",
        calibrator_name="Phase 8.2 Locally-Adaptive Conformal Calibrator",
        feature_count=len(predictors),
    )


def predict_trajectory_history(
    engine_trajectory: pd.DataFrame,
    engine_id: int,
    confidence_level: float = 0.95,
    model: Pipeline | None = None,
    calibrator: ConformalCalibrator | None = None,
) -> pd.DataFrame:
    """Compute sequential RUL predictions and conformal intervals across all cycles.
    
    Enables interactive degradation trajectory visualization.
    """
    engine_df = engine_trajectory.loc[engine_trajectory[ID_COLUMN] == engine_id].sort_values(CYCLE_COLUMN).copy()
    if engine_df.empty:
        raise ValueError(f"No observations for engine {engine_id}.")

    if model is None:
        model = load_champion_model()
    if calibrator is None:
        calibrator = load_conformal_calibrator()

    # Engineer temporal features for the full trajectory
    temporal_df = engineer_temporal_features(engine_df)
    predictors = build_f2_predictor_list()
    x_all = temporal_df.loc[:, predictors]

    raw_preds = np.asarray(model.predict(x_all), dtype=float).ravel()
    preds = np.maximum(0.0, raw_preds)

    lo90, hi90 = calibrator.predict_normalized_conformal(preds, 0.90)
    lo95, hi95 = calibrator.predict_normalized_conformal(preds, 0.95)

    results_df = pd.DataFrame({
        CYCLE_COLUMN: temporal_df[CYCLE_COLUMN].values,
        "predicted_rul": preds,
        "lower_90": lo90,
        "upper_90": hi90,
        "lower_95": lo95,
        "upper_95": hi95,
    })
    return results_df
