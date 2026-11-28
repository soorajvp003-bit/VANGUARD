"""Leakage-safe, per-cycle feature construction for C-MAPSS trajectories.

All temporal features at cycle ``t`` use measurements from that engine at or
before ``t``. This module performs deterministic transforms only; it does not
fit scalers, imputers, feature selectors, or models.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from typing import Sequence

import numpy as np
import pandas as pd

from vanguard.config import (
    CYCLE_COLUMN,
    ID_COLUMN,
    OPERATING_SETTING_COLUMNS,
    RUL_COLUMN,
    SENSOR_COLUMNS,
)
from vanguard.data.validation import validate_engine_frame

DEFAULT_TEMPORAL_WINDOWS = (5, 10, 20)
RUL_CAPPED_COLUMN = "RUL_capped"


@dataclass(frozen=True)
class FeatureConfiguration:
    """A documented sensor subset; operating settings remain available."""

    name: str
    sensors: tuple[str, ...]
    selection_basis: str
    include_operating_settings: bool = True

    @property
    def base_feature_count(self) -> int:
        setting_count = len(OPERATING_SETTING_COLUMNS) if self.include_operating_settings else 0
        return setting_count + len(self.sensors)

    def temporal_feature_count(self, windows: Sequence[int] = DEFAULT_TEMPORAL_WINDOWS) -> int:
        # Per sensor: raw + first difference + 4 rolling statistics and slope
        # for each window. The three operating settings pass through unchanged.
        setting_count = len(OPERATING_SETTING_COLUMNS) if self.include_operating_settings else 0
        return setting_count + len(self.sensors) * (2 + 5 * len(windows))


def build_feature_configurations(training_frame: pd.DataFrame) -> list[FeatureConfiguration]:
    """Return controlled configurations using constants measured on training only."""
    missing = [sensor for sensor in SENSOR_COLUMNS if sensor not in training_frame]
    if missing:
        raise ValueError(f"Training frame is missing sensor columns: {missing}")
    if training_frame.empty or training_frame[SENSOR_COLUMNS].isna().any().any():
        raise ValueError("Training sensor data must be non-empty and complete")

    constants = [sensor for sensor in SENSOR_COLUMNS if training_frame[sensor].nunique() <= 1]
    variable_sensors = [sensor for sensor in SENSOR_COLUMNS if sensor not in constants]
    sensor6 = "sensor_6"
    priority = ["sensor_11", "sensor_12", "sensor_4", "sensor_7", "sensor_8", "sensor_13"]
    correlated = [*priority, "sensor_9", "sensor_14"]

    configs = [
        FeatureConfiguration("full_sensors_21", tuple(SENSOR_COLUMNS), "All 21 measured channels; reference configuration."),
        FeatureConfiguration("full_sensors_without_settings", tuple(SENSOR_COLUMNS), "Full sensor reference with operating settings omitted as a contextual-input ablation.", False),
        FeatureConfiguration("constants_removed", tuple(variable_sensors), "Remove only channels exactly constant in the 80-engine training partition."),
        FeatureConfiguration(
            "constants_and_sensor6_removed",
            tuple(sensor for sensor in variable_sensors if sensor != sensor6),
            "Sensitivity check that additionally removes sensor_6, a nonconstant low-spread channel in Phase 3.",
        ),
        FeatureConfiguration("sensor6_diagnostic_only", (sensor6,), "Isolated low-spread diagnostic; not a recommended standalone model input."),
        FeatureConfiguration("eda_priority_six", tuple(priority), "Phase 3 degradation/RUL candidates; exploratory subset only."),
        FeatureConfiguration("eda_priority_without_settings", tuple(priority), "EDA-priority sensors without operating settings; controlled context ablation.", False),
        FeatureConfiguration("correlated_candidate_eight", tuple(correlated), "Priority candidates plus sensor_9/sensor_14 to examine correlated behavior."),
    ]

    # Each member of three correlated pairs is represented symmetrically. The
    # eight variants avoid choosing a preferred channel from correlation alone.
    for sensor_9_or_14, sensor_11_or_12, sensor_8_or_13 in product(
        ("sensor_9", "sensor_14"),
        ("sensor_11", "sensor_12"),
        ("sensor_8", "sensor_13"),
    ):
        selected = ("sensor_4", "sensor_7", sensor_9_or_14, sensor_11_or_12, sensor_8_or_13)
        name = (
            "redundancy_sensitivity_"
            f"{sensor_9_or_14.removeprefix('sensor_')}x"
            f"{sensor_11_or_12.removeprefix('sensor_')}x"
            f"{sensor_8_or_13.removeprefix('sensor_')}"
        )
        configs.append(FeatureConfiguration(
            name,
            selected,
            "Symmetric one-from-each correlated-pair sensitivity variant, retaining sensors 4 and 7.",
        ))
    return configs


def select_feature_configuration(
    frame: pd.DataFrame,
    configuration: FeatureConfiguration,
) -> pd.DataFrame:
    """Keep identifiers, settings, configured sensors, and known RUL targets."""
    required = [ID_COLUMN, CYCLE_COLUMN, *OPERATING_SETTING_COLUMNS, *configuration.sensors]
    if not configuration.include_operating_settings:
        required = [ID_COLUMN, CYCLE_COLUMN, *configuration.sensors]
    missing = [column for column in required if column not in frame]
    if missing:
        raise ValueError(f"Frame is missing configuration columns: {missing}")
    targets = [column for column in (RUL_COLUMN, RUL_CAPPED_COLUMN) if column in frame]
    return frame.loc[:, [*required, *targets]].copy()


def temporal_feature_names(
    sensors: Sequence[str],
    windows: Sequence[int] = DEFAULT_TEMPORAL_WINDOWS,
    *,
    include_operating_settings: bool = True,
) -> list[str]:
    """List predictor names in the same stable order used by the transformer."""
    _validate_sensor_and_window_selection(sensors, windows)
    names = list(OPERATING_SETTING_COLUMNS) if include_operating_settings else []
    for sensor in sensors:
        names.extend((sensor, f"{sensor}__diff_1"))
        for window in windows:
            names.extend(
                f"{sensor}__rolling_{stat}__w{window}"
                for stat in ("mean", "std", "min", "max", "slope")
            )
    return names


def temporal_feature_provenance(
    sensors: Sequence[str],
    windows: Sequence[int] = DEFAULT_TEMPORAL_WINDOWS,
    *,
    include_operating_settings: bool = True,
) -> pd.DataFrame:
    """Describe each model input's source and inference-time availability."""
    _validate_sensor_and_window_selection(sensors, windows)
    rows: list[dict[str, object]] = []
    if include_operating_settings:
        for setting in OPERATING_SETTING_COLUMNS:
            rows.append(_provenance_row(setting, setting, "identity", None, 1))
    for sensor in sensors:
        rows.append(_provenance_row(sensor, sensor, "identity", None, 1))
        rows.append(_provenance_row(f"{sensor}__diff_1", sensor, "first_difference", 2, 2))
        for window in windows:
            for stat in ("mean", "std", "min", "max"):
                rows.append(_provenance_row(
                    f"{sensor}__rolling_{stat}__w{window}",
                    sensor,
                    f"trailing_rolling_{stat}",
                    window,
                    1,
                ))
            rows.append(_provenance_row(
                f"{sensor}__rolling_slope__w{window}",
                sensor,
                "trailing_rolling_ols_slope_per_cycle",
                window,
                2,
            ))
    return pd.DataFrame(rows)


