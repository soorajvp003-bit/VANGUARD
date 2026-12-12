"""Phase 4 feature-analysis figures with phase-specific filenames."""

from __future__ import annotations

from pathlib import Path
from typing import Sequence

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from vanguard.config import FIGURES_DIR, ID_COLUMN, OPERATING_SETTING_COLUMNS


def _save(fig: plt.Figure, filename: str, output_dir: str | Path | None) -> Path:
    destination = Path(output_dir) if output_dir is not None else FIGURES_DIR
    destination.mkdir(parents=True, exist_ok=True)
    path = destination / filename
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    return path


def plot_operating_setting_distributions(
    training: pd.DataFrame,
    *,
    output_dir: str | Path | None = None,
) -> Path:
    """Show each setting's training-only distribution on its own scale."""
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.5), constrained_layout=True)
    for setting, ax in zip(OPERATING_SETTING_COLUMNS, axes, strict=True):
        sns.histplot(training, x=setting, bins=35, color="#4f8192", ax=ax)
        ax.set_title(f"{setting} distribution")
        ax.set_xlabel("Setting value (source units unspecified)")
        ax.set_ylabel("Training cycle observations")
    fig.suptitle("FD001 operating setting variation — 80 training engines", fontsize=14)
    return _save(fig, "phase4_operating_setting_distributions.png", output_dir)


def plot_setting_sensor_relationships(
    training: pd.DataFrame,
    relationships: pd.DataFrame,
    *,
    sample_size: int = 5000,
    random_seed: int = 42,
    output_dir: str | Path | None = None,
) -> Path:
    """Plot each varying setting against its strongest pooled sensor association."""
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), constrained_layout=True)
    sample = training.sample(n=min(sample_size, len(training)), random_state=random_seed)
    for setting, ax in zip(OPERATING_SETTING_COLUMNS, axes, strict=True):
        candidates = relationships.loc[
            (relationships.setting == setting) & relationships.pooled_pearson_r.notna()
        ].copy()
        if candidates.empty:
            ax.text(0.5, 0.5, "Setting is constant; correlation undefined", ha="center", va="center", transform=ax.transAxes)
            ax.set_title(f"{setting}: no variation")
            ax.set_xlabel("Setting value")
            ax.set_ylabel("Sensor measurement")
            continue
        selected = candidates.iloc[candidates.pooled_pearson_r.abs().argmax()]
        sensor = str(selected.sensor)
        sns.scatterplot(data=sample, x=setting, y=sensor, s=12, alpha=0.3, linewidth=0, ax=ax)
        ax.set_title(f"{setting} vs {sensor} (pooled r={selected.pooled_pearson_r:.3f})")
        ax.set_xlabel(f"{setting} (source units unspecified)")
        ax.set_ylabel(f"{sensor} (source units unspecified)")
    fig.suptitle("Operating settings and sensor measurements — fixed-seed training sample", fontsize=14)
    return _save(fig, "phase4_setting_sensor_relationships.png", output_dir)


def plot_base_feature_correlations(
    correlation: pd.DataFrame,
    *,
    output_dir: str | Path | None = None,
) -> Path:
    """Show pooled correlation among nonconstant settings and sensors."""
    fig, ax = plt.subplots(figsize=(14, 12), constrained_layout=True)
    sns.heatmap(
        correlation,
        cmap="vlag",
        center=0,
        vmin=-1,
        vmax=1,
        square=True,
        cbar_kws={"label": "Pearson correlation"},
        ax=ax,
    )
    ax.set_title("Training-only base-feature correlations — constants omitted from the display")
    ax.set_xlabel("Operating setting or sensor")
    ax.set_ylabel("Operating setting or sensor")
    return _save(fig, "phase4_base_feature_correlations.png", output_dir)


