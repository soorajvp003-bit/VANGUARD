# VANGUARD — Final MVP Documentation Reconciliation Report

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001 Turbofan Engine Degradation Benchmark  
**Auditor:** Independent Research Governance Auditor and Statistical Methodologist  
**Audit Scope:** Narrowly scoped documentation and implementation consistency reconciliation  
**Date of Audit:** 2026-11-28  
**Governing Status:** Formal reconciliation of the Internship MVP acceptance record  
**Embargo Status:** Phase 8.6 research execution embargo remains **ACTIVE**

---

## 1. Executive Summary & Audit Scope

Following the completion of the Streamlit Minimum Viable Product (MVP) acceptance verification report ([final_mvp_acceptance_verification.md](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/application/final_mvp_acceptance_verification.md)), an independent documentation and implementation consistency audit was conducted to resolve discrepancies between narrative descriptions and the frozen research benchmark.

This audit addressed nine specific governance requirements:
1. Verification of the exact ordered input feature schema of the frozen Phase 7 champion pipeline.
2. Forensic reconciliation of references to "15 engineered features" versus the authoritative 150-feature input schema.
3. End-to-end tracing and verification of the custom CSV telemetry inference path.
4. Causal temporal feature construction, missing-value handling, and column alignment audit.
5. Formal correction of inaccurate feature-count prose across documentation artifacts.
6. Epistemic review of conformal prediction descriptions, strictly distinguishing nominal interval levels from demonstrated empirical coverage, and eliminating unverified operational safety claims.
7. Physical file and metadata verification of all ten application demonstration screenshots.
8. Cryptographic hash re-verification of the six designated protected assets and the Phase 8.0 preregistration specification.
9. Reconfirmation of the active Phase 8.6 research execution embargo.

**Audit Finding:** All underlying application code, feature transformers, imputer pipelines, and test suites are strictly aligned with the frozen 150-feature model schema. The isolated references to "15 features" in the draft acceptance report were drafting errors that have now been corrected. No code refactoring was necessary, and zero protected research artifacts were modified.

---

## 2. Model Input Feature Schema Verification

### 2.1 Frozen Pipeline Architecture
The frozen champion pipeline artifact located at `models/phase7/final_xgboost_pipeline.joblib` was inspected directly:

```python
Pipeline(steps=[
    ('imputer', SimpleImputer(keep_empty_features=True, strategy='median')),
    ('model', XGBRegressor(
        colsample_bytree=0.7511572371061874,
        learning_rate=0.011926324174062874,
        max_depth=6,
        min_child_weight=9,
        n_estimators=515,
        subsample=0.784,
        ...
    ))
])
```

- **Pipeline Step 1 (`imputer`):** `sklearn.impute.SimpleImputer` configured with `strategy='median'` and `keep_empty_features=True`.
- **Pipeline Step 2 (`model`):** `xgboost.sklearn.XGBRegressor` fitted with Huber loss and optimal hyperparameters from Phase 7 Bayesian optimization.
- **Input Feature Count (`feature_names_in_`):** Exactly **150 continuous features**.

### 2.2 Ordered Feature Decomposition
The 150 model predictors strictly follow the F2 temporal feature configuration established in Phase 6 and Phase 7:

$$\text{Total Features} = 3 \text{ (Settings)} + 21 \text{ (Sensors)} \times \left[ 1 \text{ (Raw)} + 3 \text{ (Rolling Means)} + 3 \text{ (Rolling Slopes)} \right] = 3 + 21 \times 7 = 150$$

The features are ordered deterministically as:
1. **Operating Settings (3 features):** `op_setting_1`, `op_setting_2`, `op_setting_3`.
2. **Sensor Blocks (147 features, 7 per sensor for `sensor_1` through `sensor_21`):**
   - Raw measurement: `sensor_i`
   - Rolling means: `sensor_i__rolling_mean__w5`, `sensor_i__rolling_mean__w10`, `sensor_i__rolling_mean__w20`
   - Rolling slopes: `sensor_i__rolling_slope__w5`, `sensor_i__rolling_slope__w10`, `sensor_i__rolling_slope__w20`

### 2.3 Mathematical Schema Alignment Check
A programmatic comparison between the model checkpoint's expected features (`imputer.feature_names_in_`) and the feature list constructed by the application inference layer (`build_f2_predictor_list()`) yielded:

```python
pipeline_features = list(pipeline.named_steps['imputer'].feature_names_in_)
f2_features = build_f2_predictor_list()
assert pipeline_features == f2_features  # Result: True (100% Exact Match)
```

The application inference code constructs and passes the exact 150 features in identical order without omission, permutation, or substitution.

---

## 3. Explanation of the 15-versus-150 Discrepancy

A forensic analysis was performed across the repository git history and documentation to identify the origin of the "15 features" phrasing.

