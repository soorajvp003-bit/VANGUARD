# VANGUARD Phase 8.6 — Methodological Addendum
## Epistemic Reclassification: Confirmatory Terminology Reconciliation

**Addendum Document ID:** `ADD-8.6-EPIST-001`  
**Publication Date:** November 17, 2026 (2026-11-17)  
**Auditor Role:** Research Governance Documentation Engineer & Statistical Methodologist  
**Governing Decision:** Project Owner Decision B7 ([`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B7_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B7_v1.md))  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW` (Experimental execution strictly unauthorized)

---

## 1. Executive Summary & Purpose

This addendum traceably reconciles historical terminology across early VANGUARD Phase 8.6 protocol and criteria documents that referred to Phase 8.6 evaluations as "confirmatory validation", "primary confirmatory horizon", or "confirmatory criteria".

Pursuant to Project Owner Decision B7 (`DEC-8.6-B7-v1`), Phase 8.6 is formally and bindingly classified as a **Retrospective Diagnostic / Failure-Risk Evaluation**. This addendum maps all historical occurrences of "confirmatory" terminology across predecessor documents, explains the methodological trigger for the reclassification, establishes the binding vocabulary, and preserves all historical records byte-for-byte without silent modification.

---

## 2. Root Cause & Methodological Trigger

### 2.1 The Principle of Independent Confirmatory Validation
In rigorous scientific governance, a study is classified as a "prospective confirmatory validation" only when:
1. Hypotheses, metrics, and acceptance criteria are locked before ground-truth outcome labels are unblinded.
2. The evaluation dataset is held isolated from prior analytical inspection.
3. The evaluation cohort functions as an untouched, independent test benchmark.

### 2.2 Unblinding Forensic Finding
During Phase 8.5 fine-grained life-stage robustness analyses ([`reports/phase8/phase8_5_post_execution_forensic_audit_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5/phase8_5_post_execution_forensic_audit_v1.md)):
- The true test labels of NASA C-MAPSS FD001 ($N = 100\text{ engines}$, `data/raw/CMAPSS/RUL_FD001.txt`) were fully exposed, analyzed across life stages, and published in repository audit reports.
- Because Phase 8.6 was designed and formalized subsequent to this unblinding, Phase 8.6 cannot mathematically or epistemically claim to be an independent confirmatory study.

---

## 3. Comprehensive Reconciliation & Mapping Matrix

The following table documents each historical predecessor document containing "confirmatory" phrasing and specifies the authoritative replacement terminology established by Decision B7:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                 HISTORICAL TERMINOLOGY RECONCILIATION MAPPING                          │
├─────────────────────────────┬────────────────────────────────┬─────────────────────────────────────────┤
│ Historical Document         │ Historical Phrasing            │ Authoritative Replacement Terminology   │
├─────────────────────────────┼────────────────────────────────┼─────────────────────────────────────────┤
│ phase8_6_acceptance_        │ "Confirmatory Criteria"        │ Historical Benchmark Performance        │
│ criteria_v1.md              │ (CRIT-8.6.1, CRIT-8.6.2)       │ Targets (Retrospective Diagnostic Targets│
├─────────────────────────────┼────────────────────────────────┼─────────────────────────────────────────┤
│ phase8_6_research_          │ "Primary Confirmatory          │ Primary Retrospective Diagnostic        │
│ protocol_v1.md              │ Hypothesis (H6)"               │ Research Hypothesis                     │
├─────────────────────────────┼────────────────────────────────┼─────────────────────────────────────────┤
│ phase8_6_research_          │ "Primary benchmark for         │ Primary benchmark for retrospective     │
│ protocol_v1.md              │ confirmatory criteria"         │ diagnostic evaluation criteria          │
├─────────────────────────────┼────────────────────────────────┼─────────────────────────────────────────┤
│ phase8_6_metric_            │ "Primary Confirmatory Horizon" │ Primary Retrospective Diagnostic        │
│ definitions_v1.md           │ (Horizon H3, y <= 50, N=33)    │ Evaluation Horizon                      │
├─────────────────────────────┼────────────────────────────────┼─────────────────────────────────────────┤
│ phase8_6_protocol_          │ "confirmatory horizon" /       │ Formally reconciled in Section 3 of     │
│ decision_register_v1 to v2  │ "confirmatory gate decisions"  │ Registers v3 through v10                │
└─────────────────────────────┴────────────────────────────────┴─────────────────────────────────────────┘
```

---

## 4. Evidential Boundaries & Reporting Principles

1. **Retrospective Diagnostic Evidence:**  
   Phase 8.6 findings constitute diagnostic performance assessments of the frozen Phase 7 champion and Phase 8.2 conformal calibrator on the FD001 dataset.
2. **Prohibition of Real-World Deployment Claims:**  
   Diagnostic compliance on FD001 shall **not** be presented as evidence of prospective real-world airworthiness, fleet-wide flight safety, or generalized deployment readiness.
3. **Preservation of Analytic Utility:**  
   The retrospective designation reinforces scientific integrity; it does not diminish the diagnostic value of uncovering late-life error asymmetries, tail risk, or sensor degradation profiles.
4. **Prospective Generalization Path (Phase 9):**  
   True confirmatory evaluation of out-of-distribution generalization is reserved for prospective external transfer benchmarks (e.g., C-MAPSS FD003) under Phase 9. Phase 9 remains completely inactive during Phase 8.6.

---

## 5. Preservation Policy

In accordance with immutable audit trail governance:
1. Historical predecessor documents citing "confirmatory" terminology remain preserved unedited in the repository.
2. This addendum (`ADD-8.6-EPIST-001`) serves as the permanent, authoritative companion documenting the methodological transition and establishing universal adherence to the **Retrospective Diagnostic / Failure-Risk Evaluation** standard.
