"""Descriptive pooled-IQR outlier analysis; observations are never removed."""

from __future__ import annotations

import pandas as pd

from vanguard.analysis.correlations import assign_rul_stages
from vanguard.config import CYCLE_COLUMN, ID_COLUMN, RUL_COLUMN, SENSOR_COLUMNS


def investigate_iqr_outliers(
    frame: pd.DataFrame,
    *,
    multiplier: float = 1.5,
    min_engine_rows: int = 1,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Use pooled sensor IQR bounds and summarize by stage and engine.

    Returns (sensor_summary, stage_summary, engine_summary). A flagged value is
    a statistical candidate only; it is not presumed erroneous or removed.
    """
    if multiplier <= 0 or min_engine_rows < 1:
        raise ValueError("multiplier and min_engine_rows must be positive")
    needed = {ID_COLUMN, CYCLE_COLUMN, RUL_COLUMN, *SENSOR_COLUMNS}
    missing = sorted(needed.difference(frame.columns))
    if missing:
        raise ValueError(f"Frame is missing outlier-analysis columns: {missing}")
    staged = assign_rul_stages(frame).sort_values([ID_COLUMN, CYCLE_COLUMN]).copy()
    sensor_rows: list[dict[str, object]] = []
    stage_rows: list[dict[str, object]] = []
    engine_rows: list[dict[str, object]] = []
    flag_columns: dict[str, pd.Series] = {}
    bounds: dict[str, tuple[float, float]] = {}
    for sensor in SENSOR_COLUMNS:
        values = staged[sensor]
        q1, q3 = values.quantile([0.25, 0.75])
        iqr = q3 - q1
        lower, upper = float(q1 - multiplier * iqr), float(q3 + multiplier * iqr)
        flagged = (values < lower) | (values > upper)
        flag_columns[sensor] = flagged
        bounds[sensor] = (lower, upper)
        sensor_rows.append({
            "sensor": sensor, "q1": float(q1), "q3": float(q3), "iqr": float(iqr),
            "lower_bound": lower, "upper_bound": upper,
            "outlier_count": int(flagged.sum()), "outlier_fraction": float(flagged.mean()),
            "engine_count_with_outlier": int(staged.loc[flagged, ID_COLUMN].nunique()),
        })
        for stage, group in staged.groupby("degradation_stage", sort=False):
            group_flagged = flagged.loc[group.index]
            stage_rows.append({
                "sensor": sensor, "degradation_stage": stage,
                "row_count": len(group), "outlier_count": int(group_flagged.sum()),
                "outlier_fraction": float(group_flagged.mean()),
                "lower_bound": lower, "upper_bound": upper,
            })
        for unit, group in staged.groupby(ID_COLUMN, sort=True):
            if len(group) < min_engine_rows:
                continue
            group_flagged = flagged.loc[group.index]
            engine_rows.append({
                "unit_number": int(unit), "sensor": sensor, "row_count": len(group),
                "outlier_count": int(group_flagged.sum()),
                "outlier_fraction": float(group_flagged.mean()),
                "first_flagged_cycle": (
                    int(group.loc[group_flagged, CYCLE_COLUMN].min()) if group_flagged.any() else pd.NA
                ),
                "last_flagged_cycle": (
                    int(group.loc[group_flagged, CYCLE_COLUMN].max()) if group_flagged.any() else pd.NA
                ),
                "lower_bound": lower, "upper_bound": upper,
            })
    return pd.DataFrame(sensor_rows), pd.DataFrame(stage_rows), pd.DataFrame(engine_rows)

