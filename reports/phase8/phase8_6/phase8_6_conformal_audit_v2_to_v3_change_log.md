# VANGUARD Phase 8.6 — Conformal Audit v2-to-v3 Change Log
## Statistical Precision Nuances, Sampling Design Corrections, and Protocol Replacement Wording

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_conformal_audit_v2_to_v3_change_log.md`  
**Date:** November 16, 2026 (2026-11-16)  
**Target Document:** [`phase8_6_conformal_exchangeability_verification_v3.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v3.md)  
**Predecessor Document:** [`phase8_6_conformal_exchangeability_verification_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v2.md)  
**Lead Auditor & Methodologist:** Senior Conformal Prediction Researcher and Independent Statistical Auditor  
**Audit Mode:** STRICTLY READ-ONLY & DOCUMENTATION REVISION  
**Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Authorization:** **STRICTLY UNAUTHORIZED**

---

## 1. Overview of Audit Revisions

This document provides a line-by-line audit trail and methodological rationale for all modifications introduced between Revision v2 and Revision v3 of the **Phase 8.2 Conformal Exchangeability & Marginal Coverage Verification Report**.

The revision addresses four core areas of statistical and epistemic precision:
1. Reassessment and mathematical correction of the effective sample size design-effect interpretation.
2. Disambiguation of lower-bound clipping mechanics versus two-sided interval coverage.
3. Replacement of categorical population inequality claims with qualified epistemological sampling design language.
4. Retention of reconciled empirical coverage numbers and provision of exact protocol replacement text.

---

## 2. Itemized Change Log

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                       ITEMIZED v2 TO v3 CHANGE LOG                                     │
├────┬─────────────────────────────┬───────────────────────────────┬─────────────────────────────────────────┤
│ #  │ Affected Section            │ Revision v2 Stance / Phrasing │ Revision v3 Reconciled Standard         │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 1  │ Section 4.1, 4.2            │ Asserted that effective sample│ Refuted that n_eff is established by the│
│    │ Effective Sample Size       │ size satisfies 20 < n_eff     │ mean design-effect formula alone for a  │
│    │ Interpretation              │ < 4,070 based on design effect│ 95th-percentile quantile estimator.     │
│    │                             │ formula n / [1 + (m-1)ρ].     │ Removed 20 < n_eff < 4,070 assertion.   │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 2  │ Section 5.1 (item 3)        │ Implied zero-clipping of lower│ Clarified that L_hat = 0 mechanically   │
│    │ Lower-Bound Clipping        │ bounds mechanically guaranteed│ prevents lower breaches only; two-sided │
│    │ Interpretation              │ 100% late-life interval       │ coverage also requires y <= U_hat. Both │
│    │                             │ coverage.                     │ held empirically on the 33 engines.     │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 3  │ Section 3.1, 3.2            │ Made categorical claims of    │ Qualified language: explained differing │
│    │ Distribution Inequality     │ proven population inequality  │ sampling designs (run-to-failure cycles │
│    │ Epistemological Language    │ (P_cal ≠ P_test).             │ vs censored snapshots); stated evidence │
│    │                             │                               │ does not establish common exchangeability│
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 4  │ Section 5 (Table & Text)    │ Reconciled empirical numbers  │ Preserved all verified coverage numbers,│
│    │ Empirical Coverage Figures  │ present across tables.        │ stage counts, 95% miscovered engines    │
│    │                             │                               │ (67, 78, 15, 23), and late-life 100%.   │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 5  │ Section 7                   │ Draft replacement text for    │ Reconciled exact recommended text for   │
│    │ Protocol Integration Text   │ Section 2.4.1.                │ Section 2.4.1 reflecting v3 precision.  │
└────┴─────────────────────────────┴───────────────────────────────┴─────────────────────────────────────────┘
```

---

## 3. Detailed Methodological Explanations

### 3.1 Effective Sample Size Interpretation
* **Revision v2 Oversight:** In v2, the report presented the survey sampling design-effect formula $n_{\text{eff}} = n / [1 + (\bar{m}-1)\rho_{\text{intra}}]$ and concluded that $20 < n_{\text{eff}} < 4,070$.
* **Statistical Correction in v3:**
  1. The design-effect expression $DEFF = 1 + (\bar{m}-1)\rho_{\text{intra}}$ is an approximate expression derived for **linear mean estimators** under assumptions of equal cluster size and compound symmetric (exchangeable) intra-cluster covariance.
  2. In the Phase 8.2 calibration setup:
     * Cluster sizes are unequal: trajectory lengths vary between $135$ and $269$ cycles across the 20 validation engines (mean $\bar{m} = 203.5$).
     * Within-engine dependence is potentially heterogeneous across operating life stages.
     * The target estimand is the **$95\text{th}$ percentile non-conformity quantile**, not a sample mean. Extreme quantile estimators are governed by tail dependence and temporal clustering of extreme residuals, for which the mean design-effect formula does not provide an established effective sample size.
  3. Consequently, the numerical assertion $20 < n_{\text{eff}} < 4,070$ is formally **retracted**. The auditor refrains from inventing an unverified estimate for $\rho_{\text{intra}}$ or $n_{\text{eff}}$.

### 3.2 Lower-Bound Clipping Disambiguation
* **Revision v2 Oversight:** The v2 text stated that physical lower-bound clipping at zero "mechanically ensured that true RUL was enclosed, yielding $100.0\%$ late-life coverage".
* **Statistical Correction in v3:**
  1. The interval construction is defined as:
     $$\hat{L}_i = \max(0, \hat{y}_i - \hat{q}) \quad \text{and} \quad \hat{U}_i = \hat{y}_i + \hat{q}$$
  2. Complete two-sided interval coverage requires:
     $$\hat{L}_i \le y_i \le \hat{U}_i$$
  3. For engines where $\hat{y}_i \le \hat{q}$, physical lower-bound clipping sets $\hat{L}_i = 0$. Because true RUL is nonnegative ($y_i \ge 0$), this condition mechanically prevents lower-bound breaches ($y_i < \hat{L}_i$).
  4. However, setting $\hat{L}_i = 0$ does **not** ensure two-sided coverage on its own, because the engine could still breach the upper bound ($y_i > \hat{U}_i$).
  5. In the actual evaluation of the 33 late-life engines ($y \le 50$), both conditions were satisfied across all 33 engines ($y_i \ge 0$ and $y_i \le \hat{U}_i$). The auditor preserves the verified empirical finding of $100.0\%$ ($33/33$) coverage, while explicitly not attributing all coverage solely to lower-bound clipping.

### 3.3 Sampling Design Language & Epistemic Humility
* **Revision v2 Oversight:** Revision v2 asserted categorically that $P_{\text{cal}}(X,Y) \ne P_{\text{test}}(X,Y)$, claiming proven population inequality.
* **Epistemological Correction in v3:**
  * In empirical machine learning audits, proving exact distribution inequality between multi-dimensional continuous stochastic processes requires formal non-parametric hypothesis testing on joint distributions.
  * What is factually established from repository evidence is that the **sampling mechanisms differ fundamentally**:
    * Calibration samples all flight cycles across full run-to-failure degradation trajectories.
    * Evaluation samples single censored terminal snapshots at arbitrary operating points before failure.
  * Therefore, the available evidence **does not establish a common exchangeable calibration/test observation distribution**. This properly grounds the methodological finding without making unsupported mathematical claims of proven distribution inequality.

---

## 4. Proposed Protocol Replacement Wording (Section 2.4.1)

The auditor provides the following exact recommended replacement text for Section 2.4.1 of [`reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md) (presented for Project Owner determination without directly modifying the governing document):

```markdown
#### 2.4.1 Empirical Context & Assumptions of the Phase 8.2 Calibrator
As documented in reports/phase8/phase8_2_prediction_interval_report.md, the conformal calibrator was constructed via split-conformal inference on the Phase 2 validation partition, pooling n = 4,070 flight cycles across K = 20 independent validation engines.

The theoretical distribution-free coverage guarantee:
P(y_{n+1} in [L_{0.05}(x_{n+1}), U_{0.05}(x_{n+1})]) >= 1 - α  (95%)
is conditionally dependent upon specific methodological qualifications:
1. Cycle-Level Implementation Structure: The calibrator computes non-conformity quantiles treating the 4,070 cycles as exchangeable observations. It does not implement engine-level or clustered conformal quantile grouping.
2. Exchangeability Qualification: In physical turbofan degradation time-series, pure cycle-level exchangeability is not established because sequential cycles within an engine exhibit non-stationary wear accumulation. Furthermore, the sampling mechanisms differ: calibration samples individual cycles from full run-to-failure trajectories, whereas evaluation samples censored terminal snapshots. Available evidence does not establish a common exchangeable calibration/test observation distribution. Therefore, the 95% coverage claim cannot be asserted as a proven distribution-free mathematical theorem.
3. Empirical Test Fleet Coverage: On the official FD001 terminal test cohort (N = 100 engines), empirical coverage was verified at 91.0% (91/100 covered, 9 miscovered) at nominal 90% confidence, and 96.0% (96/100 covered, 4 miscovered) at nominal 95% confidence. In the late-life regime (y <= 50 cycles, N = 33 engines), empirical coverage was 100.0% (33/33 covered), where both lower clipping and upper bounds were satisfied across all 33 engines.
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
