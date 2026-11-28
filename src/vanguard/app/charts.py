"""Visualization utilities for the VANGUARD Streamlit Dashboard.

Generates publication-quality dark industrial time series charts,
conformal uncertainty bands, and sensor trend figures using Matplotlib.
"""

from __future__ import annotations

from typing import Sequence

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from vanguard.config import CYCLE_COLUMN, ID_COLUMN

# Dark Industrial Theme Palette
BG_DARK = "#0f172a"
CARD_BG = "#1e293b"
GRID_COLOR = "#334155"
TEXT_COLOR = "#f8fafc"
MUTED_TEXT = "#94a3b8"
PRIMARY_CYAN = "#38bdf8"
ACCENT_BLUE = "#0284c7"
HIGHLIGHT_ROSE = "#f43f5e"
SUCCESS_GREEN = "#10b981"
WARNING_AMBER = "#f59e0b"


def create_rul_trajectory_figure(
    history_df: pd.DataFrame,
    selected_cycle: int,
) -> matplotlib.figure.Figure:
    """Create a high-contrast time-series plot of predicted RUL with conformal bounds.
    
    Parameters:
        history_df: DataFrame with time_in_cycles, predicted_rul, lower_95, upper_95.
        selected_cycle: Currently selected operating cycle to highlight.
    """
    fig, ax = plt.subplots(figsize=(10, 4.2), facecolor=BG_DARK)
    ax.set_facecolor(CARD_BG)

    cycles = history_df[CYCLE_COLUMN].to_numpy()
    preds = history_df["predicted_rul"].to_numpy()
    lo95 = history_df["lower_95"].to_numpy()
    hi95 = history_df["upper_95"].to_numpy()

    # 1. 95% Conformal Confidence Band
    ax.fill_between(
        cycles, lo95, hi95, color=ACCENT_BLUE, alpha=0.22, label="95% Conformal Interval (Adaptive)"
    )

    # 2. Predicted RUL Trajectory Line
    ax.plot(cycles, preds, color=PRIMARY_CYAN, linewidth=2.2, label="Predicted RUL (cycles)")

    # 3. Selected Cycle Marker
    if selected_cycle in cycles:
        idx = int(np.where(cycles == selected_cycle)[0][0])
        sel_pred = preds[idx]
        sel_lo = lo95[idx]
        sel_hi = hi95[idx]

        # Vertical reference dashed line
        ax.axvline(x=selected_cycle, color=HIGHLIGHT_ROSE, linestyle="--", linewidth=1.5, alpha=0.85)

        # Highlight point
        ax.scatter([selected_cycle], [sel_pred], color=HIGHLIGHT_ROSE, s=90, zorder=5, edgecolors="#ffffff", linewidth=1.5)

        # Highlight error bar
        ax.vlines(x=selected_cycle, ymin=sel_lo, ymax=sel_hi, color=HIGHLIGHT_ROSE, linewidth=2.5, alpha=0.7)

    # Styling and Grid
    ax.set_title("Remaining Useful Life (RUL) Trajectory & 95% Conformal Uncertainty", color=TEXT_COLOR, fontsize=12, pad=12, fontweight="bold")
    ax.set_xlabel("Operating Cycle (time_in_cycles)", color=MUTED_TEXT, fontsize=10)
    ax.set_ylabel("Remaining Useful Life (cycles)", color=MUTED_TEXT, fontsize=10)
    ax.tick_params(colors=MUTED_TEXT, labelsize=9)
    ax.grid(True, linestyle=":", color=GRID_COLOR, alpha=0.7)
    ax.set_ylim(bottom=0.0)

    # Legend
    legend = ax.legend(facecolor=BG_DARK, edgecolor=GRID_COLOR, labelcolor=TEXT_COLOR, fontsize=8.5, loc="upper right")
    legend.get_frame().set_alpha(0.8)

    # Spine styling
    for spine in ax.spines.values():
        spine.set_color(GRID_COLOR)

    fig.tight_layout()
    return fig


