# VANGUARD Phase 8.6 — Project Owner Decision Register & Methodological Gating (v7)
## Independent Governance Audit, Preregistration Reconciliations, and Methodological Decision Matrix

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v7.md`  
**Date:** November 17, 2026 (2026-11-17)  
**Predecessor Documents:**  
* [`phase8_6_protocol_decision_register_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v1.md) (Preserved unchanged as historical record)  
* [`phase8_6_protocol_decision_register_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v2.md) (Preserved unchanged as historical record)  
* [`phase8_6_protocol_decision_register_v3.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v3.md) (Preserved unchanged as historical record)  
* [`phase8_6_protocol_decision_register_v4.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v4.md) (Preserved unchanged as historical record)  
* [`phase8_6_protocol_decision_register_v5.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v5.md) (Preserved unchanged as historical record)  
* [`phase8_6_protocol_decision_register_v6.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v6.md) (Preserved unchanged as historical record)  
**Governing Decision Records:**  
* Decision B1: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`)  
* Decision B2: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md) (`DEC-8.6-B2-v1`)  
* Decision B3: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) (`DEC-8.6-B3-v1`)  
* Decision B4: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md) (`DEC-8.6-B4-v1`)  
* Technical Addendum: [`reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md) (`ADD-8.6-CI-H2-001`)  
**Lead Auditor & Methodologist:** Independent Research Methodologist, Statistical Auditor, and Governance Reviewer  
**Document Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Gate:** **IMPLEMENTATION AND EXPERIMENTAL EXECUTION REMAIN STRICTLY UNAUTHORIZED**

---

## 1. Executive Summary & Purpose of Revision v7

This document delivers Revision v7 of the **Phase 8.6 Project Owner Decision Register**, formally recording the Project Owner's explicit binding determinations on **Decision B1**, **Decision B2**, **Decision B3**, and **Decision B4**:

1. **Decision B1 Formally Retained as Approved (Option 1):**  
   Strict percentage standard $\text{DOR}_{15}(y \le 50) \le 6.0000\%$ permits at most one (1) dangerous overestimation event ($1/33 = 3.0303\%$) on the $N=33$ late-life cohort. Exactly two events ($2/33 = 6.0606\%$) strictly fails. Recorded under [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`).
2. **Decision B2 Formally Retained as Approved:**  
   Adoption of **Horizon H3 ($y \le 50\text{ cycles}$, $N=33\text{ engines}$)** under the mandatory designation **Primary Retrospective Diagnostic Evaluation Horizon**, and **Horizon H2 ($y \le 30\text{ cycles}$, $N=25\text{ engines}$)** as the **Secondary Operational Near-Failure Horizon**, pursuant to [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md) (`DEC-8.6-B2-v1`).