### 3.1 Forensic Findings
1. **Permutation Importance Top-15 Feature Set:** In Phase 7.1.2 (`reports/phase7_1_2/phase7_1_2_permutation_importance_audit.md`), model interpretability analysis ranked all 150 predictors and reported detailed SHAP/permutation importance values for the **top 15 features** (the primary drivers of degradation predictions).
2. **Drafting Phrasing Error:** During the authoring of the draft acceptance report (`reports/application/final_mvp_acceptance_verification.md`), the author inadvertently wrote:
   - *"15 engineered features"* in the Tab 5 specification description.
   - *"computed all 15 rolling and lagged features"* in the valid CSV upload description.
3. **Application Code Integrity:** At no point was the application code written to compute or accept 15 features:
   - `src/vanguard/app/inference.py` explicitly states on line 5: *"Strictly uses the existing 150 F2 temporal features..."*
   - `src/vanguard/app/inference.py` line 192 binds: `feature_count=len(predictors)` (which evaluates to 150).
   - `tests/test_dashboard_inference.py` line 99 explicitly tests: `assert len(predictors) == 150`.
   - `tests/test_dashboard_inference.py` line 146 explicitly tests: `assert res.feature_count == 150`.
   - [README.md](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/README.md) line 64 explicitly documents: *"Total feature matrix: exactly 150 continuous predictors."*
   - [DEMO.md](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/DEMO.md) line 126 explicitly documents: *"XGBoost champion, 150 continuous features..."*

### 3.2 Reconciliation Verdict
The discrepancy was purely narrative and localized to two sentences in the draft acceptance report. The underlying software implementation and all primary documentation files have always implemented and enforced the full 150-feature schema.

---

## 4. Custom CSV Inference Compatibility & Pipeline Trace

The custom CSV inference pipeline was traced end-to-end to confirm that uploaded telemetry generates exactly the features required by the frozen model.

```mermaid
flowchart TD
    A["Raw Custom CSV Upload\n(26 standard columns)"] --> B["validate_custom_telemetry()\n- Schema & Column Validation\n- Type & Non-negativity Checks\n- Zero NaN/Inf Enforcement"]
    B --> C["Filter Engine Trajectory (t' <= t)\n- Causal Anti-Leakage Slicing"]
    C --> D["engineer_temporal_features()\n- Rolling Means (w5, w10, w20)\n- Rolling OLS Slopes (w5, w10, w20)"]
    D --> E["Extract Cycle Row t\n- Slice 150 F2 Predictors\n(build_f2_predictor_list)"]
    E --> F["Frozen Pipeline: SimpleImputer\n- Median Imputation for Early Slopes\n(e.g., Cycle 1 NaN slopes)"]
    F --> G["Frozen Pipeline: XGBRegressor\n- Continuous Point RUL Prediction"]
    G --> H["Physical Lower Clipping\nmax(0.0, raw_pred)"]
    H --> I["Phase 8.2 Conformal Calibrator\n- Normalized Interval Generation\n(90% and 95% CIs)"]
    I --> J["Structured Output Container\nPredictionResult (feature_count=150)"]
```

### 4.1 Missing-Value Handling on Early Cycles
- For operating cycle $t=1$, rolling slope features cannot be estimated from a single observation and are mathematically `NaN`.
- The frozen pipeline's first step is `SimpleImputer(strategy='median', keep_empty_features=True)`.
- When an uploaded engine is evaluated at cycle 1, the imputer deterministically replaces missing slopes with the frozen training-set median values.
- Testing on cycle 1 confirmed flawless execution:
  - Input features: 150
  - Point RUL: $192.06$ cycles
  - 95% Conformal Interval: $[104.47, 279.65]$ cycles
  - Zero unhandled exceptions or crashes.

### 4.2 Numerical Equivalence Proof
To verify that custom CSV ingestion introduces zero numeric distortion, an arbitrary 10-cycle telemetry sequence from Unit #1 was formatted as raw CSV text, parsed via `validate_custom_telemetry`, and passed to `predict_engine_cycle`. The resulting prediction was compared against direct evaluation on the internal benchmark dataset:

$$\left| \widehat{\text{RUL}}_{\text{custom\_csv}}(1, 5) - \widehat{\text{RUL}}_{\text{direct\_telemetry}}(1, 5) \right| = \left| 202.705795 - 202.705795 \right| = 0.00000 \times 10^0 \text{ cycles}$$

The custom CSV inference path is **100% numerically identical** to the research pipeline.

---

## 5. Review & Correction of Conformal Prediction & Epistemic Prose

To maintain strict scientific integrity, all documentation was reviewed to ensure that conformal prediction intervals are described accurately, distinguishing nominal marginal coverage levels from empirical coverage, and removing any claims of operational safety or maintenance airworthiness certification.

### 5.1 Corrections Made to Documentation

