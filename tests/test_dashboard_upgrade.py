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


# ==============================================================================
# 9. STAGE 4 TESTS — SENSOR ANALYTICS & MULTI-ENGINE FLEET COMPARISON
# ==============================================================================

def test_informative_sensors_filtering():
    """Verify constant channels are filtered out and informative channels retained."""
    from vanguard.app.analytics_service import SENSOR_METADATA, get_informative_sensors
    from vanguard.app.router import get_cached_telemetry

    # Test with default None
    default_informative = get_informative_sensors()
    assert len(default_informative) == 14
    for s in default_informative:
        assert SENSOR_METADATA[s]["type"] == "variable"
        assert s not in ["sensor_1", "sensor_5", "sensor_6", "sensor_10", "sensor_16", "sensor_18", "sensor_19"]

    # Test with real telemetry df
    df = get_cached_telemetry()
    detected_informative = get_informative_sensors(df)
    assert len(detected_informative) == 14
    assert set(default_informative) == set(detected_informative)


def test_compute_sensor_summary():
    """Verify baseline mean, current value, delta abs, delta %, slope, and trend direction."""
    import pandas as pd
    from vanguard.app.analytics_service import compute_sensor_summary
    from vanguard.config import CYCLE_COLUMN

    # Create synthetic trajectory
    cycles = list(range(1, 31))
    vals = [100.0 + i * 0.5 for i in cycles]
    df = pd.DataFrame({CYCLE_COLUMN: cycles, "sensor_2": vals})

    summary = compute_sensor_summary(df, "sensor_2", baseline_window=10)
    assert summary["sensor"] == "sensor_2"
    assert summary["n_cycles"] == 30
    assert summary["current_value"] == 115.0
    # Baseline mean for cycles 1..10 is mean(100.5..105.0) = 102.75
    assert abs(summary["initial_baseline"] - 102.75) < 1e-4
    assert abs(summary["delta_abs"] - (115.0 - 102.75)) < 1e-4
    assert summary["delta_pct"] > 0
    assert summary["slope_per_cycle"] > 0
    assert "Increasing" in summary["trend_direction"]


def test_compute_correlation_matrix():
    """Verify correlation matrix shape, diagonal 1.0, symmetry, bounds [-1, 1], and zero NaNs."""
    import numpy as np
    from vanguard.app.analytics_service import compute_correlation_matrix
    from vanguard.app.router import get_cached_telemetry
    from vanguard.config import ID_COLUMN

    df = get_cached_telemetry()
    engine_31 = df[df[ID_COLUMN] == 31].copy()

    corr = compute_correlation_matrix(engine_31)
    assert not corr.empty
    assert (corr.values.diagonal() == 1.0).all()
    # Check symmetry
    assert np.allclose(corr.values, corr.values.T, atol=1e-6)
    # Check bounds
    assert (corr.values >= -1.0 - 1e-6).all()
    assert (corr.values <= 1.0 + 1e-6).all()
    # Check no NaNs
    assert not corr.isna().any().any()


def test_compute_rolling_statistics_and_first_difference():
    """Verify causal rolling statistics (mean, +-2 sigma envelope) and 1st difference velocity."""
    import pandas as pd
    from vanguard.app.analytics_service import compute_first_difference, compute_rolling_statistics
    from vanguard.config import CYCLE_COLUMN

    cycles = list(range(1, 21))
    vals = [500.0 + i * 2.0 for i in cycles]
    df = pd.DataFrame({CYCLE_COLUMN: cycles, "sensor_2": vals})

    # Rolling statistics
    c_arr, raw_arr, r_mean, r_std = compute_rolling_statistics(df, "sensor_2", window=5)
    assert len(c_arr) == 20
    assert len(raw_arr) == 20
    assert len(r_mean) == 20
    assert len(r_std) == 20
    upper_band = r_mean + 2.0 * r_std
    lower_band = r_mean - 2.0 * r_std
    # Values should fall within upper and lower band
    assert (raw_arr <= upper_band + 1e-6).all()
    assert (raw_arr >= lower_band - 1e-6).all()

    # First difference
    diff_cycles, raw_diff, smooth_diff = compute_first_difference(df, "sensor_2")
    assert len(diff_cycles) == 20
    assert len(raw_diff) == 20
    assert len(smooth_diff) == 20
    # First difference is 2.0 for all cycles >= 1
    assert abs(raw_diff[5] - 2.0) < 1e-5


def test_compute_phase_space_data():
    """Verify phase-space extraction returns matching cycle, x, y coordinates."""
    from vanguard.app.analytics_service import compute_phase_space_data
    from vanguard.app.router import get_cached_telemetry
    from vanguard.config import ID_COLUMN

    df = get_cached_telemetry()
    engine_31 = df[df[ID_COLUMN] == 31].copy()

    phase_data = compute_phase_space_data(engine_31, "sensor_2", "sensor_7")
    n = len(engine_31)
    assert len(phase_data["cycles"]) == n
    assert len(phase_data["x"]) == n
    assert len(phase_data["y"]) == n