3. **Decision B3 Formally Retained as Approved:**  
   Adoption of **Horizon H2 ($y \le 30\text{ cycles}$, $N=25\text{ engines}$)** as the **Secondary Retrospective Near-Failure Diagnostic Horizon**, and approval of the **one-sided 95% Clopper–Pearson upper confidence bound convention ($U \approx 11.29\%$)** for zero observed events ($k = 0$), pursuant to [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) (`DEC-8.6-B3-v1`) and technical addendum [`reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md) (`ADD-8.6-CI-H2-001`).
4. **Decision B4 Formally Approved (Option 1):**  
   The Project Owner has formally approved the **Severe Overestimation Tolerance Sensitivity Grid (Primary $\tau = 15\text{ cycles}$; Sensitivity $\tau \in \{30, 50\text{ cycles}\}$)** under strict inequality ($\hat{y}_i - y_i > \tau$), establishing Horizon H3 ($y \le 50$, $N=33$) as the primary diagnostic horizon and Horizon H2 ($y \le 30$, $N=25$) as the secondary diagnostic horizon, pursuant to [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md) (`DEC-8.6-B4-v1`).
5. **Mandatory Methodological Qualification:**  
   Because NASA C-MAPSS FD001 test labels were unblinded during Phase 8.5, Phase 8.6 is strictly classified as a retrospective diagnostic evaluation, not an independent confirmatory or test-set validation.
6. **Decisions B5 through B8 Retained as Pending:**  
   Methodological recommendations submitted under Category B remain pending Project Owner review.
7. **Decisions B9 and B10 Formally Retained as Unresolved:**  
   Decision B9 (CRIT-8.6.3 NASA penalty ranking standard) and Decision B10 (sequential bootstrap CI method and random seed) remain formally unresolved pending Project Owner determination.

---

## 2. Category A: Existing Locked Phase 8.0 Decisions & Authoritative Reconciliations

The following baseline parameters and constraints are locked by the frozen Phase 8.0 Preregistration ([`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md)) and remain strictly immutable:

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                               CATEGORY A: EXISTING LOCKED PROJECT DECISIONS                             │
├────┬─────────────────────────────┬─────────────────────────────────┬────────────────────────────────────┤
│ #  │ Decision Focus              │ Locked Parameter / Standard     │ Authoritative Source Document      │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A1 │ Champion Pipeline           │ final_xgboost_pipeline.joblib   │ Phase 7 Model Registry;            │
│    │                             │ (SHA-256: 9a440c6c... verified) │ models/phase7/model_configuration  │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A2 │ Conformal Calibrator        │ phase8_2_conformal_calibrator   │ Phase 8.2 Prediction Interval Rep.;│
│    │                             │ (SHA-256: d9ed1aa5... verified) │ models/phase8/auxiliary/           │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A3 │ Core Research Hypothesis H6 │ Dangerous overestimation rate   │ reports/phase8/phase8_0_research_  │
│    │                             │ in late life (y <= 50) <= 6.0%  │ questions_and_hypotheses.md        │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A4 │ Gate 8.6 Primary Criterion  │ CRIT-8.6.1: DOR_15(y<=50)<=6.0% │ reports/phase8/phase8_0_acceptan_  │
│    │                             │ Formal threshold: <= 6.0%       │ ce_criteria.md (Gate 8.6)          │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A5 │ Gate 8.6 Conformal Safety   │ CRIT-8.6.2: UBBF_0.95 = 0.0%    │ reports/phase8/phase8_0_acceptan_  │
│    │                             │ Near failure (y <= 30 cycles)   │ ce_criteria.md (Gate 8.6)          │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A6 │ Gate 8.6 Outlier Forensics  │ CRIT-8.6.3: Top-3 NASA penalty  │ reports/phase8/phase8_0_acceptan_  │
│    │                             │ contributor engine trajectory   │ ce_criteria.md (Gate 8.6)          │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A7 │ Datasets & Raw Splits       │ CMAPSS FD001 Train, Test, RUL   │ data/raw/CMAPSS/ (Verified hashes) │
└────┴─────────────────────────────┴─────────────────────────────────┴────────────────────────────────────┘
```

### 2.1 Formal Reconciliation: Inconsistency in Preregistered Criterion `CRIT-8.6.1`
In the frozen Phase 8.0 preregistration ([`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md)), `CRIT-8.6.1` was preregistered as:
$$\text{DOR}_{15}(\text{Late Life}) \le 6.0\% \quad (\le 2 \text{ engines of } 33)$$

#### Mathematical Audit of the Discrepancy:
* The late-life terminal test cohort ($y_i \le 50\text{ cycles}$) contains exactly $N = 33\text{ engines}$ (Stage 1: $N=7$; Stage 2: $N=18$; Stage 3: $N=8$).
* Evaluating integer counts of dangerous overestimation ($k \in \{0, 1, 2, 3\}$):
  * $k = 0 \implies 0 / 33 = 0.0000\% \le 6.0000\%$ (**PASSES**)
  * $k = 1 \implies 1 / 33 = 3.0303\% \le 6.0000\%$ (**PASSES**)
  * $k = 2 \implies 2 / 33 = 6.0606\% > 6.0000\%$ (**FAILS strictly under percentage threshold**)
  * $k = 3 \implies 3 / 33 = 9.0909\% > 6.0000\%$ (**FAILS**)

