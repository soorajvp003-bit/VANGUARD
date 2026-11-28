"""VANGUARD — Intelligent Predictive Maintenance and Engine Health Intelligence Dashboard.

Demonstration Streamlit application powered by the frozen Phase 7 XGBoost Champion
and Phase 8.2 Conformal Calibrator on NASA C-MAPSS FD001 turbofan data.
"""

from __future__ import annotations

import streamlit as st
import numpy as np
import pandas as pd

from vanguard.app.components import (
    render_conformal_explanation_card,
    render_epistemic_disclaimer,
    render_header,
    render_rul_hero_card,
)
from vanguard.app.charts import (
    create_conformal_gauge_figure,
    create_rul_trajectory_figure,
    create_sensor_trends_figure,
)
from vanguard.app.data_service import (
    get_engine_trajectory,
    get_fleet_summary,
    get_trajectory_up_to_cycle,
    load_default_test_telemetry,
    validate_custom_telemetry,
)
from vanguard.app.inference import (
    load_champion_model,
    load_conformal_calibrator,
    predict_engine_cycle,
    predict_trajectory_history,
)
from vanguard.config import CYCLE_COLUMN, ID_COLUMN, SENSOR_COLUMNS


# Page Setup
st.set_page_config(
    page_title="VANGUARD — Turbofan Health Intelligence",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded",
)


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


