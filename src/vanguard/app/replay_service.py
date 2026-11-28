"""Causal Historical Replay Service for the VANGUARD Aerospace Dashboard.

Provides transport controls, lifecycle milestone detection, and state transitions
for sequential engine trajectory playback while enforcing strict causal isolation
(zero future-cycle data leakage).
"""

from __future__ import annotations

import time
from typing import Any, Sequence
import pandas as pd
import streamlit as st

from vanguard.app.inference import classify_health_category
from vanguard.app.state import get_state, init_session_state, set_active_cycle, set_state
from vanguard.config import CYCLE_COLUMN

SPEED_PRESETS = {
    "0.5x (Slow)": 0.5,
    "1.0x (Normal)": 1.0,
    "2.0x (Fast)": 2.0,
    "5.0x (Max)": 5.0,
}

BASE_STEP_DELAY_SECONDS = 0.60


def get_replay_state() -> dict[str, Any]:
    """Retrieve the current playback transport state dictionary."""
    init_session_state()
    return {
        "is_playing": bool(get_state("replay_is_playing", False)),
        "speed": float(get_state("replay_speed", 1.0)),
        "selected_cycle": int(get_state("selected_cycle", 1)),
        "step_delay": float(get_state("replay_step_delay", 0.60)),
    }


def set_replay_speed(speed: float) -> None:
    """Set playback speed multiplier and update frame delay."""
    init_session_state()
    sp = float(speed)
    if sp <= 0:
        sp = 1.0
    delay = BASE_STEP_DELAY_SECONDS / sp
    set_state("replay_speed", sp)
    set_state("replay_step_delay", delay)


def toggle_replay_playback(min_cycle: int, max_cycle: int) -> bool:
    """Toggle play/pause state. If at terminal cycle, automatically restart from min_cycle."""
    init_session_state()
    curr_playing = get_state("replay_is_playing", False)
    curr_cycle = get_state("selected_cycle", min_cycle)

    if not curr_playing:
        # Starting playback
        if curr_cycle >= max_cycle:
            # Auto-restart from the beginning if user hits play at terminal
            set_active_cycle(min_cycle, min_cycle, max_cycle)
        set_state("replay_is_playing", True)
        return True
    else:
        # Pausing playback
        set_state("replay_is_playing", False)
        return False


def step_replay(direction: int, min_cycle: int, max_cycle: int) -> int:
    """Step the current cycle forward (+1) or backward (-1) and pause playback."""
    init_session_state()
    set_state("replay_is_playing", False)  # Manual stepping pauses playback
    curr = int(get_state("selected_cycle", min_cycle))
    new_cycle = curr + int(direction)
    set_active_cycle(new_cycle, min_cycle, max_cycle)
    return int(get_state("selected_cycle"))


def jump_to_cycle(target_cycle: int, min_cycle: int, max_cycle: int) -> int:
    """Jump directly to a specific cycle and pause playback."""
    init_session_state()
    set_state("replay_is_playing", False)
    set_active_cycle(target_cycle, min_cycle, max_cycle)
    return int(get_state("selected_cycle"))


def stop_replay() -> None:
    """Explicitly halt playback without changing the current cycle."""
    init_session_state()
    set_state("replay_is_playing", False)


def is_at_start(min_cycle: int = 1) -> bool:
    """Return True if currently at or before the minimum cycle."""
    init_session_state()
    return int(get_state("selected_cycle", min_cycle)) <= min_cycle


def is_at_end(max_cycle: int) -> bool:
    """Return True if currently at or beyond the maximum cycle."""
    init_session_state()
    return int(get_state("selected_cycle", max_cycle)) >= max_cycle


def get_milestone_events(hist_preds: pd.DataFrame) -> list[dict[str, Any]]:
    """Identify the exact historical cycles where health transitions occurred.
    
    Returns chronological list of milestone transition events.
    """
    if hist_preds.empty or "predicted_rul" not in hist_preds.columns:
        return []

    sorted_df = hist_preds.sort_values(CYCLE_COLUMN).reset_index(drop=True)
    milestones: list[dict[str, Any]] = []
    seen_categories: set[str] = set()

    for _, row in sorted_df.iterrows():
        cyc = int(row[CYCLE_COLUMN])
        rul = float(row["predicted_rul"])
        cat, color, desc = classify_health_category(rul)

        if cat not in seen_categories:
            seen_categories.add(cat)
            milestones.append({
                "cycle": cyc,
                "category": cat,
                "color": color,
                "rul": rul,
                "description": desc,
            })

    return milestones
