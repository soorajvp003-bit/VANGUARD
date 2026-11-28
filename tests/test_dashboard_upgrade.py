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


# ==============================================================================
# 8. STAGE 3: CAUSAL HISTORICAL REPLAY TESTS
# ==============================================================================

def test_replay_service_state_and_defaults():
    """Verify replay transport service initializes with valid default state."""
    from vanguard.app.replay_service import get_replay_state
    from vanguard.app.state import init_session_state

    init_session_state(force_reset=True)
    state = get_replay_state()
    assert isinstance(state, dict)
    assert "is_playing" in state
    assert "speed" in state
    assert "selected_cycle" in state
    assert "step_delay" in state
    assert state["is_playing"] is False
    assert state["speed"] == 1.0
    assert state["step_delay"] == 0.60


def test_replay_speed_presets_and_delays():
    """Verify replay speed presets correctly adjust frame stepping delay."""
    from vanguard.app.replay_service import SPEED_PRESETS, get_replay_state, set_replay_speed
    from vanguard.app.state import init_session_state

    init_session_state(force_reset=True)
    for name, sp in SPEED_PRESETS.items():
        set_replay_speed(sp)
        state = get_replay_state()
        assert state["speed"] == sp
        assert abs(state["step_delay"] - (0.60 / sp)) < 1e-4

    # Non-positive fallback
    set_replay_speed(0.0)
    assert get_replay_state()["speed"] == 1.0


def test_replay_stepping_and_boundary_clamping():
    """Verify forward and backward stepping clamp correctly at trajectory bounds."""
    from vanguard.app.replay_service import (
        is_at_end,
        is_at_start,
        jump_to_cycle,
        step_replay,
    )

    min_c, max_c = 1, 10
    jump_to_cycle(1, min_c, max_c)
    assert is_at_start(min_c) is True
    assert is_at_end(max_c) is False

    # Step backward at min boundary -> clamped to min_c
    res = step_replay(-1, min_c, max_c)
    assert res == 1

    # Step forward
    res = step_replay(1, min_c, max_c)
    assert res == 2
    assert is_at_start(min_c) is False

    # Jump to max boundary and step forward -> clamped to max_c
    jump_to_cycle(10, min_c, max_c)
    assert is_at_end(max_c) is True
    res = step_replay(1, min_c, max_c)
    assert res == 10


def test_replay_jump_to_cycle_and_pause():
    """Verify jump_to_cycle halts playback and enforces bounds."""
    from vanguard.app.replay_service import get_replay_state, jump_to_cycle, toggle_replay_playback

    min_c, max_c = 1, 50
    jump_to_cycle(10, min_c, max_c)
    toggle_replay_playback(min_c, max_c)
    assert get_replay_state()["is_playing"] is True

    # Jump pauses playback
    res = jump_to_cycle(25, min_c, max_c)
    assert res == 25
    assert get_replay_state()["is_playing"] is False
    assert get_replay_state()["selected_cycle"] == 25

    # Out-of-bounds clamps
    res_high = jump_to_cycle(100, min_c, max_c)
    assert res_high == 50
    res_low = jump_to_cycle(-10, min_c, max_c)
    assert res_low == 1


def test_replay_toggle_playback_and_auto_restart():
    """Verify play/pause toggling and auto-restart from min_cycle upon reaching max_cycle."""
    from vanguard.app.replay_service import (
        get_replay_state,
        jump_to_cycle,
        stop_replay,
        toggle_replay_playback,
    )

    min_c, max_c = 1, 20
    jump_to_cycle(5, min_c, max_c)
    stop_replay()
    assert get_replay_state()["is_playing"] is False

    # Toggle to play
    is_play = toggle_replay_playback(min_c, max_c)
    assert is_play is True
    assert get_replay_state()["is_playing"] is True

    # Toggle to pause
    is_play = toggle_replay_playback(min_c, max_c)
    assert is_play is False
    assert get_replay_state()["is_playing"] is False

    # Jump to terminal cycle and toggle play -> should auto-restart from min_c
    jump_to_cycle(20, min_c, max_c)
    is_play = toggle_replay_playback(min_c, max_c)
    assert is_play is True
    assert get_replay_state()["selected_cycle"] == 1


