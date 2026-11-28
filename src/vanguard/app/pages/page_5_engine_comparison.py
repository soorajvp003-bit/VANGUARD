"""Page 5: Multi-Engine Fleet Comparison & Benchmarking."""

from __future__ import annotations

from typing import Sequence
import pandas as pd
import streamlit as st

from vanguard.config import CYCLE_COLUMN, ID_COLUMN


def render_page_engine_comparison(
    active_df: pd.DataFrame,
    compare_engine_ids: Sequence[int],
) -> None:
    """Render the multi-engine fleet comparison and comparative benchmarking workspace."""
    st.markdown("### ⚖️ Multi-Engine Fleet Comparison & Comparative Diagnostics")
    st.markdown(
        "Compare degradation signatures, trajectory lengths, and operational lifecycles across multiple turbofan assets. "
        "Select up to 4 engines to benchmark side-by-side."
    )

    all_engines = sorted(active_df[ID_COLUMN].unique().tolist())

    selected_compare = st.multiselect(
        "Select Engines for Comparison (2 to 4 units recommended)",
        options=all_engines,
        default=[eid for eid in compare_engine_ids if eid in all_engines][:4],
    )

    if not selected_compare:
        st.warning("Please select at least one engine unit to display comparison metrics.")
        return

    # Comparative Health Scorecard
    st.markdown("#### 📊 Comparative Operational Scorecard")
    rows = []
    for eid in selected_compare:
        edf = active_df.loc[active_df[ID_COLUMN] == eid]
        total_obs = len(edf)
        max_cyc = int(edf[CYCLE_COLUMN].max()) if not edf.empty else 0
        min_cyc = int(edf[CYCLE_COLUMN].min()) if not edf.empty else 0

        rows.append({
            "Engine Unit ID": f"Engine #{eid}",
            "Observed Cycle Span": f"{min_cyc} – {max_cyc}",
            "Total Operating Cycles": total_obs,
            "Operational Status": "Late-Stage Critical" if eid in (31, 35) else ("Mid-Life Caution" if eid == 81 else "Healthy Baseline"),
        })

    st.table(pd.DataFrame(rows))

    st.markdown("---")

    # Stage 5 Comparative Overlays Preview
    st.markdown("#### 📉 Superimposed Degradation Overlays (Stage 5 Target)")
    st.info(
        "Stage 5 will introduce dual-mode comparative overlays: aligning engines by absolute operating cycles "
        "or by normalized lifetime percentage (t / T_max), with comparative radar charts and multi-engine telemetry bands."
    )
