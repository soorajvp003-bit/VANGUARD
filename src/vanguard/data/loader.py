"""Readers for the whitespace-delimited NASA C-MAPSS benchmark files."""

from pathlib import Path

import pandas as pd

from vanguard.config import BASE_COLUMNS, DATASET_SUBSET, RAW_CMAPSS_DIR
from vanguard.data.validation import validate_engine_frame, validate_rul_reference


def load_cmapss_file(
    path: str | Path,
    *,
    validate: bool = True,
    allow_extra_columns: bool = False,
) -> pd.DataFrame:
    """Load one C-MAPSS trajectory file without changing the source file."""
    source = Path(path)
    if not source.is_file():
        raise FileNotFoundError(f"C-MAPSS file not found: {source}")

    frame = pd.read_csv(source, sep=r"\s+", header=None, engine="python")
    if frame.shape[1] != len(BASE_COLUMNS):
        raise ValueError(
            f"Expected {len(BASE_COLUMNS)} columns in {source.name}, "
            f"found {frame.shape[1]}"
        )
    frame.columns = BASE_COLUMNS
    if validate:
        validate_engine_frame(frame, allow_extra_columns=allow_extra_columns)
    return frame


def load_rul_reference(path: str | Path) -> pd.Series:
    """Load the official one-value-per-test-engine RUL reference."""
    source = Path(path)
    if not source.is_file():
        raise FileNotFoundError(f"C-MAPSS RUL reference not found: {source}")
    values = pd.read_csv(source, sep=r"\s+", header=None, engine="python").iloc[:, 0]
    values.name = "final_observed_rul"
    validate_rul_reference(values)
    return values


def load_fd001(data_dir: str | Path | None = None) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series]:
    """Load FD001 train, test, and official final-cycle RUL reference."""
    root = Path(data_dir) if data_dir is not None else RAW_CMAPSS_DIR
    train = load_cmapss_file(root / f"train_{DATASET_SUBSET}.txt")
    test = load_cmapss_file(root / f"test_{DATASET_SUBSET}.txt")
    test_rul = load_rul_reference(root / f"RUL_{DATASET_SUBSET}.txt")
    validate_rul_reference(test_rul, expected_engines=test["unit_number"].nunique())
    return train, test, test_rul
