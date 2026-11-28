"""Data service layer for the VANGUARD Streamlit application.

Provides safe loading, validation, and slicing of turbofan telemetry datasets
without modifying underlying research data files or exposing test labels.
"""

from __future__ import annotations

import io
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from vanguard.config import (
    CYCLE_COLUMN,
    ID_COLUMN,
    OPERATING_SETTING_COLUMNS,
    PROJECT_ROOT,
    RAW_CMAPSS_DIR,
    SENSOR_COLUMNS,
)
from vanguard.data.loader import load_cmapss_file

REQUIRED_RAW_COLUMNS = [ID_COLUMN, CYCLE_COLUMN, *OPERATING_SETTING_COLUMNS, *SENSOR_COLUMNS]


def load_default_test_telemetry() -> pd.DataFrame:
    """Load the official NASA C-MAPSS FD001 test telemetry using project loaders."""
    test_path = RAW_CMAPSS_DIR / "test_FD001.txt"
    if not test_path.exists():
        raise FileNotFoundError(f"Official test telemetry file missing: {test_path}")
    df = load_cmapss_file(test_path)
    return df


def get_fleet_summary(df: pd.DataFrame) -> dict[str, Any]:
    """Compute summary statistics for the active fleet dataset."""
    engine_ids = sorted(df[ID_COLUMN].unique().tolist())
    total_engines = len(engine_ids)
    total_cycles = len(df)
    cycle_lengths = df.groupby(ID_COLUMN)[CYCLE_COLUMN].max()
    return {
        "total_engines": total_engines,
        "total_observations": total_cycles,
        "engine_ids": engine_ids,
        "min_trajectory_length": int(cycle_lengths.min()),
        "max_trajectory_length": int(cycle_lengths.max()),
        "median_trajectory_length": float(cycle_lengths.median()),
    }


def get_engine_trajectory(df: pd.DataFrame, engine_id: int) -> pd.DataFrame:
    """Extract and sort the complete observed trajectory for a specific engine."""
    engine_data = df.loc[df[ID_COLUMN] == engine_id].sort_values(CYCLE_COLUMN).copy()
    if engine_data.empty:
        raise ValueError(f"Engine ID {engine_id} not found in active dataset.")
    return engine_data.reset_index(drop=True)


def get_trajectory_up_to_cycle(df: pd.DataFrame, engine_id: int, cycle: int) -> pd.DataFrame:
    """Extract observed history for an engine strictly up to the selected cycle.
    
    Guarantees no future-cycle leakage by filtering time_in_cycles <= cycle.
    """
    full_trajectory = get_engine_trajectory(df, engine_id)
    sliced = full_trajectory.loc[full_trajectory[CYCLE_COLUMN] <= cycle].copy()
    if sliced.empty:
        raise ValueError(f"No observations available for engine {engine_id} at or before cycle {cycle}.")
    return sliced.reset_index(drop=True)


def validate_custom_telemetry(file_content: bytes | str | pd.DataFrame) -> tuple[bool, pd.DataFrame | None, str | None]:
    """Validate user-uploaded telemetry data against C-MAPSS raw schema requirements.
    
    Returns:
        (is_valid, parsed_dataframe, error_message)
    """
    try:
        if isinstance(file_content, pd.DataFrame):
            df = file_content.copy()
        elif isinstance(file_content, bytes):
            # Attempt to decode CSV or whitespace-delimited table
            text = file_content.decode("utf-8")
            try:
                df = pd.read_csv(io.StringIO(text))
            except Exception:
                df = pd.read_csv(io.StringIO(text), sep=r"\s+", header=None)
        elif isinstance(file_content, str):
            try:
                df = pd.read_csv(io.StringIO(file_content))
            except Exception:
                df = pd.read_csv(io.StringIO(file_content), sep=r"\s+", header=None)
        else:
            return False, None, f"Unsupported file content type: {type(file_content)}"

        # If loaded without headers and shape has 26 columns, map standard names
        if df.shape[1] == len(REQUIRED_RAW_COLUMNS) and list(df.columns) != REQUIRED_RAW_COLUMNS:
            # Check if columns are integer indices or string numbers
            if all(isinstance(c, (int, np.integer)) for c in df.columns) or all(str(c).isdigit() for c in df.columns):
                df.columns = REQUIRED_RAW_COLUMNS

        # Check required columns
        missing = [col for col in REQUIRED_RAW_COLUMNS if col not in df.columns]
        if missing:
            return False, None, f"Missing required raw telemetry columns: {missing[:5]}"

        # Check numeric types
        for col in REQUIRED_RAW_COLUMNS:
            if not pd.api.types.is_numeric_dtype(df[col]):
                return False, None, f"Column '{col}' must contain numeric data."

        # Check for NaN / Inf
        if df[REQUIRED_RAW_COLUMNS].isna().any().any():
            return False, None, "Uploaded telemetry contains missing (NaN) values."
        if not np.isfinite(df[REQUIRED_RAW_COLUMNS].to_numpy()).all():
            return False, None, "Uploaded telemetry contains infinite (Inf) values."

        # Check engine and cycle semantics
        df[ID_COLUMN] = df[ID_COLUMN].astype(int)
        df[CYCLE_COLUMN] = df[CYCLE_COLUMN].astype(int)

        if (df[CYCLE_COLUMN] <= 0).any():
            return False, None, "Operating cycle numbers must be positive integers (> 0)."

        # Check for duplicate engine-cycle rows
        duplicates = df.duplicated(subset=[ID_COLUMN, CYCLE_COLUMN])
        if duplicates.any():
            return False, None, f"Found {duplicates.sum()} duplicate engine-cycle observations."

        # Sort cleanly
        df = df.sort_values([ID_COLUMN, CYCLE_COLUMN]).reset_index(drop=True)
        return True, df, None

    except Exception as exc:
        return False, None, f"Telemetry parsing error: {str(exc)}"
