# VANGUARD Phase 8.0 — Master Experimental Protocol & Preregistration

**Project:** VANGUARD: Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS Turbofan Degradation Dataset (FD001)  
**Phase:** Phase 8.0 — Experimental Protocol Design and Preregistration  
**Date:** November 5, 2026  
**Auditor / Lead Scientist:** Senior Machine Learning Research Scientist, Predictive Maintenance Specialist & Statistical Validation Engineer  
**Status:** Protocol Preregistered — Pending Independent Review & Execution Authorization  

---

## 1. Executive Summary & Architectural Context

Following the formal completion and cryptographic certification of Phase 7 (concluded via the Phase 7.1.3 audit reconciliation), the VANGUARD system transitions into **Phase 8: Advanced Operational Validation, Uncertainty Quantification, and Reliability Engineering**.

Phase 7 successfully established that the final XGBoost champion pipeline achieves an official test RMSE of $29.0913\text{ cycles}$, a late-life critical MAE of $6.8896\text{ cycles}$ ($y \le 50$), and satisfies all 38 artifact preservation checksums. However, deterministic point predictions alone are insufficient for safety-critical aerospace deployment. In aviation fleet maintenance, operational decision-makers require:
1. **Calibrated Prediction Intervals**: Provable finite-sample bounds on remaining useful life (RUL) with specified statistical coverage.
2. **Quantified Uncertainty & Heteroscedasticity**: Empirical characterization of prediction error variance across operating cycles.
3. **Sensor Robustness & Fault Tolerance**: Demonstrated resilience against sensor noise, packet loss, frozen signals, calibration drift, and sensor knockouts.
4. **Life-Stage Granularity**: High-resolution performance profiling across distinct operational wear regimes ($0–10, 11–30, 31–50, 51–100, >100\text{ cycles}$).
5. **Asymmetric Failure Risk Management**: Verification that late-life overestimation errors (which induce catastrophic in-flight failures) are strictly controlled.
6. **Unified Reliability Clearance**: A transparent, weighted composite scoring framework (Operational Reliability Index, $\text{ORI} \ge 85.0/100$) determining flight readiness.

**Phase 8.0 establishes the formal preregistered experimental protocol governing this entire research campaign.** In accordance with scientific auditing standards, **no models are trained, no data is perturbed, and no test predictions are generated during Phase 8.0.**

---

## 2. Mathematical Framework & Formal Notation

Let the dataset consist of turbofan engines $i \in \{1, \dots, N\}$. For engine $i$ at cycle $t \in \{1, \dots, T_i\}$, the sensor vector is denoted $x_{i,t} \in \mathbb{R}^{D}$ ($D = 150$ features after rolling temporal transformations).

* **True Remaining Useful Life**:
  $$y_{i,t} = T_i^{\text{fail}} - t$$
  For training engines, $T_i^{\text{fail}}$ is observed directly. For the 100 official test engines, $t = T_i^{\text{test}}$ represents the censored terminal cycle, and $y_i = RUL_i^{\text{ref}}$ is the official target.
* **Point Prediction**:
  $$\hat{y}_{i,t} = f_{\text{champion}}(x_{i,t})$$
* **Prediction Error (Residual)**:
  $$e_{i,t} = y_{i,t} - \hat{y}_{i,t}$$
  * A positive error ($e > 0$, $\hat{y} < y$) denotes **underestimation** (early maintenance removal).
  * A negative error ($e < 0$, $\hat{y} > y$) denotes **overestimation** (delayed maintenance, potential in-flight failure).
* **Conformal Prediction Interval**:
  $$\mathcal{C}_{1-\alpha}(x_i) = \left[ \hat{L}_{i,\alpha}, \hat{U}_{i,\alpha} \right] = \left[ \max\left(0, \hat{y}_i - q_{1-\alpha}\right), \; \hat{y}_i + q_{1-\alpha} \right]$$
  where $q_{1-\alpha}$ is the $(1-\alpha)$ empirical quantile of non-conformity scores computed on the isolated calibration partition.
* **Winkler Interval Score**:
  $$IS_\alpha(L, U, y) = (U - L) + \frac{2}{\alpha}(L - y)\mathbb{I}(y < L) + \frac{2}{\alpha}(y - U)\mathbb{I}(y > U)$$
