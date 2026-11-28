# VANGUARD Phase 8.6 — Project Owner Gating Decision Matrix (v3)
## Actionable Methodological Decisions Requiring Project Owner Sign-Off

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v3.md`  
**Date:** November 17, 2026 (2026-11-17)  
**Governing Register:** [`phase8_6_protocol_decision_register_v5.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v5.md)  
**Lead Auditor & Methodologist:** Independent Research Methodologist, Statistical Auditor, and Governance Reviewer  
**Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Gate:** **IMPLEMENTATION AND EXPERIMENTAL EXECUTION REMAIN STRICTLY UNAUTHORIZED**

---

## 1. Executive Summary & Purpose

This document delivers Revision v3 of the **Project Owner Gating Decision Matrix**, tracking all Category B Methodological Decisions before Phase 8.6 implementation code (`src/vanguard/phase8/phase8_6_failure_risk.py`) can be authorized.

### Revision v3 Change Notice:
- **Decision B1 Retained as Approved:** Option 1 (Strict Percentage Standard for `CRIT-8.6.1`, permitting at most 1 engine) remains recorded under [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`).
- **Decision B2 Formally Approved:** Project Owner approval of **Horizon H3 ($y \le 50$, $N=33$) as the Primary Retrospective Diagnostic Evaluation Horizon** and **Horizon H2 ($y \le 30$, $N=25$) as Secondary Operational Horizon** is formally recorded pursuant to [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md) (`DEC-8.6-B2-v1`).
- **Mandatory Epistemic Qualification:** Formally records that because FD001 test labels were unblinded during Phase 8.5, Phase 8.6 is strictly classified as a retrospective diagnostic evaluation. Horizon H3 cannot be described as an untouched or independent validation cohort.
- **Decisions B9 and B10 Retained as Unresolved:** Decision B9 (CRIT-8.6.3 NASA penalty ranking) and Decision B10 (bootstrap CI method and seed) remain unresolved pending Project Owner determination.
- **Historical Preservation:** Version 1 (`phase8_6_remaining_owner_decisions.md`) and Version 2 (`phase8_6_remaining_owner_decisions_v2.md`) remain preserved unedited.

---

## 2. Category B Methodological Decision Matrix (v3)

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   REMAINING OWNER DECISIONS SUMMARY (v3)                               │
├────┬─────────────────────────────┬─────────────────────────────────────────────────┬───────────────────┤
│ #  │ Decision Area               │ Primary Options                                 │ Status / Decision │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B1 │ CRIT-8.6.1 Discrete Count   │ Opt 1: Strict <=1 eng (3.0303%, DOR_15 <= 6.0%) │ OWNER APPROVED    │
│    │ Reconciliation              │ Opt 2: Amend threshold to 6.0606% (<=2 eng)     │ Option 1 Approved │
│    │                             │                                                 │ (DEC-8.6-B1-v1)   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B2 │ Diagnostic Horizon Focus    │ Opt 1: Adopt Horizon H3 (y <= 50, N=33) as      │ OWNER APPROVED    │
│    │                             │        Primary Retrospective Diagnostic Horizon;│ Horizon H3 / H2   │
│    │                             │        Horizon H2 (y <= 30, N=25) as Secondary. │ (DEC-8.6-B2-v1)   │
│    │                             │ Opt 2: Redefine diagnostic window               │                   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B3 │ Near-Failure Turnaround H.  │ Opt 1: Adopt Horizon H2 (y <= 30, N=25)         │ Pending Review    │
│    │                             │ Opt 2: Restrict to H1 (y <= 10, N=7)            │ (Opt 1 Recomm.)   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B4 │ Severe Overestimation Grid  │ Opt 1: Primary τ=15 c, Sensitivity: 30, 50 c    │ Pending Review    │
│    │                             │ Opt 2: Single fixed tolerance threshold         │ (Opt 1 Recomm.)   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B5 │ Asymmetric Loss Benchmark   │ Opt 1: Benchmark κ=5:1; Sensitivity: 2:1, 10:1  │ Pending Review    │
│    │ & Absolute Reporting        │        Mandate reporting absolute loss + MAE/RMSE│ (Opt 1 Recomm.)  │
│    │                             │ Opt 2: Linear loss or single fixed penalty      │                   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B6 │ Sequential Estimand Primacy │ Opt 1: Primary Engine-Weighted, Secondary Cycle │ Pending Review    │
│    │                             │ Opt 2: Primary Cycle-Weighted                   │ (Opt 1 Recomm.)   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B7 │ Epistemic Study Status      │ Opt 1: Retrospective Diagnostic / Risk Eval.    │ Pending Review    │
│    │                             │ Opt 2: Claim confirmatory validation (Rejected) │ (Opt 1 Recomm.)   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B8 │ Exploratory Diagnostic Gates│ Opt 1: Adopt FSR_10 = 0.0%; Remove RAIR gate;   │ Pending Review    │
│    │                             │        treat RAIR as descriptive sensitivity    │ (Opt 1 Recomm.)   │
│    │                             │ Opt 2: Retain unapproved RAIR gate              │                   │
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

## 3. Detailed Decision Profiles & Trade-Off Analyses

### Decision B1: `CRIT-8.6.1` Discrete Integer Threshold Reconciliation
* **Status:** **OWNER APPROVED (OPTION 1)** on November 17, 2026.
* **Governing Record:** [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`).
* **Approved Standard:** Enforce strict numerical criterion $\text{DOR}_{15}(y \le 50) \le 6.0000\%$, permitting at most 1 engine ($1/33 = 3.0303\%$). Exactly 2 engines fails ($2/33 = 6.0606\%$). Rounding is strictly prohibited.