#### Governance Audit Finding & Authoritative Owner Resolution:
1. **Mathematical Inconsistency:** The percentage threshold ($\le 6.0\%$) and the parenthetical count ($\le 2\text{ engines}$) cannot both be satisfied by $k=2$ engines.
2. **Formal Project Owner Determination (Approved 2026-11-17):**  
   The Project Owner has reviewed the inconsistency and formally approved **Option 1 (Strict Percentage Interpretation)** via [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`).
3. **Binding Operational Standard:**  
   $$\text{DOR}_{15}(y \le 50) \le 6.0000\%$$
   On the fixed cohort of $N = 33$ late-life terminal test engines, this permits **at most one (1) engine**:
   - $0 / 33 = 0.0000\% \le 6.0000\%$ -> **PASS [COMPLIANT]**
   - $1 / 33 = 3.0303\% \le 6.0000\%$ -> **PASS [COMPLIANT]**
   - $2 / 33 = 6.0606\% > 6.0000\%$ -> **FAIL [NON-COMPLIANT]**
   - $3 / 33 = 9.0909\% > 6.0000\%$ -> **FAIL [NON-COMPLIANT]**
4. **Strict Prohibition of Rounding:** Rounding $6.0606\%$ down to $6.0\%$ to manufacture an artificial pass is strictly prohibited. The parenthetical count $(\le 2\text{ engines})$ is formally superseded.
5. **Preservation of Preregistration:** The frozen Phase 8.0 document remains byte-for-byte unmodified (`f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c`).

---

## 3. Epistemic Classification: Confirmatory vs. Retrospective Diagnostic Validation

To maintain absolute scientific and methodological integrity, the protocol establishes the epistemic boundaries of Phase 8.6:

1. **Prior Exposure of Test Data:**  
   The true test labels of NASA C-MAPSS FD001 ($N=100\text{ engines}$) were fully unblinded and evaluated during Phase 8.5 fine-grained life-stage robustness analyses (`reports/phase8/phase8_5_post_execution_forensic_audit_v1.md`).
2. **Prohibition of "Confirmatory" Claims:**  
   In clinical trials and high-integrity machine learning governance, a study cannot be characterized as a "prospective confirmatory validation" if the hypotheses, metrics, or evaluation procedures are formulated after or concurrently with exposure to the test labels.
3. **Formal Epistemic Designation:**  
   Phase 8.6 is formally designated as a **Retrospective Diagnostic / Failure-Risk Evaluation**.
4. **Historical Benchmark Status of Phase 8.0 Criteria:**  
   The numerical thresholds preregistered in Phase 8.0 serve as **historical benchmark targets**, not independent prospective validation bounds.
5. **Standardized Terminology:**  
   All descriptions referring to "primary confirmatory horizon" are formally replaced with:
   $$\textbf{Primary Retrospective Diagnostic Evaluation Horizon}$$
6. **Project Owner Sign-Off:**  
   Approved pursuant to [`owner_decisions/phase8_6_owner_decision_B2_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md) (`DEC-8.6-B2-v1`), [`owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) (`DEC-8.6-B3-v1`), and [`owner_decisions/phase8_6_owner_decision_B4_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md) (`DEC-8.6-B4-v1`).

---

## 4. Statistical Power & Finite-Sample Limitation Analysis

