"""Unit and state-management tests for the VANGUARD Dashboard Upgrade (Stage 1).

Verifies:
1. Centralized session-state initialization, defaults, and type safety.
2. Active page navigation and validation of all 6 command modules.
3. Engine selection and operating cycle clamping.
4. Presentation mode and reduced-motion accessibility toggles.
5. Page renderer availability and signature integrity.
6. Caching and router integration.
"""

from __future__ import annotations

import pytest
import streamlit as st

from vanguard.app.state import (
    PAGE_DEFINITIONS,
    PAGE_ENGINE_COMPARISON,
    PAGE_FLEET_OVERVIEW,
    PAGE_METADATA,
    PAGE_ORDER,
    PAGE_REPORT_GOVERNANCE,
    PAGE_SENSOR_ANALYTICS,
    PAGE_TRAJECTORY_REPLAY,
    PAGE_TURBOFAN_VISUALIZER,
    get_state,
    init_session_state,
    set_active_cycle,
    set_active_engine,
    set_active_page,
    set_state,
    toggle_presentation_mode,
    toggle_reduced_motion,
)


@pytest.fixture(autouse=True)
def clean_streamlit_session():
    """Ensure a clean session state dictionary before each test."""
    st.session_state.clear()
    yield
    st.session_state.clear()


# ==============================================================================
# 1. SESSION STATE INITIALIZATION & DEFAULTS
# ==============================================================================

def test_session_state_initialization_defaults():
    """Verify all default session state variables are initialized."""
    init_session_state()

    assert st.session_state["current_page"] == PAGE_FLEET_OVERVIEW
    assert st.session_state["presentation_mode"] is False
    assert st.session_state["telemetry_source"] == "NASA C-MAPSS FD001 (Built-in)"
    assert st.session_state["custom_telemetry_df"] is None
    assert st.session_state["selected_engine_id"] == 1
    assert st.session_state["selected_cycle"] == 31
    assert st.session_state["confidence_level"] == 0.95
    assert st.session_state["compare_engine_ids"] == [31, 35, 100]
    assert st.session_state["replay_is_playing"] is False
    assert st.session_state["replay_speed"] == 1.0
    assert st.session_state["reduced_motion"] is False
    assert len(st.session_state["selected_sensors"]) == 4


def test_get_and_set_state():
    """Verify safe retrieval and modification of session state."""
    init_session_state()

    set_state("test_key", 42)
    assert get_state("test_key") == 42
    assert get_state("non_existent_key", "default_val") == "default_val"


def test_force_reset_session_state():
    """Verify force reset restores default values."""
    init_session_state()
    set_state("selected_engine_id", 99)
    assert get_state("selected_engine_id") == 99

    init_session_state(force_reset=True)
    assert get_state("selected_engine_id") == 1


# ==============================================================================
# 2. PAGE NAVIGATION & METADATA INTEGRITY
# ==============================================================================

def test_six_pages_defined_and_ordered():
    """Verify exactly six command-centre pages are defined in order."""
    assert len(PAGE_ORDER) == 6
    expected_pages = [
        PAGE_FLEET_OVERVIEW,
        PAGE_TURBOFAN_VISUALIZER,
        PAGE_TRAJECTORY_REPLAY,
        PAGE_SENSOR_ANALYTICS,
        PAGE_ENGINE_COMPARISON,
        PAGE_REPORT_GOVERNANCE,
    ]
    assert PAGE_ORDER == expected_pages


def test_page_metadata_completeness():
    """Verify each page has required metadata keys."""
    required_keys = {"title", "short_title", "icon", "tag", "desc"}
    for page_id in PAGE_ORDER:
        assert page_id in PAGE_METADATA
        meta = PAGE_METADATA[page_id]
        assert required_keys.issubset(meta.keys())
        assert len(meta["title"]) > 0
        assert len(meta["icon"]) > 0


def test_set_active_page_valid_and_invalid():
    """Verify switching pages updates state, and invalid page IDs raise ValueError."""
    init_session_state()

    set_active_page(PAGE_TURBOFAN_VISUALIZER)
    assert get_state("current_page") == PAGE_TURBOFAN_VISUALIZER

    set_active_page(PAGE_REPORT_GOVERNANCE)
    assert get_state("current_page") == PAGE_REPORT_GOVERNANCE

    with pytest.raises(ValueError, match="Unknown page identifier"):
        set_active_page("invalid_unknown_page")


# ==============================================================================
# 3. ENGINE SELECTION & CYCLE CLAMPING
# ==============================================================================

def test_set_active_engine():
    """Verify setting active engine updates ID and optionally aligns cycle."""
    init_session_state()

    set_active_engine(31, max_cycle=196)
    assert get_state("selected_engine_id") == 31
    assert get_state("selected_cycle") == 196


def test_set_active_cycle_clamping():
    """Verify cycle setting clamps within min and max boundaries."""
    init_session_state()

    # Normal setting within bounds
    set_active_cycle(50, min_cycle=1, max_cycle=196)
    assert get_state("selected_cycle") == 50

    # Below minimum cycle
    set_active_cycle(-10, min_cycle=1, max_cycle=196)
    assert get_state("selected_cycle") == 1

    # Above maximum cycle
    set_active_cycle(250, min_cycle=1, max_cycle=196)
    assert get_state("selected_cycle") == 196


# ==============================================================================
# 4. PRESENTATION MODE & ACCESSIBILITY TOGGLES
# ==============================================================================

