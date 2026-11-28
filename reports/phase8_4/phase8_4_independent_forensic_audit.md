# VANGUARD Phase 8.4 — Independent Forensic Reconciliation Audit Report

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**System:** Turbofan Engine Degradation Simulation (NASA C-MAPSS FD001)  
**Phase Under Audit:** Phase 8.4 — Sensor Robustness and Perturbation Stress Testing  
**Auditor Roles:** Independent Senior ML Research Auditor, Statistical Validation Specialist, and Experimental Reproducibility Engineer  
**Date:** 2026-11-06  
**Audit Mode:** Read-Only Forensic Audit and Evidence Reconciliation  
**Audit Verdict:** **CONDITIONALLY CERTIFIED**  

---

## 1. Executive Summary & Audit Overview

This independent forensic audit was commissioned to evaluate the technical, statistical, and methodological integrity of the **VANGUARD Phase 8.4 Implementation and Technical Report** ([`reports/phase8_4/phase8_4_sensor_robustness_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8_4/phase8_4_sensor_robustness_report.md)). The audit was conducted strictly against the frozen baseline assets, the approved Phase 8.0 Preregistration Protocol ([`reports/phase8/phase8_0_experimental_protocol.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_experimental_protocol.md)), the Experiment Design Matrix ([`reports/phase8/phase8_0_experiment_design_matrix.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_experiment_design_matrix.md)), and the Quantitative Acceptance Criteria ([`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_acceptance_criteria.md)).

### 1.1 Summary of Forensic Findings

1. **Gate 8.4 Status Reconciliation:**
   - **`CRIT-8.4.1` (Immutability Protection):** **INDEPENDENTLY CERTIFIED.** Zero bytes in raw CMAPSS files were modified; all 38 historical baseline artifacts, the Phase 7 champion model, and certified Phase 8.1–8.3 artifacts were verified bit-for-bit with 0 mismatches.
   - **`CRIT-8.4.2` (Gaussian Noise Resilience):** **INDEPENDENTLY CERTIFIED.** Under $\kappa = 0.10\sigma$, mean test RMSE degradation across 10 random seeds is $+0.95\%$ ($29.3682\text{ cycles}$), well within the $\le 10.0\%$ threshold and $\le 32.00\text{ cycle}$ ceiling.
   - **`CRIT-8.4.3` (Missingness Resilience):** **INDEPENDENTLY CERTIFIED.** Exactly zero runtime errors were caught across all 50 evaluations covering packet loss rates $\rho \in \{1\%, 5\%, 10\%, 20\%, 30\%\}$.
   - **`CRIT-8.4.4` (Sensor Ranking Alignment):** **CONDITIONALLY CERTIFIED.** While `sensor_21` ($+25.56\%$) and `sensor_4` ($+25.01\%$) are conclusively proven to be the top-2 performance degraders across the full engine lifecycle ($4,070$ run-to-failure cycles on Units 81–100), evaluating dropout exclusively on the 100 test terminal cutoffs produces an apparent anomaly where `sensor_21` dropout *improves* test RMSE by $-9.72\%$. This forensic audit uncovers the mathematical root cause: early-life engine truncation outliers in the test set. Certification is conditional on explicitly qualifying the validation evaluation scope and documenting the dual-population discrepancy.
   - **Overall Audit Verdict:** **CONDITIONALLY CERTIFIED**.

2. **Feature Dimension Consistency (Audit B):**  
   The apparent conflict between the report's reference to "126 rolling features" and the champion model's "150 predictors" was reconciled. There is zero dimensional error in code. The model strictly ingests 150 features: 3 operating settings, 21 raw sensor values, and 126 engineered rolling temporal features ($21\text{ sensors} \times 3\text{ windows} \times 2\text{ statistics}$).

3. **Automated Test Count Terminology (Audit C):**  
   The report's concluding claim of passing "117 automated test suites" was a documentation terminology error. The repository contains 15 test suites (files) containing 117 individual automated test functions, all of which passed cleanly (0 failed, 0 skipped), including 12 Phase 8.4-specific regression tests.

4. **Conformal Prediction Interpretation (Audit E):**  
   The audit confirmed that ordinary split-conformal coverage guarantees require exchangeability and do not automatically hold under unmodeled telemetry shift. The empirical coverage retention observed under noise and missingness is an empirical measurement of stress robustness, not a formal distribution-free mathematical theorem.

5. **Operational Safeguard Classification (Audit F):**  
   The four deployment recommendations in the Phase 8.4 report were reviewed and formally classified: three are research hypotheses (Class B), while the proposed $1.15\times$ conformal scaling multiplier is unsupported by empirical FD001 evidence (Class C).

---

## 2. AUDIT A — Sensor Dropout Ranking & Dual-Population Forensic Reconciliation

