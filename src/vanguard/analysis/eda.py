"""Reusable descriptive EDA summaries for engine-level degradation data."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd

from vanguard.config import CYCLE_COLUMN, ID_COLUMN, RUL_COLUMN, SENSOR_COLUMNS


def engine_lifecycle_summary(frame: pd.DataFrame) -> pd.DataFrame:
    """Return one lifecycle row per engine without using test RUL labels."""
    required = {ID_COLUMN, CYCLE_COLUMN}
    missing = sorted(required.difference(frame.columns))
    if missing:
        raise ValueError(f"Frame is missing lifecycle columns: {missing}")
    if frame.empty:
        raise ValueError("Lifecycle data must not be empty")
    summary = frame.groupby(ID_COLUMN, sort=True).agg(
        first_cycle=(CYCLE_COLUMN, "min"),
        last_cycle=(CYCLE_COLUMN, "max"),
        observation_count=(CYCLE_COLUMN, "size"),
        unique_cycles=(CYCLE_COLUMN, "nunique"),
    ).reset_index()
    summary["trajectory_length"] = summary["last_cycle"] - summary["first_cycle"] + 1
    return summary


def sensor_descriptive_summary(
    frame: pd.DataFrame,
    sensors: Sequence[str] = SENSOR_COLUMNS,
) -> pd.DataFrame:
    """Summarize sensor spread and exact/zero-IQR low-variation indicators.

    Raw standard deviations are reported per channel but are not ranked across
    channels because sensor units and scales differ.
    """
    missing = [sensor for sensor in sensors if sensor not in frame.columns]
    if missing:
        raise ValueError(f"Frame is missing sensor columns: {missing}")
    if frame.empty:
        raise ValueError("Sensor data must not be empty")
    rows: list[dict[str, object]] = []
    for sensor in sensors:
        values = frame[sensor]
        unique_values = int(values.nunique(dropna=False))
        q1, median, q3 = values.quantile([0.25, 0.5, 0.75])
        modal_share = float(values.value_counts(normalize=True, dropna=False).iloc[0])
        iqr = float(q3 - q1)
        rows.append({
            "sensor": sensor,
            "observation_count": int(values.size),
            "unique_values": unique_values,
            "mean": float(values.mean()),
            "std_ddof0": float(values.std(ddof=0)),
            "variance_ddof0": float(values.var(ddof=0)),
            "min": float(values.min()),
            "q1": float(q1),
            "median": float(median),
            "q3": float(q3),
            "iqr": iqr,
            "max": float(values.max()),
            "modal_value_share": modal_share,
            "constant": unique_values <= 1,
            "zero_iqr_nonconstant": unique_values > 1 and iqr == 0.0,
        })
    result = pd.DataFrame(rows)
    result["low_variation_candidate"] = result["zero_iqr_nonconstant"]
    return result


def sensor_cycle_trends(
    frame: pd.DataFrame,
    sensors: Sequence[str] = SENSOR_COLUMNS,
    *,
    endpoint_fraction: float = 0.2,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Summarize per-engine cycle trends and first/last trajectory segments."""
    if not 0.0 < endpoint_fraction <= 0.5:
        raise ValueError("endpoint_fraction must be in (0, 0.5]")
    missing = [column for column in [ID_COLUMN, CYCLE_COLUMN, *sensors] if column not in frame]
    if missing:
        raise ValueError(f"Frame is missing trend columns: {missing}")
    ordered = frame.sort_values([ID_COLUMN, CYCLE_COLUMN])
    per_engine: list[dict[str, object]] = []
    for unit, group in ordered.groupby(ID_COLUMN, sort=True):
        n = max(1, int(len(group) * endpoint_fraction))
        for sensor in sensors:
            values = group[sensor]
            early_mean = float(values.iloc[:n].mean())
            late_mean = float(values.iloc[-n:].mean())
            correlation = values.corr(group[CYCLE_COLUMN], method="spearman")
            per_engine.append({
                ID_COLUMN: int(unit),
                "sensor": sensor,
                "observation_count": len(group),
                "early_mean": early_mean,
                "late_mean": late_mean,
                "late_minus_early": late_mean - early_mean,
                "spearman_sensor_cycle": float(correlation) if pd.notna(correlation) else np.nan,
            })
    engine_table = pd.DataFrame(per_engine)
    summaries = []
    for sensor, group in engine_table.groupby("sensor", sort=False):
        delta = group["late_minus_early"]
        correlations = group["spearman_sensor_cycle"].dropna()
        summaries.append({
            "sensor": sensor,
            "engine_count": int(group[ID_COLUMN].nunique()),
            "median_early_mean": float(group["early_mean"].median()),
            "median_late_mean": float(group["late_mean"].median()),
            "median_late_minus_early": float(delta.median()),
            "engines_increasing_fraction": float((delta > 0).mean()),
            "median_within_engine_spearman_cycle": (
                float(correlations.median()) if not correlations.empty else np.nan
            ),
        })
    return pd.DataFrame(summaries), engine_table


