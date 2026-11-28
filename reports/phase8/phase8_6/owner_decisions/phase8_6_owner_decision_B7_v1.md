# VANGUARD Phase 8.6 — Project Owner Decision Record
## Decision B7: Epistemic Study Classification (Retrospective Diagnostic / Failure-Risk Evaluation)

**Decision Record ID:** `DEC-8.6-B7-v1`  
**Decision Reference:** Category B Methodological Decision B7  
**Approved Classification:** **Retrospective Diagnostic / Failure-Risk Evaluation**  
**Governing Document:** [`reports/phase8/phase8_6/phase8_6_research_protocol_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_research_protocol_v1.md)  
**Decision Register:** [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v10.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v10.md)  
**Related Addendum:** [`reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md) (`ADD-8.6-EPIST-001`)  
**Date of Determination:** November 17, 2026 (2026-11-17)  
**Approval Source:** Project Owner approval conveyed in conversation session  
**Digital Signature:** Not claimed  
**Execution Authorization:** NOT GRANTED (Protocol design and governance review only)  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

---

## 1. Project Owner Determination

The Project Owner has formally reviewed the epistemic foundations of Phase 8.6 and has approved Decision B7:

```
========================================================================================
                          PROJECT OWNER OFFICIAL DETERMINATION
========================================================================================
Decision ID:             Decision B7
Decision Area:           Epistemic Study Classification
Status:                  OWNER APPROVED (OPTION 1)
Approval Date:           November 17, 2026 (2026-11-17)
Approved Classification: Retrospective Diagnostic / Failure-Risk Evaluation
Root Cause:              NASA C-MAPSS FD001 test labels were unblinded during Phase 8.5
Prohibition 1:           Phase 8.6 is NOT independent confirmatory validation
Prohibition 2:           FD001 terminal test cohort is NOT an untouched validation cohort
Evidential Scope:        Describes retrospective diagnostic evidence for frozen champion
                         and calibrator under specific FD001 evaluation conditions
Generalization Rule:     Must NOT be generalized into claims of prospective aviation
                         safety, real-world effectiveness, or deployment readiness
Analytic Validity:       Retrospective classification does NOT invalidate diagnostic
                         analyses; it defines their proper evidential boundaries
Gate Status:             NO new confirmatory claims or acceptance gates are created
Preregistration Status:  Phase 8.0 preregistration remains strictly unchanged
Execution Authorization: NOT GRANTED (Planning and protocol definition phase only)
========================================================================================
```

---

## 2. Mandatory Epistemic Classification

Phase 8.6 is formally and bindingly classified as a **Retrospective Diagnostic / Failure-Risk Evaluation**.

### 2.1 Scientific & Governance Rationale
In high-integrity machine learning, biostatistics, and aerospace safety governance, a study cannot be characterized as a prospective or independent "confirmatory validation" if the evaluation procedures, error metrics, or subcohort thresholds are formulated after—or executed concurrently with—prior exposure to the ground-truth test labels.

During Phase 8.5 fine-grained life-stage robustness evaluations ([`reports/phase8/phase8_5_post_execution_forensic_audit_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5/phase8_5_post_execution_forensic_audit_v1.md)), the ground-truth test labels for all 100 NASA C-MAPSS FD001 test engines (`data/raw/CMAPSS/RUL_FD001.txt`) were unblinded, evaluated, and published in repository artifacts.

### 2.2 Binding Evidential Boundaries
Pursuant to this determination:
1. **Not Independent Confirmatory Validation:** Phase 8.6 **is NOT** an independent confirmatory validation. All claims, headings, or descriptors in early drafts referring to Phase 8.6 as a "confirmatory study" or "confirmatory validation" are formally superseded.
2. **Not an Untouched Cohort:** The FD001 terminal test cohort ($N=100$) and its late-life subcohorts (Horizon H3 $N=33$, Horizon H2 $N=25$) **are NOT** untouched, blind, or independent validation cohorts.
3. **Proper Evidential Scope:** Phase 8.6 findings describe retrospective diagnostic evidence for the frozen Phase 7 champion pipeline (`final_xgboost_pipeline.joblib`) and Phase 8.2 conformal calibrator (`phase8_2_conformal_calibrator.joblib`) under the specific, known evaluation conditions of the FD001 test split.
4. **Generalization Prohibition:** Results **must NOT** be generalized into claims of prospective aviation safety, real-world operational fleet effectiveness, or independently validated airworthiness deployment readiness.
5. **Preservation of Analytic Utility:** This retrospective classification does **NOT** invalidate the mathematical rigor, forensic utility, or engineering relevance of the failure-risk analyses; rather, it rigorously defines their proper evidential boundaries and protects against methodological overclaiming.
6. **No New Gates Created:** Decision B7 introduces no new confirmatory criteria or acceptance gates.
7. **Preregistration Immutability:** The frozen Phase 8.0 acceptance criteria ([`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md)) remain byte-for-byte unchanged.