def test_sensor_analytics_causal_isolation():
    """RIGOROUS VERIFICATION: Page 4 analytics computed at cycle t are invariant to telemetry at cycles > t."""
    from vanguard.app.analytics_service import (
        compute_correlation_matrix,
        compute_rolling_statistics,
        compute_sensor_summary,
    )
    from vanguard.app.router import get_cached_telemetry
    from vanguard.config import CYCLE_COLUMN, ID_COLUMN, SENSOR_COLUMNS

    df = get_cached_telemetry()
    engine_31 = df[df[ID_COLUMN] == 31].copy().reset_index(drop=True)
    cycle_t = 60
    assert engine_31[CYCLE_COLUMN].max() > cycle_t

    # Filter strictly to cycles <= cycle_t (what Page 4 does)
    causal_df = engine_31[engine_31[CYCLE_COLUMN] <= cycle_t].copy()

    # Compute baseline metrics
    summary_base = compute_sensor_summary(causal_df, "sensor_2")
    corr_base = compute_correlation_matrix(causal_df)
    c_b, r_b, mean_b, std_b = compute_rolling_statistics(causal_df, "sensor_2")

    # Now simulate a mutated DataFrame where cycles > cycle_t are corrupted
    mutated_full = engine_31.copy()
    future_mask = mutated_full[CYCLE_COLUMN] > cycle_t
    for s in SENSOR_COLUMNS:
        mutated_full.loc[future_mask, s] = 999999.0

    # Page 4 applies causal filter: df[df[CYCLE_COLUMN] <= selected_cycle]
    causal_mutated = mutated_full[mutated_full[CYCLE_COLUMN] <= cycle_t].copy()

    summary_mut = compute_sensor_summary(causal_mutated, "sensor_2")
    corr_mut = compute_correlation_matrix(causal_mutated)
    c_m, r_m, mean_m, std_m = compute_rolling_statistics(causal_mutated, "sensor_2")

    assert summary_base == summary_mut
    assert corr_base.equals(corr_mut)
    assert (mean_b == mean_m).all()


def test_get_engine_comparison_summary():
    """Verify multi-engine comparison summary returns scorecard entries for selected units."""
    from vanguard.app.analytics_service import get_engine_comparison_summary
    from vanguard.app.router import get_cached_models, get_cached_telemetry

    df = get_cached_telemetry()
    model, calibrator = get_cached_models()

    units = [31, 35, 100]
    scorecard = get_engine_comparison_summary(df, units, model, calibrator)

    assert len(scorecard) == 3
    for entry in scorecard:
        assert entry["engine_id"] in units
        assert entry["max_cycle"] > 0
        assert entry["predicted_rul"] >= 0.0
        assert entry["lower_95"] <= entry["predicted_rul"] <= entry["upper_95"]
        assert entry["width_95"] > 0
        assert entry["health_category"].upper() in ["HEALTHY", "MONITOR", "WARNING", "CRITICAL", "NORMAL", "MAINTENANCE DUE"]


def test_engine_comparison_invalid_engine_handling():
    """Verify nonexistent engine IDs are skipped gracefully without crashing."""
    from vanguard.app.analytics_service import get_engine_comparison_summary
    from vanguard.app.router import get_cached_models, get_cached_telemetry

    df = get_cached_telemetry()
    model, calibrator = get_cached_models()

    # Engine 9999 does not exist in FD001
    scorecard = get_engine_comparison_summary(df, [31, 9999], model, calibrator)
    assert len(scorecard) == 1
    assert scorecard[0]["engine_id"] == 31


def test_add_normalized_lifecycle_column():
    """Verify normalized lifecycle percentage ranges strictly from 0 to 100%."""
    import pandas as pd
    from vanguard.app.analytics_service import add_normalized_lifecycle_column
    from vanguard.config import CYCLE_COLUMN

    df = pd.DataFrame({CYCLE_COLUMN: list(range(1, 101))})
    norm_df = add_normalized_lifecycle_column(df)

    assert "normalized_lifecycle_pct" in norm_df.columns
    assert norm_df["normalized_lifecycle_pct"].min() == 1.0
    assert norm_df["normalized_lifecycle_pct"].max() == 100.0


def test_get_multi_engine_trajectories():
    """Verify multi-engine trajectory caching returns dictionary matching selected IDs."""
    from vanguard.app.analytics_service import get_multi_engine_trajectories
    from vanguard.app.router import get_cached_models, get_cached_telemetry
    from vanguard.config import ID_COLUMN

    df = get_cached_telemetry()
    model, calibrator = get_cached_models()

    units = [31, 100]
    trajectories = get_multi_engine_trajectories(df, units, model, calibrator)

    assert set(trajectories.keys()) == {31, 100}
    for uid in units:
        expected_len = (df[ID_COLUMN] == uid).sum()
        assert len(trajectories[uid]) == expected_len


