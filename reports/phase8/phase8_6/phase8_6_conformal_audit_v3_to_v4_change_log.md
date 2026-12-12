# VANGUARD Phase 8.6 — Conformal Audit v3-to-v4 Change Log
## Effective Information Content Standardization, Engine Independence Assumption Delineation, and Coverage Table Separation

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_conformal_audit_v3_to_v4_change_log.md`  
**Date:** November 16, 2026 (2026-11-16)  
**Target Document:** [`phase8_6_conformal_exchangeability_verification_v4.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v4.md)  
**Predecessor Document:** [`phase8_6_conformal_exchangeability_verification_v3.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v3.md)  
**Lead Auditor & Methodologist:** Senior Conformal Prediction Researcher and Independent Statistical Auditor  
**Audit Mode:** STRICTLY READ-ONLY & DOCUMENTATION-ONLY PRECISION CORRECTION  
**Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Authorization:** **STRICTLY UNAUTHORIZED**

---

## 1. Overview of Audit Revisions

This document provides a line-by-line audit trail and methodological rationale for all modifications introduced between Revision v3 and Revision v4 of the **Phase 8.2 Conformal Exchangeability & Marginal Coverage Verification Report**.

The revision addresses four core areas of statistical and epistemic precision:
1. Integration of standardized wording regarding effective information content, removing categorical assertions that within-engine dependence necessarily reduces effective information content below $n=4,070$.
2. Refinement of engine independence descriptions, explicitly distinguishing distinct physical engine clusters from engine-level independence as a modeling/sampling assumption and removing claims of empirically demonstrated zero cross-engine covariance.
3. Rigorous tabular and narrative separation of Split-Conformal and Normalized-Conformal empirical coverage metrics across all operational stages.
4. Re-affirmation of the authoritative verdict (`JUSTIFIED WITH QUALIFICATIONS`) and formulation of exact protocol replacement text.

---

## 2. Itemized Change Log

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                       ITEMIZED v3 TO v4 CHANGE LOG                                     │
├────┬─────────────────────────────┬───────────────────────────────┬─────────────────────────────────────────┤
│ #  │ Affected Section            │ Revision v3 Stance / Phrasing │ Revision v4 Reconciled Standard         │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 1  │ Section 4.2                 │ Stated that within-engine     │ Replaced with exact standardized text:  │
│    │ Effective Information       │ dependence reduces effective  │ 4,070 observations must not be inter-   │
│    │ Content Statement           │ information content below     │ preted as independent units; effective  │
│    │                             │ n = 4,070.                    │ information content for 95th quantile   │
│    │                             │                               │ estimator is not quantified by audit.   │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 2  │ Section 3.1 (Table row 5),  │ Described K=20 engines as     │ Distinguishes 20 distinct physical      │
│    │ Section 4.1                 │ "independent" and stated      │ clusters from engine independence as an │
│    │ Engine Independence Status  │ Cov(Z_i, Z_j) = 0 for i ≠ j.  │ analytical assumption. Disclaims that   │
│    │                             │                               │ zero covariance was proven empirically. │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 3  │ Section 5, Section 7        │ Reconciled coverage table with│ Reinforced strict narrative separation: │
│    │ Coverage Table Clarity      │ Split and Normalized columns. │ Split overall 95%: 96/100, late: 33/33; │
│    │                             │                               │ Normalized overall 95%: 92/100, late:   │
│    │                             │                               │ 29/33 (90%) and 31/33 (95%).            │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 4  │ Section 7                   │ Protocol replacement text     │ Reconciled exact recommended text for   │
│    │ Protocol Replacement Text   │ for Section 2.4.1.            │ Section 2.4.1 reflecting v4 precision.  │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 5  │ Section 8                   │ Verified SHA-256 hashes of    │ Re-verified all 6 protected assets with │
│    │ Cryptographic Integrity     │ 6 protected assets live.      │ 100% byte-for-byte live fidelity.       │
└────┴─────────────────────────────┴───────────────────────────────┴─────────────────────────────────────────┘
```

---

## 3. Detailed Methodological Explanations

### 3.1 Effective Information Content Standardization
* **Revision v3 Phrasing:** Section 4.2 in v3 concluded: *"It is methodologically sufficient to confirm that within-engine dependence reduces effective information content below the nominal $n = 4,070$ cycle count."*
* **Statistical Correction in v4:** In non-parametric extreme quantile estimation, the relationship between sample size, intra-cluster dependence, and asymptotic quantile variance is complex and non-monotonic; asserting categorically that information content is reduced below $4,070$ without an established tail-dependence model oversteps empirical boundaries. Section 4.2 was replaced with the exact standardized phrasing:
  > *"The 4,070 observations must not be interpreted as 4,070 independent calibration units. Within-engine temporal dependence and the clustered sampling structure affect the information content of the calibration scores. However, the effective information content for the 95th-percentile non-conformity estimator is not quantified by this audit and cannot be assigned a numerical value without additional methodological assumptions and analysis."*

### 3.2 Engine Independence as a Modeling Assumption
* **Revision v3 Phrasing:** Row 5 of the taxonomy table stated $\text{Cov}(Z_{i,t}, Z_{j,t'}) = 0 \text{ for } i \ne j$, and Section 4.1 referred to the 20 engines as "Independent Physical Clusters".
* **Methodological Correction in v4:**
  1. *Physical Clusters:* The validation partition contains exactly $20$ distinct physical engine clusters (Units 1, 5, 11, 13, 19, 23, 31, 32, 34, 40, 45, 46, 54, 71, 74, 77, 78, 81, 84, 91).
  2. *Sampling Assumption:* Treating these engines as mutually independent is a standard modeling and sampling assumption.
  3. *Empirical Reality:* Zero cross-engine covariance has **not** been empirically demonstrated. In simulated datasets like C-MAPSS FD001, engines operate under identical simulated environmental and operational baselines (Sea-Level static), meaning cross-engine independence is an analytical assumption rather than an empirically established property.

### 3.3 Coverage Table Clarity & Separation
* **Reconciled Values Preserved:**
  * **Primary Split-Conformal:**
    * Fleet-wide ($N=100$) 90% coverage: $91.0\%$ ($91/100$, $9$ miscovered).
    * Fleet-wide ($N=100$) 95% coverage: $96.0\%$ ($96/100$, $4$ miscovered).
    * Late Life ($y \le 50$, $N=33$) coverage: $100.0\%$ ($33/33$, $0$ miscovered) at both 90% and 95%.
    * Four 95% miscovered engines: Units 67, 78 (Stage 4) and Units 15, 23 (Stage 5).
  * **Auxiliary Normalized-Conformal:**
    * Fleet-wide ($N=100$) 90% coverage: $86.0\%$ ($86/100$, $14$ miscovered).
    * Fleet-wide ($N=100$) 95% coverage: $92.0\%$ ($92/100$, $8$ miscovered).
    * Late Life ($y \le 50$, $N=33$) 90% coverage: $87.88\%$ ($29/33$, $4$ miscovered).
    * Late Life ($y \le 50$, $N=33$) 95% coverage: $93.94\%$ ($31/33$, $2$ miscovered).
* **Narrative Guardrail:** Clear column headers and text prevent any conflation between the wide, fixed-width Split-Conformal intervals and the narrow, heteroscedastic Normalized-Conformal intervals.

---

## 4. Proposed Protocol Replacement Wording (Section 2.4.1)

The auditor provides the following exact recommended replacement text for Section 2.4.1 of [`reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md) (presented for Project Owner determination without modifying that governing document directly):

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
