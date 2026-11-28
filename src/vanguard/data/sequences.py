"""Leakage-safe window construction for already separated engine partitions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np
import pandas as pd

from vanguard.config import CYCLE_COLUMN, ID_COLUMN, RUL_COLUMN


@dataclass(frozen=True)
class SequenceBatch:
    """Arrays and row-alignment metadata produced from one partition."""

    inputs: np.ndarray
    targets: np.ndarray
    metadata: pd.DataFrame
    feature_columns: tuple[str, ...]
    target_column: str
    window_size: int
    prediction_horizon: int
    stride: int


@dataclass(frozen=True)
class SequencePartitions:
    """Training and validation batches constructed independently by engine."""

    training: SequenceBatch
    validation: SequenceBatch


def generate_sequences(
    frame: pd.DataFrame,
    *,
    feature_columns: Sequence[str],
    target_column: str = RUL_COLUMN,
    window_size: int = 30,
    prediction_horizon: int = 0,
    stride: int = 1,
) -> SequenceBatch:
    """Generate ordered sliding windows within each engine trajectory.

    The target row is ``prediction_horizon`` cycles after the last input row.
    Horizon zero labels the last observed input cycle. Windows are built from
    this frame only, so callers must split engine IDs before calling this API.
    """
    features = tuple(feature_columns)
    if not features or len(set(features)) != len(features):
        raise ValueError("feature_columns must be a non-empty sequence of unique names")
    if window_size < 1 or prediction_horizon < 0 or stride < 1:
        raise ValueError("window_size/stride must be positive and horizon non-negative")
    if target_column in features or ID_COLUMN in features or CYCLE_COLUMN in features:
        raise ValueError("Input features cannot include target, engine ID, or cycle columns")
    required = {ID_COLUMN, CYCLE_COLUMN, target_column, *features}
    missing = sorted(required.difference(frame.columns))
    if missing:
        raise ValueError(f"Frame is missing sequence columns: {missing}")
    if frame.empty or frame[list(features)].isna().any().any() or frame[target_column].isna().any():
        raise ValueError("Sequence input and target data must be non-empty and complete")
    if not np.isfinite(frame[list(features)].to_numpy(dtype=float)).all():
        raise ValueError("Sequence features contain non-finite values")
    if not np.isfinite(frame[target_column].to_numpy(dtype=float)).all():
        raise ValueError("Sequence targets contain non-finite values")

    input_windows: list[np.ndarray] = []
    target_values: list[float] = []
    metadata_rows: list[dict[str, int]] = []
    ordered = frame.sort_values([ID_COLUMN, CYCLE_COLUMN])
    for unit, group in ordered.groupby(ID_COLUMN, sort=True):
        cycles = group[CYCLE_COLUMN].to_numpy(dtype=np.int64)
        if len(cycles) > 1 and not np.all(np.diff(cycles) == 1):
            raise ValueError(f"Engine {unit} cycles must be contiguous and increasing")
        values = group.loc[:, features].to_numpy(dtype=np.float64)
        targets = group[target_column].to_numpy(dtype=np.float64)
        last_start = len(group) - window_size - prediction_horizon
        for start in range(0, last_start + 1, stride):
            input_end = start + window_size - 1
            target_pos = input_end + prediction_horizon
            input_windows.append(values[start : input_end + 1])
            target_values.append(float(targets[target_pos]))
            metadata_rows.append({
                ID_COLUMN: int(unit),
                "input_start_cycle": int(cycles[start]),
                "input_end_cycle": int(cycles[input_end]),
                "target_cycle": int(cycles[target_pos]),
                "input_last_row_position": int(input_end),
                "target_rul": float(targets[target_pos]),
            })
    shape = (0, window_size, len(features))
    x = np.stack(input_windows) if input_windows else np.empty(shape, dtype=np.float64)
    y = np.asarray(target_values, dtype=np.float64)
    metadata = pd.DataFrame(metadata_rows, columns=[
        ID_COLUMN, "input_start_cycle", "input_end_cycle", "target_cycle",
        "input_last_row_position", "target_rul",
    ])
    return SequenceBatch(
        inputs=x, targets=y, metadata=metadata, feature_columns=features,
        target_column=target_column, window_size=window_size,
        prediction_horizon=prediction_horizon, stride=stride,
    )


def generate_train_validation_sequences(
    training_frame: pd.DataFrame,
    validation_frame: pd.DataFrame,
    **sequence_options: object,
) -> SequencePartitions:
    """Check engine isolation, then create windows independently per partition."""
    if ID_COLUMN not in training_frame or ID_COLUMN not in validation_frame:
        raise ValueError("Both partitions must contain engine IDs")
    training_ids = set(training_frame[ID_COLUMN].unique())
    validation_ids = set(validation_frame[ID_COLUMN].unique())
    overlap = sorted(training_ids.intersection(validation_ids))
    if overlap:
        raise ValueError(f"Training and validation engines overlap: {overlap}")
    return SequencePartitions(
        training=generate_sequences(training_frame, **sequence_options),
        validation=generate_sequences(validation_frame, **sequence_options),
    )