def create_sensor_trends_figure(
    engine_df: pd.DataFrame,
    sensor_columns: Sequence[str],
    selected_cycle: int,
) -> matplotlib.figure.Figure:
    """Create multi-channel sensor degradation trend plots."""
    n_sensors = len(sensor_columns)
    if n_sensors == 0:
        n_sensors = 1
        sensor_columns = ["sensor_2"]

    fig, axes = plt.subplots(n_sensors, 1, figsize=(10, 2.3 * n_sensors), sharex=True, facecolor=BG_DARK)
    if n_sensors == 1:
        axes = [axes]

    cycles = engine_df[CYCLE_COLUMN].to_numpy()

    colors = ["#38bdf8", "#34d399", "#fbbf24", "#a78bfa", "#f472b6", "#38bdf8"]

    for i, (sensor_name, ax) in enumerate(zip(sensor_columns, axes)):
        ax.set_facecolor(CARD_BG)
        color = colors[i % len(colors)]

        sensor_vals = engine_df[sensor_name].to_numpy()
        ax.plot(cycles, sensor_vals, color=color, linewidth=1.8, label=sensor_name)

        # Highlight current cycle
        if selected_cycle in cycles:
            ax.axvline(x=selected_cycle, color=HIGHLIGHT_ROSE, linestyle="--", linewidth=1.3, alpha=0.75)

        ax.set_ylabel(sensor_name, color=MUTED_TEXT, fontsize=9.5)
        ax.tick_params(colors=MUTED_TEXT, labelsize=8.5)
        ax.grid(True, linestyle=":", color=GRID_COLOR, alpha=0.6)

        for spine in ax.spines.values():
            spine.set_color(GRID_COLOR)

        legend = ax.legend(facecolor=BG_DARK, edgecolor=GRID_COLOR, labelcolor=TEXT_COLOR, fontsize=8, loc="upper left")
        legend.get_frame().set_alpha(0.8)

    axes[-1].set_xlabel("Operating Cycle (time_in_cycles)", color=MUTED_TEXT, fontsize=10)
    fig.suptitle("Degradation Telemetry Signatures Across Operating Cycles", color=TEXT_COLOR, fontsize=11.5, fontweight="bold", y=0.995)
    fig.tight_layout()
    return fig


def create_conformal_gauge_figure(
    predicted_rul: float,
    lower_90: float,
    upper_90: float,
    lower_95: float,
    upper_95: float,
) -> matplotlib.figure.Figure:
    """Create a horizontal comparison chart of 90% and 95% conformal intervals."""
    fig, ax = plt.subplots(figsize=(9, 2.4), facecolor=BG_DARK)
    ax.set_facecolor(CARD_BG)

    y_pos = [1, 0]
    labels = ["90% Coverage", "95% Coverage"]
    lowers = [lower_90, lower_95]
    uppers = [upper_90, upper_95]
    widths = [upper_90 - lower_90, upper_95 - lower_95]
    colors = [PRIMARY_CYAN, ACCENT_BLUE]

    # Horizontal bars for intervals
    for y, lo, w, color in zip(y_pos, lowers, widths, colors):
        ax.barh(y, w, left=lo, height=0.45, color=color, alpha=0.35, edgecolor=color, linewidth=1.5)

    # Point estimate vertical marker
    ax.axvline(x=predicted_rul, color=HIGHLIGHT_ROSE, linestyle="-", linewidth=2.0, label=f"Point Estimate: {predicted_rul:.1f}")
    ax.scatter([predicted_rul, predicted_rul], y_pos, color=HIGHLIGHT_ROSE, s=70, zorder=5)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, color=TEXT_COLOR, fontsize=9.5, fontweight="bold")
    ax.set_xlabel("Remaining Useful Life (cycles)", color=MUTED_TEXT, fontsize=9.5)
    ax.tick_params(colors=MUTED_TEXT, labelsize=9)
    ax.set_title("Conformal Prediction Interval Comparison (Locally-Adaptive)", color=TEXT_COLOR, fontsize=11, fontweight="bold")
    ax.grid(True, linestyle=":", color=GRID_COLOR, alpha=0.6, axis="x")

    legend = ax.legend(facecolor=BG_DARK, edgecolor=GRID_COLOR, labelcolor=TEXT_COLOR, fontsize=8.5, loc="upper right")
    legend.get_frame().set_alpha(0.8)

    for spine in ax.spines.values():
        spine.set_color(GRID_COLOR)

    fig.tight_layout()
    return fig