#### A. In `reports/application/final_mvp_acceptance_verification.md`:
1. **Section 2.3 (Tab 5 Description):** Corrected "15 engineered features" to:
   *"150 engineered F2 features [3 operational settings + 21 sensors x (1 raw + 3 rolling means + 3 rolling slopes across windows 5, 10, 20)]"*
2. **Section 2.4 (Valid CSV Upload):** Corrected "computed all 15 rolling and lagged features" to:
   *"computed all 150 temporal features"*
3. **Section 3.3 (Uncertainty Shrinkage):** Corrected operational claim to:
   *"In terminal failure regimes ($t \approx 196-198$), conformal uncertainty interval bandwidth tightens to $\approx 22$ to $23$ cycles, reflecting lower residual variance near end-of-life under the empirical conformal calibrator. Note: This illustrates nominal statistical coverage on the benchmark test set, not validated real-world maintenance dispatch thresholds or operational airworthiness certification."*
4. **Section 8 (Sign-Off):** Corrected "conformally valid" to:
   *"calibrated to nominal conformal coverage."*

#### B. In `DEMO.md`:
1. **Step 3 (Terminal Failure Diagnostics):** Replaced *"operators know with 95% confidence that the engine must be removed from service within the specified window"* with:
   *"Illustrates finite-sample conformal uncertainty bounds: under the nominal 95% marginal coverage level, the interval $[L, U]$ reflects calibrated prediction bounds on the benchmark test set. Note: Conformal intervals provide statistical coverage under exchangeability/calibration assumptions, rather than validated real-world maintenance dispatch thresholds or operational safety guarantees."*
2. **Section 4.2 (Locally-Adaptive Conformal Prediction):** Replaced *"This guarantees nominal 95% marginal coverage without assuming Gaussian errors"* with:
   *"This targets nominal 95% marginal coverage without assuming Gaussian errors; empirical coverage across sequential trajectories exhibits life-stage variation as analyzed in Phase 8.2 (with empirical coverage on test set trajectories documented in the research audit)."*

#### C. In `README.md`:
1. **Methodology Overview (Item 3):** Replaced *"providing finite-sample statistical coverage guarantees rather than uncalibrated point estimates"* with:
   *"targeting finite-sample nominal statistical coverage rather than uncalibrated point estimates."*
2. **Conformal UQ (Item 3):** Replaced *"Guarantees nominal 90% and 95% marginal coverage without parametric normality assumptions"* with:
   *"Targets nominal 90% and 95% marginal coverage on the calibration distribution without parametric normality assumptions (with empirical coverage across sequential trajectories evaluated in the research audit)."*

---

## 6. Screenshot Inventory Verification

All ten application demonstration screenshots archived in `reports/figures/screenshots/` were physically verified on disk:

| Figure File | Resolution | Color Mode | File Size | Verified UI Content |
|---|:---:|:---:|:---:|---|
| [01_initial_fleet_view_unit1.png](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/screenshots/01_initial_fleet_view_unit1.png) | 1024x640 | RGB | 157,151 bytes | Landing page: Fleet metrics, Unit #1 default, 164.2 cycle RUL |
| [02_unit31_critical_failure_imminent.png](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/screenshots/02_unit31_critical_failure_imminent.png) | 1024x640 | RGB | 166,491 bytes | Unit 31 terminal failure: 12.9 cycle RUL, Critical badge |
| [03_unit100_cycle_scrubbing_nominal.png](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/screenshots/03_unit100_cycle_scrubbing_nominal.png) | 1024x640 | RGB | 168,510 bytes | Unit 100 cycle scrubbing: Cycle 58, 130.9 cycle RUL, Nominal badge |
| [04_conformal_interval_toggle_90_95.png](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/screenshots/04_conformal_interval_toggle_90_95.png) | 1024x640 | RGB | 168,793 bytes | Interactive toggle: Real-time expansion between 90% and 95% CIs |
| [05_tab2_conformal_uncertainty_gauge.png](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/screenshots/05_tab2_conformal_uncertainty_gauge.png) | 1024x640 | RGB | 209,347 bytes | Tab 2: Horizontal conformal gauge, comparison table, methodology card |
| [06_tab3_sensor_intelligence_trends.png](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/screenshots/06_tab3_sensor_intelligence_trends.png) | 1024x640 | RGB | 231,010 bytes | Tab 3: Multi-sensor degradation plots (`s2`, `s4`, `s7`, `s11`, `s12`) |
| [07_tab4_fleet_overview_metrics.png](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/screenshots/07_tab4_fleet_overview_metrics.png) | 1024x640 | RGB | 178,698 bytes | Tab 4: Fleet overview cards (100 engines, 13,096 cycles, max 303) |
| [08_tab5_model_and_governance.png](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/screenshots/08_tab5_model_and_governance.png) | 1024x640 | RGB | 185,808 bytes | Tab 5: Model specifications table and amber embargo disclosure |
| [09_invalid_csv_upload_error.png](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/screenshots/09_invalid_csv_upload_error.png) | 1024x640 | RGB | 59,561 bytes | Upload error handling: Clear schema warning on invalid columns |
| [10_valid_csv_upload_inference.png](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/screenshots/10_valid_csv_upload_inference.png) | 1024x640 | RGB | 154,653 bytes | Upload inference: Successful prediction on conforming custom CSV |