def engineer_temporal_features(
    frame: pd.DataFrame,
    *,
    sensors: Sequence[str] | None = None,
    windows: Sequence[int] = DEFAULT_TEMPORAL_WINDOWS,
    include_operating_settings: bool = True,
) -> pd.DataFrame:
    """Create trailing per-engine statistics while preserving cycle/target alignment.

    Rolling statistics use ``min_periods=1`` and are therefore available from
    the first cycle using a partial trailing window. Rolling standard deviation
    uses population ``ddof=0``. First differences and rolling slopes require two
    observations and remain missing on each engine's first cycle; values are
    intentionally not imputed in this phase.
    """
    selected = tuple(sensors if sensors is not None else SENSOR_COLUMNS)
    _validate_sensor_and_window_selection(selected, windows)
    validate_engine_frame(frame)

    ordered = frame.sort_values([ID_COLUMN, CYCLE_COLUMN], kind="mergesort").reset_index(drop=True)
    target_columns = [column for column in (RUL_COLUMN, RUL_CAPPED_COLUMN) if column in ordered]
    settings = OPERATING_SETTING_COLUMNS if include_operating_settings else []
    output_columns = [ID_COLUMN, CYCLE_COLUMN, *settings, *selected, *target_columns]
    parts: list[pd.DataFrame] = []

    for _, engine in ordered.groupby(ID_COLUMN, sort=False):
        result = engine.loc[:, output_columns].copy().reset_index(drop=True)
        cycles = engine[CYCLE_COLUMN].to_numpy(dtype=float)
        # C-MAPSS trajectories are contiguous integer cycles. This also makes
        # rolling regression over positional offsets equivalent to per-cycle slope.
        if len(cycles) > 1 and not np.all(np.diff(cycles) == 1):
            raise ValueError("Rolling slope requires contiguous, increasing engine cycles")
        derived: dict[str, np.ndarray] = {}
        for sensor in selected:
            values = engine[sensor].astype(float)
            derived[f"{sensor}__diff_1"] = values.diff().to_numpy()
            for window in windows:
                rolling = values.rolling(window=window, min_periods=1)
                derived[f"{sensor}__rolling_mean__w{window}"] = rolling.mean().to_numpy()
                derived[f"{sensor}__rolling_std__w{window}"] = rolling.std(ddof=0).to_numpy()
                derived[f"{sensor}__rolling_min__w{window}"] = rolling.min().to_numpy()
                derived[f"{sensor}__rolling_max__w{window}"] = rolling.max().to_numpy()
                derived[f"{sensor}__rolling_slope__w{window}"] = _rolling_cycle_slope(values, window)
        engineered = pd.concat([result, pd.DataFrame(derived)], axis=1)
        parts.append(engineered)

    return pd.concat(parts, ignore_index=True)


