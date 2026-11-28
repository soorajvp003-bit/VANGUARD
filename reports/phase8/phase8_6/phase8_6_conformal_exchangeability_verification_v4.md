# VANGUARD Phase 8.6 — Conformal Exchangeability & Marginal Coverage Verification Report (v4)
## Independent Methodological Audit of the Phase 8.2 Conformal Calibration Architecture

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v4.md`  
**Date:** November 16, 2026 (2026-11-16)  
**Predecessor Documents:**  
* Revision v1: [`phase8_6_conformal_exchangeability_verification.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification.md) (Preserved historical audit record)  
* Revision v2: [`phase8_6_conformal_exchangeability_verification_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v2.md) (Preserved historical audit record)  
* Revision v3: [`phase8_6_conformal_exchangeability_verification_v3.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v3.md) (Preserved historical audit record)  
**Target Document Reviewed:** [`reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md) (Section 2.4)  
**Primary Source Codes & Verified Artifacts Inspected:**  
* Implementation Code: [`src/vanguard/phase8/phase8_2_prediction_intervals.py`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/src/vanguard/phase8/phase8_2_prediction_intervals.py)  
* Phase 8.2 Execution Report: [`reports/phase8/phase8_2_prediction_interval_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_2_prediction_interval_report.md)  
* Phase 8.5 Robustness Report: [`reports/phase8/phase8_5_lifestage_robustness_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_lifestage_robustness_report.md)  
* Frozen Calibrator Binary: [`models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib)  
* Summary & Coverage Tables: [`results/phase8/phase8_2_conformal_summary.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_2_conformal_summary.csv), [`results/phase8/phase8_2_lifestage_coverage.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_2_lifestage_coverage.csv), [`results/phase8/phase8_2_miscovered_engines.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_2_miscovered_engines.csv)  
* Verification Registry: [`results/phase8/phase8_2_verification.json`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_2_verification.json)  
* Automated Regression Test Suite: [`tests/test_phase8_2_pie.py`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/tests/test_phase8_2_pie.py)  
**Lead Auditor & Methodologist:** Senior Conformal Prediction Researcher and Independent Statistical Auditor  
**Audit Mode:** STRICTLY READ-ONLY & DOCUMENTATION-ONLY PRECISION CORRECTION  
**Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Authorization:** **STRICTLY UNAUTHORIZED**

---

## 1. Executive Summary & Authoritative Audit Determination

This forensic audit report delivers Revision v4 of the **Phase 8.2 Conformal Exchangeability & Marginal Coverage Verification Report**, resolving statistical precision nuances regarding effective information content, engine independence assumptions, lower-bound clipping mechanics, and calibration versus evaluation sampling designs.

### Final Methodological Verdict:
$$\Large \textbf{JUSTIFIED WITH QUALIFICATIONS}$$

### Summary of Revision v4 Statistical Corrections:
1. **Effective Information Content Statement:** Replaced the categorical assertion that within-engine dependence necessarily reduces effective information content below $n = 4,070$ with the standardized formulation:
   > *"The 4,070 observations must not be interpreted as 4,070 independent calibration units. Within-engine temporal dependence and the clustered sampling structure affect the information content of the calibration scores. However, the effective information content for the 95th-percentile non-conformity estimator is not quantified by this audit and cannot be assigned a numerical value without additional methodological assumptions and analysis."*
   No numerical effective sample size or intra-cluster correlation estimate is invented.
2. **Engine Independence as a Sampling Assumption:** Explicitly distinguishes $K = 20\text{ distinct physical engine clusters}$ from engine-level independence. Formally notes that cross-engine independence is an analytical sampling and modeling assumption, and refrains from asserting that zero cross-engine covariance has been empirically demonstrated.
3. **Lower-Bound Clipping Disambiguation:** Clarifies that while setting $\hat{L}_i = \max(0, \hat{y}_i - q) = 0$ mechanically prevents lower-bound breaches ($y_i < \hat{L}_i$) when true RUL $y_i \ge 0$, it does **not** ensure two-sided interval coverage on its own because the upper-bound condition $y_i \le \hat{U}_i$ must independently hold. Preserves the empirical late-life result of $100.0\%$ ($33/33$) coverage without attributing all coverage solely to lower clipping.
4. **Sampling Design Epistemic Language:** Replaced categorical assertions of proven population inequality with qualified language: explains that calibration samples individual cycles from full run-to-failure trajectories, whereas evaluation samples censored terminal snapshots. Concludes that available evidence **does not establish a common exchangeable calibration/test observation distribution**, without claiming to have mathematically proven exact population distribution inequality.
5. **Coverage Table Clarity:** Preserves strict separate reporting of Split-Conformal 90%, Split-Conformal 95%, Normalized-Conformal 90%, and Normalized-Conformal 95%, ensuring no statement conflates the two interval constructions:
   * *Split-Conformal:* Overall 95% coverage: $96/100$ ($96.0\%$); Late-life ($y \le 50$, $N=33$) coverage: $33/33$ ($100.0\%$).
   * *Normalized-Conformal:* Overall 95% coverage: $92/100$ ($92.0\%$); Late-life ($y \le 50$, $N=33$) 90% coverage: $29/33$ ($87.88\%$); 95% coverage: $31/33$ ($93.94\%$).
   * Retains the four 95% miscovered engines: Units 67, 78, 15, 23.
6. **Protocol Replacement Text:** Formulates exact recommended replacement wording for Section 2.4.1 of the Phase 8.6 Methodological Reconciliation Report v2.

---

## 2. Exhaustive Repository Source Code & Artifact Inspection

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                PHASE 8.2 SOURCE INSPECTION EVIDENCE MATRIX                             │
├────┬─────────────────────────────┬─────────────────────────────────┬───────────────────────────────────┤
│ #  │ Inspection Target           │ Exact File Path                 │ Concrete Repository Finding       │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 1  │ Protocol & Calibration      │ reports/phase8/                 │ Documents split-conformal on      │
│    │ Documentation               │ phase8_2_prediction_interval_   │ 4,070 validation cycles. Cites    │
│    │                             │ report.md                       │ marginal guarantee P(y in C) >=1-α│
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 2  │ Calibration Implementation  │ src/vanguard/phase8/            │ ConformalCalibrator.fit() takes   │
│    │ Code                        │ phase8_2_prediction_intervals.py│ 4,070 cycle arrays. Computes rank │
│    │                             │ (lines 99-111, 175-206)         │ via ceil((n+1)*conf)/n with n=4070│
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 3  │ Calibrator Metadata & State │ models/phase8/auxiliary/        │ Deserialized state contains       │
│    │                             │ phase8_2_conformal_calibrator.  │ cal_scores_raw_ of length 4,070.  │
│    │                             │ joblib                          │ q90=52.6385, q95=63.4277 cycles.  │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 4  │ Validation Partition &      │ reports/tables/                 │ Filtered Phase 6 table yields     │
│    │ Engine Filtering            │ phase6_predictions.csv          │ exactly 20 engines (units 1..91)  │
│    │                             │ (lines 350-364)                 │ spanning 135 to 269 cycles each.  │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 5  │ Non-Conformity Score        │ src/vanguard/phase8/            │ s_i = |y_i - y_hat_i| evaluated   │
│    │ Formula                     │ phase8_2_prediction_intervals.py│ per cycle without temporal or     │
│    │                             │ (line 183)                      │ engine-level weighting.           │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 6  │ Quantile Calculation &      │ src/vanguard/phase8/            │ Conservative finite-sample rank:  │
│    │ Finite-Sample Correction    │ phase8_2_prediction_intervals.py│ ceil((4070+1)*conf) using         │
│    │                             │ (lines 108-110)                 │ method='higher' on 4,070 scores.  │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 7  │ Calibration Unit            │ src/vanguard/phase8/            │ The unit of calibration is the    │
│    │                             │ phase8_2_prediction_intervals.py│ individual flight cycle (1 cycle) │
│    │                             │ (lines 359-368)                 │ flattened across all trajectories.│
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 8  │ Independence Assumption     │ src/vanguard/phase8/            │ Consecutive cycles from the same  │
│    │ Across Cycles               │ phase8_2_prediction_intervals.py│ engine are treated as independent │
│    │                             │ (lines 100-111, 183-189)        │ entries in the non-conformity vec.│
└────┴─────────────────────────────┴─────────────────────────────────┴───────────────────────────────────┘
```

---

## 3. Mathematical & Theoretical Refinement of the Exchangeability Framework

Standard distribution-free split-conformal prediction theory guarantees marginal coverage:
$$\mathbb{P}\left( Y_{n+1} \in \mathcal{C}_{1-\alpha}(X_{n+1}) \right) \ge 1 - \alpha$$
provided that the calibration instances $(X_1, Y_1), \dots, (X_n, Y_n)$ and test instance $(X_{n+1}, Y_{n+1})$ are **exchangeable**.

### 3.1 Disambiguation of Dependence and Exchangeability Concepts
To ensure mathematical precision, the auditor formally delineates the statistical properties relevant to the VANGUARD data architecture:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   STATISTICAL DEPENDENCE TAXONOMY                                      │
├────┬─────────────────────────────┬─────────────────────────────────────────────────────────────────────┤
│ #  │ Statistical Concept         │ Rigorous Mathematical Definition & Application to VANGUARD          │
├────┼─────────────────────────────┼─────────────────────────────────────────────────────────────────────┤
│ 1  │ Independence                │ P(Z_1, ..., Z_n) = ∏ P(Z_i). Stronger than exchangeability;         │
│    │                             │ strictly violated by repeated observations on the same engine.      │
├────┼─────────────────────────────┼─────────────────────────────────────────────────────────────────────┤
│ 2  │ Exchangeability             │ P(Z_1, ..., Z_n) = P(Z_π(1), ..., Z_π(n)) for any permutation π.   │
│    │                             │ Fundamental requirement for standard distribution-free conformal.   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────────────────────────┤
│ 3  │ Temporal Autocorrelation    │ Corr(Z_t, Z_{t+k}) ≠ 0. Autocorrelation alone does not universally  │
│    │                             │ disprove all exchangeable structures (e.g. exchangeable mixtures),  │
│    │                             │ but in fixed time series it induces order-dependent joint laws.     │
├────┼─────────────────────────────┼─────────────────────────────────────────────────────────────────────┤
│ 4  │ Non-Stationarity            │ Marginal distribution P(Z_t) changes with cycle index t. Violates   │
│    │                             │ exchangeability because exchangeable variables must share identical │
│    │                             │ marginal distributions across all permutation positions.            │
├────┼─────────────────────────────┼─────────────────────────────────────────────────────────────────────┤
│ 5  │ Cluster Structure &         │ Observations nested in distinct physical engine clusters (i).       │
│    │ Engine Independence         │ Within-cluster dependence Cov(Z_{i,t}, Z_{i,t'}) ≠ 0 induces intra- │
│    │                             │ cluster correlation. Engine-level independence is a sampling        │
│    │                             │ assumption; exact zero cross-engine covariance is not demonstrated. │
├────┼─────────────────────────────┼─────────────────────────────────────────────────────────────────────┤
│ 6  │ Sampling Mechanism          │ Differing sampling protocols between datasets: run-to-failure cycles│
│    │ Discrepancy                 │ vs. censored terminal snapshots prevent establishing joint exchange.│
└────┴─────────────────────────────┴─────────────────────────────────────────────────────────────────────┘
```

### 3.2 Evaluation of the Calibration/Evaluation Sampling Designs
The auditor concludes that the Phase 8.2 calibration and evaluation designs do **not establish the common exchangeable observation assumption** required by standard marginal conformal theory:
1. **Trajectory Dynamics & Non-Stationarity:**  
   Within an engine, degradation is an irreversible cumulative wear process: sensor noise, degradation dynamics, and residual error variance shift as the engine transitions from healthy early operation to late-stage failure. Permutations across time indices do not leave the joint probability distribution invariant.
2. **Sampling Mechanism Discrepancy:**  
   * *Calibration Sampling Design:* Samples individual cycles uniformly across full **run-to-failure trajectories** (from cycle 1 to failure across 20 validation engines).
   * *Evaluation Sampling Design:* Samples **censored terminal snapshots** (a single cycle per test engine, truncated at an arbitrary operational point before failure).
   * *Auditor Finding:* Rather than claiming to have mathematically proven exact population inequality, the auditor notes that these distinct sampling mechanisms mean the available evidence **does not establish a common exchangeable calibration/test observation distribution**. Consequently, the $95\%$ guarantee cannot be asserted as an established distribution-free mathematical theorem.

---

## 4. Reassessment of Effective Sample Size & Information Content

In small-sample prognostics, evaluating the effective information content of clustered time-series data requires statistical precision:

### 4.1 Statistical Dimensions of the Validation Partition
* **Total Cycle Observations:** Exactly $n = 4,070\text{ flight cycles}$ passed to the calibrator.
* **Distinct Physical Engine Clusters:** Exactly $K = 20\text{ distinct engine clusters}$ (Units 1, 5, 11, 13, 19, 23, 31, 32, 34, 40, 45, 46, 54, 71, 74, 77, 78, 81, 84, 91). Engine-level independence is treated as a modeling/sampling assumption rather than an empirically established property.
* **Unequal Cluster Sizes:** Trajectory lengths vary substantially across validation engines, spanning from $T_{\min} = 135\text{ cycles}$ (Unit 91) to $T_{\max} = 269\text{ cycles}$ (Unit 5), with an average cluster size of $\bar{m} = 203.5\text{ cycles/engine}$.
* **Heterogeneous Within-Engine Dependence:** Serial autocorrelation and error variance are not constant across operating cycles, exhibiting life-stage heteroscedasticity.

### 4.2 Reassessment of Information Content for the Quantile Estimator
The classical survey-sampling design-effect expression:
$$DEFF = 1 + (\bar{m} - 1)\rho_{\text{intra}}, \quad n_{\text{eff}} = \frac{n}{DEFF}$$
is an approximate formula derived primarily for linear **mean estimators** under equal cluster sizes and exchangeable correlation structures.
* **Non-Applicability to Quantile Estimation:** The effective sample size for estimating an extreme distribution quantile (such as the $95\text{th}$ percentile non-conformity threshold $\hat{q}_{0.95}$) is governed by joint tail dependence and temporal clustering of large errors, which is **not established by this mean-oriented design-effect expression alone**.
* **Removal of Unsupported Bounds:** All previous assertions claiming specific numerical bounds on effective sample size (e.g., $n_{\text{eff}} \le 20$ or $20 < n_{\text{eff}} < 4,070$) are formally **retracted**.
* **Authoritative Precision Standard:**
  > *"The 4,070 observations must not be interpreted as 4,070 independent calibration units. Within-engine temporal dependence and the clustered sampling structure affect the information content of the calibration scores. However, the effective information content for the 95th-percentile non-conformity estimator is not quantified by this audit and cannot be assigned a numerical value without additional methodological assumptions and analysis."*

---

## 5. Authoritative Empirical Coverage Reconciliation

An exhaustive reconciliation was performed across all primary Phase 8.2 and Phase 8.5 verification outputs, maintaining strict separation between Split-Conformal and Normalized-Conformal interval constructions:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                              RECONCILED CONFORMAL PREDICTION COVERAGE AUDIT                            │
├─────────┬──────────────────────┬─────────────┬──────────────┬──────────────┬─────────────┬─────────────┤
│ Life    │ Life-Stage Name      │ Engine      │ Split 90%    │ Split 95%    │ Normalized  │ Normalized  │
│ Stage   │ & RUL Boundary       │ Count (N)   │ Empirical Cov│ Empirical Cov│ 90% Emp Cov │ 95% Emp Cov │
├─────────┼──────────────────────┼─────────────┼──────────────┼──────────────┼─────────────┼─────────────┤
│ Stage 1 │ Terminal Imminent    │ N = 7       │ 100.0% (7/7) │ 100.0% (7/7) │ 100.0% (7/7)│ 100.0% (7/7)│
│         │ (0 <= y <= 10)       │             │ Miscov = 0   │ Miscov = 0   │ W90 = 17.60 │ W95 = 20.04 │
├─────────┼──────────────────────┼─────────────┼──────────────┼──────────────┼─────────────┼─────────────┤
│ Stage 2 │ Late Critical        │ N = 18      │ 100.0% (18/18│ 100.0% (18/18│ 83.3% (15/18│ 94.4% (17/18│
│         │ (11 <= y <= 30)      │             │ Miscov = 0   │ Miscov = 0   │ W90 = 26.47 │ W95 = 31.52 │
├─────────┼──────────────────────┼─────────────┼──────────────┼──────────────┼─────────────┼─────────────┤
│ Stage 3 │ Mid-Late Advisory    │ N = 8       │ 100.0% (8/8) │ 100.0% (8/8) │ 87.5% (7/8) │ 87.5% (7/8) │
│         │ (31 <= y <= 50)      │             │ Miscov = 0   │ Miscov = 0   │ W90 = 38.95 │ W95 = 46.60 │
├─────────┼──────────────────────┼─────────────┼──────────────┼──────────────┼─────────────┼─────────────┤
│ Late    │ Combined Late Life   │ N = 33      │ 100.0% (33/33│ 100.0% (33/33│ 87.88% (29/3│ 93.94% (31/3│
│ Life    │ (y <= 50 cycles)     │ (Stages 1-3)│ Miscov = 0   │ Miscov = 0   │ Miscov = 4  │ Miscov = 2  │
├─────────┼──────────────────────┼─────────────┼──────────────┼──────────────┼─────────────┼─────────────┤
│ Stage 4 │ Mid-Life Operational │ N = 34      │ 85.3% (29/34)│ 94.1% (32/34)│ 79.4% (27/34│ 85.3% (29/34│
│         │ (51 <= y <= 100)     │             │ Miscov = 5   │ Miscov = 2   │ W90 = 82.40 │ W95 = 98.59 │
├─────────┼──────────────────────┼─────────────┼──────────────┼──────────────┼─────────────┼─────────────┤
│ Stage 5 │ Early-Life Healthy   │ N = 33      │ 87.9% (29/33)│ 93.9% (31/33)│ 90.9% (30/33│ 97.0% (32/33│
│         │ (y > 100 cycles)     │             │ Miscov = 4   │ Miscov = 2   │ W90 = 108.27│ W95 = 129.55│
├─────────┼──────────────────────┼─────────────┼──────────────┼──────────────┼─────────────┼─────────────┤
│ Full    │ Official Terminal    │ N = 100     │ 91.0% (91/100│ 96.0% (96/100│ 86.0% (86/10│ 92.0% (92/10│
│ Fleet   │ Test Snapshots       │             │ Miscov = 9   │ Miscov = 4   │ Miscov = 14 │ Miscov = 8  │
└─────────┴──────────────────────┴─────────────┴──────────────┴──────────────┴─────────────┴─────────────┘
```

### 5.1 Verification Insights & Coverage Disambiguation
1. **Split-Conformal Empirical Coverage:**  
   * *Overall Fleet ($N=100$):* Exactly **$91.0\%$** ($91/100$) at 90% nominal confidence and **$96.0\%$** ($96/100$) at 95% nominal confidence.
   * *Late Life ($y \le 50$, $N=33$):* Exactly **$100.0\%$** ($33/33$) at both 90% and 95% nominal levels.
2. **Normalized-Conformal Empirical Coverage:**  
   * *Overall Fleet ($N=100$):* Exactly **$86.0\%$** ($86/100$) at 90% nominal confidence and **$92.0\%$** ($92/100$) at 95% nominal confidence.
   * *Late Life ($y \le 50$, $N=33$):* Exactly **$87.88\%$** ($29/33$, $4$ miscovered) at 90% nominal confidence, and **$93.94\%$** ($31/33$, $2$ miscovered) at 95% nominal confidence.
3. **Lower-Bound Clipping Interpretation:**  
   * The calibrator constructs intervals as $\hat{L}_i = \max(0, \hat{y}_i - \hat{q})$ and $\hat{U}_i = \hat{y}_i + \hat{q}$.
   * Complete two-sided interval coverage requires **both** $\hat{L}_i \le y_i$ and $y_i \le \hat{U}_i$.
   * When $\hat{y}_i \le \hat{q}$, clipping sets $\hat{L}_i = 0$. Because physical $y_i \ge 0$, lower-bound breaches ($y_i < \hat{L}_i$) are mechanically prevented.
   * **Crucial Disambiguation:** Setting $\hat{L}_i = 0$ does **not** guarantee complete two-sided interval coverage because the upper-bound condition ($y_i \le \hat{U}_i$) must also hold. In the late-life cohort ($N=33$), both conditions were satisfied across all 33 engines. The auditor does **not** attribute all $100\%$ coverage solely to lower clipping.
4. **Miscovered Engines at 95% Confidence (Split-Conformal):**  
   Exactly 4 engines breached the 95% Split-Conformal interval: Unit 67 ($y=71$), Unit 78 ($y=72$), Unit 15 ($y=123$), and Unit 23 ($y=137$). All 4 occurred in Stages 4 and 5; all 4 were lower breaches driven by overestimation. Zero breaches occurred in Stages 1, 2, or 3.

---

## 6. Disambiguation of Conformal Coverage Dimensions

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                              DISAMBIGUATION OF CONFORMAL COVERAGE DIMENSIONS                           │
├────┬─────────────────────────────┬─────────────────────────────────┬───────────────────────────────────┤
│ #  │ Coverage Dimension          │ Mathematical / Operational Scope│ Status in VANGUARD Phase 8.2      │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 1  │ Theoretical Conformal       │ P(y in C) >= 1 - α proven by    │ UNJUSTIFIED AS THEOREM:           │
│    │ Coverage Under Assumptions  │ exchangeability theorem.        │ Exchangeability not established   │
│    │                             │                                 │ due to trajectory dynamics/shift. │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 2  │ Empirical Coverage on       │ Observed test proportion:       │ VERIFIED & COMPLIANT:             │
│    │ Evaluation Population       │ (1/100) ∑ 𝕀(y_i in [L_i, U_i])   │ 91.0% at 90% nominal;             │
│    │                             │ on official FD001 test fleet.   │ 96.0% at 95% nominal (Split).     │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 3  │ Conditional Subgroup        │ P(y in C | y in Stage k)        │ EMPIRICALLY HETEROGENEOUS:        │
│    │ Coverage (Life Stages)      │ evaluated conditionally across  │ Stage 1-3: 100.0%; Stage 4: 94.1%;│
│    │                             │ operational life stages.        │ Stage 5: 93.9% (Split 95%).       │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 4  │ Future Deployment           │ Coverage on future airline      │ UNGUARANTEED: Susceptible to      │
│    │ Population Coverage         │ fleets under operating shifts.  │ distribution shift and wear drift.│
└────┴─────────────────────────────┴─────────────────────────────────┴───────────────────────────────────┘
```

---

## 7. Recommended Replacement Wording for Phase 8.6 Protocol

The auditor recommends the following exact text to replace Section 2.4.1 of [`reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md) (presented here for Project Owner determination without directly modifying the governing document):

```markdown
#### 2.4.1 Empirical Context & Assumptions of the Phase 8.2 Calibrator
As documented in reports/phase8/phase8_2_prediction_interval_report.md, the conformal calibrator was constructed via split-conformal inference on the Phase 2 validation partition, pooling n = 4,070 flight cycles across K = 20 distinct validation engine clusters.

The theoretical distribution-free coverage guarantee:
P(y_{n+1} in [L_{0.05}(x_{n+1}), U_{0.05}(x_{n+1})]) >= 1 - α  (95%)
is conditionally dependent upon specific methodological qualifications:
1. Cycle-Level Implementation Structure: The calibrator computes non-conformity quantiles treating the 4,070 cycles as exchangeable observations. It does not implement engine-level or clustered conformal quantile grouping.
2. Exchangeability Qualification: In physical turbofan degradation time-series, pure cycle-level exchangeability is not established because sequential cycles within an engine exhibit non-stationary wear accumulation. Furthermore, the sampling mechanisms differ: calibration samples individual cycles from full run-to-failure trajectories, whereas evaluation samples censored terminal snapshots. Available evidence does not establish a common exchangeable calibration/test observation distribution. Therefore, the 95% coverage claim cannot be asserted as a proven distribution-free mathematical theorem.
3. Empirical Test Fleet Coverage: On the official FD001 terminal test cohort (N = 100 engines), empirical Split-Conformal coverage was verified at 91.0% (91/100 covered, 9 miscovered) at nominal 90% confidence, and 96.0% (96/100 covered, 4 miscovered) at nominal 95% confidence. In the late-life regime (y <= 50 cycles, N = 33 engines), empirical Split-Conformal coverage was 100.0% (33/33 covered), where both lower clipping and upper bounds were satisfied across all 33 engines. For comparison, the auxiliary Normalized-Conformal model achieved 92.0% (92/100 covered) overall 95% coverage, and 29/33 (87.88%) late-life 90% coverage (31/33, 93.94% at 95%).
4. Conditional Subgroup & Deployment Disclaimers: Standard split-conformal inference does not guarantee uniform conditional coverage across arbitrary operational life stages. Furthermore, coverage cannot be guaranteed unconditionally for future deployed fleets subject to operational distribution shift, ambient flight variations, or altered airline maintenance policies.
5. Calibrator Immutability: The serialized calibrator artifact (models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib) remains strictly frozen and immutable; no recalibration is authorized.
```

---

## 8. Cryptographic Asset Integrity & Governance Verification

Live dynamic SHA-256 hashes confirm that all six designated protected repository assets remain byte-for-byte identical to their expected reference digests:

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                               CRYPTOGRAPHIC ASSET INTEGRITY CERTIFICATION                                │
├────────────────────────────────────────────────────────────┬──────────────────────────────────┬──────────┤
│ Artifact Path                                              │ SHA-256 Digest (Verified Live)   │ Status   │
├────────────────────────────────────────────────────────────┼──────────────────────────────────┼──────────┤
│ models/phase7/final_xgboost_pipeline.joblib                │ 9a440c6c5c54cb1c9471368869166c0f │ VERIFIED │
│                                                            │ 037b8e121f54fc5551bb60eaa2a1a6ce │ MATCH    │
├────────────────────────────────────────────────────────────┼──────────────────────────────────┼──────────┤
│ models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib│ d9ed1aa5e07209da642cf1e626dc11a3 │ VERIFIED │
│                                                            │ 0cf51411f9c0d1dfc4c562b5b98b7709 │ MATCH    │
├────────────────────────────────────────────────────────────┼──────────────────────────────────┼──────────┤
│ data/raw/CMAPSS/train_FD001.txt                            │ 963b5e22825b34d8b21c69e1aeb4af3e │ VERIFIED │
│                                                            │ 647050eb672ee8834ba4b5d91d2de0f8 │ MATCH    │
├────────────────────────────────────────────────────────────┼──────────────────────────────────┼──────────┤
│ data/raw/CMAPSS/test_FD001.txt                             │ 3cda7109ce17bafb5443f2ac926cfcf8 │ VERIFIED │
│                                                            │ 8154b941b8c4cf95eb55d1ddd6f52851 │ MATCH    │
├────────────────────────────────────────────────────────────┼──────────────────────────────────┼──────────┤
│ data/raw/CMAPSS/RUL_FD001.txt                              │ a19c8ec94931949d0485bdc35118206e │ VERIFIED │
│                                                            │ 9c81c4547b422efb9cf86f4ceddbceca │ MATCH    │
├────────────────────────────────────────────────────────────┼──────────────────────────────────┼──────────┤
│ results/phase8/phase8_5_sealed_test_predictions.csv        │ f3d386967df331b2eed391854d710098 │ VERIFIED │
│                                                            │ 94d22eebe4b6f432035b05776f31eadb │ MATCH    │
└────────────────────────────────────────────────────────────┴──────────────────────────────────┴──────────┘
```

The audit team certifies:
* **Documentation-Only Revision:** No model inference, prediction generation, or metric recalculation occurred.
* **Calibrator Immutability Preserved:** The calibrator artifact remains frozen.
* **Protected Artifacts Untouched:** Models, datasets, and sealed predictions remain strictly unmodified.
* **Preregistrations Sealed:** Phase 8.0 documents remain unaltered.
* **Phase 9 Inactive:** Phase 9 remains a prospective proposal only.

---

## 9. Current Milestone Status

**`PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`**

*Implementation (`src/vanguard/phase8/phase8_6_failure_risk.py`) and experimental execution remain strictly unauthorized until the Project Owner formally reviews and signs the decision register.*
