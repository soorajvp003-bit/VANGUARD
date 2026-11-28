# VANGUARD Phase 8.0 — Quantitative Acceptance Criteria & Gate Conditions

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 8.0 (Experimental Protocol Design & Preregistration)  
**Date:** November 5, 2026  
**Auditor / Lead Scientist:** Senior Machine Learning Research Scientist, Predictive Maintenance Specialist & Statistical Validation Engineer  

---

## 1. Overview & Preregistered Gate Architecture

To prevent post-hoc rationalization, subjective qualification, and outcome-dependent goalpost shifts, every subphase in Phase 8 is bounded by **strict, quantifiable acceptance criteria**.

A subphase is certified as **PASSED** only when all mandatory primary criteria are satisfied with verifiable numerical evidence.

```
┌────────────────────────────────────────────────────────────────────────┐
│                   PHASE 8 PROGRESSION GATEWAY SCHEMA                   │
├────────────────────────────────────────────────────────────────────────┤
│  Phase 8.1 (UQ) ──► Phase 8.2 (PIE) ──► Phase 8.3 (Calibration)        │
│          │                                        │                    │
│          ▼                                        ▼                    │
│  Phase 8.4 (Sensor Robustness) ────────► Phase 8.5 (Life-Stage)        │
│          │                                        │                    │
│          ▼                                        ▼                    │
│  Phase 8.6 (Failure Risk) ─────────────► Phase 8.7 (Final Clearance)   │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Preregistered Subphase Gate Criteria

### Gate 8.1 — Uncertainty Quantification (UQ)
* **Objective**: Full characterization of error distributions, heteroscedasticity, and outlier structures.
* **Mandatory Primary Criteria**:
  1. `CRIT-8.1.1`: Shapiro-Wilk test for residual normality executed on all 100 test terminal errors; non-normality documented with exact test statistic $W$ and $p$-value ($p < 0.05$).
  2. `CRIT-8.1.2`: Residual heteroscedasticity across predicted RUL confirmed via Breusch-Pagan or White test at significance level $\alpha = 0.01$.
  3. `CRIT-8.1.3`: Early-life vs. Late-life MAE ratio satisfies:
     $$\frac{\text{MAE}(y > 100)}{\text{MAE}(y \le 50)} \ge 3.0$$
  4. `CRIT-8.1.4`: Error distribution skewness ($S$), kurtosis ($K$), and sample/population standard deviations explicitly tabulated with zero missing entries.

---

### Gate 8.2 — Prediction Interval Estimation (PIE)
* **Objective**: Construction of valid, finite-sample prediction intervals under engine exchangeability.
* **Mandatory Primary Criteria**:
  1. `CRIT-8.2.1`: Conformal prediction calibration executed strictly on designated calibration engines; **zero test labels or test statistics used for non-conformity fitting**.
  2. `CRIT-8.2.2`: Empirical marginal test coverage for nominal $90\%$ confidence ($1 - \alpha = 0.90$) satisfies:
     $$\text{Coverage}_{0.90} \ge 88.0\% \quad (88 \text{ of } 100 \text{ test engines})$$
  3. `CRIT-8.2.3`: Empirical marginal test coverage for nominal $95\%$ confidence ($1 - \alpha = 0.95$) satisfies:
     $$\text{Coverage}_{0.95} \ge 93.0\% \quad (93 \text{ of } 100 \text{ test engines})$$
  4. `CRIT-8.2.4`: Physical lower bound clipping enforced: $\hat{L}_{i,\alpha} \ge 0\text{ cycles}$ for all observations.

---

### Gate 8.3 — Calibration & Sharpness Analysis
* **Objective**: Rigorous verification of interval efficiency, proper scoring, and life-stage coverage stability.
* **Mandatory Primary Criteria**:
  1. `CRIT-8.3.1`: Mean interval width ($\bar{W}$) in the critical late-life window ($y \le 50\text{ cycles}$) is strictly narrower than the overall fleet mean interval width:
     $$\bar{W}_{0.90}(\text{Late Life}) < \bar{W}_{0.90}(\text{Fleet})$$
  2. `CRIT-8.3.2`: Winkler Interval Scores ($IS_{0.90}$ and $IS_{0.95}$) computed and tabulated across all 100 test engines and across stratified life stages.
  3. `CRIT-8.3.3`: Engine-level coverage evaluated across all 100 test units; engines with miscoverage ($y_i \notin [\hat{L}_i, \hat{U}_i]$) cataloged with exact boundary distances.

---

### Gate 8.4 — Sensor Robustness & Fault Tolerance
* **Objective**: Comprehensive stress testing against noise, packet loss, freeze, and calibration drift.
* **Mandatory Primary Criteria**:
  1. `CRIT-8.4.1`: **Immutability Protection**: Zero bytes in `data/raw/CMAPSS/test_FD001.txt` or `train_FD001.txt` modified. All perturbations verified as in-memory transformations.
  2. `CRIT-8.4.2`: Noise Resilience: Under Gaussian noise of amplitude $\kappa = 0.10 \times \sigma_{\text{sensor}}$, test RMSE degradation satisfies:
     $$\% \Delta \text{RMSE} \le 10.0\% \quad (\text{RMSE} \le 32.00\text{ cycles})$$
  3. `CRIT-8.4.3`: Missingness Resilience: Pipeline executes gracefully under random sensor missingness rates of $5\%$, $10\%$, and $20\%$ via the median imputer with zero runtime errors.
  4. `CRIT-8.4.4`: Sensor Ranking Alignment: Single-sensor dropout identifies `sensor_21` and `sensor_4` as the top-2 performance degraders, confirming SHAP and permutation importance findings.

---

### Gate 8.5 — Fine-Grained Engine Life-Stage Robustness
* **Objective**: Fine-grained evaluation across five operational life stages ($0–10$, $11–30$, $31–50$, $51–100$, $>100$).
* **Mandatory Primary Criteria**:
  1. `CRIT-8.5.1`: Accuracy progression monotonicity: Median absolute error decreases monotonically from Early Life to Imminent Failure:
     $$\text{MedAE}(11–30) \le \text{MedAE}(31–50) < \text{MedAE}(51–100) < \text{MedAE}(>100)$$
  2. `CRIT-8.5.2`: Critical Terminal Precision: In the terminal cohort ($0 \le y \le 10\text{ cycles}$), Median Absolute Error satisfies:
     $$\text{MedAE}(0–10) \le 3.50\text{ cycles}$$
  3. `CRIT-8.5.3`: Support consistency: Sum of cohort engine counts equals exactly $N = 100\text{ engines}$ ($100.0\%$).

---

### Gate 8.6 — Failure Risk Analysis & Asymmetric Safety
* **Objective**: Operational hazard quantification and root-cause analysis of catastrophic prediction errors.
* **Mandatory Primary Criteria**:
  1. `CRIT-8.6.1`: Dangerous Overestimation Rate in late life ($y \le 50\text{ cycles}$) with threshold $\tau = 15\text{ cycles}$ satisfies:
     $$\text{DOR}_{15}(\text{Late Life}) \le 6.0\% \quad (\le 2 \text{ engines of } 33)$$
  2. `CRIT-8.6.2`: Upper Bound Breach Near Failure ($y \le 30\text{ cycles}$) at $95\%$ confidence satisfies:
     $$\text{UBBF}_{0.95} = 0.0\% \quad (\text{Zero engines breach below } \hat{L}_{0.95})$$
  3. `CRIT-8.6.3`: Complete forensic multi-sensor trajectory analysis documented for the top-3 worst NASA penalty contributor engines.

---

### Gate 8.7 — Final Reliability Evaluation & Deployment Clearance
* **Objective**: Synthesis of multi-attribute operational reliability and deployment certification.
* **Mandatory Primary Criteria**:
  1. `CRIT-8.7.1`: Multi-Attribute Operational Reliability Index (ORI) satisfies:
     $$\text{ORI} \ge 85.0 / 100.0$$
  2. `CRIT-8.7.2`: Formal Deployment Classification assigned:
     - **LEVEL 2 ADVISORY DISPATCH CERTIFIED** ($\text{ORI} \ge 85.0$)
     - **CONDITIONAL DISPATCH WITH HUMAN-IN-THE-LOOP** ($70.0 \le \text{ORI} < 85.0$)
     - **DISPATCH REJECTED / RETRAINING REQUIRED** ($\text{ORI} < 70.0$)
  3. `CRIT-8.7.3`: Safe Operational Envelope published specifying minimum observation cycle ($t_{\min}$) and maximum permissible sensor missingness rate.

---

## 3. Summary Scorecard Template

| Gateway Milestone | Primary Evaluator | Target Threshold | Required Status |
|---|---|---|:---:|
| **Gate 8.1** | Error Heteroscedasticity Ratio | $\ge 3.0\times$ | MANDATORY |
| **Gate 8.2** | Conformal Test Coverage ($90\%, 95\%$) | $\ge 88.0\%, \ge 93.0\%$ | MANDATORY |
| **Gate 8.3** | Late-Life Sharpness Contraction | $\bar{W}_{\text{late}} < \bar{W}_{\text{fleet}}$ | MANDATORY |
| **Gate 8.4** | Noise Degradation ($\kappa = 0.10\sigma$) | $\% \Delta \text{RMSE} \le 10.0\%$ | MANDATORY |
| **Gate 8.5** | Terminal Cohort Median AE | $\le 3.50\text{ cycles}$ | MANDATORY |
| **Gate 8.6** | Dangerous Overestimation Rate ($\text{DOR}_{15}$) | $\le 6.0\%$ | MANDATORY |
| **Gate 8.7** | Composite Operational Reliability Index | $\ge 85.0 / 100.0$ | MANDATORY |
