# VANGUARD Phase 8.0 — Methodological Risk & Limitation Register

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 8.0 (Experimental Protocol Design & Preregistration)  
**Date:** November 5, 2026  
**Auditor / Lead Scientist:** Senior Machine Learning Research Scientist & Statistical Validation Engineer  

---

## 1. Executive Summary

This register identifies, classifies, and establishes mitigations for potential methodological risks, theoretical limitations, and operational vulnerabilities inherent in the **Phase 8 experimental protocol**.

Preregistering these risks prevents post-hoc rationalizations, guarantees statistical validity, and ensures that all empirical findings are interpreted within defensible scientific bounds.

---

## 2. Risk Classification Matrix

| Risk ID | Risk Domain | Severity | Probability | Impact on Deployment | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `RISK-01` | Small Sample Size in Conformal Calibration | Moderate | High | Potential undercoverage or wide intervals | Mitigated |
| `RISK-02` | Autocorrelation & Time-Series Exchangeability | High | High | Violation of standard IID conformal guarantees | Mitigated |
| `RISK-03` | Sensor Collinearity Masking Fault Sensitivity | Moderate | Moderate | Underestimation of single-sensor degradation risk | Mitigated |
| `RISK-04` | Plateau Truncation & Early-Life Target Ambiguity | Moderate | High | Inflated overall RMSE masking high late-life precision | Mitigated |
| `RISK-05` | Asymmetric Penalty Divergence (Symmetric Loss) | High | High | Premature failure vs. unscheduled maintenance trade-off | Mitigated |
| `RISK-06` | In-Memory Perturbation Leakage to Artifacts | Critical | Low | Corruption of baseline benchmark files | Prevented |
| `RISK-07` | Numerical Instability in Multi-Threaded Inference | Low | Low | Non-reproducible predictions across environments | Prevented |

---

## 3. Detailed Risk Analysis & Mitigation Strategies

### RISK-01: Finite Sample Size on Conformal Calibration

* **Description**: The Phase 2 development split designated 20 engines for validation ($N_{\text{val,eng}} = 20$, containing 4,070 trajectory cycles). In standard split-conformal prediction, if calibration is performed exclusively on the 20 terminal points, the effective sample size $n = 20$ yields wide confidence intervals on the quantile estimate, where the conformal quantile index:
  $$p = \frac{\lceil (n+1)(1-\alpha) \rceil}{n} = \frac{\lceil 21 \times 0.90 \rceil}{20} = \frac{19}{20} = 0.95$$
  This coarse discretization can induce conservative over-coverage or excessive interval width.
* **Mitigation Strategy**:
  1. **Dual-Track Preregistration**:
     * *Track A (Primary Inductive Split-Conformal)*: Utilizes the 20 held-out validation engines. Employs trajectory-level residual pooling with Bonferroni correction or clustered engine-level quantiles to boost statistical power while preserving zero-training-leakage.
     * *Track B (Grouped Cross-Validation+ / CV+)*: Fits 5 fold models across the 80 development engines, yielding $N = 80$ out-of-fold terminal non-conformity scores, providing fine-grained quantile resolution.
  2. **Strict Test Isolation**: Under no circumstances will test engines ($N=100$) be used to fit or tune calibration parameters.

---

### RISK-02: Autocorrelation & Exchangeability Violations in Degradation Trajectories

* **Description**: Standard conformal prediction guarantees finite-sample marginal coverage under the assumption that calibration and test data points are **exchangeable** (independent and identically distributed). In turbofan run-to-failure trajectories:
  * Successive cycles within an engine ($t, t+1, t+2$) exhibit strong temporal autocorrelation.
  * Late-life cycles are structurally non-exchangeable with early-life cycles due to irreversible wear.
* **Mitigation Strategy**:
  1. **Engine-Level Exchangeability**: The unit of exchangeability is defined at the **engine level**, not the individual operating cycle. In C-MAPSS FD001, distinct engines operate under identical sea-level conditions but with randomized initial wear and manufacturing tolerances, satisfying engine-level exchangeability.
  2. **Terminal Point Evaluation**: The primary benchmark evaluation is conducted on the 100 test terminal cutoffs, where each observation represents an independent, distinct engine unit.
  3. **Trajectory-Level Worst-Case Coverage**: For intra-trajectory monitoring, simultaneous prediction bands will be evaluated using engine-maximum non-conformity scores ($s_i^{\max} = \max_{t} |y_{i,t} - \hat{y}_{i,t}|$).

---

### RISK-03: Sensor Collinearity Masking Fault Sensitivity

* **Description**: Several C-MAPSS sensors measure thermodynamically coupled parameters (e.g., total temperatures `sensor_4`, `sensor_11`, and `sensor_15` all increase monotonically during high-pressure turbine degradation; spool speeds `sensor_9` and `sensor_14` track each other). In Experiment 8.4, perturbing a single sensor (e.g., adding noise or setting to mean) might show minimal RMSE degradation because the ensemble seamlessly routes predictions through collinear companion sensors.
* **Mitigation Strategy**:
  1. **Comprehensive Knockout Hierarchy**:
     * Test single-sensor knockout across all 14 informative features.
     * Test **subsystem-level grouped knockouts**:
       * Temperature subsystem (`sensor_2, sensor_3, sensor_4, sensor_11, sensor_15, sensor_17`).
       * Pressure subsystem (`sensor_7, sensor_8, sensor_12, sensor_13, sensor_20, sensor_21`).
       * Speed subsystem (`sensor_9, sensor_14`).
  2. **Cross-Validation with SHAP and Permutation**: Sensitivity rankings will be directly benchmarked against Phase 7 SHAP global importance values to identify genuine robustness vs. collinear substitution.

