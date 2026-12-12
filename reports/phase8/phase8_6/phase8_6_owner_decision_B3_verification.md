# VANGUARD Phase 8.6 — Decision B3 Governance Verification Record
## Verification of Project Owner Decision B3 Recording, Confidence Interval Addendum, and Register Synchronization

**Verification Date:** November 17, 2026 (2026-11-17)  
**Auditor Role:** Research Governance Documentation Engineer & Statistical Methodologist  
**Target Verification Suite:**
1. [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) (`DEC-8.6-B3-v1`)
2. [`reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md) (`ADD-8.6-CI-H2-001`)
3. [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v4.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v4.md)
4. [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v6.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v6.md)
5. [`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md)

**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW` (Experimental execution strictly unauthorized)

---

## 1. Executive Summary & Verification Findings

This document formally verifies the recording of Project Owner Decision B3 (**Secondary Retrospective Near-Failure Diagnostic Horizon Designation & Confidence Interval Convention**) and confirms that all research governance, version-traceability, mathematical derivations, historical citation reconciliations, and cryptographic integrity constraints are satisfied.

```
========================================================================================
                          GOVERNANCE VERIFICATION SUMMARY (DECISION B3)
========================================================================================
Check 1: Phase 8.0 Preregistration Hash (Acceptance Criteria): UNCHANGED (Verified)
Check 2: Six Designated Protected Assets SHA-256 Hashes:      MATCHED (Verified)
Check 3: Experimental Embargo (Retraining, Inference, Recal): ZERO EXECUTION (Verified)
Check 4: Decision B1 Status in Register v6 & Tracking v4:      OWNER APPROVED (Verified)
Check 5: Decision B2 Status in Register v6 & Tracking v4:      OWNER APPROVED (Verified)
Check 6: Decision B3 Status in Register v6 & Tracking v4:      OWNER APPROVED (Verified)
Check 7: H2 Confidence Interval Discrepancy Reconciled:        COMPLIANT (Addendum v1)
Check 8: Decisions B4-B8 Status in Register v6 & Tracking v4:  PENDING REVIEW (Verified)
Check 9: Decisions B9 & B10 Status in Register v6:             UNRESOLVED (Verified)
Check 10: Current Milestone Status:                            PROTOCOL DESIGN UNDER REVIEW

OVERALL VERIFICATION: PASS [COMPLIANT]
========================================================================================
```

---

## 2. Inventory of Created and Preserved Files

### 2.1 Newly Created Files
The following five versioned governance documents were created during this governance cycle:

| Document Path | Type | Purpose |
| :--- | :--- | :--- |
| `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md` | Formal Decision Record | Dedicated record of Project Owner Decision B3 (`DEC-8.6-B3-v1`) |
| `reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md` | Methodological Addendum | Authoritative derivation and reconciliation of H2 CI conventions (`ADD-8.6-CI-H2-001`) |
| `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v4.md` | Decision Tracker (v4) | Versioned owner decision matrix with B1, B2, and B3 approved |
| `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v6.md` | Decision Register (v6) | Master decision register incorporating Decision B3 sign-off |
| `reports/phase8/phase8_6/phase8_6_owner_decision_B3_verification.md` | Verification Record | This closure verification deliverable |

### 2.2 Preserved Historical Files (Unmodified)
In accordance with strict research transparency and immutable audit trail principles, all predecessor records remain strictly preserved byte-for-byte:
- `reports/phase8/phase8_0_acceptance_criteria.md` (and all Phase 8.0 preregistration files).
- `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md` (`DEC-8.6-B1-v1`).
- `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md` (`DEC-8.6-B2-v1`).
- `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions.md` (v1), `v2.md`, and `v3.md`.
- `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v1.md`, `v2.md`, `v3.md`, `v4.md`, and `v5.md`.
- `reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v4.md` and related errata.

---

## 3. Horizon Definitions, Denominators, & Methodological Qualifications

### 3.1 Horizon Definitions and Cross-Document Consistency
The approved horizon definitions, cohort denominators, and roles were cross-checked across all Phase 8.6 protocol documents:

```
========================================================================================================================
                         AUTHORITATIVE EVALUATION HORIZONS AND SUBCOHORT STRUCTURE