def create_replay_trajectory_figure(
    history_df: pd.DataFrame,
    selected_cycle: int,
) -> matplotlib.figure.Figure:
    """Create historical trajectory plot with explicit visual separation between past observed
    telemetry (cycles <= selected_cycle) and future reference context (cycles > selected_cycle).
    
    Guarantees visual clarity of causal bounds with zero confusion about historical vs future data.
    """
    fig, ax = plt.subplots(figsize=(10, 4.4), facecolor=BG_DARK)
    ax.set_facecolor(CARD_BG)

    cycles = history_df[CYCLE_COLUMN].to_numpy()
    preds = history_df["predicted_rul"].to_numpy()
    lo95 = history_df["lower_95"].to_numpy()
    hi95 = history_df["upper_95"].to_numpy()

    obs_mask = cycles <= selected_cycle
    fut_mask = cycles >= selected_cycle  # Include selected_cycle for visual continuity

    # 1. Observed Past / Current Interval (cycles <= selected_cycle)
    if np.any(obs_mask):
        obs_cycles = cycles[obs_mask]
        obs_preds = preds[obs_mask]
        obs_lo = lo95[obs_mask]
        obs_hi = hi95[obs_mask]

        ax.fill_between(
            obs_cycles, obs_lo, obs_hi,
            color=ACCENT_BLUE, alpha=0.25,
            label="95% Conformal Envelope (Observed History)"
        )
        ax.plot(
            obs_cycles, obs_preds,
            color=PRIMARY_CYAN, linewidth=2.4,
            label="Observed Predicted RUL (Causal History)"
        )

    # 2. Future Reference Context (cycles > selected_cycle)
    if np.sum(cycles > selected_cycle) > 0:
        fut_cycles = cycles[fut_mask]
        fut_preds = preds[fut_mask]
        fut_lo = lo95[fut_mask]
        fut_hi = hi95[fut_mask]

        ax.plot(
            fut_cycles, fut_preds,
            color="#64748b", linestyle="--", linewidth=1.6, alpha=0.75,
            label="Future Model Predictions (Retrospective Context)"
        )
        ax.plot(
            fut_cycles, fut_hi,
            color="#475569", linestyle=":", linewidth=1.0, alpha=0.45
        )
        ax.plot(
            fut_cycles, fut_lo,
            color="#475569", linestyle=":", linewidth=1.0, alpha=0.45
        )

    # 3. Selected Cycle Marker (Current Decision Horizon)
    if selected_cycle in cycles:
        idx = int(np.where(cycles == selected_cycle)[0][0])
        sel_pred = preds[idx]
        sel_lo = lo95[idx]
        sel_hi = hi95[idx]

        # Vertical line indicating temporal decision horizon
        ax.axvline(
            x=selected_cycle, color=HIGHLIGHT_ROSE, linestyle="--", linewidth=1.8, alpha=0.9,
            label=f"Decision Horizon (t = {selected_cycle})"
        )

        # Highlight point
        ax.scatter(
            [selected_cycle], [sel_pred],
            color=HIGHLIGHT_ROSE, s=110, zorder=6,
            edgecolors="#ffffff", linewidth=1.8
        )

        # Highlight vertical error bar
        ax.vlines(
            x=selected_cycle, ymin=sel_lo, ymax=sel_hi,
            color=HIGHLIGHT_ROSE, linewidth=2.8, alpha=0.85
        )

        # Annotation badge text
        ax.annotate(
            f"t = {selected_cycle}\nRUL = {sel_pred:.1f} c",
            xy=(selected_cycle, sel_pred),
            xytext=(10, 15),
            textcoords="offset points",
            color=TEXT_COLOR,
            fontsize=8.5,
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.3", fc="#0f172a", ec=HIGHLIGHT_ROSE, alpha=0.9),
            arrowprops=dict(arrowstyle="->", color=HIGHLIGHT_ROSE, lw=1.2),
            zorder=7,
        )

    # Styling and Grid
    ax.set_title(
        f"Historical Trajectory Replay (Causal Horizon: Cycle {selected_cycle})",
        color=TEXT_COLOR, fontsize=12, pad=12, fontweight="bold"
    )
    ax.set_xlabel("Operating Cycle (time_in_cycles)", color=MUTED_TEXT, fontsize=10)
    ax.set_ylabel("Remaining Useful Life (cycles)", color=MUTED_TEXT, fontsize=10)
    ax.tick_params(colors=MUTED_TEXT, labelsize=9)
    ax.grid(True, linestyle=":", color=GRID_COLOR, alpha=0.7)
    ax.set_ylim(bottom=0.0)

    legend = ax.legend(
        facecolor=BG_DARK, edgecolor=GRID_COLOR, labelcolor=TEXT_COLOR,
        fontsize=8.5, loc="upper right"
    )
    legend.get_frame().set_alpha(0.85)

    for spine in ax.spines.values():
        spine.set_color(GRID_COLOR)

    fig.tight_layout()
    return fig


