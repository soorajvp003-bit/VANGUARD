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

from vanguard.config import CYCLE_COLUMN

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
            label="Future Reference (Retrospective Ground Truth)"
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