def test_toggle_presentation_mode():
    """Verify presentation mode toggles correctly."""
    init_session_state()
    assert get_state("presentation_mode") is False

    new_val = toggle_presentation_mode()
    assert new_val is True
    assert get_state("presentation_mode") is True

    new_val = toggle_presentation_mode()
    assert new_val is False
    assert get_state("presentation_mode") is False


def test_toggle_reduced_motion():
    """Verify reduced motion toggles correctly."""
    init_session_state()
    assert get_state("reduced_motion") is False

    new_val = toggle_reduced_motion()
    assert new_val is True
    assert get_state("reduced_motion") is True


# ==============================================================================
# 5. PAGE MODULE RENDERERS AVAILABILITY
# ==============================================================================

def test_page_renderers_importable_and_callable():
    """Verify all six page renderer functions exist and are callable."""
    from vanguard.app.pages.page_1_fleet_overview import render_page_fleet_overview
    from vanguard.app.pages.page_2_turbofan_visualizer import render_page_turbofan_visualizer
    from vanguard.app.pages.page_3_trajectory_replay import render_page_trajectory_replay
    from vanguard.app.pages.page_4_sensor_analytics import render_page_sensor_analytics
    from vanguard.app.pages.page_5_engine_comparison import render_page_engine_comparison
    from vanguard.app.pages.page_6_report_governance import render_page_report_governance

    assert callable(render_page_fleet_overview)
    assert callable(render_page_turbofan_visualizer)
    assert callable(render_page_trajectory_replay)
    assert callable(render_page_sensor_analytics)
    assert callable(render_page_engine_comparison)
    assert callable(render_page_report_governance)


# ==============================================================================
# 6. ROUTER MAIN FUNCTION INTEGRITY
# ==============================================================================

def test_router_module_functions():
    """Verify router module exports main and caching functions."""
    from vanguard.app.router import (
        get_cached_models,
        get_cached_telemetry,
        get_cached_trajectory_predictions,
        main,
    )

    assert callable(main)
    assert callable(get_cached_models)
    assert callable(get_cached_telemetry)
    assert callable(get_cached_trajectory_predictions)


# ==============================================================================
# 7. STAGE 2: 3D TURBOFAN VISUALIZATION TESTS
# ==============================================================================

def test_threejs_local_assets_exist():
    """Verify local Three.js and OrbitControls bundles exist and have non-zero size."""
    from vanguard.app.threejs_viewer import ORBIT_CONTROLS_PATH, THREE_JS_PATH, load_local_js_bundle

    assert THREE_JS_PATH.exists(), f"Missing local Three.js bundle at {THREE_JS_PATH}"
    assert ORBIT_CONTROLS_PATH.exists(), f"Missing local OrbitControls at {ORBIT_CONTROLS_PATH}"
    assert THREE_JS_PATH.stat().st_size > 100_000, "three.min.js file unexpectedly small"
    assert ORBIT_CONTROLS_PATH.stat().st_size > 10_000, "OrbitControls.js file unexpectedly small"

    three_code, orbit_code = load_local_js_bundle()
    assert len(three_code) > 100_000
    assert len(orbit_code) > 10_000


def test_threejs_html_generation_structure():
    """Verify generated 3D HTML contains required DOM elements, controls, and canvas container."""
    from vanguard.app.threejs_viewer import generate_turbofan_html

    html = generate_turbofan_html(height=560, reduced_motion=False)
    assert isinstance(html, str)
    assert "<!DOCTYPE html>" in html
    assert 'id="canvas-container"' in html
    assert 'id="fps-counter"' in html
    assert "OrbitControls" in html
    assert "setCutawayMode" in html
    assert "highlightSection" in html
    assert "toggleAnimation" in html
    assert "toggleAirflow" in html
    assert "resetCamera" in html


def test_threejs_html_reduced_motion_config():
    """Verify reduced_motion flag is correctly embedded in configuration JSON."""
    from vanguard.app.threejs_viewer import generate_turbofan_html

    html_active = generate_turbofan_html(reduced_motion=True)
    assert '"reducedMotion": true' in html_active

    html_inactive = generate_turbofan_html(reduced_motion=False)
    assert '"reducedMotion": false' in html_inactive


def test_threejs_html_cutaway_and_highlight_modes():
    """Verify cutaway and highlight mode parameters configure HTML properly."""
    from vanguard.app.threejs_viewer import generate_turbofan_html

    html = generate_turbofan_html(initial_cutaway="cutaway_180", initial_highlight="combustor")
    assert '"initialCutaway": "cutaway_180"' in html
    assert '"initialHighlight": "combustor"' in html


def test_threejs_html_webgl_fallback_present():
    """Verify graceful WebGL failure fallback screen exists in DOM."""
    from vanguard.app.threejs_viewer import generate_turbofan_html

    html = generate_turbofan_html()
    assert 'id="webgl-fallback"' in html
    assert "WebGL 3D Context Unavailable" in html
    assert "hasWebGL" in html


def test_threejs_html_mandatory_disclaimer_present():
    """Verify the mandatory educational disclaimer is present in the 3D HUD."""
    from vanguard.app.threejs_viewer import generate_turbofan_html

    html = generate_turbofan_html()
    assert "hud-disclaimer" in html
    assert "Illustrative Visualization" in html
    assert "Not a validated physical digital twin" in html


def test_render_turbofan_3d_viewer_callable():
    """Verify the Streamlit component wrapper function is callable."""
    from vanguard.app.threejs_viewer import render_turbofan_3d_viewer
    assert callable(render_turbofan_3d_viewer)

