"""Feature investigation helpers; no automatic sensor removal is performed."""

import pandas as pd

from vanguard.config import CYCLE_COLUMN, ID_COLUMN, SENSOR_COLUMNS
from vanguard.data.validation import sensor_variability_report


def sensor_feature_report(frame: pd.DataFrame) -> pd.DataFrame:
    """Return variability statistics for each sensor channel."""
    return sensor_variability_report(frame)


def constant_features(frame: pd.DataFrame, columns: list[str] | None = None) -> list[str]:
    """Identify exactly constant columns without dropping or modifying them."""
    selected = columns or SENSOR_COLUMNS
    missing = [column for column in selected if column not in frame.columns]
    if missing:
        raise ValueError(f"Frame is missing feature columns: {missing}")
    return [column for column in selected if frame[column].nunique() <= 1]


class ConstantFeatureFilter:
    """Optional training-fitted removal of exactly constant feature columns."""

    def __init__(
        self,
        columns: list[str] | None = None,
        *,
        enabled: bool = True,
    ) -> None:
        selected = list(columns) if columns is not None else list(SENSOR_COLUMNS)
        if not selected or len(set(selected)) != len(selected):
            raise ValueError("columns must be a non-empty list of unique features")
        protected = {ID_COLUMN, CYCLE_COLUMN}
        if protected.intersection(selected):
            raise ValueError("Engine IDs and cycle columns cannot be filtered as features")
        self.columns = selected
        self.enabled = enabled
        self._fitted = False
        self.constant_features_: list[str] = []
        self.removed_features_: list[str] = []
        self.fit_row_count_: int | None = None
        self.fit_engine_ids_: list[int] = []

    def fit(self, training_frame: pd.DataFrame) -> "ConstantFeatureFilter":
        """Learn constant columns from the training partition only."""
        missing = [column for column in self.columns if column not in training_frame]
        if missing:
            raise ValueError(f"Training frame is missing feature columns: {missing}")
        if training_frame.empty or training_frame[self.columns].isna().any().any():
            raise ValueError("Training feature data must be non-empty and contain no missing values")
        self.constant_features_ = [
            column for column in self.columns if training_frame[column].nunique(dropna=False) <= 1
        ]
        self.removed_features_ = self.constant_features_.copy() if self.enabled else []
        self.fit_row_count_ = len(training_frame)
        if ID_COLUMN in training_frame:
            self.fit_engine_ids_ = sorted(
                int(engine) for engine in training_frame[ID_COLUMN].unique()
            )
        self._fitted = True
        return self

    def transform(self, frame: pd.DataFrame) -> pd.DataFrame:
        """Drop only train-identified constants; preserve IDs, cycles, and targets."""
        if not self._fitted:
            raise RuntimeError("ConstantFeatureFilter must be fit on training data first")
        missing = [column for column in self.columns if column not in frame]
        if missing:
            raise ValueError(f"Frame is missing configured feature columns: {missing}")
        return frame.drop(columns=self.removed_features_).copy()

    def fit_transform(self, training_frame: pd.DataFrame) -> pd.DataFrame:
        """Fit on training data and transform that partition."""
        return self.fit(training_frame).transform(training_frame)

    def metadata(self) -> dict[str, object]:
        """Return the feature-filter configuration and training provenance."""
        if not self._fitted:
            raise RuntimeError("Filter metadata is unavailable before fitting")
        return {
            "enabled": self.enabled,
            "candidate_features": self.columns,
            "constant_features_in_training": self.constant_features_,
            "removed_features": self.removed_features_,
            "fit_row_count": self.fit_row_count_,
            "fit_engine_ids": self.fit_engine_ids_,
        }
