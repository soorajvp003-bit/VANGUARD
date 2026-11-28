"""Engine-wise and RUL-stage sensor correlation summaries."""

from __future__ import annotations

from collections.abc import Sequence

import pandas as pd

from vanguard.config import CYCLE_COLUMN, ID_COLUMN, RUL_COLUMN, SENSOR_COLUMNS

STAGES = ("early", "intermediate", "late")
DEFAULT_SENSOR_PAIRS = (
    ("sensor_9", "sensor_14"),
    ("sensor_11", "sensor_12"),
    ("sensor_4", "sensor_11"),
    ("sensor_8", "sensor_13"),
)


def assign_rul_stages(frame: pd.DataFrame, *, rul_column: str = RUL_COLUMN) -> pd.DataFrame:
    """Assign relative within-engine RUL thirds for retrospective description.

    The labels are dataset-analysis bands, not online alarms or physical fault
    stages. Each engine's RUL is divided by its own maximum observed RUL.
    """
    required = {ID_COLUMN, rul_column}
    missing = sorted(required.difference(frame.columns))
    if missing:
        raise ValueError(f"Frame is missing stage columns: {missing}")
    if frame.empty or frame[rul_column].isna().any() or (frame[rul_column] < 0).any():
        raise ValueError("RUL values must be present and non-negative")
    max_rul = frame.groupby(ID_COLUMN)[rul_column].transform("max")
    if (max_rul <= 0).any():
        raise ValueError("Each engine must have a positive maximum RUL")
    remaining_fraction = frame[rul_column] / max_rul
    stage = pd.Series("late", index=frame.index, dtype="object")
    stage.loc[remaining_fraction > (2.0 / 3.0)] = "early"
    stage.loc[(remaining_fraction > (1.0 / 3.0)) & (remaining_fraction <= (2.0 / 3.0))] = "intermediate"
    return frame.assign(rul_fraction_remaining=remaining_fraction, degradation_stage=stage)


def sensor_pair_correlations(
    frame: pd.DataFrame,
    pairs: Sequence[tuple[str, str]] = DEFAULT_SENSOR_PAIRS,
    *,
    min_observations: int = 5,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return per-engine whole-trajectory and RUL-stage pair correlations."""
    needed = {ID_COLUMN, RUL_COLUMN, *[column for pair in pairs for column in pair]}
    missing = sorted(needed.difference(frame.columns))
    if missing:
        raise ValueError(f"Frame is missing correlation columns: {missing}")
    if min_observations < 2:
        raise ValueError("min_observations must be at least 2")
    staged = assign_rul_stages(frame).sort_values([ID_COLUMN, CYCLE_COLUMN])
    whole_rows: list[dict[str, object]] = []
    stage_rows: list[dict[str, object]] = []
    for unit, engine in staged.groupby(ID_COLUMN, sort=True):
        for left, right in pairs:
            whole_rows.append({
                "unit_number": int(unit), "sensor_1": left, "sensor_2": right,
                "observations": len(engine),
                "pearson_r": engine[left].corr(engine[right]) if len(engine) >= min_observations else float("nan"),
            })
        for stage, stage_engine in engine.groupby("degradation_stage", sort=False):
            for left, right in pairs:
                enough = len(stage_engine) >= min_observations
                whole = stage_engine[left].corr(stage_engine[right]) if enough else float("nan")
                stage_rows.append({
                    "unit_number": int(unit), "degradation_stage": stage,
                    "sensor_1": left, "sensor_2": right,
                    "observations": len(stage_engine), "pearson_r": whole,
                })
    return pd.DataFrame(whole_rows), pd.DataFrame(stage_rows)


def pooled_stage_correlations(
    frame: pd.DataFrame,
    pairs: Sequence[tuple[str, str]] = DEFAULT_SENSOR_PAIRS,
) -> pd.DataFrame:
    """Calculate descriptive pooled correlations separately within RUL thirds."""
    staged = assign_rul_stages(frame)
    rows: list[dict[str, object]] = []
    for stage, group in staged.groupby("degradation_stage", sort=False):
        for left, right in pairs:
            rows.append({
                "degradation_stage": stage, "sensor_1": left, "sensor_2": right,
                "observations": len(group), "engine_count": group[ID_COLUMN].nunique(),
                "pearson_r": group[left].corr(group[right]),
            })
    return pd.DataFrame(rows)


def pooled_stage_sensor_correlations(frame: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Return one sensor-only Pearson matrix per RUL stage, excluding constants."""
    missing = [column for column in SENSOR_COLUMNS if column not in frame]
    if missing:
        raise ValueError(f"Frame is missing sensor columns: {missing}")
    staged = assign_rul_stages(frame)
    return {
        stage: group.loc[:, SENSOR_COLUMNS].loc[:, group[SENSOR_COLUMNS].nunique() > 1].corr()
        for stage, group in staged.groupby("degradation_stage", sort=False)
    }

