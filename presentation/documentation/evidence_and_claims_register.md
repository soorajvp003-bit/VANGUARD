# VANGUARD Evidence & Claims Register

This register enforces scientific honesty by strictly separating verified software facts, validated historical ML metrics, known limitations, future roadmap items, and embargoed research scope. Every metric in the PowerPoint deck, audit docs, and resume bullets traces directly to an entry below.

---

## Category 1 — Implemented & Live-Verified Dashboard Capabilities
- **Entry Point & Stack:** Python 3, Streamlit `1.67.0`, Plotly, Three.js (embedded procedural HTML component), ReportLab `4.5.1`, Matplotlib `3.11.2`, Scikit-learn `1.9.1`, XGBoost `3.2.0`.
- **Pages:** 6 complete multipage views (`Fleet Overview`, `3D Turbofan Visualizer`, `Historical Playback`, `Deep Sensor Analytics`, `Multi-Engine Comparison`, `Report & Governance`) wired via `src/vanguard/app/router.py` and shared `state.py`.
- **Automated Test Suite Baseline:** `tests/test_dashboard_upgrade.py` (`51` dashboard upgrade & causal isolation tests) and full repository pytest suite (`192` total collected tests — re-verified in Stage 9).
- **Custom Data Ingestion:** Live schema-validated CSV uploader tested cleanly with invalid rejection and valid `1 engine, 196 cycles` ingestion.
- **Diagnostic Dossier Export:** Live 5-page ReportLab PDF (`901,766` bytes observed on Unit 31, Cycle 125) combining KPIs, Matplotlib `300 DPI` plots, and model governance disclosures.

## Category 2 — Implemented with Minor UI Quirks (Honest Disclosure)
- **Cross-Page Cycle Display Lag:**
  1. Entering Page 3 (`Historical Playback`) from another page displaying `selected_cycle=125` initially rendered the `Scrub Trajectory Position` slider at default `31` while status text displayed `Operating Cycle: 125 of 196`; stepping/scrubbing synchronized both.
  2. Entering Page 4 (`Deep Sensor Analytics`) from Page 3 initially rendered `CAUSAL TELEMETRY HORIZON: CYCLE 31` while sidebar slider read `125`; nudging the sidebar slider synchronized both.
- **Mitigation:** Does not affect underlying causal calculations (`<= t`) and resolves immediately upon widget interaction. Recorded faithfully in `button_functionality_audit.md`.

## Category 3 — Earlier Validated Phase 3–8.5 Scientific Findings
- **Dataset:** NASA C-MAPSS FD001 (`100` training engines / `20,631` rows; `100` official test engines with truncated run-to-failure evaluation against sealed `RUL_FD001.txt`).
- **Sensor Audit (`results/phase7_1/sensor_mapping_reference.csv`):** `14` informative variable channels + `7` quasi-constant channels dropped during modeling (`21` total sensors mapped to verified physical C-MAPSS units).
- **Champion Pipeline Inspection (`models/phase7/final_xgboost_pipeline.joblib` & `model_configuration.json`):**
  - Preprocessing: `SimpleImputer(strategy='median', keep_empty_features=True)`.
  - Estimator: `XGBRegressor(n_estimators=515, max_depth=6, learning_rate=0.011926, subsample=0.70479, colsample_bytree=0.75116, min_child_weight=9, reg_alpha=2.81644, reg_lambda=4.46875, tree_method='approx', random_state=42)`, `n_features_in_=150`.
  - **Documentation Discrepancy Found & Corrected:** `README.md` cites an older draft `n_estimators=1120`; direct inspection of both `final_xgboost_pipeline.joblib` and `models/phase7/model_configuration.json` confirms the actual deployed pipeline has **`n_estimators=515`**. All presentation slides and docs report `515`.
- **Official FD001 Test Metrics (`N=100`, `results/phase7/test_metrics.csv` & `verified_test_metrics.csv`):**
  - `RMSE = 29.091` cycles | `MAE = 21.054` cycles | `MedAE = 13.438` cycles | `R² = 0.5099`
  - `NASA Asymmetric Score = 13,164.90` (`13,165.03` in secondary formatting)
  - Mean Prediction Error (`y_pred - y_true`) = `+15.80` cycles (overestimation bias in long-RUL healthy regimes)
  - Tolerance accuracy: `42.0%` within `±10` cycles | `59.0%` within `±20` cycles | `70.0%` within `±30` cycles (`min |e| = 0.071`, `max |e| = 84.01`)
- **Uncertainty Calibration (`results/phase8/phase8_2_conformal_summary.csv` & `.joblib`):**
  - Validation calibration set: `4,070` cycles (`20` held-out engines, `val_rmse = 30.311`).
  - Split-Conformal (`cal_scores_raw_` quantiles `52.64` / `63.43`): `91.0%` empirical @ `90%` nominal (mean width `96.65`); `96.0%` @ `95%` nominal (mean width `114.34`).
  - **Normalized Conformal (Deployed in Dashboard):** $\sigma(\hat{y}) = \max(5.0, 0.19107 \cdot \hat{y} + 1.2648)$, `q_0.90 = 1.92836`, `q_0.95 = 2.30737`. Achieves `86.0%` empirical coverage @ `90%` nominal (mean width `72.86`; late-life `<=50c` width `27.61`) and `92.0%` @ `95%` nominal (mean width `87.08`; late-life width `32.74`; early-life `>100c` width `129.55`).
- **Life-Stage Performance (`results/phase8/phase8_5_lifestage_metrics.csv`, `CLOSED_WITH_QUALIFICATIONS`):**
  - `S1 (0–10c, n=7)`: `MAE 2.34`, `MedAE 2.01`, `95% Cov 100.0%`, `W95 20.04`
  - `S2 (11–30c, n=18)`: `MAE 8.13`, `MedAE 5.45`, `95% Cov 94.44%`, `W95 31.52`
  - `S3 (31–50c, n=8)`: `MAE 8.09`, `MedAE 4.66`, `95% Cov 87.50%`, `W95 46.60`
  - `S4 (51–100c, n=34)`: `MAE 29.66`, `MedAE 29.57`, `95% Cov 85.29%`, `W95 98.59`
  - `S5 (>100c, n=33)`: `MAE 26.35`, `MedAE 18.89`, `95% Cov 96.97%`, `W95 129.55`
- **Absence of Classification Models:** Zero classification models or confusion matrices exist in VANGUARD. `classify_health_category()` uses illustrative threshold cutoffs on continuous RUL predictions for UI visualization only.
- **3D Thermal Visualization:** Procedural Three.js cutaway mesh + telemetry color mapping is illustrative visual decision support, not computational fluid dynamics (CFD) or finite-element thermal modeling.

## Category 4 — Explicitly Scoped Future Work
- Multi-operating-condition & multi-fault extension to C-MAPSS `FD002`–`FD004`.
- Direct database / streaming Kafka/MQTT telemetry ingestion adapters beyond batch CSV upload.
- Sequence/deep temporal architectures (LSTM / Transformer / TCN hybrids) benchmarked fairly under identical causal protocol.
- Synchronizing cross-page Streamlit widget key bindings on Page 3 & Page 4 initial transitions.

## Category 5 — Embargoed Research Scope (Phase 8.6 — DO NOT EXECUTE)
- **Strict Execution Embargo Active:** Phase 8.6 model retraining, hyperparameter re-tuning, conformal recalibration (`FD001` test set remains frozen/sealed), or modification of the **six protected research assets plus the separately frozen Phase 8.0 specification** are strictly prohibited in this phase.
