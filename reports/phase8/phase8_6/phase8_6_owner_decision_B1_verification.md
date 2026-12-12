# VANGUARD Phase 8.6 — Decision B1 Governance Verification Record
## Verification of Project Owner Decision B1 Recording and Decision Register Synchronization

**Verification Date:** November 17, 2026  
**Auditor Role:** Research Governance Documentation Engineer & Statistical Methodologist  
**Target Verification Suite:**
1. [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`)
2. [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v2.md)
3. [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v4.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v4.md)
4. [`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md)

**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW` (Experimental execution strictly unauthorized)

---

## 1. Executive Summary & Verification Findings

This document verifies the formal recording of Project Owner Decision B1 (**Option 1: Strict Percentage Interpretation of CRIT-8.6.1**) and confirms that all governance, traceability, and cryptographic integrity constraints have been fulfilled.

```
========================================================================================
                          GOVERNANCE VERIFICATION SUMMARY
========================================================================================
Check 1: Phase 8.0 Preregistration Hash (Acceptance Criteria): UNCHANGED (Verified)
Check 2: Six Designated Protected Assets SHA-256 Hashes:      MATCHED (Verified)
Check 3: Experimental Embargo (Retraining, Inference, Recal): ZERO EXECUTION (Verified)
Check 4: Decision B1 Status in Register v4 & Tracking v2:      OWNER APPROVED (Verified)
Check 5: Decisions B9 & B10 Status in Register v4:             UNRESOLVED (Verified)
Check 6: Current Milestone Status:                             PROTOCOL DESIGN UNDER REVIEW

OVERALL VERIFICATION: PASS [COMPLIANT]
========================================================================================
```

---

## 2. Integrity of Phase 8.0 Preregistration Baseline

The authoritative Phase 8.0 Acceptance Criteria document was verified via SHA-256 digest computation against its historical baseline:

| Artifact Path | Reference SHA-256 Digest | Live Computed SHA-256 Digest | Verification Status |
| :--- | :--- | :--- | :---: |
| `reports/phase8/phase8_0_acceptance_criteria.md` | `f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c` | `f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c` | **MATCH (MATCHED)** |

- **No Retrospective Alteration:** The original preregistration text (`DOR15(Late Life) <= 6.0% (<= 2 engines of 33)`) remains byte-for-byte unchanged.
- **Nature of Owner Determination:** Decision B1 represents a prospective Project Owner determination resolving an internal mathematical inconsistency prior to evaluation, not an unauthorized post-hoc amendment.

---

## 3. Cryptographic Baseline & Scope of Integrity Certification

The six designated protected repository artifacts were verified dynamically via SHA-256 computation:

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

## 4. Itemized Verification of Decision B1 Recording

1. **Dedicated Decision Record Created:**  
   Created [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`), documenting:
   - Decision ID: B1
   - Target Criterion: `CRIT-8.6.1`
   - Owner Determination: Option 1 Approved (Strict Percentage Standard)
   - Governing Threshold: $\text{DOR}_{15}(y \le 50) \le 6.0000\%$
   - Fixed Cohort: $N = 33$ late-life terminal test engines
   - Maximum Allowable Events: Exactly 1 engine ($k \le 1$, $3.0303\%$)
   - Integer Event Mapping:
     - $0 / 33 = 0.0000\% \implies \text{PASS}$
     - $1 / 33 = 3.0303\% \implies \text{PASS}$
     - $2 / 33 = 6.0606\% \implies \text{FAIL}$
     - $3 / 33 = 9.0909\% \implies \text{FAIL}$
   - Explicit prohibition against rounding $6.0606\%$ to $6.0\%$.
   - Explicit recognition that the parenthetical count $(\le 2\text{ engines})$ is formally superseded.
   - Approval source: Project Owner approval conveyed in conversation session on 2026-11-17.
   - Digital signature: Not claimed.
   - Execution authorization: Not granted.
2. **Versioned Synchronization of Decision Registers:**  
   - Generated [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v4.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v4.md), updating Decision B1 to **`OWNER APPROVED (OPTION 1)`** while preserving v1, v2, and v3 unedited.
   - Generated [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v2.md), updating Decision B1 status to **`OWNER APPROVED`** while preserving v1 unedited.
3. **Decisions B9 and B10 Preserved as Unresolved:**  
   - Decision B9 (`CRIT-8.6.3` NASA penalty ranking basis) remains explicitly marked as **`UNRESOLVED / PENDING OWNER DETERMINATION`**.
   - Decision B10 (Sequential bootstrap CI construction and random seed) remains explicitly marked as **`UNRESOLVED / PENDING OWNER DETERMINATION`**.

---

## 5. Milestone & Governance Status

- **Current Milestone Status:**  
  `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

- **Execution Embargo Confirmed:**  
  1. No model retraining, inference, prediction generation, or recalibration was performed.
  2. Implementation of Phase 8.6 experimental code (`src/vanguard/phase8/phase8_6_failure_risk.py`) remains strictly unauthorized.
  3. Phase 9 remains completely inactive.
  4. All experimental activities remain blocked pending final Project Owner sign-off on the full protocol suite.
