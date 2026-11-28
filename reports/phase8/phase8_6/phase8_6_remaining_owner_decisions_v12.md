# VANGUARD Phase 8.6 — Project Owner Gating Decision Matrix (v12)
## Actionable Methodological Decisions Requiring Project Owner Sign-Off

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v12.md`  
**Date:** November 28, 2026 (2026-11-28)  
**Governing Register:** [`phase8_6_protocol_decision_register_v14.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v14.md)  
**Lead Auditor & Methodologist:** Independent Research Methodologist, Statistical Auditor, and Governance Reviewer  
**Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW / EXECUTION NOT AUTHORIZED**  
**Execution Gate:** **IMPLEMENTATION AND EXPERIMENTAL EXECUTION REMAIN STRICTLY UNAUTHORIZED**

---

## 1. Executive Summary & Purpose

This document delivers Revision v12 of the **Project Owner Gating Decision Matrix**, tracking all Category B Methodological Decisions before Phase 8.6 implementation code (`src/vanguard/phase8/phase8_6_failure_risk.py`) can be authorized.

### Revision v12 Change Notice (Resolution of Final Outstanding Decision):
- **Decision B10 Formally Approved (Option A):** Project Owner approval of **Decision B10 (Sequential Bootstrap Confidence Interval Method & Random Seed)** is formally recorded under [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B10_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B10_v1.md) (`DEC-8.6-B10-v1`):
  - **Primary CI Method:** Empirical Percentile Bootstrap ($[\hat{\theta}^*_{0.025}, \hat{\theta}^*_{0.975}]$).
  - **Sensitivity CI Method:** Bias-Corrected and Accelerated (BCa) Bootstrap.
  - **Bootstrap Replicates:** $B = 2,000$ resamples.
  - **Random Seed:** Fixed pseudorandom Seed `42` (matching Phase 8.2 calibration).
  - **Confidence Level:** 95% nominal confidence ($\alpha = 0.05$).
  - **Resampling Unit:** Physical engine ID cluster ($N = 100$ engines).
  - **Data Retention:** Retain complete sequential engine operating trajectories intact.
  - **Independent Cycle Resampling:** Strictly prohibited.
  - **Estimand Concordance:** Aligned across both primary Engine-Weighted ($\hat{\theta}_{\text{engine}}$) and secondary Cycle-Weighted ($\hat{\theta}_{\text{cycle}}$) estimands using identical shared resamples.
