"""Reusable UI components and cards for the VANGUARD Streamlit Dashboard.

Adheres to a clean, dark industrial analytics aesthetic suitable for
technical engineering demonstrations and research presentations.
"""

from __future__ import annotations

import streamlit as st


def render_header() -> None:
    """Render top application hero banner and title."""
    st.markdown(
        """
        <div style="background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); 
                    padding: 24px 28px; border-radius: 10px; margin-bottom: 24px;
                    border: 1px solid #334155; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                <div>
                    <h1 style="color: #38bdf8; margin: 0; font-size: 2.2rem; font-weight: 700; letter-spacing: -0.5px;">
                        VANGUARD
                    </h1>
                    <p style="color: #94a3b8; margin: 4px 0 0 0; font-size: 1.05rem;">
                        Intelligent Predictive Maintenance & Turbofan Health Intelligence
                    </p>
                </div>
                <div style="text-align: right; margin-top: 8px;">
                    <span style="background-color: #0369a1; color: #f0f9ff; padding: 4px 10px; 
                                 border-radius: 6px; font-size: 0.82rem; font-weight: 600; text-transform: uppercase;">
                        NASA C-MAPSS FD001
                    </span>
                    <span style="background-color: #334155; color: #cbd5e1; padding: 4px 10px; 
                                 border-radius: 6px; font-size: 0.82rem; font-weight: 600; margin-left: 6px;">
                        Phase 7 Champion XGBoost
                    </span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_rul_hero_card(
    predicted_rul: float,
    lower_bound: float,
    upper_bound: float,
    confidence_level: float,
    health_category: str,
    health_color: str,
    category_desc: str,
) -> None:
    """Render the central RUL estimate and health status badge."""
    conf_pct = int(confidence_level * 100)
    st.markdown(
        f"""
        <div style="background-color: #1e293b; border-radius: 10px; padding: 22px; 
                    border: 1px solid #334155; margin-bottom: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap;">
                <div>
                    <span style="color: #94a3b8; font-size: 0.88rem; text-transform: uppercase; font-weight: 600; letter-spacing: 0.5px;">
                        Estimated Remaining Useful Life (RUL)
                    </span>
                    <div style="display: flex; align-items: baseline; margin-top: 4px;">
                        <span style="font-size: 3.2rem; font-weight: 800; color: #f8fafc; line-height: 1;">
                            {predicted_rul:.1f}
                        </span>
                        <span style="font-size: 1.25rem; color: #94a3b8; margin-left: 8px; font-weight: 500;">
                            operating cycles
                        </span>
                    </div>
                </div>
                <div style="text-align: right; margin-top: 4px;">
                    <span style="background-color: {health_color}22; color: {health_color}; border: 1px solid {health_color}88;
                                 padding: 6px 14px; border-radius: 20px; font-size: 0.95rem; font-weight: 700; text-transform: uppercase;">
                        ● {health_category}
                    </span>
                    <p style="color: #94a3b8; font-size: 0.8rem; margin: 8px 0 0 0; max-width: 280px;">
                        {category_desc}
                    </p>
                </div>
            </div>
            <div style="margin-top: 18px; padding-top: 14px; border-top: 1px solid #334155; 
                        display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                <div>
                    <span style="color: #64748b; font-size: 0.82rem; font-weight: 600;">
                        CONFORMAL UNCERTAINTY ({conf_pct}% MARGINAL COVERAGE):
                    </span>
                    <span style="color: #38bdf8; font-size: 1.05rem; font-weight: 700; margin-left: 8px;">
                        [{lower_bound:.1f} — {upper_bound:.1f}] cycles
                    </span>
                    <span style="color: #94a3b8; font-size: 0.85rem; margin-left: 6px;">
                        (Interval width: {upper_bound - lower_bound:.1f} cycles)
                    </span>
                </div>
                <div style="color: #64748b; font-size: 0.78rem;">
                    Finite-sample distribution-free guarantee
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_epistemic_disclaimer() -> None:
    """Render mandatory research limitation, safety, and protocol status notice."""
    st.markdown(
        """
        <div style="background-color: #0f172a; border-left: 4px solid #f59e0b; padding: 14px 18px; 
                    border-radius: 4px; margin-top: 30px; margin-bottom: 20px; border: 1px solid #334155; border-left-width: 4px;">
            <div style="color: #f59e0b; font-weight: 700; font-size: 0.9rem; text-transform: uppercase; margin-bottom: 4px;">
                ⚠️ Research Governance & Operational Limitation Disclosure
            </div>
            <div style="color: #94a3b8; font-size: 0.84rem; line-height: 1.5;">
                <strong>Epistemic Status:</strong> VANGUARD is a retrospective academic machine-learning research demonstration 
                based on the NASA C-MAPSS FD001 simulated turbofan degradation benchmark. It is strictly not certified for flight-critical 
                avionics, operational maintenance dispatch, airworthiness compliance, or real-world aviation safety decisions.
                <br/>
                <strong>Protocol Notice:</strong> Phase 8.6 retrospective failure-risk evaluation remains under formal protocol review 
                and has not been executed. All display health categories and thresholds are illustrative visual presentations only.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_conformal_explanation_card() -> None:
    """Render scientific explanation of split and normalized conformal prediction."""
    st.markdown(
        """
        <div style="background-color: #1e293b; border-radius: 8px; padding: 16px 20px; 
                    border: 1px solid #334155; margin-bottom: 20px;">
            <h4 style="color: #f1f5f9; margin: 0 0 8px 0; font-size: 1rem;">
                About Conformal Uncertainty Quantification
            </h4>
            <p style="color: #94a3b8; font-size: 0.85rem; line-height: 1.5; margin: 0;">
                Unlike standard neural network or regression point estimates that provide false confidence, 
                VANGUARD applies <strong>distribution-free conformal prediction</strong>. 
                Calibrated on 4,070 independent operating cycles from 20 held-out validation engines, the conformal 
                bands guarantee that the true RUL falls within the reported interval with 90% or 95% marginal probability 
                under exchangeability, without parametric Gaussian error assumptions. The locally-adaptive normalized 
                conformal formulation dynamically widens intervals during early-life healthy operation where uncertainty 
                is naturally elevated, and tightens near end-of-life.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