---

### Decision B2: Primary Diagnostic Evaluation Horizon Designation
* **Status:** **OWNER APPROVED** on November 17, 2026.
* **Governing Record:** [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md) (`DEC-8.6-B2-v1`).
* **Approved Standard:**
  * **Primary Horizon:** Horizon H3 ($y \le 50\text{ cycles}$, $N=33\text{ official terminal test engines}$, Stages 1–3).
  * **Required Designation:** **Primary Retrospective Diagnostic Evaluation Horizon**.
  * **Secondary Horizon:** Horizon H2 ($y \le 30\text{ cycles}$, $N=25\text{ official terminal test engines}$, Stages 1–2).
* **Mandatory Epistemic Qualification:**
  * Due to prior unblinding and exposure of FD001 test labels during Phase 8.5, Phase 8.6 is strictly classified as a retrospective diagnostic evaluation.
  * Horizon H3 **shall not** be described as an untouched, independent, or blind validation cohort. Preregistered Phase 8.0 criteria function as historical benchmark standards.

---

### Decision B3: Secondary Operational Near-Failure Horizon
* **Background:** `CRIT-8.6.2` evaluates near-failure safety and lower-bound integrity at $y \le 30\text{ cycles}$ (Horizon H2, $N=25\text{ engines}$, Stages 1 and 2).
* **Options:**
  * **Option 1:** Confirm Horizon H2 ($y \le 30\text{ cycles}$, $N=25$) for `UBBF` and operational turnaround evaluations.
  * **Option 2:** Restrict near-failure evaluations strictly to emergency red-zone engines ($y \le 10$, $N=7$).
* **Recommendation:** Option 1 (Confirm Horizon H2).
* **Status:** Pending Project Owner formal sign-off.

---

### Decision B4: Severe Overestimation Tolerance Sensitivity Grid
* **Background:** `CRIT-8.6.1` establishes $\tau = 15\text{ cycles}$ as the primary error tolerance. Tail-risk assessment requires understanding behavior at larger error thresholds.
* **Options:**
  * **Option 1:** Maintain $\tau = 15\text{ cycles}$ as the primary gating benchmark, with descriptive sensitivity reporting across $\tau \in \{30, 50\text{ cycles}\}$.
  * **Option 2:** Evaluate only $\tau = 15\text{ cycles}$.
