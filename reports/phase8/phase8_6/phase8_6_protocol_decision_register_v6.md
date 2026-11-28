# VANGUARD Phase 8.6 — Project Owner Decision Register & Methodological Gating (v6)
## Independent Governance Audit, Preregistration Reconciliations, and Methodological Decision Matrix

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v6.md`  
**Date:** November 17, 2026 (2026-11-17)  
**Predecessor Documents:**  
* [`phase8_6_protocol_decision_register_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v1.md) (Preserved unchanged as historical record)  
* [`phase8_6_protocol_decision_register_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v2.md) (Preserved unchanged as historical record)  
* [`phase8_6_protocol_decision_register_v3.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v3.md) (Preserved unchanged as historical record)  
* [`phase8_6_protocol_decision_register_v4.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v4.md) (Preserved unchanged as historical record)  
* [`phase8_6_protocol_decision_register_v5.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v5.md) (Preserved unchanged as historical record)  
**Governing Decision Records:**  
* Decision B1: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`)  
* Decision B2: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md) (`DEC-8.6-B2-v1`)  
* Decision B3: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) (`DEC-8.6-B3-v1`)  
* Technical Addendum: [`reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md) (`ADD-8.6-CI-H2-001`)  
**Lead Auditor & Methodologist:** Independent Research Methodologist, Statistical Auditor, and Governance Reviewer  
**Document Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Gate:** **IMPLEMENTATION AND EXPERIMENTAL EXECUTION REMAIN STRICTLY UNAUTHORIZED**

---

## 1. Executive Summary & Purpose of Revision v6

This document delivers Revision v6 of the **Phase 8.6 Project Owner Decision Register**, formally recording the Project Owner's explicit binding determinations on **Decision B1**, **Decision B2**, and **Decision B3**:

1. **Decision B1 Formally Retained as Approved (Option 1):**  
   Strict percentage standard $\text{DOR}_{15}(y \le 50) \le 6.0000\%$ permits at most one (1) dangerous overestimation event ($1/33 = 3.0303\%$) on the $N=33$ late-life cohort. Exactly two events ($2/33 = 6.0606\%$) strictly fails. Recorded under [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`).
2. **Decision B2 Formally Retained as Approved:**  
   Adoption of **Horizon H3 ($y \le 50\text{ cycles}$, $N=33\text{ engines}$)** under the mandatory designation **Primary Retrospective Diagnostic Evaluation Horizon**, and **Horizon H2 ($y \le 30\text{ cycles}$, $N=25\text{ engines}$)** as the **Secondary Operational Near-Failure Horizon**, pursuant to [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md) (`DEC-8.6-B2-v1`).
3. **Decision B3 Formally Approved:**  
   The Project Owner has formally approved the adoption of **Horizon H2 ($y \le 30\text{ cycles}$, $N=25\text{ engines}$)** under the mandatory designation **Secondary Retrospective Near-Failure Diagnostic Horizon** (governing `CRIT-8.6.2`), and the adoption of the **one-sided 95% Clopper–Pearson upper confidence bound convention ($U = 1 - (0.05)^{1/25} \approx 11.29\%$)** for zero observed events ($k = 0$), pursuant to [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) (`DEC-8.6-B3-v1`) and technical addendum [`reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md) (`ADD-8.6-CI-H2-001`).
4. **Mandatory Methodological Qualification:**  
   Because NASA C-MAPSS FD001 test labels were previously exposed and unblinded during Phase 8.5, Phase 8.6 is strictly classified as a retrospective diagnostic evaluation, not an independent confirmatory or test-set validation. Neither Horizon H3 nor Horizon H2 shall be described as an untouched or independent validation cohort.
5. **Decisions B4 through B8 Retained as Pending:**  
   Methodological recommendations submitted under Category B remain pending Project Owner review.
