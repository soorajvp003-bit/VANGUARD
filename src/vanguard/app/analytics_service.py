"""Analytics service for Page 4 (Sensor Analytics) and Page 5 (Engine Comparison).

Provides statistically rigorous, causally isolated calculations for multi-channel
sensor distributions, rolling volatility bands, rate-of-change velocities,
correlation matrices, phase-space trajectories, and fleet-wide engine comparisons.
"""

from __future__ import annotations

from typing import Any, Sequence
import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline

from vanguard.app.inference import (
    PredictionResult,
    classify_health_category,
    load_champion_model,
    load_conformal_calibrator,
    predict_engine_cycle,
    predict_trajectory_history,
)
from vanguard.config import CYCLE_COLUMN, ID_COLUMN, SENSOR_COLUMNS
from vanguard.phase8.phase8_2_prediction_intervals import ConformalCalibrator

# C-MAPSS Sensor Telemetry Metadata
# Note: Physical descriptions are standard NASA C-MAPSS documentation references.
# These descriptions must NEVER be interpreted as isolated physical fault diagnoses.
SENSOR_METADATA: dict[str, dict[str, str]] = {
    "sensor_1": {"name": "Total Fan Inlet Temperature (T2)", "unit": "°R", "type": "constant"},
    "sensor_2": {"name": "LPC Outlet Temperature (T24)", "unit": "°R", "type": "variable"},
    "sensor_3": {"name": "HPC Outlet Temperature (T30)", "unit": "°R", "type": "variable"},
    "sensor_4": {"name": "LPT Outlet Temperature (T50)", "unit": "°R", "type": "variable"},
    "sensor_5": {"name": "Fan Inlet Pressure (P2)", "unit": "psia", "type": "constant"},
    "sensor_6": {"name": "Bypass Duct Pressure (P15)", "unit": "psia", "type": "constant"},
    "sensor_7": {"name": "HPC Outlet Pressure (P30)", "unit": "psia", "type": "variable"},
    "sensor_8": {"name": "Physical Fan Speed (Nf)", "unit": "rpm", "type": "variable"},
    "sensor_9": {"name": "Physical Core Speed (Nc)", "unit": "rpm", "type": "variable"},
    "sensor_10": {"name": "Engine Pressure Ratio (epr)", "unit": "-", "type": "constant"},
    "sensor_11": {"name": "Static HPC Outlet Pressure (Ps30)", "unit": "psia", "type": "variable"},
    "sensor_12": {"name": "Fuel Flow to Ps30 Ratio (phi)", "unit": "pps/psi", "type": "variable"},
    "sensor_13": {"name": "Corrected Fan Speed (NRf)", "unit": "rpm", "type": "variable"},
    "sensor_14": {"name": "Corrected Core Speed (NRc)", "unit": "rpm", "type": "variable"},
    "sensor_15": {"name": "Bypass Duct Ratio (BPR)", "unit": "-", "type": "variable"},
    "sensor_16": {"name": "Burner Fuel-Air Ratio (far)", "unit": "-", "type": "constant"},
    "sensor_17": {"name": "Bleed Enthalpy (ht)", "unit": "-", "type": "variable"},
    "sensor_18": {"name": "Demanded Fan Speed (Nf_dmd)", "unit": "rpm", "type": "constant"},
    "sensor_19": {"name": "Demanded Corrected Fan Speed (PCNfR_dmd)", "unit": "rpm", "type": "constant"},
    "sensor_20": {"name": "HPT Coolant Bleed (W31)", "unit": "lbm/s", "type": "variable"},
    "sensor_21": {"name": "LPT Coolant Bleed (W32)", "unit": "lbm/s", "type": "variable"},
}

DEFAULT_ANALYTICS_SENSORS = [
    "sensor_2",
    "sensor_3",
    "sensor_4",
    "sensor_7",
    "sensor_11",
    "sensor_12",
    "sensor_15",
    "sensor_20",
    "sensor_21",
]


def slice_causal_trajectory(
    full_trajectory: pd.DataFrame,
    selected_cycle: int,
) -> pd.DataFrame:
    """Enforce strict causal isolation by retaining only cycles <= selected_cycle."""
    return (
        full_trajectory.loc[full_trajectory[CYCLE_COLUMN] <= selected_cycle]
        .sort_values(CYCLE_COLUMN)
        .copy()
    )


