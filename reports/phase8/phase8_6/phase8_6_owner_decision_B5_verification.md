# VANGUARD Phase 8.6 — Decision B5 Governance Verification Record
## Verification of Project Owner Decision B5 Recording, Asymmetric Loss Formulation, and Register Synchronization

**Verification Date:** November 17, 2026 (2026-11-17)  
**Auditor Role:** Research Governance Documentation Engineer & Statistical Methodologist  
**Target Verification Suite:**
1. [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B5_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B5_v1.md) (`DEC-8.6-B5-v1`)
2. [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v6.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v6.md)
3. [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v8.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v8.md)
4. [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md) (`DEC-8.6-B4-v1`)
5. [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) (`DEC-8.6-B3-v1`)
6. [`reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md) (`ADD-8.6-CI-H2-001`)
7. [`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md)

**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW` (Experimental execution strictly unauthorized)

---

## 1. Executive Summary & Verification Findings

This document formally verifies the recording of Project Owner Decision B5 (**Asymmetric Loss Function Definition, Penalty Ratios, & Methodological Qualifications**) and confirms that all research governance, version-traceability, sign-convention standards, epistemic qualifications, and cryptographic integrity constraints are satisfied.

```
========================================================================================
                          GOVERNANCE VERIFICATION SUMMARY (DECISION B5)
========================================================================================
Check 1: Phase 8.0 Preregistration Hash (Acceptance Criteria): UNCHANGED (Verified)
Check 2: Six Designated Protected Assets SHA-256 Hashes:      MATCHED (Verified)
Check 3: Experimental Embargo (Retraining, Inference, Recal): ZERO EXECUTION (Verified)
Check 4: Decision B1 Status in Register v8 & Tracking v6:      OWNER APPROVED (Verified)
Check 5: Decision B2 Status in Register v8 & Tracking v6:      OWNER APPROVED (Verified)
Check 6: Decision B3 Status in Register v8 & Tracking v6:      OWNER APPROVED (Verified)
Check 7: Decision B4 Status in Register v8 & Tracking v6:      OWNER APPROVED (Verified)
Check 8: Decision B5 Status in Register v8 & Tracking v6:      OWNER APPROVED (Verified)
Check 9: Sign Convention Consistency (e = ŷ - y, e > 0 as over):COMPLIANT (Verified)
Check 10: Mandatory Non-Economic Heuristic Qualifications:     COMPLIANT (Verified)
Check 11: Decisions B6-B8 Status in Register v8 & Tracking v6: PENDING REVIEW (Verified)
Check 12: Decisions B9 & B10 Status in Register v8:            UNRESOLVED (Verified)
Check 13: Current Milestone Status:                            PROTOCOL DESIGN UNDER REVIEW

