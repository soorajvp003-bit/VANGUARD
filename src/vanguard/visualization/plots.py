"""Publication-minded FD001 exploratory visualization helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from vanguard.config import CYCLE_COLUMN, FIGURES_DIR, ID_COLUMN, OPERATING_SETTING_COLUMNS, SENSOR_COLUMNS

sns.set_theme(style="whitegrid", context="notebook")


def _save(fig: plt.Figure, filename: str, output_dir: str | Path | None) -> Path:
    destination = Path(output_dir) if output_dir is not None else FIGURES_DIR
    destination.mkdir(parents=True, exist_ok=True)
    path = destination / filename
    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return path


def plot_trajectory_lengths(frame: pd.DataFrame, *, output_dir: str | Path | None = None) -> Path:
    lengths = frame.groupby(ID_COLUMN)[CYCLE_COLUMN].max()
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.histplot(lengths, bins=18, kde=True, ax=ax, color="#305f72")
    ax.set(title="FD001 training engine trajectory lengths", xlabel="Observed operating cycles", ylabel="Engine count")
    return _save(fig, "fd001_trajectory_lengths.png", output_dir)


def plot_sensor_distributions(frame: pd.DataFrame, *, output_dir: str | Path | None = None) -> Path:
    fig, axes = plt.subplots(5, 5, figsize=(18, 15))
    for sensor, ax in zip(SENSOR_COLUMNS, axes.flat, strict=False):
        sns.histplot(frame[sensor], bins=30, ax=ax, color="#3e7c59")
        ax.set(title=sensor, xlabel="Measurement value (source units unspecified)", ylabel="Rows")
    for ax in axes.flat[len(SENSOR_COLUMNS) :]:
        ax.set_visible(False)
    fig.suptitle("FD001 training sensor measurement distributions", y=1.01)
    fig.tight_layout()
    return _save(fig, "fd001_sensor_distributions.png", output_dir)


def plot_operating_settings(frame: pd.DataFrame, *, output_dir: str | Path | None = None) -> Path:
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    for setting, ax in zip(OPERATING_SETTING_COLUMNS, axes, strict=True):
        sns.histplot(frame[setting], bins=30, ax=ax, color="#a65a3a")
        ax.set(title=setting, xlabel="Setting value", ylabel="Rows")
    fig.suptitle("FD001 training operating setting distributions")
    fig.tight_layout()
    return _save(fig, "fd001_operating_setting_distributions.png", output_dir)


def plot_sensor_correlation(frame: pd.DataFrame, *, output_dir: str | Path | None = None) -> Path:
    # Constant channels have undefined correlations; omit them from this plot
    # only, while leaving the underlying dataset and processing unchanged.
    candidates = [*OPERATING_SETTING_COLUMNS, *SENSOR_COLUMNS]
    columns = [column for column in candidates if frame[column].nunique() > 1]
    correlation = frame[columns].corr()
    fig, ax = plt.subplots(figsize=(16, 13))
    sns.heatmap(correlation, cmap="vlag", center=0, square=True, ax=ax, cbar_kws={"shrink": 0.75})
    ax.set(title="FD001 pooled correlations (variable settings and sensors only)")
    return _save(fig, "fd001_sensor_correlation.png", output_dir)


def plot_engine_sensor_trajectories(
    frame: pd.DataFrame,
    sensors: Iterable[str],
    engine_ids: Iterable[int],
    *,
    output_dir: str | Path | None = None,
) -> Path:
    sensors, engine_ids = list(sensors), list(engine_ids)
    if not sensors or not engine_ids:
        raise ValueError("At least one sensor and engine ID are required")
    fig, axes = plt.subplots(len(sensors), 1, figsize=(12, max(4, 3.2 * len(sensors))), squeeze=False)
    for sensor, ax in zip(sensors, axes[:, 0], strict=True):
        for unit in engine_ids:
            trajectory = frame.loc[frame[ID_COLUMN] == unit].sort_values(CYCLE_COLUMN)
            if trajectory.empty:
                continue
            ax.plot(trajectory[CYCLE_COLUMN], trajectory[sensor], linewidth=1.4, label=f"Engine {unit}")
        ax.set(
            title=f"{sensor} over operating cycles",
            xlabel="Operating cycle",
            ylabel="Measurement value (source units unspecified)",
        )
        ax.legend(title="Engine", ncol=min(4, len(engine_ids)))
    fig.tight_layout()
    return _save(fig, "fd001_representative_sensor_trajectories.png", output_dir)


def plot_early_late_sensor_comparison(
    frame: pd.DataFrame,
    sensors: Iterable[str],
    *,
    fraction: float = 0.2,
    output_dir: str | Path | None = None,
) -> Path:
    """Compare per-engine early and late sensor means using known training run lengths."""
    if not 0 < fraction <= 0.5:
        raise ValueError("fraction must be in (0, 0.5]")
    sensors = list(sensors)
    if not sensors:
        raise ValueError("At least one sensor is required")
    rows: list[dict[str, object]] = []
    ordered = frame.sort_values([ID_COLUMN, CYCLE_COLUMN])
    for unit, group in ordered.groupby(ID_COLUMN, sort=True):
        count = max(1, int(len(group) * fraction))
        for sensor in sensors:
            rows.append({"unit_number": unit, "sensor": sensor, "period": "Early", "mean": group[sensor].iloc[:count].mean()})
            rows.append({"unit_number": unit, "sensor": sensor, "period": "Late", "mean": group[sensor].iloc[-count:].mean()})
    summary = pd.DataFrame(rows)
    fig, axes = plt.subplots(1, len(sensors), figsize=(5 * len(sensors), 4.5), squeeze=False)
    for sensor, ax in zip(sensors, axes[0], strict=True):
        sns.boxplot(data=summary.loc[summary["sensor"] == sensor], x="period", y="mean", ax=ax, color="#8db0a6")
        ax.set(
            title=f"{sensor}: first/last {fraction:.0%} of each run",
            xlabel="Run segment",
            ylabel="Mean measurement (source units unspecified)",
        )
    fig.tight_layout()
    return _save(fig, "fd001_early_late_sensor_comparison.png", output_dir)
