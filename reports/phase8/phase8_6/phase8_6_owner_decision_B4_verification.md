# VANGUARD Phase 8.6 — Decision B4 Governance Verification Record
## Verification of Project Owner Decision B4 Recording, Severe Overestimation Grid, and Register Synchronization

**Verification Date:** November 17, 2026 (2026-11-17)  
**Auditor Role:** Research Governance Documentation Engineer & Statistical Methodologist  
**Target Verification Suite:**
1. [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md) (`DEC-8.6-B4-v1`)
2. [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v5.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v5.md)
3. [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v7.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v7.md)
4. [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) (`DEC-8.6-B3-v1`)
5. [`reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md) (`ADD-8.6-CI-H2-001`)
6. [`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md)

**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW` (Experimental execution strictly unauthorized)

---

## 1. Executive Summary & Verification Findings

This document formally verifies the recording of Project Owner Decision B4 (**Severe Overestimation Tolerance Sensitivity Grid & Metric Definition**) and confirms that all research governance, version-traceability, mathematical definitions, strict inequality standards, and cryptographic integrity constraints are satisfied.

```
========================================================================================
                          GOVERNANCE VERIFICATION SUMMARY (DECISION B4)
========================================================================================
Check 1: Phase 8.0 Preregistration Hash (Acceptance Criteria): UNCHANGED (Verified)
Check 2: Six Designated Protected Assets SHA-256 Hashes:      MATCHED (Verified)
Check 3: Experimental Embargo (Retraining, Inference, Recal): ZERO EXECUTION (Verified)
Check 4: Decision B1 Status in Register v7 & Tracking v5:      OWNER APPROVED (Verified)
Check 5: Decision B2 Status in Register v7 & Tracking v5:      OWNER APPROVED (Verified)
Check 6: Decision B3 Status in Register v7 & Tracking v5:      OWNER APPROVED (Verified)
Check 7: Decision B4 Status in Register v7 & Tracking v5:      OWNER APPROVED (Verified)
Check 8: Strict Inequality Preserved (e_i > τ, NEVER >=):      COMPLIANT (Verified)
Check 9: Sensitivity Reporting & Hierarchy Preserved:          COMPLIANT (Verified)
Check 10: Decisions B5-B8 Status in Register v7 & Tracking v5: PENDING REVIEW (Verified)
Check 11: Decisions B9 & B10 Status in Register v7:            UNRESOLVED (Verified)
Check 12: Current Milestone Status:                            PROTOCOL DESIGN UNDER REVIEW

OVERALL VERIFICATION: PASS [COMPLIANT]
========================================================================================
```

---

## 2. Inventory of Created and Preserved Files

### 2.1 Newly Created Files
The following four versioned governance documents were created during this governance cycle:

| Document Path | Type | Purpose |
| :--- | :--- | :--- |
| `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md` | Formal Decision Record | Dedicated record of Project Owner Decision B4 (`DEC-8.6-B4-v1`) |
| `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v5.md` | Decision Tracker (v5) | Versioned owner decision matrix with B1, B2, B3, and B4 approved |
| `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v7.md` | Decision Register (v7) | Master decision register incorporating Decision B4 sign-off |
| `reports/phase8/phase8_6/phase8_6_owner_decision_B4_verification.md` | Verification Record | This closure verification deliverable |

### 2.2 Preserved Historical Files (Unmodified)
In accordance with strict research transparency and immutable audit trail principles, all predecessor records remain strictly preserved byte-for-byte:
- `reports/phase8/phase8_0_acceptance_criteria.md` (and all Phase 8.0 preregistration files).
- `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md` (`DEC-8.6-B1-v1`).
- `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md` (`DEC-8.6-B2-v1`).
- `reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md` (`DEC-8.6-B3-v1`).
- `reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md` (`ADD-8.6-CI-H2-001`).
- `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions.md` (v1), `v2.md`, `v3.md`, and `v4.md`.
- `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v1.md` through `v6.md`.
- `reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v4.md` and related errata.

---

## 3. Metric Formulation & Strict Inequality Verification

### 3.1 Mathematical Definition of $\text{DOR}_\tau(H)$
The Dangerous Overestimation Rate across a defined operational horizon $H$ under tolerance threshold $\tau$ is verified as:

$$\text{DOR}_\tau(H) = \frac{\sum_{i \in H} \mathbb{I}(\hat{y}_i - y_i > \tau)}{|H|} \times 100\%$$

* **Strict Inequality Verification:**  
  The mathematical condition is strictly $\hat{y}_i - y_i > \tau$. Errors where $\hat{y}_i - y_i = \tau$ do **NOT** count as dangerous overestimation events. Non-strict ($\ge$) inequality is strictly prohibited across all protocol definitions and prospective evaluation scripts.
* **Severe Overestimation Tolerance Grid:**
  - **Primary Benchmark:** $\tau = 15\text{ cycles}$.
  - **Sensitivity Threshold 1:** $\tau = 30\text{ cycles}$ (Full scheduled maintenance window).
  - **Sensitivity Threshold 2:** $\tau = 50\text{ cycles}$ (Major depot overhaul window).

### 3.2 Evaluation Horizon Hierarchy & Reporting Mandates
1. **Primary Horizon H3 ($y \le 50\text{ cycles}$, $N = 33\text{ engines}$):**  
   - Established pursuant to Decision B2 (`DEC-8.6-B2-v1`) as Primary Retrospective Diagnostic Evaluation Horizon.
   - Governs `CRIT-8.6.1`: $\text{DOR}_{15}(H3) \le 6.0000\%$, permitting at most 1 engine of 33 per Decision B1 (`DEC-8.6-B1-v1`).
   - Sensitivity results on H3 ($\tau = 30$ and $\tau = 50$) must be reported separately in dedicated sensitivity tables.
   - Sensitivity results **shall not** replace or override the primary $\tau = 15$ benchmark.
2. **Secondary Horizon H2 ($y \le 30\text{ cycles}$, $N = 25\text{ engines}$):**  
   - Established pursuant to Decision B3 (`DEC-8.6-B3-v1`) as Secondary Retrospective Near-Failure Diagnostic Horizon.
   - Evaluated under the approved one-sided 95% Clopper–Pearson upper confidence bound convention ($U \approx 11.29\%$) reconciled via Addendum `ADD-8.6-CI-H2-001`.
   - $\text{DOR}_\tau(H2)$ provides supplementary near-failure operational sensitivity; it does not supersede H3.
3. **Mandatory Epistemic Classification:**  
   Because NASA C-MAPSS FD001 test labels were unblinded during Phase 8.5 fine-grained life-stage evaluations, Phase 8.6 is strictly classified as a retrospective diagnostic evaluation, not independent confirmatory or test-set validation.

### 3.3 Historical Notation Discrepancy & Harmonization Note
In early protocol documentation ([`phase8_6_metric_definitions_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_metric_definitions_v1.md)):
- $\tau \in \{15, 30, 50\}$ was primarily categorized under Metric C: Severe Overestimation Rate ($\text{SOR}_\tau$) evaluated on the total population ($N=100$ or $13,096$).
- Metric D: Dangerous Overestimation Rate ($\text{DOR}(h, \tau)$) specified candidate tolerances $\tau \in \{10, 15\}$ across horizons $h \in \{10, 20, 30, 50\}$.
- **Harmonization:** Decision B4 formally integrates the severe overestimation grid $\tau \in \{15, 30, 50\}$ directly into horizon-stratified evaluations $\text{DOR}_\tau(H)$, designating H3 as primary and H2 as secondary, while retaining $\text{SOR}_\tau$ for unconditioned fleet-wide analyses. All historical drafts remain unmodified as immutable records.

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
| `results/phase8/phase8_5_sealed_test_predictions.csv` | `f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb` | **MATCHED** |