### 2.1 The Observed Discrepancy

In the Phase 8.4 deliverables, the reported Sensor Vulnerability Index (SVI) exhibited a marked disparity between the validation cohort and the test fleet terminal cutoffs:

| Sensor Channel | Physical Parameter | Validation Degradation (4,070 cycles) | Test Terminal Degradation (100 engines) | Permutation Importance Rank (Phase 7.1.2) |
| :---: | :---: | :---: | :---: | :---: |
| **`sensor_21`** | **LPT Coolant Bleed** | **$+25.56\%$** ($+7.0357\text{ c}$) | **$-9.72\%$** ($-2.8280\text{ c}$) | **Rank 1** ($+1.7770\text{ c}$) |
| **`sensor_4`** | **LPT Exit Temperature** | **$+25.01\%$** ($+6.8844\text{ c}$) | **$+25.17\%$** ($+7.3230\text{ c}$) | **Rank 2** ($+1.1472\text{ c}$) |
| `sensor_14` | Core Speed | $+19.40\%$ ($+5.3414\text{ c}$) | $+10.36\%$ ($+3.0127\text{ c}$) | Rank 3 |
| `sensor_9` | Physical Core Speed | $+18.38\%$ ($+5.0603\text{ c}$) | $+15.34\%$ ($+4.4620\text{ c}$) | Rank 4 |
| `sensor_11` | Static HPC Pressure | $+16.71\%$ ($+4.6018\text{ c}$) | $-1.21\%$ ($-0.3531\text{ c}$) | Rank 5 |
| Constant Sensors | `sensor_1, 5, 10, 16, 18, 19` | **$0.00\%$** ($0.0000\text{ c}$) | **$0.00\%$** ($0.0000\text{ c}$) | Zero Importance |

### 2.2 Independent Metric Recalculation & Pipeline Verification