---

### RISK-04: Target Truncation & Early-Life Overestimation Artifacts

* **Description**: The training target is uncapped linear RUL ($y_i(t) = T_i - t$), while the test reference labels are censored terminal RUL values. In early engine life ($y > 125\text{ cycles}$), physical degradation is undetectable by sensors. Machine learning models inherently suffer high variance in this regime. If metrics are reported only in aggregate, early-life variance dominates the overall RMSE ($29.091\text{ cycles}$), obscuring the outstanding precision achieved in late-life operational regimes ($6.890\text{ cycles}$).
* **Mitigation Strategy**:
  1. **Preregistered 5-Stage Life Stratification**:
     * The evaluation is decoupled into five distinct life windows ($0–10, 11–30, 31–50, 51–100, >100\text{ cycles}$).
  2. **Separate Metric Reporting**: All metrics (RMSE, MAE, Coverage, Sharpness, Winkler Score) must be reported separately per stratum.
  3. **Operational Weighting**: Failure risk and safety decisions are anchored to the late-life critical stages ($y \le 50\text{ cycles}$), where physical wear is sensor-observable.

---

### RISK-05: Asymmetric Penalty Divergence (Symmetric Loss vs. Asymmetric Risk)

* **Description**: The XGBoost champion model was optimized under Mean Squared Error (a symmetric $L_2$ loss). In aviation operations, an **overestimation error** ($\hat{y} > y$, predicting the engine has more life than it actually does) leads to catastrophic in-flight failure, whereas an **underestimation error** ($\hat{y} < y$) leads only to premature maintenance removal. Evaluating solely with symmetric RMSE/MAE ignores this critical asymmetry.
* **Mitigation Strategy**:
  1. **Mandatory NASA Asymmetric Scoring**: The exponential asymmetric scoring function:
     $$S = \sum_{i=1}^N s_i, \quad s_i = \begin{cases} e^{-(e_i/13)} - 1, & e_i < 0 \text{ (late / overestimation)} \\ e^{(e_i/10)} - 1, & e_i \ge 0 \text{ (early / underestimation)} \end{cases}$$
     must be computed alongside standard error metrics.
  2. **Asymmetric Risk Metrics**: Dangerous Overestimation Rate (DOR) and Excessive Underestimation Rate (EUR) will be tracked across multiple margins ($m \in \{5, 10, 15, 20\}$).
  3. **Zero-Tolerance Safety Gate**: In Gate 8.6, a zero-tolerance threshold is enforced for severe late-life overestimation ($e_i < -20\text{ cycles}$ when $y \le 30\text{ cycles}$).

---

### RISK-06: In-Memory Perturbation Leakage to Physical Datasets

* **Description**: In Experiment 8.4, corrupting sensor features could accidentally overwrite on-disk raw files or processed Parquet files if data frames are modified in-place or saved to existing paths.
* **Mitigation Strategy**:
  1. **Deep-Copy Enforcement**: Perturbation harnesses must operate on `df.copy(deep=True)`.
  2. **Write-Path Quarantine**: Execution scripts are strictly prohibited from writing to `data/`.
  3. **Automated Cryptographic Verification**: The SHA-256 integrity verifier `scripts/verify_phase7_1_2.py` must run immediately before and after Experiment 8.4.

---

### RISK-07: Multi-Threading Discrepancies in Inference

* **Description**: In Phase 7.1.2, it was proven that varying OpenMP thread counts (`n_jobs`) in XGBoost can introduce minor floating-point divergence ($0.0112\text{ cycles}$ RMSE) due to non-associative parallel summation.
* **Mitigation Strategy**:
  1. **Strict Frozen Environment**: All Phase 8 scripts must explicitly enforce `n_jobs=2` and `random_state=42`.
  2. **Deterministic NumPy / SciPy Seeding**: All synthetic noise generators, random missingness masks, and bootstrap resamplers must use explicit random seeds (`seed=42`).

---

## 4. Register of Open Methodological Decisions

Prior to executing Phase 8.1, the research team submits the following open methodological decision for review:

### Decision D-8.0-1: Selection of Primary Conformal Calibration Regime
* **Option A (Inductive Split-Conformal on 20 Held-Out Validation Engines)**:
  * *Pros*: 100% independent calibration data; zero retraining required; utilizes existing frozen Auxiliary Model A predictions.
  * *Cons*: Effective sample size $N_{\text{eng}} = 20$ leads to conservative, wider intervals.
* **Option B (Grouped 5-Fold Cross-Validation+ on 80 Development Engines)**:
  * *Pros*: Effective sample size $N_{\text{eng}} = 80$ yields tighter, highly resolved empirical quantiles.
  * *Cons*: Requires generating out-of-fold predictions using 5 auxiliary fold pipelines (using the identical Phase 6 hyperparameter configuration).
* **Recommendation**: **Adopt Option A as the primary certification baseline** (ensuring absolute data isolation), while computing **Option B as a parallel sensitivity benchmark** in `results/phase8/phase8_2_prediction_intervals.csv`.
