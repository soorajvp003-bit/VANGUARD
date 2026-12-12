"""Aerospace Command Centre Navigation Router for the VANGUARD Application.

Orchestrates centralized session state, sidebar navigation, presentation mode,
and dispatches execution to dedicated command-centre page renderers.
"""

from __future__ import annotations

import streamlit as st
import numpy as np
import pandas as pd

from vanguard.app.components import render_header
from vanguard.app.data_service import (
    get_engine_trajectory,
    load_default_test_telemetry,
    validate_custom_telemetry,
)
from vanguard.app.inference import (
    load_champion_model,
    load_conformal_calibrator,
    predict_engine_cycle,
    predict_trajectory_history,
)
from vanguard.app.pages.page_1_fleet_overview import render_page_fleet_overview
from vanguard.app.pages.page_2_turbofan_visualizer import render_page_turbofan_visualizer
from vanguard.app.pages.page_3_trajectory_replay import render_page_trajectory_replay
from vanguard.app.pages.page_4_sensor_analytics import render_page_sensor_analytics
from vanguard.app.pages.page_5_engine_comparison import render_page_engine_comparison
from vanguard.app.pages.page_6_report_governance import render_page_report_governance
from vanguard.app.state import (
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
)
from vanguard.config import CYCLE_COLUMN, ID_COLUMN, SENSOR_COLUMNS


@st.cache_resource
def get_cached_models():
    """Cache champion model and conformal calibrator in memory."""
    model = load_champion_model()
    calibrator = load_conformal_calibrator()
    return model, calibrator


@st.cache_data
def get_cached_telemetry():
    """Cache the official test telemetry dataset in memory."""
    return load_default_test_telemetry()


@st.cache_data
def get_cached_trajectory_predictions(engine_id: int):
    """Compute and cache full historical predictions for an engine."""
    df = get_cached_telemetry()
    model, calibrator = get_cached_models()
    return predict_trajectory_history(df, engine_id=engine_id, model=model, calibrator=calibrator)