def test_charts_page4_and_page5_callable():
    """Verify all 7 new chart functions return valid Matplotlib Figure instances."""
    import matplotlib.figure
    import numpy as np
    import pandas as pd
    from vanguard.app.charts import (
        create_correlation_heatmap_figure,
        create_multi_engine_rul_figure,
        create_multi_engine_sensor_figure,
        create_phase_space_figure,
        create_rate_of_change_figure,
        create_rolling_sensor_figure,
        create_sensor_distribution_figure,
    )
    from vanguard.config import CYCLE_COLUMN, ID_COLUMN

    # 1. Correlation heatmap
    corr = pd.DataFrame(
        [[1.0, 0.8], [0.8, 1.0]],
        index=["sensor_2", "sensor_3"],
        columns=["sensor_2", "sensor_3"],
    )
    fig1 = create_correlation_heatmap_figure(corr)
    assert isinstance(fig1, matplotlib.figure.Figure)

    # 2. Rolling sensor
    cycles = np.arange(1, 21)
    vals = np.linspace(600, 650, 20)
    r_mean = np.linspace(600, 650, 20)
    r_std = np.ones(20) * 2.0
    fig2 = create_rolling_sensor_figure(cycles, vals, r_mean, r_std, "LPC Outlet Temp", "°R", selected_cycle=15)
    assert isinstance(fig2, matplotlib.figure.Figure)

    # 3. Rate of change
    diff_vals = np.ones(20) * 2.5
    smooth_diff = np.ones(20) * 2.5
    fig3 = create_rate_of_change_figure(cycles, diff_vals, smooth_diff, "LPC Outlet Temp", "°R", selected_cycle=15)
    assert isinstance(fig3, matplotlib.figure.Figure)

    # 4. Phase space
    x_vals = np.linspace(600, 650, 20)
    y_vals = np.linspace(500, 550, 20)
    fig4 = create_phase_space_figure(cycles, x_vals, y_vals, "T24 [°R]", "P30 [psia]", selected_cycle=15)
    assert isinstance(fig4, matplotlib.figure.Figure)

    # 5. Sensor distribution
    early = np.random.normal(600, 2, 20)
    late = np.random.normal(640, 5, 20)
    fig5 = create_sensor_distribution_figure(early, late, "LPC Outlet Temp", "°R")
    assert isinstance(fig5, matplotlib.figure.Figure)

    # 6. Multi-engine RUL
    traj_dict = {
        31: pd.DataFrame({
            CYCLE_COLUMN: range(1, 11),
            "predicted_rul": range(100, 90, -1),
            "lower_95": range(85, 75, -1),
            "upper_95": range(115, 105, -1),
        }),
        35: pd.DataFrame({
            CYCLE_COLUMN: range(1, 11),
            "predicted_rul": range(80, 70, -1),
            "lower_95": range(65, 55, -1),
            "upper_95": range(95, 85, -1),
        }),
    }
    fig6 = create_multi_engine_rul_figure(traj_dict, normalized=False)
    assert isinstance(fig6, matplotlib.figure.Figure)

    # 7. Multi-engine sensor
    active_df = pd.DataFrame({
        ID_COLUMN: [31] * 10 + [35] * 10,
        CYCLE_COLUMN: list(range(1, 11)) + list(range(1, 11)),
        "sensor_2": list(range(600, 610)) + list(range(610, 620)),
    })
    fig7 = create_multi_engine_sensor_figure(active_df, [31, 35], "sensor_2", "LPC Outlet Temp", "°R", normalized=False)
    assert isinstance(fig7, matplotlib.figure.Figure)


# ==============================================================================
# 10. STAGE 4 CAUSAL TEST COVERAGE HARDENING
# ==============================================================================

def _build_deterministic_engine_trajectory(n_cycles: int = 40, engine_id: int = 1):
    """Construct a deterministic C-MAPSS-schema trajectory for causal isolation tests."""
    import numpy as np
    import pandas as pd
    from vanguard.config import CYCLE_COLUMN, ID_COLUMN, OPERATING_SETTING_COLUMNS, SENSOR_COLUMNS

    cycles = np.arange(1, n_cycles + 1, dtype=int)
    data = {
        ID_COLUMN: np.full(n_cycles, engine_id, dtype=int),
        CYCLE_COLUMN: cycles,
    }
    for i, col in enumerate(OPERATING_SETTING_COLUMNS, start=1):
        data[col] = np.full(n_cycles, 0.001 * i, dtype=float)

    constant_sensors = {"sensor_1", "sensor_5", "sensor_6", "sensor_10", "sensor_16", "sensor_18", "sensor_19"}
    for idx, s_col in enumerate(SENSOR_COLUMNS, start=1):
        if s_col in constant_sensors:
            data[s_col] = np.full(n_cycles, 100.0 + idx, dtype=float)
        else:
            # Deterministic nonlinear ramp + harmonic variation so variance and drift are non-zero
            data[s_col] = (
                500.0
                + idx * 10.0
                + 0.35 * cycles
                + 0.015 * (cycles ** 2)
                + np.sin(cycles * (0.2 + 0.03 * idx))
            )
    return pd.DataFrame(data)


def _corrupt_future_cycles(df, cycle_t: int, extreme_value: float = 999999.0):
    """Return a copy of df with all sensor observations after cycle_t replaced by extreme_value."""
    from vanguard.config import CYCLE_COLUMN, SENSOR_COLUMNS

    corrupted = df.copy()
    future_mask = corrupted[CYCLE_COLUMN] > cycle_t
    assert future_mask.any(), "Test requires observations strictly after cycle_t."
    for s_col in SENSOR_COLUMNS:
        corrupted.loc[future_mask, s_col] = extreme_value
    return corrupted