6. **Decisions B9 and B10 Formally Retained as Unresolved:**  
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
│ A1 │ Frozen Champion Pipeline    │ final_xgboost_pipeline.joblib   │ Phase 7 Model Registry;            │
│    │                             │ (SHA-256: 9a440c6c... verified) │ models/phase7/model_configuration  │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A2 │ Frozen Conformal Calibrator │ phase8_2_conformal_calibrator   │ Phase 8.2 Prediction Interval Rep.;│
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
│ A7 │ Frozen Datasets & Raw Splits│ CMAPSS FD001 Train, Test, RUL   │ data/raw/CMAPSS/ (Verified hashes) │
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
2. **Removal of Speculative Rationale:** Revision v2 suggested that the parenthetical count assumed "loose visual rounding". Because the Phase 8.0 text provides no historical justification or commentary, this assertion was formally retracted as speculative.
3. **Formal Project Owner Determination (Approved 2026-11-17):**  
   The Project Owner has reviewed the inconsistency and formally approved **Option 1 (Strict Percentage Interpretation)** via [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`).
4. **Binding Operational Standard:**  
   $$\text{DOR}_{15}(y \le 50) \le 6.0000\%$$
   On the fixed cohort of $N = 33$ late-life terminal test engines, this permits **at most one (1) engine**:
   - $0 / 33 = 0.0000\% \le 6.0000\%$ -> **PASS [COMPLIANT]**
   - $1 / 33 = 3.0303\% \le 6.0000\%$ -> **PASS [COMPLIANT]**
   - $2 / 33 = 6.0606\% > 6.0000\%$ -> **FAIL [NON-COMPLIANT]**
   - $3 / 33 = 9.0909\% > 6.0000\%$ -> **FAIL [NON-COMPLIANT]**
5. **Strict Prohibition of Rounding:** Rounding $6.0606\%$ down to $6.0\%$ to manufacture an artificial pass is strictly prohibited. The parenthetical count $(\le 2\text{ engines})$ is formally superseded.
6. **Preservation of Preregistration:** The frozen Phase 8.0 document remains byte-for-byte unmodified (`f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c`). This determination represents an authoritative governance resolution rather than a retrospective alteration.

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
   The numerical thresholds preregistered in Phase 8.0 (e.g., $\text{DOR}_{15} \le 6.0\%$) serve as **historical benchmark targets**, not independent prospective validation bounds.
5. **Standardized Terminology:**  
   All descriptions referring to "primary confirmatory horizon" are formally replaced with:
   $$\textbf{Primary Retrospective Diagnostic Evaluation Horizon}$$
6. **Project Owner Sign-Off (Decisions B2 & B3 Approved):**  
   Pursuant to [`owner_decisions/phase8_6_owner_decision_B2_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md) (`DEC-8.6-B2-v1`) and [`owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) (`DEC-8.6-B3-v1`), the Project Owner has formally approved:
   - **Horizon H3 ($y \le 50\text{ cycles}$, $N=33\text{ engines}$, Stages 1–3):** Primary Retrospective Diagnostic Evaluation Horizon.
   - **Horizon H2 ($y \le 30\text{ cycles}$, $N=25\text{ engines}$, Stages 1–2):** Secondary Retrospective Near-Failure Diagnostic Horizon.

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
   Observing $0/25$ breaches **shall never** be interpreted as proof of zero underlying operational risk. Under the approved one-sided convention, observing $0/25$ breaches is statistically compatible with an underlying operational breach rate of up to $11.29\%$ at 95% confidence.
5. **Sample Point Estimate Gating:**  
   `CRIT-8.6.1` is evaluated strictly as an **empirical sample statistic** ($\hat{p} = k/33 \le \tau_{\text{gate}}$), not as an inferential hypothesis test satisfying asymptotic statistical power requirements.
6. **Exact Binomial Formulations as Primary:**  
   The primary inferential uncertainty method for all terminal binary proportions is the **exact Clopper-Pearson binomial confidence interval** derived from the Beta distribution:
   $$\text{CI}_{1-\alpha} = \left[ B\left(\frac{\alpha}{2}; k, N-k+1\right), B\left(1-\frac{\alpha}{2}; k+1, N-k\right) \right]$$

---

## 5. Complete Mathematical Metric Specifications

The following eight metrics form the exhaustive quantitative framework for Phase 8.6:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   PHASE 8.6 CORE METRIC SPECIFICATION MATRIX                           │
├────┬────────────┬─────────────────────────────┬────────────────────────────────┬───────────────────────┤
│ #  │ Metric     │ Mathematical Formula        │ Denominator & Unit of Analysis │ Direction of Risk     │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 1  │ DOR_15     │ ∑ 𝕀(e_i > 15 ∧ y_i <= 50)   │ N_late = ∑ 𝕀(y_i <= 50) = 33   │ Higher = Unsafe       │
│    │            │ ─────────────────────────── │ Unit: Physical Engine Unit     │ (Late Overestimation) │
│    │            │          N_late             │                                │                       │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 2  │ OR         │ (1/N) ∑ 𝕀(e_i > 0)          │ Total population N (100 or     │ >50% = Non-conserv.   │
│    │            │                             │ 13,096). Unit: Engine or Cycle │ <50% = Conservative   │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 3  │ SOR_τ      │ (1/N) ∑ 𝕀(e_i > τ)          │ Total population N.            │ Higher = Elevated     │
│    │            │ for τ ∈ {15, 30, 50}        │ Unit: Engine or Cycle          │ Tail Risk             │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 4  │ DOR(h, τ)  │ ∑ 𝕀(e_i > τ ∧ y_i <= h)     │ N_h = ∑ 𝕀(y_i <= h)            │ Higher = Increased    │
│    │            │ ─────────────────────────── │ Unit: Physical Engine Unit     │ Horizon Hazard        │
│    │            │           N_h               │                                │                       │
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

### 5.1 Detailed Metric Formulations

#### 1. Dangerous Overestimation Rate ($\text{DOR}_{15}$):
* **Mathematical Formula:**  
  $$\text{DOR}_{15} = \frac{1}{N_{\text{late}}} \sum_{i \in \mathcal{P}_{\text{late}}} \mathbb{I}(\hat{y}_i - y_i > 15\text{ cycles}) \quad \text{where } \mathcal{P}_{\text{late}} = \{i \mid y_i \le 50\}$$
* **Numerator:** Count of engines in the primary retrospective diagnostic evaluation horizon ($y_i \le 50$) with overestimation error exceeding $+15\text{ cycles}$.
* **Denominator:** Exactly $N_{\text{late}} = 33\text{ engines}$.
* **Unit of Analysis:** Physical engine unit (terminal snapshot).
* **Direction of Risk:** Higher values indicate dangerous operational overestimation, risking unscheduled failure in flight.
* **Uncertainty Method:** Primary: Exact Clopper-Pearson 95% binomial interval. Secondary: Engine-level bootstrap ($B=2,000$).

#### 2. Ordinary Overestimation Rate ($\text{OR}$):
* **Mathematical Formula:**  
  $$\text{OR} = \frac{1}{N} \sum_{i=1}^N \mathbb{I}(\hat{y}_i > y_i)$$
* **Numerator:** Count of observations where prediction exceeds ground-truth RUL ($\hat{y}_i - y_i > 0$).
* **Denominator:** Total population size $N$ ($100$ engines for terminal; $13,096$ cycles for sequential).
* **Unit of Analysis:** Engine unit (terminal) or flight cycle / engine trajectory (sequential).
* **Direction of Risk:** Quantifies directional asymmetry. Values $> 50\%$ reflect non-conservative calibration bias; values $< 50\%$ reflect conservative bias.
* **Uncertainty Method:** Exact Clopper-Pearson interval (terminal); engine-clustered bootstrap (sequential).

#### 3. Severe Overestimation Rate ($\text{SOR}_\tau$):
* **Mathematical Formula:**  
  $$\text{SOR}_\tau = \frac{1}{N} \sum_{i=1}^N \mathbb{I}(\hat{y}_i - y_i > \tau) \quad \text{for } \tau \in \{15, 30, 50\text{ cycles}\}$$
* **Numerator:** Count of observations exceeding error tolerance $\tau$.
* **Denominator:** Total population size $N$.
* **Unit of Analysis:** Engine unit (terminal) or flight cycle / engine trajectory (sequential).
* **Direction of Risk:** Quantifies heavy right-tail prediction risk across the full life cycle.
* **Uncertainty Method:** Exact Clopper-Pearson interval (terminal); engine-clustered bootstrap (sequential).

#### 4. Generalized Dangerous Overestimation Rate ($\text{DOR}(h, \tau)$):
* **Mathematical Formula:**  
  $$\text{DOR}(h, \tau) = \frac{\sum_{i=1}^N \mathbb{I}(y_i \le h \;\land\; \hat{y}_i - y_i > \tau)}{\sum_{i=1}^N \mathbb{I}(y_i \le h)} \quad \text{for } h \in \{10, 20, 30, 50\}, \; \tau \in \{10, 15\}$$
* **Numerator:** Critical-stage engines ($y_i \le h$) with overestimation error exceeding tolerance $\tau$.
* **Denominator:** Count of engines in critical horizon $h$ ($N_h$).
* **Unit of Analysis:** Physical engine unit.
* **Direction of Risk:** Evaluates hazard containment across tighter operational timeframes.
* **Uncertainty Method:** Exact Clopper-Pearson binomial interval.

#### 5. False-Safe Rate at Horizon 10 ($\text{FSR}_{10}$):
* **Mathematical Formula:**  
  $$\text{FSR}_{10} = \frac{\sum_{i=1}^N \mathbb{I}(y_i \le 10 \;\land\; \hat{y}_i > 10)}{\sum_{i=1}^N \mathbb{I}(y_i \le 10)}$$
* **Numerator:** Ground-truth red-zone engines ($y_i \le 10$) predicted as safe for operation ($\hat{y}_i > 10$).
* **Denominator:** Exactly $N_{10} = 7\text{ engines}$ (Stage 1 terminal cohort).
* **Unit of Analysis:** Physical engine unit.
* **Direction of Risk:** Severe airworthiness hazard; failure to ground an engine within 10 cycles of functional failure.
* **Uncertainty Method:** Exact Clopper-Pearson binomial interval.

#### 6. False-Safe Rate at Horizon 30 ($\text{FSR}_{30}$):
* **Mathematical Formula:**  
  $$\text{FSR}_{30} = \frac{\sum_{i=1}^N \mathbb{I}(y_i \le 30 \;\land\; \hat{y}_i > 30)}{\sum_{i=1}^N \mathbb{I}(y_i \le 30)}$$
* **Numerator:** Terminal engines requiring depot turnaround ($y_i \le 30$) predicted as safe ($\hat{y}_i > 30$).
* **Denominator:** Exactly $N_{30} = 25\text{ engines}$ (Stages 1 and 2 terminal cohort).
* **Unit of Analysis:** Physical engine unit.
* **Direction of Risk:** Operational scheduling hazard; failure to trigger maintenance planning window.
* **Uncertainty Method:** Exact Clopper-Pearson binomial interval.

#### 7. Conformal Lower Bound Safety Metric ($\text{UBBF}_{0.95}$) & Raw Residual Exceedance:
* **Mathematical Formulation (Dual Reporting):**  
  * **Clipped Operational Breach Rate:**  
    $$\text{UBBF}_{0.95} = \frac{\sum_{i=1}^N \mathbb{I}(y_i < \hat{L}_{i,0.05} \;\land\; y_i \le 30)}{\sum_{i=1}^N \mathbb{I}(y_i \le 30)} \quad \text{where } \hat{L}_{i,0.05} = \max(0, \hat{y}_i - 20.0386)$$
  * **Unclipped Analytical Residual Exceedance Rate:**  
    $$\text{RER}_{20.04} = \frac{\sum_{i=1}^N \mathbb{I}((\hat{y}_i - y_i) > 20.0386 \;\land\; y_i \le 30)}{\sum_{i=1}^N \mathbb{I}(y_i \le 30)}$$
* **Numerator:** (1) Engines where $y_i < \hat{L}_{i,0.05}$; (2) Engines where positive prediction error exceeds the conformal quantile $q_{0.95} = 20.0386\text{ cycles}$.
* **Denominator:** Exactly $N_{30} = 25\text{ engines}$.
* **Unit of Analysis:** Physical engine unit.
* **Direction of Risk:** Unconservative lower bound failure near end-of-life.
* **Uncertainty Method:** Primary: Exact one-sided 95% Clopper–Pearson upper bound ($U \approx 11.29\%$ at $k=0$ per Decision B3). Secondary: Exact two-sided 95% Clopper–Pearson interval ($[0.00\%, 13.72\%]$).

#### 8. Relative Asymmetric Inflation Ratio ($\text{RAIR}_{2,\kappa}$) as a Descriptive Metric:
* **Mathematical Formulation:**  
  $$\text{RAIR}_{p, \kappa} = \frac{\bar{L}_{\text{asym}}(p, \kappa)}{\bar{L}_{\text{sym}}(p)} = \frac{\frac{1}{N_{\text{late}}} \sum_{i \in \mathcal{P}_{\text{late}}} \left[ \kappa \cdot (e_i^+)^p + 1.0 \cdot (e_i^-)^p \right]}{\frac{1}{N_{\text{late}}} \sum_{i \in \mathcal{P}_{\text{late}}} |e_i|^p}$$
  where $e_i^+ = \max(0, \hat{y}_i - y_i)$, $e_i^- = \max(0, y_i - \hat{y}_i)$, $p=2$, and $\kappa \in \{2.0, 5.0, 10.0\}$.
* **Zero Denominator Handling:**  
  If the symmetric loss denominator is zero ($\bar{L}_{\text{sym}}(p) = 0$), $\text{RAIR}_{p,\kappa}$ is formally defined as **$\text{NA}$** (Not Applicable).
* **Governance Status:** **Descriptive Sensitivity Metric Only.** $\text{RAIR}$ is **not** an acceptance or safety gate.
* **Unit of Analysis:** Dimensionless ratio of cohort mean losses.
* **Interpretation & Reporting Requirement:**  
  RAIR reflects directional loss composition. Absolute asymmetric loss values ($\bar{L}_{\text{asym}}$) must always be reported alongside MAE and RMSE.

---

## 6. Sequential Metric Estimands: Cycle-Weighted vs. Engine-Weighted Formulations

In sequential trajectory evaluation ($N_{\text{total}} = 13,096\text{ flight cycles}$ across $N = 100\text{ engines}$), trajectory lengths vary from $T_{\min} = 31$ to $T_{\max} = 303\text{ cycles}$ (mean $\bar{T} = 130.96$). To prevent aggregation ambiguity, both estimands are explicitly formulated:

### 6.1 Estimand A: Cycle-Weighted Estimand
$$\hat{\theta}_{\text{cycle}} = \frac{\sum_{i=1}^N \sum_{t=1}^{T_i} \mathbb{I}(e_{i,t} \in \mathcal{E})}{\sum_{i=1}^N T_i}$$
* **Weighting Mechanism:** Every individual flight cycle carries equal weight ($1/13,096$).
* **Operational Meaning:** Represents the total flight-hour operational risk across all airborne hours flown by the fleet.
* **Inherent Skew:** Engines with long operating trajectories contribute substantially more weight than engines that fail early.

### 6.2 Estimand B: Engine-Weighted Estimand
$$\hat{\theta}_{\text{engine}} = \frac{1}{N} \sum_{i=1}^N \left( \frac{1}{T_i} \sum_{t=1}^{T_i} \mathbb{I}(e_{i,t} \in \mathcal{E}) \right)$$
* **Weighting Mechanism:** Every physical engine carries equal weight ($1/100$), regardless of trajectory length.
* **Operational Meaning:** Evaluates the expected per-engine error profile, treating each power plant as an independent operational asset.
* **Robustness:** Prevents long-running healthy engines from masking poor tracking performance on shorter, faster-degrading engines.

### 6.3 Primary Estimand Designation & Uncertainty Methodology
* **Primary Estimand Designation:**  
  The **Engine-Weighted Estimand ($\hat{\theta}_{\text{engine}}$)** is designated as the **Primary Estimand** for sequential risk analysis because maintenance management and fleet airworthiness decisions govern discrete engine units.
* **Mandatory Dual Reporting:**  
  All sequential tables must report both Cycle-Weighted and Engine-Weighted estimates.
* **Clustered Uncertainty Methodology:**  
  Treating 13,096 cycles as independent observations is strictly prohibited due to severe temporal autocorrelation within trajectories. All sequential confidence intervals must be computed via **Engine-Clustered Bootstrapping** ($B=2,000\text{ resamples}$), resampling entire engine trajectories with replacement.

---

## 7. FSR and Conformal Lower-Bound Safety Disambiguation

To prevent misinterpretation of safety metrics during evaluation, the following statistical principles are established:

### 7.1 Sample Zero-Breach Observations vs. True Event Rate Confidence Bounds
* Observing zero breaches ($\text{FSR}_{10} = 0/7$ or $\text{UBBF}_{0.95} = 0/25$) in a sample confirms empirical compliance for that specific finite cohort.
* **Zero Sample Breaches Does NOT Prove Zero Real-World Risk:**  
  Under exact Clopper-Pearson binomial statistics, zero observed failures on $N=25$ engines leaves the one-sided 95% upper confidence bound at **$11.29\%$** ($U = 1 - (0.05)^{1/25}$), and the two-sided 95% confidence interval at $[0.00\%, 13.72\%]$. On $N=7$ engines, the one-sided 95% upper confidence bound is **$34.82\%$**, and the two-sided upper limit is $40.96\%$. The protocol prohibits claiming that empirical zero-breach observations demonstrate "zero operational risk" or "absolute airworthiness containment".

### 7.2 Marginal Conformal Guarantees vs. Conditional Subgroup Performance
* The conformal calibrator ([`phase8_2_conformal_calibrator.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib)) guarantees marginal coverage:
  $$\mathbb{P}(y \in [\hat{L}_{0.05}, \hat{U}_{0.05}]) \ge 95\% \quad \text{marginally over the entire joint distribution } (X, y)$$
