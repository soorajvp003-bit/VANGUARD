"""Training and test RUL target construction."""

from __future__ import annotations

import numpy as np
import pandas as pd

from vanguard.config import CYCLE_COLUMN, ID_COLUMN, RUL_COLUMN
from vanguard.data.validation import validate_engine_frame, validate_rul_reference


def add_training_rul(frame: pd.DataFrame, *, column: str = RUL_COLUMN) -> pd.DataFrame:
    """Add uncapped run-to-failure RUL labels to a copy of training data."""
    validate_engine_frame(frame)
    result = frame.copy()
    terminal_cycle = result.groupby(ID_COLUMN)[CYCLE_COLUMN].transform("max")
    result[column] = (terminal_cycle - result[CYCLE_COLUMN]).astype("int64")
    return result


def add_test_rul(
    frame: pd.DataFrame,
    final_observed_rul: pd.Series | np.ndarray | list[int],
    *,
    column: str = RUL_COLUMN,
) -> pd.DataFrame:
    """Reconstruct per-row test RUL from official final-cycle references."""
    validate_engine_frame(frame)
    validate_rul_reference(final_observed_rul, expected_engines=frame[ID_COLUMN].nunique())
    engines = sorted(frame[ID_COLUMN].unique())
    references = np.asarray(final_observed_rul, dtype=np.int64).reshape(-1)
    reference_by_engine = dict(zip(engines, references, strict=True))

    result = frame.copy()
    last_observed_cycle = result.groupby(ID_COLUMN)[CYCLE_COLUMN].transform("max")
    final_rul = result[ID_COLUMN].map(reference_by_engine)
    result[column] = (last_observed_cycle + final_rul - result[CYCLE_COLUMN]).astype("int64")

    observed_final = result.loc[result[CYCLE_COLUMN] == last_observed_cycle, [ID_COLUMN, column]]
    expected_final = pd.Series(reference_by_engine, name=column).sort_index()
    actual_final = observed_final.set_index(ID_COLUMN)[column].sort_index()
    if not actual_final.equals(expected_final):
        raise ValueError("Reconstructed final-cycle RUL does not match the official reference")
    return result


def add_capped_rul(
    frame: pd.DataFrame,
    *,
    cap: int,
    source_column: str = RUL_COLUMN,
    output_column: str = "RUL_capped",
) -> pd.DataFrame:
    """Add an optional capped target while preserving the original RUL column."""
    if cap <= 0 or int(cap) != cap:
        raise ValueError("RUL cap must be a positive integer number of cycles")
    if source_column not in frame.columns:
        raise ValueError(f"Missing RUL source column: {source_column}")
    if (frame[source_column] < 0).any():
        raise ValueError("RUL values must be non-negative")
    result = frame.copy()
    result[output_column] = result[source_column].clip(upper=cap).astype("int64")
    return result