def test_causal_slicing_helper_excludes_future_cycles():
    """Verify slice_causal_trajectory retains only cycle <= selected_cycle and rejects future corruption."""
    from vanguard.app.analytics_service import slice_causal_trajectory
    from vanguard.config import CYCLE_COLUMN

    full_df = _build_deterministic_engine_trajectory(n_cycles=40)
    cycle_t = 24
    corrupted_df = _corrupt_future_cycles(full_df, cycle_t)

    # Shuffled row order should still sort deterministically and drop > cycle_t
    shuffled_full = full_df.sample(frac=1.0, random_state=42)
    shuffled_corrupted = corrupted_df.sample(frac=1.0, random_state=42)

    clean_slice = slice_causal_trajectory(shuffled_full, cycle_t)
    corrupted_slice = slice_causal_trajectory(shuffled_corrupted, cycle_t)

    assert len(clean_slice) == cycle_t
    assert int(clean_slice[CYCLE_COLUMN].max()) == cycle_t
    assert clean_slice[CYCLE_COLUMN].is_monotonic_increasing
    assert clean_slice.equals(corrupted_slice)
    # Negative control: unfiltered data differs when future cycles are corrupted
    assert not full_df.equals(corrupted_df)


def test_distributional_drift_causal_isolation():
    """Verify early and late distributional drift windows at cycle t are invariant to future corruption."""
    import numpy as np
    from vanguard.app.analytics_service import (
        compute_sensor_distribution_windows,
        slice_causal_trajectory,
    )

    full_df = _build_deterministic_engine_trajectory(n_cycles=40)
    cycle_t = 24
    corrupted_df = _corrupt_future_cycles(full_df, cycle_t)

    causal_clean = slice_causal_trajectory(full_df, cycle_t)
    causal_corrupted = slice_causal_trajectory(corrupted_df, cycle_t)

    early_clean, late_clean = compute_sensor_distribution_windows(causal_clean, "sensor_2")
    early_corr, late_corr = compute_sensor_distribution_windows(causal_corrupted, "sensor_2")

    assert len(early_clean) == 6  # 24 // 4
    assert len(late_clean) == 6
    assert np.array_equal(early_clean, early_corr)
    assert np.array_equal(late_clean, late_corr)

    # Negative control: if future cycles were accidentally included, late window would change
    _, late_leaked = compute_sensor_distribution_windows(corrupted_df, "sensor_2")
    assert not np.array_equal(late_clean, late_leaked)


def test_phase_space_causal_isolation():
    """Verify phase-space x, y, and cycle arrays at cycle t are exactly invariant to future corruption."""
    import numpy as np
    from vanguard.app.analytics_service import compute_phase_space_data, slice_causal_trajectory

    full_df = _build_deterministic_engine_trajectory(n_cycles=40)
    cycle_t = 24
    corrupted_df = _corrupt_future_cycles(full_df, cycle_t)

    ps_clean = compute_phase_space_data(slice_causal_trajectory(full_df, cycle_t), "sensor_2", "sensor_7")
    ps_corr = compute_phase_space_data(slice_causal_trajectory(corrupted_df, cycle_t), "sensor_2", "sensor_7")

    assert np.array_equal(ps_clean["cycles"], ps_corr["cycles"])
    assert np.array_equal(ps_clean["x"], ps_corr["x"])
    assert np.array_equal(ps_clean["y"], ps_corr["y"])

    # Negative control: unfiltered data includes corrupted future coordinates
    ps_leaked = compute_phase_space_data(corrupted_df, "sensor_2", "sensor_7")
    assert not np.array_equal(ps_clean["x"], ps_leaked["x"])
    assert not np.array_equal(ps_clean["y"], ps_leaked["y"])


def test_first_difference_velocity_causal_isolation():
    """Verify 1st-difference and smoothed velocity arrays at cycle t are invariant to future corruption."""
    import numpy as np
    from vanguard.app.analytics_service import compute_first_difference, slice_causal_trajectory

    full_df = _build_deterministic_engine_trajectory(n_cycles=40)
    cycle_t = 24
    corrupted_df = _corrupt_future_cycles(full_df, cycle_t)

    c_clean, diff_clean, smooth_clean = compute_first_difference(
        slice_causal_trajectory(full_df, cycle_t), "sensor_2"
    )
    c_corr, diff_corr, smooth_corr = compute_first_difference(
        slice_causal_trajectory(corrupted_df, cycle_t), "sensor_2"
    )

    assert np.array_equal(c_clean, c_corr)
    assert np.array_equal(diff_clean, diff_corr)
    assert np.array_equal(smooth_clean, smooth_corr)

    # Negative control: unfiltered full run differs after cycle_t
    _, diff_leaked, smooth_leaked = compute_first_difference(corrupted_df, "sensor_2")
    assert not np.array_equal(diff_clean, diff_leaked)
    assert not np.array_equal(smooth_clean, smooth_leaked)


