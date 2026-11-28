"""Page 2: Illustrative 3D Turbofan Visualization & Live Diagnostics."""

from __future__ import annotations

import streamlit as st

from vanguard.app.components import render_rul_hero_card
from vanguard.app.inference import PredictionResult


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

    # 3D Visualizer Viewport Shell
    st.markdown("#### 🛠️ 3D Turbofan Assembly Viewport (Stage 1 Shell)")
    
    st.markdown(
        f"""
        <div style="background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
                    border: 2px dashed #38bdf8; border-radius: 12px; padding: 36px 24px; text-align: center; margin-bottom: 24px;">
            <div style="font-size: 3rem; margin-bottom: 8px;">✈️</div>
            <div style="color: #38bdf8; font-size: 1.4rem; font-weight: 700; margin-bottom: 6px;">
                Illustrative 3D Turbofan Assembly
            </div>
            <div style="color: #cbd5e1; font-size: 0.95rem; max-width: 650px; margin: 0 auto 16px auto; line-height: 1.5;">
                Engine #{engine_id} &bull; Cycle {selected_cycle} &bull; Health Status: 
                <span style="color: {pred_res.health_color}; font-weight: 700;">● {pred_res.health_category}</span>
                <br/>
                Procedural WebGL Three.js component ready for Stage 2 integration. Features planned:
                interactive OrbitControls (rotate/pan/zoom), 90&deg;/180&deg; cutaway casing toggles,
                animated fan rotation, and illustrative visual health state highlighting.
            </div>
            <div style="display: inline-block; background-color: #0f172a; border: 1px solid #334155; 
                        padding: 8px 16px; border-radius: 6px; color: #94a3b8; font-size: 0.82rem;">
                Viewport Height: 520px &bull; WebGL Accelerated &bull; Reduced-Motion Compatible
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
