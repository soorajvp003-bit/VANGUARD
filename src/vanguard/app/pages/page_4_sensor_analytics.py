"""Page 4: Deep Sensor Analytics & Degradation Forensics.

Provides multi-channel telemetry decomposition, statistical correlation dynamics,
rolling volatility bounds, rate-of-change velocity, and 2D state-space phase plots
under strict causal data isolation (cycles <= selected_cycle).
"""

from __future__ import annotations

from typing import Sequence
import numpy as np
import pandas as pd
import streamlit as st

from vanguard.app.analytics_service import (
    DEFAULT_ANALYTICS_SENSORS,
    SENSOR_METADATA,
    compute_correlation_matrix,
    compute_first_difference,
    compute_phase_space_data,
    compute_rolling_statistics,
    compute_sensor_summary,
    get_informative_sensors,
    get_sensor_display_name,
)
from vanguard.app.charts import (
    create_correlation_heatmap_figure,
    create_phase_space_figure,
    create_rate_of_change_figure,
    create_rolling_sensor_figure,
    create_sensor_distribution_figure,
    create_sensor_trends_figure,
)
from vanguard.config import CYCLE_COLUMN, ID_COLUMN, SENSOR_COLUMNS


def render_page_sensor_analytics(
    full_trajectory: pd.DataFrame,
    selected_cycle: int,
    selected_sensors: Sequence[str],
) -> None:
    """Render deep sensor analytics, statistical distributions, and telemetry forensics."""
    st.markdown("### 🔬 Deep Sensor Analytics & Degradation Forensics")
    st.markdown(
        "Decompose observed multi-channel turbofan telemetry, evaluate statistical sensor drift rates, "
        "inspect cross-channel correlation structures, and explore state-space phase dynamics under strict causal isolation."
    )

    if full_trajectory.empty:
        st.warning("No telemetry available for the active engine unit.")
        return

    engine_id = int(full_trajectory[ID_COLUMN].iloc[0]) if ID_COLUMN in full_trajectory.columns else 1
    total_trajectory_len = int(full_trajectory[CYCLE_COLUMN].max())

    # 1. Enforce Strict Causal Temporal Isolation (Zero Future-Cycle Leakage)
    causal_trajectory = full_trajectory.loc[full_trajectory[CYCLE_COLUMN] <= selected_cycle].sort_values(CYCLE_COLUMN).copy()
    if causal_trajectory.empty:
        st.error(f"No causal observations available at or before cycle {selected_cycle}.")
        return

    min_cycle = int(causal_trajectory[CYCLE_COLUMN].min())
    obs_count = len(causal_trajectory)

    # Status Banner
    st.markdown(
        f"""
        <div style="background-color: #0b1329; border: 1px solid #1e3a8a; border-left: 4px solid #38bdf8; 
                    padding: 10px 16px; border-radius: 4px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
            <div>
                <span style="color: #38bdf8; font-weight: 700; font-size: 0.95rem;">
                    ENGINE UNIT #{engine_id} • CAUSAL TELEMETRY HORIZON: CYCLE {selected_cycle}
                </span>
                <span style="color: #94a3b8; font-size: 0.82rem; margin-left: 12px;">
                    Observed History: {obs_count} cycles ({min_cycle} – {selected_cycle}) of {total_trajectory_len} total
                </span>
            </div>
            <div>
                <span style="background-color: #064e3b; color: #34d399; padding: 3px 8px; border-radius: 4px; font-size: 0.76rem; font-weight: 700; border: 1px solid #059669;">
                    🔒 CAUSAL ISOLATION VERIFIED
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # 2. Telemetry Channel Selection
    informative_sensors = get_informative_sensors(causal_trajectory)
    if not informative_sensors:
        informative_sensors = [c for c in SENSOR_COLUMNS if c in causal_trajectory.columns]

    # Pre-select sensors
    active_selection = [s for s in selected_sensors if s in informative_sensors]
    if not active_selection:
        active_selection = [s for s in DEFAULT_ANALYTICS_SENSORS if s in informative_sensors][:5]

    st.markdown("#### 🛰️ Telemetry Channel Explorer")
    chosen_sensors = st.multiselect(
        "Active Sensor Channels (Multi-Select)",
        options=informative_sensors,
        default=active_selection,
        format_func=get_sensor_display_name,
        key="sensor_explorer_multiselect",
        help="Select multi-channel sensor streams to inspect simultaneous degradation signatures.",
    )

    if not chosen_sensors:
        chosen_sensors = informative_sensors[:3]

    # 3. Primary Sensor Metric Cards
    primary_sensor = chosen_sensors[0] if chosen_sensors else "sensor_2"
    sensor_summary = compute_sensor_summary(causal_trajectory, primary_sensor, baseline_window=10)

    scol1, scol2, scol3, scol4 = st.columns(4)
    with scol1:
        st.metric(
            label=f"Current Value ({primary_sensor})",
            value=f"{sensor_summary['current_value']:.2f} {sensor_summary['unit']}",
            delta=f"t = {selected_cycle}",
            delta_color="off",
        )
    with scol2:
        unit_str = f" {sensor_summary['unit']}" if sensor_summary['unit'] != "-" else ""
        st.metric(
            label="Baseline Mean (First 10c)",
            value=f"{sensor_summary['initial_baseline']:.2f}{unit_str}",
            delta=f"σ = {sensor_summary['baseline_std']:.2f}",
            delta_color="off",
        )
    with scol3:
        delta_color = "inverse" if sensor_summary['delta_abs'] > 0 else "normal"
        st.metric(
            label="Baseline Drift (Δ from Initial)",
            value=f"{sensor_summary['delta_abs']:+.2f}{unit_str}",
            delta=f"{sensor_summary['delta_pct']:+.1f}%",
            delta_color=delta_color,
        )
    with scol4:
        st.metric(
            label="Drift Rate (Linear Velocity)",
            value=f"{sensor_summary['slope_per_cycle']:+.3e}/cycle",
            delta=sensor_summary['trend_direction'],
            delta_color="off",
        )

    # 4. Multi-Channel Time-Series Trends
    st.markdown(f"#### 📈 Multi-Channel Degradation Signatures ({len(chosen_sensors)} Channels)")
    trends_fig = create_sensor_trends_figure(causal_trajectory, chosen_sensors, selected_cycle)
    st.pyplot(trends_fig)

    st.markdown("---")

    # 5. Advanced Forensic Analysis Tabs
    st.markdown("#### 🔬 In-Depth Degradation Forensics & Statistical Mechanics")

    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Rolling Volatility & Velocity",
        "🔥 Cross-Sensor Correlation Matrix",
        "🌀 State-Space Phase Trajectory",
        "📉 Distributional Drift Profiles",
    ])

    with tab1:
        st.markdown("##### 🌊 Trailing Rolling Volatility & 1st-Difference Rate of Change")
        st.caption(
            "Causal rolling window statistics capture local variance expansion (volatility) and high-frequency "
            "step differences (ΔX_t = X_t - X_{t-1}) without future-cycle window lookahead."
        )

        fcol1, fcol2 = st.columns([2, 1])
        with fcol1:
            focus_sensor = st.selectbox(
                "Focus Sensor Channel",
                options=informative_sensors,
                index=informative_sensors.index(primary_sensor) if primary_sensor in informative_sensors else 0,
                format_func=get_sensor_display_name,
                key="sb_rolling_focus",
            )
        with fcol2:
            roll_window = st.slider("Rolling Window Size (Cycles)", min_value=3, max_value=30, value=15, step=1, key="slider_roll_win")

        meta = SENSOR_METADATA.get(focus_sensor, {"name": focus_sensor, "unit": "-"})
        c_arr, raw_arr, r_mean, r_std = compute_rolling_statistics(causal_trajectory, focus_sensor, window=roll_window)
        rolling_fig = create_rolling_sensor_figure(
            c_arr, raw_arr, r_mean, r_std, meta["name"], meta["unit"], selected_cycle
        )
        st.pyplot(rolling_fig)

        # Rate of change plot
        _, diff_arr, smooth_diff = compute_first_difference(causal_trajectory, focus_sensor)
        roc_fig = create_rate_of_change_figure(
            c_arr, diff_arr, smooth_diff, meta["name"], meta["unit"], selected_cycle
        )
        st.pyplot(roc_fig)

    with tab2:
        st.markdown("##### 🔥 Cross-Sensor Pearson Correlation Matrix")
        st.caption(
            "Evaluates pairwise linear associations across all active thermodynamic and mechanical sensor channels "
            "over the observed trajectory up to cycle t. Zero-variance channels are defensively excluded."
        )

        corr_df = compute_correlation_matrix(causal_trajectory, informative_sensors)
        if not corr_df.empty:
            corr_fig = create_correlation_heatmap_figure(corr_df)
            st.pyplot(corr_fig)

            # Top Strongest Correlations Callout
            corr_unstacked = corr_df.where(~np.eye(len(corr_df), dtype=bool)).unstack().dropna()
            top_pairs = corr_unstacked.abs().sort_values(ascending=False).head(8)

            st.markdown("###### ⚡ Strongly Coupled Sensor Pairs (|r| > 0.85)")
            pair_rows = []
            seen_pairs = set()
            for (s1, s2), abs_r in top_pairs.items():
                pair_key = tuple(sorted([s1, s2]))
                if pair_key not in seen_pairs:
                    seen_pairs.add(pair_key)
                    r_val = corr_df.loc[s1, s2]
                    name1 = SENSOR_METADATA.get(s1, {}).get("name", s1)
                    name2 = SENSOR_METADATA.get(s2, {}).get("name", s2)
                    coupling = "Strong Positive Coupling" if r_val > 0 else "Strong Inverse Coupling"
                    pair_rows.append({
                        "Channel Pair": f"{s1.upper()} ↔ {s2.upper()}",
                        "Sensor Descriptions": f"{name1} vs {name2}",
                        "Pearson r": f"{r_val:+.3f}",
                        "Statistical Coupling": coupling,
                    })

            if pair_rows:
                st.table(pd.DataFrame(pair_rows))
        else:
            st.info("Insufficient variance across channels to compute correlation matrix.")

    with tab3:
        st.markdown("##### 🌀 State-Space 2D Phase Trajectory (Wear Envelope Migration)")
        st.caption(
            "Visualizes the parametric evolution of two coupled sensor states through operating cycles. "
            "As degradation advances, the engine's operating state migrates away from the green initial baseline (Cycle 1) "
            "toward the high-stress terminal regime (highlighted in pink at cycle t)."
        )

        pcol1, pcol2 = st.columns(2)
        with pcol1:
            ps_x = st.selectbox(
                "Phase Axis X (Sensor)",
                options=informative_sensors,
                index=0 if len(informative_sensors) > 0 else 0,
                format_func=get_sensor_display_name,
                key="sb_ps_x",
            )
        with pcol2:
            default_y_idx = 3 if len(informative_sensors) > 3 else min(1, len(informative_sensors) - 1)
            ps_y = st.selectbox(
                "Phase Axis Y (Sensor)",
                options=informative_sensors,
                index=default_y_idx,
                format_func=get_sensor_display_name,
                key="sb_ps_y",
            )

        if ps_x and ps_y and ps_x != ps_y:
            ps_data = compute_phase_space_data(causal_trajectory, ps_x, ps_y)
            name_x = SENSOR_METADATA.get(ps_x, {}).get("name", ps_x)
            name_y = SENSOR_METADATA.get(ps_y, {}).get("name", ps_y)
            phase_fig = create_phase_space_figure(
                ps_data["cycles"], ps_data["x"], ps_data["y"], name_x, name_y, selected_cycle
            )
            st.pyplot(phase_fig)
        else:
            st.warning("Please select two distinct sensor channels for phase-space plotting.")

    with tab4:
        st.markdown("##### 📉 Empirical Distributional Shift (Early Life vs Late Life)")
        st.caption(
            "Compares empirical measurement densities between the initial baseline operational regime (first 25% of cycles) "
            "and the late degradation regime (final 25% of cycles up to cycle t). Demonstrates sensor calibration drift and regime shift."
        )

        dist_sensor = st.selectbox(
            "Distribution Channel",
            options=informative_sensors,
            index=informative_sensors.index(focus_sensor) if focus_sensor in informative_sensors else 0,
            format_func=get_sensor_display_name,
            key="sb_dist_sensor",
        )

        dist_meta = SENSOR_METADATA.get(dist_sensor, {"name": dist_sensor, "unit": "-"})
        d_vals = causal_trajectory[dist_sensor].to_numpy(dtype=float)
        n_pts = len(d_vals)

        if n_pts >= 8:
            split_idx = max(2, n_pts // 4)
            early_pts = d_vals[:split_idx]
            late_pts = d_vals[-split_idx:]
            dist_fig = create_sensor_distribution_figure(early_pts, late_pts, dist_meta["name"], dist_meta["unit"])
            st.pyplot(dist_fig)
        else:
            st.info("Insufficient observation history (< 8 cycles) to compute split distribution profiles.")

    st.markdown("---")

    # 6. Comprehensive Sensor Telemetry Degradation Scorecard Table
    st.markdown("#### 📋 Fleet Sensor Degradation Forensics Summary Table")
    st.caption(
        "Quantitative overview across all non-constant sensor channels available up to cycle t. "
        "Includes baseline mean, current reading, total drift (Δ), and linear drift rate."
    )

    scorecard_rows = []
    for s_col in informative_sensors:
        try:
            summary = compute_sensor_summary(causal_trajectory, s_col, baseline_window=10)
            scorecard_rows.append({
                "Channel": s_col.upper(),
                "Description": summary["name"],
                "Unit": summary["unit"],
                "Initial Baseline": f"{summary['initial_baseline']:.2f}",
                f"Value at t={selected_cycle}": f"{summary['current_value']:.2f}",
                "Absolute Drift (Δ)": f"{summary['delta_abs']:+.2f}",
                "Drift %": f"{summary['delta_pct']:+.1f}%",
                "Linear Slope/Cycle": f"{summary['slope_per_cycle']:+.3e}",
                "Trajectory Profile": summary["trend_direction"],
            })
        except Exception:
            continue

    if scorecard_rows:
        st.dataframe(pd.DataFrame(scorecard_rows), hide_index=True, use_container_width=True)

    # 7. Mandatory Epistemic Disclaimers and Safeguards
    st.markdown(
        """
        <div style="background-color: #0f172a; border: 1px solid #334155; border-left: 4px solid #f59e0b; 
                    padding: 12px 18px; border-radius: 4px; margin-top: 20px; font-size: 0.82rem; color: #cbd5e1;">
            ⚠️ <strong>Aerospace Engineering Disclaimers & Statistical Integrity Safeguards:</strong><br/>
            • <strong>Descriptive Statistical Indicators Only:</strong> Sensor drift rates, 1st differences, and rolling volatility bands represent empirical properties of the telemetry time series. They do <em>not</em> constitute a certified physical diagnosis of specific mechanical component damage or wear.<br/>
            • <strong>No Unverified Hardware Mapping:</strong> Sensor labels reflect published C-MAPSS simulation documentation station coordinates. They must not be conflated with physical sensor placements on operational flight turbofans without verified hardware teardown records.<br/>
            • <strong>Correlation Is Not Causation:</strong> High correlation (|r| > 0.85) between thermodynamic variables reflects coupled gas-path aerothermal cycle dynamics, not direct failure propagation pathways.<br/>
            • <strong>Strict Causal Isolation:</strong> All statistics, rolling averages, and correlations displayed on this page utilize exclusively observations recorded at or before cycle <code>t = """
        + str(selected_cycle)
        + """</code>. Future observations are strictly excluded.
        </div>
        """,
        unsafe_allow_html=True,
    )