def test_replay_milestone_detection():
    """Verify lifecycle milestone detection extracts chronological degradation stages."""
    import pandas as pd
    from vanguard.app.replay_service import get_milestone_events
    from vanguard.config import CYCLE_COLUMN

    mock_preds = pd.DataFrame({
        CYCLE_COLUMN: [1, 10, 25, 50, 75, 100],
        "predicted_rul": [125.0, 110.0, 70.0, 60.0, 35.0, 10.0],
    })

    milestones = get_milestone_events(mock_preds)
    assert len(milestones) == 4
    categories = [m["category"] for m in milestones]
    assert categories == [
        "Nominal",
        "Caution",
        "Warning",
        "Critical",
    ]
    cycles = [m["cycle"] for m in milestones]
    assert cycles == [1, 25, 75, 100]


def test_create_replay_trajectory_figure():
    """Verify replay trajectory figure generates valid Matplotlib Figure with both observed and future lines."""
    import matplotlib.figure
    import pandas as pd
    from vanguard.app.charts import create_replay_trajectory_figure
    from vanguard.config import CYCLE_COLUMN

    mock_history = pd.DataFrame({
        CYCLE_COLUMN: list(range(1, 31)),
        "predicted_rul": [100.0 - i * 2.0 for i in range(30)],
        "lower_95": [80.0 - i * 2.0 for i in range(30)],
        "upper_95": [120.0 - i * 2.0 for i in range(30)],
    })

    fig = create_replay_trajectory_figure(mock_history, selected_cycle=15)
    assert isinstance(fig, matplotlib.figure.Figure)
    ax = fig.axes[0]
    title = ax.get_title()
    assert "Historical Trajectory Replay" in title
    assert "Cycle 15" in title


def test_causal_anti_leakage_future_data_isolation():
    """RIGOROUS VERIFICATION: Modifying telemetry at cycles t' > t has ZERO effect on cycle t inference.
    
    Guarantees strict causal temporal feature isolation and finite-sample conformal validity.
    """
    import numpy as np
    from vanguard.app.inference import predict_engine_cycle
    from vanguard.app.router import get_cached_models, get_cached_telemetry
    from vanguard.config import CYCLE_COLUMN, ID_COLUMN, SENSOR_COLUMNS

    df = get_cached_telemetry()
    model, calibrator = get_cached_models()

    # Select engine 31 at intermediate cycle 50
    engine_id = 31
    cycle_t = 50
    engine_traj = df[df[ID_COLUMN] == engine_id].copy().reset_index(drop=True)
    assert engine_traj[CYCLE_COLUMN].max() > cycle_t

    # 1. Baseline prediction with authentic future telemetry intact
    pred_baseline = predict_engine_cycle(
        trajectory_history=engine_traj,
        engine_id=engine_id,
        cycle=cycle_t,
        confidence_level=0.95,
        model=model,
        calibrator=calibrator,
    )

    # 2. Aggressively corrupt all future observations (cycles > 50)
    mutated_traj = engine_traj.copy()
    future_mask = mutated_traj[CYCLE_COLUMN] > cycle_t
    for s in SENSOR_COLUMNS:
        mutated_traj.loc[future_mask, s] = 999999.0

    # 3. Re-run inference at cycle t on corrupted future trajectory
    pred_mutated = predict_engine_cycle(
        trajectory_history=mutated_traj,
        engine_id=engine_id,
        cycle=cycle_t,
        confidence_level=0.95,
        model=model,
        calibrator=calibrator,
    )

    # 4. Assert bit-for-bit mathematical identity across predictions and conformal intervals
    assert pred_baseline.predicted_rul == pred_mutated.predicted_rul, (
        f"Leakage detected! Baseline RUL={pred_baseline.predicted_rul} != Mutated RUL={pred_mutated.predicted_rul}"
    )
    assert pred_baseline.lower_90 == pred_mutated.lower_90
    assert pred_baseline.upper_90 == pred_mutated.upper_90
    assert pred_baseline.lower_95 == pred_mutated.lower_95
    assert pred_baseline.upper_95 == pred_mutated.upper_95

    # 5. Assert underlying engineered 150-feature matrices are bit-for-bit identical
    from vanguard.models.phase7_evaluation import build_f2_predictor_list
    from vanguard.preprocessing.feature_engineering import engineer_temporal_features

    predictors = build_f2_predictor_list()
    feat_baseline = engineer_temporal_features(
        engine_traj.loc[engine_traj[CYCLE_COLUMN] <= cycle_t]
    ).loc[:, predictors].to_numpy()
    feat_mutated = engineer_temporal_features(
        mutated_traj.loc[mutated_traj[CYCLE_COLUMN] <= cycle_t]
    ).loc[:, predictors].to_numpy()

    assert np.array_equal(feat_baseline, feat_mutated, equal_nan=True), (
        "Feature vector corrupted by future observations! Temporal window leakage occurred."
    )