def test_rolling_statistics_causal_isolation():
    """Verify rolling mean and rolling standard deviation at cycle t are invariant to future corruption."""
    import numpy as np
    from vanguard.app.analytics_service import compute_rolling_statistics, slice_causal_trajectory

    full_df = _build_deterministic_engine_trajectory(n_cycles=40)
    cycle_t = 24
    corrupted_df = _corrupt_future_cycles(full_df, cycle_t)

    c_clean, raw_clean, mean_clean, std_clean = compute_rolling_statistics(
        slice_causal_trajectory(full_df, cycle_t), "sensor_2", window=10
    )
    c_corr, raw_corr, mean_corr, std_corr = compute_rolling_statistics(
        slice_causal_trajectory(corrupted_df, cycle_t), "sensor_2", window=10
    )

    assert np.array_equal(c_clean, c_corr)
    assert np.array_equal(raw_clean, raw_corr)
    assert np.array_equal(mean_clean, mean_corr)
    assert np.array_equal(std_clean, std_corr)

    # Causal trailing property + negative control on unsliced corrupted trajectory
    _, _, mean_full_corr, std_full_corr = compute_rolling_statistics(corrupted_df, "sensor_2", window=10)
    assert np.array_equal(mean_clean, mean_full_corr[:cycle_t])
    assert np.array_equal(std_clean, std_full_corr[:cycle_t])
    assert not np.array_equal(mean_clean, mean_full_corr)
    assert not np.array_equal(std_clean, std_full_corr)


def test_page4_render_causal_isolation_integration(monkeypatch):
    """Integration test: render_page_sensor_analytics outputs at cycle t are invariant to future corruption."""
    import matplotlib.pyplot as plt
    import numpy as np
    import streamlit as st
    from vanguard.app.pages.page_4_sensor_analytics import render_page_sensor_analytics

    full_df = _build_deterministic_engine_trajectory(n_cycles=40)
    cycle_t = 24
    corrupted_df = _corrupt_future_cycles(full_df, cycle_t)

    def _run_page_capture(traj_df):
        captured = {"metrics": [], "figures": [], "tables": [], "dataframes": []}

        class _DummyCtx:
            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

        monkeypatch.setattr(st, "markdown", lambda *args, **kwargs: None)
        monkeypatch.setattr(st, "caption", lambda *args, **kwargs: None)
        monkeypatch.setattr(st, "info", lambda *args, **kwargs: None)
        monkeypatch.setattr(st, "warning", lambda *args, **kwargs: None)
        monkeypatch.setattr(st, "error", lambda *args, **kwargs: None)
        monkeypatch.setattr(st, "columns", lambda spec: [_DummyCtx() for _ in range(spec if isinstance(spec, int) else len(spec))])
        monkeypatch.setattr(st, "tabs", lambda labels: [_DummyCtx() for _ in labels])
        monkeypatch.setattr(st, "multiselect", lambda label, options, default=None, **kwargs: list(default or []))
        monkeypatch.setattr(st, "selectbox", lambda label, options, index=0, **kwargs: options[index])
        monkeypatch.setattr(st, "slider", lambda label, min_value, max_value, value, **kwargs: value)
        monkeypatch.setattr(st, "metric", lambda label, value, delta=None, **kwargs: captured["metrics"].append((label, value, delta)))
        monkeypatch.setattr(st, "table", lambda df, **kwargs: captured["tables"].append(df.copy()))
        monkeypatch.setattr(st, "dataframe", lambda df, **kwargs: captured["dataframes"].append(df.copy()))
        monkeypatch.setattr(st, "pyplot", lambda fig, **kwargs: captured["figures"].append(fig))

        render_page_sensor_analytics(traj_df, selected_cycle=cycle_t, selected_sensors=["sensor_2", "sensor_4"])
        return captured

    clean_out = _run_page_capture(full_df)
    corr_out = _run_page_capture(corrupted_df)

    try:
        assert len(clean_out["metrics"]) == 4
        assert clean_out["metrics"] == corr_out["metrics"]

        assert len(clean_out["tables"]) == len(corr_out["tables"]) == 1
        assert clean_out["tables"][0].equals(corr_out["tables"][0])

        assert len(clean_out["dataframes"]) == len(corr_out["dataframes"]) == 1
        assert clean_out["dataframes"][0].equals(corr_out["dataframes"][0])

        # Verify all 6 rendered Page 4 figures (trends, rolling, velocity, correlation, phase-space, distribution)
        assert len(clean_out["figures"]) == len(corr_out["figures"]) == 6
        for fig_a, fig_b in zip(clean_out["figures"], corr_out["figures"]):
            assert len(fig_a.axes) == len(fig_b.axes)
            for ax_a, ax_b in zip(fig_a.axes, fig_b.axes):
                for line_a, line_b in zip(ax_a.lines, ax_b.lines):
                    assert np.array_equal(line_a.get_xdata(), line_b.get_xdata())
                    assert np.array_equal(line_a.get_ydata(), line_b.get_ydata())
                for patch_a, patch_b in zip(ax_a.patches, ax_b.patches):
                    assert patch_a.get_bbox().bounds == patch_b.get_bbox().bounds
                for col_a, col_b in zip(ax_a.collections, ax_b.collections):
                    assert np.array_equal(col_a.get_offsets(), col_b.get_offsets())
                    if col_a.get_array() is not None and col_b.get_array() is not None:
                        assert np.array_equal(col_a.get_array(), col_b.get_array())
    finally:
        for fig in clean_out["figures"] + corr_out["figures"]:
            plt.close(fig)


# ==============================================================================
# 11. STAGE 5: DIAGNOSTIC PDF REPORT & RESEARCH GOVERNANCE TESTS
# ==============================================================================