def sensor_rul_relationships(
    frame: pd.DataFrame,
    sensors: Sequence[str] = SENSOR_COLUMNS,
    *,
    rul_column: str = RUL_COLUMN,
) -> pd.DataFrame:
    """Compare pooled and per-engine Spearman association with training RUL."""
    required = {ID_COLUMN, rul_column, *sensors}
    missing = sorted(required.difference(frame.columns))
    if missing:
        raise ValueError(f"Frame is missing RUL-analysis columns: {missing}")
    if frame.empty or frame[rul_column].isna().any():
        raise ValueError("RUL relationship data must be non-empty and complete")
    rows: list[dict[str, object]] = []
    for sensor in sensors:
        correlations: list[float] = []
        for _, group in frame.groupby(ID_COLUMN, sort=True):
            correlation = group[sensor].corr(group[rul_column], method="spearman")
            if pd.notna(correlation):
                correlations.append(float(correlation))
        pooled = frame[sensor].corr(frame[rul_column], method="spearman")
        positive = sum(value > 0 for value in correlations)
        negative = sum(value < 0 for value in correlations)
        count = len(correlations)
        rows.append({
            "sensor": sensor,
            "pooled_spearman_with_rul": float(pooled) if pd.notna(pooled) else np.nan,
            "valid_engine_count": count,
            "median_within_engine_spearman_with_rul": (
                float(np.median(correlations)) if count else np.nan
            ),
            "positive_engine_fraction": positive / count if count else np.nan,
            "negative_engine_fraction": negative / count if count else np.nan,
            "direction_consistency": max(positive, negative) / count if count else np.nan,
            "absolute_median_within_engine_spearman": (
                abs(float(np.median(correlations))) if count else np.nan
            ),
        })
    return pd.DataFrame(rows).sort_values(
        ["absolute_median_within_engine_spearman", "direction_consistency"],
        ascending=[False, False],
        na_position="last",
    ).reset_index(drop=True)


def normalized_lifecycle_profiles(
    frame: pd.DataFrame,
    sensors: Sequence[str],
    *,
    bins: int = 20,
) -> pd.DataFrame:
    """Aggregate sensor profiles with equal engine weight over normalized life."""
    if bins < 2:
        raise ValueError("bins must be at least 2")
    missing = [column for column in [ID_COLUMN, CYCLE_COLUMN, *sensors] if column not in frame]
    if missing:
        raise ValueError(f"Frame is missing lifecycle profile columns: {missing}")
    engine_bins: list[pd.DataFrame] = []
    for unit, group in frame.sort_values([ID_COLUMN, CYCLE_COLUMN]).groupby(ID_COLUMN, sort=True):
        first, last = group[CYCLE_COLUMN].min(), group[CYCLE_COLUMN].max()
        if last == first:
            normalized = np.zeros(len(group), dtype=float)
        else:
            normalized = ((group[CYCLE_COLUMN].to_numpy(dtype=float) - first) / (last - first))
        bin_ids = np.minimum((normalized * bins).astype(int), bins - 1)
        temp = group.loc[:, list(sensors)].copy()
        temp["life_bin"] = bin_ids
        per_engine = temp.groupby("life_bin", as_index=False)[list(sensors)].mean()
        per_engine[ID_COLUMN] = int(unit)
        engine_bins.append(per_engine)
    combined = pd.concat(engine_bins, ignore_index=True)
    rows: list[dict[str, object]] = []
    for life_bin, group in combined.groupby("life_bin", sort=True):
        for sensor in sensors:
            values = group[sensor]
            rows.append({
                "life_bin": int(life_bin),
                "normalized_life_midpoint": (float(life_bin) + 0.5) / bins,
                "sensor": sensor,
                "engine_count": int(values.notna().sum()),
                "median_engine_mean": float(values.median()),
                "q25_engine_mean": float(values.quantile(0.25)),
                "q75_engine_mean": float(values.quantile(0.75)),
            })
    return pd.DataFrame(rows)

