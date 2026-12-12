# VANGUARD Phase 8.6 — Conformal Exchangeability Audit v1-to-v2 Change Log
## Methodological Refinements, Statistical Precision, and Empirical Coverage Reconciliation

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_conformal_audit_v1_to_v2_change_log.md`  
**Date:** November 16, 2026 (2026-11-16)  
**Target Document:** [`phase8_6_conformal_exchangeability_verification_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v2.md)  
**Predecessor Document:** [`phase8_6_conformal_exchangeability_verification.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification.md)  
**Lead Auditor & Methodologist:** Independent Research Methodologist, Statistical Auditor, and Governance Reviewer  
**Audit Mode:** STRICTLY READ-ONLY & DOCUMENTATION REVISION  
**Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Authorization:** **STRICTLY UNAUTHORIZED**

---

## 1. Overview of Audit Revisions

This document provides a line-by-line audit trail and methodological rationale for all modifications introduced between Revision v1 and Revision v2 of the **Phase 8.2 Conformal Exchangeability & Marginal Coverage Verification Report**.

The revision addresses five primary areas of statistical precision and empirical reconciliation:
1. Reassessment and mathematical correction of the effective sample size interpretation in clustered time-series data.
2. Refinement of the exchangeability argument, separating temporal autocorrelation from physical non-stationarity and population mismatch.
3. Complete forensic reconciliation of empirical coverage claims across Phase 8.2 and Phase 8.5 artifacts, correcting an error in the predecessor text that confused Stage 5 ($y > 100$) with Late Life ($y \le 50$).
4. Rigorous contextualization of the authoritative verdict (`JUSTIFIED WITH QUALIFICATIONS`).
5. Provision of exact recommended replacement wording for Section 2.4.1 of the Phase 8.6 Methodological Reconciliation Report.

---

## 2. Itemized Change Log

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                       ITEMIZED v1 TO v2 CHANGE LOG                                     │
├────┬─────────────────────────────┬───────────────────────────────┬─────────────────────────────────────────┤
│ #  │ Affected Section            │ Revision v1 Stance / Oversight│ Revision v2 Reconciled Standard         │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 1  │ Section 4.2 (Now Sec. 4)    │ Claimed effective sample size │ Refuted claim that n_eff is bounded by  │
│    │ Effective Sample Size       │ is bounded by the number of   │ 20. Disambiguated cycles (4,070),       │
│    │ Interpretation              │ independent engines (N=20).   │ clusters (20), intra-cluster correlation│
│    │                             │                               │ (ρ), and estimand; showed 20 < n_eff    │
│    │                             │                               │ < 4070 without inventing an estimate.   │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 2  │ Section 3.1, 4.1, 4.2       │ Implied autocorrelation alone │ Formulated formal taxonomy separating   │
│    │ Exchangeability Argument    │ universally disproves         │ independence, exchangeability, autocorr-│
│    │ Mathematical Refinement     │ exchangeability.              │ elation, non-stationarity, clustering,  │
│    │                             │                               │ and distributional shift. Grounded fail-│
│    │                             │                               │ ure in non-stationarity and pop. shift. │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 3  │ Section 5.1 (Now Sec. 5)    │ Reported late-life (y <= 50)  │ Corrected reporting error. In primary   │
│    │ Empirical Coverage          │ coverage as 87.88% (29/33)    │ Split-Conformal, late-life (y <= 50,    │
│    │ Claims Reconciliation       │ at 90% confidence.            │ N=33) coverage was 100.0% (33/33).      │
│    │                             │                               │ 87.88% was Stage 5 (y > 100, N=33).     │
│    │                             │                               │ Reconciled Split vs Normalized Conformal│
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 4  │ Section 1, 8                │ Concluded verdict without     │ Re-evaluated and affirmed verdict:      │
│    │ Methodological Verdict      │ separating implementation     │ JUSTIFIED WITH QUALIFICATIONS. Rigorous-│
│    │ Refinement                  │ correctness from theoretical  │ ly delineated implementation fidelity,  │
│    │                             │ assumption establishment.     │ empirical success, and theoretical gap. │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 5  │ Section 7 (New)             │ No explicit replacement text  │ Formulated exact recommended replacement│
│    │ Protocol Integration        │ provided for governing        │ wording for Section 2.4.1 of the        │
│    │ Recommended Wording         │ report v2 Section 2.4.1.      │ Methodological Reconciliation Report v2.│
└────┴─────────────────────────────┴─────────────────────────────────────────┴─────────────────────────┘
```

---

## 3. Detailed Methodological Explanations

### 3.1 Effective Sample Size Interpretation
* **Revision v1 Oversight:** The v1 text stated: *"The effective sample size is bounded by the number of independent engines ($N=20$), not the number of cycles ($n=4,070$)."*
* **Statistical Correction in v2:** This statement conflated the number of primary sampling clusters ($K=20$) with the effective sample size under clustered dependence. In statistical sampling theory, the design effect is governed by:
  $$DEFF = 1 + (\bar{m} - 1)\rho_{\text{intra}}$$
  $$n_{\text{eff}} = \frac{n}{DEFF} = \frac{4,070}{1 + (203.5 - 1)\rho_{\text{intra}}}$$
  The effective sample size equals $20$ only if $\rho_{\text{intra}} = 1$ (complete redundancy of errors across all flight cycles of an engine). Because error residuals fluctuate over hundreds of cycles, $\rho_{\text{intra}} < 1$, meaning $n_{\text{eff}} > 20$. Conversely, because cycles are dependent, $\rho_{\text{intra}} > 0$, meaning $n_{\text{eff}} < 4,070$. The auditor formally disclaims inventing an unverified point estimate for $n_{\text{eff}}$, noting that effective information depends on the correlation decay and the specific quantile estimand.

### 3.2 Refinement of the Exchangeability Argument
* **Revision v1 Oversight:** The v1 text asserted that autocorrelation alone disproved exchangeability.
* **Mathematical Refinement in v2:** While temporal autocorrelation in a fixed time-series $\{Z_t\}_{t=1}^T$ creates an order-dependent joint distribution that violates permutation invariance, autocorrelation alone does not universally rule out all exchangeable processes (e.g., exchangeable Gaussian mixtures can exhibit non-zero pairwise correlation). In Phase 8.2, exchangeability fails due to two rigorous mathematical mechanisms:
  1. *Physical Non-Stationarity:* Degradation is an irreversible wear process. The marginal distribution $P(Z_{i,t})$ changes with cycle index $t$ as the engine approaches failure (heteroscedasticity and variance growth). Exchangeable variables must have identical marginal distributions.
  2. *Calibration vs. Test Sampling Mismatch (Distributional Shift):* The calibration sequence $Z_1, \dots, Z_{4070}$ was sampled uniformly across all run-to-failure cycles (from healthy start to failure). The evaluation instances $Z_{n+1}$ were sampled from censored terminal snapshots (which have an arbitrary operational truncation distribution). Because $P_{\text{cal}}(X, Y) \ne P_{\text{test}}(X, Y)$, calibration and test observations do not share a common exchangeable distribution.

### 3.3 Empirical Coverage Reconciliation
* **Revision v1 Oversight:** In Section 5.1 of v1, the text stated that late-life empirical coverage at 90% confidence was $87.88\%$ ($29/33$).
* **Correction in v2:** Inspection of `results/phase8/phase8_2_lifestage_coverage.csv` and `reports/phase8/phase8_2_prediction_interval_report.md` revealed that $87.88\%$ ($29/33$) was the coverage for **Stage 5 ($y > 100$, $N=33$)**. For the primary Split-Conformal calibrator, **Late Life ($y \le 50$, $N=33$) achieved $100.0\%$ empirical coverage ($33/33$)** at both 90% and 95% nominal confidence.
* **Disambiguation of Conformal Calibrators:** The audit reconciled the apparent differences between Phase 8.2 and Phase 8.5:
  * Phase 8.2 Primary was **Standard Split-Conformal**, which applies a constant quantile ($\hat{q}_{0.95} = 63.43\text{ c}$) across all predictions. Combined with zero-clipping, this yielded $100.0\%$ coverage in late life ($y \le 50$) and $96.0\%$ overall fleet coverage.
  * Phase 8.5 evaluated **Normalized Conformal**, where interval widths scale adaptively with predicted RUL ($\hat{\sigma}(x) = \max(5.0, 0.1911\hat{y} + 1.2648)$). This produced much narrower intervals in late life (Stage 1 mean width $20.04\text{ c}$), resulting in lower empirical coverage in Stage 2 ($94.44\%$) and Stage 3 ($87.5\%$).

### 3.4 Refinement of the Final Methodological Verdict
* **Evaluation:** The original verdict **`JUSTIFIED WITH QUALIFICATIONS`** was reviewed and determined to remain fully appropriate.
* **Justification:**
  * *Code Implementation:* Verified as 100% faithful to the documented split-conformal formula.
  * *Empirical Performance:* Confirmed as meeting nominal coverage targets on the FD001 test fleet ($91.0\%$ at 90%, $96.0\%$ at 95%).
  * *Theoretical Foundation:* Formally qualified because cycle-level exchangeability does not hold in physical trajectory data, meaning coverage is an empirical benchmark result rather than a distribution-free mathematical certainty.

---

## 4. Proposed Protocol Replacement Wording (Section 2.4.1)

To integrate these audit findings into the Phase 8.6 protocol governance, the auditor provides the following recommended replacement text for Section 2.4.1 of [`reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md) (presented here for Project Owner review without modifying that governing document directly):

```markdown
#### 2.4.1 Empirical Context & Assumptions of the Phase 8.2 Calibrator
As documented in reports/phase8/phase8_2_prediction_interval_report.md, the conformal calibrator was constructed via split-conformal inference on the Phase 2 validation partition, pooling n = 4,070 flight cycles across K = 20 independent validation engines.

The theoretical distribution-free coverage guarantee:
P(y_{n+1} in [L_{0.05}(x_{n+1}), U_{0.05}(x_{n+1})]) >= 1 - α  (95%)
is conditionally dependent upon specific methodological qualifications:
1. Cycle-Level Implementation Structure: The calibrator computes non-conformity quantiles treating the 4,070 cycles as exchangeable observations. It does not implement engine-level or clustered conformal quantile grouping.
2. Exchangeability Qualification: In physical turbofan degradation time-series, pure cycle-level exchangeability is not established because sequential cycles within an engine exhibit non-stationary wear accumulation. Furthermore, a structural sampling mismatch exists between calibration (full run-to-failure cycles) and evaluation (censored terminal snapshots). Therefore, the 95% coverage claim cannot be asserted as a proven distribution-free mathematical theorem.
3. Empirical Test Fleet Coverage: On the official FD001 terminal test cohort (N = 100 engines), empirical coverage was verified at 91.0% (91/100 covered, 9 miscovered) at nominal 90% confidence, and 96.0% (96/100 covered, 4 miscovered) at nominal 95% confidence. In the late-life regime (y <= 50 cycles, N = 33 engines), empirical coverage was 100.0% (33/33 covered), partly aided by physical lower-bound clipping at zero.
4. Conditional Subgroup & Deployment Disclaimers: Standard split-conformal inference does not guarantee uniform conditional coverage across arbitrary operational life stages. Furthermore, coverage cannot be guaranteed unconditionally for future deployed fleets subject to operational distribution shift, ambient flight variations, or altered airline maintenance policies.
5. Calibrator Immutability: The serialized calibrator artifact (models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib) remains strictly frozen and immutable; no recalibration is authorized.
```

---

## 5. Summary of Governance Boundaries & Verification Record

The audit team certifies that:
1. **Documentation-Only Action:** All work was strictly restricted to documentation correction and verification reporting.
2. **Zero Code Implemented or Executed:** No Python scripts for Phase 8.6 were written, modified, or executed.
3. **Zero Model Inference Performed:** No model scoring, feature extraction, or prediction calculations occurred.
4. **Zero Protected Artifacts Modified:** All six designated protected repository assets remain byte-for-byte identical to their expected reference digests:
   * `models/phase7/final_xgboost_pipeline.joblib`: `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce`
   * `models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib`: `d9ed1aa5e07209da642cf1e626dc11a30cf51411f9c0d1dfc4c562b5b98b7709`
   * `data/raw/CMAPSS/train_FD001.txt`: `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8`
   * `data/raw/CMAPSS/test_FD001.txt`: `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851`
   * `data/raw/CMAPSS/RUL_FD001.txt`: `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca`
   * `results/phase8/phase8_5_sealed_test_predictions.csv`: `f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb`
5. **No Preregistration Changes:** Phase 8.0 preregistration documents remain sealed.
6. **No Phase 9 Activity:** Phase 9 remains a prospective proposal only.
7. **Current Milestone Status:** **`PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`**. Implementation and experiments remain strictly unauthorized.