* **Recommendation:** Option 1 (Full sensitivity grid).
* **Status:** Pending Project Owner formal sign-off.

---

### Decision B5: Asymmetric Loss Benchmark Ratio & Absolute Reporting
* **Background:** Benchmark $\kappa = 5:1$ (squared) with sensitivity grid $\kappa \in \{2:1, 10:1\}$, mandating absolute loss reporting.
* **Options:** Option 1 (Adopt $\kappa = 5:1$ with grid and absolute reporting); Option 2 (Linear loss).
* **Recommendation:** Option 1.
* **Status:** Pending Project Owner formal sign-off.

---

### Decision B6: Sequential Estimand Primacy & Clustered Uncertainty
* **Background:** Trajectory lengths vary across test engines ($31$ to $303$ cycles). Engine-weighted averaging treats each engine equally; cycle-weighted pools all cycles.
* **Options:** Option 1 (Engine-Weighted primary, Cycle-Weighted secondary, $B=2,000$ clustered bootstrap); Option 2 (Cycle-Weighted primary).
* **Recommendation:** Option 1.
* **Status:** Pending Project Owner formal sign-off.

---

### Decision B7: Formal Epistemic Study Status
* **Background:** Aligning full protocol language with retrospective diagnostic classification.
* **Options:** Option 1 (Retrospective Diagnostic classification); Option 2 (Confirmatory - Rejected).
* **Recommendation:** Option 1.
* **Status:** Pending Project Owner formal sign-off (B2 established precedent for H3).

---

### Decision B8: Exploratory Diagnostic Gating Framework
* **Background:** Adopt `CRIT-8.6.4` ($\text{FSR}_{10} = 0.0\%$, zero red-zone misses); remove unapproved RAIR gate.
* **Options:** Option 1 (Adopt FSR_10 gate, remove RAIR gate); Option 2 (Retain RAIR gate).
* **Recommendation:** Option 1.
* **Status:** Pending Project Owner formal sign-off.

---

### Decision B9: `CRIT-8.6.3` NASA Penalty Ranking Standard
* **Background:** Ranking basis for top-3 worst NASA penalty contributor engines.
* **Options:** Option A (Terminal snapshot ranking); Option B (Cumulative sequential ranking); Option C (Mean sequential ranking).
* **Recommendation:** Option A as primary benchmark, reporting Option B as secondary.
* **Status:** **UNRESOLVED / PENDING OWNER DETERMINATION.**

---

### Decision B10: Sequential Bootstrap CI Method & Random Seed
* **Background:** Sequential clustered bootstrap uncertainty specification.
* **Options:** Option 1 (Empirical Percentile Bootstrap with Seed 42); Option 2 (BCa Bootstrap).
* **Recommendation:** Option 1 (Empirical Percentile Bootstrap with Seed 42).
* **Status:** **UNRESOLVED / PENDING OWNER DETERMINATION.**

---

## 4. Formal Project Owner Master Sign-Off Block

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        PROJECT OWNER MASTER DETERMINATION SIGN-OFF (v3)                │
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
│ Decision B3 (Near-Failure H.): [ ] Option 1 (H2: y<=30)    [ ] Modified [Pending]      │
│ Decision B4 (Severe Grid):     [ ] Option 1 (tau=15/30/50) [ ] Modified [Pending]      │
│ Decision B5 (Asymm. Benchmark):[ ] Option 1 (kappa=5:1/grid)[ ] Modified [Pending]     │
│ Decision B6 (Estimand Primacy):[ ] Option 1 (Engine-Weight)[ ] Modified [Pending]      │
│ Decision B7 (Study Status):    [ ] Option 1 (Retrospective)[ ] Modified [Pending]      │
│ Decision B8 (Exploratory Gate):[ ] Option 1 (FSR_10 gate)  [ ] Modified [Pending]      │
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