# Multi-Engine Color Palette
ENGINE_PALETTE = ["#38bdf8", "#f43f5e", "#10b981", "#f59e0b", "#a78bfa", "#34d399", "#fb7185"]


def create_correlation_heatmap_figure(
    corr_df: pd.DataFrame,
) -> matplotlib.figure.Figure:
    """Create a high-contrast dark industrial correlation matrix heatmap."""
    n_vars = len(corr_df.columns)
    fig_size = max(6.0, min(11.0, 0.75 * n_vars + 2.0))
    fig, ax = plt.subplots(figsize=(fig_size, fig_size * 0.88), facecolor=BG_DARK)
    ax.set_facecolor(CARD_BG)

    matrix = corr_df.to_numpy()
    cols = [c.replace("sensor_", "S") for c in corr_df.columns]

    im = ax.imshow(matrix, cmap="coolwarm", vmin=-1.0, vmax=1.0, aspect="auto")

    # Show values inside heatmap cells
    for i in range(len(cols)):
        for j in range(len(cols)):
            val = matrix[i, j]
            text_col = "#ffffff" if abs(val) > 0.45 else "#0f172a"
            ax.text(j, i, f"{val:.2f}", ha="center", va="center", color=text_col, fontsize=8.0, fontweight="bold")

    ax.set_xticks(range(len(cols)))
    ax.set_yticks(range(len(cols)))
    ax.set_xticklabels(cols, color=TEXT_COLOR, fontsize=8.5, rotation=45, ha="right")
    ax.set_yticklabels(cols, color=TEXT_COLOR, fontsize=8.5)
    ax.tick_params(colors=MUTED_TEXT, labelsize=8.5)

    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Pearson Correlation (r)", color=MUTED_TEXT, fontsize=9)
    cbar.ax.tick_params(colors=MUTED_TEXT, labelsize=8)
    cbar.outline.set_edgecolor(GRID_COLOR)

    ax.set_title("Cross-Sensor Pearson Correlation Matrix (Linear Associations)", color=TEXT_COLOR, fontsize=11.5, pad=12, fontweight="bold")

    for spine in ax.spines.values():
        spine.set_color(GRID_COLOR)

    fig.tight_layout()
    return fig


def create_rolling_sensor_figure(
    cycles: np.ndarray,
    raw_values: np.ndarray,
    rolling_mean: np.ndarray,
    rolling_std: np.ndarray,
    sensor_name: str,
    unit: str,
    selected_cycle: int,
) -> matplotlib.figure.Figure:
    """Create a rolling mean and ±2σ volatility envelope degradation plot."""
    fig, ax = plt.subplots(figsize=(10, 4.0), facecolor=BG_DARK)
    ax.set_facecolor(CARD_BG)

    unit_label = f" ({unit})" if unit and unit != "-" else ""

    # Raw telemetry points
    ax.scatter(cycles, raw_values, color=MUTED_TEXT, alpha=0.35, s=12, label="Raw Telemetry (Samples)")

    # ±2σ volatility band
    upper_band = rolling_mean + 2.0 * rolling_std
    lower_band = rolling_mean - 2.0 * rolling_std
    ax.fill_between(cycles, lower_band, upper_band, color=ACCENT_BLUE, alpha=0.20, label="Trailing Rolling Volatility (±2σ)")

    # Rolling mean trend
    ax.plot(cycles, rolling_mean, color=PRIMARY_CYAN, linewidth=2.4, label="Rolling Mean (Causal Trailing Window)")

    # Selected cycle reference marker
    if selected_cycle in cycles:
        idx = int(np.where(cycles == selected_cycle)[0][0])
        sel_val = raw_values[idx]
        ax.axvline(x=selected_cycle, color=HIGHLIGHT_ROSE, linestyle="--", linewidth=1.5, alpha=0.85)
        ax.scatter([selected_cycle], [sel_val], color=HIGHLIGHT_ROSE, s=90, zorder=6, edgecolors="#ffffff", linewidth=1.5)
        ax.annotate(
            f"t = {selected_cycle}\nVal = {sel_val:.2f}{unit_label}",
            xy=(selected_cycle, sel_val),
            xytext=(10, 15),
            textcoords="offset points",
            color=TEXT_COLOR,
            fontsize=8.5,
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.3", fc="#0f172a", ec=HIGHLIGHT_ROSE, alpha=0.9),
            arrowprops=dict(arrowstyle="->", color=HIGHLIGHT_ROSE, lw=1.2),
            zorder=7,
        )

    ax.set_title(f"{sensor_name} — Rolling Mean Trend & Volatility Bounds", color=TEXT_COLOR, fontsize=11.5, pad=10, fontweight="bold")
    ax.set_xlabel("Operating Cycle (time_in_cycles)", color=MUTED_TEXT, fontsize=9.5)
    ax.set_ylabel(f"Measured Amplitude{unit_label}", color=MUTED_TEXT, fontsize=9.5)
    ax.tick_params(colors=MUTED_TEXT, labelsize=8.5)
    ax.grid(True, linestyle=":", color=GRID_COLOR, alpha=0.6)

    legend = ax.legend(facecolor=BG_DARK, edgecolor=GRID_COLOR, labelcolor=TEXT_COLOR, fontsize=8.5, loc="upper left")
    legend.get_frame().set_alpha(0.85)

    for spine in ax.spines.values():
        spine.set_color(GRID_COLOR)

    fig.tight_layout()
    return fig


