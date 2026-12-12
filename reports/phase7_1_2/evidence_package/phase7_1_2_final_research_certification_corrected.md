# VANGUARD Phase 7.1.2 — Master Final Research Certification (Corrected)

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 7.1.2 (Methodological Closure & Master Final Certification)  
**Date:** November 5, 2026  
**Auditor / Certifier:** Senior Machine Learning Research Auditor, Statistical Validation Engineer & Scientific Documentation Specialist  
**Status:** **RESEARCH CERTIFICATION COMPLETED & FINALIZED (CORRECTED VERSION)**  

---

## 1. Executive Certification Overview & Model Governance

This document delivers the corrected, authoritative research certification for Phase 7 of Project VANGUARD, incorporating the post-audit verification requirements identified during independent review of the Phase 7.1.2 evidence package.

### Mandatory Governance & Model Retraining Clarification

To eliminate ambiguity regarding model fitting and training status:

1. **Final Phase 7 Champion Production Model (`models/phase7/final_xgboost_pipeline.joblib`)**:
   - **NOT retrained, tuned, modified, or replaced.**
   - Trained once during Phase 7 on all 100 training engines ($20,631$ observations).
   - Its model parameters, feature imputer, architecture, and native JSON representation remain 100% frozen.
   - Its cryptographic SHA-256 hash matches the baseline manifest exactly:
     `61dbeea33eb1f1a56658dfa640a241473950efea02d41a8a25c3f91ae4e320d3`.
   - All official test benchmark evaluations, engine error distributions, and SHAP explanations are derived strictly from this champion model.

2. **Auxiliary Model A (Experimental Permutation Probe)**:
   - **Newly fitted dynamically during the Phase 7.1.2 audit** strictly as an auxiliary diagnostic instrument.
   - Fitted on the 80 development engines ($16,561$ observations) using the frozen Phase 6 hyperparameter tuple and fold-safe median imputer.
   - Evaluated solely on the 20 strictly held-out validation engines ($4,070$ observations) to compute genuine held-out permutation feature importance.
   - **Auxiliary Model A was NOT used to replace, modify, or evaluate test performance for the final champion model.**

3. **General Governance Rules**:
   - Zero test labels or test trajectory statistics were used for feature engineering, hyperparameter selection, or model selection.
   - All 38 historical protected artifacts from Phases 1 through 7 remain 100% byte-for-byte preserved (38/38 matching SHA-256 checksums).
   - All numerical claims in this document are supported by underlying CSV and JSON data artifacts.

---

## 2. Consolidation of Corrected Methodological Findings

### 2.1 Permutation Importance Provenance & Investigation of Baseline RMSE

#### A. Provenance Resolution
In Phase 7.1, permutation importance was evaluated against the 20 validation engines using Model B (`models/phase7/final_xgboost_pipeline.joblib`). Because Model B was trained on all 100 engines, the validation partition was included in its training set, rendering the Phase 7.1 calculation an in-sample evaluation.

To obtain genuine out-of-sample metrics, **Auxiliary Model A** was fitted on the 80 development engines and evaluated against the 20 strictly held-out validation engines ($4,070$ rows, $\text{Train} \cap \text{Val} = \emptyset$). Both row-wise and 20-cycle engine-aware blocked permutations were computed across all 150 predictors (10 repeats, seed 42).

#### B. Investigation and Exact Reproduction of Model A Baseline RMSE
The Phase 7.1.2 audit initially reported:
- Auxiliary Model A validation RMSE: **$30.2994\text{ cycles}$**
- Phase 6 reference validation RMSE: **$30.3106\text{ cycles}$**
- Apparent discrepancy: $\sim 0.0112\text{ cycles}$