========================================================================================================================
Horizon ID │ Horizon Name / Role                    │ RUL Boundary        │ Life Stages Included │ Engine Denominator
───────────┼────────────────────────────────────────┼─────────────────────┼──────────────────────┼───────────────────
H3         │ Primary Retrospective Diagnostic       │ y <= 50 cycles      │ Stages 1, 2, and 3   │ N = 33 engines
           │ Evaluation Horizon (Governs CRIT-8.6.1)│                     │ (7 + 18 + 8)         │ (33.0% of fleet)
───────────┼────────────────────────────────────────┼─────────────────────┼──────────────────────┼───────────────────
H2         │ Secondary Retrospective Near-Failure   │ y <= 30 cycles      │ Stages 1 and 2       │ N = 25 engines
           │ Diagnostic Horizon (Governs CRIT-8.6.2)│                     │ (7 + 18)             │ (25.0% of fleet)
───────────┼────────────────────────────────────────┼─────────────────────┼──────────────────────┼───────────────────
H1         │ Exploratory Emergency Red-Zone Horizon │ y <= 10 cycles      │ Stage 1              │ N = 7 engines
           │                                        │                     │ (7)                  │ (7.0% of fleet)
========================================================================================================================
```

- **Cross-Document Concordance on Cohort Sizes ($N=25$ and $N=33$):**  
  The subcohort denominators of $N = 25$ for Horizon H2 ($y \le 30$) and $N = 33$ for Horizon H3 ($y \le 50$) are verified to be in 100% agreement across:
  - [`reports/phase8/phase8_6/phase8_6_research_protocol_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_research_protocol_v1.md) (lines 89, 92: Sub-Cohort 1B $N=25$, Sub-Cohort 1C $N=33$)
  - [`reports/phase8/phase8_6/phase8_6_acceptance_criteria_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_acceptance_criteria_v1.md) (lines 33, 76: Terminal $N=33$, $N=25$)
  - [`reports/phase8/phase8_6/phase8_6_data_governance_and_isolation_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_data_governance_and_isolation_v1.md) (lines 89, 91: $H_2$ $N=25$, $H_3$ $N=33$)
  - [`reports/phase8/phase8_6/phase8_6_metric_definitions_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_metric_definitions_v1.md) (lines 110, 269: $N=33$, $N=25$)

### 3.2 Methodological Relationship Between H2 and H3
1. **Horizon H2 Supplements Horizon H3:**  
   Horizon H3 ($y \le 50$, $N=33$) remains the primary retrospective diagnostic evaluation horizon governing `CRIT-8.6.1`. Horizon H2 ($y \le 30$, $N=25$) provides critical near-failure operational diagnostics (governing `CRIT-8.6.2`). Horizon H2 supplements Horizon H3 and does not replace it.
2. **Mandatory Epistemic Qualification:**  
   Because NASA C-MAPSS FD001 test labels were unblinded during Phase 8.5 fine-grained life-stage robustness evaluations, Phase 8.6 is strictly classified as a **Retrospective Diagnostic Evaluation**, not independent confirmatory or test-set validation. Neither Horizon H3 nor Horizon H2 shall be described as an untouched, blind, or independent validation cohort.

---

## 4. Confidence Interval Convention & Discrepancy Reconciliation

### 4.1 Clopper–Pearson Formulations for $k=0, N=25$
The exact mathematical derivations distinguish the one-sided and two-sided 95% Clopper–Pearson bounds:

```
========================================================================================
                   CLOPPER-PEARSON 95% CONFIDENCE CONVENTIONS FOR k = 0, N = 25
========================================================================================
Convention Type           Tail Probability Alpha   Formula                   Upper Bound
----------------------------------------------------------------------------------------
One-Sided 95% Upper Bound α = 0.05 (Upper Tail)    1 - (0.05)^(1/25)         11.29% [APPROVED B3]
Two-Sided 95% Limit       α/2 = 0.025 (Each Tail)  1 - (0.025)^(1/25)        13.72% [Historical]
========================================================================================
```

- **One-Sided 95% Upper Bound:**
  $$U_{95\%,\text{one-sided}} = 1 - (0.05)^{1/25} = 1 - (0.05)^{0.04} \approx 0.112928 \approx 11.29\%$$
  Approved under Project Owner Decision B3 (`DEC-8.6-B3-v1`) as the authoritative convention for Horizon H2.
- **Two-Sided 95% Upper Limit:**
  $$p_{U,\text{two-sided}} = 1 - (0.025)^{1/25} = 1 - (0.025)^{0.04} \approx 0.137185 \approx 13.72\%$$
  Reflects the upper limit of the two-sided interval $[0.0000\%, \; 13.7185\%]$.

### 4.2 Historical Predecessor Reconciliation
Earlier protocol and audit documents cited $13.72\%$ as the 95% CI upper limit for $k=0, N=25$ without specifying the two-sided convention. Pursuant to governance rules prohibiting retrospective silent modification of historical documents, technical addendum [`reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md) (`ADD-8.6-CI-H2-001`) was published to establish full mathematical traceability and reconcile the historical citations.

