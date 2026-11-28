"""Page 1: Fleet Command Center & Executive Overview."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from vanguard.app.data_service import get_fleet_summary
from vanguard.config import ID_COLUMN


def render_page_fleet_overview(active_df: pd.DataFrame) -> None:
    """Render the executive fleet command center overview."""
    st.markdown("### 🌐 Fleet Command Center & Fleet Readiness Overview")
    st.markdown(
        "Real-time operational health summary across the active turbofan fleet. "
        "Select an engine asset from the sidebar or use the quick inspection shortcuts below."
    )

    summary = get_fleet_summary(active_df)

    # Executive KPI Ribbon
    fcol1, fcol2, fcol3, fcol4 = st.columns(4)
    with fcol1:
        st.metric("Total Turbofan Assets", f"{summary['total_engines']} engines")
    with fcol2:
        st.metric("Total Operating Cycles", f"{summary['total_observations']:,} cycles")
    with fcol3:
        st.metric("Max Trajectory Length", f"{summary['max_trajectory_length']} cycles")
    with fcol4:
        st.metric("Median Trajectory Length", f"{summary['median_trajectory_length']:.0f} cycles")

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