* **NASA Asymmetric Scoring Function**:
  $$S = \sum_{i=1}^N s_i, \quad s_i = \begin{cases} e^{-(e_i / 13)} - 1, & e_i < 0 \text{ (overestimation)} \\ e^{(e_i / 10)} - 1, & e_i \ge 0 \text{ (underestimation)} \end{cases}$$

---

## 3. Frozen Phase 7 Reference Baseline

All evaluations in Phase 8 are benchmarked against the permanently frozen Phase 7 baseline:

| Metric / Parameter | Full Fleet ($N=100$) | Late-Life Critical ($y \le 50$, $N=33$) |
| :--- | :--- | :--- |
| **Root Mean Squared Error (RMSE)** | $29.091304\text{ cycles}$ | $10.719602\text{ cycles}$ |
| **Mean Absolute Error (MAE)** | $21.054112\text{ cycles}$ | $6.889642\text{ cycles}$ |
| **Median Absolute Error (MedAE)** | $13.437641\text{ cycles}$ | $3.869141\text{ cycles}$ |
| **Coefficient of Determination ($R^2$)**| $0.509920$ | $-0.038459$ |
| **NASA Asymmetric Score ($S$)** | $13164.8957$ | $134.1284$ |
| **Mean Error / Bias ($\bar{e}$)** | $+15.799797\text{ cycles}$ | $+3.884179\text{ cycles}$ |
| **Accuracy $\pm 10\text{ cycles}$** | $42.0\%$ | $81.82\%$ |
| **Accuracy $\pm 20\text{ cycles}$** | $59.0\%$ | $90.91\%$ |
| **Accuracy $\pm 30\text{ cycles}$** | $70.0\%$ | $96.97\%$ |
| **Champion Model Checksum (SHA-256)** | `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce` | — |

---

## 4. Phase 8 Core Experimental Pillars

