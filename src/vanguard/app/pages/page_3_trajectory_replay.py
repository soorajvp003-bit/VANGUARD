"""Page 3: Trajectory Analysis & Causal Historical Replay.

Provides interactive playback controls, sequential diagnostic metrics,
finite-sample conformal envelopes, observed telemetry snapshots, and lifecycle
milestones while enforcing strict causal isolation (zero future-cycle data leakage).
"""

from __future__ import annotations

import time
from typing import Any
import pandas as pd
import streamlit as st

from vanguard.app.charts import (
    create_conformal_gauge_figure,
    create_replay_trajectory_figure,
)
from vanguard.app.components import render_conformal_explanation_card
from vanguard.app.inference import PredictionResult, classify_health_category
from vanguard.app.replay_service import (
    SPEED_PRESETS,
    get_milestone_events,
    get_replay_state,
    jump_to_cycle,
    set_replay_speed,
    step_replay,
    stop_replay,
    toggle_replay_playback,
)
from vanguard.app.state import get_state, set_active_cycle, set_state
from vanguard.config import CYCLE_COLUMN, ID_COLUMN

# Curated key degradation sensors for cycle snapshot display
KEY_TELEMETRY_SENSORS = [
    ("sensor_2", "LPC Outlet Temp (T24)", "°R"),
    ("sensor_3", "HPC Outlet Temp (T30)", "°R"),
    ("sensor_4", "LPT Outlet Temp (T50)", "°R"),
    ("sensor_7", "HPC Outlet Pressure (P30)", "psia"),
    ("sensor_11", "Static HPC Outlet Pressure (Ps30)", "psia"),
    ("sensor_12", "Fuel Flow to Ps30 Ratio (phi)", "pps/psi"),
    ("sensor_15", "Bypass Duct Ratio (BPR)", "-"),
    ("sensor_20", "HPT Coolant Bleed (W31)", "lbm/s"),
    ("sensor_21", "LPT Coolant Bleed (W32)", "lbm/s"),
]


