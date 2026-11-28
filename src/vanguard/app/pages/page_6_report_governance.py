"""Page 6: Diagnostic Report Generator & Research Governance."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from vanguard.app.components import render_epistemic_disclaimer
from vanguard.app.inference import PredictionResult


def render_page_report_governance(
    engine_id: int,
    selected_cycle: int,
    pred_res: PredictionResult,
) -> None:
    """Render the diagnostic report generator and research governance register."""
    st.markdown("### 📋 Diagnostic Engineering Reports & Research Governance")
    st.markdown(
        "Compile standardized diagnostic engineering reports and inspect machine-learning pipeline specifications, "
        "reproducibility manifests, and epistemic research governance boundaries."
    )

    # Diagnostic Report Compilation Shell
    st.markdown("#### 📄 Diagnostic Inspection Report Compilation")
    rcol1, rcol2 = st.columns([2, 1])
    with rcol1:
        st.markdown(
            f"""
            <div style="background-color: #1e293b; border: 1px solid #334155; padding: 18px; border-radius: 8px;">
                <div style="color: #38bdf8; font-weight: 700; font-size: 1.05rem; margin-bottom: 6px;">
                    Turbofan Engine #{engine_id} Diagnostic Dossier
                </div>
                <div style="color: #cbd5e1; font-size: 0.88rem; line-height: 1.5;">
                    Target Evaluation: Cycle {selected_cycle} &bull; Predicted RUL: {pred_res.predicted_rul:.1f} cycles
                    <br/>
                    Conformal Bounds: [{pred_res.lower_95:.1f} – {pred_res.upper_95:.1f}] cycles (95% Coverage)
                    <br/>
                    Health Classification: <span style="color: {pred_res.health_color}; font-weight: 700;">● {pred_res.health_category}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with rcol2:
        st.button("📥 Generate Diagnostic Report (Stage 6)", use_container_width=True)
        st.caption("Stage 6 will compile a multi-page PDF diagnostic dossier with embedded telemetry tables and audit seals.")

    st.markdown("---")

    # Full Technical Specifications Table
    st.markdown("#### ℹ️ Machine Learning Pipeline & Model Specifications")
    spec_data = {
        "System Parameter": [
            "Machine Learning Model",
            "Feature Configuration",
            "Total Predictor Count",
            "Temporal Rolling Windows",
            "Missing Value Strategy",
            "Uncertainty Methodology",
            "Calibration Dataset",
            "Dataset Benchmark",
            "Hardware / Framework",
        ],
        "Specification Details": [
            "XGBoost Regressor (Phase 7 Champion Pipeline Checkpoint)",
            "F2: Temporal Means, Slopes, and Raw Telemetry",
            "150 engineered continuous features (strictly causal)",
            "5, 10, and 20 operating cycles (backward-looking)",
            "SimpleImputer (Median strategy, fitted on training engines)",
            "Locally-Adaptive Split Conformal Prediction (Non-conformity quantile)",
            "Independent Phase 2 Validation Engines (N=20 engines, 4,070 cycles)",
            "NASA C-MAPSS FD001 (100 training engines, 100 test engines)",
            "Python 3.11, Scikit-Learn 1.9.1, XGBoost 3.2.0, Streamlit",
        ],
    }
    st.table(pd.DataFrame(spec_data))

    # Mandatory Research Governance Notice
    render_epistemic_disclaimer()
