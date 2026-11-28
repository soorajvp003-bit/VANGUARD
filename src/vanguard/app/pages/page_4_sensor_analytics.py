"""Page 4: Deep Sensor Analytics & Degradation Forensics."""

from __future__ import annotations

from typing import Sequence
import numpy as np
import pandas as pd
import streamlit as st

from vanguard.app.charts import create_sensor_trends_figure
from vanguard.config import CYCLE_COLUMN, SENSOR_COLUMNS


def render_page_sensor_analytics(
    full_trajectory: pd.DataFrame,
    selected_cycle: int,
    selected_sensors: Sequence[str],
) -> None:
    """Render deep sensor analytics and degradation telemetry signatures."""
    st.markdown("### 🔬 Deep Sensor Analytics & Telemetry Signatures")
    st.markdown(
        "Inspect observed multi-channel sensor readings across historical engine cycles. "
        "Select telemetry channels from the sidebar to visualize channel-specific degradation profiles."
    )

    # Current Cycle Telemetry Snapshot Table
    current_row = full_trajectory.loc[full_trajectory[CYCLE_COLUMN] == selected_cycle]
    if not current_row.empty:
        st.markdown(f"#### 📊 Observed Telemetry Values at Cycle {selected_cycle}")
        sensor_cols_present = [c for c in SENSOR_COLUMNS if c in current_row.columns]
        snapshot_df = current_row[sensor_cols_present].T.reset_index()
        snapshot_df.columns = ["Sensor Channel", "Measured Value"]

        # Show in 4 compact columns
        chunks = np.array_split(snapshot_df, 4)
        s_cols = st.columns(4)
        for col_widget, chunk in zip(s_cols, chunks):
            with col_widget:
                st.dataframe(chunk, hide_index=True, use_container_width=True)

    st.markdown("---")

    # Multi-Channel Degradation Trends
    if selected_sensors:
        st.markdown("#### 📈 Multi-Channel Degradation Signatures")
        sensor_fig = create_sensor_trends_figure(full_trajectory, selected_sensors, selected_cycle)
        st.pyplot(sensor_fig)
    else:
        st.info("Select sensor channels from the sidebar to inspect degradation trends.")

    st.markdown("---")

    # Advanced Forensics Preview (Stage 4 Target)
    st.markdown("#### 🔍 Advanced Degradation Forensics (Stage 4 Preview)")
    st.info(
        "Stage 4 will introduce cross-sensor correlation phase-space plots (e.g., LPT temperature vs HPC pressure) "
        "and rolling 1st-derivative degradation velocity indicators (Δsensor/Δt) to identify accelerating wear regimes."
    )
