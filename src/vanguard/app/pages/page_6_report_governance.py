"""Page 6: Diagnostic PDF Report Generator & Research Governance."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Sequence

import pandas as pd
import streamlit as st

from vanguard.app.analytics_service import DEFAULT_ANALYTICS_SENSORS, get_sensor_display_name, slice_causal_trajectory
from vanguard.app.components import render_epistemic_disclaimer
from vanguard.app.inference import PredictionResult
from vanguard.app.pdf_service import REPORT_PROTOTYPE_DISCLAIMER, generate_diagnostic_pdf_bytes
from vanguard.app.state import get_state


def _validate_report_inputs(
    engine_id: int,
    selected_cycle: int,
    pred_res: PredictionResult | None,
) -> tuple[bool, str | None]:
    """Validate engine, cycle, and prediction objects before PDF compilation."""
    if not isinstance(engine_id, int) or engine_id <= 0:
        return False, f"Invalid engine identifier ({engine_id}). Select a valid engine unit."
    if not isinstance(selected_cycle, int) or selected_cycle <= 0:
        return False, f"Invalid operating cycle ({selected_cycle}). Select a cycle >= 1."
    if pred_res is None or not isinstance(pred_res, PredictionResult):
        return False, "Missing model prediction result for the active engine and cycle."
    if pred_res.engine_id != engine_id or pred_res.selected_cycle != selected_cycle:
        return (
            False,
            f"State mismatch: prediction corresponds to Engine #{pred_res.engine_id} Cycle "
            f"{pred_res.selected_cycle}, not Engine #{engine_id} Cycle {selected_cycle}.",
        )
    return True, None


def render_page_report_governance(
    engine_id: int,
    selected_cycle: int,
    pred_res: PredictionResult,
    full_trajectory: pd.DataFrame | None = None,
    hist_preds: pd.DataFrame | None = None,
    selected_sensors: Sequence[str] | None = None,
    dataset_label: str | None = None,
) -> None:
    """Render the diagnostic PDF report generator and research governance console."""
    st.markdown("### 📋 Diagnostic Engineering Reports & Research Governance")
    st.markdown(
        "Compile an A4 multi-page aerospace diagnostic PDF dossier for the active turbofan unit and cycle, "
        "and inspect frozen model specifications, conformal provenance, and active research governance boundaries."
    )

    active_dataset = dataset_label or str(get_state("telemetry_source", "NASA C-MAPSS FD001 (Built-in)"))
    chosen_sensors = list(selected_sensors) if selected_sensors else list(DEFAULT_ANALYTICS_SENSORS[:4])

    # Causal observation count preview
    causal_obs_count = 0
    if full_trajectory is not None and not full_trajectory.empty:
        causal_df = slice_causal_trajectory(full_trajectory, selected_cycle)
        causal_obs_count = len(causal_df)

    # ------------------------------------------------------------------
    # 1. Diagnostic PDF Report Compilation & Preview
    # ------------------------------------------------------------------
    st.markdown("#### 📄 Diagnostic PDF Dossier Generator (A4 Aerospace Format)")

    is_valid, validation_err = _validate_report_inputs(engine_id, selected_cycle, pred_res)
    if not is_valid:
        st.error(f"Report Validation Error: {validation_err}")

    current_report_key = (
        int(engine_id),
        int(selected_cycle),
        round(float(pred_res.predicted_rul), 4) if pred_res else None,
        round(float(pred_res.selected_confidence), 4) if pred_res else None,
        tuple(chosen_sensors),
        active_dataset,
    )

    cached_key = st.session_state.get("pdf_report_key")
    if cached_key is not None and cached_key != current_report_key:
        # Invalidate stale PDF buffer automatically when engine, cycle, or sensor selection changes
        st.session_state.pop("pdf_report_bytes", None)
        st.session_state.pop("pdf_report_timestamp", None)
        st.session_state["pdf_report_stale_notice"] = True
        st.session_state.pop("pdf_report_key", None)

    rcol1, rcol2 = st.columns([2, 1])
    with rcol1:
        st.markdown(
            f"""
            <div style="background-color: #1e293b; border: 1px solid #334155; padding: 18px; border-radius: 8px;">
                <div style="color: #38bdf8; font-weight: 700; font-size: 1.05rem; margin-bottom: 8px;">
                    Turbofan Engine #{engine_id} Diagnostic Dossier — Pre-Export Summary
                </div>
                <div style="color: #cbd5e1; font-size: 0.88rem; line-height: 1.6;">
                    <strong>Evaluation Horizon:</strong> Cycle {selected_cycle}
                    ({causal_obs_count if causal_obs_count else 'N/A'} causal cycles observed)
                    &bull; <strong>Source:</strong> {active_dataset}
                    <br/>
                    <strong>Predicted RUL:</strong> {pred_res.predicted_rul:.1f} cycles
                    &bull; <strong>Health Status:</strong>
                    <span style="color: {pred_res.health_color}; font-weight: 700;">● {pred_res.health_category}</span>
                    <br/>
                    <strong>90% Conformal Interval:</strong> [{pred_res.lower_90:.1f} – {pred_res.upper_90:.1f}] cycles
                    &bull; <strong>95% Conformal Interval:</strong> [{pred_res.lower_95:.1f} – {pred_res.upper_95:.1f}] cycles
                    <br/>
                    <strong>Included Sensor Channels:</strong> {', '.join(s.upper() for s in chosen_sensors[:4])}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with rcol2:
        generate_clicked = st.button(
            "📥 Generate Diagnostic PDF",
            use_container_width=True,
            type="primary",
            disabled=not is_valid,
            key="btn_generate_diagnostic_pdf",
        )

        if generate_clicked and is_valid:
            with st.spinner("Compiling 5-page A4 diagnostic PDF dossier and embedding figures..."):
                try:
                    gen_ts = datetime.now(timezone.utc)
                    pdf_bytes = generate_diagnostic_pdf_bytes(
                        engine_id=engine_id,
                        selected_cycle=selected_cycle,
                        pred_res=pred_res,
                        full_trajectory=full_trajectory,
                        hist_preds=hist_preds,
                        selected_sensors=chosen_sensors,
                        dataset_label=active_dataset,
                        generated_at=gen_ts,
                    )
                    st.session_state["pdf_report_bytes"] = pdf_bytes
                    st.session_state["pdf_report_key"] = current_report_key
                    st.session_state["pdf_report_timestamp"] = gen_ts.strftime("%Y-%m-%d %H:%M:%S UTC")
                    st.session_state["pdf_report_stale_notice"] = False
                except Exception as exc:
                    st.error(f"PDF Generation Failed: {exc}")

        if st.session_state.get("pdf_report_stale_notice"):
            st.info(
                "Engine, cycle, or sensor context changed. Click 'Generate Diagnostic PDF' to compile an updated dossier."
            )

        ready_pdf: bytes | None = st.session_state.get("pdf_report_bytes")
        if ready_pdf is not None and st.session_state.get("pdf_report_key") == current_report_key:
            size_kb = len(ready_pdf) / 1024.0
            st.success(
                f"PDF ready ({size_kb:.1f} KB) • Compiled {st.session_state.get('pdf_report_timestamp', '')}"
            )
            st.download_button(
                label="⬇️ Download Diagnostic PDF",
                data=ready_pdf,
                file_name=f"vanguard_engine_{engine_id}_cycle_{selected_cycle}_diagnostic_dossier.pdf",
                mime="application/pdf",
                use_container_width=True,
                key="btn_download_diagnostic_pdf",
            )
        else:
            st.caption("Click Generate Diagnostic PDF above to build an in-memory A4 PDF ready for instant download.")

    # Report Structure Preview Table
    with st.expander("📑 Preview Generated Dossier Structure (5-Page A4 Layout)", expanded=True):
        preview_rows = [
            ["Page 1", "Executive Diagnostic Summary", f"VANGUARD branding, timestamp, Engine #{engine_id}, Cycle {selected_cycle}, RUL {pred_res.predicted_rul:.1f}c, 90% & 95% CIs, prototype disclaimer"],
            ["Page 2", "Engine Telemetry (Causal <= t)", f"Readings, baseline means, drift rates, and trend plots with Cycle {selected_cycle} marker ({len(chosen_sensors[:4])} selected channels)"],
            ["Page 3", "RUL Trajectory & Uncertainty", "Causal RUL trajectory, 90%/95% conformal gauge, current-cycle marker, retrospective vs. causal boundary"],
            ["Page 4", "Statistical Analytics", "Trailing 15-cycle +/- 2-sigma rolling volatility, cross-sensor Pearson correlation heatmap, top coupled pairs, indicator guide"],
            ["Page 5", "Model & Research Governance", "Phase 7 XGBoost, Phase 8.2 conformal provenance, 150-feature F2 schema, Phase 8.5/8.6/9 status, airworthiness notice"],
        ]
        st.dataframe(
            pd.DataFrame(preview_rows, columns=["Section", "Page Title", "Included Diagnostic Contents"]),
            hide_index=True,
            use_container_width=True,
        )

    st.markdown("---")

    # ------------------------------------------------------------------
    # 2. Research Governance & Artifact Provenance Register
    # ------------------------------------------------------------------
    st.markdown("#### 🛡️ Research Governance, Artifact Provenance & Protocol Status")

    st.markdown(
        f"""
        <div style="background-color: #1e293b; border-left: 4px solid #f59e0b; padding: 14px 18px;
                    border-radius: 6px; margin-bottom: 18px; border: 1px solid #334155; border-left-width: 4px;">
            <div style="color: #fbbf24; font-weight: 700; font-size: 0.88rem; text-transform: uppercase; margin-bottom: 4px;">
                ⚠️ Prototype Boundary Statement
            </div>
            <div style="color: #f8fafc; font-size: 0.9rem; line-height: 1.55;">
                {REPORT_PROTOTYPE_DISCLAIMER}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    gcol1, gcol2, gcol3 = st.columns(3)
    with gcol1:
        st.markdown(
            """
            <div style="background-color: #1e293b; border: 1px solid #334155; border-top: 3px solid #f59e0b; padding: 12px 14px; border-radius: 6px;">
                <div style="color: #94a3b8; font-size: 0.78rem; font-weight: 600;">Phase 8.5 Qualification</div>
                <div style="color: #f8fafc; font-size: 1.02rem; font-weight: 700; margin: 4px 0;">CLOSED_WITH_QUALIFICATIONS</div>
                <div style="color: #cbd5e1; font-size: 0.76rem;">CRIT-8.5.1 Failed | CRIT-8.5.2 Passed</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with gcol2:
        st.markdown(
            """
            <div style="background-color: #1e293b; border: 1px solid #334155; border-top: 3px solid #ef4444; padding: 12px 14px; border-radius: 6px;">
                <div style="color: #94a3b8; font-size: 0.78rem; font-weight: 600;">Phase 8.6 Embargo</div>
                <div style="color: #fca5a5; font-size: 1.02rem; font-weight: 700; margin: 4px 0;">EXECUTION UNAUTHORIZED</div>
                <div style="color: #cbd5e1; font-size: 0.76rem;">Protocol design under review</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with gcol3:
        st.markdown(
            """
            <div style="background-color: #1e293b; border: 1px solid #334155; border-top: 3px solid #38bdf8; padding: 12px 14px; border-radius: 6px;">
                <div style="color: #94a3b8; font-size: 0.78rem; font-weight: 600;">Phase 9 Status</div>
                <div style="color: #f8fafc; font-size: 1.02rem; font-weight: 700; margin: 4px 0;">NOT STARTED</div>
                <div style="color: #cbd5e1; font-size: 0.76rem;">Frozen research pipeline active</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("#### ℹ️ Machine Learning Pipeline, Schema & Provenance Specifications")
    spec_data = {
        "Governance Dimension": [
            "Dataset Provenance",
            "Frozen Champion Model",
            "Frozen Conformal Calibrator",
            "Model Input Feature Schema",
            "Conformal Calibration Provenance",
            "Evaluation Limitations",
            "Phase 8.5 Qualification Status",
            "Phase 8.6 Execution Embargo",
            "Phase 9 Status",
            "True Labels & Sealed Outputs",
        ],
        "Authoritative Specification & Boundaries": [
            "NASA C-MAPSS FD001 simulated turbofan run-to-failure benchmark (100 training engines, 100 test engines; single sea-level operating condition).",
            "Phase 7 XGBoost Regressor Pipeline (models/phase7/final_xgboost_pipeline.joblib). Strictly read-only; no retraining or parameter updates.",
            "Phase 8.2 Locally-Adaptive Split Conformal Calibrator (models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib). Fixed quantiles.",
            "150 strictly causal F2 features: 3 operating settings + 21 sensors x (raw + 3 trailing rolling means + 3 trailing OLS slopes over w in {5, 10, 20}, center=False).",
            "Calibrated exclusively on Phase 2 held-out validation partition (20 engines, 4,070 operating cycles). Zero test labels used during fitting.",
            "Evaluated only on simulated FD001 data; Phase 8.5 showed non-monotonic early-life error; conformal intervals are not guaranteed real-world safety bounds.",
            "CLOSED_WITH_QUALIFICATIONS — Track A execution integrity certified (0.000000 discrepancy); Track B monotonicity hypothesis CRIT-8.5.1/RQ5-H5 failed; CRIT-8.5.2 late-life MedAE 2.01c passed.",
            "Protocol design under review; execution remains UNAUTHORIZED. Dashboard strictly enforces the Phase 8.6 execution embargo.",
            "Not started.",
            "Dashboard never accesses ground-truth RUL_FD001.txt labels or sealed Phase 8.5 test predictions during live inference or PDF compilation.",
        ],
    }
    st.table(pd.DataFrame(spec_data))

    st.markdown("#### ⚖️ Research Diagnostics vs. Operational Engineering Decisions")
    comparison_rows = [
        ["Inference Purpose", "Retrospective research demonstration & educational visualization", "Certified flight-line maintenance & airworthiness release"],
        ["Uncertainty Bounds", "Split-conformal empirical coverage under FD001 exchangeability", "Certified structural/reliability safety margins & OEM tolerances"],
        ["Health Categories", "Illustrative demonstration bands (Critical / Warning / Caution / Nominal)", "Regulatory MMEL / dispatch / teardown inspection directives"],
        ["Sensor Mapping", "Published C-MAPSS simulation station descriptors (no causal diagnosis)", "Verified physical instrumentation & borescope/teardown findings"],
    ]
    st.dataframe(
        pd.DataFrame(
            comparison_rows,
            columns=["Dimension", "VANGUARD Research Prototype (This Application)", "Operational Aviation Maintenance Engineering"],
        ),
        hide_index=True,
        use_container_width=True,
    )

    # Mandatory Research Governance Notice
    render_epistemic_disclaimer()