The protocol explicitly disallows subjective or unsupported labels (such as "moderate power") for small-sample terminal cohorts.

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                SMALL-SAMPLE STATISTICAL PRECISION & ATTAINABLE BOUNDS                                  │
├─────────┬─────────────┬─────────────┬────────────────┬──────────────────┬──────────────────────────────────────────────┤
│ Horizon │ Sample Size │ Granularity │ Exact 95% CI   │ One-Sided 95%    │ Statistical Precision & Limitation           │
│         │ (Engines)   │ (1 / N)     │ (at k = 0)     │ Upper Bound (k=0)│                                              │
├─────────┼─────────────┼─────────────┼────────────────┼──────────────────┼──────────────────────────────────────────────┤
│ H1      │ N = 7       │ 14.29%      │ [0.00%, 40.96%]│ 34.82%           │ High uncertainty. Single failure is 14.29%.  │
│ (y<=10) │ (Stage 1)   │ per unit    │                │                  │ Zero observed failures yields upper bound    │
│         │             │             │                │                  │ of 34.82% (1-sided) or 40.96% (2-sided).     │
├─────────┼─────────────┼─────────────┼────────────────┼──────────────────┼──────────────────────────────────────────────┤
│ H2      │ N = 25      │ 4.00%       │ [0.00%, 13.72%]│ 11.29%           │ Finite sample. Granularity is 4.00%.         │
│ (y<=30) │ (Stages 1+2)│ per unit    │ [Two-Sided CI] │ [APPROVED B3]    │ Zero observed failures yields 1-sided 11.29% │
│         │             │             │                │                  │ or 2-sided 13.72%. Cannot rule out > 10%.    │
├─────────┼─────────────┼─────────────┼────────────────┼──────────────────┼──────────────────────────────────────────────┤
│ H3      │ N = 33      │ 3.03%       │ [0.00%, 10.58%]│ 8.69%            │ Insufficient precision to exclude 6.0% at k=0│
│ (y<=50) │ (Stages 1-3)│ per unit    │ [Two-Sided CI] │ (1-Sided Bound)  │ At k=0, 1-sided (8.69%) and 2-sided (10.58%) │
│         │             │             │                │                  │ exceed 6.0%. At k=1, 2-sided CI [0.08, 15.79]│
└─────────┴─────────────┴─────────────┴────────────────┴──────────────────┴──────────────────────────────────────────────┘
```

### Statistical Power Principles & Horizon H2 Confidence Convention:
1. **Approved Confidence Convention for Horizon H2 (Decision B3):**  
   Under Project Owner Decision B3 (`DEC-8.6-B3-v1`), the authoritative primary convention for Horizon H2 ($N = 25$) when zero breaches are observed ($k = 0$) is the **exact one-sided 95% Clopper–Pearson upper confidence bound**:
   $$U = 1 - (0.05)^{1/25} = 1 - (0.05)^{0.04} \approx 0.112928 \approx 11.29\%$$
2. **Delineation from Two-Sided Limit ($13.72\%$):**  
   Predecessor documents cited $13.72\%$ as the upper limit of the exact two-sided 95% confidence interval ($[0.0000\%, \; 13.7185\%]$ based on $\alpha/2 = 0.025$). As established in Addendum `ADD-8.6-CI-H2-001`, both figures are mathematically valid under their respective assumptions, but must never be conflated.
3. **Mandatory Reporting Format:**  
   Every presentation of binary proportions on Horizon H2 must state:
   - Observed event count ($k$)
   - Denominator ($N$)
   - Sample rate ($k/N$)
   - Confidence interval convention (one-sided vs. two-sided)
   - Numerical bound ($11.29\%$ for one-sided $95\%$; $13.72\%$ for two-sided $95\%$)
4. **Prohibition of the Zero-Risk Fallacy:**  
   Observing $0/25$ breaches **shall never** be interpreted as proof of zero underlying operational risk.

---

## 5. Complete Mathematical Metric Specifications & Severe Overestimation Framework

The following eight metrics form the exhaustive quantitative framework for Phase 8.6:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   PHASE 8.6 CORE METRIC SPECIFICATION MATRIX                           │
├────┬────────────┬─────────────────────────────┬────────────────────────────────┬───────────────────────┤
│ #  │ Metric     │ Mathematical Formula        │ Denominator & Unit of Analysis │ Direction of Risk     │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 1  │ DOR_τ(H)   │ ∑ 𝕀(e_i > τ ∧ i ∈ H)        │ N_H = |H| (H3: 33; H2: 25)     │ Higher = Unsafe       │
│    │            │ ───────────────────         │ Unit: Physical Engine Unit     │ (Late Overestimation) │
│    │            │          N_H                │ Primary τ=15; Sens: τ in{30,50}│                       │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 2  │ OR         │ (1/N) ∑ 𝕀(e_i > 0)          │ Total population N (100 or     │ >50% = Non-conserv.   │
│    │            │                             │ 13,096). Unit: Engine or Cycle │ <50% = Conservative   │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 3  │ SOR_τ      │ (1/N) ∑ 𝕀(e_i > τ)          │ Total population N.            │ Higher = Elevated     │
│    │            │ for τ ∈ {15, 30, 50}        │ Unit: Engine or Cycle          │ Tail Risk             │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 4  │ DOR(h, τ)  │ ∑ 𝕀(e_i > τ ∧ y_i <= h)     │ N_h = ∑ 𝕀(y_i <= h)            │ Higher = Increased    │
│    │            │ ─────────────────────────── │ Unit: Physical Engine Unit     │ Horizon Hazard        │
│    │            │           N_h               │ h in {10, 20, 30, 50}          │                       │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 5  │ FSR_10     │ ∑ 𝕀(y_i <= 10 ∧ ŷ_i > 10)   │ N_10 = ∑ 𝕀(y_i <= 10) = 7      │ Higher = Critical     │
│    │            │ ─────────────────────────── │ Unit: Physical Engine Unit     │ Missed Grounding      │
│    │            │           N_10              │                                │                       │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 6  │ FSR_30     │ ∑ 𝕀(y_i <= 30 ∧ ŷ_i > 30)   │ N_30 = ∑ 𝕀(y_i <= 30) = 25     │ Higher = Missed Depot │
│    │            │ ─────────────────────────── │ Unit: Physical Engine Unit     │ Turnaround Window     │
│    │            │           N_30              │                                │                       │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 7  │ UBBF_0.95  │ ∑ 𝕀(y_i < L̂_i,0.05 ∧ y_i<=30)│ N_30 = ∑ 𝕀(y_i <= 30) = 25     │ Higher = Conformal    │
│    │ & Raw Margin ─────────────────────────── │ Unit: Physical Engine Unit     │ Bound Failure         │
│    │            │           N_30              │                                │                       │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 8  │ RAIR_2,κ   │ L̄_{2, κ:1}(Late Life)       │ L̄_{2, 1:1}(Late Life) [MSE]    │ Descriptive Metric    │
│    │ (Descript.)│ ─────────────────────────── │ Unit: Ratio of Cohort Means    │ (Directional Loss     │
│    │            │ L̄_{2, 1:1}(Late Life)       │ Defined as NA if MSE == 0      │  Composition)         │
└────┴────────────┴─────────────────────────────┴────────────────────────────────┴───────────────────────┘
```

