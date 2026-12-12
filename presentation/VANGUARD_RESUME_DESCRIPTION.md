# VANGUARD — Resume Project Summary

**Recommended Positioning:** Data Science, Machine Learning, Predictive Analytics & Applied AI Systems

---

## Project Title & Concise Overview

**VANGUARD — Intelligent Predictive Maintenance & Early Failure Detection** *(Python, XGBoost, Conformal Prediction, Streamlit, Three.js, ReportLab)*  
End-to-end aero-propulsion Remaining Useful Life (RUL) prognostics platform built on NASA C-MAPSS FD001 telemetry, combining a frozen 150-feature XGBoost regressor, heteroscedastic Normalized Conformal uncertainty bounds, and a 6-page causal diagnostic web application with automated 5-page aerospace PDF dossier generation.

---

## Ready-to-Use ATS Resume Bullets

- **Engineered causal RUL prognostics pipeline** on NASA C-MAPSS FD001 (`20,631` training cycles across `100` engines; `100` official test engines) using `150` rolling, EWMA, and lag features over `14` validated informative sensor channels with a frozen `515`-tree XGBoost regressor (`RMSE = 29.09`, `MAE = 21.05`, `MedAE = 13.44` cycles overall; late-life `0–30` cycle `MAE = 2.34–8.13` cycles).
- **Implemented heteroscedastic Normalized Conformal uncertainty quantification** calibrated on `4,070` validation cycles, sharpening late-life (`RUL <= 50`) `95%` prediction interval width to `32.74` cycles (`92.0%` overall test coverage vs. `114.34`-cycle constant Split-Conformal width) while safeguarding against post-horizon data leakage (`cycle <= t`).
- **Built a 6-page production Streamlit diagnostics platform** featuring schema-validated CSV ingestion, procedural Three.js cutaway 3D turbofan telemetry visualization, causal sequential trajectory replay with milestone extraction, 4-tab degradation forensics (rolling volatility, first-difference velocity, correlation matrix, 2D phase-space, distributional drift), and multi-engine `%` lifecycle comparison.
- **Automated 5-page ReportLab engineering dossier export** embedding `300 DPI` telemetry, conformal gauge, causal trajectory, correlation analytics, and model governance disclosures, verified end-to-end across `51` dashboard upgrade/anti-leakage unit tests and live browser UI audits.