def main() -> None:
    """Main application router and command centre orchestrator."""
    # 1. Initialize centralized session state
    init_session_state()

    # 2. Load models defensively
    try:
        champion_model, conformal_calibrator = get_cached_models()
    except Exception as exc:
        st.error(f"Failed to load research models: {exc}")
        return

    # 3. Sidebar: Command Navigation & Presentation Mode
    st.sidebar.markdown(
        """
        <div style="background-color: #0369a1; padding: 8px 12px; border-radius: 6px; 
                    text-align: center; margin-bottom: 16px; font-weight: 700; color: #f8fafc; font-size: 0.9rem;">
            ✈️ AEROSPACE COMMAND CENTRE
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Presentation Mode Toggle Switch
    presentation_active = get_state("presentation_mode", False)
    toggle_label = "🖥️ Presentation Mode: ON" if presentation_active else "🖥️ Presentation Mode: OFF"
    if st.sidebar.button(toggle_label, use_container_width=True):
        toggle_presentation_mode()
        st.rerun()

    if presentation_active:
        st.sidebar.info("Presentation Mode Active: Interface decluttered for executive briefing.")

    st.sidebar.markdown("### 🧭 Mission Navigation")

    # Command-Centre Page Selector
    page_options = PAGE_ORDER
    current_page = get_state("current_page", PAGE_FLEET_OVERVIEW)
    current_index = page_options.index(current_page) if current_page in page_options else 0

    selected_page_id = st.sidebar.radio(
        "Select Command Module",
        options=page_options,
        index=current_index,
        format_func=lambda pid: f"{PAGE_METADATA[pid]['icon']} {PAGE_METADATA[pid]['short_title']}",
        label_visibility="collapsed",
    )
    if selected_page_id != current_page:
        set_active_page(selected_page_id)
        st.rerun()

    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🛠️ Telemetry & Fleet Controls")

    # Data Source Selection
    telemetry_source = st.sidebar.radio(
        "Telemetry Source",
        options=["NASA C-MAPSS FD001 (Built-in)", "Upload Custom Telemetry (CSV)"],
        index=0 if get_state("telemetry_source") == "NASA C-MAPSS FD001 (Built-in)" else 1,
    )
    set_state("telemetry_source", telemetry_source)

    if telemetry_source == "NASA C-MAPSS FD001 (Built-in)":
        active_df = get_cached_telemetry()

        # Curated Presets
        preset = st.sidebar.selectbox(
            "Curated Fleet Scenarios",
            options=[
                "Manual Selection",
                "Unit 31 — Critical Terminal Imminent (Late Life)",
                "Unit 35 — Late Critical Wear (Rapid Degradation)",
                "Unit 81 — Terminal Inspection Advisory",
                "Unit 100 — Early-Life Healthy Operation",
            ],
            index=0,
        )

        preset_engine_map = {
            "Unit 31 — Critical Terminal Imminent (Late Life)": 31,
            "Unit 35 — Late Critical Wear (Rapid Degradation)": 35,
            "Unit 81 — Terminal Inspection Advisory": 81,
            "Unit 100 — Early-Life Healthy Operation": 100,
        }

        engine_ids = sorted(active_df[ID_COLUMN].unique().tolist())
        target_id = get_state("selected_engine_id", 1)
        if preset in preset_engine_map:
            target_id = preset_engine_map[preset]
            set_state("selected_engine_id", target_id)

        default_index = engine_ids.index(target_id) if target_id in engine_ids else 0

        engine_id = st.sidebar.selectbox(
            "Turbofan Engine Unit (1–100)",
            options=engine_ids,
            index=default_index,
        )
        set_state("selected_engine_id", engine_id)

    else:
        uploaded_file = st.sidebar.file_uploader("Upload Telemetry File", type=["csv", "txt"])
        if uploaded_file is None:
            render_header()
            st.info("Please upload a C-MAPSS formatted telemetry file to begin.")
            return

        is_valid, parsed_df, err_msg = validate_custom_telemetry(uploaded_file.getvalue())
        if not is_valid:
            render_header()
            st.sidebar.error(f"Invalid Telemetry: {err_msg}")
            st.error(f"Upload Validation Error: {err_msg}")
            return

        active_df = parsed_df
        set_state("custom_telemetry_df", active_df)
        engine_ids = sorted(active_df[ID_COLUMN].unique().tolist())
        engine_id = st.sidebar.selectbox("Select Engine Unit", options=engine_ids, index=0)
        set_state("selected_engine_id", engine_id)

    # Cycle Scrubber (Sidebar slider shown on pages other than Trajectory Replay)
    full_trajectory = get_engine_trajectory(active_df, engine_id)
    min_cycle = int(full_trajectory[CYCLE_COLUMN].min())
    max_cycle = int(full_trajectory[CYCLE_COLUMN].max())

    current_cycle = get_state("selected_cycle", max_cycle)
    if current_cycle < min_cycle or current_cycle > max_cycle:
        current_cycle = max_cycle
        set_active_cycle(current_cycle, min_cycle, max_cycle)

    if selected_page_id != PAGE_TRAJECTORY_REPLAY:
        selected_cycle = st.sidebar.slider(
            "Operating Cycle (time_in_cycles)",
            min_value=min_cycle,
            max_value=max_cycle,
            value=current_cycle,
            step=1,
            key="sidebar_cycle_slider",
            help="Scrub backwards through engine history to evaluate historical RUL predictions.",
        )
        if selected_cycle != get_state("selected_cycle"):
            set_active_cycle(selected_cycle, min_cycle, max_cycle)
    else:
        st.sidebar.markdown(
            """
            <div style="background-color: #0c4a6e; border-left: 3px solid #38bdf8; padding: 8px 12px; 
                        border-radius: 4px; margin-bottom: 12px; font-size: 0.8rem; color: #e0f2fe;">
                ⏱️ <strong>Replay Controls Active</strong><br/>
                Operating cycle scrubbing and playback are controlled by the dedicated transport toolbar on Page 3.
            </div>
            """,
            unsafe_allow_html=True,
        )
        selected_cycle = current_cycle

    # Uncertainty Confidence Level
    conf_level = st.sidebar.radio(
        "Conformal Confidence Level",
        options=[0.95, 0.90],
        format_func=lambda x: f"{int(x * 100)}% Coverage Guarantee",
        index=0 if get_state("confidence_level") == 0.95 else 1,
    )
    set_state("confidence_level", conf_level)

    # Sensor Trend Multi-select
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 Telemetry Channels")
    default_sensors = ["sensor_2", "sensor_4", "sensor_11", "sensor_12"]
    available_sensors = [col for col in SENSOR_COLUMNS if col in active_df.columns]
    selected_sensors = st.sidebar.multiselect(
        "Display Sensors",
        options=available_sensors,
        default=[s for s in default_sensors if s in available_sensors],
    )
    set_state("selected_sensors", selected_sensors)

    # 4. Perform Live Prediction at Selected Cycle
    with st.spinner("Executing causal feature engineering and champion inference..."):
        try:
            pred_res = predict_engine_cycle(
                trajectory_history=full_trajectory,
                engine_id=engine_id,
                cycle=selected_cycle,
                confidence_level=conf_level,
                model=champion_model,
                calibrator=conformal_calibrator,
            )
        except Exception as exc:
            st.error(f"Inference error at cycle {selected_cycle}: {exc}")
            return

    # Trajectory predictions for charts
    if telemetry_source == "NASA C-MAPSS FD001 (Built-in)":
        hist_preds = get_cached_trajectory_predictions(engine_id)
    else:
        hist_preds = predict_trajectory_history(
            full_trajectory, engine_id, model=champion_model, calibrator=conformal_calibrator
        )

    # 5. Top Application Banner
    render_header()

    # Active Page Status Banner
    page_meta = PAGE_METADATA.get(selected_page_id, PAGE_METADATA[PAGE_FLEET_OVERVIEW])
    st.markdown(
        f"""
        <div style="background-color: #0f172a; border-left: 4px solid #38bdf8; padding: 10px 16px; 
                    border-radius: 4px; margin-bottom: 20px; border: 1px solid #1e293b; border-left-width: 4px;
                    display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
            <div>
                <span style="color: #38bdf8; font-weight: 700; font-size: 0.92rem; text-transform: uppercase;">
                    {page_meta['icon']} MODULE: {page_meta['title']}
                </span>
                <span style="color: #64748b; font-size: 0.82rem; margin-left: 10px;">
                    {page_meta['desc']}
                </span>
            </div>
            <div style="text-align: right;">
                <span style="background-color: #1e293b; color: #94a3b8; padding: 3px 8px; border-radius: 4px; font-size: 0.78rem; font-weight: 600;">
                    TAG: {page_meta['tag']}
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # 6. Route Execution to Dedicated Page Renderer
    if selected_page_id == PAGE_FLEET_OVERVIEW:
        render_page_fleet_overview(
            active_df,
            engine_id=engine_id,
            selected_cycle=selected_cycle,
            pred_res=pred_res,
            full_trajectory=full_trajectory,
            selected_sensors=selected_sensors,
        )
    elif selected_page_id == PAGE_TURBOFAN_VISUALIZER:
        render_page_turbofan_visualizer(engine_id, selected_cycle, max_cycle, conf_level, pred_res)
    elif selected_page_id == PAGE_TRAJECTORY_REPLAY:
        render_page_trajectory_replay(engine_id, selected_cycle, hist_preds, pred_res, full_trajectory=full_trajectory)
    elif selected_page_id == PAGE_SENSOR_ANALYTICS:
        render_page_sensor_analytics(full_trajectory, selected_cycle, selected_sensors)
    elif selected_page_id == PAGE_ENGINE_COMPARISON:
        compare_ids = get_state("compare_engine_ids", [31, 35, 100])
        render_page_engine_comparison(active_df, compare_ids, model=champion_model, calibrator=conformal_calibrator)
    elif selected_page_id == PAGE_REPORT_GOVERNANCE:
        render_page_report_governance(
            engine_id,
            selected_cycle,
            pred_res,
            full_trajectory=full_trajectory,
            hist_preds=hist_preds,
            selected_sensors=selected_sensors,
            dataset_label=telemetry_source,
        )
    else:
        render_page_fleet_overview(active_df)


if __name__ == "__main__":
    main()