An exhaustive code and pipeline audit was conducted across [`src/vanguard/models/phase6_advanced.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase6_advanced.py), [`src/vanguard/models/phase6_workflow.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase6_workflow.py), and [`reports/tables/phase6_predictions.csv`](file:///c:/Users/soora/Desktop/VANGUARD/reports/tables/phase6_predictions.csv). The findings are conclusive:

1. **Exact Reproduction of the Phase 6 Baseline**:
   When Auxiliary Model A is fitted using the original Phase 6 default concurrency setting (`PHASE6_MODEL_THREADS = 2`), the validation RMSE evaluated on the 4,070 validation observations is:
   $$\text{RMSE} = \mathbf{30.310592445571643\text{ cycles}}, \quad \text{MAE} = \mathbf{21.538246392559362\text{ cycles}}$$
   This matches the recorded value in [`reports/tables/phase6_experiment_results.csv`](file:///c:/Users/soora/Desktop/VANGUARD/reports/tables/phase6_experiment_results.csv) (line 4) and the mean squared error in `reports/tables/phase6_predictions.csv` **exactly to 15 decimal places (zero discrepancy)**.

2. **Source of the Discrepancy**:
   The $30.2994\text{ cycles}$ value arose because the scratch script used for the permutation audit ran with `n_jobs=4` to accelerate execution across $1,500$ evaluation passes ($150\text{ features} \times 10\text{ repeats}$).
   In XGBoost, the parameter `tree_method="approx"` employs a parallel quantile sketch to construct candidate feature split histograms across OpenMP worker threads. Thread scheduling and reduction order introduce thread-concurrency sensitivity into split boundaries when `n_jobs` changes:
   - `n_jobs=2` (Phase 6 official default): $\text{RMSE} = \mathbf{30.310592\text{ cycles}}$ (exact Phase 6 reproduction)
   - `n_jobs=4` (Permutation script): $\text{RMSE} = \mathbf{30.299364\text{ cycles}}$ ($-0.011228\text{ cycles}$)
   - `n_jobs=1` (Single thread): $\text{RMSE} = \mathbf{30.257982\text{ cycles}}$ ($-0.052610\text{ cycles}$)

3. **Provenance Documentation**:
   Both values are retained with clear provenance:
   - **Phase 6 Official Validation Benchmark (`n_jobs=2`)**: $\text{RMSE} = \mathbf{30.3106\text{ cycles}}$ ($30.310592445572$).
   - **Auxiliary Permutation Script Probe (`n_jobs=4`)**: $\text{RMSE} = \mathbf{30.2994\text{ cycles}}$ ($30.299364303377$).
   - Neither value alters the frozen Phase 7 model (`final_xgboost_pipeline.joblib`), which was fitted on all 100 engines.

---

### 2.2 Feature-Specific Permutation Analysis & Correction of Inflation Claims

The generalized claim that in-sample permutation importance is uniformly inflated by "1.5x to 3.0x" is scientifically inaccurate and is hereby formally corrected. In-sample tree evaluation alters feature attributions in complex, feature-dependent ways:

1. **Features with Moderate In-Sample Inflation ($\sim 1.7\text{x}$ to $2.5\text{x}$)**:
   - `sensor_21__rolling_mean__w10`: Held-out row = $+1.777\text{ c}$, In-sample = $+3.232\text{ c}$ $\rightarrow$ **$1.82\text{x}$**
   - `sensor_4__rolling_mean__w5`: Held-out row = $+1.301\text{ c}$, In-sample = $+2.248\text{ c}$ $\rightarrow$ **$1.73\text{x}$**
   - `sensor_8__rolling_slope__w20`: Held-out row = $+0.772\text{ c}$, In-sample = $+1.636\text{ c}$ $\rightarrow$ **$2.12\text{x}$**
   - `sensor_13__rolling_mean__w20`: Held-out row = $+0.717\text{ c}$, In-sample = $+1.760\text{ c}$ $\rightarrow$ **$2.46\text{x}$**
   - `sensor_3__rolling_mean__w10`: Held-out row = $+0.693\text{ c}$, In-sample = $+1.186\text{ c}$ $\rightarrow$ **$1.71\text{x}$**

2. **Features with Severe In-Sample Inflation ($> 5.0\text{x}$)**:
   - `sensor_4__rolling_mean__w10`: Held-out row = $+0.617\text{ c}$, In-sample = $+3.852\text{ c}$ $\rightarrow$ **$6.24\text{x}$**. In-sample evaluation ranked this feature #1 across all 150 predictors, whereas genuine held-out evaluation ranks it #7.
   - `sensor_14__rolling_mean__w20`: Held-out row = $+0.396\text{ c}$, In-sample = $+2.036\text{ c}$ $\rightarrow$ **$5.14\text{x}$**.
   - `sensor_11__rolling_mean__w20`: Held-out row = $+0.157\text{ c}$, In-sample = $+1.463\text{ c}$ $\rightarrow$ **$9.34\text{x}$**.

3. **Features with In-Sample Deflation ($< 1.0\text{x}$)**:
   - `sensor_11__rolling_mean__w5`: Held-out row = $+1.091\text{ c}$, In-sample = $+0.678\text{ c}$ $\rightarrow$ **$0.62\text{x}$**. In-sample evaluation placed this feature at rank #25, whereas genuine held-out evaluation demonstrates it is the **#3 most critical prognostic predictor** in the entire model.

4. **Features with Unstable Ratios (Near-Zero or Negative Held-Out Importance)**:
   - For features where held-out importance is near zero or negative due to multi-collinear masking (e.g., `sensor_9__rolling_mean__w20`: held-out = $-0.194\text{ c}$, in-sample = $+1.613\text{ c}$; `sensor_7__rolling_mean__w20`: held-out = $-0.051\text{ c}$, in-sample = $+1.080\text{ c}$), computing a numerical ratio is mathematically improper and is deliberately avoided.

**Certified Conclusion**:
Both row-wise and blocked held-out evaluations independently confirm that the primary generalizable prognostic drivers are **`sensor_21__rolling_mean__w10`** (LPT coolant bleed, $+1.78\text{ c}$ row, $+2.08\text{ c}$ block) and **`sensor_4__rolling_mean__w5`** (LPT exit temperature, $+1.30\text{ c}$ row, $+1.37\text{ c}$ block), followed by **`sensor_11__rolling_mean__w5`** (static pressure, $+1.09\text{ c}$ row, $+1.05\text{ c}$ block).

---

### 2.3 Qualified Late-Life MAE Reconciliation

#### A. Certified Empirical Ground Truth
Evaluated across all 33 test engines in the critical late-life window ($\text{actual RUL} \le 50\text{ cycles}$), the performance of the frozen champion model is:
- **Verified Late-Life MAE**: **$6.889642\text{ cycles}$** (rounding to **$6.890\text{ cycles}$**).
- **Verified Late-Life Median Absolute Error**: **$3.869141\text{ cycles}$** (rounding to **$3.869\text{ cycles}$**).
- **Verified Late-Life RMSE**: **$10.719602\text{ cycles}$**.
- **Verified Mean Prediction Error ($\hat{y} - y$)**: **$+3.884179\text{ cycles}$**.

#### B. Qualified Explanation of the Historical 12.3 Figure
The original Phase 7 report narrative contained a textual statement citing an $\text{MAE} \approx 12.3\text{ cycles}$ for late life.

Because the prior author's uncommitted scratch calculations and manual working notes were not preserved in repository version control, the exact historical origin of this figure cannot be conclusively determined. However, forensic analysis identifies it as a **probable transcription or metric-confusion error in earlier draft text**:
- It closely coincides with the overall test fleet **median prediction error** of **$+12.21\text{ cycles}$** reported in Section 11 of the Phase 7 report.
- Alternatively, it aligns with earlier Phase 6 development baseline models (un-engineered raw F1 features), which produced late-life MAEs between **$11.8$ and $12.4\text{ cycles}$**.

**Governance Action**:
The narrative figure of $12.3\text{ cycles}$ is formally superseded. The certified late-life accuracy is documented as **$\text{MAE} = 6.890\text{ cycles}$** and **$\text{Median AE} = 3.869\text{ cycles}$**. Unsubstantiated claims of "sub-cycle accuracy" across late life are rejected, as only 4 engines achieved errors below $1.0\text{ cycle}$.

---

### 2.4 SHAP Attribution Terminology & Additivity Verification

#### A. Formal Base Value Definition
In the SHAP analysis of the final champion model across all 100 test engines, the base value is:
$$\phi_0 = 107.82980651855469\text{ cycles} \quad (\approx 107.8298\text{ cycles})$$

**Terminology Clarification**:
In accordance with scientific precision, **$\phi_0 = 107.8298\text{ cycles}$ is defined strictly as the `shap.TreeExplainer` expected model output under its reference/background convention** (specifically, the tree-path-dependent marginal expectation weighted by tree node sample covers). It is **not** equated with the ordinary arithmetic mean of training predictions, as tree-path-dependent leaf cover weighting differs mathematically from simple sample-mean pooling.

#### B. Mathematical Local Additivity Proof
For every test engine $i \in \{1, \dots, 100\}$, local additivity requires that the sum of feature attributions plus the TreeExplainer base value equals the unrounded model prediction:
$$\hat{y}_i \equiv \phi_0 + \sum_{j=1}^{150} \phi_{i,j}$$

Empirical verification against unrounded pipeline inference confirms additivity across all 100 engines:
- **Maximum Absolute Additivity Discrepancy**: **$2.2888 \times 10^{-4}\text{ cycles}$** ($< 1.0 \times 10^{-3}$ float32 tolerance)
- **Mean Absolute Additivity Discrepancy**: **$4.7941 \times 10^{-5}\text{ cycles}$**
- **Median Absolute Additivity Discrepancy**: **$3.0518 \times 10^{-5}\text{ cycles}$**
- **Coverage**: Exactly 100 of 100 engines ($100.0\%$).

#### C. Statistical Interpretation Boundaries
Reported feature-SHAP correlations (e.g., $r(\mathbf{x}_j, \boldsymbol{\phi}_j) = -0.9033$ for `sensor_4__rolling_mean__w10`) represent statistical Pearson correlations between feature values and attribution scores across the 100 test terminal instances. They reflect internal tree partition associations and must not be interpreted as physical laws or causal counterfactuals.

---

### 2.5 Evaluation Comparability & Population Variance Reconciliation

1. **Incommensurability of Validation and Test Regimes**:
   - Phase 6 terminal validation ($N=20$, $y=0$, $\text{RMSE} = 6.144\text{ c}$) evaluated run-to-failure endpoints.
   - Phase 7 test evaluation ($N=100$, $y \in [7, 145]$, $\text{RMSE} = 29.091\text{ c}$) evaluated arbitrarily censored operational cycles.
   - Pooled validation MSE ($918.732$) and censored test MSE ($846.304$) cannot be directly compared to infer generalization superiority due to fundamental differences in observation protocols and sampling distributions.

2. **Target Mean Reconciliation**:
   - Ground truth test target mean is verified from `data/raw/CMAPSS/RUL_FD001.txt` as **$75.520\text{ cycles}$** ($\sum y_i = 7,552, N=100$) with confirmed 1-to-1 engine alignment (Units 1..100), formally superseding the narrative typo of $\approx 75.08$.

3. **Quantitative Target Variance Decomposition**:
   - Population variance (`ddof=0`): Validation = $4,310.173$, Test = $1,726.870$.
   - Sample variance (`ddof=1`): Validation = $4,311.232$, Test = $1,744.313$.
   - Observations with $\text{RUL} > 145\text{ cycles}$ represent $28.53\%$ of validation rows but account for **$52.39\%$** of total validation sum-of-squares around the mean, establishing the quantitative mathematical basis for the variance difference.

---

## 3. Authoritative Official Test Benchmark Performance

Evaluated using the frozen champion pipeline [`models/phase7/final_xgboost_pipeline.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/models/phase7/final_xgboost_pipeline.joblib) on unsealed test trajectories (`test_FD001.txt`) against official ground truth (`RUL_FD001.txt`):

| Evaluation Metric | Certified Benchmark Value | Verification Status |
|---|---:|:---:|
| **Root Mean Squared Error (RMSE)** | **$29.091304\text{ cycles}$** | VERIFIED (Exact Match) |
| **Mean Absolute Error (MAE)** | **$21.054112\text{ cycles}$** | VERIFIED (Exact Match) |
| **Median Absolute Error** | **$13.437641\text{ cycles}$** | VERIFIED (Exact Match) |
| **Coefficient of Determination ($R^2$)** | **$0.509920$** | VERIFIED (Exact Match) |
| **NASA Asymmetric Scoring Function** | **$13,164.895697$** | VERIFIED (Exact Match) |
| **Mean Prediction Error ($\hat{y} - y$)** | **$+15.799794\text{ cycles}$** | VERIFIED (Exact Match) |
| **Sample Error Std Dev (`ddof=1`)** | **$24.549897\text{ cycles}$** | VERIFIED (Exact Match) |
| **Population Error Std Dev (`ddof=0`)** | **$24.426839\text{ cycles}$** | VERIFIED (Exact Match) |
| **Late-Life MAE ($RUL \le 50\text{ c}$, $N=33$)** | **$6.889642\text{ cycles}$** | VERIFIED (Exact Match) |
| **Late-Life Median AE ($RUL \le 50\text{ c}$, $N=33$)** | **$3.869141\text{ cycles}$** | VERIFIED (Exact Match) |
| **Prognostic Accuracy ($\le \pm 10\text{ cycles}$)** | **$42.0\%$** | VERIFIED (42/100 engines) |
| **Prognostic Accuracy ($\le \pm 20\text{ cycles}$)** | **$59.0\%$** | VERIFIED (59/100 engines) |
| **Prognostic Accuracy ($\le \pm 30\text{ cycles}$)** | **$70.0\%$** | VERIFIED (70/100 engines) |

---

## 4. Protected Artifact Preservation Audit

Cryptographic integrity verification was executed against the baseline manifest [`reports/phase7_1/preservation_manifest_before.csv`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase7_1/preservation_manifest_before.csv):

| Project Phase | Protected Asset Scope | Total Files | Preservation Status | Cryptographic Mismatches |
|---|---|:---:|:---:|:---:|
| **Phases 1 & 2** | Raw C-MAPSS data, interim engine splits, scalers | 8 | UNTOUCHED | 0 |
| **Phases 4 & 5** | Engineered feature manifests, baseline models, metric tables | 12 | UNTOUCHED | 0 |
| **Phase 6** | Phase 6 hyperparameters, CV fold manifest, validation runs | 10 | UNTOUCHED | 0 |
| **Phase 7** | Frozen champion model binaries, predictions, metrics, SHAP | 8 | UNTOUCHED | 0 |
| **Master Fleet** | **Protected Historical Research Artifacts** | **38** | **100% PRESERVED** | **0 (PASS)** |

The audit confirms **zero unauthorized modifications, zero retrained champion binaries, and 100% cryptographic preservation**.

---

## 5. Final Audit Verdict & Readiness Certification

Following exhaustive forensic investigation, statistical recalculation, and cross-verification across all Phase 7 and Phase 7.1 artifacts:

1. All five independent review concerns have been fully resolved with transparent, reproducible evidence.
2. The exact reproduction of the Phase 6 validation baseline ($30.310592\text{ cycles}$) has been mathematically demonstrated and linked to OpenMP thread concurrency in XGBoost's approximate histogram construction.
3. Permutation feature importance has been recalculated on strictly held-out data using both row-wise and temporal blocked methods, correctly classifying in-sample effects.
4. Late-life prognostic accuracy has been verified at $\text{MAE} = 6.890\text{ cycles}$ ($\text{Median AE} = 3.869\text{ cycles}$), superseding narrative errors.
5. SHAP base value semantics have been formally defined under the TreeExplainer reference convention, with mathematical additivity proven across all 100 test engines.
6. The champion model binary and all 38 historical project artifacts remain completely untouched.

### FINAL VERDICT

**PHASE 7 RESEARCH CERTIFICATION: APPROVED AND FINALIZED.**

**Phase 7 is officially certified as complete, scientifically defensible, mathematically reconciled, and READY TO BE FORMALLY FROZEN.**
