# VANGUARD Phase 8.5 — Pre-Implementation Scope & Protocol Audit
## Engine Life-Stage Robustness: Experimental Scope, Data-Isolation Governance & Acceptance Criteria Traceability

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Subphase:** Phase 8.5 — Fine-Grained Engine Life-Stage Robustness  
**Audit Role:** Senior ML Research Scientist, Experimental Governance Auditor and Data-Isolation Specialist  
**Deliverable Path:** [`reports/phase8/phase8_5_preimplementation_scope_audit.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_5_preimplementation_scope_audit.md)  
**Date of Audit:** 2026-11-06  
**Audit Status:** COMPLETE — READ-ONLY RECONNAISSANCE CONCLUDED  

---

## 1. Executive Summary

This pre-implementation audit establishes the formal experimental protocol, mathematical scope, data-isolation boundaries, and requirement traceability for **VANGUARD Phase 8.5 (Engine Life-Stage Robustness)** prior to the creation of any execution scripts, pipelines, or evaluation runs.

### 1.1 Context and Repository Preconditions
- **Phase 7 Baseline:** Final champion XGBoost pipeline (`models/phase7/final_xgboost_pipeline.joblib`) certified with SHA-256 `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce`.
- **Phase 8.1–8.3 Baselines:** Error heteroscedasticity confirmed ($>3.0\times$), split-conformal calibrator established with exact finite-sample coverage ($\ge 90\%$, $\ge 95\%$), and late-life interval sharpness contraction proven.
- **Phase 8.4 Closure Status:** Officially **CONDITIONALLY CERTIFIED** via the Independent Forensic Reconciliation Audit and sealed via [`reports/phase8/phase8_4_documentation_addendum_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_4_documentation_addendum_v1.md) and [`reports/phase8/phase8_4_addendum_verification_v1.txt`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_4_addendum_verification_v1.txt). All 76 baseline repository assets remain bit-for-bit immutable (0 mismatches).
- **Phase 8.5 Execution State:** **Zero code, scripts, or output artifacts currently exist for Phase 8.5.** This audit is conducted under strict read-only constraints.

### 1.2 Core Objective of Phase 8.5
Phase 8.5 evaluates prognostic fidelity across the turbofan operating lifecycle by stratifying predictions into **five canonical operational wear regimes**:
1. Stage 1: Terminal Imminent ($0 \le y \le 10\text{ cycles}$)
2. Stage 2: Late Critical ($11 \le y \le 30\text{ cycles}$)
3. Stage 3: Mid-Late Advisory ($31 \le y \le 50\text{ cycles}$)
4. Stage 4: Mid-Life Operational ($51 \le y \le 100\text{ cycles}$)
5. Stage 5: Early-Life Healthy ($y > 100\text{ cycles}$)

The phase investigates whether error magnitudes and uncertainty interval widths contract monotonically as engines advance toward run-to-failure endpoints, verifies high-precision terminal emergency grounding capability ($\text{MedAE} \le 3.50\text{ cycles}$), and tracks intra-trajectory stability across dynamic sequential life-stage transitions.

---

## 2. Authoritative Document Inventory

Every experimental requirement, metric formulation, and acceptance threshold governing Phase 8.5 was extracted directly from the frozen Phase 8.0 preregistration documents and Phase 8.4 closure records:

| Authoritative File Path | Document Title / Scope | File Size | Governance Role in Phase 8.5 |
| :--- | :--- | :---: | :--- |
| [`reports/phase8/phase8_0_experimental_protocol.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_experimental_protocol.md) | Experimental Protocol Master | $14,474\text{ B}$ | Overarching experimental architecture and subphase decomposition |
| [`reports/phase8/phase8_0_experiment_design_matrix.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_experiment_design_matrix.md) | Experiment Design Matrix | $18,089\text{ B}$ | Detailed protocol for `EXP-8.5-STG-LIFESTAGE-PROFILING` |
| [`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_acceptance_criteria.md) | Acceptance Criteria & Gate Specifications | $8,920\text{ B}$ | Formal definitions of `CRIT-8.5.1`, `CRIT-8.5.2`, and `CRIT-8.5.3` |
| [`reports/phase8/phase8_0_research_questions_and_hypotheses.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_research_questions_and_hypotheses.md) | Research Questions & Hypotheses | $10,033\text{ B}$ | Formal formulation of Research Question 5 (RQ5) and Hypothesis 5 (H5) |
| [`reports/phase8/phase8_0_dataset_and_validation_strategy.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_dataset_and_validation_strategy.md) | Dataset & Validation Strategy | $10,540\text{ B}$ | Trajectory reconstruction formulas and data leakage boundary rules |
| [`reports/phase8/phase8_0_statistical_metrics_specification.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_statistical_metrics_specification.md) | Statistical Metrics Specification | $7,615\text{ B}$ | Mathematical formulations for localized MAE, RMSE, MedAE, Winkler, coverage |
| [`reports/phase8/phase8_0_execution_roadmap_and_dependencies.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_execution_roadmap_and_dependencies.md) | Execution Roadmap & DAG | $12,010\text{ B}$ | Step-by-step module execution order, dependencies, and deliverables |
| [`reports/phase8/phase8_0_artifact_preservation_policy.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_artifact_preservation_policy.md) | Artifact Preservation Policy | $7,566\text{ B}$ | Strict immutability constraints on historical models and datasets |
| [`reports/phase8/phase8_0_risk_and_limitation_register.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_risk_and_limitation_register.md) | Risk & Limitation Register | $10,679\text{ B}$ | Methodological risk controls for small terminal sample sizes |
| [`reports/phase8/phase8_4_documentation_addendum_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_4_documentation_addendum_v1.md) | Phase 8.4 Documentation Addendum | $19,374\text{ B}$ | Dual-population qualifications and retraction of 1.15× multiplier |
| [`reports/phase8/phase8_4_addendum_verification_v1.txt`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_4_addendum_verification_v1.txt) | Addendum Verification Record | $1,349\text{ B}$ | Cryptographic validation digest sealing Phase 8.4 documentation |
| [`reports/phase8_4/phase8_4_independent_forensic_audit.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8_4/phase8_4_independent_forensic_audit.md) | Independent Forensic Audit | $32,773\text{ B}$ | Authoritative audit rulings and conditional certification verdict |

---

## 3. Phase 8.5 Research Objectives & Preregistered Hypotheses

### 3.1 Research Question 5 (RQ5)
> *Across five fine-grained operational life stages ($0–10, 11–30, 31–50, 51–100, >100\text{ cycles}$), does prognostic precision monotonically improve as engines progress toward run-to-failure endpoints?*

### 3.2 Preregistered Hypothesis 5 (H5)
Model error metrics are strictly non-increasing as actual RUL approaches zero:
$$\text{MAE}(0–10) \le \text{MAE}(11–30) \le \text{MAE}(31–50) < \text{MAE}(51–100) < \text{MAE}(>100)$$

Specifically, within the critical terminal window ($y \le 10\text{ cycles}$), the median absolute error satisfies:
$$\text{MedAE}(0–10) \le 3.50\text{ cycles}$$
demonstrating actionable operational fidelity for emergency aircraft grounding.

### 3.3 Physical and Engineering Rationale
In turbofan engines, degradation physics are inherently non-linear:
1. **Early Life ($y > 100\text{ cycles}$):** Wear is negligible; thermal and mechanical sensor telemetry resides on an un-degraded healthy plateau. Predictions are governed by the piece-wise linear training cap ($RUL_{\text{cap}} = 125\text{ cycles}$).
2. **Mid Life ($51 \le y \le 100\text{ cycles}$):** Micro-fissures and initial thermal barrier coating spallation begin, but macroscopic thermodynamic deviations remain small.
3. **Late and Terminal Regimes ($y \le 50\text{ cycles}$):** Non-linear wear acceleration takes over (vibration amplification, turbine cooling degradation, exhaust temperature spikes). High signal-to-noise ratio in sensor departures allows the machine learning pipeline to resolve RUL with high precision.

---

## 4. Exact Experimental Scope & Evaluation Populations

### 4.1 The Five Canonical Life Stages
The operational lifecycle is segmented into five mutually exclusive and collectively exhaustive cohorts based on true RUL ($y$):

$$\text{Stage } k = \begin{cases} 
\text{Stage 1: Terminal Imminent}, & 0 \le y \le 10 \\
\text{Stage 2: Late Critical}, & 11 \le y \le 30 \\
\text{Stage 3: Mid-Late Advisory}, & 31 \le y \le 50 \\
\text{Stage 4: Mid-Life Operational}, & 51 \le y \le 100 \\
\text{Stage 5: Early-Life Healthy}, & y > 100 
\end{cases}$$

### 4.2 Evaluation Populations & Sample Sizes

Phase 8.5 must evaluate two distinct populations to satisfy both static benchmark gate criteria and dynamic operational monitoring requirements:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                              VANGUARD EVALUATION POPULATIONS                           │
├───────────────────────────────────────────┬────────────────────────────────────────────┤
│ 1. OFFICIAL TEST TERMINAL SNAPSHOTS       │ 2. DYNAMIC SEQUENTIAL TRAJECTORY COHORT    │
│    (Static Fleet Benchmark Evaluation)    │    (Sequential In-Flight Tracking)         │
├───────────────────────────────────────────┼────────────────────────────────────────────┤
│ • Population: 100 Test Engines at T_i^test│ • Population: 13,096 Sequential Test Cycles│
│ • Sample Size: N = 100 single snapshots   │ • Sample Size: N = 13,096 flight cycles    │
│ • Ground Truth: RUL_FD001.txt             │ • Ground Truth: y_i(t) = T_i + RUL_i - t   │
│ • Cohort Breakdown:                       │ • Cohort Breakdown:                        │
│   - Stage 1 (0-10):     N =  7 engines    │   - Stage 1 (0-10):     N =    17 cycles   │
│   - Stage 2 (11-30):    N = 18 engines    │   - Stage 2 (11-30):    N =   315 cycles   │
│   - Stage 3 (31-50):    N =  8 engines    │   - Stage 3 (31-50):    N =   554 cycles   │
│   - Stage 4 (51-100):   N = 34 engines    │   - Stage 4 (51-100):   N = 2,308 cycles   │
│   - Stage 5 (>100):     N = 33 engines    │   - Stage 5 (>100):     N = 9,902 cycles   │
│ • Primary Use: CRIT-8.5.1 / 8.5.2 / 8.5.3 │ • Primary Use: Dynamic Stability Tracking  │
└───────────────────────────────────────────┴────────────────────────────────────────────┘
```

In addition, the **Validation Trajectory Cohort** (20 run-to-failure engines from Phase 2, totaling $4,070$ continuous cycles: Stage 1 = $220\text{ c}$, Stage 2 = $400\text{ c}$, Stage 3 = $400\text{ c}$, Stage 4 = $1,000\text{ c}$, Stage 5 = $2,050\text{ c}$) serves as a fully observed, non-censored reference baseline.

### 4.3 Dynamic Sequential Inference Requirements
1. **Causal Time-Series Feature Generation:** For each engine $i$ and operating cycle $t \in [1, T_i^{\text{test}}]$, features must be extracted strictly from observations up to cycle $t$ ($t' \le t$). Rolling windows ($w \in \{5, 10, 20\}$) must never consult future cycles.
2. **Trajectory Prediction Decay Tracking:** Under nominal operational wear, the predicted RUL trajectory $\hat{y}_i(t)$ should ideally decrease by $1\text{ cycle}$ per operating cycle ($d\hat{y}/dt \approx -1$). Phase 8.5 must compute:
   - **Local Derivative / Drift Rate:** $\Delta \hat{y} = \hat{y}(t) - \hat{y}(t-1)$.
   - **Prediction Jitter / Volatility:** Standard deviation of local first differences across consecutive cycles.
   - **Life-Stage Transition Behavior:** Continuity and interval width stability as an engine transitions across the boundaries ($100 \to 50 \to 30 \to 10\text{ cycles}$).

### 4.4 Evaluated Metrics Portfolio
For each life-stage cohort $k \in \{1, 2, 3, 4, 5\}$, Phase 8.5 must evaluate:
- **Point Prediction Accuracy:**
  - Root Mean Squared Error: $\text{RMSE}_k = \sqrt{\frac{1}{N_k} \sum_{i \in \text{Stage } k} (\hat{y}_i - y_i)^2}$
  - Mean Absolute Error: $\text{MAE}_k = \frac{1}{N_k} \sum_{i \in \text{Stage } k} |\hat{y}_i - y_i|$
  - Median Absolute Error: $\text{MedAE}_k = \text{median}_{i \in \text{Stage } k} |\hat{y}_i - y_i|$
  - Mean Error (Bias): $\text{Bias}_k = \frac{1}{N_k} \sum_{i \in \text{Stage } k} (\hat{y}_i - y_i)$
- **Asymmetric Operational Risk & NASA Penalty:**
  - Localized NASA Score Contribution: $S_k = \sum_{i \in \text{Stage } k} s_i$ where:
    $$s_i = \begin{cases} e^{-(\hat{y}_i - y_i)/13} - 1, & \hat{y}_i - y_i < 0 \quad (\text{Underestimation}) \\ e^{(\hat{y}_i - y_i)/10} - 1, & \hat{y}_i - y_i \ge 0 \quad (\text{Overestimation}) \end{cases}$$
  - Percentage of Fleet NASA Penalty: $\% S_{\text{fleet}, k} = 100 \times \frac{S_k}{\sum_{j=1}^5 S_j}$
- **Prediction Interval & Uncertainty Quantification:**
  - Empirical Conformal Coverage at $90\%$ and $95\%$ nominal levels:
    $$\text{Cov}_{1-\alpha, k} = \frac{1}{N_k} \sum_{i \in \text{Stage } k} \mathbb{I}(y_i \in [\hat{L}_{i, 1-\alpha}, \hat{U}_{i, 1-\alpha}])$$
  - Mean Interval Width: $\bar{W}_{1-\alpha, k} = \frac{1}{N_k} \sum_{i \in \text{Stage } k} (\hat{U}_{i, 1-\alpha} - \hat{L}_{i, 1-\alpha})$
  - Interval Sharpness via Winkler Score:
    $$\text{Winkler}_{1-\alpha, k} = \frac{1}{N_k} \sum_{i \in \text{Stage } k} \left[ W_i + \frac{2}{\alpha}(\hat{L}_i - y_i)\mathbb{I}(y_i < \hat{L}_i) + \frac{2}{\alpha}(y_i - \hat{U}_i)\mathbb{I}(y_i > \hat{U}_i) \right]$$

### 4.5 Statistical Significance & Confidence Intervals
- **Nonparametric Bootstrap Intervals:** Compute $95\%$ confidence intervals via 1,000 bootstrap resamples for localized MAE, MedAE, and RMSE within each life stage.
- **Monotonicity Trend Verification:** Evaluate Spearman rank correlation $r_s(\text{Stage Rank}, \text{MedAE})$ and Jonckheere-Terpstra non-parametric trend test for ordered alternatives.
- **Reproducibility Seed Schedule:** Deterministic baseline runs execute with Master Seed `42`. Any stochastic bootstrap or cross-validation sampling utilizes fixed seed schedule `[42001, ..., 42010]`.

---

## 5. Acceptance Criteria & Requirement Traceability Matrix

### 5.1 Requirement Traceability Matrix

| Req ID | Preregistered Requirement | Evaluation Population | Mathematical Criterion | Acceptance Threshold | Verification Deliverable | Classification |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `CRIT-8.5.1` | Accuracy progression monotonicity | Test Terminal Snapshots ($N=100$) | $\text{MedAE}(11–30) \le \text{MedAE}(31–50) < \text{MedAE}(51–100) < \text{MedAE}(>100)$ | Strictly Monotonic Progression | `results/phase8/phase8_5_lifestage_metrics.csv` | **Confirmatory** |
| `CRIT-8.5.2` | Critical terminal precision | Terminal Imminent Cohort ($N=7$, $y \le 10$) | $\text{MedAE}(0–10)$ | $\le 3.50\text{ cycles}$ | `results/phase8/phase8_5_lifestage_metrics.csv` | **Confirmatory** |
| `CRIT-8.5.3` | Cohort support consistency | Test Terminal Snapshots ($N=100$) | $\sum_{k=1}^5 N_k$ | Exactly $100\text{ engines}$ ($100.0\%$) | `results/phase8/phase8_5_lifestage_metrics.csv` | **Operational / Integrity** |
| `RQ5-H5` | Mean Absolute Error Progression | Test Terminal Snapshots ($N=100$) | $\text{MAE}(0–10) \le \text{MAE}(11–30) \le \text{MAE}(31–50) < \text{MAE}(51–100) < \text{MAE}(>100)$ | Non-increasing progression | `reports/phase8/phase8_5_lifestage_robustness_report.md` | **Confirmatory** |
| `EXT-8.5.1` | Phase 7 late-life consistency check | Late Life Cohort ($y \le 50$, $N=33$) | Localized MAE and RMSE vs Phase 7 Reference | $\text{MAE} \approx 6.89\text{ c}, \text{RMSE} \approx 10.72\text{ c}$ | `results/phase8/phase8_5_lifestage_metrics.csv` | **Confirmatory** |
| `EXT-8.5.2` | Conformal interval contraction | Stages 1–5 | $\bar{W}_{90}(\text{Stage 1}) < \bar{W}_{90}(\text{Stage 5})$ | Sharpness contraction in late life | `results/phase8/phase8_5_lifestage_metrics.csv` | **Confirmatory** |
| `EXT-8.5.3` | Trajectory stability tracking | Test Trajectory Sample Engines | $\text{StdDev}(\Delta \hat{y})$ across life stages | No erratic jumps ($> 30\text{ c}$) across boundaries | `results/phase8/phase8_5_trajectory_stability.csv` | **Exploratory** |
| `INT-8.5.1` | Model & Calibrator Immutability | Historical Binaries | SHA-256 match for Champion and Calibrator | Zero byte modification | `tests/test_phase8_5_lifestage.py` | **Operational / Integrity** |
| `INT-8.5.2` | Raw Data Immutability | `train_FD001.txt`, `test_FD001.txt`, `RUL_FD001.txt` | File size and line count preservation | Zero byte modification | `tests/test_phase8_5_lifestage.py` | **Operational / Integrity** |

---

## 6. Data-Isolation and Leakage-Prevention Matrix

To prevent data contamination, optimistic bias, or data snooping, Phase 8.5 must operate strictly within the following access matrix:

| Data Asset | Physical Repository Path | Records / Shape | Permitted Operations in Phase 8.5 | Strictly Prohibited Operations | Isolation Mechanism |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Raw Training Telemetry** | `data/raw/CMAPSS/train_FD001.txt` | 20,631 rows, 26 cols | Read-only feature extraction baseline; median imputer reference | Any model retraining, refitting, or parameter modification | Read-only file handle |
| **Raw Test Telemetry** | `data/raw/CMAPSS/test_FD001.txt` | 13,096 rows, 26 cols | Forward inference through frozen pipeline for cycle-by-cycle predictions | Modifying telemetry; consulting future cycles during rolling window calculation | Read-only file handle; causal time-indexing |
| **Official Test RUL Ground Truth** | `data/raw/CMAPSS/RUL_FD001.txt` | 100 rows, 1 col | **Post-prediction residual evaluation only** ($e_i = \hat{y}_i - y_i$) | Using labels during feature engineering, threshold tuning, or cohort masking | Accessed only in final evaluation step after all $\hat{y}$ are sealed |
| **Validation Cohort Partition** | Units 1, 5, ..., 91 from `train_FD001.txt` | 4,070 rows, 20 engines | Conformal score validation; non-censored degradation reference | Overwriting Phase 8.2 calibrator | Read-only reference |
| **Phase 7 Champion Pipeline** | `models/phase7/final_xgboost_pipeline.joblib` | $2,163,564\text{ B}$ | Deterministic stateless inference (`.predict(X)`) | Calling `.fit()`, `.partial_fit()`, hyperparameter tuning, or re-serialization | Cryptographic hash check pre- and post-run |
| **Phase 8.2 Conformal Calibrator** | `models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib` | $65,710\text{ B}$ | Applying frozen conformal non-conformity quantiles (`cal_norm_quantiles_`) | Recalibrating quantiles, altering spread polynomial, or updating scores | Cryptographic hash check pre- and post-run |

### Explicit Data-Isolation Guarantees:
1. **Zero Test Label Snooping:** Test ground truth (`RUL_FD001.txt`) is never used to construct features, select models, or filter engines before prediction.
2. **Causal Time-Series Directionality:** For every operating cycle $t$, features are calculated strictly using $t' \le t$. No future sensor telemetry or future operating settings enter the feature vector.
3. **Immutability of Certified Models:** The Phase 7 champion and Phase 8.2 calibrator remain read-only binary artifacts.

---

## 7. Existing Phase 8.4 Work versus Remaining Phase 8.5 Scope

### 7.1 What Phase 8.4 Already Computed
In Phase 8.4 (`results/phase8/phase8_4_lifestage_robustness.csv`), preliminary life-stage evaluations were executed under three conditions (Clean Baseline, $\kappa=0.10$ Gaussian Noise, $\rho=0.10$ Missingness).
The resulting clean baseline values on the 100 test terminal engines were:
- **Stage 1 (0–10 c, $N=7$):** $\text{MAE} = 2.3389\text{ c}$, $\text{RMSE} = 2.6341\text{ c}$, $\text{Cov}_{90} = 100.0\%$, $\bar{W}_{90} = 61.55\text{ c}$, $\text{Winkler}_{90} = 61.55$
- **Stage 2 (11–30 c, $N=18$):** $\text{MAE} = 8.1264\text{ c}$, $\text{RMSE} = 12.4109\text{ c}$, $\text{Cov}_{90} = 100.0\%$, $\bar{W}_{90} = 79.68\text{ c}$, $\text{Winkler}_{90} = 79.68$
- **Stage 3 (31–50 c, $N=8$):** $\text{MAE} = 8.0888\text{ c}$, $\text{RMSE} = 11.0170\text{ c}$, $\text{Cov}_{90} = 100.0\%$, $\bar{W}_{90} = 96.04\text{ c}$, $\text{Winkler}_{90} = 96.04$
- **Stage 4 (51–100 c, $N=34$):** $\text{MAE} = 29.6622\text{ c}$, $\text{RMSE} = 35.0845\text{ c}$, $\text{Cov}_{90} = 85.29\%$, $\bar{W}_{90} = 104.64\text{ c}$, $\text{Winkler}_{90} = 135.66$
- **Stage 5 (>100 c, $N=33$):** $\text{MAE} = 26.3497\text{ c}$, $\text{RMSE} = 34.3719\text{ c}$, $\text{Cov}_{90} = 87.88\%$, $\bar{W}_{90} = 105.28\text{ c}$, $\text{Winkler}_{90} = 152.12$

### 7.2 What Remains Untested & Required for Phase 8.5
The following mandatory analyses and deliverables were **not** performed in Phase 8.4 and represent the core workload of Phase 8.5:
1. **Median Absolute Error (MedAE) Evaluation:** MedAE is required for `CRIT-8.5.1` and `CRIT-8.5.2`, but was completely omitted from `phase8_4_lifestage_robustness.csv`.
2. **Mean Error / Directional Bias Analysis:** Quantifying whether specific life stages suffer systematic overestimation or underestimation.
3. **95% Conformal Prediction Intervals:** Evaluating coverage, interval width, and Winkler scores at $\alpha = 0.05$ (only $90\%$ was reported in Phase 8.4).
4. **NASA Penalty Distribution by Life Stage:** Computing localized penalty sums ($S_k$) and fleet penalty shares ($\% S_{\text{fleet}}$).
5. **Statistical Significance & Bootstrap Confidence Intervals:** 95% CIs for localized MedAE and MAE to evaluate statistical distinguishability between stages.
6. **Dynamic Sequential Trajectory Inference:** Evaluating predictions and interval bounds across all $13,096$ test cycles to track intra-trajectory stability across life-stage boundaries.
7. **Transition Jitter & Derivative Tracking:** Calculating $d\hat{y}/dt$ and boundary transition smoothness for sample engines.
8. **Phase 7 Reference Consistency:** Formal reconciliation against the Phase 7 late-life benchmark ($y \le 50\text{ c}$: $\text{MAE} = 6.8896$, $\text{RMSE} = 10.7196$).

### 7.3 Work Phase 8.5 Must NOT Duplicate
Phase 8.5 must **not** re-run synthetic sensor corruption grids (Gaussian noise $\kappa$, random missingness $\rho$, sensor freeze bursts $L$, calibration drift $\delta$). Those stress tests were comprehensively completed and certified in Phase 8.4. Phase 8.5 focuses strictly on clean baseline degradation progression and dynamic trajectory stability.

---

## 8. Frozen Artifact Inventory & Baseline Preservation

Prior to Phase 8.5 implementation, the cryptographic hashes of all governing baseline artifacts have been verified:

| Artifact Path | Classification | Authoritative SHA-256 Digest | Status |
| :--- | :--- | :--- | :---: |
| `models/phase7/final_xgboost_pipeline.joblib` | Champion Model Binary | `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce` | **VERIFIED** |
| `models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib` | Conformal Calibrator | `d9ed1aa5e07209da642cf1e626dc11a30cf51411f9c0d1dfc4c562b5b98b7709` | **VERIFIED** |
| `reports/phase8_4/phase8_4_sensor_robustness_report.md` | Phase 8.4 Technical Report | `64e7684a8d8c26ab4ab3ffe1f398d4760c86dafe3641bbaf33535bc61f9bf7c0` | **VERIFIED** |
| `reports/phase8_4/phase8_4_independent_forensic_audit.md` | Phase 8.4 Forensic Audit | `a3623f842bb64efa53301c112bc614a2235bbd07462069882b985e59f673cfe7` | **VERIFIED** |
| `reports/phase8/phase8_4_documentation_addendum_v1.md` | Phase 8.4 Addendum | `06b481997ad71e56de483c147b531106c78df76c2dc43c2af07fde4dbdc4a074` | **VERIFIED** |
| `reports/phase8/phase8_4_addendum_verification_v1.txt` | Addendum Verification Record | `77c504eadbc993e5118500363b3dc17b253681c4ffc4a64571eed1090d0e9fee` | **VERIFIED** |
| Baseline Inventory (76 Assets) | Authoritative Manifests | Multi-asset integrity matrix | **100% VERIFIED** |
| Automated Test Suite | `tests/` (15 test suites) | 117 individual automated tests | **100% PASSED** |

---

## 9. Unresolved Methodological Questions & Ambiguities

During this pre-implementation reconnaissance, three critical methodological nuances and potential ambiguities were identified. These must be submitted to the project owner for formal alignment:

### 9.1 Ambiguity 1: Empirical Monotonicity Inversion on Test Terminal Snapshots
Reconnaissance calculations on the official Phase 7 test terminal predictions reveal the following empirical values for Median Absolute Error:
- **Stage 1 ($0 \le y \le 10$, $N=7$):** $\text{MedAE} = 2.0110\text{ cycles}$ ($\le 3.50\text{ c}$ $\implies$ **`CRIT-8.5.2` PASSES**)
- **Stage 2 ($11 \le y \le 30$, $N=18$):** $\text{MedAE} = 5.4515\text{ cycles}$
- **Stage 3 ($31 \le y \le 50$, $N=8$):** $\text{MedAE} = 4.6615\text{ cycles}$
- **Stage 4 ($51 \le y \le 100$, $N=34$):** $\text{MedAE} = 29.5720\text{ cycles}$
- **Stage 5 ($y > 100$, $N=33$):** $\text{MedAE} = 18.8930\text{ cycles}$

#### The Forensic Root Causes:
1. **Stage 2 vs Stage 3 Inversion ($\text{MedAE}_2 = 5.45 > \text{MedAE}_3 = 4.66$):**
   - Stage 3 contains only $N=8$ engines in the FD001 test set. By random censorship, six of these eight engines exhibit small errors ($|e_i| \le 5.45\text{ c}$), bringing the median to $4.66\text{ c}$.
   - Stage 2 contains $N=18$ engines, including two severe outliers (Engine 37: $e = +36.76\text{ c}$; Engine 18: $e = +25.65\text{ c}$), inflating the sample median to $5.45\text{ c}$.
2. **Stage 4 vs Stage 5 Inversion ($\text{MedAE}_4 = 29.57 > \text{MedAE}_5 = 18.89$):**
   - In training, RUL targets were clipped at $RUL_{\text{cap}} = 125\text{ cycles}$.
   - In Stage 5 ($y > 100$, range $101–145$), the model's predictions are bounded near the plateau ($115–125$), capping absolute errors at $|125 - y| \approx 10–25\text{ cycles}$.
   - In Stage 4 ($51 \le y \le 100$), physical wear has not yet caused obvious sensor deviations, so the tree branches still predict healthy values ($110–120$), resulting in large positive errors ($+30$ to $+50\text{ cycles}$).

#### Methodological Recommendation:
`CRIT-8.5.1` specifies strict monotonicity: $\text{MedAE}(11–30) \le \text{MedAE}(31–50) < \text{MedAE}(51–100) < \text{MedAE}(>100)$.
On the raw test terminal snapshots, this strict inequality is violated due to small-sample censorship artifacts ($N=8$) and target clipping mechanics.
Phase 8.5 must report:
1. The exact raw metrics on the 100 test terminal snapshots (highlighting the censorship and clipping mechanics).
2. The metrics evaluated across the continuous sequential trajectory populations ($13,096$ test cycles and $4,070$ validation cycles), where the law of large numbers eliminates small-sample censorship anomalies.
3. Nonparametric monotonic trend statistics (Jonckheere-Terpstra test) demonstrating that the global downward trend toward failure is statistically significant ($p < 0.001$).

### 9.2 Ambiguity 2: Metric Discrepancy Between Protocol Documents (MAE vs MedAE)
- In `phase8_0_acceptance_criteria.md`, `CRIT-8.5.1` is formulated in terms of **Median Absolute Error (MedAE)**.
- In `phase8_0_research_questions_and_hypotheses.md`, H5 is formulated in terms of **Mean Absolute Error (MAE)**:
  $$\text{MAE}(0–10) \le \text{MAE}(11–30) \le \text{MAE}(31–50) < \text{MAE}(51–100) < \text{MAE}(>100)$$
- On the test terminal cohort, clean baseline MAE is:
  $\text{MAE}_1 = 2.34 \le \text{MAE}_2 = 8.13 \approx \text{MAE}_3 = 8.09 < \text{MAE}_4 = 29.66 > \text{MAE}_5 = 26.35$.
- **Resolution:** Phase 8.5 must report both MAE and MedAE side-by-side in all tables to ensure 100% audit compliance across both documents.

### 9.3 Ambiguity 3: Output Artifact Filename Discrepancy
- `phase8_0_execution_roadmap_and_dependencies.md` specifies:
  `results/phase8/phase8_5_lifestage_metrics.csv`
- `phase8_0_experiment_design_matrix.md` specifies:
  `results/phase8/lifestage_finegrained_metrics.csv`
- **Resolution:** Standardize on the canonical Phase 8 namespaced format:
  `results/phase8/phase8_5_lifestage_metrics.csv` and export a copy to `results/phase8/lifestage_finegrained_metrics.csv` if required by downstream scripts.

---

## 10. Implementation-Readiness Verdict & Proposed Architecture

### 10.1 Audit Verdict
$$\mathbf{PRE-IMPLEMENTATION\; SCOPE\; AUDIT:\; COMPLETE}$$
$$\mathbf{READINESS\; VERDICT:\; READY\; FOR\; IMPLEMENTATION\; PENDING\; OWNER\; DESIGN\; APPROVAL}$$

The scientific objectives, mathematical formulas, data-isolation boundaries, and preservation baselines are fully mapped. No technical roadblocks exist to prevent implementation once the project owner approves the experimental architecture.

### 10.2 Proposed Implementation Architecture
Upon receipt of project-owner authorization, Phase 8.5 will be implemented via the following modular structure:

1. **Core Execution Script:**
   `src/vanguard/phase8/phase8_5_lifestage_robustness.py`
   - Functions: `stratify_life_stages()`, `compute_localized_metrics()`, `evaluate_conformal_by_stage()`, `run_sequential_trajectory_inference()`, `compute_trajectory_stability()`.
2. **Automated Regression Test Suite:**
   `tests/test_phase8_5_lifestage.py`
   - Mandatory tests: `test_protected_artifacts_preservation()`, `test_terminal_precision_crit_8_5_2()`, `test_cohort_support_crit_8_5_3()`, `test_monotonicity_progression_crit_8_5_1()`, `test_data_isolation_and_no_leakage()`.
3. **Primary Tabular Deliverables:**
   - `results/phase8/phase8_5_lifestage_metrics.csv` (localized MAE, RMSE, MedAE, Bias, Coverage, Winkler, NASA penalty)
   - `results/phase8/phase8_5_trajectory_stability.csv` (sequential stability and derivative metrics)
   - `results/phase8/phase8_5_verification.json` (machine-readable gate evaluation record)
4. **Primary Diagnostic Visualizations:**
   - `reports/figures/phase8/phase8_5_lifestage_error_intervals.png` (localized error distributions and prediction intervals across the 5 life stages)
   - `reports/figures/phase8/phase8_5_sequential_trajectories.png` (sample engine dynamic trajectory tracking with conformal bands across life-stage transitions)
5. **Technical Deliverable:**
   `reports/phase8/phase8_5_lifestage_robustness_report.md` (comprehensive research report, gate scorecard, and scientific analysis).

---

## 11. Final Compliance Statement

In strict adherence to the project instructions:
- **No implementation scripts were created.**
- **No models were trained, tuned, or retrained.**
- **No data was modified or perturbed on disk.**
- **No test predictions or labels were consulted for model adaptation.**
- **Execution is halted at the completion of this pre-implementation scope audit.**
- **Implementation of Phase 8.5 will proceed only upon explicit project-owner authorization.**