def plot_temporal_feature_example(
    engineered: pd.DataFrame,
    *,
    engine_id: int,
    sensor: str = "sensor_11",
    window: int = 20,
    output_dir: str | Path | None = None,
) -> Path:
    """Compare raw readings with trailing means and slope for one training engine."""
    engine = engineered.loc[engineered[ID_COLUMN] == engine_id].sort_values("time_in_cycles")
    required = [sensor, f"{sensor}__rolling_mean__w{window}", f"{sensor}__rolling_slope__w{window}"]
    missing = [column for column in required if column not in engine]
    if engine.empty or missing:
        raise ValueError(f"Missing engine or temporal feature columns: {missing}")
    fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True, constrained_layout=True)
    axes[0].plot(engine.time_in_cycles, engine[sensor], color="#1f5c73", alpha=0.5, linewidth=0.9, label="Raw sensor")
    axes[0].plot(engine.time_in_cycles, engine[required[1]], color="#cf6d34", linewidth=1.8, label=f"Trailing mean ({window} cycles)")
    axes[0].set_title(f"Engine {engine_id}: {sensor} measurement and trailing mean")
    axes[0].set_ylabel("Measurement (source units unspecified)")
    axes[0].legend()
    axes[1].plot(engine.time_in_cycles, engine[required[2]], color="#6b8e54", linewidth=1.4, label=f"Trailing slope ({window} cycles)")
    axes[1].axhline(0, color="black", linewidth=0.7, alpha=0.6)
    axes[1].set_title("Trailing regression slope, available at the current cycle")
    axes[1].set_xlabel("Operating cycle")
    axes[1].set_ylabel("Change per cycle")
    axes[1].legend()
    fig.suptitle("Causal temporal feature example — no future readings", fontsize=14)
    return _save(fig, "phase4_temporal_feature_example.png", output_dir)


def plot_configuration_dimensions(
    configurations: pd.DataFrame,
    *,
    output_dir: str | Path | None = None,
) -> Path:
    """Compare raw and expanded predictor counts for the primary configurations."""
    names = {
        "full_sensors_21",
        "full_sensors_without_settings",
        "constants_removed",
        "constants_and_sensor6_removed",
        "sensor6_diagnostic_only",
        "eda_priority_six",
        "eda_priority_without_settings",
        "correlated_candidate_eight",
    }
    selected = configurations.loc[configurations.configuration.isin(names)].copy()
    selected = selected.sort_values("raw_predictor_count", ascending=True)
    display = selected.configuration.str.replace("_", " ", regex=False)
    fig, ax = plt.subplots(figsize=(11, 6.5), constrained_layout=True)
    positions = range(len(selected))
    ax.barh([position - 0.18 for position in positions], selected.raw_predictor_count, height=0.34, label="Raw predictors", color="#77a4b5")
    ax.barh([position + 0.18 for position in positions], selected.temporal_predictor_count, height=0.34, label="Temporal predictors", color="#c47b50")
    ax.set_yticks(list(positions), display)
    ax.set_xlabel("Predictor count")
    ax.set_ylabel("Feature configuration")
    ax.set_title("Feature dimensions by controlled sensor configuration")
    ax.legend(title="Feature representation")
    return _save(fig, "phase4_feature_configuration_dimensions.png", output_dir)


def plot_temporal_missingness(
    summary: pd.DataFrame,
    *,
    output_dir: str | Path | None = None,
) -> Path:
    """Show expected initial-cycle missingness for differences and slopes."""
    if summary.empty:
        raise ValueError("Temporal missingness summary must not be empty")
    grouped = summary.groupby(["feature_family", "window_cycles"], dropna=False, as_index=False)["missing_fraction"].mean()
    grouped["window_label"] = grouped.window_cycles.map(lambda value: "n/a" if pd.isna(value) else str(int(value)))
    fig, ax = plt.subplots(figsize=(10, 5.5), constrained_layout=True)
    sns.barplot(data=grouped, x="window_label", y="missing_fraction", hue="feature_family", ax=ax)
    ax.set_title("Temporal feature warm-up missingness in training trajectories")
    ax.set_xlabel("Trailing window (cycles; n/a for first difference)")
    ax.set_ylabel("Mean fraction missing per feature")
    ax.legend(title="Feature family")
    return _save(fig, "phase4_temporal_feature_warmup.png", output_dir)
