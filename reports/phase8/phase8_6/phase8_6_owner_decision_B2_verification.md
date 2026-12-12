# VANGUARD Phase 8.6 — Decision B2 Governance Verification Record
## Verification of Project Owner Decision B2 Recording and Decision Register Synchronization

**Verification Date:** November 17, 2026  
**Auditor Role:** Research Governance Documentation Engineer & Statistical Methodologist  
**Target Verification Suite:**
1. [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md) (`DEC-8.6-B2-v1`)
2. [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v3.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v3.md)
3. [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v5.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v5.md)
4. [`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md)

**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW` (Experimental execution strictly unauthorized)

---

## 1. Executive Summary & Verification Findings

This document formally verifies the recording of Project Owner Decision B2 (**Primary Diagnostic Evaluation Horizon Designation**) and confirms that all research governance, version-traceability, methodological qualifications, and cryptographic integrity constraints are satisfied.

```
========================================================================================
                          GOVERNANCE VERIFICATION SUMMARY (DECISION B2)
========================================================================================
Check 1: Phase 8.0 Preregistration Hash (Acceptance Criteria): UNCHANGED (Verified)
Check 2: Six Designated Protected Assets SHA-256 Hashes:      MATCHED (Verified)
Check 3: Experimental Embargo (Retraining, Inference, Recal): ZERO EXECUTION (Verified)
Check 4: Decision B1 Status in Register v5 & Tracking v3:      OWNER APPROVED (Verified)
Check 5: Decision B2 Status in Register v5 & Tracking v3:      OWNER APPROVED (Verified)
Check 6: Mandatory Epistemic Qualification Formally Recorded: COMPLIANT (Verified)
Check 7: Decisions B9 & B10 Status in Register v5:             UNRESOLVED (Verified)
Check 8: Current Milestone Status:                             PROTOCOL DESIGN UNDER REVIEW

OVERALL VERIFICATION: PASS [COMPLIANT]
========================================================================================
```

---

## 2. Inventory of Changed and Preserved Files

### 2.1 Newly Created Files
The following four versioned documents were created during this governance cycle:

| Document Path | Type | Purpose |
| :--- | :--- | :--- |
| `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md` | Formal Decision Record | Dedicated record of Project Owner Decision B2 (`DEC-8.6-B2-v1`) |
| `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v3.md` | Decision Tracker (v3) | Versioned owner decision matrix with B1 & B2 approved |
| `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v5.md` | Decision Register (v5) | Master decision register incorporating Decision B2 sign-off |
| `reports/phase8/phase8_6/phase8_6_owner_decision_B2_verification.md` | Verification Record | This closure verification deliverable |

### 2.2 Preserved Historical Files (Unmodified)
In accordance with research transparency, all predecessor records remain strictly preserved:
- `reports/phase8/phase8_0_acceptance_criteria.md` (and all Phase 8.0 preregistration files).
- `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`.
- `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions.md` (v1) and `v2.md`.
- `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v1.md`, `v2.md`, `v3.md`, and `v4.md`.
- `reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v4.md` and related errata.

---

## 3. Horizon Definitions, Denominators, & Methodological Qualifications

### 3.1 Horizon Definitions and Cross-Document Consistency
The approved horizon definitions and cohort denominators were cross-checked across all Phase 8.6 protocol documents:

```
========================================================================================================================
                         AUTHORITATIVE EVALUATION HORIZONS AND SUBCOHORT STRUCTURE
========================================================================================================================
Horizon ID │ Horizon Name / Role                    │ RUL Boundary        │ Life Stages Included │ Engine Denominator
───────────┼────────────────────────────────────────┼─────────────────────┼──────────────────────┼───────────────────
H3         │ Primary Retrospective Diagnostic       │ y <= 50 cycles      │ Stages 1, 2, and 3   │ N = 33 engines
           │ Evaluation Horizon                     │                     │ (7 + 18 + 8)         │ (33.0% of fleet)
───────────┼────────────────────────────────────────┼─────────────────────┼──────────────────────┼───────────────────
H2         │ Secondary Operational Near-Failure     │ y <= 30 cycles      │ Stages 1 and 2       │ N = 25 engines
           │ Evaluation Horizon                     │                     │ (7 + 18)             │ (25.0% of fleet)
───────────┼────────────────────────────────────────┼─────────────────────┼──────────────────────┼───────────────────
H1         │ Exploratory Emergency Red-Zone Horizon │ y <= 10 cycles      │ Stage 1              │ N = 7 engines
           │                                        │                     │ (7)                  │ (7.0% of fleet)
========================================================================================================================
```

- **Cross-Document Concordance:**  
  The cohort counts of $N=33$ ($y \le 50$, Stages 1–3) and $N=25$ ($y \le 30$, Stages 1–2) are in 100% agreement across:
  - [`reports/phase8/phase8_6/phase8_6_research_protocol_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_research_protocol_v1.md) (lines 89, 92: Sub-Cohort 1B $N=25$, Sub-Cohort 1C $N=33$)
  - [`reports/phase8/phase8_6/phase8_6_acceptance_criteria_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_acceptance_criteria_v1.md) (lines 33, 76: Terminal $N=33$, $N=25$)
  - [`reports/phase8/phase8_6/phase8_6_data_governance_and_isolation_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_data_governance_and_isolation_v1.md) (lines 89, 91: $H_2$ $N=25$, $H_3$ $N=33$)
  - [`reports/phase8/phase8_6/phase8_6_metric_definitions_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_metric_definitions_v1.md) (lines 110, 269: $N=33$, $N=25$)

### 3.2 Mandatory Epistemic Qualification
Pursuant to the Owner's approval of Decision B2:
1. **Prior Label Unblinding:** NASA C-MAPSS FD001 test labels were unblinded during Phase 8.5 fine-grained life-stage robustness analyses (`phase8_5_post_execution_forensic_audit_v1.md`).
2. **Prohibition of Confirmatory Claims:** Phase 8.6 is strictly classified as a **Retrospective Diagnostic Evaluation**.
3. **Cohort Characterization:** Horizon H3 ($y \le 50\text{ cycles}$) **shall not** be described as an untouched, blind, or independent validation cohort. It is a defined retrospective diagnostic cohort against which historical benchmark performance targets preregistered in Phase 8.0 are evaluated.

---

## 4. Cryptographic Baseline & Integrity Certification

### 4.1 Phase 8.0 Preregistration Integrity
- `reports/phase8/phase8_0_acceptance_criteria.md`:  
  SHA-256: `f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c` (**VERIFIED UNCHANGED**)

### 4.2 Six Designated Protected Assets
Dynamic SHA-256 digest computation confirmed byte-for-byte immutability across all six protected assets:

| Artifact Path | Authoritative SHA-256 Digest | Status |
| :--- | :--- | :---: |
| `models/phase7/final_xgboost_pipeline.joblib` | `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce` | **MATCHED** |
| `models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib` | `d9ed1aa5e07209da642cf1e626dc11a30cf51411f9c0d1dfc4c562b5b98b7709` | **MATCHED** |
| `data/raw/CMAPSS/train_FD001.txt` | `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8` | **MATCHED** |
| `data/raw/CMAPSS/test_FD001.txt` | `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851` | **MATCHED** |
| `data/raw/CMAPSS/RUL_FD001.txt` | `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca` | **MATCHED** |
| `results/phase8/phase8_5_sealed_test_predictions.csv` | `f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb` | **MATCHED** |

> [!IMPORTANT]
> **Scope of Cryptographic Certification:**  
> Cryptographic integrity certification is strictly and exclusively confined to the six designated protected artifacts listed above. Repository-wide immutability is neither claimed nor certified. Working governance documents, registers, and errata remain versioned under standard audit workflows.

---

## 5. Decision Status Tracking & Summary

| Decision ID | Focus Area | Status | Governing Document |
| :---: | :--- | :---: | :--- |
| **B1** | `CRIT-8.6.1` Discrete Count Reconciliation | **OWNER APPROVED (OPTION 1)** | `DEC-8.6-B1-v1` (Strict $\le 6.0000\%$, at most 1 engine) |
| **B2** | Primary Diagnostic Evaluation Horizon | **OWNER APPROVED** | `DEC-8.6-B2-v1` (H3 Primary Retro. Diag. $N=33$; H2 Secondary $N=25$) |
| **B3–B8** | Methodological Recommendations | **PENDING OWNER REVIEW** | Recommendations submitted in Decision Register v5 |
| **B9** | `CRIT-8.6.3` NASA Penalty Ranking Standard | **UNRESOLVED / PENDING** | Pending Project Owner determination (Options A, B, C) |
| **B10** | Sequential Bootstrap Method & Seed | **UNRESOLVED / PENDING** | Pending Project Owner determination (Options 1, 2) |

---

## 6. Milestone & Governance Status

- **Current Milestone Status:**  
  `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

- **Execution Embargo Confirmed:**  
  1. No experimental code was written or executed (`src/vanguard/phase8/phase8_6_failure_risk.py` has not been implemented).
  2. Zero model retraining, zero inference, zero prediction generation, and zero recalibration occurred.
  3. Phase 9 remains completely inactive.
  4. Implementation and execution remain paused pending Project Owner determination on the remaining Category B decisions (specifically B9 and B10) and full protocol sign-off.
