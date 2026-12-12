# VANGUARD Phase 8.6 — Conformal Exchangeability & Marginal Coverage Verification Report
## Independent Methodological Audit of the Phase 8.2 Conformal Calibration Architecture

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification.md`  
**Date:** November 16, 2026 (2026-11-16)  
**Target Document Reviewed:** [`reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md) (Section 2.4)  
**Primary Source Codes & Artifacts Inspected:**  
* Implementation Source: [`src/vanguard/phase8/phase8_2_prediction_intervals.py`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/src/vanguard/phase8/phase8_2_prediction_intervals.py)  
* Phase 8.2 Execution Report: [`reports/phase8/phase8_2_prediction_interval_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_2_prediction_interval_report.md)  
* Frozen Calibrator Binary: [`models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib)  
* Verification Registry: [`results/phase8/phase8_2_verification.json`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_2_verification.json)  
* Automated Regression Suite: [`tests/test_phase8_2_pie.py`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/tests/test_phase8_2_pie.py)  
**Lead Auditor & Methodologist:** Independent Research Methodologist, Statistical Auditor, and Governance Reviewer  
**Audit Mode:** STRICTLY READ-ONLY & METHODOLOGICAL VERIFICATION  
**Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Authorization:** **STRICTLY UNAUTHORIZED**

---

## 1. Executive Summary & Audit Determination