def render_page_trajectory_replay(
    engine_id: int,
    selected_cycle: int,
    hist_preds: pd.DataFrame,
    pred_res: PredictionResult,
    full_trajectory: pd.DataFrame | None = None,
) -> None:
    """Render the trajectory analysis and causal historical replay page."""
    st.markdown("### ⏱️ Trajectory Analysis & Causal Historical Replay")
    st.markdown(
        "Inspect sequential RUL degradation trajectories with finite-sample conformal prediction envelopes. "
        "Use the transport controls below to replay the engine's operational history cycle-by-cycle "
        "under strict causal data isolation."
    )

    # 1. Determine Cycle Bounds
    min_cycle = int(hist_preds[CYCLE_COLUMN].min()) if not hist_preds.empty else 1
    max_cycle = int(hist_preds[CYCLE_COLUMN].max()) if not hist_preds.empty else selected_cycle

    # Process pending automated playback step before any widgets are instantiated
    if get_state("pending_playback_step", False):
        set_state("pending_playback_step", False)
        if selected_cycle < max_cycle:
            selected_cycle += 1
            set_active_cycle(selected_cycle, min_cycle, max_cycle)
            st.session_state["scrubber_slider"] = selected_cycle

    # Ensure selected_cycle is clamped to valid boundaries
    if selected_cycle < min_cycle:
        selected_cycle = min_cycle
        set_active_cycle(selected_cycle, min_cycle, max_cycle)
    elif selected_cycle > max_cycle:
        selected_cycle = max_cycle
        set_active_cycle(selected_cycle, min_cycle, max_cycle)

    # 2. Replay State & Boundaries
    rep_state = get_replay_state()
    is_playing = rep_state["is_playing"]
    current_speed = rep_state["speed"]
    step_delay = rep_state["step_delay"]

    prev_disabled = (selected_cycle <= min_cycle) or is_playing
    next_disabled = (selected_cycle >= max_cycle) or is_playing

    # Callbacks for transport controls to guarantee seamless Streamlit widget sync
    def _cb_first():
        jump_to_cycle(min_cycle, min_cycle, max_cycle)
        st.session_state["scrubber_slider"] = min_cycle

    def _cb_prev():
        new_c = step_replay(-1, min_cycle, max_cycle)
        st.session_state["scrubber_slider"] = new_c

    def _cb_toggle():
        toggle_replay_playback(min_cycle, max_cycle)
        st.session_state["scrubber_slider"] = get_state("selected_cycle", min_cycle)

    def _cb_next():
        new_c = step_replay(1, min_cycle, max_cycle)
        st.session_state["scrubber_slider"] = new_c

    def _cb_last():
        jump_to_cycle(max_cycle, min_cycle, max_cycle)
        st.session_state["scrubber_slider"] = max_cycle

    def _cb_scrubber():
        new_val = int(st.session_state.get("scrubber_slider", selected_cycle))
        jump_to_cycle(new_val, min_cycle, max_cycle)

    # 3. Transport Controls Toolbar
    st.markdown("#### ⏯️ Historical Replay Transport Controls")

    tcol1, tcol2, tcol3, tcol4, tcol5, tcol6 = st.columns([1, 1, 1.4, 1, 1, 1.8])

    with tcol1:
        st.button(
            "⏮️ First",
            disabled=prev_disabled,
            use_container_width=True,
            key="btn_first",
            help="Jump to Cycle 1",
            on_click=_cb_first,
        )

    with tcol2:
        st.button(
            "◀️ Step -1",
            disabled=prev_disabled,
            use_container_width=True,
            key="btn_step_prev",
            help="Step backward 1 cycle",
            on_click=_cb_prev,
        )

    with tcol3:
        if is_playing:
            st.button(
                "⏸️ Pause",
                use_container_width=True,
                key="btn_pause",
                help="Pause automated playback",
                on_click=_cb_toggle,
            )
        else:
            st.button(
                "▶️ Play Replay",
                use_container_width=True,
                key="btn_play",
                help="Start automated sequential playback",
                on_click=_cb_toggle,
            )

    with tcol4:
        st.button(
            "▶️ Step +1",
            disabled=next_disabled,
            use_container_width=True,
            key="btn_step_next",
            help="Step forward 1 cycle",
            on_click=_cb_next,
        )

    with tcol5:
        st.button(
            "⏭️ Last",
            disabled=next_disabled,
            use_container_width=True,
            key="btn_last",
            help="Jump to terminal cycle",
            on_click=_cb_last,
        )

    with tcol6:
        speed_labels = list(SPEED_PRESETS.keys())
        current_idx = 1
        for idx, (label, val) in enumerate(SPEED_PRESETS.items()):
            if abs(val - current_speed) < 1e-4:
                current_idx = idx
                break
        selected_speed_label = st.selectbox(
            "Playback Speed",
            options=speed_labels,
            index=current_idx,
            key="select_playback_speed",
            label_visibility="collapsed",
        )
        new_speed = SPEED_PRESETS[selected_speed_label]
        if abs(new_speed - current_speed) > 1e-4:
            set_replay_speed(new_speed)
            st.rerun()

    # 4. Progress Bar, Status Badge & Scrubber Slider
    progress_val = float(selected_cycle - min_cycle) / float(max(1, max_cycle - min_cycle))
    st.progress(progress_val)

    # Status Bar
    stat_col1, stat_col2 = st.columns([1.5, 1])
    with stat_col1:
        st.markdown(
            f"**Operating Cycle:** `{selected_cycle}` of `{max_cycle}` cycles "
            f"(`{progress_val * 100:.1f}%` trajectory elapsed)"
        )
    with stat_col2:
        if is_playing:
            st.markdown(
                f"<div style='text-align: right;'>"
                f"<span style='background-color: #064e3b; color: #34d399; padding: 4px 10px; border-radius: 4px; font-size: 0.82rem; font-weight: 700; border: 1px solid #059669;'>"
                f"🟢 PLAYING ({current_speed}x • {step_delay:.2f}s/step)</span>"
                f"</div>",
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"<div style='text-align: right;'>"
                f"<span style='background-color: #1e293b; color: #94a3b8; padding: 4px 10px; border-radius: 4px; font-size: 0.82rem; font-weight: 700; border: 1px solid #334155;'>"
                f"⏸️ PAUSED (Horizon: t={selected_cycle})</span>"
                f"</div>",
                unsafe_allow_html=True,
            )

    # Scrubber Slider
    scrubber_cycle = st.slider(
        "Scrub Trajectory Position",
        min_value=min_cycle,
        max_value=max_cycle,
        value=selected_cycle,
        step=1,
        key="scrubber_slider",
        help="Scrub backward or forward through historical operating cycles.",
        disabled=is_playing,
        on_change=_cb_scrubber,
    )

    st.markdown("---")

    # 5. Synchronized Diagnostics at Selected Operating Cycle
    health_cat, health_color, health_desc = classify_health_category(pred_res.predicted_rul)

    mcol1, mcol2, mcol3, mcol4 = st.columns(4)
    with mcol1:
        st.metric(
            label="Predicted RUL",
            value=f"{pred_res.predicted_rul:.1f} cycles",
            delta=f"t = {selected_cycle}",
            delta_color="off",
        )
    with mcol2:
        st.markdown(
            f"""
            <div style="background-color: #1e293b; padding: 12px; border-radius: 6px; border-left: 4px solid {health_color};">
                <div style="font-size: 0.78rem; color: #94a3b8; font-weight: 600; text-transform: uppercase;">Health Assessment</div>
                <div style="font-size: 1.25rem; font-weight: 800; color: {health_color}; margin-top: 2px;">{health_cat}</div>
                <div style="font-size: 0.72rem; color: #cbd5e1; margin-top: 2px;">{health_desc}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with mcol3:
        st.metric(
            label="90% Conformal Interval",
            value=f"[{pred_res.lower_90:.1f}, {pred_res.upper_90:.1f}]",
            delta=f"Width: {pred_res.upper_90 - pred_res.lower_90:.1f} c",
            delta_color="off",
        )
    with mcol4:
        st.metric(
            label="95% Conformal Interval",
            value=f"[{pred_res.lower_95:.1f}, {pred_res.upper_95:.1f}]",
            delta=f"Width: {pred_res.upper_95 - pred_res.lower_95:.1f} c",
            delta_color="off",
        )

    st.markdown("---")

    # 6. Primary Replay Trajectory Plot (Observed Past vs Future Reference)
    st.markdown("#### 📉 Causal Trajectory Replay & Conformal Confidence Envelopes")
    replay_fig = create_replay_trajectory_figure(hist_preds, selected_cycle)
    st.pyplot(replay_fig)

    st.caption(
        "Blue shaded band and solid cyan line represent causal historical observations available up to cycle t. "
        "Dashed gray line represents retrospective future model predictions (cycles > t, not ground truth), strictly isolated "
        "from inference at cycle t."
    )

    st.markdown("---")

    # 7. Telemetry Snapshot at Current Cycle (Observed Sensor Channels)
    st.markdown(f"#### 🛰️ Observed Sensor Telemetry Snapshot (At Cycle {selected_cycle})")

    if full_trajectory is not None and not full_trajectory.empty:
        obs_row = full_trajectory[full_trajectory[CYCLE_COLUMN] == selected_cycle]
        if not obs_row.empty:
            scols = st.columns(3)
            for idx, (s_col, s_name, s_unit) in enumerate(KEY_TELEMETRY_SENSORS):
                if s_col in obs_row.columns:
                    val = float(obs_row[s_col].iloc[0])
                    col_target = scols[idx % 3]
                    with col_target:
                        unit_str = f" {s_unit}" if s_unit != "-" else ""
                        st.metric(
                            label=f"{s_name} ({s_col})",
                            value=f"{val:.3f}{unit_str}",
                        )

    st.markdown(
        f"""
        <div style="background-color: #0b1329; border: 1px solid #1e3a8a; border-left: 4px solid #3b82f6; 
                    padding: 8px 14px; border-radius: 4px; margin-top: 10px; font-size: 0.8rem; color: #93c5fd;">
            🔒 <strong>Strict Causal Isolation Guarantee:</strong> Feature generation for cycle <code>t = {selected_cycle}</code> 
            utilizes exclusively observed telemetry records <code>X<sub>1</sub> &hellip; X<sub>{selected_cycle}</sub></code>. 
            All sensor readings from future cycles (<code>&tau; &gt; {selected_cycle}</code>) are mathematically and programmatically excluded.
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    # 8. Lifecycle Milestone Transitions
    st.markdown("#### 🚩 Lifecycle Degradation Milestones")
    milestones = get_milestone_events(hist_preds)

    if milestones:
        m_cols = st.columns(len(milestones))
        for idx, m in enumerate(milestones):
            m_cyc = m["cycle"]
            m_cat = m["category"]
            m_color = m["color"]
            m_rul = m["rul"]
            has_passed = (m_cyc <= selected_cycle)

            status_label = "✅ PASSED" if has_passed else "⏳ PROJECTED"
            border_style = f"2px solid {m_color}" if has_passed else "1px dashed #475569"
            bg_style = "#1e293b" if has_passed else "#0f172a"
            opacity = "1.0" if has_passed else "0.65"

            with m_cols[idx]:
                st.markdown(
                    f"""
                    <div style="background-color: {bg_style}; border: {border_style}; border-radius: 6px; 
                                padding: 10px; opacity: {opacity}; text-align: center;">
                        <div style="font-size: 0.72rem; color: #94a3b8; font-weight: 700;">{status_label}</div>
                        <div style="font-size: 1.05rem; font-weight: 800; color: {m_color}; margin: 4px 0;">{m_cat}</div>
                        <div style="font-size: 0.82rem; color: #f8fafc; font-weight: 600;">Cycle {m_cyc}</div>
                        <div style="font-size: 0.72rem; color: #64748b;">RUL: {m_rul:.1f} c</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    st.markdown("---")

    # 9. Conformal Uncertainty Coverage Diagnostics
    st.markdown("#### 📐 Finite-Sample Conformal Prediction Coverage Diagnostics")
    gauge_fig = create_conformal_gauge_figure(
        pred_res.predicted_rul,
        pred_res.lower_90,
        pred_res.upper_90,
        pred_res.lower_95,
        pred_res.upper_95,
    )
    st.pyplot(gauge_fig)

    uq_data = {
        "Confidence Level": ["90% Marginal Coverage", "95% Marginal Coverage"],
        "Lower Bound (cycles)": [f"{pred_res.lower_90:.2f}", f"{pred_res.lower_95:.2f}"],
        "Point Estimate (cycles)": [f"{pred_res.predicted_rul:.2f}", f"{pred_res.predicted_rul:.2f}"],
        "Upper Bound (cycles)": [f"{pred_res.upper_90:.2f}", f"{pred_res.upper_95:.2f}"],
        "Interval Width (cycles)": [
            f"{pred_res.upper_90 - pred_res.lower_90:.2f}",
            f"{pred_res.upper_95 - pred_res.lower_95:.2f}",
        ],
        "Coverage Property": ["Finite-Sample Distribution-Free", "Finite-Sample Distribution-Free"],
    }
    st.table(pd.DataFrame(uq_data))

    render_conformal_explanation_card()

    # 10. Automated Playback Loop Stepper
    if is_playing:
        if selected_cycle < max_cycle:
            time.sleep(step_delay)
            set_state("pending_playback_step", True)
            st.rerun()
        else:
            stop_replay()
            st.toast(f"Replay completed at terminal cycle {max_cycle}.", icon="🏁")
            st.rerun()
