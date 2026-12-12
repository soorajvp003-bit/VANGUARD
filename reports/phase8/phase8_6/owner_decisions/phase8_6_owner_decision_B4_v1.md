# VANGUARD Phase 8.6 — Project Owner Decision Record
## Decision B4: Severe Overestimation Threshold Grid & Metric Definition

**Decision Record ID:** `DEC-8.6-B4-v1`  
**Decision Reference:** Category B Methodological Decision B4  
**Target Metric:** Dangerous Overestimation Rate $\text{DOR}_\tau(H)$  
**Primary Threshold:** $\tau = 15\text{ cycles}$  
**Sensitivity Thresholds:** $\tau_1 = 30\text{ cycles}$, $\tau_2 = 50\text{ cycles}$  
**Target Horizons:** Primary Horizon H3 ($y \le 50\text{ cycles}$, $N = 33$), Secondary Horizon H2 ($y \le 30\text{ cycles}$, $N = 25$)  
**Governing Document:** [`reports/phase8/phase8_6/phase8_6_research_protocol_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_research_protocol_v1.md)  
**Decision Register:** [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v7.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v7.md)  
**Date of Determination:** November 17, 2026 (2026-11-17)  
**Approval Source:** Project Owner approval conveyed in conversation session  
**Digital Signature:** Not claimed  
**Execution Authorization:** NOT GRANTED (Protocol design and governance review only)  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

---

## 1. Project Owner Determination

The Project Owner has formally reviewed the methodological specification for severe overestimation tolerance and has approved Decision B4:

```
========================================================================================
                          PROJECT OWNER OFFICIAL DETERMINATION
========================================================================================
Decision ID:             Decision B4
Decision Area:           Severe Overestimation Tolerance Sensitivity Grid & Metric Definition
Status:                  OWNER APPROVED
Approval Date:           November 17, 2026 (2026-11-17)
Primary Threshold:       τ = 15 cycles
Sensitivity Threshold 1: τ = 30 cycles
Sensitivity Threshold 2: τ = 50 cycles
Strict Inequality Rule:  e_i = (ŷ_i - y_i) > τ  (Strictly greater than; NEVER >=)
Primary Horizon:         Horizon H3 (RUL y <= 50 cycles, N = 33 engines)
Secondary Horizon:       Horizon H2 (RUL y <= 30 cycles, N = 25 engines)
Governing Criterion:     CRIT-8.6.1: DOR_15(H3) <= 6.0000% (Permitting at most 1 engine)
Sensitivity Mandate:     Sensitivity results (τ = 30, 50) reported separately;
                         shall NOT replace or override primary τ = 15 benchmark.
Epistemic Status:        Phase 8.6 remains a Retrospective Diagnostic Evaluation.
Execution Authorization: NOT GRANTED (Planning and protocol definition phase only)
========================================================================================
```

---

## 2. Mathematical Metric Definition & Strict Inequality Standard

### 2.1 Preserved Mathematical Formulation
The Dangerous Overestimation Rate across a defined operational horizon $H$ under tolerance threshold $\tau$ is formally defined as:

$$\text{DOR}_\tau(H) = \frac{\sum_{i \in H} \mathbb{I}(\hat{y}_i - y_i > \tau)}{|H|} \times 100\%$$

Where:
* $H \subset \{1, \dots, N_{\text{fleet}}\}$ is the evaluation horizon subcohort of terminal test engines.
* $|H|$ is the subcohort denominator (e.g., $N=33$ for H3; $N=25$ for H2).
* $\hat{y}_i$ is the point prediction of remaining useful life for engine $i$ at its terminal snapshot.
* $y_i$ is the ground-truth remaining useful life for engine $i$ at its terminal snapshot.
* $\mathbb{I}(\cdot)$ is the indicator function, evaluating to $1$ if the condition holds, and $0$ otherwise.

### 2.2 Strict Inequality Standard
A dangerous overestimation event occurs **only when** the predicted RUL exceeds the actual RUL by strictly more than $\tau$ cycles:

$$\hat{y}_i - y_i > \tau$$

> [!CAUTION]
> **Strict Inequality Enforcement:**  
> Prediction errors exactly equal to the threshold ($\hat{y}_i - y_i = \tau$) do **NOT** constitute dangerous overestimation events. Silently altering this strict inequality to a non-strict inequality ($\ge$) is strictly prohibited across all implementation code, validation scripts, and audit reports.

---

## 3. Evaluation Hierarchy & Horizon Architecture

### 3.1 Horizon Hierarchy
1. **Primary Retrospective Diagnostic Evaluation Horizon: Horizon H3 ($y \le 50\text{ cycles}$, $N = 33\text{ engines}$):**  
   - Established pursuant to Decision B2 (`DEC-8.6-B2-v1`).
   - Governs `CRIT-8.6.1`: $\text{DOR}_{15}(H3) \le 6.0000\%$.
   - Under Decision B1 (`DEC-8.6-B1-v1`), this permits **at most one (1) dangerous overestimation event** ($1/33 = 3.0303\%$). Two events ($2/33 = 6.0606\%$) strictly fails.
2. **Secondary Retrospective Near-Failure Diagnostic Horizon: Horizon H2 ($y \le 30\text{ cycles}$, $N = 25\text{ engines}$):**  
   - Established pursuant to Decision B3 (`DEC-8.6-B3-v1`).
   - Governs `CRIT-8.6.2` ($\text{UBBF}_{0.95}$) with approved one-sided 95% Clopper–Pearson upper bound convention ($U \approx 11.29\%$).
   - $\text{DOR}_\tau(H2)$ serves as a secondary near-failure operational sensitivity diagnostic.
   - Horizon H2 supplements Horizon H3 and does not replace it.

### 3.2 Sensitivity Threshold Grid & Reporting Hierarchy
* **Primary Benchmark Threshold ($\tau = 15\text{ cycles}$):**  
  $\tau = 15$ cycles represents the primary operational threshold preregistered in Phase 8.0. It constitutes the binding standard for hypothesis evaluation and gating determinations.
* **Sensitivity Threshold 1 ($\tau = 30\text{ cycles}$):**  
  $\tau = 30$ cycles represents a full scheduled depot turnaround interval. It evaluates the incidence of extreme overestimation that could defer maintenance past a major operational cycle.
* **Sensitivity Threshold 2 ($\tau = 50\text{ cycles}$):**  
  $\tau = 50$ cycles evaluates catastrophic overestimation that spans entire maintenance phases.
* **Non-Replacement Rule:**  
  Sensitivity evaluations ($\tau = 30$ and $\tau = 50$) must be reported separately in dedicated sensitivity tables. They **shall not** replace, supersede, or override the primary $\tau = 15$ benchmark results in any summary or gating conclusion.

---

## 4. Discrepancy Tracking & Protocol Alignment Note

In reviewing prior Phase 8.6 documentation:
* In [`phase8_6_metric_definitions_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_metric_definitions_v1.md), $\tau \in \{15, 30, 50\}$ was initially listed under Metric C: Severe Overestimation Rate ($\text{SOR}_\tau$) evaluated fleet-wide ($N=100$ or $13,096$), while Metric D ($\text{DOR}(h, \tau)$) had candidate tolerances $\tau \in \{10, 15\}$ across horizons $h \in \{10, 20, 30, 50\}$.
* **Reconciliation Finding:** Decision B4 formally unifies the severe overestimation threshold grid $\tau \in \{15, 30, 50\}$ for horizon-specific diagnostic evaluations $\text{DOR}_\tau(H)$ with H3 as primary and H2 as secondary, while preserving $\text{SOR}_\tau$ for fleet-wide unconditioned analyses.
* Any variations in notation across early drafts are formally harmonized by this decision record and Register v7 without silently modifying historical records.

---

## 5. Epistemic Classification & Governance Constraints

1. **Retrospective Diagnostic Evaluation:**  
   Because NASA C-MAPSS FD001 test labels were unblinded during Phase 8.5 fine-grained life-stage evaluations, Phase 8.6 is strictly classified as a retrospective diagnostic evaluation, not independent confirmatory or test-set validation. Horizon H3 and Horizon H2 are defined retrospective diagnostic cohorts.
2. **Prior Approvals Preserved:**  
   - Decision B1 (`DEC-8.6-B1-v1`): Strict $\le 6.0000\%$ on H3, permitting $\le 1$ engine.
   - Decision B2 (`DEC-8.6-B2-v1`): H3 Primary Retro. Diag. Horizon ($N=33$), H2 Secondary ($N=25$).
   - Decision B3 (`DEC-8.6-B3-v1`): H2 Secondary Retro. Near-Failure Horizon ($N=25$), 1-sided 95% CP bound $11.29\%$ (`ADD-8.6-CI-H2-001`).
3. **Execution Embargo Active:**  
   This record authorizes protocol definition only. No code implementation, inference, prediction generation, model retraining, or recalibration is authorized.