---

## 3. Preservation of Approved Preceding Determinations

Decision B7 operates in complete alignment with all previously approved Project Owner determinations:

* **Decision B1 (`DEC-8.6-B1-v1`):** Strict interpretation of `CRIT-8.6.1` ($\text{DOR}_{15}(y \le 50) \le 6.0000\%$, permitting at most 1 engine of 33).
* **Decision B2 (`DEC-8.6-B2-v1`):** Horizon H3 ($y \le 50$, $N=33$) designated as Primary Retrospective Diagnostic Horizon; Horizon H2 ($y \le 30$, $N=25$) as Secondary Horizon.
* **Decision B3 (`DEC-8.6-B3-v1` & `ADD-8.6-CI-H2-001`):** Horizon H2 designated as Secondary Retrospective Near-Failure Diagnostic Horizon with approved one-sided 95% Clopper–Pearson upper bound convention ($U \approx 11.29\%$).
* **Decision B4 (`DEC-8.6-B4-v1`):** Severe overestimation grid (Primary $\tau=15\text{ cycles}$; Sensitivity $\tau \in \{30, 50\text{ cycles}\}$; strict inequality $\hat{y}_i - y_i > \tau$; H3 primary, H2 secondary).
* **Decision B5 (`DEC-8.6-B5-v1`):** Asymmetric loss framework (Primary $\kappa = 5:1$; Sensitivity $\kappa \in \{2:1, 10:1\}$; Linear Asymmetric Absolute Loss $L_\kappa(e)$; heuristic research penalty weights).
* **Decision B6 (`DEC-8.6-B6-v1`):** Sequential estimand primacy (Primary: Engine-Weighted $\hat{\theta}_{\text{engine}}$; Secondary: Cycle-Weighted $\hat{\theta}_{\text{cycle}}$; engine-clustered bootstrapping; Decision B10 CI method and seed reserved).

None of these decisions are reinterpreted, diluted, or modified by Decision B7.

---

## 4. Governance Constraints & Integrity Checklist

| Integrity Item | Status | Verification Note |
| :--- | :---: | :--- |
| Formal Epistemic Classification | **APPROVED** | Retrospective Diagnostic / Failure-Risk Evaluation |
| Confirmatory Claims Prohibited | **ENFORCED** | No claims of independent confirmatory validation |
| Untouched Cohort Claims Prohibited | **ENFORCED** | FD001 cohort recognized as previously exposed |
| Real-World Safety Claims Prohibited | **ENFORCED** | Findings limited to FD001 diagnostic scope |
| Analytic Validity Preserved | **CONFIRMED** | Evidential boundaries properly contextualized |
| No New Gates Created | **VERIFIED** | Gate 8.6 criteria evaluated as historical benchmarks |
| Preceding Decisions Preserved | **VERIFIED** | B1 through B6 preserved unchanged |
| Phase 8.0 Baseline Unmodified | **VERIFIED** | `f9b5bc0e...` preserved byte-for-byte |
| Execution Embargo Active | **VERIFIED** | Protocol definition only; zero execution |