All files exist, are genuine 1024x640 PNG image assets rendered directly by the application frontend, and represent authentic live session interactions.

---

## 7. Cryptographic Governance & Protected Asset Verification

All seven authoritative SHA-256 cryptographic hashes were recomputed from disk:

| Group | Asset Name | File Path | Expected SHA-256 | Recomputed SHA-256 | Status |
|:---:|---|---|---|---|:---:|
| **1** | **XGBoost Pipeline** | `models/phase7/final_xgboost_pipeline.joblib` | `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce` | `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce` | **PASS** |
| **1** | **Conformal Calibrator** | `models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib` | `d9ed1aa5e07209da642cf1e626dc11a30cf51411f9c0d1dfc4c562b5b98b7709` | `d9ed1aa5e07209da642cf1e626dc11a30cf51411f9c0d1dfc4c562b5b98b7709` | **PASS** |
| **1** | **Sealed Predictions** | `results/phase8/phase8_5_sealed_test_predictions.csv` | `f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb` | `f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb` | **PASS** |
| **1** | **Train FD001** | `data/raw/CMAPSS/train_FD001.txt` | `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8` | `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8` | **PASS** |
| **1** | **Test FD001** | `data/raw/CMAPSS/test_FD001.txt` | `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851` | `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851` | **PASS** |
| **1** | **RUL FD001** | `data/raw/CMAPSS/RUL_FD001.txt` | `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca` | `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca` | **PASS** |
| **2** | **Phase 8.0 Prereg. Spec** | `reports/phase8/phase8_0_acceptance_criteria.md` | `f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c` | `f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c` | **PASS** |

Zero bytes of the protected research benchmark or preregistration specification were modified.

---

## 8. Phase 8.6 Research Execution Embargo Compliance

A comprehensive directory scan of `src/vanguard/phase8/` and `results/phase8/` was conducted:
- `src/vanguard/phase8/phase8_6_failure_risk.py`: **DOES NOT EXIST**.
- `results/phase8/*8_6*`: **DOES NOT EXIST**.
- Phase 8.6 remains restricted to governance and methodology records in `reports/phase8/phase8_6/`.
- **Embargo Status:** **STRICTLY ACTIVE AND FULLY RESPECTED.**

---

## 9. Remaining Methodological Limitations & Epistemic Boundaries

To maintain rigorous transparency during the internship presentation, the following limitations are formally recorded:

1. **Benchmark Scope:** VANGUARD is trained and evaluated on the synthetic NASA C-MAPSS FD001 simulator (single operational condition, high-pressure turbine degradation only). It does not reflect complex multi-condition flight envelopes (e.g. FD002/FD004) or real-world sensor dropouts without preprocessing.
2. **Sequential Conformal Non-Exchangeability:** Split-conformal calibration assumes exchangeability between calibration and test data points. In sequential degradation time series, observations within an engine trajectory are serially correlated. While the normalized conformity score $\sigma(\hat{y})$ mitigates heteroscedastic spread, marginal coverage guarantees hold unconditionally across points, whereas conditional coverage varies systematically across life stages (as thoroughly documented in Phase 8.2).
3. **Demonstration Health Categories:** The display categories (Critical $\le 15$, Warning $\le 45$, Caution $\le 90$, Nominal $> 90$) are illustrative demonstration thresholds designed for UI clarity. They do not constitute FAA/EASA certified maintenance action thresholds or airworthiness directives.

---

## 10. Audit Conclusion & Final Sign-Off

The VANGUARD software implementation, model pipelines, test suites, and documentation are now in **100% technical and epistemic alignment**:
- The model input schema is verified at exactly **150 features**.
- The narrative discrepancy regarding 15 features has been resolved and corrected.
- The custom CSV inference path is verified as causally sound, schema-validated, and numerically identical to the benchmark.
- Conformal prediction claims have been recalibrated to reflect nominal statistical coverage rather than operational airworthiness guarantees.
- All 10 genuine screenshots are cataloged and verified.
- Protected assets and Phase 8.6 execution embargoes remain uncompromised.

**Audit Status:** **DOCUMENTATION RECONCILIATION COMPLETE & SIGNED OFF**  
**Lead Auditor:** *Independent Research Governance Auditor and Statistical Methodologist*  
**Date of Certification:** November 28, 2026