OVERALL VERIFICATION: PASS [COMPLIANT]
========================================================================================
```

---

## 2. Inventory of Created and Preserved Files

### 2.1 Newly Created Files
The following four versioned governance documents were created during this governance cycle:

| Document Path | Type | Purpose |
| :--- | :--- | :--- |
| `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B5_v1.md` | Formal Decision Record | Dedicated record of Project Owner Decision B5 (`DEC-8.6-B5-v1`) |
| `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v6.md` | Decision Tracker (v6) | Versioned owner decision matrix with B1 through B5 approved |
| `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v8.md` | Decision Register (v8) | Master decision register incorporating Decision B5 sign-off |
| `reports/phase8/phase8_6/phase8_6_owner_decision_B5_verification.md` | Verification Record | This closure verification deliverable |

### 2.2 Preserved Historical Files (Unmodified)
In accordance with strict research transparency and immutable audit trail principles, all predecessor records remain strictly preserved byte-for-byte:
- `reports/phase8/phase8_0_acceptance_criteria.md` (and all Phase 8.0 preregistration files).
- `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md` (`DEC-8.6-B1-v1`).
- `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md` (`DEC-8.6-B2-v1`).
- `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md` (`DEC-8.6-B3-v1`).
- `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md` (`DEC-8.6-B4-v1`).
- `reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md` (`ADD-8.6-CI-H2-001`).
- `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions.md` (v1) through `v5.md`.
- `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v1.md` through `v7.md`.
- `reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v4.md` and related errata.

---

## 3. Loss Function Formulation & Sign Convention Verification

### 3.1 Prediction Error Sign Convention
The sign convention is verified across all Phase 8.6 protocol documents as:

$$e = \hat{y} - y = \text{predicted\_RUL} - \text{actual\_RUL}$$

* **Overestimation ($e > 0$):** Predicted RUL exceeds actual RUL. Represents unconservative, dangerous late calls (asset closer to failure than predicted).
* **Underestimation ($e \le 0$):** Predicted RUL is less than or equal to actual RUL. Represents conservative early calls (premature removal for inspection).
* **Concordance:** Verified in 100% agreement with `phase8_0_statistical_metrics_specification.md` (Section 2.7, NASA scoring $d_i = \hat{y}_i - y_i$) and `phase8_6_metric_definitions_v1.md` (Section 1.1).

### 3.2 Approved Linear Asymmetric Absolute Loss Function
The approved loss function is:

$$L_\kappa(e) = \begin{cases} 
\kappa \times |e|, & \text{when } e > 0 \quad (\text{Dangerous Overestimation}) \\ 
|e|, & \text{when } e \le 0 \quad (\text{Conservative Underestimation}) 
\end{cases}$$

* **Primary Benchmark Ratio:** $\kappa = 5:1$ (5.0x penalty weight on positive prediction errors).
* **Sensitivity Ratio 1:** $\kappa = 2:1$ (Moderate asymmetry).
* **Sensitivity Ratio 2:** $\kappa = 10:1$ (Severe risk-aversion).
* **Units of Measurement:** Direct cycle units, robust to squared outlier distortion.

### 3.3 Mandatory Epistemic & Methodological Qualifications
Pursuant to Decision B5:
1. **Heuristic Non-Economic Characterization:** The ratios ($\kappa = 5:1, 2:1, 10:1$) are heuristic research penalty weights. They are NOT empirical aviation maintenance costs, NOT validated safety-risk ratios, NOT evidence of actual operational economic loss, and NOT an established industry standard.
2. **Reporting Mandate:** The primary $\kappa = 5:1$ benchmark results must be reported separately from sensitivity ratios ($\kappa = 2:1, 10:1$). Sensitivity analyses shall NOT replace or override the primary benchmark.
3. **No Unapproved Gates:** Decision B5 introduces no acceptance thresholds or gates. Relative Asymmetric Inflation Ratio ($\text{RAIR}$) remains descriptive only.
4. **Horizon Hierarchy:** Horizon H3 ($y \le 50$, $N=33$) remains primary retrospective diagnostic horizon; Horizon H2 ($y \le 30$, $N=25$) remains secondary.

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

| Parameter / Requirement | Target Standard | Register v8 | Tracker v6 | Decision B5 Record | Concordance Status |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Primary Asymmetric Ratio | $\kappa = 5:1$ (overestimation 5.0x) | Section 5.1 | Section 3 | Section 1, 2 | **100% Concordant** |
| Sensitivity Penalty Ratios | $\kappa \in \{2:1, 10:1\}$ | Section 5.1 | Section 3 | Section 1, 3 | **100% Concordant** |
| Prediction Error Sign Convention | $e = \hat{y} - y$ ($e > 0$ = overestimation) | Section 5.1 | Section 3 | Section 2.1 | **100% Concordant** |
| Approved Loss Function Form | Linear absolute $L_\kappa(e)$ | Section 5.1 | Section 3 | Section 2.2 | **100% Concordant** |
| Heuristic Non-Economic Qual. | Non-economic heuristic research weights| Section 5.1 | Section 3 | Section 3 | **100% Concordant** |
| Sensitivity Non-Replacement | Sensitivity does not override $\kappa=5:1$ | Section 5.1 | Section 3 | Section 3.1 | **100% Concordant** |
| No Unapproved Gates | No new acceptance gates under B5 | Section 5.1 | Section 3 | Section 3.1 | **100% Concordant** |
| Primary Diagnostic Horizon | Horizon H3 ($y \le 50$, $N=33$) | Section 3, 5 | Section 3 | Section 4 | **100% Concordant** |
| Secondary Diagnostic Horizon | Horizon H2 ($y \le 30$, $N=25$) | Section 3, 5 | Section 3 | Section 4 | **100% Concordant** |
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
| **B6–B8** | Methodological Recommendations | **PENDING OWNER REVIEW** | Recommendations submitted in Decision Register v8 |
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