### 5.1 Detailed Specifications for Dangerous Overestimation (Decision B4)

#### 1. Dangerous Overestimation Rate ($\text{DOR}_\tau(H)$):
* **Mathematical Formula:**  
  $$\text{DOR}_\tau(H) = \frac{\sum_{i \in H} \mathbb{I}(\hat{y}_i - y_i > \tau)}{|H|} \times 100\%$$
* **Strict Inequality Standard:**  
  An overestimation event occurs strictly when $\hat{y}_i - y_i > \tau$. Errors exactly equal to $\tau$ cycles do **NOT** count. Non-strict ($\ge$) inequality is strictly prohibited.
* **Severe Overestimation Grid (Decision B4):**
  * **Primary Benchmark:** $\tau = 15\text{ cycles}$.
  * **Sensitivity Threshold 1:** $\tau = 30\text{ cycles}$ (Depot turnaround window).
  * **Sensitivity Threshold 2:** $\tau = 50\text{ cycles}$ (Major overhaul phase).
* **Evaluation Horizons:**
  * **Primary Horizon H3 ($y \le 50$, $N=33$):** Primary retrospective diagnostic evaluation horizon. Governs `CRIT-8.6.1`: $\text{DOR}_{15}(H3) \le 6.0000\%$ (at most 1 engine of 33 per Decision B1).
  * **Secondary Horizon H2 ($y \le 30$, $N=25$):** Secondary retrospective near-failure diagnostic horizon per Decision B3.
* **Sensitivity Reporting Mandate:**  
  Results for $\tau = 30$ and $\tau = 50$ must be reported in dedicated sensitivity tables. Sensitivity results shall **never** replace, override, or supersede the primary $\tau = 15$ benchmark.
* **Uncertainty Method:** Primary: Exact Clopper-Pearson binomial interval (one-sided and two-sided). Secondary: Engine-level bootstrap ($B=2,000$).

#### 2. Ordinary Overestimation Rate ($\text{OR}$):
* **Mathematical Formula:**  
  $$\text{OR} = \frac{1}{N} \sum_{i=1}^N \mathbb{I}(\hat{y}_i > y_i)$$
* **Denominator:** Total population size $N$ ($100$ engines for terminal; $13,096$ cycles for sequential).
* **Direction of Risk:** Quantifies directional asymmetry ($>50\%$ non-conservative bias; $<50\%$ conservative).

#### 3. Severe Overestimation Rate ($\text{SOR}_\tau$):
* **Mathematical Formula:**  
  $$\text{SOR}_\tau = \frac{1}{N} \sum_{i=1}^N \mathbb{I}(\hat{y}_i - y_i > \tau) \quad \text{for } \tau \in \{15, 30, 50\text{ cycles}\}$$
* **Denominator:** Total population size $N$ (unconditioned fleet-wide).
* **Direction of Risk:** Heavy right-tail prediction risk across the full life cycle.