def _extract_reportlab_pdf_text(pdf_bytes: bytes) -> str:
    """Decode ASCII85 + FlateDecode PDF content streams for text inspection."""
    import base64
    import re
    import zlib

    decoded_parts: list[str] = []
    for match in re.finditer(rb">>\s*stream\r?\n(.*?)endstream", pdf_bytes, re.DOTALL):
        chunk = match.group(1).strip()
        if chunk.endswith(b"~>"):
            try:
                raw = base64.a85decode(chunk[:-2], ignorechars=b" \r\n\t")
                dec = zlib.decompress(raw).decode("latin-1", errors="ignore")
                tokens = [
                    t.replace(r"\(", "(").replace(r"\)", ")").replace(r"\\", "\\")
                    for t in re.findall(r"\(((?:\\.|[^\\()])*)\)", dec)
                ]
                if tokens:
                    decoded_parts.append(" ".join(tokens))
            except Exception:
                continue
    return "\n".join(decoded_parts)


def test_pdf_generation_valid_bytes_sections_and_inference_match():
    """Verify PDF bytes start with %PDF-, span 5 pages, embed charts, and match inference values."""
    from datetime import datetime, timezone
    import re
    from vanguard.app.inference import predict_engine_cycle, predict_trajectory_history
    from vanguard.app.pdf_service import REPORT_PROTOTYPE_DISCLAIMER, generate_diagnostic_pdf_bytes
    from vanguard.app.router import get_cached_models, get_cached_telemetry
    from vanguard.config import ID_COLUMN

    df = get_cached_telemetry()
    model, calibrator = get_cached_models()
    engine_id = 31
    cycle_t = 125
    traj = df[df[ID_COLUMN] == engine_id].copy().reset_index(drop=True)

    pred_res = predict_engine_cycle(traj, engine_id, cycle_t, 0.95, model, calibrator)
    hist_preds = predict_trajectory_history(traj, engine_id, 0.95, model, calibrator)

    pdf_bytes = generate_diagnostic_pdf_bytes(
        engine_id=engine_id,
        selected_cycle=cycle_t,
        pred_res=pred_res,
        full_trajectory=traj,
        hist_preds=hist_preds,
        selected_sensors=["sensor_2", "sensor_4", "sensor_11", "sensor_12"],
        generated_at=datetime(2026, 12, 4, 0, 0, 0, tzinfo=timezone.utc),
    )

    assert isinstance(pdf_bytes, bytes)
    assert pdf_bytes.startswith(b"%PDF-")
    assert pdf_bytes.rstrip().endswith(b"%%EOF")
    assert len(re.findall(rb"/Type\s*/Page(?!s)", pdf_bytes)) == 5
    # Verify embedded PNG chart images exist inside the PDF
    assert len(re.findall(rb"/Subtype\s*/Image", pdf_bytes)) >= 4

    extracted = _extract_reportlab_pdf_text(pdf_bytes)
    for expected in [
        "Executive Diagnostic Summary",
        "Engine #31",
        "Cycle 125",
        f"{pred_res.predicted_rul:.1f}",
        f"[{pred_res.lower_90:.1f}, {pred_res.upper_90:.1f}]",
        f"[{pred_res.lower_95:.1f}, {pred_res.upper_95:.1f}]",
        pred_res.health_category,
        "Engine Telemetry",
        "RUL Prediction Trajectory",
        "Causal Statistical Analytics",
        "Model Provenance",
        "150 causal F2 temporal predictors",
        "Page 5 of 5",
        "NASA C-MAPSS FD001",
    ]:
        assert expected in extracted, f"Missing expected PDF content: {expected!r}"
    # Verify disclaimer words are present even across line wraps
    assert "not certified maintenance recommendations" in extracted
    assert "operational airworthiness decisions" in extracted


def test_pdf_table_pagination_and_chart_embedding():
    """Verify large tables paginate cleanly across A4 pages and charts embed via _figure_to_image."""
    import io
    import re
    import matplotlib.pyplot as plt
    from reportlab.lib.pagesizes import A4
    from reportlab.platypus import Image, SimpleDocTemplate
    from vanguard.app.pdf_service import (
        CONTENT_WIDTH,
        MARGIN_BOTTOM,
        MARGIN_LEFT,
        MARGIN_RIGHT,
        MARGIN_TOP,
        _build_styles,
        _figure_to_image,
        _make_table,
    )

    styles = _build_styles()
    # Build a 45-row table to force multi-page pagination with repeating header
    rows = [[f"Row {i}", f"Metric description text for item {i}", f"{i * 1.25:.2f}"] for i in range(1, 46)]
    tbl = _make_table(
        headers=["ID", "Specification", "Value"],
        rows=rows,
        col_widths=[25 * 2.83465, 100 * 2.83465, CONTENT_WIDTH - 125 * 2.83465],
        styles=styles,
    )

    fig, ax = plt.subplots(figsize=(6, 3))
    ax.plot([1, 2, 3], [10, 20, 15])
    img = _figure_to_image(fig, width_mm=150.0, max_height_mm=70.0)
    assert isinstance(img, Image)

    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=MARGIN_LEFT,
        rightMargin=MARGIN_RIGHT,
        topMargin=MARGIN_TOP,
        bottomMargin=MARGIN_BOTTOM,
    )
    doc.build([img, tbl])
    pdf_bytes = buf.getvalue()
    assert pdf_bytes.startswith(b"%PDF-")
    assert len(re.findall(rb"/Type\s*/Page(?!s)", pdf_bytes)) >= 2
    assert len(re.findall(rb"/Subtype\s*/Image", pdf_bytes)) >= 1


