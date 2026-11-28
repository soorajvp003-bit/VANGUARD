# VANGUARD Phase 8.6 — Protocol Decision Register v2 to v3 Change Log
## Methodological Reconciliation, Epistemic Disambiguation, and Governance Alignment

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_v2_to_v3_change_log.md`  
**Date:** November 16, 2026 (2026-11-16)  
**Target Documents:**  
* Predecessor: [`phase8_6_protocol_decision_register_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v2.md)  
* Successor: [`phase8_6_protocol_decision_register_v3.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v3.md)  
**Lead Auditor & Methodologist:** Independent Research Methodologist, Statistical Auditor, and Governance Reviewer  
**Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**

---

## 1. Overview of the v2-to-v3 Reconciliation

This document provides a line-by-line audit trail and methodological rationale for all modifications introduced between Revision v2 and Revision v3 of the **Phase 8.6 Project Owner Decision Register**.

The revision addresses seven core areas of statistical and governance precision:
1. Formal reconciliation of the preregistration inconsistency in `CRIT-8.6.1`.
2. Epistemic reclassification from "confirmatory" to "retrospective diagnostic" validation.
3. Repositioning of the RAIR metric as a descriptive sensitivity tool and removal of an unapproved safety gate.
4. Statistical disambiguation of sample zero-breach observations, confidence bounds, marginal conformal coverage, and conditional subgroup performance.
5. Explicit formulation and primary designation of cycle-weighted versus engine-weighted sequential estimands.
6. Exhaustive protocol specification and preregistration gap identification for `CRIT-8.6.3` (top-3 NASA penalty forensics).
7. Elimination of subjective statistical power phrasing and formalization of exact binomial inferential standards.

---

## 2. Detailed Itemized Change Log

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                       ITEMIZED v2 TO v3 CHANGE LOG                                     │
├────┬─────────────────────────────┬───────────────────────────────┬─────────────────────────────────────────┤
│ #  │ Affected Section            │ Revision v2 Text / Stance     │ Revision v3 Reconciled Standard         │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 1  │ Section 2.1                 │ Stated parenthetical count    │ Formally removed speculation regarding  │
│    │ CRIT-8.6.1 Reconciliation   │ "assumed loose visual         │ historical rounding intent. Logged the  │
│    │                             │ rounding (6.06% ≈ 6.0%)".     │ discrepancy as an unresolved preregist- │
│    │                             │                               │ ration inconsistency. Presented Option 1│
│    │                             │                               │ (strict <=1 eng) and Option 2 (amend to │
│    │                             │                               │ 6.0606% for <=2 eng) for owner choice.  │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 2  │ Throughout Document         │ Used terms such as "Primary   │ Replaced with "Primary Retrospective    │
│    │ (Sec. 3, 4, 5.1, 7, Cat. B) │ confirmatory horizon" and     │ Diagnostic Evaluation Horizon". Preser- │
│    │ Epistemic Classification    │ "confirmatory testing".       │ ved Phase 8.0 criteria as historical    │
│    │                             │                               │ benchmarks; disclaimed confirmatory tag.│
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 3  │ Section 4, 5.1, Category B  │ Proposed CRIT-8.6.5:          │ Removed RAIR <= 3.50 as a proposed gate.│
│    │ RAIR Metric Repositioning   │ RAIR_2,5:1 <= 3.50 as an      │ Formally clarified RAIR measures direc- │
│    │                             │ exploratory acceptance gate.  │ tional loss composition, not absolute   │
│    │                             │                               │ error magnitude. Defined RAIR = NA when │
│    │                             │                               │ MSE == 0. Mandated reporting absolute   │
│    │                             │                               │ asymmetric loss alongside MAE and RMSE. │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 4  │ Section 6.1, 7.1, 7.2       │ Discussed UBBF zero-clipping  │ Clarified that empirical zero breaches  │
│    │ FSR & Conformal Lower-Bound │ without formally separating   │ do NOT prove zero operational risk      │
│    │ Disambiguation              │ marginal conformal guarantees │ (exact 95% CI upper bound is 13.72% on  │
│    │                             │ from conditional subgroup     │ N=25). Clarified that late-life resid-  │
│    │                             │ exceedance.                   │ ual exceedance does NOT invalidate a    │
│    │                             │                               │ marginal conformal guarantee.           │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 5  │ Section 6 (New)             │ Generic sequential error      │ Formulated mathematical definitions for │
│    │ Sequential Estimand Specs   │ descriptions without weighting│ both Cycle-Weighted and Engine-Weighted │
│    │                             │ disambiguation.               │ estimands. Designated Engine-Weighted   │
│    │                             │                               │ as Primary Estimand. Mandated engine-   │
│    │                             │                               │ clustered bootstrap (B=2000).           │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 6  │ Section 8 (New)             │ Brief mention of CRIT-8.6.3   │ Comprehensive protocol specification:   │
│    │ CRIT-8.6.3 Top-3 Forensics  │ without defining ranking basis│ authoritative NASA scoring formula,     │
│    │ Specification               │ or tie-breakers.              │ population, identified ranking ambiguity│
│    │                             │                               │ (terminal vs sequential) as unresolved  │
│    │                             │                               │ in Phase 8.0, and added tie-breakers.   │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 7  │ Section 3, 4                │ Labeled Horizon H2 (N=25)     │ Removed "MODERATE POWER". Retained exact│
│    │ Statistical Precision Phr.  │ as "MODERATE POWER".          │ Clopper-Pearson calculations. Qualified │
│    │                             │                               │ that small samples lack power to reject │
│    │                             │                               │ H0 via CI, establishing sample gating.  │
├────┼─────────────────────────────┼───────────────────────────────┼─────────────────────────────────────────┤
│ 8  │ Section 7 (Now Sec. 9)      │ Eight Category B decisions    │ Expanded to nine decisions (added B9 for│
│    │ Category B Decisions        │ (B1–B8).                      │ CRIT-8.6.3 ranking standard). Reconciled│
│    │                             │                               │ B8 to remove RAIR gate.                 │
└────┴─────────────────────────────┴───────────────────────────────┴─────────────────────────────────────────┘
```

---

## 3. In-Depth Methodological Rationales

### 3.1 Preregistration Reconciliation of `CRIT-8.6.1`
* **V2 Shortcoming:** In Revision v2, the text stated that Phase 8.0's parenthetical count `(≤ 2 engines of 33)` arose because the authors "assumed loose visual rounding ($6.06\% \approx 6.0\%$)". As an independent auditor, attributing assumptions to authors without explicit historical text violates forensic governance standards.
* **V3 Correction:** In Revision v3, the text records the discrepancy purely as a factual mathematical contradiction:
  $$2 / 33 = 6.0606\% > 6.0000\%$$
  The discrepancy is logged as an **unresolved inconsistency within the frozen preregistration**. The Project Owner is provided two clear avenues: enforce the literal percentage ($\le 6.0000\%$, allowing at most $1$ engine), or formally amend the cohort threshold to $\le 6.0606\%$ to allow $2$ engines.

### 3.2 Epistemic Horizon Reclassification
* **V2 Shortcoming:** Revision v2 referred to Horizon H3 ($y \le 50$) as the "Primary Confirmatory Horizon".
* **V3 Correction:** Because the C-MAPSS FD001 test labels were unblinded during Phase 8.5 (to evaluate life-stage MedAE and trajectory jump volatility), any re-evaluation on this identical data cannot be claimed as an untouched confirmatory experiment. In v3, this horizon is renamed the **"Primary Retrospective Diagnostic Evaluation Horizon"**. The Phase 8.0 criteria are honored as historical benchmarks, eliminating any claim of new prospective confirmation.

### 3.3 RAIR Metric Correction and Gate Removal
* **V2 Shortcoming:** Revision v2 introduced `CRIT-8.6.5` proposing $\text{RAIR}_{2,5:1} \le 3.50$ as an exploratory gate.
* **V3 Correction:** The auditor determined that creating a new numerical pass/fail gate for RAIR is methodologically unsound:
  1. RAIR is a relative ratio of asymmetric loss to symmetric loss. It is sensitive to directional error composition, not absolute physical error magnitude. A highly accurate model (MAE = 0.5 cycles) with slightly more overestimation than underestimation could exhibit a RAIR of 4.2, failing an arbitrary gate, while a dangerous model (MAE = 45 cycles) with symmetric errors could exhibit a RAIR of 2.1, passing the gate.
  2. The gate $\text{RAIR} \le 3.50$ was not preregistered in Phase 8.0.
  3. Consequently, the gate was removed entirely. RAIR is preserved strictly as a **descriptive sensitivity metric**. Furthermore, v3 mandates reporting absolute asymmetric loss alongside MAE and RMSE, and defines $\text{RAIR} = \text{NA}$ when symmetric MSE is zero.

### 3.4 Conformal Safety & Marginal vs. Conditional Disambiguation
* **V2 Shortcoming:** Discussions of `UBBF` risked conflating empirical zero breaches with absolute physical safety, and risked implying that a conditional subgroup exceedance invalidates the calibrator.
* **V3 Correction:** Revision v3 establishes that:
  1. A sample observation of zero breaches ($0/25$) has an exact 95% Clopper-Pearson upper confidence bound of $13.72\%$. It cannot be claimed as "proof of zero risk".
  2. Conformal prediction guarantees (derived in Phase 8.2) hold **marginally** across the entire distribution, not conditionally across arbitrary post-hoc slices like $y \le 30$. An elevated error rate in late life highlights domain degradation, but does not violate marginal calibration validity.

### 3.5 Cycle-Weighted vs. Engine-Weighted Sequential Estimands
* **V2 Shortcoming:** Revision v2 referenced sequential trajectory analyses ($13,096$ cycles) without formalizing whether cycle-level pooling or engine-level averaging governed the estimands.
* **V3 Correction:** Revision v3 explicitly formulates both mathematical estimands:
  * **Cycle-Weighted Estimand:** Weights all flight cycles equally; reflects total fleet operational airborne hours, but is skewed toward long-lived engines.
  * **Engine-Weighted Estimand:** Averages per-engine metric values equally across all 100 power plants; treats each physical engine as an independent asset.
  * **Designation:** Engine-Weighted is designated as the **Primary Estimand** for fleet maintenance decision-making, while dual reporting is mandated. Treating cycles as independent observations is forbidden; clustered bootstrapping at the engine level ($B=2,000$) is enforced.

### 3.6 Formalization of `CRIT-8.6.3` (Top-3 NASA Penalty Forensics)
* **V2 Shortcoming:** Revision v2 mentioned the requirement for multi-sensor trajectory analysis without detailing the mathematical scoring function, ranking population, or tie-breaking protocols.
* **V3 Correction:** Revision v3 specifies:
  * The authoritative NASA asymmetric scoring formula per Phase 8.0 Section 2.7.
  * Identifies an unresolved preregistration gap: Phase 8.0 did not specify whether engines are ranked by terminal snapshot penalty ($h(d_{i,\text{last}})$) or cumulative trajectory penalty ($\sum_t h(d_{i,t})$). This is formally submitted as Decision B9.
  * Establishes a deterministic tie-breaking hierarchy (higher $|d_i|$, lower true RUL $y_i$, ascending engine ID).
  * Outlines mandatory cycle-by-cycle trajectory, sensor trace, and root-cause reporting outputs.

### 3.7 Elimination of Subjective Power Phrasing
* **V2 Shortcoming:** Revision v2 labeled Horizon H2 ($N=25$) as having "MODERATE POWER".
* **V3 Correction:** Subjective labels were eliminated. Exact Clopper-Pearson binomial confidence bounds are documented for all terminal horizons ($N=7, 25, 33$), formally demonstrating that small-sample constraints prevent rejection of null hypotheses via confidence intervals and confirming that Phase 8.6 operates via empirical point-sample gating.

---

## 4. Summary of Document Integrity

* **Predecessor Document Preservation:** Both `phase8_6_protocol_decision_register_v1.md` and `phase8_6_protocol_decision_register_v2.md` remain sealed and unaltered in `reports/phase8/phase8_6/`.
* **Repository Immutability:** All six protected repository assets (champion pipeline, conformal calibrator, raw CMAPSS datasets, and sealed predictions) were verified by dynamic SHA-256 computation with 100% byte-for-byte fidelity.
* **Execution Boundary:** No experiments, model inference, or code generation tasks have been initiated.