* Standard conformal prediction guarantees hold marginally, **not conditionally** across arbitrary post-hoc subgroups (such as $y \le 30\text{ cycles}$).
* **Conditional Exceedance Principle:**  
  If the empirical residual exceedance rate in late life ($y \le 30$) exceeds $5.0\%$, this constitutes a valuable empirical diagnostic of conditional late-life degradation, but it does **not** prove that the calibrator's marginal mathematical guarantee has failed.
* **Calibrator Immutability:**  
  The conformal calibrator remains strictly frozen and immutable; no recalibration or threshold retuning may be performed.

---

## 8. Formal Protocol Specification for `CRIT-8.6.3` (Top-3 NASA Penalty Forensics)

The Phase 8.0 preregistration locked criterion `CRIT-8.6.3` as:
> *"Complete forensic multi-sensor trajectory analysis documented for the top-3 worst NASA penalty contributor engines."*

To ensure full reproducibility, the protocol specifies each component of this audit:

### 8.1 Authoritative NASA Scoring Function
The scoring function is defined per [`reports/phase8/phase8_0_statistical_metrics_specification.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_statistical_metrics_specification.md) Section 2.7:
$$S = \sum_{i=1}^N h(d_i), \quad d_i = \hat{y}_i - y_i$$
$$h(d_i) = \begin{cases} 
e^{-d_i / 13} - 1, & d_i < 0 \quad (\text{Underestimation / Conservative Early Call}) \\ 
e^{d_i / 10} - 1, & d_i \ge 0 \quad (\text{Overestimation / Unconservative Late Call}) 
\end{cases}$$

### 8.2 Ranking Population
The evaluation population is the 100 test engines of NASA C-MAPSS FD001 ($i \in \{1, \dots, 100\}$).

### 8.3 Terminal Snapshot vs. Sequential Trajectory Ranking (Unresolved in Phase 8.0)
* **Preregistration Gap:** Phase 8.0 did not specify whether the "top-3 worst NASA penalty contributor engines" are identified via:
  * **Option A (Terminal Snapshot Ranking):** Single penalty evaluated at the final test cycle: $s_{i,\text{last}} = h(\hat{y}_{i,T_i} - y_{i,T_i})$.
  * **Option B (Cumulative Sequential Ranking):** Total sum of penalties across all flight cycles: $S_{i,\text{cum}} = \sum_{t=1}^{T_i} h(\hat{y}_{i,t} - y_{i,t})$.
  * **Option C (Mean Sequential Ranking):** Mean trajectory penalty: $\bar{s}_{i,\text{seq}} = \frac{1}{T_i} \sum_{t=1}^{T_i} h(\hat{y}_{i,t} - y_{i,t})$.
* **Governance Status:** Formally marked as **UNRESOLVED IN PHASE 8.0**. Submitted to the Project Owner under Decision B9. (Option A is recommended as the primary benchmark because Phase 8.0 acceptance criteria evaluate terminal test snapshots, with Option B reported as secondary).

### 8.4 Deterministic Tie-Breaking Protocol (Unresolved in Phase 8.0)
If two or more engines exhibit identical NASA penalty scores $h(d_i)$, ties shall be broken deterministically in the following strict hierarchy:
1. Higher absolute prediction error ($|d_i|$).
2. Lower true RUL ($y_i$, prioritizing engines closer to failure).
3. Lower Engine Unit ID (ascending numerical order).

### 8.5 Cycle-by-Cycle Forensic Evidence Requirements
For each of the identified top-3 worst contributor engines, the forensic analysis must provide:
1. **Full Trajectory Prediction Trace:** Complete cycle-by-cycle plot of predicted RUL $\hat{y}_t$, true piecewise linear RUL $y_t$, and 95% conformal bounds $[\hat{L}_{t,0.05}, \hat{U}_{t,0.05}]$.
2. **Sensor Degradation Profiles:** Cycle-by-cycle traces for the 7 active CMAPSS sensors (`T24`, `T50`, `P30`, `Nf`, `Ps30`, `phi`, `BPR`) compared against healthy baseline operational bands.
3. **Volatility & Error Decomposition:** Identification of inter-cycle prediction jumps ($>15\text{ cycles}$), sensor noise spikes, and late-life divergence points.
4. **Root-Cause Classification:** Engineering determination of whether the penalty was driven by sensor drift, non-monotonic degradation, unmodelled transition dynamics, or early-life flat-line saturation.

### 8.6 Required Reporting Outputs
* Detailed forensic markdown dossier in `reports/phase8/phase8_6/`.
* High-resolution trajectory and sensor trace artifact plots.
* Standardized forensic evidence summary table.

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
│ B4 │ Severe Overest. Tolerance   │ Primary benchmark: τ = 15 cycles.     │ [ ] APPROVED AS SUBMITTED   │
│    │ Sensitivity Grid            │ Sensitivity reporting: τ in {30, 50}. │ [ ] MODIFICATION REQUESTED  │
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

The following items are formally logged for research tracking and future exploration:

1. **Question C1: Operational Mitigation of Conformal Zero-Clipping:**  
   Investigate whether flight-line dispatch rules should introduce a safety buffer offset (e.g., flight clearance granted only when $\hat{L}_{0.05} > 5\text{ cycles}$) to prevent the zero-clipping artifact from masking risk near failure.
2. **Question C2: Phase-Lag Hazard from Temporal Smoothing:**  
   Phase 8.5 demonstrated that early-life raw predictions require filtering. Research must determine whether smoothing filters introduce phase lag that increases late-life overestimation errors.
3. **Prospective Phase 9 External Transfer Evaluation Strategy (C-MAPSS FD003):**  
   * **Context:** Because FD001 test labels have been unblinded, true confirmatory generalization cannot be demonstrated on FD001.
   * **Proposed Transfer Study:** Evaluate the frozen Phase 7 champion on C-MAPSS FD003 (which shares operational sea-level conditions with FD001 but introduces an additional failure mode) as an external out-of-distribution benchmark.
   * **Strict Governance Safeguard:** Phase 9 transfer testing is a prospective proposal only. It is subject to a separate experimental protocol, an independent data-isolation audit, and explicit Project Owner authorization. **Phase 9 has NOT started, and no Phase 9 activity may occur during Phase 8.6.**

---

## 11. Formal Project Owner Sign-Off Block

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        PHASE 8.6 PROTOCOL APPROVAL GATING (v6)                         │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Project Owner Authority:       Project Owner (Approvals Conveyed 2026-11-17)           │
│ Role / Title:                  Project Owner / Principal Research Authority            │
│ Date of Decision:              November 17, 2026 (Decisions B1, B2 & B3 Approved)      │
│ Authentication Mode:           Explicit approval communicated via conversation session │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ DECISION STATUS ON PHASE 8.6 PROTOCOL v6:                                              │
│ [X] DECISION B1 APPROVED (Strict <= 1 engine / DOR_15 <= 6.0000% via DEC-8.6-B1-v1)   │
│ [X] DECISION B2 APPROVED (H3 Primary Retro. Diag. N=33, H2 Secondary N=25             │
│                           via DEC-8.6-B2-v1)                                           │
│ [X] DECISION B3 APPROVED (H2 Secondary Retro. Near-Failure N=25; 1-Sided 95% CP 11.29% │
│                           via DEC-8.6-B3-v1 & ADD-8.6-CI-H2-001)                       │
│ [ ] DECISIONS B4-B8 PENDING OWNER REVIEW                                               │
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
