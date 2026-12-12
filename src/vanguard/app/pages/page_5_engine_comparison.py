"""Page 5: Multi-Engine Fleet Comparison & Comparative Diagnostics.

Provides multi-engine comparative RUL benchmarking, conformal envelope overlays,
dual-mode absolute vs. normalized lifecycle alignments, common sensor channel overlays,
and structured fleet scorecard diagnostics across 2–4 turbofan units.
"""

from __future__ import annotations

from typing import Sequence
import pandas as pd
import streamlit as st
from sklearn.pipeline import Pipeline

from vanguard.app.analytics_service import (
    DEFAULT_ANALYTICS_SENSORS,
    SENSOR_METADATA,
    add_normalized_lifecycle_column,
    compute_sensor_summary,
    get_engine_comparison_summary,
    get_informative_sensors,
    get_multi_engine_trajectories,
    get_sensor_display_name,
)
from vanguard.app.charts import (
    create_multi_engine_rul_figure,
    create_multi_engine_sensor_figure,
)
from vanguard.app.inference import load_champion_model, load_conformal_calibrator
from vanguard.app.state import get_state, set_state
from vanguard.config import CYCLE_COLUMN, ID_COLUMN
from vanguard.phase8.phase8_2_prediction_intervals import ConformalCalibrator


