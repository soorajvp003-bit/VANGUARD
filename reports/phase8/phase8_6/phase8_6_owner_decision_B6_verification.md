# VANGUARD Phase 8.6 — Decision B6 Governance Verification Record
## Verification of Project Owner Decision B6 Recording, Sequential Estimands, and Register Synchronization

**Verification Date:** November 17, 2026 (2026-11-17)  
**Auditor Role:** Research Governance Documentation Engineer & Statistical Methodologist  
**Target Verification Suite:**
1. [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B6_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B6_v1.md) (`DEC-8.6-B6-v1`)
2. [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v7.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v7.md)
3. [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v9.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v9.md)
4. [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B5_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B5_v1.md) (`DEC-8.6-B5-v1`)
5. [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md) (`DEC-8.6-B4-v1`)
6. [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) (`DEC-8.6-B3-v1`)
7. [`reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md) (`ADD-8.6-CI-H2-001`)
8. [`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md)

**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW` (Experimental execution strictly unauthorized)

---

## 1. Executive Summary & Verification Findings

This document formally verifies the recording of Project Owner Decision B6 (**Sequential Estimand Primacy, Dual-Reporting Standard, & Clustered Uncertainty Methodology**) and confirms that all research governance, version-traceability, mathematical estimand formulations, engine-clustering rules, and cryptographic integrity constraints are satisfied.

```
========================================================================================
                          GOVERNANCE VERIFICATION SUMMARY (DECISION B6)
========================================================================================
Check 1: Phase 8.0 Preregistration Hash (Acceptance Criteria): UNCHANGED (Verified)
Check 2: Six Designated Protected Assets SHA-256 Hashes:      MATCHED (Verified)
Check 3: Experimental Embargo (Retraining, Inference, Recal): ZERO EXECUTION (Verified)
Check 4: Decision B1 Status in Register v9 & Tracking v7:      OWNER APPROVED (Verified)
Check 5: Decision B2 Status in Register v9 & Tracking v7:      OWNER APPROVED (Verified)
Check 6: Decision B3 Status in Register v9 & Tracking v7:      OWNER APPROVED (Verified)
Check 7: Decision B4 Status in Register v9 & Tracking v7:      OWNER APPROVED (Verified)
Check 8: Decision B5 Status in Register v9 & Tracking v7:      OWNER APPROVED (Verified)
Check 9: Decision B6 Status in Register v9 & Tracking v7:      OWNER APPROVED (Verified)
Check 10: Mandatory Separate Reporting (Engine-Wt & Cycle-Wt): COMPLIANT (Verified)
Check 11: Engine-Clustered Bootstrap Structure Preserved:      COMPLIANT (Verified)
Check 12: Decision B10 CI Method & Seed Reserved:              COMPLIANT (Unresolved)
Check 13: Decisions B7 & B8 Status in Register v9:             PENDING REVIEW (Verified)
Check 14: Decisions B9 & B10 Status in Register v9:            UNRESOLVED (Verified)
Check 15: Current Milestone Status:                            PROTOCOL DESIGN UNDER REVIEW