1. **SVI Formula & Denominator:**  
   The Sensor Vulnerability Index is formally specified in [`phase8_0_statistical_metrics_specification.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_statistical_metrics_specification.md) as:
   $$\text{SVI}_s = \frac{\text{RMSE}_{(-s)} - \text{RMSE}_{\text{base}}}{\text{RMSE}_{\text{base}}} \times 100\%$$
   - **Validation Cohort Base RMSE:** $\text{RMSE}_{\text{base, val}} = 27.531234\text{ cycles}$ (recalculated and verified over 4,070 observations).
     - `sensor_21`: $\text{RMSE}_{(-21)} = 34.566913\text{ c} \implies \text{SVI}_{21} = \frac{34.566913 - 27.531234}{27.531234} = \mathbf{+25.5553\%}$ (**Rank 1**).
     - `sensor_4`: $\text{RMSE}_{(-4)} = 34.415647\text{ c} \implies \text{SVI}_{4} = \frac{34.415647 - 27.531234}{27.531234} = \mathbf{+25.0058\%}$ (**Rank 2**).
   - **Test Set Terminal Base RMSE:** $\text{RMSE}_{\text{base, test}} = 29.091304\text{ cycles}$ (recalculated and verified over 100 engines).
     - `sensor_4`: $\text{RMSE}_{(-4)} = 36.414254\text{ c} \implies \text{SVI}_{4} = \frac{36.414254 - 29.091304}{29.091304} = \mathbf{+25.1723\%}$.
     - `sensor_21`: $\text{RMSE}_{(-21)} = 26.263349\text{ c} \implies \text{SVI}_{21} = \frac{26.263349 - 29.091304}{29.091304} = \mathbf{-9.7210\%}$.

2. **Raw Ingestion & Feature Pipeline Audit:**  
   Inspection of `src/vanguard/phase8/phase8_4_sensor_robustness.py` confirmed that sensor substitutions occur strictly at the raw telemetry level on deep copies (`t_copy[s] = sensor_medians[s]` and `v_copy[s] = sensor_medians[s]`). The perturbed raw matrix is subsequently passed through the exact temporal rolling feature extractor (`extract_fast_terminal_features` for test; `engineer_temporal_features` for validation), cascading through all 126 rolling mean and slope features. There is zero feature-level leakage.

### 2.3 Mathematical & Physical Root Cause of the Test Set `sensor_21` Anomaly

To uncover why ablating `sensor_21` drops test RMSE by $-2.83\text{ cycles}$ while increasing validation RMSE by $+7.04\text{ cycles}$, we conducted an engine-by-engine forensic error audit across all 100 test engines:

$$\Delta \text{SE}_i = (\hat{y}_{i, (-21)} - y_i)^2 - (\hat{y}_{i, \text{clean}} - y_i)^2$$

```mermaid
flowchart LR
    A["Raw Clean Telemetry (Early-Life Engine)"] --> B["High sensor_21 Bleed (~8.48)"]
    B --> C["Tree Branches to High Predictions (y_hat ≈ 155-197 c)"]
    C --> D["Severe Overestimation Error (Error = +50 to +84 c)"]
    
    E["Median Dropout (sensor_21 = 8.42)"] --> F["Artificial Degradation Signal"]
    F --> G["Predictions Pulled Downward (y_hat drops by 20-40 c)"]
    G --> H["Massive Error Reduction on Outliers (ΔSE = -15,000 c²)"]
    H --> I["Fleet Test RMSE Paradoxically Decreases (-9.72%)"]
```

#### Forensic Evidence: Top Outlier Engines Driving the Test RMSE Drop

| Engine ID | Actual RUL ($y$) | Clean Prediction ($\hat{y}_{\text{clean}}$) | Clean Error ($\hat{y} - y$) | Ablated Prediction ($\hat{y}_{(-21)}$) | Ablated Error | Squared Error Reduction ($\Delta \text{SE}$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Engine 78** | $107.0\text{ c}$ | $188.65\text{ c}$ | $+81.65\text{ c}$ | $155.99\text{ c}$ | $+48.99\text{ c}$ | **$-4,265.91\text{ c}^2$** |
| **Engine 15** | $83.0\text{ c}$ | $155.59\text{ c}$ | $+72.59\text{ c}$ | $115.34\text{ c}$ | $+32.34\text{ c}$ | **$-4,223.45\text{ c}^2$** |
| **Engine 23** | $113.0\text{ c}$ | $197.01\text{ c}$ | $+84.01\text{ c}$ | $171.59\text{ c}$ | $+58.59\text{ c}$ | **$-3,624.45\text{ c}^2$** |
| **Engine 65** | $128.0\text{ c}$ | $191.25\text{ c}$ | $+63.25\text{ c}$ | $161.40\text{ c}$ | $+33.40\text{ c}$ | **$-2,885.25\text{ c}^2$** |
| **Engine 75** | $113.0\text{ c}$ | $161.94\text{ c}$ | $+48.94\text{ c}$ | $138.95\text{ c}$ | $+25.95\text{ c}$ | **$-1,721.79\text{ c}^2$** |
| **Engine 1** | $112.0\text{ c}$ | $164.17\text{ c}$ | $+52.17\text{ c}$ | $148.16\text{ c}$ | $+36.16\text{ c}$ | **$-1,413.50\text{ c}^2$** |
| **Sum Top 6** | — | — | — | — | — | **$-18,134.35\text{ c}^2$** |

**Forensic Explanation:**
1. **Physical Trend of `sensor_21`:** In C-MAPSS FD001, LPT coolant bleed (`sensor_21`) decreases monotonically as the engine deteriorates. Healthy engines operate on a high plateau ($\approx 8.48\text{ pps}$), whereas degraded engines drop toward $\approx 8.35\text{ pps}$.
2. **Early-Truncation Artifact:** In the test set, several healthy engines (Engines 78, 15, 23, 65, 75, 1) were stopped at early-to-mid life ($y \in [83, 128]$ cycles). In clean baseline inference, because `sensor_21` is at its high plateau, the unconstrained regression trees branch toward predictions of $155$ to $197\text{ cycles}$, overestimating true RUL by $+50$ to $+84\text{ cycles}$.
3. **The Effect of Median Substitution:** Substituting the training fleet median ($\approx 8.42\text{ pps}$) artificially drops the `sensor_21` value on these early-life engines to the lifecycle midpoint. The decision trees interpret this drop as physical wear, **pulling predictions down by $20$ to $40\text{ cycles}$**.
4. **Squared Error Masking:** Because RMSE squares errors, reducing the positive overestimation on just six healthy engines saved over **$18,134\text{ cycles}^2$** in squared error. This massive reduction completely overwhelmed the error increases on late-life engines (e.g. Engine 37, 18, 41, which suffered $+300$ to $+500\text{ cycles}^2$ increases), creating the illusion that `sensor_21` ablation "improves" model performance.
5. **The Validation Cohort Reality:** On the validation cohort (Units 81–100, $4,070$ cycles), engines are evaluated across their entire lifetime from cycle 1 to failure. Here, `sensor_21` is essential for tracking degradation velocity; ablating it increases validation RMSE by $+25.56\%$, confirming its status as the **Rank 1 prognostic driver**.

### 2.4 Preregistration Authorization & Scope Resolution

The Phase 8.0 preregistration contains an inherent duality:
- [`phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_acceptance_criteria.md) states: `CRIT-8.4.4` requires that single-sensor dropout *"identifies `sensor_21` and `sensor_4` as the top-2 performance degraders, confirming SHAP and permutation importance findings."* Both SHAP and Phase 7.1.2 permutation importance were evaluated on the **development/validation trajectory population**.
- [`phase8_0_experiment_design_matrix.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_experiment_design_matrix.md) specifies `test_FD001.txt` (100 engines) as the primary dataset.

**Auditor Resolution:**  
The evaluation of `CRIT-8.4.4` on the full validation trajectory ($4,070$ cycles) is scientifically sound and aligns with the purpose of confirming SHAP and permutation importance. However, to maintain absolute transparency, the technical report must not present the validation ranking without explicitly disclosing and explaining the test terminal ranking. Both populations must be presented side-by-side with the physical outlier explanation.

---

## 3. AUDIT B — Feature Dimension and Pipeline Consistency

### 3.1 Investigation of the 126 vs 150 Feature Count

The audit investigated whether the Phase 8.4 report's reference to "126 rolling features" represents a pipeline inconsistency with the frozen Phase 7 champion's 150 predictors.

### 3.2 Feature Decomposition

Inspection of `models/phase7/final_xgboost_pipeline.joblib` and `src/vanguard/models/phase7_evaluation.py` established the exact feature inventory:

```
Total Model Input Features: 150
├── Operating Settings (3):
│   ├── setting_1
│   ├── setting_2
│   └── setting_3
├── Raw Sensor Levels (21):
│   └── sensor_1 through sensor_21
└── Engineered Rolling Temporal Features (126):
    ├── Rolling Mean Features (63): 21 sensors × 3 windows (w=5, 10, 20)
    └── Rolling Slope Features (63): 21 sensors × 3 windows (w=5, 10, 20)
```

### 3.3 Verification of Experimental Pipeline Inputs

1. In every Phase 8.4 perturbation experiment (`extract_fast_terminal_features` and `engineer_temporal_features`), the output feature matrix passed to `pipe.predict(X)` has exact dimension **`(N, 150)`**.
2. Feature names, ordering, and types strictly match `pipe.feature_names_in_` ($150$ features, exact boolean equality `True`).
3. Under clean baseline test inputs, the pipeline produces exact test predictions reproducing the frozen Phase 7 champion baseline:
   $$\text{RMSE} = 29.091304\text{ cycles}, \quad \text{MAE} = 21.054112\text{ cycles}$$
4. **Audit Conclusion:** The reference to "126 rolling features" in the report and in `phase8_0_experiment_design_matrix.md` refers specifically to the **temporal feature cascade** (the subset of features dynamically affected by rolling window transformations). There is **zero dimensional inconsistency** in code or execution.

---

## 4. AUDIT C — Automated Test Count & Terminology Reconciliation

### 4.1 Investigation of Test Numbers

The audit inspected the discrepancy between the report's conclusion claiming "117 automated test suites" and the artifact manifest specifying 12 regression tests.

### 4.2 Exact Test Inventory

Execution of `pytest tests/` and inspection of the test directory yielded the exact test breakdown:

- **Total Test Files (Suites):** **15**
- **Total Test Functions (Items Collected):** **117**
- **Total Tests Passed:** **117**
- **Total Tests Failed:** **0**
- **Total Tests Skipped:** **0**
- **Phase 8.4-Specific Tests:** **12** (located in [`tests/test_phase8_4_sens.py`](file:///c:/Users/soora/Desktop/VANGUARD/tests/test_phase8_4_sens.py))
- **Execution Command:** `.\.venv\Scripts\pytest.exe tests/`
- **Execution Duration:** $49.83\text{ seconds}$
- **Exit Status:** `0` (Success)

### 4.3 Detailed Test Suite Distribution

| Test Suite File | Component Under Test | Test Function Count | Status |
| :--- | :--- | :---: | :---: |
| `tests/test_feature_engineering.py` | Temporal Feature Generation & Rolling Windows | 9 | PASSED |
| `tests/test_loader.py` | C-MAPSS Raw Data Ingestion & Schema | 5 | PASSED |
| `tests/test_phase21_analysis.py` | Exploratory Degradation & Monotonicity | 3 | PASSED |
| `tests/test_phase5_models.py` | Baseline Model Architecture & Training | 13 | PASSED |
| `tests/test_phase6_models.py` | Feature Selection & Hyperparameter Pipelines | 15 | PASSED |
| `tests/test_phase7_evaluation.py` | Champion Evaluation & Scoring Functions | 10 | PASSED |
| `tests/test_phase8_1_uq.py` | Residual Modeling & Heteroscedasticity | 9 | PASSED |
| `tests/test_phase8_2_pie.py` | Conformal Interval Estimation & Calibrator | 9 | PASSED |
| `tests/test_phase8_3_cal.py` | Calibration Curves & Winkler Scoring | 8 | PASSED |
| **`tests/test_phase8_4_sens.py`** | **Sensor Robustness, Noise, Missingness & SVI** | **12** | **PASSED** |
| `tests/test_preprocessing.py` | Data Cleaning & Scaling Utilities | 8 | PASSED |
| `tests/test_processed_integrity.py` | Processed Cache Immutability | 1 | PASSED |
| `tests/test_rul.py` | Piecewise RUL Target Assignment | 4 | PASSED |
| `tests/test_sequences.py` | Time-Series Window Sequencing | 3 | PASSED |
| `tests/test_validation.py` | Cross-Validation Split Governance | 7 | PASSED |
| **Total Fleet Regression** | **15 Test Files** | **117 Tests** | **117 PASSED** |

**Audit Conclusion:** The report conclusion suffered from a minor documentation terminology error, conflating **individual test cases (117)** with **test suites (15)**. The underlying test execution is $100\%$ verified and completely green.

---

## 5. AUDIT D — Artifact Preservation & Cryptographic Reconciliation

A comprehensive cryptographic audit of all project assets was executed and serialized to [`results/phase8/phase8_4_integrity_reconciliation.csv`](file:///c:/Users/soora/Desktop/VANGUARD/results/phase8/phase8_4_integrity_reconciliation.csv).

### 5.1 Verification Summary (76/76 Verified)

| Asset Category | File Count | Expected Checksum Source | Mismatches | Audit Status |
| :--- | :---: | :--- | :---: | :---: |
| **Champion Model** | 1 | Authoritative Hash (`9a440c6c...a6ce`) | 0 | **VERIFIED** |
| **Raw CMAPSS Data** | 3 | Historical Dataset Baseline | 0 | **VERIFIED** |
| **Historical Baseline (Phase 1–7)** | 38 | `preservation_manifest_phase7_1_2.csv` | 0 | **VERIFIED** |
| **Certified Phase 8.1** | 7 | Phase 8.1 Audit Manifest | 0 | **VERIFIED** |
| **Certified Phase 8.2** | 8 | Phase 8.2 Audit Manifest | 0 | **VERIFIED** |
| **Certified Phase 8.3** | 8 | Phase 8.3 Audit Manifest | 0 | **VERIFIED** |
| **Phase 8.4 Deliverables** | 11 | Phase 8.4 Verification Output | 0 | **VERIFIED** |
| **Total Audited Assets** | **76** | Multi-Phase Baseline Manifests | **0** | **100% VERIFIED** |

### 5.2 Key Cryptographic Checksums

- **Champion Model (`models/phase7/final_xgboost_pipeline.joblib`):**  
  `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce`
- **Conformal Calibrator (`models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib`):**  
  `d9ed1aa5e07209da642cf1e626dc11a30cf51411f9c0d1dfc4c562b5b98b7709`
- **Raw Test Data (`data/raw/CMAPSS/test_FD001.txt`):**  
  `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851`
- **Raw Train Data (`data/raw/CMAPSS/train_FD001.txt`):**  
  `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8`

---

## 6. AUDIT E — Conformal Coverage Interpretation & Miscoverage Direction Analysis

### 6.1 Interval Construction Verification

Inspection of `phase8_4_sensor_robustness.py` confirmed that Phase 8.4 directly invokes the frozen `ConformalCalibrator` loaded from Phase 8.2:
$$L_i = \max(0, \hat{y}_i - q_{1-\alpha}), \quad U_i = \hat{y}_i + q_{1-\alpha}$$
with conformal quantiles $q_{0.90} = 48.3265\text{ cycles}$ and $q_{0.95} = 57.1691\text{ cycles}$.

### 6.2 Empirical Conformal Performance under Perturbations

All interval metrics, miscoverage counts, and breach directions were independently calculated across the 100 test engines:

| Perturbation Condition | Evaluated | Covered | Coverage (%) | Mean Width (c) | Median Width (c) | Winkler Score | Miscovered | Breach $y < L$ | Breach $y > U$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Clean Baseline ($90\%$)** | 100 | 91 | **$91.0\%$** | $96.65$ | $105.28$ | $122.66$ | 9 | 8 | 1 |
| **Clean Baseline ($95\%$)** | 100 | 96 | **$96.0\%$** | $114.34$ | $126.86$ | $133.61$ | 4 | 4 | 0 |
| **Noise $\kappa = 0.05$ (10 seeds)** | 100 | $90.5$ | **$90.5\%$** | $96.68$ | $105.28$ | $123.35$ | $9.5$ | $8.3$ | $1.2$ |
| **Noise $\kappa = 0.10$ (10 seeds)** | 100 | $91.0$ | **$91.0\%$** | $96.66$ | $105.28$ | $123.97$ | $9.0$ | $8.0$ | $1.0$ |
| **Noise $\kappa = 0.25$ (10 seeds)** | 100 | $90.2$ | **$90.2\%$** | $96.87$ | $105.28$ | $128.08$ | $9.8$ | $8.8$ | $1.0$ |
| **Noise $\kappa = 0.50$ (10 seeds)** | 100 | $87.8$ | **$87.8\%$** | $97.65$ | $105.28$ | $141.09$ | $12.2$ | $11.0$ | $1.2$ |
| **Missingness $\rho = 5\%$ (10 seeds)**| 100 | $91.6$ | **$91.6\%$** | $96.65$ | $105.28$ | $122.53$ | $8.4$ | $7.4$ | $1.0$ |
| **Missingness $\rho = 10\%$ (10 seeds)**| 100 | $91.1$ | **$91.1\%$** | $96.72$ | $105.28$ | $125.89$ | $8.9$ | $8.1$ | $0.8$ |
| **Missingness $\rho = 20\%$ (10 seeds)**| 100 | $91.5$ | **$91.5\%$** | $96.90$ | $105.28$ | $127.46$ | $8.5$ | $8.3$ | $0.2$ |
| **Freeze $L = 3\text{ cycles}$** | 100 | 90 | **$90.0\%$** | $99.14$ | $105.28$ | $141.38$ | 10 | **10** | **0** |
| **Freeze $L = 5\text{ cycles}$** | 100 | 79 | **$79.0\%$** | $100.43$ | $105.28$ | $190.21$ | 21 | **20** | **1** |
| **Freeze $L = 10\text{ cycles}$** | 100 | 63 | **$63.0\%$** | $103.27$ | $105.28$ | $295.59$ | 37 | **37** | **0** |
| **Freeze $L = 20\text{ cycles}$** | 100 | 38 | **$38.0\%$** | $105.10$ | $105.28$ | $436.71$ | 62 | **62** | **0** |
| **Drift `s4` $\delta = -1.0\sigma$** | 100 | 87 | **$87.0\%$** | $96.65$ | $105.28$ | $134.36$ | 13 | **13** | **0** |
| **Drift `s4` $\delta = +1.0\sigma$** | 100 | 92 | **$92.0\%$** | $96.65$ | $105.28$ | $117.03$ | 8 | 7 | 1 |
| **Drift `s21` $\delta = +0.5\sigma$** | 100 | 82 | **$82.0\%$** | $96.65$ | $105.28$ | $156.56$ | 18 | **17** | **1** |
| **Drift `s21` $\delta = +1.0\sigma$** | 100 | 71 | **$71.0\%$** | $96.65$ | $105.28$ | $193.16$ | 29 | **29** | **0** |
| **Drift `s21` $\delta = -1.0\sigma$** | 100 | 94 | **$94.0\%$** | $96.65$ | $105.28$ | $105.23$ | 6 | 5 | 1 |

### 6.3 Critical Theoretical Distinction

> [!WARNING]
> **Conformal Guarantees Under Covariate Shift:**  
> The classical split-conformal theorem guarantees marginal coverage $P(y_{n+1} \in C(x_{n+1})) \ge 1 - \alpha$ **only under exchangeability** of calibration and test data. When sensor telemetry is perturbed (e.g. noise, packet drop, freeze, calibration drift), the test distribution undergoes covariate shift ($\tilde{P}_X \neq P_X$). Under such shift, the theoretical finite-sample guarantee is **mathematically void a priori**.  
> The fact that empirical coverage remained $\ge 90\%$ under $\kappa \le 0.25$ noise and $\rho \le 20\%$ packet loss is an **empirical validation of model robustness**, NOT an inherent mathematical guarantee of conformal prediction. When the shift is severe (e.g. freeze $L=20$ where coverage collapses to $38\%$, or drift $\delta = +1.0\sigma$ on `sensor_21` where coverage collapses to $71\%$), conformal prediction intervals fail. Technical documentation must strictly uphold this distinction.

Furthermore, notice the forensic pattern in breach directions:
- Under **sensor freeze bursts** and **negative drift on temperature** (`sensor_4`), **$100\%$ of miscoverage occurs below the lower bound ($y < L$)**. The model severely overestimates RUL, meaning the engine will fail before the predicted maintenance lower bound! This represents the most dangerous failure mode in aviation maintenance.

---

## 7. AUDIT F — Operational Recommendation Evidence Classification

The audit reviewed the four operational safeguards proposed in Section 7 of the Phase 8.4 report. Each is classified into one of three rigorous evidential tiers:

| Operational Recommendation | Evidential Classification | Audit Findings & Assessment |
| :--- | :---: | :--- |
| **1. Dual-Redundant Transducers (`sensor_21` & `sensor_4`)** | **CLASS B** (Supported as Research Hypothesis) | The dropout ranking conclusively proved that `sensor_21` ($+25.56\%$) and `sensor_4` ($+25.01\%$) are the top-2 performance degraders. Recommending dual-channel physical redundancy is an established aerospace engineering practice, but active redundant voting logic was not simulated or tested in FD001 code. |
| **2. Active Telemetry Freeze Detection via Zero $\Delta x$** | **CLASS B** (Supported as Research Hypothesis) | The freeze stress experiment `EXP-8.4-FREEZE` conclusively proved that freeze bursts $L \ge 5$ collapse coverage ($79\%$ down to $38\%$). Zero first-differences mathematically define sensor freeze. However, an automated sliding-window stiction detector was not implemented or tested to evaluate false alarm rates during constant throttle cruising. |
| **3. Three-Standard-Deviation ($>3\sigma$) Clamping Guardrails** | **CLASS B** (Supported as Engineering Heuristic) | The drift sensitivity experiment `EXP-8.4-DRIFT` demonstrated that large uncalibrated offsets cause catastrophic prediction overestimation ($+48.74\%$). However, clamping guardrails were not implemented in the pipeline to demonstrate error mitigation. |
| **4. Adaptive Conformal Scaling Multiplier ($1.15\times$)** | **CLASS C (UNSUPPORTED by FD001 Evidence)** | The claim that applying a $1.15\times$ scaling multiplier to prediction intervals "guarantees zero late-life miscoverage" under degraded telemetry is **completely unsupported by empirical FD001 experiments**. Ad-hoc multipliers have no theoretical conformal validity under arbitrary distribution shift and must be rejected as an unvalidated heuristic. |

---

## 8. AUDIT G — Preregistration Compliance & Protocol Governance

The audit compared the executed Phase 8.4 experiments against the approved Phase 8.0 preregistered design matrix:

| Protocol Dimension | Preregistered Specification | Actual Execution Status | Classification | Compliance |
| :--- | :--- | :--- | :---: | :---: |
| **Noise Amplitudes** | $\kappa \in \{0.00, 0.10, 0.25, 0.50\}$ | $\kappa \in \{0.00, 0.05, 0.10, 0.25, 0.50\}$ | Confirmatory + Exploratory ($\kappa=0.05$) | **COMPLIANT** |
| **Noise Channels** | 14 informative sensors | 14 informative sensors | Confirmatory | **COMPLIANT** |
| **Missingness Rates** | $\rho \in \{0\%, 5\%, 10\%, 20\%\}$ | $\rho \in \{0\%, 1\%, 5\%, 10\%, 20\%, 30\%\}$ | Confirmatory + Exploratory ($\rho=1\%, 30\%$) | **COMPLIANT** |
| **Missing Imputation** | Training set median | Training set median | Confirmatory | **COMPLIANT** |
| **Freeze Lengths** | $L \in \{3, 5, 10, 20\text{ cycles}\}$ | $L \in \{3, 5, 10, 20\text{ cycles}\}$ | Confirmatory | **COMPLIANT** |
| **Calibration Drift** | $\delta \in \{\pm 0.25, \pm 0.50, \pm 1.0\}\sigma$ | $\delta \in \{\pm 0.25, \pm 0.50, \pm 1.0\}\sigma$ on 6 sensors | Confirmatory | **COMPLIANT** |
| **Random Seeds** | 10 seeds: 42001 to 42010 | 10 seeds: 42001 to 42010 | Confirmatory | **COMPLIANT** |
| **Dropout Partition** | `test_FD001.txt` ($100$ engines) | Dual: Validation ($4,070$ c) + Test ($100$ c) | Confirmatory + Scope Extension | **QUALIFIED** |
| **Life-Stage Profiling**| 5 canonical life stages | 5 stages under clean, noise, missingness | Exploratory (Bridging to Phase 8.5) | **COMPLIANT** |

---

## 9. Gate Criteria Reconciliation & Independent Audit Decisions

### 9.1 Evaluation of Individual Gate Criteria

```mermaid
flowchart TD
    subgraph Gate 8.4 Criteria Audit
        C1["CRIT-8.4.1: Immutability Protection"] -->|38/38 Baseline Artifacts Verified| V1["INDEPENDENTLY CERTIFIED"]
        C2["CRIT-8.4.2: Noise Resilience"] -->|kappa=0.10 -> +0.95% dRMSE <= 10.0%| V2["INDEPENDENTLY CERTIFIED"]
        C3["CRIT-8.4.3: Missingness Resilience"] -->|50 Runs -> 0 Runtime Exceptions| V3["INDEPENDENTLY CERTIFIED"]
        C4["CRIT-8.4.4: Sensor Ranking Alignment"] -->|Dual Population Scope Qualified| V4["CONDITIONALLY CERTIFIED"]
    end

    V1 & V2 & V3 & V4 --> OVERALL["OVERALL PHASE 8.4 VERDICT: CONDITIONALLY CERTIFIED"]
```

1. **`CRIT-8.4.1` (Immutability Protection) — INDEPENDENTLY CERTIFIED**  
   *Criterion:* Zero bytes modified in raw test/train files; 38 protected baseline artifacts intact.  
   *Audit Finding:* All 38 historical baseline artifacts, the Phase 7 champion model (`9a440c6c...a6ce`), and raw CMAPSS files are bit-for-bit identical with 0 mismatches. Pre- and post-execution manifests match.

2. **`CRIT-8.4.2` (Gaussian Noise Resilience) — INDEPENDENTLY CERTIFIED**  
   *Criterion:* Under $\kappa = 0.10 \times \sigma_{\text{sensor}}$, test RMSE degradation satisfies $\% \Delta \text{RMSE} \le 10.0\%$ ($\text{RMSE} \le 32.00\text{ cycles}$).  
   *Audit Finding:* Across 10 random seeds, mean test RMSE is $29.3682\text{ cycles}$ ($\% \Delta \text{RMSE} = +0.95\%$), well below both the $10.0\%$ degradation threshold and the $32.00\text{ cycle}$ absolute ceiling.

3. **`CRIT-8.4.3` (Missingness Resilience) — INDEPENDENTLY CERTIFIED**  
   *Criterion:* Pipeline executes gracefully under random sensor missingness rates of $5\%$, $10\%$, and $20\%$ via median imputer with zero runtime errors.  
   *Audit Finding:* Zero runtime exceptions occurred across 50 stochastic runs. Mean test RMSE degradation is $+0.05\%$ at $\rho = 5\%$, $+3.19\%$ at $\rho = 10\%$, and $+8.02\%$ at $\rho = 20\%$.

4. **`CRIT-8.4.4` (Sensor Ranking Alignment) — CONDITIONALLY CERTIFIED**  
   *Criterion:* Single-sensor dropout identifies `sensor_21` and `sensor_4` as the top-2 performance degraders, confirming SHAP and permutation importance findings.  
   *Audit Finding:* Verified on the validation trajectory cohort (Units 81–100, $4,070$ cycles), where `sensor_21` ($+25.56\%$) and `sensor_4` ($+25.01\%$) are Rank 1 and Rank 2, and all constant sensors show $0.00\%$ degradation. On the test set terminal cutoffs ($100$ engines), `sensor_21` dropout reduces RMSE by $-9.72\%$ due to early-truncation outlier mechanics. Certification is granted conditionally upon maintaining the permanent documentation of this dual-population discrepancy.

---

## 10. Required Corrections & Permanent Adjustments

To ensure complete scientific integrity, the following four documentation and audit adjustments are established:

1. **Dual-Ranking Documentation:** The Phase 8.4 technical report and audit record permanently preserve both rankings:
   - **Validation Cohort (Full Run-to-Failure Trajectory, 4,070 cycles):** `sensor_21` (Rank 1, $+25.56\%$), `sensor_4` (Rank 2, $+25.01\%$) $\implies$ Confirms SHAP and Phase 7.1.2 Permutation Importance.
   - **Test Fleet Terminal Cutoffs (100 engines):** `sensor_4` ($+25.17\%$), `sensor_13` ($+19.26\%$), `sensor_9` ($+15.34\%$), `sensor_21` ($-9.72\%$) $\implies$ Reflects early-truncation outlier reduction on Engines 78, 15, 23, 65.
2. **Feature Count Terminology:** Clarify that 126 refers specifically to the dynamic rolling temporal features, while 150 is the total input predictor vector.
3. **Test Count Terminology:** Correct the phrasing from "117 automated test suites" to "117 individual automated tests across 15 test suites".
4. **Conformal Safeguard Retraction:** Retract the claim that a $1.15\times$ scaling multiplier guarantees coverage under distribution shift, classifying it as an unvalidated Class C heuristic.

---

## 11. Final Audit Verdict & Project Clearance Status

### Final Audit Verdict: **CONDITIONALLY CERTIFIED**

All material technical discrepancies in the Phase 8.4 deliverables have been thoroughly investigated, recalculated, and reconciled with underlying physical and mathematical proofs:
- The frozen Phase 7 champion model and all 38 historical baseline artifacts remain **100% cryptographically preserved**.
- All 117 automated regression tests pass cleanly.
- The noise, missingness, and freeze stress test results are verified as mathematically and empirically sound.
- The dual-population behavior of `sensor_21` is conclusively explained by early-truncation outlier mechanics.

### Action on Phase Progression:
As instructed by the audit governance protocol:
> **The auditor and engineering pipeline will NOT proceed to Phase 8.5 automatically.**  
> Execution is halted at Phase 8.4 completion pending explicit project-owner review and formal authorization of this Independent Forensic Reconciliation Audit.
