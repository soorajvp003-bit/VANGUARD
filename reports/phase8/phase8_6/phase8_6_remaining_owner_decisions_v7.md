# VANGUARD Phase 8.6 — Project Owner Gating Decision Matrix (v7)
## Actionable Methodological Decisions Requiring Project Owner Sign-Off

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v7.md`  
**Date:** November 17, 2026 (2026-11-17)  
**Governing Register:** [`phase8_6_protocol_decision_register_v9.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v9.md)  
**Lead Auditor & Methodologist:** Independent Research Methodologist, Statistical Auditor, and Governance Reviewer  
**Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Gate:** **IMPLEMENTATION AND EXPERIMENTAL EXECUTION REMAIN STRICTLY UNAUTHORIZED**

---

## 1. Executive Summary & Purpose

This document delivers Revision v7 of the **Project Owner Gating Decision Matrix**, tracking all Category B Methodological Decisions before Phase 8.6 implementation code (`src/vanguard/phase8/phase8_6_failure_risk.py`) can be authorized.

### Revision v7 Change Notice:
- **Decision B1 Retained as Approved:** Option 1 (Strict Percentage Standard for `CRIT-8.6.1`, permitting at most 1 engine) remains recorded under [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`).
- **Decision B2 Retained as Approved:** Adoption of Horizon H3 ($y \le 50$, $N=33$) as Primary Retrospective Diagnostic Horizon remains recorded under [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md) (`DEC-8.6-B2-v1`).
- **Decision B3 Retained as Approved:** Adoption of Horizon H2 ($y \le 30$, $N=25$) as Secondary Retrospective Near-Failure Diagnostic Horizon and 1-sided 95% CP upper bound convention ($U \approx 11.29\%$) remains recorded under [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) (`DEC-8.6-B3-v1`) and reconciled via Addendum [`reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md) (`ADD-8.6-CI-H2-001`).
- **Decision B4 Retained as Approved:** Severe Overestimation Grid (Primary $\tau=15\text{ cycles}$; Sensitivity $\tau \in \{30, 50\text{ cycles}\}$; strict inequality $\hat{y}_i - y_i > \tau$) remains recorded under [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md) (`DEC-8.6-B4-v1`).
- **Decision B5 Retained as Approved:** Asymmetric Loss Penalty Framework (Primary $\kappa = 5:1$; Sensitivity $\kappa \in \{2:1, 10:1\}$; Linear Asymmetric Absolute Loss $L_\kappa(e)$; Heuristic non-economic qualifications) remains recorded under [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B5_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B5_v1.md) (`DEC-8.6-B5-v1`).
- **Decision B6 Formally Approved:** Project Owner approval of the **Sequential Trajectory Estimand Primacy (Primary: Engine-Weighted Estimand $\hat{\theta}_{\text{engine}}$; Secondary: Cycle-Weighted Estimand $\hat{\theta}_{\text{cycle}}$)** with mandatory separate reporting and engine-clustered bootstrapping is formally recorded under [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B6_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B6_v1.md) (`DEC-8.6-B6-v1`). Specific bootstrap CI method and random seed remain reserved under Decision B10.
- **Decisions B7–B8 Retained as Pending:** Methodological recommendations submitted and awaiting formal sign-off.
- **Decisions B9 and B10 Retained as Unresolved:** Decision B9 (CRIT-8.6.3 NASA penalty ranking) and Decision B10 (bootstrap CI method and seed) remain unresolved pending Project Owner determination.
- **Historical Preservation:** Predecessor versions v1, v2, v3, v4, v5, and v6 remain preserved unedited in the repository.

---

## 2. Category B Methodological Decision Matrix (v7)

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   REMAINING OWNER DECISIONS SUMMARY (v7)                               │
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
│ B3 │ Near-Failure Turnaround H.  │ Opt 1: Adopt Horizon H2 (y <= 30, N=25) as      │ OWNER APPROVED    │
│    │ & CI Upper Bound Convention │        Secondary Retrospective Near-Failure     │ H2 Approved;      │
│    │                             │        Diagnostic Horizon; Approved 95%         │ 1-Sided CP 11.29% │
│    │                             │        one-sided CP upper bound: U ≈ 11.29%.    │ (DEC-8.6-B3-v1)   │
│    │                             │ Opt 2: Restrict to H1 (y <= 10, N=7)            │                   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B4 │ Severe Overestimation Grid  │ Opt 1: Primary τ=15 c, Sensitivity: 30, 50 c    │ OWNER APPROVED    │
│    │ & Metric Definition         │        Strict inequality: (ŷ - y) > τ           │ Option 1 Approved │
│    │                             │ Opt 2: Single fixed tolerance threshold         │ (DEC-8.6-B4-v1)   │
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

## 3. Detailed Decision Profiles & Approved Determinations

### Decision B1: `CRIT-8.6.1` Discrete Integer Threshold Reconciliation
* **Status:** **OWNER APPROVED (OPTION 1)** on November 17, 2026 (`DEC-8.6-B1-v1`).
* **Approved Standard:** Enforce strict numerical criterion $\text{DOR}_{15}(y \le 50) \le 6.0000\%$, permitting at most 1 engine ($1/33 = 3.0303\%$). Exactly 2 engines fails ($2/33 = 6.0606\%$). Rounding is strictly prohibited.