def create_rate_of_change_figure(
    cycles: np.ndarray,
    step_diff: np.ndarray,
    smoothed_velocity: np.ndarray,
    sensor_name: str,
    unit: str,
    selected_cycle: int,
) -> matplotlib.figure.Figure:
    """Create a 1st-difference rate-of-change and degradation velocity plot."""
    fig, ax = plt.subplots(figsize=(10, 3.4), facecolor=BG_DARK)
    ax.set_facecolor(CARD_BG)

    unit_str = f" [{unit}/cycle]" if unit and unit != "-" else " [Δ/cycle]"

    # Zero reference baseline
    ax.axhline(y=0.0, color=GRID_COLOR, linestyle="-", linewidth=1.2)

    # Step-to-step 1st difference bars
    ax.bar(cycles, step_diff, color="#475569", alpha=0.55, width=0.8, label="1st Difference (ΔX_t = X_t - X_{t-1})")

    # Smoothed velocity line
    ax.plot(cycles, smoothed_velocity, color=WARNING_AMBER, linewidth=2.0, label="Smoothed Velocity (Trailing 5-Cycle Trend)")

    if selected_cycle in cycles:
        ax.axvline(x=selected_cycle, color=HIGHLIGHT_ROSE, linestyle="--", linewidth=1.5, alpha=0.85)

    ax.set_title(f"{sensor_name} — Rate of Change & Degradation Velocity", color=TEXT_COLOR, fontsize=11, pad=10, fontweight="bold")
    ax.set_xlabel("Operating Cycle (time_in_cycles)", color=MUTED_TEXT, fontsize=9)
    ax.set_ylabel(f"Rate of Change{unit_str}", color=MUTED_TEXT, fontsize=9)
    ax.tick_params(colors=MUTED_TEXT, labelsize=8.5)
    ax.grid(True, linestyle=":", color=GRID_COLOR, alpha=0.6)

    legend = ax.legend(facecolor=BG_DARK, edgecolor=GRID_COLOR, labelcolor=TEXT_COLOR, fontsize=8.5, loc="upper right")
    legend.get_frame().set_alpha(0.85)

    for spine in ax.spines.values():
        spine.set_color(GRID_COLOR)

    fig.tight_layout()
    return fig