### 4.3 Mandatory Reporting Standard & Zero-Risk Prohibition
1. **Mandatory Reporting:** Any reporting of binary proportions on Horizon H2 must state $k$, $N$, $k/N$, convention (one-sided vs. two-sided), and numerical bound.
2. **Zero-Risk Fallacy Prohibition:** Observing zero events ($k = 0$) on $N = 25$ engines **shall never** be claimed or interpreted as proof of zero underlying operational risk. Under the approved one-sided convention, observing $0/25$ breaches is statistically compatible with an underlying operational breach rate of up to $11.29\%$ at 95% confidence.

---

## 5. Cryptographic Baseline & Integrity Certification

### 5.1 Phase 8.0 Preregistration Integrity
Dynamic SHA-256 digest computation confirmed byte-for-byte immutability of the frozen Phase 8.0 acceptance criteria:
- `reports/phase8/phase8_0_acceptance_criteria.md`:  
  SHA-256: `f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c` (**VERIFIED UNCHANGED**)

### 5.2 Six Designated Protected Assets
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

## 6. Decision Status Tracking & Summary

| Decision ID | Focus Area | Status | Governing Document |
| :---: | :--- | :---: | :--- |
| **B1** | `CRIT-8.6.1` Discrete Count Reconciliation | **OWNER APPROVED (OPTION 1)** | `DEC-8.6-B1-v1` (Strict $\le 6.0000\%$, at most 1 engine) |
| **B2** | Primary Diagnostic Evaluation Horizon | **OWNER APPROVED** | `DEC-8.6-B2-v1` (H3 Primary Retro. Diag. $N=33$; H2 Secondary $N=25$) |
| **B3** | Secondary Near-Failure Horizon & CI Convention | **OWNER APPROVED** | `DEC-8.6-B3-v1` (H2 Secondary Retro. Near-Failure; 1-Sided 95% CP: 11.29%) |
| **B4–B8** | Methodological Recommendations | **PENDING OWNER REVIEW** | Recommendations submitted in Decision Register v6 |
| **B9** | `CRIT-8.6.3` NASA Penalty Ranking Standard | **UNRESOLVED / PENDING** | Pending Project Owner determination (Options A, B, C) |
| **B10** | Sequential Bootstrap Method & Seed | **UNRESOLVED / PENDING** | Pending Project Owner determination (Options 1, 2) |

---

## 7. Milestone & Governance Status

- **Current Milestone Status:**  
  `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

- **Execution Embargo Confirmed:**  
  1. No experimental code was written or executed (`src/vanguard/phase8/phase8_6_failure_risk.py` has not been implemented).
  2. Zero model retraining, zero inference, zero prediction generation, and zero recalibration occurred.
  3. Phase 9 remains completely inactive.
  4. Implementation and execution remain paused pending Project Owner determination on the remaining Category B decisions (specifically B9 and B10) and full protocol sign-off.
