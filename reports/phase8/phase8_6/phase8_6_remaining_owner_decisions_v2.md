# VANGUARD Phase 8.6 — Project Owner Gating Decision Matrix (v2)
## Actionable Methodological Decisions Requiring Project Owner Sign-Off

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v2.md`  
**Date:** November 17, 2026 (2026-11-17)  
**Governing Register:** [`phase8_6_protocol_decision_register_v4.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v4.md)  
**Lead Auditor & Methodologist:** Independent Research Methodologist, Statistical Auditor, and Governance Reviewer  
**Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Gate:** **IMPLEMENTATION AND EXPERIMENTAL EXECUTION REMAIN STRICTLY UNAUTHORIZED**

---

## 1. Executive Summary & Purpose

This document provides a concise, structured decision matrix for the Project Owner. It tracks all ten **Category B Methodological Decisions** that require formal determination before Phase 8.6 implementation code (`src/vanguard/phase8/phase8_6_failure_risk.py`) can be written and executed.

### Revision v2 Change Notice:
- **Decision B1 Formally Recorded:** Project Owner determination approving **Option 1 (Strict Percentage Interpretation of CRIT-8.6.1, permitting at most 1 engine)** is formally recorded pursuant to [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`).
- **Decision B10 Formally Tracked:** Sequential bootstrap interval method (Percentile vs. BCa) and random seed selection (Seed 42) are explicitly logged as an unresolved owner decision.
- **Historical Preservation:** Version 1 (`phase8_6_remaining_owner_decisions.md`) remains preserved unedited in the repository.

---

## 2. Category B Methodological Decision Matrix

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   REMAINING OWNER DECISIONS SUMMARY (v2)                               │
├────┬─────────────────────────────┬─────────────────────────────────────────────────┬───────────────────┤
│ #  │ Decision Area               │ Primary Options                                 │ Status / Decision │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B1 │ CRIT-8.6.1 Discrete Count   │ Opt 1: Strict <=1 eng (3.0303%, DOR_15 <= 6.0%) │ OWNER APPROVED    │
│    │ Reconciliation              │ Opt 2: Amend threshold to 6.0606% (<=2 eng)     │ Option 1 Approved │
│    │                             │                                                 │ (DEC-8.6-B1-v1)   │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B2 │ Diagnostic Horizon Focus    │ Opt 1: Adopt Horizon H3 (y <= 50, N=33)         │ Pending Review    │
│    │                             │ Opt 2: Redefine diagnostic window               │ (Opt 1 Recomm.)   │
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
* **Approved Standard:** Enforce strict numerical criterion $\text{DOR}_{15}(y \le 50) \le 6.0000\%$.
* **Discrete Event Decision Matrix ($N=33$ engines):**

```
========================================================================================
                      CRIT-8.6.1 DISCRETE EVENT DECISION MATRIX (N=33)
========================================================================================
Observed Events (k)   Discrete Fraction (k/33)   Exact Percentage   Decision Outcome
----------------------------------------------------------------------------------------
0 / 33                0.000000                   0.0000%            PASS [COMPLIANT]
1 / 33                0.030303                   3.0303%            PASS [COMPLIANT]
2 / 33                0.060606                   6.0606%            FAIL [NON-COMPLIANT]
3 / 33                0.090909                   9.0909%            FAIL [NON-COMPLIANT]
>= 4 / 33             >= 0.121212                >= 12.1212%        FAIL [NON-COMPLIANT]
========================================================================================
```
* **Prohibition of Rounding:** Rounding $6.0606\%$ down to $6.0\%$ is strictly prohibited. The original parenthetical allowance of two engines is superseded.

---

### Decision B2: Primary Diagnostic Evaluation Horizon
* **Background:** Phase 8.0 defines late life as $y \le 50\text{ cycles}$ (Horizon H3, $N=33\text{ engines}$).
* **Options:**
  * **Option 1:** Adopt Horizon H3 ($y \le 50\text{ cycles}$, $N=33$) as the Primary Retrospective Diagnostic Evaluation Horizon.
  * **Option 2:** Redefine the primary horizon to a different cycle cutoff (e.g., $y \le 40$ or $y \le 30$).
* **Trade-Off:** Option 1 preserves direct backward comparability with the Phase 8.0 preregistration and Phase 8.5 life-stage breakdowns (Stages 1–3).
* **Recommendation:** Option 1 (Adopt Horizon H3).
* **Status:** Pending Project Owner formal sign-off.

---

### Decision B3: Secondary Operational Near-Failure Horizon
* **Background:** `CRIT-8.6.2` evaluates near-failure safety and lower-bound integrity at $y \le 30\text{ cycles}$ (Horizon H2, $N=25\text{ engines}$, Stages 1 and 2).
* **Options:**
  * **Option 1:** Confirm Horizon H2 ($y \le 30\text{ cycles}$, $N=25$) for `UBBF` and operational turnaround evaluations.
  * **Option 2:** Restrict near-failure evaluations strictly to emergency red-zone engines ($y \le 10$, $N=7$).
* **Trade-Off:** Option 1 aligns with typical commercial line-maintenance planning windows ($20$–$30$ cycles). Horizon H1 ($N=7$) has high statistical uncertainty ($14.29\%$ per unit).
* **Recommendation:** Option 1 (Confirm Horizon H2).
* **Status:** Pending Project Owner formal sign-off.

---

### Decision B4: Severe Overestimation Tolerance Sensitivity Grid
* **Background:** `CRIT-8.6.1` establishes $\tau = 15\text{ cycles}$ as the primary error tolerance. Tail-risk assessment requires understanding behavior at larger error thresholds.
* **Options:**
  * **Option 1:** Maintain $\tau = 15\text{ cycles}$ as the primary gating benchmark, with descriptive sensitivity reporting across $\tau \in \{30, 50\text{ cycles}\}$.
  * **Option 2:** Evaluate only $\tau = 15\text{ cycles}$.
* **Trade-Off:** Option 1 provides complete tail-risk visibility without altering primary gating criteria.
* **Recommendation:** Option 1 (Full sensitivity grid).
* **Status:** Pending Project Owner formal sign-off.

---

### Decision B5: Asymmetric Loss Benchmark Ratio & Absolute Reporting
* **Background:** Revision v2 proposed $\kappa = 5:1$ under squared loss ($p=2$). Domain airline cost multiples ($4\times$–$6\times$) serve as an illustrative heuristic. Revision v3 mandates reporting absolute asymmetric loss alongside MAE and RMSE.
* **Options:**
  * **Option 1:** Adopt $\kappa = 5:1$ (squared) as the primary operational stress benchmark, evaluate a sensitivity grid of $\kappa \in \{2:1, 10:1\}$, and mandate reporting absolute loss ($\bar{L}_{\text{asym}}$) alongside MAE and RMSE.
  * **Option 2:** Adopt an asymmetric linear loss ($p=1$) or alternative penalty ratio.
* **Trade-Off:** Squared asymmetric loss severely penalizes catastrophic late calls. The sensitivity grid protects against heuristic bias. Reporting absolute loss ensures comparability.
* **Recommendation:** Option 1 (Adopt $\kappa = 5:1$ with sensitivity grid and absolute loss reporting).
* **Status:** Pending Project Owner formal sign-off.

---

### Decision B6: Sequential Estimand Primacy & Clustered Uncertainty
* **Background:** Trajectory lengths vary across test engines ($31$ to $303$ cycles). Cycle-weighted pooling is skewed toward longer trajectories; engine-weighted averaging treats each engine equally.
* **Options:**
  * **Option 1:** Designate the **Engine-Weighted Estimand ($\hat{\theta}_{\text{engine}}$)** as Primary for sequential risk metrics; report Cycle-Weighted as secondary. Require engine-clustered bootstrapping ($B=2,000$).
  * **Option 2:** Designate the Cycle-Weighted Estimand as Primary.
* **Trade-Off:** Engine-weighted averaging aligns with aviation fleet asset management where each aircraft engine is an independent risk entity. Clustered bootstrapping correctly handles serial autocorrelation.
* **Recommendation:** Option 1 (Engine-Weighted primary, dual reporting, clustered bootstrap).
* **Status:** Pending Project Owner formal sign-off.

---

### Decision B7: Formal Epistemic Study Status
* **Background:** Because C-MAPSS FD001 test labels were unblinded during Phase 8.5, Phase 8.6 cannot be claimed as an untouched confirmatory trial.
* **Options:**
  * **Option 1:** Formally classify Phase 8.6 as a **Retrospective Diagnostic / Failure-Risk Evaluation**, treating Phase 8.0 criteria as historical benchmark standards.
  * **Option 2:** Claim confirmatory validation (Methodologically rejected).
* **Trade-Off:** Option 1 maintains scientific integrity and transparency in external audits.
* **Recommendation:** Option 1 (Retrospective Diagnostic classification).
* **Status:** Pending Project Owner formal sign-off.

---

### Decision B8: Exploratory Diagnostic Gating Framework
* **Background:** Revision v2 proposed exploratory gates for `FSR_10` ($=0.0\%$) and `RAIR` ($\le 3.50$). RAIR has been determined to be a relative composition metric unsuitable for pass/fail gating.
* **Options:**
  * **Option 1:** Adopt `CRIT-8.6.4` ($\text{FSR}_{10} = 0.0\%$, zero red-zone misses) as an exploratory diagnostic safety gate. Formally remove the RAIR gate, treating RAIR purely as a descriptive sensitivity metric.
  * **Option 2:** Retain `RAIR` as an exploratory gate with an amended threshold.
* **Trade-Off:** Option 1 prevents arbitrary failure based on relative loss ratios while strictly enforcing zero false-safe errors in the imminent failure zone ($y \le 10$).
* **Recommendation:** Option 1 (Adopt FSR_10 gate, remove RAIR gate).
* **Status:** Pending Project Owner formal sign-off.

---

### Decision B9: `CRIT-8.6.3` NASA Penalty Ranking Standard
* **Background:** Phase 8.0 requires forensic multi-sensor trajectory analysis for the "top-3 worst NASA penalty contributor engines" but left the ranking basis undefined.
* **Options:**
  * **Option A (Terminal Snapshot Ranking):** Rank engines by the NASA penalty evaluated at the final test cycle: $s_{i,\text{last}} = h(\hat{y}_{i,T_i} - y_{i,T_i})$.
  * **Option B (Cumulative Sequential Ranking):** Rank engines by the total sum of NASA penalties across their entire trajectory: $S_{i,\text{cum}} = \sum_{t=1}^{T_i} h(\hat{y}_{i,t} - y_{i,t})$.
  * **Option C (Mean Sequential Ranking):** Rank engines by the trajectory-average penalty: $\bar{s}_{i,\text{seq}} = \frac{1}{T_i} \sum_{t=1}^{T_i} h(\hat{y}_{i,t} - y_{i,t})$.
* **Tie-Breaking Standard:** In all options, ties are broken via: (1) higher absolute error $|d_i|$, (2) lower true RUL $y_i$, (3) ascending engine ID.
* **Trade-Off:** Option A directly reflects the primary terminal snapshot evaluation of C-MAPSS and matches Gate 8.6 terminal criteria. Option B reflects cumulative operational degradation tracking.
* **Recommendation:** Option A as primary benchmark, reporting Option B as secondary.
* **Status:** **UNRESOLVED / PENDING OWNER DETERMINATION.**

---

### Decision B10: Sequential Bootstrap CI Method & Random Seed
* **Background:** Protocol specifies $B=2,000$ engine-clustered bootstrap resamples at $95\%$ nominal confidence, but Phase 8.0 did not lock interval construction (Percentile vs. BCa) or random seed.
* **Options:**
  * **Option 1 (Empirical Percentile + Seed 42):** Adopt standard empirical percentile bootstrap interval $[\hat{\theta}^*_{0.025}, \hat{\theta}^*_{0.975}]$ with fixed pseudorandom seed `42` (matching Phase 8.2 calibrator).
  * **Option 2 (BCa Bootstrap):** Adopt Bias-Corrected and Accelerated bootstrap intervals with custom seed.
* **Trade-Off:** Option 1 is computationally standard, completely reproducible, and aligns with prior phases. Option 2 provides skewness corrections at greater algorithmic complexity.
* **Recommendation:** Option 1 (Empirical Percentile Bootstrap with Seed 42).
* **Status:** **UNRESOLVED / PENDING OWNER DETERMINATION.**

---

## 4. Formal Project Owner Master Sign-Off Block

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        PROJECT OWNER MASTER DETERMINATION SIGN-OFF (v2)                │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Project Owner Authority:       Project Owner (Approval Conveyed 2026-11-17)            │
│ Authentication Mode:           Explicit approval communicated via conversation session │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ SUMMARY OF DETERMINATIONS:                                                             │
│ Decision B1 (CRIT-8.6.1):      [X] OPTION 1 APPROVED (Strict <=1 eng / DOR15 <= 6.0%)  │
│                                    (Formal Record: DEC-8.6-B1-v1, Dated 2026-11-17)    │
│ Decision B2 (Diag. Horizon):   [ ] Option 1 (H3: y<=50)    [ ] Modified [Pending]      │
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
