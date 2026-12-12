"""Pooled-row and per-engine validation metrics for Phase 5."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def calculate_metrics(y_true: Sequence[float], y_pred: Sequence[float]) -> dict[str, float]:
    """Calculate pooled row-level RMSE, MAE, and R-squared."""
    actual = np.asarray(y_true, dtype=float).reshape(-1)
    predicted = np.asarray(y_pred, dtype=float).reshape(-1)
    if actual.size == 0 or predicted.size != actual.size:
        raise ValueError("Actual and predicted targets must have the same non-zero length")
    if not np.isfinite(actual).all() or not np.isfinite(predicted).all():
        raise ValueError("Metrics require finite actual and predicted values")
    return {
        "rmse": float(np.sqrt(mean_squared_error(actual, predicted))),
        "mae": float(mean_absolute_error(actual, predicted)),
        "r2": float(r2_score(actual, predicted)),
    }


def per_engine_metrics(
    predictions: pd.DataFrame,
    *,
    engine_column: str = "unit_number",
    actual_column: str = "actual_rul",
    predicted_column: str = "predicted_rul",
) -> pd.DataFrame:
    """Calculate RMSE and MAE separately for every validation engine."""
    required = {engine_column, actual_column, predicted_column}
    missing = sorted(required.difference(predictions.columns))
    if missing:
        raise ValueError(f"Prediction frame is missing columns: {missing}")
    if predictions.empty:
        raise ValueError("Prediction frame must not be empty")
    rows: list[dict[str, float | int]] = []
    for engine_id, group in predictions.groupby(engine_column, sort=True):
        metrics = calculate_metrics(group[actual_column], group[predicted_column])
        rows.append(
            {
                engine_column: int(engine_id),
                "validation_row_count": int(len(group)),
                "engine_rmse": metrics["rmse"],
                "engine_mae": metrics["mae"],
            }
        )
    return pd.DataFrame(rows)


def summarize_engine_metrics(engine_frame: pd.DataFrame) -> dict[str, float]:
    """Summarize the distribution of engine-level RMSE and MAE."""
    required = {"engine_rmse", "engine_mae"}
    missing = required.difference(engine_frame.columns)
    if missing or engine_frame.empty:
        raise ValueError(f"Engine metric frame is empty or missing: {sorted(missing)}")
    return {
        "mean_engine_rmse": float(engine_frame["engine_rmse"].mean()),
        "median_engine_rmse": float(engine_frame["engine_rmse"].median()),
        "mean_engine_mae": float(engine_frame["engine_mae"].mean()),
        "median_engine_mae": float(engine_frame["engine_mae"].median()),
    }
