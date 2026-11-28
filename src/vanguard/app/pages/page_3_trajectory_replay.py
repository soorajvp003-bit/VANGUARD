"""Page 3: Trajectory Analysis & Causal Historical Replay."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from vanguard.app.charts import create_conformal_gauge_figure, create_rul_trajectory_figure
from vanguard.app.components import render_conformal_explanation_card
from vanguard.app.inference import PredictionResult


def render_page_trajectory_replay(
    engine_id: int,
    selected_cycle: int,
    hist_preds: pd.DataFrame,
    pred_res: PredictionResult,
) -> None:
    """Render the trajectory analysis and causal historical replay page."""
    st.markdown("### ⏱️ Trajectory Analysis & Causal Historical Replay")
    st.markdown(
        "Inspect sequential RUL degradation trajectories with finite-sample conformal prediction envelopes. "
        "Use the transport controls below to replay the engine's operational history cycle-by-cycle."
    )

    # Replay Transport Controls Toolbar (Stage 1 Shell)
    st.markdown("#### ⏯️ Historical Replay Controller")
    tcol1, tcol2, tcol3, tcol4, tcol5, tcol6 = st.columns([1, 1, 1.5, 1, 1, 2])
    with tcol1:
        st.button("⏮️ Start", use_container_width=True, help="Jump to Cycle 1")
    with tcol2:
        st.button("◀️ Step -1", use_container_width=True, help="Step backward 1 cycle")
    with tcol3:
        st.button("▶️ Play Replay", use_container_width=True, help="Start automated playback")
    with tcol4:
        st.button("▶️ Step +1", use_container_width=True, help="Step forward 1 cycle")
    with tcol5:
        st.button("⏭️ End", use_container_width=True, help="Jump to terminal cycle")
    with tcol6:
        st.selectbox("Playback Speed", options=["0.5x", "1.0x (Normal)", "2.0x", "5.0x"], index=1)

    st.markdown("---")

    # Primary RUL Trajectory Plot
    st.markdown("#### 📉 Remaining Useful Life (RUL) Trajectory & 95% Conformal Envelope")
    traj_fig = create_rul_trajectory_figure(hist_preds, selected_cycle)
    st.pyplot(traj_fig)

    st.markdown("---")

    # Conformal Uncertainty Gauge
    st.markdown("#### 📐 Conformal Coverage Diagnostics (At Selected Cycle)")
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
        "Interval Width (cycles)": [
            f"{pred_res.upper_90 - pred_res.lower_90:.2f}",
            f"{pred_res.upper_95 - pred_res.lower_95:.2f}",
        ],
        "Coverage Property": ["Finite-Sample Distribution-Free", "Finite-Sample Distribution-Free"],
    }
    st.table(pd.DataFrame(uq_data))

    render_conformal_explanation_card()