#### 4. Conformal Lower Bound Safety Metric ($\text{UBBF}_{0.95}$):
* **Mathematical Formulation (Dual Reporting):**  
  * **Clipped Operational Breach Rate:**  
    $$\text{UBBF}_{0.95} = \frac{\sum_{i=1}^N \mathbb{I}(y_i < \hat{L}_{i,0.05} \;\land\; y_i \le 30)}{\sum_{i=1}^N \mathbb{I}(y_i \le 30)} \quad \text{where } \hat{L}_{i,0.05} = \max(0, \hat{y}_i - 20.0386)$$
  * **Unclipped Analytical Residual Exceedance Rate:**  
    $$\text{RER}_{20.04} = \frac{\sum_{i=1}^N \mathbb{I}((\hat{y}_i - y_i) > 20.0386 \;\land\; y_i \le 30)}{\sum_{i=1}^N \mathbb{I}(y_i \le 30)}$$
* **Denominator:** Exactly $N_{30} = 25\text{ engines}$.
* **Uncertainty Method:** Primary: Exact one-sided 95% Clopper–Pearson upper bound ($U \approx 11.29\%$ at $k=0$ per Decision B3). Secondary: Exact two-sided 95% Clopper–Pearson interval ($[0.00\%, 13.72\%]$).

#### 5. Relative Asymmetric Inflation Ratio ($\text{RAIR}_{2,\kappa}$) as a Descriptive Metric:
* **Mathematical Formulation:**  
  $$\text{RAIR}_{p, \kappa} = \frac{\bar{L}_{\text{asym}}(p, \kappa)}{\bar{L}_{\text{sym}}(p)} = \frac{\frac{1}{N_{\text{late}}} \sum_{i \in \mathcal{P}_{\text{late}}} \left[ \kappa \cdot (e_i^+)^p + 1.0 \cdot (e_i^-)^p \right]}{\frac{1}{N_{\text{late}}} \sum_{i \in \mathcal{P}_{\text{late}}} |e_i|^p}$$
* **Zero Denominator Handling:** If $\bar{L}_{\text{sym}}(p) = 0$, defined as **$\text{NA}$**.
* **Governance Status:** Descriptive Sensitivity Metric Only. Not an acceptance or safety gate. Absolute asymmetric loss values must always be reported alongside MAE and RMSE.

---

## 6. Sequential Metric Estimands: Cycle-Weighted vs. Engine-Weighted Formulations

In sequential trajectory evaluation ($N_{\text{total}} = 13,096\text{ flight cycles}$ across $N = 100\text{ engines}$), trajectory lengths vary from $T_{\min} = 31$ to $T_{\max} = 303\text{ cycles}$ (mean $\bar{T} = 130.96$). Both estimands are explicitly formulated:

### 6.1 Estimand A: Cycle-Weighted Estimand
$$\hat{\theta}_{\text{cycle}} = \frac{\sum_{i=1}^N \sum_{t=1}^{T_i} \mathbb{I}(e_{i,t} \in \mathcal{E})}{\sum_{i=1}^N T_i}$$

### 6.2 Estimand B: Engine-Weighted Estimand
$$\hat{\theta}_{\text{engine}} = \frac{1}{N} \sum_{i=1}^N \left( \frac{1}{T_i} \sum_{t=1}^{T_i} \mathbb{I}(e_{i,t} \in \mathcal{E}) \right)$$

### 6.3 Primary Estimand Designation & Uncertainty Methodology
* **Primary Estimand:** The Engine-Weighted Estimand ($\hat{\theta}_{\text{engine}}$) is primary.
* **Mandatory Dual Reporting:** All sequential tables must report both Cycle-Weighted and Engine-Weighted estimates.
* **Clustered Uncertainty:** Clustered bootstrapping ($B=2,000$ resamples) at the engine level.

---

## 7. FSR and Conformal Lower-Bound Safety Disambiguation

* **Zero Sample Breaches Does NOT Prove Zero Real-World Risk:**  
  Under exact Clopper-Pearson statistics, zero observed failures on $N=25$ engines leaves the one-sided 95% upper confidence bound at **$11.29\%$** ($U = 1 - (0.05)^{1/25}$), and the two-sided 95% confidence interval at $[0.00\%, 13.72\%]$. On $N=7$ engines, the one-sided 95% upper confidence bound is **$34.82\%$**, and the two-sided upper limit is $40.96\%$.