- **Audit Trail Status (All Category B Decisions Resolved):** With the formal approval of Decision B10, **all 10 Category B decisions (B1 through B10) are now 100% resolved and OWNER APPROVED**. Zero unresolved Category B decisions remain.
- **Decisions B1 through B9 Retained as Approved & Invariant:**
  - Decision B1: Strict $\text{DOR}_{15} \le 6.0000\%$ standard ($\le 1$ engine of 33) recorded under [`DEC-8.6-B1-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md).
  - Decision B2: Horizon H3 ($y \le 50$, $N=33$) Primary Diagnostic Horizon, Horizon H2 ($y \le 30$, $N=25$) Secondary recorded under [`DEC-8.6-B2-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md).
  - Decision B3: Horizon H2 Secondary Near-Failure Horizon and 1-sided 95% CP bound $11.29\%$ recorded under [`DEC-8.6-B3-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) and reconciled via Addendum [`ADD-8.6-CI-H2-001`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md).
  - Decision B4: Severe Overestimation Grid (Primary $\tau=15$; Sensitivity $\tau \in \{30, 50\}$; strict $>$) recorded under [`DEC-8.6-B4-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md).
  - Decision B5: Asymmetric Loss Framework (Primary $\kappa = 5:1$; Sensitivity $\kappa \in \{2:1, 10:1\}$; Linear Loss $L_\kappa(e)$; heuristic non-economic qualifications) recorded under [`DEC-8.6-B5-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B5_v1.md).
  - Decision B6: Sequential Estimand Primacy (Primary: Engine-Weighted $\hat{\theta}_{\text{engine}}$; Secondary: Cycle-Weighted $\hat{\theta}_{\text{cycle}}$; engine-clustered bootstrapping) recorded under [`DEC-8.6-B6-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B6_v1.md).
  - Decision B7: Epistemic Study Classification (Retrospective Diagnostic / Failure-Risk Evaluation) recorded under [`DEC-8.6-B7-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B7_v1.md), traceably reconciled via Addendum [`ADD-8.6-EPIST-001`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md), and clarified via Correction Notice [`CORR-8.6-EPIST-001`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md).
  - Decision B8: Exploratory Diagnostic (FSR10) and Descriptive Sensitivity (RAIR) Metrics recorded under [`DEC-8.6-B8-v1`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B8_v1.md). Zero new acceptance gates created.
  - Decision B9: Cumulative Sequential NASA Penalty Ranking ($S_i^{\text{cum}} = \sum s(e)$) recorded under [`DEC-8.6-B9-v2`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B9_v2.md) and reconciled via [`REC-8.6-B9-001`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_b9_reconciliation_record_v1.md).
- **Execution Embargo Strictly Active:** Resolving Decision B10 completes the required methodological determinations but does not constitute execution authorization. Implementation code remains unauthorized.
- **Historical Preservation:** Predecessor versions v1 through v11 remain preserved unedited in the repository.

---

## 2. Category B Methodological Decision Matrix (v12)

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   REMAINING OWNER DECISIONS SUMMARY (v12)                              │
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
│    │                             │        bootstrapping; Resampling at Engine ID   │ (DEC-8.6-B6-v1)   │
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
│ B9 │ CRIT-8.6.3 NASA Penalty     │ Opt A: Terminal snapshot ranking (h(d_last))    │ OWNER APPROVED    │
│    │ Ranking Standard            │ Opt B: Cumulative sequential ranking (∑ h(d_t)) │ Option B Approved │
│    │                             │ Opt C: Mean sequential trajectory ranking       │ (DEC-8.6-B9-v2,   │
│    │                             │        (Ties escalated to Owner; REC-8.6-B9-001)│  REC-8.6-B9-001)  │
├────┼─────────────────────────────┼─────────────────────────────────────────────────┼───────────────────┤
│ B10│ Sequential Bootstrap CI     │ Opt A: Empirical Percentile Bootstrap Primary;  │ OWNER APPROVED    │
│    │ Method & Random Seed        │        BCa Sensitivity; B=2,000; Seed 42        │ Option A Approved │
│    │                             │ Opt B: Pure BCa or alternate custom seed        │ (DEC-8.6-B10-v1)  │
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
* **Approved Standard:** **Engine-Weighted Sequential Estimand ($\hat{\theta}_{\text{engine}}$)** approved as Primary sequential estimand; **Cycle-Weighted Sequential Estimand ($\hat{\theta}_{\text{cycle}}$)** approved as Secondary sequential estimand. Both must be reported separately. Uncertainty estimation mandates **engine-clustered bootstrapping** (resampling entire engine trajectories as independent clusters).

---

### Decision B7: Epistemic Study Classification & Evidential Boundaries
* **Status:** **OWNER APPROVED (OPTION 1)** on November 17, 2026 (`DEC-8.6-B7-v1`).
* **Approved Standard:**
  * **Formal Classification:** **Retrospective Diagnostic / Failure-Risk Evaluation**.
  * **Methodological Trigger:** Ground-truth test labels for NASA C-MAPSS FD001 ($N=100$) were unblinded during Phase 8.5 fine-grained life-stage evaluations (`phase8_5_post_execution_forensic_audit_v1.md`).
  * **Evidential Scope:** Phase 8.6 is NOT independent confirmatory validation; the FD001 cohort is NOT an untouched validation benchmark. Findings provide diagnostic performance evidence under specified FD001 conditions.
  * **Generalization Prohibition:** Results shall not be generalized into prospective claims of operational safety, field effectiveness, or certified deployment readiness.
  * **Reconciliation Addendum & Correction Notice:** Historical occurrences of "confirmatory" terminology across predecessor documents are traceably reconciled and superseded via Addendum [`reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md) (`ADD-8.6-EPIST-001`) and accompanied by Correction Notice [`reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md) (`CORR-8.6-EPIST-001`). Predecessors preserved unedited.

---

### Decision B8: Exploratory Diagnostic Gates & RAIR Operational Disposition
* **Status:** **OWNER APPROVED** on November 17, 2026 (`DEC-8.6-B8-v1`).
* **Approved Standard:**
  * **$\text{FSR}_{10}$ Disposition:** Retained strictly as an **exploratory diagnostic metric**. Report observed count $k$, applicable denominator ($N = 7$ for Stage 1 terminal snapshots, $n = 17$ for sequential cycles if evaluated), and observed rate $k/N$. No pass/fail acceptance gate or threshold is introduced. Proposed draft gate `CRIT-8.6.4 (FSR_10 = 0.0%)` is formally rejected and superseded.
  * **$\text{RAIR}$ Disposition:** Retained strictly as an **auxiliary descriptive sensitivity metric** for comparing asymmetric penalty inflation against symmetric baseline loss ($\kappa = 1.0$). Any unapproved gate is removed. No new threshold is created. Report as `NA` if denominator ($\text{MAE}$) is zero. Preserves approved Decision B5 loss function. Cannot override primary asymmetric loss results.
  * **New Acceptance Gates:** **NONE (Zero new gates created)**.

---

### Decision B9: `CRIT-8.6.3` NASA Penalty-Engine Ranking Standard
* **Status:** **OWNER APPROVED (OPTION B) & METHODOLOGICALLY RECONCILED** on November 18, 2026 (`DEC-8.6-B9-v2`, `REC-8.6-B9-001`).
* **Approved Standard:**
  * **Primary Standard:** **Option B — Cumulative Sequential NASA Penalty Ranking**.
  * **Mathematical Formulation:** For engine $i$, $S_i^{\text{cum}} = \sum_{t \in T_i} s(e_{i,t})$, where $T_i$ represents the eligible sequential observations ($N=100\text{ engines}$, $n=13,096\text{ sequential engine-cycle observations}$, zero exclusions) and $s(e)$ is the official exponential NASA benchmark scoring function.
  * **Ranking & Selection:** All $N=100$ engines ranked in descending order of cumulative penalty; the three highest-ranked engines ($S_{(1)}^{\text{cum}} \ge S_{(2)}^{\text{cum}} \ge S_{(3)}^{\text{cum}}$) are selected for mandatory cycle-by-cycle multi-sensor forensic audit.
  * **Alternative Formulations:** Option A (Terminal snapshot) and Option C (Mean sequential) are relegated to secondary descriptive sensitivity comparisons and cannot override the primary selection or create new gates.
  * **Trajectory Length Property:** Explicitly disclosed that cumulative summation naturally gives engines with longer trajectories more opportunities to accumulate penalty.
  * **Binding Selection-Boundary Tie Handling Standard:** The Project Owner approved Option B without approving a separate tie-breaking rule. The binding protocol requires: (1) rank engines descending by cumulative NASA penalty; (2) select top-3 when unambiguous; (3) if an exact tie occurs at rank 3/4 boundary, do not invent a tie-breaker; (4) document all tied engine IDs and equal cumulative scores; (5) escalate to Project Owner for explicit determination; (6) do not automatically resolve ties using ascending engine ID, absolute error, true RUL, or any other secondary criterion.
  * **Harmonized Terminology:** Rectified to "engine operating cycles," "sequential engine-cycle observations," and "cumulative operating-cycle exposure."
  * **Independence from B5:** Preserves the official NASA scoring function specifically for `CRIT-8.6.3` ranking, remaining distinct from the linear asymmetric loss framework of Decision B5.

---

### Decision B10: Sequential Bootstrap CI Method & Random Seed
* **Status:** **OWNER APPROVED (OPTION A)** on November 28, 2026 (`DEC-8.6-B10-v1`).
* **Approved Standard:**
  * **Primary Confidence Interval Method:** **Empirical Percentile Bootstrap** ($[\hat{\theta}^*_{0.025}, \hat{\theta}^*_{0.975}]$).
  * **Sensitivity Confidence Interval Method:** **Bias-Corrected and Accelerated (BCa) Bootstrap**.
  * **Bootstrap Replicates:** $B = 2,000$ engine-clustered iterations.
  * **Pseudorandom Seed:** Fixed seed `42` (ensures exact reproducibility across environments; matches Phase 8.2 calibration).
  * **Confidence Level:** Nominal 95% ($\alpha = 0.05$; two-sided interval $[0.025, 0.975]$).
  * **Resampling Unit:** Discrete physical Engine ID ($\text{Engine ID} \in \{1, \dots, 100\}$). Sample $N=100$ engine IDs with replacement.
  * **Complete Trajectory Retention:** Retain all sequential engine-cycle observations of each selected engine intact: $\{(i_k^*, t) \mid t \in \{1, \dots, T_{i_k^*}\}\}$.
  * **Independent Cycle Resampling Prohibition:** Resampling individual cycles independently is strictly prohibited.
  * **Estimand Concordance:** Both primary Engine-Weighted ($\hat{\theta}_{\text{engine}}$) and secondary Cycle-Weighted ($\hat{\theta}_{\text{cycle}}$) estimands are calculated on the identical shared bootstrap resamples per replicate.
  * **Provenance Logging:** Generator algorithm, library versions, seed (42), and replicate count ($B=2,000$) must be formally logged.

---

## 4. Formal Project Owner Master Sign-Off Block

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        PROJECT OWNER MASTER DETERMINATION SIGN-OFF (v12)               │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Project Owner Authority:       Project Owner (Approvals Conveyed 2026-11-17 & 28)      │
│ Authentication Mode:           Explicit approval communicated via conversation session │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ SUMMARY OF DETERMINATIONS (10 of 10 APPROVED):                                         │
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
│ Decision B9 (NASA Ranking):    [X] OPTION B APPROVED (Cumulative Sequential NASA      │
│                                    Penalty Ranking; DEC-8.6-B9-v2 & REC-8.6-B9-001)    │
│ Decision B10 (Bootstrap / Seed)[X] OPTION A APPROVED (Empirical Percentile Primary;    │
│                                    BCa Sensitivity; B=2,000; Seed 42; DEC-8.6-B10-v1)  │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ OVERALL PROTOCOL GATING DECISION:                                                      │
│ [ ] PHASE 8.6 PROTOCOL APPROVED (Proceed to script implementation)                     │
│ [ ] PHASE 8.6 PROTOCOL APPROVED WITH STIPULATIONS (Detail below)                       │
│ [ ] PHASE 8.6 PROTOCOL REJECTED (Revisions required)                                   │
│ [X] PROTOCOL DESIGN UNDER REVIEW / FINAL PROTOCOL CONSOLIDATION PENDING                │
│                                                                                        │
│ EXECUTION AUTHORIZATION:                                                               │
│ [ ] IMPLEMENTATION & EXPERIMENTAL EXECUTION AUTHORIZED                                 │
│ [X] NOT AUTHORIZED (Planning and protocol definition phase only)                       │
└────────────────────────────────────────────────────────────────────────────────────────┘
```