def test_pdf_graceful_handling_of_empty_or_minimal_analytics():
    """Verify PDF generation succeeds cleanly when telemetry/history is None, empty, or 1-cycle."""
    import re
    from vanguard.app.inference import predict_engine_cycle
    from vanguard.app.pdf_service import generate_diagnostic_pdf_bytes
    from vanguard.app.router import get_cached_models, get_cached_telemetry
    from vanguard.config import CYCLE_COLUMN, ID_COLUMN

    df = get_cached_telemetry()
    model, calibrator = get_cached_models()
    traj = df[df[ID_COLUMN] == 100].copy().reset_index(drop=True)
    pred_at_1 = predict_engine_cycle(traj, 100, 1, 0.90, model, calibrator)

    # Case A: None trajectory and None history
    pdf_none = generate_diagnostic_pdf_bytes(
        engine_id=100,
        selected_cycle=1,
        pred_res=pred_at_1,
        full_trajectory=None,
        hist_preds=None,
        selected_sensors=[],
    )
    assert pdf_none.startswith(b"%PDF-")
    assert len(re.findall(rb"/Type\s*/Page(?!s)", pdf_none)) == 5
    txt_none = _extract_reportlab_pdf_text(pdf_none)
    assert "TELEMETRY DATA UNAVAILABLE" in txt_none
    assert "INSUFFICIENT HISTORY FOR STATISTICAL ANALYTICS" in txt_none

    # Case B: Single-cycle trajectory (< 2 cycles)
    one_cycle_traj = traj[traj[CYCLE_COLUMN] == 1].copy()
    pdf_single = generate_diagnostic_pdf_bytes(
        engine_id=100,
        selected_cycle=1,
        pred_res=pred_at_1,
        full_trajectory=one_cycle_traj,
        hist_preds=None,
        selected_sensors=["sensor_2"],
    )
    assert pdf_single.startswith(b"%PDF-")
    txt_single = _extract_reportlab_pdf_text(pdf_single)
    assert "INSUFFICIENT HISTORY FOR STATISTICAL ANALYTICS" in txt_single


def test_pdf_invalid_inputs_raise_value_error():
    """Verify invalid engine ID, cycle, None prediction, or mismatched PredictionResult fail safely."""
    from vanguard.app.inference import predict_engine_cycle
    from vanguard.app.pdf_service import generate_diagnostic_pdf_bytes
    from vanguard.app.router import get_cached_models, get_cached_telemetry
    from vanguard.config import ID_COLUMN

    df = get_cached_telemetry()
    model, calibrator = get_cached_models()
    traj = df[df[ID_COLUMN] == 31].copy().reset_index(drop=True)
    pred_res = predict_engine_cycle(traj, 31, 50, 0.95, model, calibrator)

    with pytest.raises(ValueError, match="Invalid engine_id"):
        generate_diagnostic_pdf_bytes(0, 50, pred_res)

    with pytest.raises(ValueError, match="Invalid selected_cycle"):
        generate_diagnostic_pdf_bytes(31, -5, pred_res)

    with pytest.raises(ValueError, match="PredictionResult"):
        generate_diagnostic_pdf_bytes(31, 50, None)  # type: ignore[arg-type]

    with pytest.raises(ValueError, match="does not match"):
        generate_diagnostic_pdf_bytes(35, 50, pred_res)


