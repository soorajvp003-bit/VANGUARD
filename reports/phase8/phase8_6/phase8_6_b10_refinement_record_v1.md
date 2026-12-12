# VANGUARD Phase 8.6 — Methodological Refinement Record
## Reconciliation & Refinement Record ID: REC-8.6-B10-001
### Decision B10 Final Refinement: Quantile Calculation Convention, Reproducibility Disclosures, and Monte Carlo Budget Clarifications

**Document ID:** `reports/phase8/phase8_6/phase8_6_b10_refinement_record_v1.md`  
**Record ID:** `REC-8.6-B10-001`  
**Governing Decision:** Project Owner Decision B10 (`DEC-8.6-B10-v1` / `DEC-8.6-B10-v2`)  
**Decision Area:** `B10 — Sequential Bootstrap CI Method and Random Seed`  
**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Lead Auditor & Documentation Engineer:** Senior Research Documentation Engineer & Protocol Governance Auditor  
**Date of Record:** November 28, 2026 (2026-11-28)  
**Governing Registers:**
- Predecessor Register: [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v14.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v14.md) (Preserved unedited)
- Reconciled Register: [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v15.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v15.md)
**Governing Trackers:**
- Predecessor Tracker: [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v12.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v12.md) (Preserved unedited)
- Reconciled Tracker: [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v13.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v13.md)
**Execution Authorization:** NOT GRANTED (Documentation refinement and audit only)  
**Execution Embargo:** STRICTLY ACTIVE  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW / EXECUTION NOT AUTHORIZED`

---

## 1. Executive Summary & Refinement Mandate

Following formal governance review of the initial Decision B10 formalization (`DEC-8.6-B10-v1`), three minor methodological clarifications were approved to refine the record's scientific precision and prevent downstream implementation ambiguity:

1. **Clarification 1 — Quantile / Percentile Calculation Convention:**  
   Explicitly identify the quantile interpolation method used to compute empirical percentiles from the $B=2,000$ sorted bootstrap replicates. Because the Project Owner approved Option A (Empirical Percentile Bootstrap) without ratifying a specific mathematical interpolation convention, this record documents the quantile convention as an **implementation specification requiring explicit protocol confirmation** rather than silently selecting one. The convention must apply identically to both the primary engine-weighted and secondary cycle-weighted estimands.
2. **Clarification 2 — Scientifically Accurate Reproducibility Wording:**  
   Eliminate any over-generalized assertion that fixed random seed `42` alone guarantees cross-environment reproducibility. Replace with the scientifically rigorous formulation: *"Reproducibility is supported by recording the fixed seed, random-number generator algorithm, software/library versions, and computational environment. Exact numerical equivalence across different environments is not guaranteed solely by fixing the seed."*
3. **Clarification 3 — Bootstrap Monte Carlo Computational Budget & Tail Precision:**  
   Clarify that $B=2,000$ represents the approved **bootstrap computational budget**. Remove claims that 2,000 replicates guarantee "high precision" or "stable tail percentile estimation" without qualification. Acknowledge that empirical percentile endpoints possess inherent Monte Carlo sampling variability, and mandate that this statistical limitation be formally disclosed in diagnostic reporting. Retain $B=2,000$ strictly unchanged.

This refinement record (`REC-8.6-B10-001`) formalizes these three adjustments, advances Decision B10 to [`DEC-8.6-B10-v2`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B10_v2.md), advances the Decision Register to `v15` and Tracker to `v13`, while preserving all predecessor records unedited.

---

## 2. Clarification 1: Quantile Calculation Convention Standard

### 2.1 Governance Context
In statistical computing, empirical percentiles from a discrete sample of size $B$ (here $B=2,000$) can be calculated using multiple distinct sample quantile definitions (e.g., Hyndman and Fan, 1996, Types 1 through 9; NumPy `percentile` methods `linear`, `lower`, `higher`, `midpoint`, `nearest`, `inverted_cdf`, `averaged_inverted_cdf`, `closest_observation`, `interpolated_inverted_cdf`, `hazen`, `weibull`, `median_unbiased`).

In `DEC-8.6-B10-v1` Step 6, empirical percentiles were referenced as $[\hat{\theta}_{(50)}^*, \hat{\theta}_{(1950)}^*]$, implicitly pointing to discrete ranks $50$ and $1950$ without defining the continuous interpolation rule.

### 2.2 Binding Protocol Specification
Under VANGUARD research governance principles:
1. **Explicit Identification Required:** The specific sample quantile algorithm must be documented explicitly.
2. **Protocol Confirmation Mandate:** Because the Project Owner did not formally select a specific quantile interpolation formula, the exact definition (e.g., standard linear continuous interpolation, Hyndman–Fan Type 7 / default NumPy `linear`, vs. median-unbiased Type 8) is formally recorded as an **implementation specification requiring explicit protocol confirmation** prior to authorized script execution, rather than silently adopted.
3. **Dual-Estimand Consistency:** Whatever quantile convention is formally confirmed in the consolidated protocol must be applied **identically and without variation** to both:
   - The Primary Engine-Weighted Estimand ($\hat{\theta}_{\text{engine}}$)
   - The Secondary Cycle-Weighted Estimand ($\hat{\theta}_{\text{cycle}}$)

---

## 3. Clarification 2: Scientifically Accurate Reproducibility Wording

### 3.1 Defect in Initial Formulation
`DEC-8.6-B10-v1` stated in Section 2 that seed `42` is a *"Deterministic pseudorandom generator seed ensuring exact numerical reproducibility across environments"*. 

In statistical computing, pseudorandom number generators (PRNGs) can produce divergent pseudorandom sequences across different CPU architectures, OS platforms, compiler optimizations, threading models, or Python/NumPy minor versions even when the integer seed is identical.

### 3.2 Authoritative Scientific Wording
The text is amended across all active governance records to state:
> **"Reproducibility is supported by recording the fixed seed, random-number generator algorithm, software/library versions, and computational environment. Exact numerical equivalence across different environments is not guaranteed solely by fixing the seed."**

---

## 4. Clarification 3: Bootstrap Monte Carlo Budget & Precision Disclosure

### 4.1 Defect in Initial Formulation
`DEC-8.6-B10-v1` described $B = 2,000$ as a *"High-precision Monte Carlo replicate count providing stable tail percentile estimation at $\alpha = 0.05$"*.

While $B=2,000$ is a standard and thoroughly acceptable computational budget, tail percentiles ($\alpha/2 = 0.025$ and $1 - \alpha/2 = 0.975$) based on 2,000 draws inherently carry non-zero Monte Carlo standard error. Asserting unconditional "high precision" without qualification overstates statistical certainty.

### 4.2 Authoritative Refined Wording
1. **Approved Computational Budget:** $B = 2,000$ is designated as the **approved bootstrap computational budget** for Phase 8.6 sequential evaluation. The replicate count shall **not** be increased or decreased.
2. **Monte Carlo Variability Acknowledgment:** The evaluation team and audit reports must explicitly acknowledge that empirical percentile endpoints have Monte Carlo variability.
3. **Disclosure Requirement:** Diagnostic reporting must disclose that confidence interval endpoints are subject to simulation variance, and sensitivity analyses (including BCa intervals) serve to evaluate estimator stability across the resampled distribution.

---

## 5. Documentation Traceability & Versioning Matrix

To maintain perfect auditable continuity without overwriting historical records:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                              DOCUMENTATION TRACEABILITY & REVISION MATRIX                              │
├──────────────────────────────┬──────────────────────────────┬──────────────────────────────────────────┤
│ Document Category            │ Predecessor Record (Locked)  │ Refined Version (Active)                 │
├──────────────────────────────┼──────────────────────────────┼──────────────────────────────────────────┤
│ Decision B10 Record          │ DEC-8.6-B10-v1 (Preserved)   │ DEC-8.6-B10-v2                           │
│                              │ phase8_6_owner_decision_B10_ │ phase8_6_owner_decision_B10_v2.md        │
│                              │ v1.md                        │                                          │
├──────────────────────────────┼──────────────────────────────┼──────────────────────────────────────────┤
│ Master Decision Register     │ Register v14 (Preserved)     │ Register v15                             │
│                              │ phase8_6_protocol_decision_  │ phase8_6_protocol_decision_register_v15. │
│                              │ register_v14.md              │ md                                       │
├──────────────────────────────┼──────────────────────────────┼──────────────────────────────────────────┤
│ Decision Tracker             │ Tracker v12 (Preserved)      │ Tracker v13                              │
│                              │ phase8_6_remaining_owner_    │ phase8_6_remaining_owner_decisions_v13.  │
│                              │ decisions_v12.md             │ md                                       │
├──────────────────────────────┼──────────────────────────────┼──────────────────────────────────────────┤
│ Refinement Record            │ N/A (New Record)             │ REC-8.6-B10-001                          │
│                              │                              │ phase8_6_b10_refinement_record_v1.md     │
└──────────────────────────────┴──────────────────────────────┴──────────────────────────────────────────┘
```