* **Marginal Guarantees vs. Conditional Subgroups:**  
  Conformal guarantees hold marginally over $(X, y)$, not conditionally across arbitrary post-hoc subgroups. Conditional exceedances provide empirical diagnostic value without invalidating marginal coverage.

---

## 8. Formal Protocol Specification for `CRIT-8.6.3` (Top-3 NASA Penalty Forensics)

* **NASA Scoring Function:**
  $$S = \sum_{i=1}^N h(d_i), \quad d_i = \hat{y}_i - y_i$$
  $$h(d_i) = \begin{cases} 
  e^{-d_i / 13} - 1, & d_i < 0 \quad (\text{Underestimation / Conservative Early Call}) \\ 
  e^{d_i / 10} - 1, & d_i \ge 0 \quad (\text{Overestimation / Unconservative Late Call}) 
  \end{cases}$$
* **Ranking Dimensions (Unresolved in Phase 8.0):**  
  Option A (Terminal Snapshot) vs. Option B (Cumulative Sequential) vs. Option C (Mean Sequential). Submitted under Decision B9.
* **Deterministic Tie-Breaking:** (1) Higher $|d_i|$; (2) Lower $y_i$; (3) Lower Unit ID.

---

## 9. Category B: Proposed Methodological Decisions Requiring Project Owner Approval