def create_phase_space_figure(
    cycles: np.ndarray,
    x_vals: np.ndarray,
    y_vals: np.ndarray,
    x_name: str,
    y_name: str,
    selected_cycle: int,
) -> matplotlib.figure.Figure:
    """Create a 2D sensor-to-sensor phase-space trajectory with cycle progression colormap."""
    fig, ax = plt.subplots(figsize=(8.0, 5.2), facecolor=BG_DARK)
    ax.set_facecolor(CARD_BG)

    # Connecting subtle trajectory path
    ax.plot(x_vals, y_vals, color="#334155", linewidth=1.0, alpha=0.6, zorder=2)

    # Color points along operating cycle progression
    scatter = ax.scatter(
        x_vals, y_vals, c=cycles, cmap="viridis", s=32, alpha=0.85, zorder=3, edgecolors="none"
    )

    # Starting cycle marker (Cycle 1)
    ax.scatter([x_vals[0]], [y_vals[0]], color=SUCCESS_GREEN, s=110, zorder=5, edgecolors="#ffffff", linewidth=1.5, label="Cycle 1 (Initial)")

    # Selected cycle highlight
    if selected_cycle in cycles:
        idx = int(np.where(cycles == selected_cycle)[0][0])
        ax.scatter([x_vals[idx]], [y_vals[idx]], color=HIGHLIGHT_ROSE, s=130, zorder=6, edgecolors="#ffffff", linewidth=2.0, label=f"Cycle {selected_cycle} (Current)")

    cbar = fig.colorbar(scatter, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Operating Cycle Progression", color=MUTED_TEXT, fontsize=9)
    cbar.ax.tick_params(colors=MUTED_TEXT, labelsize=8)
    cbar.outline.set_edgecolor(GRID_COLOR)

    ax.set_title(f"State-Space Phase Trajectory: {x_name} vs {y_name}", color=TEXT_COLOR, fontsize=11.5, pad=10, fontweight="bold")
    ax.set_xlabel(x_name, color=MUTED_TEXT, fontsize=9.5)
    ax.set_ylabel(y_name, color=MUTED_TEXT, fontsize=9.5)
    ax.tick_params(colors=MUTED_TEXT, labelsize=8.5)
    ax.grid(True, linestyle=":", color=GRID_COLOR, alpha=0.6)

    legend = ax.legend(facecolor=BG_DARK, edgecolor=GRID_COLOR, labelcolor=TEXT_COLOR, fontsize=8.5, loc="lower right")
    legend.get_frame().set_alpha(0.85)

    for spine in ax.spines.values():
        spine.set_color(GRID_COLOR)

    fig.tight_layout()
    return fig


def create_sensor_distribution_figure(
    early_values: np.ndarray,
    late_values: np.ndarray,
    sensor_name: str,
    unit: str,
) -> matplotlib.figure.Figure:
    """Create early-life vs late-life distribution comparison histogram/KDE."""
    fig, ax = plt.subplots(figsize=(9, 3.2), facecolor=BG_DARK)
    ax.set_facecolor(CARD_BG)

    unit_str = f" [{unit}]" if unit and unit != "-" else ""

    # Early life histogram & density
    ax.hist(early_values, bins=15, density=True, color="#38bdf8", alpha=0.45, label="Early-Life Baseline (First 25% Cycles)", edgecolor="#38bdf8")
    ax.hist(late_values, bins=15, density=True, color="#f43f5e", alpha=0.45, label="Late-Life Degradation (Final 25% Cycles)", edgecolor="#f43f5e")

    ax.set_title(f"{sensor_name} — Distributional Drift Profile (Early vs Late Life)", color=TEXT_COLOR, fontsize=11, pad=10, fontweight="bold")
    ax.set_xlabel(f"Measured Value{unit_str}", color=MUTED_TEXT, fontsize=9)
    ax.set_ylabel("Empirical Density", color=MUTED_TEXT, fontsize=9)
    ax.tick_params(colors=MUTED_TEXT, labelsize=8.5)
    ax.grid(True, linestyle=":", color=GRID_COLOR, alpha=0.6)

    legend = ax.legend(facecolor=BG_DARK, edgecolor=GRID_COLOR, labelcolor=TEXT_COLOR, fontsize=8.5, loc="upper right")
    legend.get_frame().set_alpha(0.85)

    for spine in ax.spines.values():
        spine.set_color(GRID_COLOR)

    fig.tight_layout()
    return fig


def create_multi_engine_rul_figure(
    trajectories: dict[int, pd.DataFrame],
    current_cycles: dict[int, int] | None = None,
    normalized: bool = False,
) -> matplotlib.figure.Figure:
    """Create comparative multi-engine RUL trajectory overlays with 95% conformal bounds."""
    fig, ax = plt.subplots(figsize=(10.5, 4.8), facecolor=BG_DARK)
    ax.set_facecolor(CARD_BG)

    x_col = "normalized_lifecycle_pct" if normalized else CYCLE_COLUMN
    x_label = "Normalized Lifecycle Elapsed (%)" if normalized else "Operating Cycle (time_in_cycles)"
    title_suffix = " (Normalized Lifecycle Alignment)" if normalized else " (Absolute Operating Cycles)"

    for idx, (eid, df) in enumerate(trajectories.items()):
        color = ENGINE_PALETTE[idx % len(ENGINE_PALETTE)]
        x_vals = df[x_col].to_numpy()
        preds = df["predicted_rul"].to_numpy()
        lo95 = df["lower_95"].to_numpy()
        hi95 = df["upper_95"].to_numpy()

        # 95% conformal uncertainty band
        ax.fill_between(x_vals, lo95, hi95, color=color, alpha=0.15)

        # Trajectory line
        ax.plot(x_vals, preds, color=color, linewidth=2.0, label=f"Engine #{eid}")

        # Highlight current cycle
        if current_cycles and eid in current_cycles:
            sel_c = current_cycles[eid]
            match_row = df.loc[df[CYCLE_COLUMN] == sel_c]
            if not match_row.empty:
                x_pos = match_row[x_col].iloc[0]
                y_pos = match_row["predicted_rul"].iloc[0]
                ax.scatter([x_pos], [y_pos], color=color, s=80, zorder=5, edgecolors="#ffffff", linewidth=1.5)

    ax.set_title(f"Multi-Engine RUL Trajectory Comparison & 95% Conformal Envelopes{title_suffix}", color=TEXT_COLOR, fontsize=12, pad=12, fontweight="bold")
    ax.set_xlabel(x_label, color=MUTED_TEXT, fontsize=10)
    ax.set_ylabel("Remaining Useful Life (cycles)", color=MUTED_TEXT, fontsize=10)
    ax.tick_params(colors=MUTED_TEXT, labelsize=9)
    ax.grid(True, linestyle=":", color=GRID_COLOR, alpha=0.7)
    ax.set_ylim(bottom=0.0)

    legend = ax.legend(facecolor=BG_DARK, edgecolor=GRID_COLOR, labelcolor=TEXT_COLOR, fontsize=8.5, loc="upper right")
    legend.get_frame().set_alpha(0.85)

    for spine in ax.spines.values():
        spine.set_color(GRID_COLOR)

    fig.tight_layout()
    return fig


def create_multi_engine_sensor_figure(
    active_df: pd.DataFrame,
    engine_ids: Sequence[int],
    sensor_col: str,
    sensor_name: str,
    unit: str,
    normalized: bool = False,
) -> matplotlib.figure.Figure:
    """Superimpose multi-engine telemetry signatures for a common sensor channel."""
    fig, ax = plt.subplots(figsize=(10.5, 4.4), facecolor=BG_DARK)
    ax.set_facecolor(CARD_BG)

    unit_str = f" [{unit}]" if unit and unit != "-" else ""
    x_label = "Normalized Lifecycle Elapsed (%)" if normalized else "Operating Cycle (time_in_cycles)"
    title_suffix = " (Normalized Lifecycle Alignment)" if normalized else " (Absolute Cycles)"

    for idx, eid in enumerate(engine_ids):
        edf = active_df.loc[active_df[ID_COLUMN] == eid].sort_values(CYCLE_COLUMN).copy()
        if edf.empty or sensor_col not in edf.columns:
            continue

        color = ENGINE_PALETTE[idx % len(ENGINE_PALETTE)]
        max_c = float(edf[CYCLE_COLUMN].max())
        if normalized and max_c > 0:
            x_vals = (edf[CYCLE_COLUMN].to_numpy() / max_c) * 100.0
        else:
            x_vals = edf[CYCLE_COLUMN].to_numpy()

        y_vals = edf[sensor_col].to_numpy()
        ax.plot(x_vals, y_vals, color=color, linewidth=1.8, label=f"Engine #{eid}")

    ax.set_title(f"{sensor_name} — Multi-Engine Telemetry Trajectory{title_suffix}", color=TEXT_COLOR, fontsize=11.5, pad=10, fontweight="bold")
    ax.set_xlabel(x_label, color=MUTED_TEXT, fontsize=9.5)
    ax.set_ylabel(f"Measured Amplitude{unit_str}", color=MUTED_TEXT, fontsize=9.5)
    ax.tick_params(colors=MUTED_TEXT, labelsize=8.5)
    ax.grid(True, linestyle=":", color=GRID_COLOR, alpha=0.6)

    legend = ax.legend(facecolor=BG_DARK, edgecolor=GRID_COLOR, labelcolor=TEXT_COLOR, fontsize=8.5, loc="best")
    legend.get_frame().set_alpha(0.85)

    for spine in ax.spines.values():
        spine.set_color(GRID_COLOR)

    fig.tight_layout()
    return fig

