"""Phase 3 EDA figures with distinct filenames that preserve Phase 2 plots."""

from __future__ import annotations

from pathlib import Path
from typing import Sequence

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from vanguard.config import FIGURES_DIR, ID_COLUMN, RUL_COLUMN


def _save(fig: plt.Figure, filename: str, output_dir: str | Path | None) -> Path:
    destination = Path(output_dir) if output_dir is not None else FIGURES_DIR
    destination.mkdir(parents=True, exist_ok=True)
    path = destination / filename
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    return path


def plot_engine_lifecycles(
    lifecycle: pd.DataFrame,
    *,
    output_dir: str | Path | None = None,
) -> Path:
    """Compare the 80 training and 20 validation engine cycle counts."""
    fig, ax = plt.subplots(figsize=(10, 5.5), constrained_layout=True)
    sns.histplot(
        data=lifecycle, x="trajectory_length", hue="partition", bins=18,
        element="step", stat="count", common_norm=False, kde=False, ax=ax,
    )
    ax.set_title("FD001 engine lifecycle lengths by Phase 2 partition")
    ax.set_xlabel("Observed operating cycles per engine")
    ax.set_ylabel("Engine count")
    return _save(fig, "phase3_fd001_engine_lifecycles.png", output_dir)


def plot_training_rul_distribution(
    training: pd.DataFrame,
    *,
    output_dir: str | Path | None = None,
) -> Path:
    """Plot the row-weighted training RUL distribution and density."""
    fig, ax = plt.subplots(figsize=(10, 5.5), constrained_layout=True)
    sns.histplot(training, x=RUL_COLUMN, bins=40, stat="density", kde=True, color="#356b8c", ax=ax)
    ax.set_title("Per-cycle RUL distribution — 80 training engines")
    ax.set_xlabel("Remaining useful life (cycles)")
    ax.set_ylabel("Density")
    return _save(fig, "phase3_fd001_training_rul_distribution.png", output_dir)


def plot_sensor_distributions(
    training: pd.DataFrame,
    sensors: Sequence[str],
    *,
    output_dir: str | Path | None = None,
) -> Path:
    """Plot individual raw-unit histograms for the requested sensors."""
    fig, axes = plt.subplots(5, 5, figsize=(19, 16), constrained_layout=True)
    for sensor, ax in zip(sensors, axes.flat, strict=False):
        sns.histplot(training, x=sensor, bins=30, color="#3e7c59", ax=ax)
        ax.set_title(sensor)
        ax.set_xlabel("Measurement value (source units unspecified)")
        ax.set_ylabel("Cycle observations")
    for ax in axes.flat[len(sensors):]:
        ax.set_visible(False)
    fig.suptitle("FD001 training sensor distributions", fontsize=16)
    return _save(fig, "phase3_fd001_sensor_distributions.png", output_dir)


def plot_sensor_correlation_heatmap(
    correlation: pd.DataFrame,
    *,
    output_dir: str | Path | None = None,
) -> Path:
    """Plot variable sensor channels; constants are excluded from correlation only."""
    fig, ax = plt.subplots(figsize=(15, 12), constrained_layout=True)
    sns.heatmap(
        correlation, cmap="vlag", center=0, vmin=-1, vmax=1, square=True,
        cbar_kws={"label": "Pearson correlation"}, ax=ax,
    )
    ax.set_title("FD001 sensor correlations — 80 training engines")
    ax.set_xlabel("Sensor")
    ax.set_ylabel("Sensor")
    return _save(fig, "phase3_fd001_sensor_correlation_heatmap.png", output_dir)


def plot_normalized_lifecycle_profiles(
    profiles: pd.DataFrame,
    sensors: Sequence[str],
    *,
    output_dir: str | Path | None = None,
) -> Path:
    """Plot equal-engine median sensor profiles over normalized lifecycle."""
    fig, axes = plt.subplots(len(sensors), 1, figsize=(11, max(4, 3.4 * len(sensors))), squeeze=False, constrained_layout=True)
    for sensor, ax in zip(sensors, axes[:, 0], strict=True):
        selected = profiles.loc[profiles.sensor == sensor].sort_values("normalized_life_midpoint")
        x = selected.normalized_life_midpoint
        ax.plot(x, selected.median_engine_mean, color="#185f7a", label="Median across engines")
        ax.fill_between(x, selected.q25_engine_mean, selected.q75_engine_mean, color="#5b9eae", alpha=0.22, label="25th–75th percentile")
        ax.set_title(f"{sensor} over normalized engine life")
        ax.set_xlabel("Normalized life (0 = first cycle, 1 = last cycle)")
        ax.set_ylabel("Measurement (source units unspecified)")
        ax.legend(loc="best")
    fig.suptitle("Sensor behavior across engine lifecycles", fontsize=15)
    return _save(fig, "phase3_fd001_sensor_normalized_lifecycle_profiles.png", output_dir)


