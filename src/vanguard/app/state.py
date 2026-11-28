"""Centralized Streamlit Session State Management for the VANGUARD Aerospace Dashboard.

Provides type-safe state initialization, validation, and reactive accessors
to guarantee predictable state continuity across all six command-centre pages.
"""

from __future__ import annotations

from typing import Any, Sequence
import pandas as pd
import streamlit as st

from vanguard.config import ID_COLUMN, CYCLE_COLUMN

# Authoritative Page Identifiers and Metadata
PAGE_FLEET_OVERVIEW = "fleet_overview"
PAGE_TURBOFAN_VISUALIZER = "turbofan_visualizer"
PAGE_TRAJECTORY_REPLAY = "trajectory_replay"
PAGE_SENSOR_ANALYTICS = "sensor_analytics"
PAGE_ENGINE_COMPARISON = "engine_comparison"
PAGE_REPORT_GOVERNANCE = "report_governance"

PAGE_ORDER: list[str] = [
    PAGE_FLEET_OVERVIEW,
    PAGE_TURBOFAN_VISUALIZER,
    PAGE_TRAJECTORY_REPLAY,
    PAGE_SENSOR_ANALYTICS,
    PAGE_ENGINE_COMPARISON,
    PAGE_REPORT_GOVERNANCE,
]

PAGE_METADATA: dict[str, dict[str, str]] = {
    PAGE_FLEET_OVERVIEW: {
        "title": "Fleet Command Center",
        "short_title": "Fleet Overview",
        "icon": "🌐",
        "tag": "FLEET STATUS",
        "desc": "High-level fleet readiness, distribution metrics, and risk matrix.",
    },
    PAGE_TURBOFAN_VISUALIZER: {
        "title": "Illustrative 3D Turbofan Visualization",
        "short_title": "3D Visualizer",
        "icon": "✈️",
        "tag": "3D VISUALIZATION",
        "desc": "Interactive 3D mechanical assembly with cutaway controls and visual health indicators.",
    },
    PAGE_TRAJECTORY_REPLAY: {
        "title": "Trajectory Analysis & Historical Replay",
        "short_title": "Trajectory & Replay",
        "icon": "⏱️",
        "tag": "CAUSAL REPLAY",
        "desc": "Step-by-step historical cycle playback with conformal uncertainty envelope.",
    },
    PAGE_SENSOR_ANALYTICS: {
        "title": "Deep Sensor Analytics & Forensics",
        "short_title": "Sensor Analytics",
        "icon": "🔬",
        "tag": "SENSOR MATRIX",
        "desc": "Multi-channel sensor signatures, correlation phase plots, and drift rates.",
    },
    PAGE_ENGINE_COMPARISON: {
        "title": "Multi-Engine Fleet Comparison",
        "short_title": "Fleet Comparison",
        "icon": "⚖️",
        "tag": "COMPARISON",
        "desc": "Comparative diagnostics across multiple turbofan units with normalized wear alignment.",
    },
    PAGE_REPORT_GOVERNANCE: {
        "title": "Diagnostic Reports & Governance",
        "short_title": "Reports & Governance",
        "icon": "📋",
        "tag": "AUDIT & EXPORT",
        "desc": "One-click PDF diagnostic report generation and research governance registers.",
    },
}

PAGE_DEFINITIONS = PAGE_METADATA

DEFAULT_SENSORS = ["sensor_2", "sensor_4", "sensor_11", "sensor_12"]

DEFAULT_STATE_VALUES: dict[str, Any] = {
    "current_page": PAGE_FLEET_OVERVIEW,
    "presentation_mode": False,
    "telemetry_source": "NASA C-MAPSS FD001 (Built-in)",
    "custom_telemetry_df": None,
    "selected_engine_id": 1,
    "selected_cycle": 31,
    "confidence_level": 0.95,
    "compare_engine_ids": [31, 35, 100],
    "replay_is_playing": False,
    "replay_speed": 1.0,
    "replay_step_delay": 0.60,
    "sidebar_cycle_slider": 31,
    "scrubber_slider": 31,
    "selected_sensors": DEFAULT_SENSORS.copy(),
    "threejs_cutaway_mode": "cutaway_90",
    "reduced_motion": False,
}


def init_session_state(force_reset: bool = False) -> None:
    """Initialize all session state variables with default values if not present."""
    for key, val in DEFAULT_STATE_VALUES.items():
        if key not in st.session_state or force_reset:
            st.session_state[key] = val


def get_state(key: str, default: Any = None) -> Any:
    """Retrieve a session state variable safely."""
    init_session_state()
    return st.session_state.get(key, default)


def set_state(key: str, value: Any) -> None:
    """Set a session state variable safely."""
    init_session_state()
    st.session_state[key] = value


def set_active_page(page_id: str) -> None:
    """Switch the active command-centre page with validation."""
    if page_id not in PAGE_METADATA:
        raise ValueError(f"Unknown page identifier: '{page_id}'. Valid pages: {list(PAGE_METADATA.keys())}")
    st.session_state["current_page"] = page_id


def set_active_engine(engine_id: int, max_cycle: int | None = None) -> None:
    """Select active engine unit and defensively align cycle bounds."""
    init_session_state()
    st.session_state["selected_engine_id"] = int(engine_id)
    if max_cycle is not None:
        # Default to terminal cycle of the engine
        st.session_state["selected_cycle"] = int(max_cycle)


def set_active_cycle(cycle: int, min_cycle: int = 1, max_cycle: int | None = None) -> None:
    """Set active cycle clamped within valid operating limits."""
    init_session_state()
    c = int(cycle)
    if c < min_cycle:
        c = min_cycle
    if max_cycle is not None and c > max_cycle:
        c = max_cycle
    st.session_state["selected_cycle"] = c


def toggle_presentation_mode() -> bool:
    """Toggle the presentation mode flag and return new state."""
    init_session_state()
    new_val = not st.session_state.get("presentation_mode", False)
    st.session_state["presentation_mode"] = new_val
    return new_val


def toggle_reduced_motion() -> bool:
    """Toggle reduced-motion accessibility preference."""
    init_session_state()
    new_val = not st.session_state.get("reduced_motion", False)
    st.session_state["reduced_motion"] = new_val
    return new_val