The Phase 8 research plan is decomposed into seven sequential subphases:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        VANGUARD PHASE 8 EXPERIMENTAL CAMPAIGN                          │
├────────────────────────────────────────────────────────────────────────────────────────┤
│  Phase 8.1: Uncertainty Quantification (UQ)                                            │
│    ├── Normality testing (Shapiro-Wilk, D'Agostino K²)                                 │
│    ├── Heteroscedasticity modeling (Breusch-Pagan, residual variance vs. RUL)          │
│    └── Error profile decomposition (Early-life variance vs. Late-life precision)       │
├────────────────────────────────────────────────────────────────────────────────────────┤
│  Phase 8.2: Prediction Interval Estimation (PIE)                                       │
│    ├── Split-conformal calibration on isolated validation engines                      │
│    ├── Nominal 90% and 95% interval generation with non-negativity clipping             │
│    └── Locally-adaptive conformal scaling via conditional residual estimators          │
├────────────────────────────────────────────────────────────────────────────────────────┤
│  Phase 8.3: Calibration & Sharpness Analysis                                           │
│    ├── Marginal test coverage verification (Target: ≥88% for 90%, ≥93% for 95%)        │
│    ├── Interval efficiency (Sharpness) and Winkler Interval Scoring ($IS_\alpha$)      │
│    └── Miscovered engine forensics and empirical calibration curve mapping             │
├────────────────────────────────────────────────────────────────────────────────────────┤
│  Phase 8.4: Sensor Robustness & Fault Tolerance                                        │
│    ├── In-memory Gaussian noise injection ($\kappa \in \{0.05, 0.10, 0.25, 0.50\}$)   │
│    ├── Random MCAR missingness stress-testing ($\rho \in \{1\%, 5\%, 10\%, 20\%\}$)    │
│    ├── Consecutive sensor freeze bursts ($L \in \{5, 10, 20\text{ cycles}\}$)          │
│    ├── Single-sensor knockout ranking across all 14 informative channels               │
│    └── Linear calibration drift ($\delta \in \{\pm 1\%, \pm 3\%, \pm 5\%\}$)           │
├────────────────────────────────────────────────────────────────────────────────────────┤
│  Phase 8.5: Fine-Grained Engine Life-Stage Robustness                                  │
│    ├── 5-stage operational stratification: 0-10, 11-30, 31-50, 51-100, >100 cycles   │
│    ├── Stage-specific RMSE, MAE, MedAE, coverage, and interval width metrics            │
│    └── Dynamic trajectory stability tracking across life-stage transitions             │
├────────────────────────────────────────────────────────────────────────────────────────┤
│  Phase 8.6: Failure Risk Analysis & Outlier Forensics                                  │
│    ├── Asymmetric error rate evaluation (Dangerous Overestimation vs Underestimation)  │
│    ├── Zero-tolerance audit for severe late-life overestimation ($y \le 30\text{ cyc}$)│
│    └── Root-cause forensic investigations on all severe prediction outliers            │
├────────────────────────────────────────────────────────────────────────────────────────┤
│  Phase 8.7: Final Reliability Synthesis & Deployment Clearance                         │
│    ├── Composite Operational Reliability Index calculation ($\text{ORI} \ge 85.0/100$) │
│    ├── Compilation of cryptographic Phase 8 artifact preservation manifest             │
│    └── Formal aerospace operational deployment clearance recommendation                │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Companion Protocol Documents

This master protocol is supported by seven specialized companion specifications:

1. **[Research Questions & Hypotheses](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_research_questions_and_hypotheses.md)**: Formal articulation of RQ1–RQ7 and testable hypotheses H1–H7.
2. **[Experiment Design Matrix](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_experiment_design_matrix.md)**: Exhaustive 13-dimension preregistration matrix mapping all experimental treatments, parameters, and outputs.
3. **[Dataset & Validation Strategy](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_dataset_and_validation_strategy.md)**: Data provenance, engine isolation protocols, conformal calibration splits, and in-memory perturbation boundaries.
4. **[Statistical Metrics Specification](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_statistical_metrics_specification.md)**: Mathematical definitions of point metrics, interval coverage, sharpness, Winkler score, DOR/EUR, and bootstrap confidence intervals.
5. **[Quantitative Acceptance Criteria](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_acceptance_criteria.md)**: Strict gate criteria (Gates 8.1 through 8.7) governing progression between subphases.
6. **[Artifact Preservation Policy](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_artifact_preservation_policy.md)**: Cryptographic protection rules freezing the 38 historical baseline artifacts and establishing Phase 8 namespaces.
7. **[Execution Roadmap & Dependencies](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_execution_roadmap_and_dependencies.md)**: Step-by-step sequential workflow, dependency DAG, and modular script specifications.
8. **[Risk & Limitation Register](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8/phase8_0_risk_and_limitation_register.md)**: Analysis of statistical risks, time-series exchangeability, sensor collinearity, and open design decisions.

---

## 6. Preregistered Execution Environment

All Phase 8 executions must occur under the identical certified software environment:

* **Python Interpreter**: `Python 3.11.9`
* **Core ML Libraries**: `scikit-learn 1.9.1`, `xgboost 3.2.0`, `lightgbm 4.7.0`, `shap 0.51.0`
* **Scientific Computing**: `numpy 2.4.6`, `pandas 3.1.0`, `scipy 1.17.1`
* **Execution Parameters**: `n_jobs=2`, `random_state=42`
* **Hardware Threading**: Locked to 2 threads for OpenMP deterministic floating-point consistency.

---

## 7. Preregistration Certification & Approval Status

* [x] Complete repository inspection performed.
* [x] All 38 historical artifacts cryptographically verified (0 mismatches).
* [x] Full regression test suite verified (79 passed, 0 failed).
* [x] Mathematical framework and notation formally specified.
* [x] Research questions RQ1–RQ7 and hypotheses H1–H7 preregistered.
* [x] Experiment design matrix (13 dimensions) preregistered.
* [x] Dataset provenance and isolation rules preregistered.
* [x] Conformal calibration dual-track framework established.
* [x] Sensor perturbation parameters locked to in-memory deep copies.
* [x] Acceptance criteria Gates 8.1 through 8.7 quantified.
* [x] Immutability policy and new Phase 8 directory structure defined.
* [x] Execution DAG and modular script specifications finalized.
* [x] Risk register and mitigations preregistered.
* [ ] **Phase 8.0 Protocol Officially Approved by User / Lead Auditor** *(Awaiting Review)*.