def _validate_sensor_and_window_selection(
    sensors: Sequence[str],
    windows: Sequence[int],
) -> None:
    if not sensors or len(set(sensors)) != len(sensors):
        raise ValueError("sensors must be a non-empty sequence of unique sensor names")
    unknown = [sensor for sensor in sensors if sensor not in SENSOR_COLUMNS]
    if unknown:
        raise ValueError(f"Unknown sensor columns: {unknown}")
    if not windows or len(set(windows)) != len(windows):
        raise ValueError("windows must be a non-empty sequence of unique cycle counts")
    if any(int(window) != window or window < 2 for window in windows):
        raise ValueError("Each rolling window must be an integer of at least 2 cycles")


def _rolling_cycle_slope(values: pd.Series, window: int) -> np.ndarray:
    """Calculate exact rolling OLS slopes in per-cycle units using rolling sums."""
    y = values.to_numpy(dtype=float)
    # Center before cumulative sums to avoid cancellation when a large sensor
    # offset is nearly constant (e.g., sensor_5 around 14.62).
    y = y - y[0]
    positions = np.arange(len(y), dtype=float)
    rolling_y = pd.Series(y).rolling(window=window, min_periods=1).sum().to_numpy()
    rolling_position_y = pd.Series(positions * y).rolling(window=window, min_periods=1).sum().to_numpy()
    count = np.minimum(positions + 1.0, float(window))
    start = positions - count + 1.0
    sum_x = count * (count - 1.0) / 2.0
    sum_x_squared = count * (count - 1.0) * (2.0 * count - 1.0) / 6.0
    sum_xy = rolling_position_y - start * rolling_y
    numerator = sum_xy - sum_x * rolling_y / count
    denominator = sum_x_squared - np.square(sum_x) / count
    slopes = np.full(len(y), np.nan, dtype=float)
    valid = count >= 2
    slopes[valid] = numerator[valid] / denominator[valid]
    return slopes


def _provenance_row(
    feature: str,
    source: str,
    transformation: str,
    window: int | None,
    min_periods: int,
) -> dict[str, object]:
    return {
        "feature": feature,
        "source_column": source,
        "transformation": transformation,
        "window_cycles": window,
        "min_periods": min_periods,
        "grouped_by": ID_COLUMN,
        "ordered_by": CYCLE_COLUMN,
        "uses_current_or_past_only": True,
        "uses_future_readings": False,
        "uses_rul_target": False,
        "learned_fit_scope": "none; deterministic per-engine transform",
    }