def main():
    # Load Models
    try:
        champion_model, conformal_calibrator = get_cached_models()
    except Exception as exc:
        st.error(f"Failed to load research models: {exc}")
        return

    # Render Header
    render_header()

    # Sidebar Navigation & Controls
    st.sidebar.markdown("### 🛠️ Fleet Navigation & Controls")

    data_source = st.sidebar.radio(
        "Telemetry Source",
        options=["NASA C-MAPSS FD001 (Built-in)", "Upload Custom Telemetry (CSV)"],
        index=0,
    )

    if data_source == "NASA C-MAPSS FD001 (Built-in)":
        active_df = get_cached_telemetry()

        # Preset Scenarios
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
        default_index = 0
        if preset in preset_engine_map:
            target_id = preset_engine_map[preset]
            default_index = engine_ids.index(target_id) if target_id in engine_ids else 0

        engine_id = st.sidebar.selectbox(
            "Turbofan Engine Unit (1–100)",
            options=engine_ids,
            index=default_index,
        )

    else:
        uploaded_file = st.sidebar.file_uploader("Upload Telemetry File", type=["csv", "txt"])
        if uploaded_file is None:
            st.info("Please upload a C-MAPSS formatted telemetry file to begin.")
            return

        is_valid, parsed_df, err_msg = validate_custom_telemetry(uploaded_file.getvalue())
        if not is_valid:
            st.sidebar.error(f"Invalid Telemetry: {err_msg}")
            st.error(f"Upload Validation Error: {err_msg}")
            return

        active_df = parsed_df
        engine_ids = sorted(active_df[ID_COLUMN].unique().tolist())
        engine_id = st.sidebar.selectbox("Select Engine Unit", options=engine_ids, index=0)

    # Cycle Scrubber
    full_trajectory = get_engine_trajectory(active_df, engine_id)
    min_cycle = int(full_trajectory[CYCLE_COLUMN].min())
    max_cycle = int(full_trajectory[CYCLE_COLUMN].max())

    selected_cycle = st.sidebar.slider(
        "Operating Cycle (time_in_cycles)",
        min_value=min_cycle,
        max_value=max_cycle,
        value=max_cycle,
        step=1,
        help="Scrub backwards through engine history to evaluate historical RUL predictions.",
    )

    # Uncertainty Confidence Level
    conf_level = st.sidebar.radio(
        "Conformal Confidence Level",
        options=[0.95, 0.90],
        format_func=lambda x: f"{int(x * 100)}% Coverage Guarantee",
        index=0,
    )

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

    # Perform Live Prediction at Selected Cycle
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

    # Main Application Tabs
    tab_diag, tab_uq, tab_sensors, tab_fleet, tab_about = st.tabs([
        "🎯 Engine Diagnostics",
        "📐 Conformal Uncertainty",
        "📈 Sensor Intelligence",
        "🌐 Fleet Overview",
        "ℹ️ Model & Governance",
    ])

    # =========================================================================
    # TAB 1: ENGINE DIAGNOSTICS
    # =========================================================================
    with tab_diag:
        # Central RUL Hero Card
        render_rul_hero_card(
            predicted_rul=pred_res.predicted_rul,
            lower_bound=pred_res.selected_lower,
            upper_bound=pred_res.selected_upper,
            confidence_level=conf_level,
            health_category=pred_res.health_category,
            health_color=pred_res.health_color,
            category_desc=pred_res.category_description,
        )

        # Operational Metrics Row
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Turbofan Unit ID", f"Engine #{engine_id}")
        with col2:
            st.metric("Operating Cycle", f"Cycle {selected_cycle}", delta=f"{selected_cycle - max_cycle} to terminal" if selected_cycle != max_cycle else "Terminal snapshot")
        with col3:
            st.metric("Estimated Failure Cycle", f"Cycle {int(selected_cycle + pred_res.predicted_rul)}")
        with col4:
            st.metric("Conformal Band Margin", f"±{pred_res.interval_width / 2.0:.1f} cycles")

        # RUL Trajectory Plot over All Cycles
        st.markdown("#### 📉 Remaining Useful Life Trajectory & Historical Drift")
        if data_source == "NASA C-MAPSS FD001 (Built-in)":
            hist_preds = get_cached_trajectory_predictions(engine_id)
        else:
            hist_preds = predict_trajectory_history(full_trajectory, engine_id, model=champion_model, calibrator=conformal_calibrator)

        traj_fig = create_rul_trajectory_figure(hist_preds, selected_cycle)
        st.pyplot(traj_fig)

    # =========================================================================
    # TAB 2: CONFORMAL UNCERTAINTY
    # =========================================================================
    with tab_uq:
        st.markdown("### 📐 Conformal Prediction Interval Diagnostics")
        
        # Horizontal Gauge Comparison
        gauge_fig = create_conformal_gauge_figure(
            pred_res.predicted_rul,
            pred_res.lower_90,
            pred_res.upper_90,
            pred_res.lower_95,
            pred_res.upper_95,
        )
        st.pyplot(gauge_fig)

        # Quantitative Summary Table
        uq_data = {
            "Confidence Level": ["90% Marginal Coverage", "95% Marginal Coverage"],
            "Lower Bound (cycles)": [f"{pred_res.lower_90:.2f}", f"{pred_res.lower_95:.2f}"],
            "Point Estimate (cycles)": [f"{pred_res.predicted_rul:.2f}", f"{pred_res.predicted_rul:.2f}"],
            "Upper Bound (cycles)": [f"{pred_res.upper_90:.2f}", f"{pred_res.upper_95:.2f}"],
            "Interval Width (cycles)": [f"{pred_res.upper_90 - pred_res.lower_90:.2f}", f"{pred_res.upper_95 - pred_res.lower_95:.2f}"],
            "Guarantee Type": ["Distribution-Free", "Distribution-Free"],
        }
        st.table(pd.DataFrame(uq_data))

        render_conformal_explanation_card()

    # =========================================================================
    # TAB 3: SENSOR INTELLIGENCE
    # =========================================================================
    with tab_sensors:
        st.markdown("### 📈 Real-Time Sensor Telemetry & Degradation Trends")
        
        # Current Cycle Snapshot Table
        current_row = full_trajectory.loc[full_trajectory[CYCLE_COLUMN] == selected_cycle]
        if not current_row.empty:
            st.markdown(f"**Observed Sensor Values at Cycle {selected_cycle}:**")
            sensor_cols_present = [c for c in SENSOR_COLUMNS if c in current_row.columns]
            snapshot_df = current_row[sensor_cols_present].T.reset_index()
            snapshot_df.columns = ["Sensor Channel", "Measured Value"]
            
            # Show in 4 compact columns
            chunks = np.array_split(snapshot_df, 4)
            s_cols = st.columns(4)
            for col_widget, chunk in zip(s_cols, chunks):
                with col_widget:
                    st.dataframe(chunk, hide_index=True, use_container_width=True)

        # Sensor Trend Figures
        if selected_sensors:
            st.markdown("#### Multi-Channel Degradation Signatures")
            sensor_fig = create_sensor_trends_figure(full_trajectory, selected_sensors, selected_cycle)
            st.pyplot(sensor_fig)
        else:
            st.info("Select sensor channels from the sidebar to inspect degradation trends.")

    # =========================================================================
    # TAB 4: FLEET OVERVIEW
    # =========================================================================
    with tab_fleet:
        st.markdown("### 🌐 Fleet Inventory & Trajectory Length Summary")
        summary = get_fleet_summary(active_df)

        fcol1, fcol2, fcol3, fcol4 = st.columns(4)
        with fcol1:
            st.metric("Total Turbofan Assets", f"{summary['total_engines']} engines")
        with fcol2:
            st.metric("Total Operating Cycles", f"{summary['total_observations']:,} cycles")
        with fcol3:
            st.metric("Max Trajectory Length", f"{summary['max_trajectory_length']} cycles")
        with fcol4:
            st.metric("Median Trajectory Length", f"{summary['median_trajectory_length']:.0f} cycles")

        st.markdown("#### Active Fleet Telemetry Preview")
        st.dataframe(active_df.head(25), use_container_width=True)

    # =========================================================================
    # TAB 5: MODEL ARCHITECTURE & RESEARCH GOVERNANCE
    # =========================================================================
    with tab_about:
        st.markdown("### ℹ️ Machine Learning Pipeline & Technical Specifications")

        spec_data = {
            "System Parameter": [
                "Machine Learning Model",
                "Feature Configuration",
                "Total Predictor Count",
                "Temporal Rolling Windows",
                "Missing Value Strategy",
                "Uncertainty Methodology",
                "Calibration Dataset",
                "Dataset Benchmark",
                "Hardware / Framework",
            ],
            "Specification Details": [
                "XGBoost Regressor (Phase 7 Champion Pipeline Checkpoint)",
                "F2: Temporal Means, Slopes, and Raw Telemetry",
                "150 engineered continuous features (strictly causal)",
                "5, 10, and 20 operating cycles (backward-looking)",
                "SimpleImputer (Median strategy, fitted on training engines)",
                "Locally-Adaptive Split Conformal Prediction (Non-conformity quantile)",
                "Independent Phase 2 Validation Engines (N=20 engines, 4,070 cycles)",
                "NASA C-MAPSS FD001 (100 training engines, 100 test engines)",
                "Python 3.11, Scikit-Learn 1.9.1, XGBoost 3.2.0, Streamlit",
            ],
        }
        st.table(pd.DataFrame(spec_data))

        # Mandatory Governance Notice
        render_epistemic_disclaimer()


if __name__ == "__main__":
    main()