> [!IMPORTANT]
> **Scope of Cryptographic Certification:**  
> Cryptographic integrity certification is strictly and exclusively confined to the six designated protected artifacts listed above. Repository-wide immutability is neither claimed nor certified. Working governance documents, registers, and errata remain versioned under standard audit workflows.

---

## 5. Cross-Document Consistency Audit

| Parameter / Requirement | Target Standard | Register v7 | Tracker v5 | Decision B4 Record | Concordance Status |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Primary Overestimation Threshold | $\tau = 15\text{ cycles}$ | Section 5.1 | Section 3 | Section 1 | **100% Concordant** |
| Sensitivity Overestimation Grid | $\tau \in \{30, 50\text{ cycles}\}$ | Section 5.1 | Section 3 | Section 1 | **100% Concordant** |
| Strict Inequality Standard | $\hat{y}_i - y_i > \tau$ (strict $>$) | Section 5.1 | Section 3 | Section 2 | **100% Concordant** |
| Primary Diagnostic Horizon | Horizon H3 ($y \le 50$, $N=33$) | Section 3, 5 | Section 3 | Section 3 | **100% Concordant** |
| Secondary Diagnostic Horizon | Horizon H2 ($y \le 30$, $N=25$) | Section 3, 5 | Section 3 | Section 3 | **100% Concordant** |
| Decision B1 Binding Count | $\le 1$ engine ($\le 6.0000\%$) | Section 2.1 | Section 3 | Section 3 | **100% Concordant** |
| Decision B3 Approved CI Bound | One-sided 95% CP: $11.29\%$ | Section 4, 5 | Section 3 | Section 3 | **100% Concordant** |
| Sensitivity Non-Replacement | Sensitivity does not override $\tau=15$ | Section 5.1 | Section 3 | Section 3 | **100% Concordant** |
| Epistemic Classification | Retrospective Diagnostic Evaluation | Section 3 | Section 3 | Section 5 | **100% Concordant** |

---

## 6. Decision Status Tracking & Summary

| Decision ID | Focus Area | Status | Governing Document |
| :---: | :--- | :---: | :--- |
| **B1** | `CRIT-8.6.1` Discrete Count Reconciliation | **OWNER APPROVED (OPTION 1)** | `DEC-8.6-B1-v1` (Strict $\le 6.0000\%$, at most 1 engine) |
| **B2** | Primary Diagnostic Evaluation Horizon | **OWNER APPROVED** | `DEC-8.6-B2-v1` (H3 Primary Retro. Diag. $N=33$; H2 Secondary $N=25$) |
| **B3** | Secondary Near-Failure Horizon & CI Convention | **OWNER APPROVED** | `DEC-8.6-B3-v1` (H2 Secondary Retro. Near-Failure; 1-Sided 95% CP: 11.29%) |
| **B4** | Severe Overest. Grid & Metric Definition | **OWNER APPROVED** | `DEC-8.6-B4-v1` (Primary $\tau=15$, Sens: 30, 50; Strict $>$; H3 Pri., H2 Sec.) |
| **B5–B8** | Methodological Recommendations | **PENDING OWNER REVIEW** | Recommendations submitted in Decision Register v7 |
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
