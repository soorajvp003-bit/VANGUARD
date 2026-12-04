"""Page 1: Fleet Command Center & Executive Overview."""

from __future__ import annotations

from typing import Sequence

import pandas as pd
import streamlit as st

from vanguard.app.analytics_service import (
    DEFAULT_ANALYTICS_SENSORS,
    SENSOR_METADATA,
    compute_sensor_summary,
    slice_causal_trajectory,
)
from vanguard.app.components import render_rul_hero_card
from vanguard.app.data_service import get_fleet_summary
from vanguard.app.inference import PredictionResult
from vanguard.config import CYCLE_COLUMN


def render_page_fleet_overview(
    active_df: pd.DataFrame,
    engine_id: int | None = None,
    selected_cycle: int | None = None,
    pred_res: PredictionResult | None = None,
    full_trajectory: pd.DataFrame | None = None,
    selected_sensors: Sequence[str] | None = None,
) -> None:
    """Render the executive fleet command center overview and active engine diagnostic snapshot."""
    st.markdown("### 🌐 Fleet Command Center & Fleet Readiness Overview")
    st.markdown(
        "Real-time operational health summary across the active turbofan fleet and selected engine horizon. "
        "Adjust the sidebar Engine Unit or Operating Cycle controls to update predictions and causal telemetry."
    )

    summary = get_fleet_summary(active_df)

    # Executive Fleet KPI Ribbon
    fcol1, fcol2, fcol3, fcol4 = st.columns(4)
    with fcol1:
        st.metric("Total Turbofan Assets", f"{summary['total_engines']}")
    with fcol2:
        st.metric("Total Operating Cycles", f"{summary['total_observations']:,}")
    with fcol3:
        st.metric("Max Trajectory", f"{summary['max_trajectory_length']} c")
    with fcol4:
        st.metric("Median Trajectory", f"{summary['median_trajectory_length']:.0f} c")

    # Active Selected Engine Snapshot & Uncertainty Summary
    if pred_res is not None and engine_id is not None and selected_cycle is not None:
        st.markdown("---")
        st.markdown(f"#### 🎯 Active Engine Command Snapshot — Engine #{engine_id} (Cycle {selected_cycle})")

        render_rul_hero_card(
            predicted_rul=pred_res.predicted_rul,
            lower_bound=pred_res.selected_lower,
            upper_bound=pred_res.selected_upper,
            confidence_level=pred_res.selected_confidence,
            health_category=pred_res.health_category,
            health_color=pred_res.health_color,
            category_desc=pred_res.category_description,
        )

        kcol1, kcol2, kcol3, kcol4 = st.columns(4)
        with kcol1:
            st.metric("Selected Engine / Cycle", f"Unit #{engine_id}", delta=f"t = {selected_cycle}", delta_color="off")
        with kcol2:
            st.metric(
                "90% Conformal Interval",
                f"[{pred_res.lower_90:.1f}, {pred_res.upper_90:.1f}]",
                delta=f"Width: {pred_res.upper_90 - pred_res.lower_90:.1f} c",
                delta_color="off",
            )
        with kcol3:
            st.metric(
                "95% Conformal Interval",
                f"[{pred_res.lower_95:.1f}, {pred_res.upper_95:.1f}]",
                delta=f"Width: {pred_res.upper_95 - pred_res.lower_95:.1f} c",
                delta_color="off",
            )
        with kcol4:
            st.metric("Feature Schema", f"{pred_res.feature_count} F2", delta="Strictly Causal <= t", delta_color="off")

        if full_trajectory is not None and not full_trajectory.empty:
            causal_traj = slice_causal_trajectory(full_trajectory, selected_cycle)
            chosen_sensors = [s for s in (selected_sensors or DEFAULT_ANALYTICS_SENSORS[:4]) if s in causal_traj.columns]
            if chosen_sensors and not causal_traj.empty:
                st.markdown(f"##### 🛰️ Causal Sensor Summary Through Cycle {selected_cycle}")
                sensor_rows = []
                for s_col in chosen_sensors[:6]:
                    s_sum = compute_sensor_summary(causal_traj, s_col, baseline_window=10)
                    meta = SENSOR_METADATA.get(s_col, {"name": s_col, "unit": "-"})
                    sensor_rows.append(
                        {
                            "Channel": s_col.upper(),
                            "Description": meta["name"],
                            "Unit": meta["unit"],
                            f"Value (t={selected_cycle})": f"{s_sum['current_value']:.2f}",
                            "Baseline (1-10c)": f"{s_sum['initial_baseline']:.2f}",
                            "Net Drift (Δ)": f"{s_sum['delta_abs']:+.2f} ({s_sum['delta_pct']:+.1f}%)",
                            "Trend": s_sum["trend_direction"],
                        }
                    )
                st.dataframe(pd.DataFrame(sensor_rows), hide_index=True, use_container_width=True)

    st.markdown("---")

    # Quick Inspection Presets
    st.markdown("#### 🎯 Curated Fleet Scenarios")
    pcol1, pcol2, pcol3, pcol4 = st.columns(4)
    with pcol1:
        st.markdown(
            """
            <div style="background-color: #1e293b; border-left: 4px solid #ef4444; padding: 12px; border-radius: 6px;">
                <div style="color: #ef4444; font-weight: 700; font-size: 0.88rem;">Unit #31</div>
                <div style="color: #f8fafc; font-size: 1.1rem; font-weight: 800;">Critical Terminal</div>
                <div style="color: #94a3b8; font-size: 0.78rem;">Late-life rapid degradation near end-of-life.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with pcol2:
        st.markdown(
            """
            <div style="background-color: #1e293b; border-left: 4px solid #f97316; padding: 12px; border-radius: 6px;">
                <div style="color: #f97316; font-weight: 700; font-size: 0.88rem;">Unit #35</div>
                <div style="color: #f8fafc; font-size: 1.1rem; font-weight: 800;">Rapid Wear</div>
                <div style="color: #94a3b8; font-size: 0.78rem;">Accelerated sensor drift in late cycles.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with pcol3:
        st.markdown(
            """
            <div style="background-color: #1e293b; border-left: 4px solid #eab308; padding: 12px; border-radius: 6px;">
                <div style="color: #eab308; font-weight: 700; font-size: 0.88rem;">Unit #81</div>
                <div style="color: #f8fafc; font-size: 1.1rem; font-weight: 800;">Inspection Advisory</div>
                <div style="color: #94a3b8; font-size: 0.78rem;">Mid-to-late life transitional wear envelope.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with pcol4:
        st.markdown(
            """
            <div style="background-color: #1e293b; border-left: 4px solid #22c55e; padding: 12px; border-radius: 6px;">
                <div style="color: #22c55e; font-weight: 700; font-size: 0.88rem;">Unit #100</div>
                <div style="color: #f8fafc; font-size: 1.1rem; font-weight: 800;">Healthy Baseline</div>
                <div style="color: #94a3b8; font-size: 0.78rem;">Nominal operating baseline with wide confidence.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")

    # Active Telemetry Table
    st.markdown("#### 📋 Active Fleet Telemetry Preview")
    st.dataframe(active_df.head(25), use_container_width=True)
