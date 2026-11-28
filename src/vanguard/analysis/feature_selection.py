"""Training-only sensor, setting, and multicollinearity investigations."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd

from vanguard.config import (
    CYCLE_COLUMN,
    FEATURE_COLUMNS,
    ID_COLUMN,
    OPERATING_SETTING_COLUMNS,
    SENSOR_COLUMNS,
)


def engine_sensor_stability(
    training: pd.DataFrame,
    sensors: Sequence[str] = SENSOR_COLUMNS,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Summarize within-engine sensor spread and trend consistency."""
    _require_columns(training, [ID_COLUMN, CYCLE_COLUMN, *sensors])
    details: list[dict[str, object]] = []
    ordered = training.sort_values([ID_COLUMN, CYCLE_COLUMN])
    for engine_id, engine in ordered.groupby(ID_COLUMN, sort=True):
        ranked_sensors = engine[list(sensors)].rank(method="average").to_numpy(dtype=float)
        ranked_cycles = engine[CYCLE_COLUMN].rank(method="average").to_numpy(dtype=float)
        centered_sensors = ranked_sensors - ranked_sensors.mean(axis=0)
        centered_cycles = ranked_cycles - ranked_cycles.mean()
        denominator = np.sqrt(
            np.square(centered_sensors).sum(axis=0) * np.square(centered_cycles).sum()
        )
        trend_values = np.divide(
            centered_sensors.T @ centered_cycles,
            denominator,
            out=np.full(len(sensors), np.nan, dtype=float),
            where=denominator > 0,
        )
        for sensor in sensors:
            values = engine[sensor]
            sensor_index = list(sensors).index(sensor)
            trend = trend_values[sensor_index]
            details.append({
                ID_COLUMN: int(engine_id),
                "sensor": sensor,
                "engine_mean": float(values.mean()),
                "engine_std_ddof0": float(values.std(ddof=0)),
                "engine_unique_values": int(values.nunique()),
                "spearman_with_cycle": float(trend) if pd.notna(trend) else np.nan,
            })
    per_engine = pd.DataFrame(details)
    summary_rows: list[dict[str, object]] = []
    for sensor, group in per_engine.groupby("sensor", sort=False):
        means = group["engine_mean"]
        spreads = group["engine_std_ddof0"]
        trends = group["spearman_with_cycle"].dropna()
        summary_rows.append({
            "sensor": sensor,
            "engine_count": int(group[ID_COLUMN].nunique()),
            "engines_constant_fraction": float((group["engine_unique_values"] <= 1).mean()),
            "median_engine_mean": float(means.median()),
            "engine_mean_q25": float(means.quantile(0.25)),
            "engine_mean_q75": float(means.quantile(0.75)),
            "median_within_engine_std_ddof0": float(spreads.median()),
            "median_within_engine_spearman_cycle": float(trends.median()) if not trends.empty else np.nan,
            "positive_cycle_trend_fraction": float((trends > 0).mean()) if not trends.empty else np.nan,
            "negative_cycle_trend_fraction": float((trends < 0).mean()) if not trends.empty else np.nan,
        })
    return pd.DataFrame(summary_rows), per_engine


def operating_setting_summary(training: pd.DataFrame) -> pd.DataFrame:
    """Describe setting variation globally and within the training engines."""
    _require_columns(training, [ID_COLUMN, CYCLE_COLUMN, *OPERATING_SETTING_COLUMNS])
    rows: list[dict[str, object]] = []
    for setting in OPERATING_SETTING_COLUMNS:
        values = training[setting]
        within_std = training.groupby(ID_COLUMN, sort=True)[setting].std(ddof=0)
        rows.append({
            "setting": setting,
            "unique_values": int(values.nunique()),
            "mean": float(values.mean()),
            "std_ddof0": float(values.std(ddof=0)),
            "min": float(values.min()),
            "median": float(values.median()),
            "max": float(values.max()),
            "modal_value_share": float(values.value_counts(normalize=True).iloc[0]),
            "constant_globally": bool(values.nunique() <= 1),
            "engines_with_within_engine_variation_fraction": float((within_std > 0).mean()),
            "median_within_engine_std_ddof0": float(within_std.median()),
        })
    return pd.DataFrame(rows)


def setting_sensor_relationships(training: pd.DataFrame) -> pd.DataFrame:
    """Compare pooled and per-engine setting/sensor Pearson relationships."""
    _require_columns(training, [ID_COLUMN, *OPERATING_SETTING_COLUMNS, *SENSOR_COLUMNS])
    rows: list[dict[str, object]] = []
    pair_values: dict[tuple[str, str], list[float]] = {
        (setting, sensor): []
        for setting in OPERATING_SETTING_COLUMNS
        for sensor in SENSOR_COLUMNS
    }
    selected = [*OPERATING_SETTING_COLUMNS, *SENSOR_COLUMNS]
    for _, engine in training.groupby(ID_COLUMN, sort=True):
        matrix = engine[selected].corr(method="pearson")
        for setting in OPERATING_SETTING_COLUMNS:
            for sensor in SENSOR_COLUMNS:
                value = matrix.loc[setting, sensor]
                if pd.notna(value):
                    pair_values[(setting, sensor)].append(float(value))

    for setting in OPERATING_SETTING_COLUMNS:
        for sensor in SENSOR_COLUMNS:
            per_engine = pair_values[(setting, sensor)]
            pooled = training[setting].corr(training[sensor])
            n_positive = sum(value > 0 for value in per_engine)
            n_negative = sum(value < 0 for value in per_engine)
            count = len(per_engine)
            rows.append({
                "setting": setting,
                "sensor": sensor,
                "pooled_pearson_r": float(pooled) if pd.notna(pooled) else np.nan,
                "valid_engine_count": count,
                "median_within_engine_pearson_r": float(np.median(per_engine)) if count else np.nan,
                "positive_engine_fraction": n_positive / count if count else np.nan,
                "negative_engine_fraction": n_negative / count if count else np.nan,
            })
    return pd.DataFrame(rows)