---

### Decision B2: Primary Diagnostic Evaluation Horizon Designation
* **Status:** **OWNER APPROVED** on November 17, 2026 (`DEC-8.6-B2-v1`).
* **Approved Standard:** Horizon H3 ($y \le 50\text{ cycles}$, $N=33\text{ official terminal test engines}$, Stages 1–3) designated as **Primary Retrospective Diagnostic Evaluation Horizon**; Horizon H2 ($y \le 30\text{ cycles}$, $N=25\text{ official terminal test engines}$, Stages 1–2) designated as Secondary Horizon. Epistemic status: Retrospective diagnostic evaluation.

---

### Decision B3: Secondary Near-Failure Horizon Designation & CI Upper Bound Convention
* **Status:** **OWNER APPROVED** on November 17, 2026 (`DEC-8.6-B3-v1`).
* **Approved Standard:** Horizon H2 ($y \le 30\text{ cycles}$, $N=25$) designated as **Secondary Retrospective Near-Failure Diagnostic Horizon** (supplements H3). Approved 95% one-sided Clopper–Pearson upper confidence bound: $U \approx 11.29\%$ (reconciled via `ADD-8.6-CI-H2-001`). Reporting of $k, N, k/N$, convention, and bound is mandatory. Zero events does not prove zero risk.

---

### Decision B4: Severe Overestimation Tolerance Sensitivity Grid & Metric Definition
* **Status:** **OWNER APPROVED (OPTION 1)** on November 17, 2026 (`DEC-8.6-B4-v1`).
* **Approved Standard:** Primary severe overestimation threshold $\tau = 15\text{ cycles}$; Sensitivity grid $\tau \in \{30, 50\text{ cycles}\}$. Strict inequality $\hat{y}_i - y_i > \tau$ enforced (errors exactly equal to $\tau$ do not count). Horizon H3 ($N=33$) primary, Horizon H2 ($N=25$) secondary. Sensitivity results reported separately, never overriding primary benchmark.

---

### Decision B5: Asymmetric Loss Penalty Ratios, Functional Form, & Qualifications
* **Status:** **OWNER APPROVED (OPTION 1)** on November 17, 2026 (`DEC-8.6-B5-v1`).
* **Approved Standard:** Primary ratio $\kappa = 5:1$; Sensitivity ratios $\kappa \in \{2:1, 10:1\}$. Linear Asymmetric Absolute Loss $L_\kappa(e) = \kappa \cdot |e|$ for $e > 0$, $|e|$ for $e \le 0$ ($e = \hat{y} - y$). Ratios are heuristic research penalty weights, not empirical airline costs. Primary results reported separately from sensitivity; no unapproved gates.

---

### Decision B6: Sequential Estimand Primacy & Clustered Uncertainty Methodology
* **Status:** **OWNER APPROVED (OPTION 1)** on November 17, 2026 (`DEC-8.6-B6-v1`).
* **Approved Standard:**
  * **Primary Sequential Estimand:** **Engine-Weighted Estimand ($\hat{\theta}_{\text{engine}}$)**. Calculated per engine, then aggregated across engines by arithmetic mean with equal $1/N$ weight, preventing long trajectories from dominating fleet summaries.
  * **Secondary Sequential Estimand:** **Cycle-Weighted Estimand ($\hat{\theta}_{\text{cycle}}$)**. Calculated over pooled observations, weighting by airborne flight hours.
  * **Mandatory Dual Reporting:** Both estimands must be reported separately in dedicated columns; never conflated or substituted.
  * **Uncertainty Methodology:** Engine-Clustered Bootstrapping (resampling engine IDs as clusters). Individual flight cycles must NOT be treated as independent units.
  * **Reservation for Decision B10:** The specific bootstrap CI construction (Percentile vs. BCa) and random seed are NOT finalized under B6; they remain strictly governed by Decision B10.
  * **Evaluation Scope:** Sequential trajectory evaluation is strictly separate from terminal snapshot evaluations. H3 ($N=33$) and H2 ($N=25$) remain terminal horizons.

---

### Decisions B7 and B8 (Pending Owner Sign-Off)
* **Decision B7 (Epistemic Study Status):** Option 1 (Retrospective Diagnostic classification) recommended.
* **Decision B8 (Exploratory Diagnostic Gates):** Option 1 (Adopt FSR_10 gate, remove RAIR gate) recommended.
* **Status:** Pending Project Owner formal determination.

---

### Decisions B9 and B10 (Unresolved in Phase 8.0)
* **Decision B9 (`CRIT-8.6.3` NASA Penalty Ranking Standard):** Option A (Terminal snapshot ranking) vs. Option B (Cumulative sequential) vs. Option C (Mean sequential). **Status: UNRESOLVED / PENDING OWNER DETERMINATION.**
* **Decision B10 (Sequential Bootstrap CI Method & Random Seed):** Option 1 (Empirical Percentile Bootstrap with Seed 42) vs. Option 2 (BCa Bootstrap). **Status: UNRESOLVED / PENDING OWNER DETERMINATION.**

---

## 4. Formal Project Owner Master Sign-Off Block

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        PROJECT OWNER MASTER DETERMINATION SIGN-OFF (v7)                │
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