def plot_sensor_rul_relationships(
    training: pd.DataFrame,
    sensors: Sequence[str],
    *,
    sample_size: int = 3000,
    random_seed: int = 42,
    output_dir: str | Path | None = None,
) -> Path:
    """Plot a fixed-seed row sample for selected sensor/RUL pairs."""
    sample = training.sample(n=min(sample_size, len(training)), random_state=random_seed)
    fig, axes = plt.subplots(2, 2, figsize=(14, 10), squeeze=False, constrained_layout=True)
    for index, (sensor, ax) in enumerate(zip(sensors[:4], axes.flat, strict=False)):
        sns.scatterplot(
            sample, x=RUL_COLUMN, y=sensor, hue="degradation_stage",
            hue_order=["early", "intermediate", "late"], alpha=0.4,
            linewidth=0, s=13, legend=index == 0, ax=ax,
        )
        ax.set_title(f"{sensor} versus training RUL")
        ax.set_xlabel("Remaining useful life (cycles)")
        ax.set_ylabel("Measurement (source units unspecified)")
    for ax in axes.flat[min(len(sensors), 4):]:
        ax.set_visible(False)
    fig.suptitle("Selected sensor relationships with RUL (fixed-seed sample)", fontsize=15)
    return _save(fig, "phase3_fd001_selected_sensor_vs_rul.png", output_dir)


def plot_representative_engine_trajectories(
    training: pd.DataFrame,
    sensors: Sequence[str],
    representative_ids: Sequence[int],
    *,
    output_dir: str | Path | None = None,
) -> Path:
    """Compare selected sensors for short, median-length, and long engines."""
    fig, axes = plt.subplots(len(sensors), 1, figsize=(12, max(4, 3.5 * len(sensors))), squeeze=False, constrained_layout=True)
    for sensor, ax in zip(sensors, axes[:, 0], strict=True):
        for unit in representative_ids:
            trajectory = training.loc[training[ID_COLUMN] == unit].sort_values("time_in_cycles")
            ax.plot(trajectory.time_in_cycles, trajectory[sensor], linewidth=1.3, label=f"Engine {unit}")
        ax.set_title(f"{sensor}: representative engine trajectories")
        ax.set_xlabel("Operating cycle")
        ax.set_ylabel("Measurement (source units unspecified)")
        ax.legend(title="Training engine", ncol=3)
    fig.suptitle("Individual engine degradation comparisons", fontsize=15)
    return _save(fig, "phase3_fd001_individual_engine_trajectories.png", output_dir)


def plot_early_late_sensor_comparison(
    engine_trends: pd.DataFrame,
    sensors: Sequence[str],
    *,
    output_dir: str | Path | None = None,
) -> Path:
    """Compare per-engine first/last segment means for selected channels."""
    rows = []
    for sensor in sensors:
        selected = engine_trends.loc[engine_trends.sensor == sensor]
        rows.extend(
            {"sensor": sensor, "period": period, "mean": float(value)}
            for period, column in (("First 20%", "early_mean"), ("Last 20%", "late_mean"))
            for value in selected[column]
        )
    table = pd.DataFrame(rows)
    fig, axes = plt.subplots(1, len(sensors), figsize=(4.5 * len(sensors), 4.8), squeeze=False, constrained_layout=True)
    for sensor, ax in zip(sensors, axes[0], strict=True):
        sns.boxplot(data=table.loc[table.sensor == sensor], x="period", y="mean", ax=ax, color="#83aca5")
        ax.set_title(f"{sensor}: early versus late")
        ax.set_xlabel("Engine segment")
        ax.set_ylabel("Mean measurement (source units unspecified)")
    fig.suptitle("Within-engine sensor changes across observed life", fontsize=15)
    return _save(fig, "phase3_fd001_early_late_sensor_comparison.png", output_dir)