---

## 6. Preserved Governance Invariants

This refinement strictly preserves all approved Project Owner determinations:
1. **Decision B10 Approval Maintained:** Option A (Empirical Percentile Bootstrap Primary, BCa Sensitivity) remains approved.
2. **Parameters Unmodified:** $B = 2,000$, Seed `42`, nominal 95% confidence level.
3. **Resampling Unit Invariant:** Physical Engine ID cluster resampling ($N=100$) with replacement. Complete trajectory retention intact. Cycle-level independent resampling strictly prohibited.
4. **Estimand Concordance Invariant:** Primary Engine-Weighted ($\hat{\theta}_{\text{engine}}$), Secondary Cycle-Weighted ($\hat{\theta}_{\text{cycle}}$); shared resamples across estimands and CI methods.
5. **Decisions B1 through B9 Invariant:** All previous decisions remain approved and unchanged.
6. **Execution Embargo Active:** Zero code written (`src/vanguard/phase8/phase8_6_failure_risk.py` does not exist), zero inference, zero prediction generation, zero NASA scoring, zero bootstrap runs.
7. **Milestone Status:** **`PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW / EXECUTION NOT AUTHORIZED`**.

---

## 7. Sign-Off & Attestation

```
========================================================================================
                      METHODOLOGICAL REFINEMENT ATTESTATION
========================================================================================
Refinement Record ID:     REC-8.6-B10-001
Auditor / Title:          Senior Research Documentation Engineer & Governance Auditor
Date:                     November 28, 2026 (2026-11-28)
Refinements Verified:     (1) Quantile calculation convention documented as an implementation
                              specification requiring explicit protocol confirmation;
                          (2) Reproducibility wording corrected to reflect environment limits;
                          (3) B=2,000 designated as computational budget with Monte Carlo
                              variability limitations explicitly acknowledged.
Predecessor Preservation: DEC-8.6-B10-v1, Register v14, and Tracker v12 preserved unedited.
Milestone Status:         PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW / EXECUTION NOT AUTHORIZED
Execution Authorization:  NOT GRANTED (Embargo strictly active)
========================================================================================
```