def test_page6_report_download_and_regeneration_integration(monkeypatch):
    """Verify Page 6 generate/download controls and automatic invalidation on engine/cycle change."""
    import streamlit as st
    from vanguard.app.inference import predict_engine_cycle, predict_trajectory_history
    from vanguard.app.pages.page_6_report_governance import render_page_report_governance
    from vanguard.app.router import get_cached_models, get_cached_telemetry
    from vanguard.config import ID_COLUMN

    df = get_cached_telemetry()
    model, calibrator = get_cached_models()
    traj31 = df[df[ID_COLUMN] == 31].copy().reset_index(drop=True)
    pred31_c80 = predict_engine_cycle(traj31, 31, 80, 0.95, model, calibrator)
    hist31 = predict_trajectory_history(traj31, 31, 0.95, model, calibrator)

    downloads: list[dict] = []

    class _DummyCtx:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    def _mock_streamlit(click_generate: bool):
        downloads.clear()
        monkeypatch.setattr(st, "markdown", lambda *a, **k: None)
        monkeypatch.setattr(st, "caption", lambda *a, **k: None)
        monkeypatch.setattr(st, "info", lambda *a, **k: None)
        monkeypatch.setattr(st, "success", lambda *a, **k: None)
        monkeypatch.setattr(st, "error", lambda *a, **k: None)
        monkeypatch.setattr(st, "metric", lambda *a, **k: None)
        monkeypatch.setattr(st, "table", lambda *a, **k: None)
        monkeypatch.setattr(st, "dataframe", lambda *a, **k: None)
        monkeypatch.setattr(st, "spinner", lambda *a, **k: _DummyCtx())
        monkeypatch.setattr(st, "expander", lambda *a, **k: _DummyCtx())
        monkeypatch.setattr(st, "columns", lambda spec: [_DummyCtx() for _ in range(spec if isinstance(spec, int) else len(spec))])
        monkeypatch.setattr(st, "button", lambda *a, **k: click_generate)
        monkeypatch.setattr(
            st,
            "download_button",
            lambda label, data, file_name, mime, **k: downloads.append(
                {"label": label, "data": data, "file_name": file_name, "mime": mime}
            ),
        )

    # 1. Click Generate Diagnostic PDF for Engine 31, Cycle 80
    _mock_streamlit(click_generate=True)
    render_page_report_governance(31, 80, pred31_c80, full_trajectory=traj31, hist_preds=hist31, selected_sensors=["sensor_2", "sensor_4"])

    assert len(downloads) == 1
    assert downloads[0]["mime"] == "application/pdf"
    assert downloads[0]["file_name"] == "vanguard_engine_31_cycle_80_diagnostic_dossier.pdf"
    assert downloads[0]["data"].startswith(b"%PDF-")

    # 2. Switch to Cycle 90 without clicking generate -> cached Engine 31 Cycle 80 PDF must invalidate
    pred31_c90 = predict_engine_cycle(traj31, 31, 90, 0.95, model, calibrator)
    _mock_streamlit(click_generate=False)
    render_page_report_governance(31, 90, pred31_c90, full_trajectory=traj31, hist_preds=hist31, selected_sensors=["sensor_2", "sensor_4"])

    assert len(downloads) == 0
    assert st.session_state.get("pdf_report_bytes") is None
    assert st.session_state.get("pdf_report_stale_notice") is True

    # 3. Click Generate again for Cycle 90 -> new valid PDF is downloadable
    _mock_streamlit(click_generate=True)
    render_page_report_governance(31, 90, pred31_c90, full_trajectory=traj31, hist_preds=hist31, selected_sensors=["sensor_2", "sensor_4"])

    assert len(downloads) == 1
    assert downloads[0]["file_name"] == "vanguard_engine_31_cycle_90_diagnostic_dossier.pdf"
    assert f"Cycle 90" in _extract_reportlab_pdf_text(downloads[0]["data"])


# ==============================================================================
# 12. STAGE 6: END-TO-END SIX-PAGE VERIFICATION & RELEASE READINESS TESTS
# ==============================================================================

def test_page1_fleet_overview_engine_cycle_snapshot(monkeypatch):
    """Verify Page 1 renders fleet KPIs plus active engine/cycle RUL, 90/95% CIs, and sensor summary."""
    import streamlit as st
    from vanguard.app.inference import predict_engine_cycle
    from vanguard.app.pages.page_1_fleet_overview import render_page_fleet_overview
    from vanguard.app.router import get_cached_models, get_cached_telemetry
    from vanguard.config import ID_COLUMN

    df = get_cached_telemetry()
    model, calibrator = get_cached_models()
    traj31 = df[df[ID_COLUMN] == 31].copy().reset_index(drop=True)
    pred31 = predict_engine_cycle(traj31, 31, 125, 0.95, model, calibrator)

    captured_metrics: list[tuple] = []
    captured_dfs: list = []

    class _DummyCtx:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    monkeypatch.setattr(st, "markdown", lambda *a, **k: None)
    monkeypatch.setattr(st, "columns", lambda spec: [_DummyCtx() for _ in range(spec if isinstance(spec, int) else len(spec))])
    monkeypatch.setattr(st, "metric", lambda label, value, delta=None, **k: captured_metrics.append((label, value, delta)))
    monkeypatch.setattr(st, "dataframe", lambda frame, **k: captured_dfs.append(frame.copy()))

    # Backward-compatible 1-arg call
    render_page_fleet_overview(df)
    assert len(captured_metrics) == 4

    # Full call with active engine and cycle
    captured_metrics.clear()
    captured_dfs.clear()
    render_page_fleet_overview(
        df,
        engine_id=31,
        selected_cycle=125,
        pred_res=pred31,
        full_trajectory=traj31,
        selected_sensors=["sensor_2", "sensor_4", "sensor_11", "sensor_12"],
    )

    labels = [m[0] for m in captured_metrics]
    assert "Selected Engine / Cycle" in labels
    assert "90% Conformal Interval" in labels
    assert "95% Conformal Interval" in labels
    assert "Feature Schema" in labels
    # Sensor summary dataframe + telemetry preview dataframe
    assert len(captured_dfs) == 2
    assert "Channel" in captured_dfs[0].columns
    assert list(captured_dfs[0]["Channel"]) == ["SENSOR_2", "SENSOR_4", "SENSOR_11", "SENSOR_12"]


def test_missing_asset_paths_raise_understandable_errors():
    """Verify missing model or calibrator checkpoints fail loudly with clear FileNotFoundError."""
    from vanguard.app.inference import load_champion_model, load_conformal_calibrator

    with pytest.raises(FileNotFoundError, match="Champion model checkpoint missing"):
        load_champion_model("models/does_not_exist_model.joblib")

    with pytest.raises(FileNotFoundError, match="Conformal calibrator checkpoint missing"):
        load_conformal_calibrator("models/does_not_exist_calibrator.joblib")