def render_page_engine_comparison(
    active_df: pd.DataFrame,
    compare_engine_ids: Sequence[int],
    model: Pipeline | None = None,
    calibrator: ConformalCalibrator | None = None,
) -> None:
    """Render the multi-engine fleet comparison and comparative benchmarking workspace."""
    st.markdown("### ⚖️ Multi-Engine Fleet Comparison & Comparative Diagnostics")
    st.markdown(
        "Benchmark degradation signatures, trajectory profiles, and finite-sample conformal uncertainty "
        "across multiple turbofan assets side-by-side."
    )

    if active_df.empty:
        st.warning("No fleet telemetry dataset available.")
        return

    # Ensure models are loaded defensively
    if model is None:
        model = load_champion_model()
    if calibrator is None:
        calibrator = load_conformal_calibrator()

    all_engines = sorted(active_df[ID_COLUMN].unique().tolist())

    # 1. Multi-Engine Selector (2 to 4 engines)
    st.markdown("#### 🎯 Fleet Asset Selection (Select 2–4 Units)")

    # Curated Preset Shortcuts
    preset_col1, preset_col2 = st.columns([2, 1])
    with preset_col1:
        default_selected = [eid for eid in compare_engine_ids if eid in all_engines][:4]
        if len(default_selected) < 2 and len(all_engines) >= 2:
            default_selected = [31, 35, 100] if set([31, 35, 100]).issubset(all_engines) else all_engines[:3]

        selected_engines = st.multiselect(
            "Select Turbofan Engines to Benchmark (2 to 4 recommended)",
            options=all_engines,
            default=default_selected,
            key="multi_engine_compare_selector",
            help="Select between 2 and 4 turbofan units for side-by-side comparative diagnostics.",
        )
        set_state("compare_engine_ids", selected_engines)

    with preset_col2:
        st.markdown(
            """
            <div style="background-color: #0f172a; border: 1px solid #1e293b; padding: 10px 14px; border-radius: 6px; font-size: 0.8rem;">
                <span style="color: #38bdf8; font-weight: 700;">RECOMMENDED COHORTS</span><br/>
                • <strong>Disparate Stages:</strong> Units 31, 35, 81, 100<br/>
                • <strong>Late-Life Wear:</strong> Units 31, 35<br/>
                • <strong>Healthy Baseline:</strong> Units 99, 100
            </div>
            """,
            unsafe_allow_html=True,
        )

    if len(selected_engines) < 2:
        st.info("ℹ️ Please select at least two turbofan engines to perform comparative diagnostics.")
        return

    if len(selected_engines) > 4:
        st.warning("⚠️ Maximum 4 engines recommended for visual clarity. Displaying the first 4 selected units.")
        selected_engines = selected_engines[:4]

    st.markdown("---")

    # 2. Comparative Health Metric Cards
    scorecard_data = get_engine_comparison_summary(active_df, selected_engines, model=model, calibrator=calibrator)

    st.markdown("#### 📊 Comparative RUL & Health Status (Terminal Horizons)")
    m_cols = st.columns(len(scorecard_data))
    for idx, sc in enumerate(scorecard_data):
        with m_cols[idx]:
            eid = sc["engine_id"]
            rul = sc["predicted_rul"]
            cat = sc["health_category"]
            color = sc["health_color"]
            lo95 = sc["lower_95"]
            hi95 = sc["upper_95"]
            span = sc["max_cycle"]

            st.markdown(
                f"""
                <div style="background-color: #1e293b; border-top: 4px solid {color}; border-radius: 6px; padding: 12px; margin-bottom: 12px;">
                    <div style="font-size: 0.8rem; color: #94a3b8; font-weight: 700;">UNIT #{eid} • CYCLE {span}</div>
                    <div style="font-size: 1.45rem; font-weight: 800; color: #f8fafc; margin: 4px 0;">{rul:.1f} <span style="font-size: 0.85rem; color: #94a3b8;">cycles</span></div>
                    <div style="background-color: #0f172a; padding: 4px 8px; border-radius: 4px; display: inline-block; font-size: 0.78rem; font-weight: 700; color: {color}; margin-bottom: 6px;">{cat}</div>
                    <div style="font-size: 0.75rem; color: #cbd5e1;">95% CI: [{lo95:.1f}, {hi95:.1f}]</div>
                    <div style="font-size: 0.72rem; color: #64748b;">Span: ±{(hi95 - lo95) / 2.0:.1f} c (Width: {hi95 - lo95:.1f})</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("---")

    # 3. Comparative Trajectory Overlays (Absolute vs. Normalized)
    st.markdown("#### 📉 Superimposed RUL Trajectories & Conformal Uncertainty Envelopes")

    align_col1, align_col2 = st.columns([2, 1])
    with align_col1:
        alignment_mode = st.radio(
            "Trajectory Alignment Coordinate",
            options=["Absolute Operating Cycles (time_in_cycles)", "Normalized Lifecycle Elapsed (% of T_max)"],
            index=0,
            horizontal=True,
            key="rb_trajectory_alignment",
        )
    with align_col2:
        is_normalized = "Normalized" in alignment_mode

    # Fetch trajectory histories for selected engines
    raw_trajectories = get_multi_engine_trajectories(active_df, selected_engines, model=model, calibrator=calibrator)
    current_cycles = {sc["engine_id"]: sc["selected_cycle"] for sc in scorecard_data}

    if is_normalized:
        st.markdown(
            """
            <div style="background-color: #0c4a6e; border-left: 4px solid #38bdf8; padding: 8px 14px; border-radius: 4px; font-size: 0.8rem; color: #e0f2fe; margin-bottom: 12px;">
                ℹ️ <strong>Retrospective Descriptive Comparison — Not a Real-Time Forecasting Metric:</strong><br/>
                Normalized lifecycle percentage aligns disparate historical lifespans (<em>t</em> / <em>T</em><sub>max</sub> &times; 100%) 
                for retrospective shape and degradation comparison. In real-time online operation, the terminal cycle <em>T</em><sub>max</sub> is unknown.
            </div>
            """,
            unsafe_allow_html=True,
        )
        norm_trajectories = {eid: add_normalized_lifecycle_column(df) for eid, df in raw_trajectories.items()}
        rul_fig = create_multi_engine_rul_figure(norm_trajectories, current_cycles=current_cycles, normalized=True)
    else:
        rul_fig = create_multi_engine_rul_figure(raw_trajectories, current_cycles=current_cycles, normalized=False)

    st.pyplot(rul_fig)

    st.markdown("---")

    # 4. Comparative Sensor Telemetry Overlays
    st.markdown("#### 🛰️ Cross-Engine Common Sensor Channel Comparison")
    st.caption("Superimpose telemetry signatures for any selected sensor across the benchmarked fleet units.")

    informative_sensors = get_informative_sensors(active_df)
    if not informative_sensors:
        informative_sensors = [c for c in DEFAULT_ANALYTICS_SENSORS if c in active_df.columns]

    sel_common_sensor = st.selectbox(
        "Common Sensor Channel for Fleet Overlay",
        options=informative_sensors,
        index=0 if len(informative_sensors) > 0 else 0,
        format_func=get_sensor_display_name,
        key="sb_common_sensor",
    )

    meta = SENSOR_METADATA.get(sel_common_sensor, {"name": sel_common_sensor, "unit": "-"})
    sensor_fig = create_multi_engine_sensor_figure(
        active_df,
        selected_engines,
        sel_common_sensor,
        meta["name"],
        meta["unit"],
        normalized=is_normalized,
    )
    st.pyplot(sensor_fig)

    # Cross-Engine Sensor Summary Table
    st.markdown("###### 📊 Sensor Drift Comparison Across Benchmarked Units")
    sensor_summary_rows = []
    for eid in selected_engines:
        edf = active_df.loc[active_df[ID_COLUMN] == eid]
        if not edf.empty and sel_common_sensor in edf.columns:
            s_sum = compute_sensor_summary(edf, sel_common_sensor, baseline_window=10)
            sensor_summary_rows.append({
                "Engine Unit": f"Engine #{eid}",
                "Observed Cycles": f"1 – {int(edf[CYCLE_COLUMN].max())}",
                "Initial Baseline": f"{s_sum['initial_baseline']:.2f} {s_sum['unit']}",
                "Terminal Value": f"{s_sum['current_value']:.2f} {s_sum['unit']}",
                "Absolute Drift (Δ)": f"{s_sum['delta_abs']:+.2f}",
                "Drift %": f"{s_sum['delta_pct']:+.1f}%",
                "Linear Slope/Cycle": f"{s_sum['slope_per_cycle']:+.3e}",
                "Trend Profile": s_sum["trend_direction"],
            })

    if sensor_summary_rows:
        st.dataframe(pd.DataFrame(sensor_summary_rows), hide_index=True, use_container_width=True)

    st.markdown("---")

    # 5. Fleet Comparison Scorecard Table
    st.markdown("#### 📋 Fleet Comparative Diagnostic Scorecard")
    scorecard_rows = []
    for sc in scorecard_data:
        scorecard_rows.append({
            "Engine Unit ID": f"Engine #{sc['engine_id']}",
            "Operational Horizon": f"Cycle {sc['selected_cycle']} (of {sc['max_cycle']})",
            "Predicted RUL (cycles)": f"{sc['predicted_rul']:.1f}",
            "90% Conformal Range": f"[{sc['lower_90']:.1f}, {sc['upper_90']:.1f}]",
            "95% Conformal Range": f"[{sc['lower_95']:.1f}, {sc['upper_95']:.1f}]",
            "95% CI Width": f"{sc['width_95']:.1f} cycles",
            "Assessed Health Status": sc["health_category"],
        })

    st.dataframe(pd.DataFrame(scorecard_rows), hide_index=True, use_container_width=True)

    # 6. Epistemic Safeguards & Disclaimers
    st.markdown(
        """
        <div style="background-color: #0f172a; border: 1px solid #334155; border-left: 4px solid #38bdf8; 
                    padding: 12px 18px; border-radius: 4px; margin-top: 20px; font-size: 0.82rem; color: #cbd5e1;">
            🔒 <strong>Fleet Benchmarking Safeguards:</strong><br/>
            • <strong>No Unvalidated Aggregate Scores:</strong> VANGUARD presents individual unit metrics, conformal prediction intervals, and transparent trajectory overlays. It deliberately omits uncalibrated single-number "fleet health indices" that obscure unit-specific uncertainty.<br/>
            • <strong>Disparate Trajectory Lifespans:</strong> C-MAPSS FD001 test engines terminate at varying operating cycles (e.g. Unit 31 at cycle 196 vs Unit 100 at cycle 130). Direct cycle-by-cycle comparisons must account for disparate operational histories.<br/>
            • <strong>Zero Data Contamination:</strong> Inference for each turbofan asset is strictly quarantined. Feature engineering operates independently on each engine's trajectory without cross-engine information leakage.
        </div>
        """,
        unsafe_allow_html=True,
    )
