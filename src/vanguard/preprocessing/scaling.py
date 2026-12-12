"""Configurable dataframe scaling that preserves identifiers and targets."""

from __future__ import annotations

from collections.abc import Sequence

import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler


class FrameScaler:
    """Fit a scaler on an explicitly supplied training frame, then reuse it."""

    def __init__(self, method: str, columns: Sequence[str]) -> None:
        if method not in {"standard", "minmax", "none"}:
            raise ValueError("method must be 'standard', 'minmax', or 'none'")
        if not columns or len(set(columns)) != len(columns):
            raise ValueError("columns must be a non-empty sequence of unique names")
        self.method = method
        self.columns = list(columns)
        self.scaler = (
            StandardScaler() if method == "standard" else MinMaxScaler() if method == "minmax" else None
        )
        self._is_fitted = method == "none"
        self.fit_row_count_: int | None = None
        self.fit_engine_ids_: list[int] = []

    def fit(self, training_frame: pd.DataFrame) -> "FrameScaler":
        """Fit on training rows only; callers own the train/validation boundary."""
        self._check_columns(training_frame)
        if training_frame.empty:
            raise ValueError("Training data must not be empty")
        if training_frame[self.columns].isna().any().any():
            raise ValueError("Training feature data must not contain missing values")
        if self.scaler is not None:
            self.scaler.fit(training_frame[self.columns])
        self.fit_row_count_ = len(training_frame)
        if "unit_number" in training_frame:
            self.fit_engine_ids_ = sorted(int(unit) for unit in training_frame["unit_number"].unique())
        self._is_fitted = True
        return self

    def transform(self, frame: pd.DataFrame) -> pd.DataFrame:
        """Transform selected columns and leave IDs, cycles, and targets intact."""
        if not self._is_fitted:
            raise RuntimeError("Scaler must be fit on training data before transform")
        self._check_columns(frame)
        result = frame.copy()
        if self.scaler is not None:
            # Some source sensor columns (notably sensor_17) are integer-valued.
            # Pandas 3 enforces column dtypes when assigning transformed floats.
            result = result.astype({column: "float64" for column in self.columns})
            result.loc[:, self.columns] = self.scaler.transform(frame[self.columns])
        return result

    def fit_transform(self, training_frame: pd.DataFrame) -> pd.DataFrame:
        """Fit on training rows and transform those same rows."""
        return self.fit(training_frame).transform(training_frame)

    def _check_columns(self, frame: pd.DataFrame) -> None:
        missing = [column for column in self.columns if column not in frame.columns]
        if missing:
            raise ValueError(f"Frame is missing scaler columns: {missing}")

    def metadata(self) -> dict[str, object]:
        """Return lightweight fitted parameters suitable for a report."""
        if not self._is_fitted:
            raise RuntimeError("Scaler metadata is unavailable before fitting")
        metadata: dict[str, object] = {
            "method": self.method,
            "columns": self.columns,
            "fit_row_count": self.fit_row_count_,
            "fit_engine_ids": self.fit_engine_ids_,
        }
        if isinstance(self.scaler, StandardScaler):
            metadata["mean"] = dict(zip(self.columns, self.scaler.mean_.tolist(), strict=True))
            metadata["scale"] = dict(zip(self.columns, self.scaler.scale_.tolist(), strict=True))
        elif isinstance(self.scaler, MinMaxScaler):
            metadata["data_min"] = dict(zip(self.columns, self.scaler.data_min_.tolist(), strict=True))
            metadata["data_max"] = dict(zip(self.columns, self.scaler.data_max_.tolist(), strict=True))
        return metadata