def compute_sensor_distribution_windows(
    df: pd.DataFrame,
    sensor_col: str,
) -> tuple[np.ndarray, np.ndarray] | None:
    """Split causal sensor values into early (first 25%) and late (final 25%) windows.

    Returns None when fewer than 8 observations are available.
    """
    sorted_df = df.sort_values(CYCLE_COLUMN)
    d_vals = sorted_df[sensor_col].to_numpy(dtype=float)
    n_pts = len(d_vals)
    if n_pts < 8:
        return None
    split_idx = max(2, n_pts // 4)
    return d_vals[:split_idx], d_vals[-split_idx:]


def get_sensor_display_name(sensor_col: str) -> str:
    """Return formatted display name with physical unit."""
    meta = SENSOR_METADATA.get(sensor_col)
    if meta:
        unit_str = f" [{meta['unit']}]" if meta["unit"] != "-" else ""
        return f"{sensor_col.upper()}: {meta['name']}{unit_str}"
    return sensor_col.upper()


def get_informative_sensors(df: pd.DataFrame | None = None) -> list[str]:
    """Return sensor columns with non-trivial variance in the given dataset or default variable sensors."""
    if df is None:
        return [col for col, meta in SENSOR_METADATA.items() if meta.get("type") == "variable"]
    informative = []
    for col in SENSOR_COLUMNS:
        if col in df.columns:
            series = df[col].dropna()
            # In C-MAPSS FD001, constant channels have std <= 0.002, while variable sensors have std >= 0.02
            if len(series) > 1 and series.std() > 0.01:
                informative.append(col)
    return informative


def compute_sensor_summary(
    df: pd.DataFrame,
    sensor_col: str,
    baseline_window: int = 10,
) -> dict[str, Any]:
    """Compute baseline statistics and degradation trajectory metrics for a single sensor."""
    if sensor_col not in df.columns or df.empty:
        raise ValueError(f"Sensor '{sensor_col}' not found or DataFrame is empty.")

    sorted_df = df.sort_values(CYCLE_COLUMN).reset_index(drop=True)
    series = sorted_df[sensor_col].to_numpy(dtype=float)
    cycles = sorted_df[CYCLE_COLUMN].to_numpy(dtype=int)
    n = len(series)

    # 1. Baseline mean over initial operating window
    k = min(n, max(1, baseline_window))
    baseline_mean = float(np.mean(series[:k]))
    baseline_std = float(np.std(series[:k])) if k > 1 else 0.0

    current_val = float(series[-1])
    delta_abs = current_val - baseline_mean
    delta_pct = (delta_abs / abs(baseline_mean) * 100.0) if abs(baseline_mean) > 1e-9 else 0.0

    # 2. Linear drift rate (slope via OLS)
    if n > 1:
        c_mean = np.mean(cycles)
        s_mean = np.mean(series)
        denom = np.sum((cycles - c_mean) ** 2)
        slope = float(np.sum((cycles - c_mean) * (series - s_mean)) / denom) if denom > 0 else 0.0
    else:
        slope = 0.0

    # 3. Trajectory trend classification
    std_all = float(np.std(series)) if n > 1 else 0.0
    if abs(slope) * n < (0.15 * std_all if std_all > 0 else 1e-4):
        trend = "Stable"
    elif slope > 0:
        trend = "Increasing (Positive Drift)"
    else:
        trend = "Decreasing (Negative Drift)"

    return {
        "sensor": sensor_col,
        "name": SENSOR_METADATA.get(sensor_col, {}).get("name", sensor_col),
        "unit": SENSOR_METADATA.get(sensor_col, {}).get("unit", "-"),
        "n_cycles": n,
        "initial_baseline": baseline_mean,
        "baseline_std": baseline_std,
        "current_value": current_val,
        "delta_abs": delta_abs,
        "delta_pct": delta_pct,
        "overall_mean": float(np.mean(series)),
        "overall_std": std_all,
        "min_value": float(np.min(series)),
        "max_value": float(np.max(series)),
        "slope_per_cycle": slope,
        "trend_direction": trend,
    }


def compute_correlation_matrix(
    df: pd.DataFrame,
    sensor_cols: Sequence[str] | None = None,
) -> pd.DataFrame:
    """Compute Pearson correlation matrix across non-constant sensor channels."""
    if sensor_cols is None:
        sensor_cols = get_informative_sensors(df)
    else:
        sensor_cols = [c for c in sensor_cols if c in df.columns]

    # Filter to sensors with non-trivial standard deviation
    active_cols = []
    for c in sensor_cols:
        s = df[c].dropna()
        if len(s) > 1 and s.std() > 1e-6:
            active_cols.append(c)

    if not active_cols:
        return pd.DataFrame()

    corr_df = df[active_cols].corr(method="pearson").fillna(0.0)
    return corr_df


def compute_rolling_statistics(
    df: pd.DataFrame,
    sensor_col: str,
    window: int = 15,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Compute causal trailing rolling mean and standard deviation bands.
    
    Returns (cycles, raw_values, rolling_mean, rolling_std).
    """
    sorted_df = df.sort_values(CYCLE_COLUMN).reset_index(drop=True)
    cycles = sorted_df[CYCLE_COLUMN].to_numpy(dtype=int)
    raw = sorted_df[sensor_col].to_numpy(dtype=float)

    s = pd.Series(raw)
    roll = s.rolling(window=max(2, window), min_periods=1)
    r_mean = roll.mean().to_numpy()
    r_std = roll.std().fillna(0.0).to_numpy()

    return cycles, raw, r_mean, r_std


def compute_first_difference(
    df: pd.DataFrame,
    sensor_col: str,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Compute 1st-derivative step difference (ΔX_t = X_t - X_{t-1}) and smoothed velocity.
    
    Returns (cycles, raw_diff, smoothed_diff).
    """
    sorted_df = df.sort_values(CYCLE_COLUMN).reset_index(drop=True)
    cycles = sorted_df[CYCLE_COLUMN].to_numpy(dtype=int)
    raw = sorted_df[sensor_col].to_numpy(dtype=float)

    diff = np.diff(raw, prepend=raw[0])
    diff_series = pd.Series(diff)
    smooth_diff = diff_series.rolling(window=5, min_periods=1).mean().to_numpy()

    return cycles, diff, smooth_diff


def compute_phase_space_data(
    df: pd.DataFrame,
    sensor_x: str,
    sensor_y: str,
) -> dict[str, np.ndarray]:
    """Extract 2D phase-space coordinate arrays for dynamic state exploration."""
    sorted_df = df.sort_values(CYCLE_COLUMN).reset_index(drop=True)
    return {
        "cycles": sorted_df[CYCLE_COLUMN].to_numpy(dtype=int),
        "x": sorted_df[sensor_x].to_numpy(dtype=float),
        "y": sorted_df[sensor_y].to_numpy(dtype=float),
    }


def get_engine_comparison_summary(
    active_df: pd.DataFrame,
    engine_ids: Sequence[int],
    model: Pipeline | None = None,
    calibrator: ConformalCalibrator | None = None,
    target_cycles: dict[int, int] | None = None,
) -> list[dict[str, Any]]:
    """Compute comparative health and conformal RUL metrics across 2-4 engines."""
    if model is None:
        model = load_champion_model()
    if calibrator is None:
        calibrator = load_conformal_calibrator()

    scorecard: list[dict[str, Any]] = []

    for eid in engine_ids:
        edf = active_df.loc[active_df[ID_COLUMN] == eid].sort_values(CYCLE_COLUMN)
        if edf.empty:
            continue

        min_c = int(edf[CYCLE_COLUMN].min())
        max_c = int(edf[CYCLE_COLUMN].max())
        curr_c = target_cycles.get(eid, max_c) if target_cycles else max_c
        curr_c = max(min_c, min(curr_c, max_c))

        pred = predict_engine_cycle(
            trajectory_history=edf,
            engine_id=eid,
            cycle=curr_c,
            confidence_level=0.95,
            model=model,
            calibrator=calibrator,
        )

        scorecard.append({
            "engine_id": int(eid),
            "min_cycle": min_c,
            "max_cycle": max_c,
            "selected_cycle": curr_c,
            "predicted_rul": pred.predicted_rul,
            "lower_90": pred.lower_90,
            "upper_90": pred.upper_90,
            "lower_95": pred.lower_95,
            "upper_95": pred.upper_95,
            "width_95": pred.interval_width,
            "health_category": pred.health_category,
            "health_color": pred.health_color,
            "category_description": pred.category_description,
        })

    return scorecard


def get_multi_engine_trajectories(
    active_df: pd.DataFrame,
    engine_ids: Sequence[int],
    model: Pipeline | None = None,
    calibrator: ConformalCalibrator | None = None,
) -> dict[int, pd.DataFrame]:
    """Compute complete historical RUL prediction trajectories for multiple engines."""
    if model is None:
        model = load_champion_model()
    if calibrator is None:
        calibrator = load_conformal_calibrator()

    trajectories: dict[int, pd.DataFrame] = {}
    for eid in engine_ids:
        edf = active_df.loc[active_df[ID_COLUMN] == eid].sort_values(CYCLE_COLUMN)
        if not edf.empty:
            trajectories[eid] = predict_trajectory_history(
                edf, engine_id=eid, model=model, calibrator=calibrator
            )
    return trajectories


def add_normalized_lifecycle_column(trajectory_df: pd.DataFrame) -> pd.DataFrame:
    """Add a normalized lifecycle percentage column (tau / T_max * 100) to trajectory predictions."""
    df_copy = trajectory_df.copy()
    max_c = float(df_copy[CYCLE_COLUMN].max())
    if max_c > 0:
        df_copy["normalized_lifecycle_pct"] = (df_copy[CYCLE_COLUMN] / max_c) * 100.0
    else:
        df_copy["normalized_lifecycle_pct"] = 0.0
    return df_copy
