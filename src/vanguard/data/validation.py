"""Schema and integrity validation for C-MAPSS engine trajectories."""

from __future__ import annotations

import numpy as np
import pandas as pd

from vanguard.config import BASE_COLUMNS, CYCLE_COLUMN, ID_COLUMN, SENSOR_COLUMNS


def validate_engine_frame(
    frame: pd.DataFrame,
    *,
    allow_extra_columns: bool = True,
) -> None:
    """Raise ``ValueError`` when an engine trajectory frame is malformed."""
    if not isinstance(frame, pd.DataFrame) or frame.empty:
        raise ValueError("Engine data must be a non-empty pandas DataFrame")
    if frame.columns.duplicated().any():
        raise ValueError("Column names must be unique")

    missing = [column for column in BASE_COLUMNS if column not in frame.columns]
    if missing:
        raise ValueError(f"Missing required C-MAPSS columns: {missing}")
    extra = [column for column in frame.columns if column not in BASE_COLUMNS]
    if extra and not allow_extra_columns:
        raise ValueError(f"Unexpected columns in raw C-MAPSS data: {extra}")

    numeric = frame.select_dtypes(include=[np.number]).columns
    if len(numeric) != len(frame.columns):
        non_numeric = [column for column in frame.columns if column not in numeric]
        raise ValueError(f"All C-MAPSS columns must be numeric: {non_numeric}")
    if frame.isna().any().any():
        counts = frame.columns[frame.isna().any()].tolist()
        raise ValueError(f"Missing values found in columns: {counts}")
    if not np.isfinite(frame.to_numpy(dtype=float)).all():
        raise ValueError("C-MAPSS data contains non-finite values")

    for column in (ID_COLUMN, CYCLE_COLUMN):
        values = frame[column].to_numpy(dtype=float)
        if (values <= 0).any() or not np.equal(values, np.floor(values)).all():
            raise ValueError(f"{column} must contain positive integer values")

    if frame.duplicated([ID_COLUMN, CYCLE_COLUMN]).any():
        raise ValueError("Duplicate engine/cycle keys found")

    for unit, group in frame.groupby(ID_COLUMN, sort=False):
        cycles = np.sort(group[CYCLE_COLUMN].to_numpy(dtype=int))
        if cycles.size > 1 and not np.all(np.diff(cycles) == 1):
            raise ValueError(f"Engine {unit} has missing or repeated cycle indices")


def validate_rul_reference(
    values: pd.Series | np.ndarray | list[float],
    *,
    expected_engines: int | None = None,
) -> None:
    """Validate the official FD001 test RUL vector."""
    array = np.asarray(values, dtype=float).reshape(-1)
    if array.size == 0:
        raise ValueError("RUL reference must contain at least one value")
    if not np.isfinite(array).all():
        raise ValueError("RUL reference contains non-finite values")
    if (array < 0).any() or not np.equal(array, np.floor(array)).all():
        raise ValueError("RUL reference must contain non-negative integer cycles")
    if expected_engines is not None and array.size != expected_engines:
        raise ValueError(
            f"RUL reference has {array.size} values for {expected_engines} test engines"
        )


def dataset_quality_summary(frame: pd.DataFrame) -> dict[str, object]:
    """Return descriptive data-quality counts without modifying ``frame``."""
    validate_engine_frame(frame)
    lengths = frame.groupby(ID_COLUMN)[CYCLE_COLUMN].size()
    sensor_values = frame[SENSOR_COLUMNS]
    return {
        "rows": int(len(frame)),
        "columns": int(frame.shape[1]),
        "engine_count": int(frame[ID_COLUMN].nunique()),
        "cycle_min": int(frame[CYCLE_COLUMN].min()),
        "cycle_max": int(frame[CYCLE_COLUMN].max()),
        "trajectory_length_min": int(lengths.min()),
        "trajectory_length_median": float(lengths.median()),
        "trajectory_length_max": int(lengths.max()),
        "missing_cells": int(frame.isna().sum().sum()),
        "duplicate_rows": int(frame.duplicated().sum()),
        "duplicate_engine_cycle_keys": int(frame.duplicated([ID_COLUMN, CYCLE_COLUMN]).sum()),
        "sensor_count": int(len(SENSOR_COLUMNS)),
        "constant_sensors": sensor_values.columns[sensor_values.nunique() <= 1].tolist(),
        "dtypes": {column: str(dtype) for column, dtype in frame.dtypes.items()},
    }


def sensor_variability_report(frame: pd.DataFrame) -> pd.DataFrame:
    """Summarize sensor variability; near-constant means >=99.5% modal share."""
    validate_engine_frame(frame)
    rows: list[dict[str, object]] = []
    for sensor in SENSOR_COLUMNS:
        values = frame[sensor]
        modal_share = float(values.value_counts(normalize=True, dropna=False).iloc[0])
        rows.append(
            {
                "sensor": sensor,
                "unique_values": int(values.nunique()),
                "mean": float(values.mean()),
                "std": float(values.std(ddof=0)),
                "min": float(values.min()),
                "max": float(values.max()),
                "modal_value_share": modal_share,
                "constant": bool(values.nunique() <= 1),
                "near_constant_99_5pct": bool(values.nunique() > 1 and modal_share >= 0.995),
            }
        )
    return pd.DataFrame(rows)
