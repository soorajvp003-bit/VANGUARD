"""Page 2: Illustrative 3D Turbofan Visualization & Live Diagnostics."""

from __future__ import annotations

import streamlit as st

from vanguard.app.components import render_rul_hero_card
from vanguard.app.inference import PredictionResult
from vanguard.app.state import get_state
from vanguard.app.threejs_viewer import render_turbofan_3d_viewer


def render_page_turbofan_visualizer(
    engine_id: int,
    selected_cycle: int,
    max_cycle: int,
    conf_level: float,
    pred_res: PredictionResult,
) -> None:
    """Render the illustrative 3D turbofan engineering visualization workspace."""
    st.markdown("### ✈️ Illustrative 3D Turbofan Engineering Visualization")
    st.markdown(
        "*Note: This 3D representation is an illustrative turbofan engineering visualization for demonstration "
        "and visual orientation. It does not represent a validated physical digital twin or CAD-certified mechanical model. "
        "Actual sensor telemetry and machine-learning predictions are displayed in the dedicated diagnostic panels below.*"
    )

    # Central RUL Hero Card (Distinct ML Prediction Panel)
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
        st.metric(
            "Operating Cycle",
            f"Cycle {selected_cycle}",
            delta=f"{selected_cycle - max_cycle} to terminal" if selected_cycle != max_cycle else "Terminal snapshot",
        )
    with col3:
        st.metric("Estimated Failure Cycle", f"Cycle {int(selected_cycle + pred_res.predicted_rul)}")
    with col4:
        st.metric("Conformal Band Margin", f"±{pred_res.interval_width / 2.0:.1f} cycles")

    st.markdown("---")

    # 3D Visualizer Viewport Container
    st.markdown("#### 🛠️ Interactive 3D Turbofan Assembly Viewport")
    
    # Retrieve user preferences from centralized session state
    reduced_motion = get_state("reduced_motion", False)
    cutaway_mode = get_state("threejs_cutaway_mode", "cutaway_90")

    # Embedded Procedural Three.js WebGL Component
    render_turbofan_3d_viewer(
        height=560,
        reduced_motion=reduced_motion,
        initial_cutaway=cutaway_mode,
    )

    # Viewport Help and Epistemic Legend
    st.markdown(
        """
        <div style="background-color: #0f172a; border: 1px solid #334155; padding: 12px 18px; 
                    border-radius: 6px; margin-top: 10px; margin-bottom: 24px; font-size: 0.82rem; color: #94a3b8;">
            <div style="color: #38bdf8; font-weight: 700; margin-bottom: 4px;">
                🎮 3D Navigation Guide & Component Taxonomy:
            </div>
            <div style="display: flex; justify-content: space-between; flex-wrap: wrap; gap: 12px;">
                <div>
                    <strong>Mouse Controls:</strong> Left-click + drag to orbit &bull; Right-click + drag to pan &bull; Scroll wheel to zoom
                </div>
                <div>
                    <strong>Interactive Toolbar:</strong> Casing cutaway (90&deg; / 180&deg; / Full / Off) &bull; Section spotlight &bull; Pause &bull; Airflow &bull; Reset view
                </div>
            </div>
            <div style="margin-top: 8px; padding-top: 8px; border-top: 1px solid #1e293b; color: #64748b; font-size: 0.76rem;">
                <strong>Epistemic Notice:</strong> Component geometric boundaries (Intake Fan &rarr; Booster LPC &rarr; Core HPC &rarr; Combustor &rarr; HPT &rarr; LPT &rarr; Exhaust) 
                are illustrative spatial references. Actual C-MAPSS sensor values are processed strictly by the causal Phase 7/8 machine-learning pipeline without unverified physical mappings.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