This forensic audit report evaluates whether the marginal conformal coverage statement in Section 2.4 of [`phase8_6_methodological_reconciliation_report_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md) is mathematically and methodologically justified by the actual Phase 8.2 calibration design.

### Final Methodological Verdict:
$$\Large \textbf{JUSTIFIED WITH QUALIFICATIONS}$$

### Summary of Authoritative Audit Findings:
1. **Calibration Unit Identification:** The Phase 8.2 calibration procedure strictly utilized the **individual flight cycle** as the calibration unit. It pooled $n = 4,070\text{ cycles}$ from 20 independent validation engines into a single one-dimensional array of non-conformity scores.
2. **Exchangeability Structure Relied Upon:** The procedure relies on **Cycle-Level Exchangeability (Option A)**. The finite-sample quantile formula `rank = int(np.ceil((n + 1) * confidence_level))` explicitly substituted $n = 4,070$ as the number of exchangeable observations.
3. **Violation of Strict Theoretical Exchangeability:** In physical turbofan degradation time-series, cycle-level exchangeability does **not** strictly hold due to:
   * *Temporal Autocorrelation:* Sequential flight cycles within an engine trajectory are serially dependent and non-stationary.
   * *Clustered Sampling Structure:* The $4,070$ cycles originate from only $20$ independent physical clusters (engines).
   * *Population / Conditioning Mismatch:* The calibration set consists of full run-to-failure cycles (uniform progression from healthy to failure), whereas the evaluation set consists of $100$ arbitrarily censored terminal snapshots.
4. **Empirical Validity on Test Fleet:** Despite the theoretical breakdown of pure exchangeability, the empirical test-set coverage observed on the 100 official terminal test engines was $91.0\%$ at nominal $90\%$ confidence and $96.0\%$ at nominal $95\%$ confidence (with $100.0\%$ coverage in the critical late-life regime $y \le 50$).
5. **Epistemic Justification of Report Statement:** The statement in Revision v2 of the reconciliation report is **justified in framing the guarantee as conditional on theoretical assumptions and in disclaiming unconditional deployment coverage**, but **must be qualified** to explicitly record that true cycle-level exchangeability is an idealization that does not strictly hold in physical trajectory data.

---

## 2. Exhaustive Repository Source Code & Artifact Inspection

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                PHASE 8.2 SOURCE INSPECTION EVIDENCE MATRIX                             │
├────┬─────────────────────────────┬─────────────────────────────────┬───────────────────────────────────┤
│ #  │ Inspection Target           │ Exact File Path                 │ Concrete Repository Finding       │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 1  │ Protocol & Report           │ reports/phase8/                 │ Documents split-conformal on      │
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

## 3. Analysis of the Calibration Unit & Exchangeability Structure

### 3.1 Determination of Exchangeability Structure
Standard conformal prediction theory (Vovk et al. 2005; Lei et al. 2018; Angelopoulos & Bates 2021) establishes that a distribution-free coverage guarantee:
$$\mathbb{P}\left( Y_{n+1} \in \mathcal{C}_{1-\alpha}(X_{n+1}) \right) \ge 1 - \alpha$$
requires that the calibration points $(Z_1, \dots, Z_n)$ and the evaluation point $Z_{n+1}$ are **exchangeable random variables** drawn from a common probability distribution.

The auditor evaluated three potential exchangeability structures for Phase 8.2:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                              EXCHANGEABILITY STRUCTURE EVALUATION MATRIX                               │
├──────────────────────┬───────────────────────────────┬─────────────────┬───────────────────────────────┤
│ Candidate Structure  │ Definition in VANGUARD        │ Actual Code Use │ Methodological Validity       │
├──────────────────────┼───────────────────────────────┼─────────────────┼───────────────────────────────┤
│ Option A:            │ Each flight cycle is an       │ YES             │ VIOLATED: Serial temporal     │
│ Cycle-Level          │ independent exchangeable draw │ (n = 4,070 in   │ autocorrelation and run-to-   │
│ Exchangeability      │ from the cycle distribution.  │ quantile calc.) │ failure cluster structure.    │
├──────────────────────┼───────────────────────────────┼─────────────────┼───────────────────────────────┤
│ Option B:            │ Each engine trajectory is an  │ NO              │ UNUSED: Would require n=20    │
│ Engine-Level         │ independent exchangeable draw │ (Calibrator has │ trajectory-level scores;      │
│ Exchangeability      │ from the engine population.   │ 4,070 scores)   │ sample size too small for 95%.│
├──────────────────────┼───────────────────────────────┼─────────────────┼───────────────────────────────┤
│ Option C:            │ Cluster conformal prediction  │ NO              │ UNUSED: No cluster adjustment │
│ Clustered Conformal  │ or group-exchangeable         │ (No cluster id  │ or block-resampling quantile  │
│ Structure            │ exchangeability across units. │ passed to fit)  │ was implemented in Phase 8.2. │
└──────────────────────┴───────────────────────────────┴─────────────────┴───────────────────────────────┘
```

* **Authoritative Determination:** The Phase 8.2 implementation relies strictly on **Option A: Cycle-Level Exchangeability**.
* **Repository Evidence:**
  In [`src/vanguard/phase8/phase8_2_prediction_intervals.py`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/src/vanguard/phase8/phase8_2_prediction_intervals.py) lines 104–110:
  ```python
  s = np.asarray(scores, dtype=float).ravel()
  n = len(s)  # Exactly 4,070
  rank = int(np.ceil((n + 1) * confidence_level))
  quantile_level = min(1.0, rank / n)
  q = float(np.quantile(s, quantile_level, method="higher"))
  ```
  The variable `n` is set directly to `len(abs_err)`, which is $4,070$. The engine identifiers (`unit_number`) are completely discarded prior to quantile estimation.

---

## 4. Mathematical & Theoretical Evaluation of the Marginal Coverage Guarantee

### 4.1 Theoretical Conformal Coverage Under Ideal Assumptions
Under ideal conformal prediction theory:
1. Let $Z_i = (X_i, Y_i)$ for $i = 1, \dots, n$ be calibration samples and $Z_{n+1} = (X_{n+1}, Y_{n+1})$ be a test sample.
2. If $Z_1, \dots, Z_{n+1}$ are exchangeable, then for any symmetric non-conformity function $S_i = s(Z_i)$, the scores $S_1, \dots, S_{n+1}$ are exchangeable real random variables.
3. By exchangeability, the relative rank of $S_{n+1}$ among $\{S_1, \dots, S_{n+1}\}$ is uniformly distributed over $\{1, \dots, n+1\}$.
4. Setting $\hat{q} = S_{(\lceil (n+1)(1-\alpha) \rceil)}$ guarantees that $\mathbb{P}(S_{n+1} \le \hat{q}) \ge 1 - \alpha$.

### 4.2 Why Cycle-Level Exchangeability Fails in Phase 8.2
In the actual VANGUARD repository, cycle-level exchangeability is violated by three distinct physical and structural factors:

#### 1. Temporal Autocorrelation Within Engine Lifetimes
Degradation in NASA C-MAPSS FD001 is a continuous, irreversible thermo-mechanical wear process. Sensor readings at cycle $t+1$ are highly correlated with sensor readings at cycle $t$. Consequently, residual non-conformity scores:
$$s_{i,t} = |y_{i,t} - \hat{y}_{i,t}| \quad \text{and} \quad s_{i, t+1} = |y_{i, t+1} - \hat{y}_{i, t+1}|$$
exhibit strong serial autocorrelation. A joint distribution of $4,070$ serially dependent observations is **not invariant to permutation**; permuting cycles across time destroys the physical trajectory structure.

#### 2. Clustered Multi-Level Structure (20 Physical Engines)
The $4,070$ calibration cycles originate from exactly $20$ physical engines (averaging $203.5\text{ cycles/engine}$). Observations within the same engine share unobserved engine-specific latent degradation rates and manufacturing variations. Treating $4,070$ observations from $20$ clusters as $4,070$ independent calibration draws artificially inflates the nominal degrees of freedom. The effective sample size is bounded by the number of independent engines ($N=20$), not the number of cycles ($n=4,070$).

#### 3. Distributional Shift Between Calibration and Evaluation Units
* **Calibration Sampling Distribution:** The calibration dataset samples **every cycle of run-to-failure engines** (cycles $t = 1 \dots T_i$). This generates a uniform distribution of true RUL values from early life ($y > 100$) down to failure ($y = 0$).
* **Evaluation Sampling Distribution:** The evaluation cohort in [`results/phase7/test_predictions.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase7/test_predictions.csv) consists of **100 terminal snapshots**. Each test engine is truncated at an arbitrary operational point prior to failure. The resulting RUL distribution has an average RUL of $78.08\text{ cycles}$, with only 25 engines in late life ($y \le 30$) and 7 in terminal imminent ($y \le 10$).
* **Consequence:** A test terminal snapshot is **not an exchangeable draw** from the population of all run-to-failure flight cycles.

---

## 5. Disambiguation of Conformal Coverage Dimensions

To ensure complete scientific accuracy in VANGUARD governance, four distinct dimensions of coverage must be formally separated:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                              DISAMBIGUATION OF CONFORMAL COVERAGE DIMENSIONS                           │
├────┬─────────────────────────────┬─────────────────────────────────┬───────────────────────────────────┤
│ #  │ Coverage Dimension          │ Mathematical / Operational Scope│ Status in VANGUARD Phase 8.2      │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 1  │ Theoretical Conformal       │ P(y in C) >= 1 - α proven by    │ NOT STRICTLY APPLICABLE:          │
│    │ Coverage Under Assumptions  │ exchangeability theorem.        │ Exchangeability violated by       │
│    │                             │                                 │ trajectory autocorrelation.       │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 2  │ Empirical Coverage on       │ Observed test proportion:       │ VERIFIED & COMPLIANT:             │
│    │ Evaluation Population       │ (1/100) ∑ 𝕀(y_i in [L_i, U_i])   │ 91.0% at 90% nominal;             │
│    │                             │ on official FD001 test fleet.   │ 96.0% at 95% nominal.             │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 3  │ Conditional Subgroup        │ P(y in C | y in Stage k)        │ EMPIRICALLY HETEROGENEOUS:        │
│    │ Coverage (Life Stages)      │ evaluated conditionally across  │ Stage 1: 100.0% (wide intervals); │
│    │                             │ operational life stages.        │ Stage 4: 90.0%; Stage 5: 93.3%.   │
├────┼─────────────────────────────┼─────────────────────────────────┼───────────────────────────────────┤
│ 4  │ Future Deployment           │ Coverage on future airline      │ UNGUARANTEED: Susceptible to      │
│    │ Population Coverage         │ fleets under operating shifts.  │ distribution shift and wear drift.│
└────┴─────────────────────────────┴─────────────────────────────────┴───────────────────────────────────┘
```

### 5.1 Reconciling the Empirical Success vs. Theoretical Gap
How did Phase 8.2 achieve $96.0\%$ empirical test coverage at nominal $95\%$ if exchangeability was violated?
1. **Conservative Quantile Sizing:** The absolute error non-conformity scores across all $4,070$ validation cycles captured substantial early-life variance ($RMSE_{\text{val}} = 30.31\text{ cycles}$). The resulting finite-sample quantile at $95\%$ was large:
   $$\hat{q}_{0.95} = 63.4277\text{ cycles}$$
2. **Interval Conservatism:** An interval width of $\pm 63.43\text{ cycles}$ (total span $126.85\text{ cycles}$ before zero-clipping) is very wide relative to late-life test engines. In late life ($y \le 50$), the mean true RUL is small, so clipping at zero ($\hat{L} = \max(0, \hat{y} - 63.43)$) combined with a wide upper bound mechanically ensured that true RUL was enclosed, yielding $100.0\%$ late-life coverage.
3. **Epistemic Classification:** The observed coverage on the test set is an **empirical validation benchmark**, not an analytical proof of distribution-free coverage.

---

## 6. Review of the Reconciliation Report v2 Statement

In [`reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md) Section 2.4.1, the report stated:
> *"The mathematical guarantee $\mathbb{P}(y_{n+1} \in [\hat{L}_{0.05}(x_{n+1}), \hat{U}_{0.05}(x_{n+1})]) \ge 1 - \alpha$ is conditionally dependent upon specific theoretical assumptions: 1. Exchangeability: The calibration observations and test observation must be exchangeable draws... 2. Marginal Scope: The 95% coverage guarantee is strictly marginal over the entire joint distribution... 3. Subgroup Non-Uniformity... 4. No Deployment-Population Guarantees... 5. Calibrator Immutability..."*

### Auditor Evaluation of the Statement:
* **Strengths:** The statement in v2 correctly emphasizes that coverage is marginal, disclaims conditional subgroup guarantees, disclaims unconditional deployment coverage, and identifies exchangeability as a prerequisite.
* **Necessary Qualification:** The statement in v2 omitted the crucial finding that **under the actual Phase 8.2 implementation, cycle-level exchangeability does not hold in physical reality**. A reader could infer that the guarantee holds mathematically for the test set because calibration was executed correctly. In reality, treating $4,070$ correlated cycles as exchangeable means the formal distribution-free mathematical theorem does **not** strictly guarantee 95% coverage; the empirical 96% coverage is a sample property of this specific model and test set.

---

## 7. Cryptographic Asset Integrity & Governance Verification

Live dynamic SHA-256 hashes were computed across all six designated protected repository assets. All files match reference digests byte-for-byte:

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

---

## 8. Final Audit Determination & Governance Recommendations

### Authoritative Verdict:
$$\Large \textbf{JUSTIFIED WITH QUALIFICATIONS}$$

### Explicit Methodological Qualifications:
1. **Cycle-Level Assumption Acknowledgment:** The Phase 8.2 calibrator ([`phase8_2_conformal_calibrator.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib)) operates on the premise of **cycle-level exchangeability** ($n = 4,070$).
2. **Violation of Exchangeability:** Due to serial autocorrelation across cycles, engine-level clustering (20 engines), and the distribution shift between run-to-failure validation cycles and censored terminal test snapshots, true mathematical exchangeability does not hold.
3. **Empirical Characterization:** The 95% marginal coverage statement must be framed as an **empirically verified calibration property on the FD001 test fleet** ($96.0\%$ observed), rather than an unconditional, distribution-free mathematical theorem.
4. **Calibrator Preservation:** The calibrator binary remains strictly frozen and immutable; no recalibration is authorized.

---

## 9. Current Milestone Status

**`PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`**

*Implementation (`src/vanguard/phase8/phase8_6_failure_risk.py`) and experimental execution remain strictly unauthorized until the Project Owner formally reviews and signs the decision register.*
