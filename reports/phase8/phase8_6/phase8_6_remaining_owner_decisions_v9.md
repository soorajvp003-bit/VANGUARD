# VANGUARD Phase 8.6 — Project Owner Gating Decision Matrix (v9)
## Actionable Methodological Decisions Requiring Project Owner Sign-Off

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v9.md`  
**Date:** November 17, 2026 (2026-11-17)  
**Governing Register:** [`phase8_6_protocol_decision_register_v11.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v11.md)  
**Lead Auditor & Methodologist:** Independent Research Methodologist, Statistical Auditor, and Governance Reviewer  
**Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Gate:** **IMPLEMENTATION AND EXPERIMENTAL EXECUTION REMAIN STRICTLY UNAUTHORIZED**

---

## 1. Executive Summary & Purpose

This document delivers Revision v9 of the **Project Owner Gating Decision Matrix**, tracking all Category B Methodological Decisions before Phase 8.6 implementation code (`src/vanguard/phase8/phase8_6_failure_risk.py`) can be authorized.

### Revision v9 Change Notice:
- **Decisions B1 through B7 Retained as Approved:**
  - Decision B1: Strict $\text{DOR}_{15} \le 6.0000\%$ standard ($\le 1$ engine of 33) recorded under [`DEC-8.6-B1-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md).
  - Decision B2: Horizon H3 ($y \le 50$, $N=33$) Primary Diagnostic Horizon, Horizon H2 ($y \le 30$, $N=25$) Secondary recorded under [`DEC-8.6-B2-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md).
  - Decision B3: Horizon H2 Secondary Near-Failure Horizon and 1-sided 95% CP bound $11.29\%$ recorded under [`DEC-8.6-B3-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) and reconciled via Addendum [`ADD-8.6-CI-H2-001`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md).
  - Decision B4: Severe Overestimation Grid (Primary $\tau=15$; Sensitivity $\tau \in \{30, 50\}$; strict $>$) recorded under [`DEC-8.6-B4-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md).
  - Decision B5: Asymmetric Loss Framework (Primary $\kappa = 5:1$; Sensitivity $\kappa \in \{2:1, 10:1\}$; Linear Loss $L_\kappa(e)$; heuristic non-economic qualifications) recorded under [`DEC-8.6-B5-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B5_v1.md).
  - Decision B6: Sequential Estimand Primacy (Primary: Engine-Weighted $\hat{\theta}_{\text{engine}}$; Secondary: Cycle-Weighted $\hat{\theta}_{\text{cycle}}$; engine-clustered bootstrapping; Decision B10 reserved) recorded under [`DEC-8.6-B6-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B6_v1.md).
  - Decision B7: Epistemic Study Classification (Retrospective Diagnostic / Failure-Risk Evaluation) recorded under [`DEC-8.6-B7-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B7_v1.md), traceably reconciled via Addendum [`ADD-8.6-EPIST-001`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md), and clarified via Correction Notice [`CORR-8.6-EPIST-001`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md).
- **Decision B8 Formally Approved:** Project Owner approval of **Decision B8 (Exploratory Diagnostic Gates & Loss Sensitivity Metrics)** is formally recorded under [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B8_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B8_v1.md) (`DEC-8.6-B8-v1`):
  - $\text{FSR}_{10}$ is retained as an **exploratory diagnostic metric only** (report $k$, $N=7$, $k/N$; no pass/fail gate; not confirmatory).
  - $\text{RAIR}$ is retained as a **descriptive sensitivity metric only**; any unapproved gate (such as $\text{RAIR} \le 3.50$) is removed; report as `NA` if denominator ($\text{MAE}$) is zero; preserves approved B5 loss function.
  - **New acceptance gates created: NONE.**
- **Decisions B9 and B10 Retained as Unresolved:** Decision B9 (CRIT-8.6.3 NASA penalty ranking) and Decision B10 (bootstrap CI method and seed) remain unresolved pending Project Owner determination.
- **Historical Preservation:** Predecessor versions v1 through v8 remain preserved unedited in the repository.

---

## 2. Category B Methodological Decision Matrix (v9)

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   REMAINING OWNER DECISIONS SUMMARY (v9)                               │
├────┬─────────────────────────────┬─────────────────────────────────────────────────┬───────────────────┤
│ #  │ Decision Area               │ Primary Options                                 │ Status / Decision │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B1 │ CRIT-8.6.1 Discrete Count   │ Opt 1: Strict <=1 eng (3.0303%, DOR_15 <= 6.0%) │ OWNER APPROVED    │
│    │ Reconciliation              │ Opt 2: Amend threshold to 6.0606% (<=2 eng)     │ Option 1 Approved │
│    │                             │                                                 │ (DEC-8.6-B1-v1)   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B2 │ Diagnostic Horizon Focus    │ Opt 1: Adopt Horizon H3 (y <= 50, N=33) Primary │ OWNER APPROVED    │
│    │ Designation                 │ Opt 2: Adopt Horizon H2 (y <= 30, N=25) Primary │ Option 1 Approved │
│    │                             │                                                 │ (DEC-8.6-B2-v1)   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B3 │ Near-Failure Diagnostic H.  │ Opt 1: Adopt H2 (y <= 30, N=25) as Secondary    │ OWNER APPROVED    │
│    │ & CI Upper Bound Convention │        Approved 1-sided 95% CP bound: 11.29%    │ Option 1 Approved │
│    │                             │ Opt 2: Adopt two-sided 95% interval (13.72%)    │ (DEC-8.6-B3-v1)   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B4 │ Severe Overest. Sensitivity │ Opt 1: Benchmark τ=15; Sensitivity τ in{30, 50} │ OWNER APPROVED    │
│    │ Grid & Strict Inequality    │        Strict inequality: (ŷ - y) > τ           │ Option 1 Approved │
│    │                             │ Opt 2: Weak inequality: (ŷ - y) >= τ            │ (DEC-8.6-B4-v1)   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B5 │ Asymmetric Loss Benchmark   │ Opt 1: Benchmark κ=5:1; Sensitivity: 2:1, 10:1  │ OWNER APPROVED    │
│    │ & Linear Absolute Form      │        Linear loss L_κ(e); Heuristic weights;   │ Option 1 Approved │
│    │                             │        Mandate reporting absolute loss + MAE    │ (DEC-8.6-B5-v1)   │
│    │                             │ Opt 2: Squared loss or single fixed penalty     │                   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B6 │ Sequential Estimand Primacy │ Opt 1: Primary Engine-Weighted, Secondary Cycle │ OWNER APPROVED    │
│    │ & Clustered Uncertainty     │        Mandatory separate reporting; Clustered  │ Option 1 Approved │
│    │                             │        bootstrapping; B10 CI & seed reserved    │ (DEC-8.6-B6-v1)   │
│    │                             │ Opt 2: Primary Cycle-Weighted                   │                   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B7 │ Epistemic Study Status      │ Opt 1: Retrospective Diagnostic / Risk Eval.    │ OWNER APPROVED    │
│    │ & Scope Boundaries          │        (Label exposure in 8.5; Non-confirmatory)│ Option 1 Approved │
│    │                             │ Opt 2: Claim confirmatory validation (Rejected) │ (DEC-8.6-B7-v1)   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B8 │ Exploratory Diagnostic      │ Opt 1: FSR_10 exploratory only (report k, N,    │ OWNER APPROVED    │
│    │ Gates & RAIR Disposition    │        k/N); RAIR descriptive only (report NA   │ Option 1 Approved │
│    │                             │        if MAE=0); Zero new acceptance gates     │ (DEC-8.6-B8-v1)   │
│    │                             │ Opt 2: Create pass/fail gates (Rejected)        │                   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B9 │ CRIT-8.6.3 NASA Penalty     │ Opt A: Terminal snapshot ranking (h(d_last))    │ UNRESOLVED        │
│    │ Ranking Standard            │ Opt B: Cumulative sequential ranking (∑ h(d_t)) │ Pending Review    │
│    │                             │ Opt C: Mean sequential trajectory ranking       │ (Opt A Recomm.)   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B10│ Sequential Bootstrap CI     │ Opt 1: Empirical Percentile Bootstrap (Seed 42) │ UNRESOLVED        │
│    │ Method & Random Seed        │ Opt 2: BCa Bootstrap Interval with custom seed  │ Pending Review    │
│    │                             │                                                 │ (Opt 1 Recomm.)   │
└────┴─────────────────────────────┴─────────────────────────────────────────────────┴───────────────────┘
```

---

## 3. Detailed Decision Profiles & Approved Determinations

### Decision B1: `CRIT-8.6.1` Discrete Integer Threshold Reconciliation
* **Status:** **OWNER APPROVED (OPTION 1)** on November 17, 2026 (`DEC-8.6-B1-v1`).
* **Approved Standard:** Enforce strict numerical criterion $\text{DOR}_{15}(y \le 50) \le 6.0000\%$, permitting at most 1 engine ($1/33 = 3.0303\%$). Exactly 2 engines fails ($2/33 = 6.0606\%$). Rounding is strictly prohibited.

---

### Decision B2: Primary Diagnostic Evaluation Horizon Designation
* **Status:** **OWNER APPROVED** on November 17, 2026 (`DEC-8.6-B2-v1`).
* **Approved Standard:** Adopt **Horizon H3 ($y \le 50\text{ cycles}$, $N=33\text{ engines}$)** as the **Primary Retrospective Diagnostic Evaluation Horizon**. Adopt Horizon H2 ($y \le 30\text{ cycles}$, $N=25\text{ engines}$) as the Secondary Operational Near-Failure Horizon. H3 is designated retrospective diagnostic, not independent confirmatory.

---

### Decision B3: Secondary Near-Failure Horizon Designation & CI Upper Bound Convention
* **Status:** **OWNER APPROVED** on November 17, 2026 (`DEC-8.6-B3-v1`).
* **Approved Standard:** Adopt Horizon H2 ($y \le 30\text{ cycles}$, $N=25\text{ engines}$) as the **Secondary Retrospective Near-Failure Diagnostic Horizon**. Approved the **one-sided 95% Clopper–Pearson upper confidence bound convention ($U \approx 11.29\%$)** for zero observed events ($k=0$), reconciled via Addendum [`reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md) (`ADD-8.6-CI-H2-001`).

---

### Decision B4: Severe Overestimation Tolerance Sensitivity Grid & Metric Definition
* **Status:** **OWNER APPROVED** on November 17, 2026 (`DEC-8.6-B4-v1`).
* **Approved Standard:** Primary severe overestimation threshold $\tau = 15\text{ cycles}$; Sensitivity thresholds $\tau \in \{30, 50\text{ cycles}\}$. Metric definition enforces **strict inequality**: $\text{DOR}_\tau(H) = \frac{1}{|H|} \sum_{i \in H} \mathbb{I}(\hat{y}_i - y_i > \tau) \times 100\%$. Primary horizon remains H3; secondary remains H2.

---

### Decision B5: Asymmetric Loss Penalty Ratios, Functional Form, & Qualifications
* **Status:** **OWNER APPROVED** on November 17, 2026 (`DEC-8.6-B5-v1`).
* **Approved Standard:** Primary asymmetric loss penalty ratio $\kappa = 5:1$; Sensitivity ratios $\kappa \in \{2:1, 10:1\}$. Loss function is Linear Asymmetric Absolute Loss: $L_\kappa(e) = \kappa|e|$ for $e > 0$ (overestimation) and $|e|$ for $e \le 0$ (underestimation). Formally qualified as heuristic research penalty weights, not real-world economic valuations or certified airworthiness safety margins. Absolute loss $\overline{L}_\kappa(H)$ must always be reported alongside $\text{MAE}$.

---

### Decision B6: Sequential Estimand Primacy & Clustered Uncertainty Methodology
* **Status:** **OWNER APPROVED** on November 17, 2026 (`DEC-8.6-B6-v1`).
* **Approved Standard:** **Engine-Weighted Sequential Estimand ($\hat{\theta}_{\text{engine}}$)** approved as Primary sequential estimand; **Cycle-Weighted Sequential Estimand ($\hat{\theta}_{\text{cycle}}$)** approved as Secondary sequential estimand. Both must be reported separately. Uncertainty estimation mandates **engine-clustered bootstrapping** (resampling entire engine trajectories as independent clusters). Decision B10 CI method and random seed reserved.

---

### Decision B7: Epistemic Study Classification & Evidential Boundaries
* **Status:** **OWNER APPROVED (OPTION 1)** on November 17, 2026 (`DEC-8.6-B7-v1`).
* **Approved Standard:**
  * **Formal Classification:** **Retrospective Diagnostic / Failure-Risk Evaluation**.
  * **Methodological Trigger:** Ground-truth test labels for NASA C-MAPSS FD001 ($N=100$) were unblinded during Phase 8.5 fine-grained life-stage evaluations (`phase8_5_post_execution_forensic_audit_v1.md`).
  * **Evidential Scope:** Phase 8.6 is NOT independent confirmatory validation; the FD001 cohort is NOT an untouched validation benchmark. Findings provide diagnostic performance evidence under specified FD001 conditions.
  * **Generalization Prohibition:** Results shall not be generalized into prospective claims of flight safety, operational fleet effectiveness, or certified deployment readiness.
  * **Reconciliation Addendum & Correction Notice:** Historical occurrences of "confirmatory" terminology across predecessor documents are traceably reconciled and superseded via Addendum [`reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md) (`ADD-8.6-EPIST-001`) and accompanied by Correction Notice [`reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md) (`CORR-8.6-EPIST-001`). Predecessors preserved unedited.
  * **Integrity Guarantee:** The retrospective classification does not invalidate diagnostic analyses; no new gates are created, and Phase 8.0 preregistration remains unchanged.

---

### Decision B8: Exploratory Diagnostic Gates & RAIR Operational Disposition
* **Status:** **OWNER APPROVED** on November 17, 2026 (`DEC-8.6-B8-v1`).
* **Approved Standard:**
  * **$\text{FSR}_{10}$ Disposition:** Retained strictly as an **exploratory diagnostic metric**. Report observed count $k$, applicable denominator ($N = 7$ for Stage 1 terminal snapshots, $n = 17$ for sequential cycles if evaluated), and observed rate $k/N$. No pass/fail acceptance gate or threshold is introduced. Must NOT be described as an approved confirmatory gate. Proposed draft gate `CRIT-8.6.4 (FSR_10 = 0.0%)` is formally rejected and superseded.
  * **$\text{RAIR}$ Disposition:** Retained strictly as an **auxiliary descriptive sensitivity metric** for comparing asymmetric penalty inflation against symmetric baseline loss ($\kappa = 1.0$). Any unapproved gate (such as draft `CRIT-8.6.5: RAIR_2,5:1 <= 3.50`) is removed. No new threshold is created. Report as `NA` if denominator ($\text{MAE}$) is zero. Preserves approved Decision B5 loss function. Cannot override primary asymmetric loss results.
  * **New Acceptance Gates:** **NONE (Zero new gates created)**.

---

### Decisions B9 and B10 (Unresolved in Revision v9)
* **Decision B9 (`CRIT-8.6.3` NASA Penalty Ranking Standard):** Option A (Terminal snapshot ranking) vs. Option B (Cumulative sequential) vs. Option C (Mean sequential). **Status: UNRESOLVED / PENDING OWNER DETERMINATION.**
* **Decision B10 (Sequential Bootstrap CI Method & Random Seed):** Option 1 (Empirical Percentile Bootstrap with Seed 42) vs. Option 2 (BCa Bootstrap). **Status: UNRESOLVED / PENDING OWNER DETERMINATION.**

---

## 4. Formal Project Owner Master Sign-Off Block

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        PROJECT OWNER MASTER DETERMINATION SIGN-OFF (v9)                │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Project Owner Authority:       Project Owner (Approvals Conveyed 2026-11-17)           │
│ Authentication Mode:           Explicit approval communicated via conversation session │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ SUMMARY OF DETERMINATIONS:                                                             │
│ Decision B1 (CRIT-8.6.1):      [X] OPTION 1 APPROVED (Strict <=1 eng / DOR15 <= 6.0%)  │
│                                    (Formal Record: DEC-8.6-B1-v1, Dated 2026-11-17)    │
│ Decision B2 (Diag. Horizon):   [X] OPTION 1 APPROVED (H3 Primary Retro. Diag., N=33;  │
│                                    H2 Secondary Operational, N=25)                     │
│                                    (Formal Record: DEC-8.6-B2-v1, Dated 2026-11-17)    │
│ Decision B3 (Near-Failure H.): [X] OPTION 1 APPROVED (H2 Secondary Retro. Near-       │
│                                    Failure, N=25; One-Sided 95% CP Upper Bound 11.29%) │
│                                    (Formal Record: DEC-8.6-B3-v1, Dated 2026-11-17)    │
│ Decision B4 (Severe Grid):     [X] OPTION 1 APPROVED (Primary tau=15, Sens: 30, 50;    │
│                                    Strict > tau; H3 Primary, H2 Secondary)             │
│                                    (Formal Record: DEC-8.6-B4-v1, Dated 2026-11-17)    │
│ Decision B5 (Asymm. Benchmark):[X] OPTION 1 APPROVED (Primary kappa=5:1, Sens: 2:1,   │
│                                    10:1; Linear Loss L_kappa; Heuristic Weights)       │
│                                    (Formal Record: DEC-8.6-B5-v1, Dated 2026-11-17)    │
│ Decision B6 (Estimand Primacy):[X] OPTION 1 APPROVED (Primary Engine-Weighted,         │
│                                    Secondary Cycle-Weighted; Engine-Clustered Boot.)   │
│                                    (Formal Record: DEC-8.6-B6-v1, Dated 2026-11-17)    │
│ Decision B7 (Epistemic Status):[X] OPTION 1 APPROVED (Retrospective Diagnostic /       │
│                                    Failure-Risk Evaluation; ADD-8.6-EPIST-001)         │
│                                    (Formal Record: DEC-8.6-B7-v1, Dated 2026-11-17)    │
│ Decision B8 (Exploratory Gate):[X] OWNER APPROVED (FSR_10 Exploratory; RAIR           │
│                                    Descriptive; Zero New Gates; DEC-8.6-B8-v1)         │
│ Decision B9 (NASA Ranking):    [ ] Option A [ ] Option B [ ] Option C   [UNRESOLVED]   │
│ Decision B10 (Bootstrap / Seed)[ ] Option 1 [ ] Option 2                [UNRESOLVED]   │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ OVERALL PROTOCOL GATING DECISION:                                                      │
│ [ ] PHASE 8.6 PROTOCOL APPROVED (Proceed to script implementation)                     │
│ [ ] PHASE 8.6 PROTOCOL APPROVED WITH STIPULATIONS (Detail below)                       │
│ [ ] PHASE 8.6 PROTOCOL REJECTED (Revisions required)                                   │
│ [X] PROTOCOL DESIGN UNDER REVIEW (Decisions B9 and B10 pending)                        │
│                                                                                        │
│ EXECUTION AUTHORIZATION:                                                               │
│ [ ] IMPLEMENTATION & EXPERIMENTAL EXECUTION AUTHORIZED                                 │
│ [X] NOT AUTHORIZED (Planning and protocol definition phase only)                       │
└────────────────────────────────────────────────────────────────────────────────────────┘
```