OVERALL VERIFICATION: PASS [COMPLIANT]
========================================================================================
```

---

## 2. Inventory of Created and Preserved Files

### 2.1 Newly Created Files
The following four versioned governance documents were created during this governance cycle:

| Document Path | Type | Purpose |
| :--- | :--- | :--- |
| `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B6_v1.md` | Formal Decision Record | Dedicated record of Project Owner Decision B6 (`DEC-8.6-B6-v1`) |
| `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v7.md` | Decision Tracker (v7) | Versioned owner decision matrix with B1 through B6 approved |
| `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v9.md` | Decision Register (v9) | Master decision register incorporating Decision B6 sign-off |
| `reports/phase8/phase8_6/phase8_6_owner_decision_B6_verification.md` | Verification Record | This closure verification deliverable |

### 2.2 Preserved Historical Files (Unmodified)
In accordance with strict research transparency and immutable audit trail principles, all predecessor records remain strictly preserved byte-for-byte:
- `reports/phase8/phase8_0_acceptance_criteria.md` (and all Phase 8.0 preregistration files).
- `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md` through `B5_v1.md`.
- `reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md` (`ADD-8.6-CI-H2-001`).
- `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions.md` (v1) through `v6.md`.
- `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v1.md` through `v8.md`.
- `reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v4.md` and related errata.

---

## 3. Sequential Estimands & Statistical Methodology Verification

### 3.1 Estimand Formulations & Roles
1. **Primary Engine-Weighted Estimand ($\hat{\theta}_{\text{engine}}$):**
   - **Procedure:** Metric calculated separately for each eligible engine trajectory ($\hat{\theta}_i = \frac{1}{T_i} \sum_{t=1}^{T_i} m(e_{i,t})$), then aggregated by taking the unweighted arithmetic mean across engines ($\hat{\theta}_{\text{engine}} = \frac{1}{N} \sum_{i=1}^N \hat{\theta}_i$).
   - **Weighting:** Every engine carries equal weight ($1/N = 1/100$), regardless of trajectory length.
   - **Primacy Rationale:** Prevents long trajectories ($T=303$) from dominating fleet summaries and masking poor tracking on short, rapidly failing engines ($T=31$).
2. **Secondary Cycle-Weighted Estimand ($\hat{\theta}_{\text{cycle}}$):**
   - **Procedure:** All eligible observations pooled ($\mathcal{D}_{\text{pool}}$), then evaluated collectively ($\hat{\theta}_{\text{cycle}} = \frac{1}{N_{\text{total}}} \sum_{i=1}^N \sum_{t=1}^{T_i} m(e_{i,t})$).
   - **Weighting:** Proportional to airborne flight cycles ($T_i / N_{\text{total}}$).
   - **Operational Role:** Secondary observation-level summary reflecting cumulative flight-hour exposure.
3. **Prohibition of Conflation:** The two estimands represent distinct operational dimensions. They must be reported separately in dedicated columns and never conflated or substituted.

### 3.2 Engine-Clustered Uncertainty Methodology
* **Autocorrelation Rule:** Flight cycles within an engine trajectory display severe temporal autocorrelation. **Treating individual engine-cycle observations as independent units is strictly prohibited.**
* **Clustering Mechanism:** Resampling must be conducted at the **engine unit level** ($\text{Engine ID} \in \{1, \dots, N\}$), keeping each sampled engine's entire trajectory intact.
* **Reservation for Decision B10:** Decision B6 approves the engine-clustering structure. The specific bootstrap CI construction (Empirical Percentile vs. BCa) and random seed are NOT finalized under B6; they remain strictly governed by Decision B10 (UNRESOLVED).

### 3.3 Population Separation & Evaluation Scope
* **Population Segregation:** Sequential trajectory evaluation ($N=100\text{ engines}$, $13,096\text{ cycles}$) is strictly segregated from terminal snapshot evaluations.
* **Terminal Horizons Preserved:** Horizon H3 ($y \le 50$, $N=33$) remains the primary terminal retrospective diagnostic horizon; Horizon H2 ($y \le 30$, $N=25$) remains secondary.
* **Epistemic Classification:** Retrospective Diagnostic Evaluation (due to test label unblinding in Phase 8.5). Phase 8.6 must not be described as independent confirmatory validation.

---

## 4. Cryptographic Baseline & Integrity Certification

### 4.1 Phase 8.0 Preregistration Integrity
Dynamic SHA-256 digest computation confirmed byte-for-byte immutability of the frozen Phase 8.0 acceptance criteria:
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
| `results/phase8/phase8_5/sealed_test_predictions.csv` | `f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb` | **MATCHED** |

> [!IMPORTANT]
> **Scope of Cryptographic Certification:**  
> Cryptographic integrity certification is strictly and exclusively confined to the six designated protected artifacts listed above. Repository-wide immutability is neither claimed nor certified. Working governance documents, registers, and errata remain versioned under standard audit workflows.

---

## 5. Cross-Document Consistency Audit

| Parameter / Requirement | Target Standard | Register v9 | Tracker v7 | Decision B6 Record | Concordance Status |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Primary Sequential Estimand | Engine-Weighted ($\hat{\theta}_{\text{engine}}$)| Section 6.1 | Section 3 | Section 1, 2.1 | **100% Concordant** |
| Secondary Sequential Estimand | Cycle-Weighted ($\hat{\theta}_{\text{cycle}}$) | Section 6.2 | Section 3 | Section 1, 2.2 | **100% Concordant** |
| Separate Reporting Mandate | Mandatory separate reporting; no conflation| Section 6.3 | Section 3 | Section 2 | **100% Concordant** |
| Uncertainty Clustering | Engine-clustered bootstrap (Engine IDs) | Section 6.3 | Section 3 | Section 3.2 | **100% Concordant** |
| Cycle Independence Rule | Individual cycles NOT independent units | Section 6.3 | Section 3 | Section 3.2 | **100% Concordant** |
| Decision B10 Reservation | Bootstrap CI method and seed reserved | Section 6.3 | Section 3 | Section 3.2 | **100% Concordant** |
| Population Separation | Sequential distinct from terminal snapshots | Section 6 | Section 3 | Section 4 | **100% Concordant** |
| Terminal Horizons Preserved | H3 ($N=33$) primary; H2 ($N=25$) secondary | Section 3, 5 | Section 3 | Section 4 | **100% Concordant** |
| Epistemic Classification | Retrospective Diagnostic Evaluation | Section 3 | Section 3 | Section 4 | **100% Concordant** |

---

## 6. Decision Status Tracking & Summary

| Decision ID | Focus Area | Status | Governing Document |
| :---: | :--- | :---: | :--- |
| **B1** | `CRIT-8.6.1` Discrete Count Reconciliation | **OWNER APPROVED (OPTION 1)** | `DEC-8.6-B1-v1` (Strict $\le 6.0000\%$, at most 1 engine) |
| **B2** | Primary Diagnostic Evaluation Horizon | **OWNER APPROVED** | `DEC-8.6-B2-v1` (H3 Primary Retro. Diag. $N=33$; H2 Secondary $N=25$) |
| **B3** | Secondary Near-Failure Horizon & CI Convention | **OWNER APPROVED** | `DEC-8.6-B3-v1` (H2 Secondary Retro. Near-Failure; 1-Sided 95% CP: 11.29%) |
| **B4** | Severe Overest. Grid & Metric Definition | **OWNER APPROVED** | `DEC-8.6-B4-v1` (Primary $\tau=15$, Sens: 30, 50; Strict $>$; H3 Pri., H2 Sec.) |
| **B5** | Asymmetric Loss Function & Penalty Ratios | **OWNER APPROVED** | `DEC-8.6-B5-v1` (Primary $\kappa=5:1$, Sens: 2:1, 10:1; Linear $L_\kappa(e)$) |
| **B6** | Sequential Estimand Primacy & Clustered Boot. | **OWNER APPROVED** | `DEC-8.6-B6-v1` (Primary Engine-Weighted, Secondary Cycle-Weighted) |
| **B7, B8** | Methodological Recommendations | **PENDING OWNER REVIEW** | Recommendations submitted in Decision Register v9 |
| **B9** | `CRIT-8.6.3` NASA Penalty Ranking Standard | **UNRESOLVED / PENDING** | Pending Project Owner determination (Options A, B, C) |
| **B10** | Sequential Bootstrap CI Method & Random Seed | **UNRESOLVED / PENDING** | Pending Project Owner determination (Options 1, 2) |

---

## 7. Milestone & Governance Status

- **Current Milestone Status:**  
  `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

- **Execution Embargo Confirmed:**  
  1. No experimental code was written or executed (`src/vanguard/phase8/phase8_6_failure_risk.py` has not been implemented).
  2. Zero model retraining, zero inference, zero prediction generation, and zero recalibration occurred.
  3. Phase 9 remains completely inactive.
  4. Implementation and execution remain paused pending Project Owner determination on the remaining Category B decisions (specifically B9 and B10) and full protocol sign-off.