def feature_correlation_and_vif(
    training: pd.DataFrame,
    features: Sequence[str] = FEATURE_COLUMNS,
    *,
    correlation_threshold: float = 0.95,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Return variable-feature correlations, strong pairs, and descriptive VIFs.

    Constant features are identified and excluded from VIF because their
    correlation and variance inflation are undefined. VIF uses standardized
    training rows and ordinary least squares; it is a collinearity diagnostic,
    not a feature-selection rule.
    """
    if not 0.0 < correlation_threshold <= 1.0:
        raise ValueError("correlation_threshold must be in (0, 1]")
    _require_columns(training, features)
    if training.empty or training[list(features)].isna().any().any():
        raise ValueError("Training feature data must be non-empty and complete")
    variable = [feature for feature in features if training[feature].nunique() > 1]
    correlation = training[variable].corr(method="pearson")

    pairs: list[dict[str, object]] = []
    for index, left in enumerate(variable):
        for right in variable[index + 1:]:
            value = float(correlation.loc[left, right])
            if abs(value) >= correlation_threshold:
                pairs.append({"feature_1": left, "feature_2": right, "pearson_r": value, "absolute_pearson_r": abs(value)})
    pairs.sort(key=lambda row: row["absolute_pearson_r"], reverse=True)

    values = training[variable].to_numpy(dtype=float)
    means = values.mean(axis=0)
    scales = values.std(axis=0, ddof=0)
    standardized = (values - means) / scales
    vif_rows: list[dict[str, object]] = []
    for index, feature in enumerate(variable):
        target = standardized[:, index]
        predictors = np.delete(standardized, index, axis=1)
        coefficients, *_ = np.linalg.lstsq(predictors, target, rcond=None)
        residual = target - predictors @ coefficients
        r_squared = float(1.0 - np.dot(residual, residual) / np.dot(target, target))
        r_squared = min(max(r_squared, 0.0), 1.0)
        vif = float("inf") if r_squared >= 1.0 - 1e-12 else 1.0 / (1.0 - r_squared)
        vif_rows.append({"feature": feature, "r_squared_from_other_features": r_squared, "vif": vif})
    return correlation, pd.DataFrame(pairs), pd.DataFrame(vif_rows).sort_values("vif", ascending=False).reset_index(drop=True)


def top_feature_correlations(
    frame: pd.DataFrame,
    features: Sequence[str],
    *,
    threshold: float = 0.98,
    max_pairs: int = 100,
) -> pd.DataFrame:
    """Return the strongest pairwise correlations among supplied features."""
    if not 0.0 < threshold <= 1.0:
        raise ValueError("threshold must be in (0, 1]")
    if max_pairs < 1:
        raise ValueError("max_pairs must be positive")
    _require_columns(frame, features)
    variable = [feature for feature in features if frame[feature].nunique() > 1]
    if len(variable) < 2:
        return pd.DataFrame(columns=["feature_1", "feature_2", "pearson_r", "absolute_pearson_r"])
    correlation = frame[variable].corr(method="pearson").to_numpy()
    row_index, column_index = np.triu_indices(len(variable), k=1)
    values = correlation[row_index, column_index]
    selected = np.flatnonzero(np.abs(values) >= threshold)
    pairs = pd.DataFrame({
        "feature_1": [variable[row_index[index]] for index in selected],
        "feature_2": [variable[column_index[index]] for index in selected],
        "pearson_r": values[selected],
        "absolute_pearson_r": np.abs(values[selected]),
    })
    return pairs.sort_values("absolute_pearson_r", ascending=False).head(max_pairs).reset_index(drop=True)


def temporal_missingness_summary(frame: pd.DataFrame) -> pd.DataFrame:
    """Count missing engineered values by derived-feature family."""
    derived = [column for column in frame if "__" in column]
    rows = []
    for column in derived:
        if "__diff_" in column:
            family, window = "first_difference", None
        elif "__rolling_" in column:
            parts = column.split("__")
            family = parts[1].removeprefix("rolling_")
            window = int(parts[2].removeprefix("w"))
        else:
            family, window = "other", None
        rows.append({
            "feature": column,
            "feature_family": family,
            "window_cycles": window,
            "missing_count": int(frame[column].isna().sum()),
            "missing_fraction": float(frame[column].isna().mean()),
        })
    return pd.DataFrame(rows)


def _require_columns(frame: pd.DataFrame, columns: Sequence[str]) -> None:
    missing = [column for column in columns if column not in frame]
    if missing:
        raise ValueError(f"Frame is missing analysis columns: {missing}")