The following ten decisions are formally tracked for Project Owner determination:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                           CATEGORY B: METHODOLOGICAL DECISIONS FOR OWNER APPROVAL                      │
├────┬─────────────────────────────┬───────────────────────────────────────┬─────────────────────────────┤
│ #  │ Decision Area               │ Proposed Methodological Recommendation│ Owner Determination Status  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B1 │ CRIT-8.6.1 Integer Threshold│ Reconcile preregistration gap via:    │ [X] OPTION 1 APPROVED       │
│    │ Reconciliation              │ Option 1: k <= 1 engine (strict 6.0%) │     (Strict <= 1 eng, 3.03%)│
│    │                             │ Record: DEC-8.6-B1-v1 (2026-11-17)    │     DOR_15 <= 6.0000%       │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B2 │ Diagnostic Horizon          │ Adopt Horizon H3 (y <= 50 cycles, N=33│ [X] OWNER APPROVED          │
│    │ Designation                 │ as Primary Retrospective Diagnostic H.│     (H3: N=33 Primary Retro;│
│    │                             │ Record: DEC-8.6-B2-v1 (2026-11-17)    │      H2: N=25 Secondary)    │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B3 │ Operational Near-Failure H. │ Adopt Horizon H2 (y <= 30 cycles, N=25│ [X] OPTION 1 APPROVED       │
│    │ & CI Upper Bound Convention │ as Secondary Retrospective Near-      │     (H2: N=25 Secondary;    │
│    │                             │ Failure Horizon; Approved 95% 1-sided │      1-Sided 95% CP: 11.29%)│
│    │                             │ CP bound: U ≈ 11.29% (DEC-8.6-B3-v1)  │     Record: DEC-8.6-B3-v1   │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B4 │ Severe Overest. Tolerance   │ Primary benchmark: τ = 15 cycles.     │ [X] OPTION 1 APPROVED       │
│    │ Sensitivity Grid & Metric   │ Sensitivity grid: τ in {30, 50}.      │     (Primary τ=15, Sens:    │
│    │ Definition                  │ Strict inequality: (ŷ - y) > τ        │      30, 50; Strict > τ)    │
│    │                             │ Record: DEC-8.6-B4-v1 (2026-11-17)    │     Record: DEC-8.6-B4-v1   │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B5 │ Asymmetric Loss Benchmark   │ Primary benchmark: κ = 5:1 (squared). │ [ ] APPROVED AS SUBMITTED   │
│    │ & Reporting Requirements    │ Sensitivity: 2:1 and 10:1. Mandate    │ [ ] MODIFICATION REQUESTED  │
│    │                             │ reporting absolute loss + MAE/RMSE.   │                             │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B6 │ Sequential Estimand & Pop.  │ Primary Sequential: Engine-Weighted.  │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ Secondary: Cycle-Weighted. Clustered  │ [ ] MODIFICATION REQUESTED  │
│    │                             │ bootstrap (B=2000) for uncertainty.   │                             │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B7 │ Epistemic Classification    │ Classify Phase 8.6 as Retrospective   │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ Diagnostic / Failure-Risk Evaluation. │ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B8 │ Exploratory Diagnostic Gates│ Adopt CRIT-8.6.4 (FSR_10 = 0.0%).     │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ Remove RAIR gate; treat RAIR as       │ [ ] MODIFICATION REQUESTED  │
│    │                             │ descriptive sensitivity metric only.  │                             │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B9 │ CRIT-8.6.3 NASA Penalty     │ Adopt Option A: Terminal snapshot     │ [ ] UNRESOLVED              │
│    │ Ranking Standard            │ ranking as primary benchmark, with    │     Pending Owner Decision  │
│    │                             │ deterministic tie-breaking hierarchy. │     (Option A Recommended)  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B10│ Sequential Bootstrap CI     │ Adopt Empirical Percentile Bootstrap  │ [ ] UNRESOLVED              │
│    │ Method & Random Seed        │ with fixed pseudorandom Seed 42.      │     Pending Owner Decision  │
│    │                             │ Evaluate BCa bootstrap as sensitivity.│     (Option 1 Recommended)  │
└────┴─────────────────────────────┴───────────────────────────────────────┴─────────────────────────────┘
```

---

## 10. Category C: Unresolved Research Questions & Future Phase 9 Transfer Strategy

1. **Question C1: Operational Mitigation of Conformal Zero-Clipping:** Dispatch safety buffer offsets ($\hat{L}_{0.05} > 5$).
2. **Question C2: Phase-Lag Hazard from Temporal Smoothing:** Late-life overestimation risk from filtering.
3. **Prospective Phase 9 External Transfer Evaluation Strategy (C-MAPSS FD003):** External transfer evaluation on FD003 subject to independent protocol and authorization. **Phase 9 has NOT started, and no Phase 9 activity may occur during Phase 8.6.**

---

## 11. Formal Project Owner Sign-Off Block

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        PHASE 8.6 PROTOCOL APPROVAL GATING (v7)                         │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Project Owner Authority:       Project Owner (Approvals Conveyed 2026-11-17)           │
│ Role / Title:                  Project Owner / Principal Research Authority            │
│ Date of Decision:              November 17, 2026 (Decisions B1, B2, B3 & B4 Approved)  │
│ Authentication Mode:           Explicit approval communicated via conversation session │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ DECISION STATUS ON PHASE 8.6 PROTOCOL v7:                                              │
│ [X] DECISION B1 APPROVED (Strict <= 1 engine / DOR_15 <= 6.0000% via DEC-8.6-B1-v1)   │
│ [X] DECISION B2 APPROVED (H3 Primary Retro. Diag. N=33, H2 Secondary N=25             │
│                           via DEC-8.6-B2-v1)                                           │
│ [X] DECISION B3 APPROVED (H2 Secondary Retro. Near-Failure N=25; 1-Sided 95% CP 11.29% │
│                           via DEC-8.6-B3-v1 & ADD-8.6-CI-H2-001)                       │
│ [X] DECISION B4 APPROVED (Primary tau=15, Sens: 30, 50; Strict > tau; H3 Primary,      │
│                           H2 Secondary via DEC-8.6-B4-v1)                              │
│ [ ] DECISIONS B5-B8 PENDING OWNER REVIEW                                               │
│ [ ] DECISIONS B9, B10 UNRESOLVED / PENDING OWNER DETERMINATION                         │
│                                                                                        │
│ OVERALL PROTOCOL GATING DECISION:                                                      │
│ [ ] APPROVED AS SUBMITTED (Authorize Phase 8.6 implementation and execution)           │
│ [ ] APPROVED WITH MODIFICATIONS (Implement specified adjustments before execution)    │
│ [ ] REJECTED / REVISE PROTOCOL (Require further methodological adjustments)            │
│ [X] PROTOCOL DESIGN UNDER REVIEW (Decisions B9 and B10 pending)                        │
│                                                                                        │
│ EXECUTION AUTHORIZATION:                                                               │
│ [ ] IMPLEMENTATION & EXPERIMENTAL EXECUTION AUTHORIZED                                 │
│ [X] NOT AUTHORIZED (Planning and protocol definition phase only)                       │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

**Final Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
*Implementation and experimental execution remain strictly unauthorized until the Project Owner signs this register.*
