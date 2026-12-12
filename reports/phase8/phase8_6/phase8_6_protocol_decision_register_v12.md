# VANGUARD Phase 8.6 — Project Owner Decision Register & Methodological Gating (v12)
## Independent Governance Audit, Preregistration Reconciliations, and Methodological Decision Matrix

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v12.md`  
**Date:** November 18, 2026 (2026-11-18)  
**Predecessor Documents:**  
* [`phase8_6_protocol_decision_register_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v1.md) through [`v11.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v11.md) (All preserved unchanged as historical records)  
**Governing Decision Records & Addenda:**  
* Decision B1: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`)  
* Decision B2: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md) (`DEC-8.6-B2-v1`)  
* Decision B3: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) (`DEC-8.6-B3-v1`)  
* Decision B4: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md) (`DEC-8.6-B4-v1`)  
* Decision B5: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B5_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B5_v1.md) (`DEC-8.6-B5-v1`)  
* Decision B6: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B6_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B6_v1.md) (`DEC-8.6-B6-v1`)  
* Decision B7: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B7_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B7_v1.md) (`DEC-8.6-B7-v1`)  
* Decision B8: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B8_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B8_v1.md) (`DEC-8.6-B8-v1`)  
* Decision B9: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B9_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B9_v1.md) (`DEC-8.6-B9-v1`)  
* Technical Addendum 1: [`reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md) (`ADD-8.6-CI-H2-001`)  
* Technical Addendum 2: [`reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md) (`ADD-8.6-EPIST-001`)  
* Technical Correction Notice 1: [`reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md) (`CORR-8.6-EPIST-001`)  
**Lead Auditor & Methodologist:** Independent Research Methodologist, Statistical Auditor, and Governance Reviewer  
**Document Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Gate:** **IMPLEMENTATION AND EXPERIMENTAL EXECUTION REMAIN STRICTLY UNAUTHORIZED**

---

## 1. Executive Summary & Purpose of Revision v12

This document delivers Revision v12 of the **Phase 8.6 Project Owner Decision Register**, formally recording the Project Owner's explicit binding determinations on **Decisions B1 through B9**:

1. **Decision B1 Formally Retained as Approved (Option 1):** Strict percentage standard $\text{DOR}_{15}(y \le 50) \le 6.0000\%$ permits at most one (1) dangerous overestimation event ($1/33 = 3.0303\%$) on the $N=33$ late-life cohort. Exactly two events ($2/33 = 6.0606\%$) strictly fails (`DEC-8.6-B1-v1`).
2. **Decision B2 Formally Retained as Approved:** Adoption of **Horizon H3 ($y \le 50\text{ cycles}$, $N=33\text{ engines}$)** as **Primary Retrospective Diagnostic Evaluation Horizon**, and **Horizon H2 ($y \le 30\text{ cycles}$, $N=25\text{ engines}$)** as **Secondary Operational Near-Failure Horizon** (`DEC-8.6-B2-v1`).
3. **Decision B3 Formally Retained as Approved:** Adoption of **Horizon H2 ($y \le 30\text{ cycles}$, $N=25\text{ engines}$)** as **Secondary Retrospective Near-Failure Diagnostic Horizon**, and approval of the **one-sided 95% Clopper–Pearson upper confidence bound convention ($U \approx 11.29\%$)** for zero observed events ($k = 0$) (`DEC-8.6-B3-v1`, `ADD-8.6-CI-H2-001`).
4. **Decision B4 Formally Retained as Approved:** Approval of the **Severe Overestimation Tolerance Sensitivity Grid (Primary $\tau = 15\text{ cycles}$; Sensitivity $\tau \in \{30, 50\text{ cycles}\}$)** under strict inequality ($\hat{y}_i - y_i > \tau$), establishing Horizon H3 ($y \le 50$, $N=33$) as the primary diagnostic horizon and Horizon H2 ($y \le 30$, $N=25$) as secondary (`DEC-8.6-B4-v1`).
5. **Decision B5 Formally Retained as Approved:** Approval of the **Asymmetric Loss Penalty Framework**: Primary $\kappa = 5:1$, Sensitivity $\kappa \in \{2:1, 10:1\}$, Linear Asymmetric Absolute Loss $L_\kappa(e) = \kappa \cdot |e|$ for $e > 0$, $|e|$ for $e \le 0$ ($e = \hat{y} - y$), with heuristic research qualifications (`DEC-8.6-B5-v1`).
6. **Decision B6 Formally Retained as Approved:** Approval of **Sequential Trajectory Estimand Primacy**: Primary Engine-Weighted Estimand ($\hat{\theta}_{\text{engine}}$), Secondary Cycle-Weighted Estimand ($\hat{\theta}_{\text{cycle}}$), mandatory separate reporting, and engine-clustered bootstrapping. Reservation of specific bootstrap CI method and random seed to Decision B10 (`DEC-8.6-B6-v1`).
7. **Decision B7 Formally Retained as Approved (Option 1):** Epistemic study classification formally designated as **Retrospective Diagnostic / Failure-Risk Evaluation**. NASA C-MAPSS FD001 test labels were exposed during Phase 8.5; therefore, Phase 8.6 is NOT independent confirmatory validation, and the FD001 cohort is NOT an untouched benchmark. Results describe retrospective diagnostic evidence and must not be generalized into prospective flight-safety or airworthiness claims. Recorded under `DEC-8.6-B7-v1`, traceably reconciled via `ADD-8.6-EPIST-001`, and clarified via `CORR-8.6-EPIST-001`.
8. **Decision B8 Formally Retained as Approved:** False-Safe Rate ($\text{FSR}_{10}$) retained strictly as an exploratory diagnostic metric (report $k$, $N=7$, $k/N$; no pass/fail gate; not confirmatory). Relative Asymmetric Inflation Ratio ($\text{RAIR}$) retained strictly as an auxiliary descriptive sensitivity metric (unapproved gates removed; no threshold; reported as `NA` if $\text{MAE} == 0$). Zero new acceptance gates created (`DEC-8.6-B8-v1`).
9. **Decision B9 Formally Approved (Option B):** The Project Owner has formally approved **Option B — Cumulative Sequential NASA Penalty Ranking** for `CRIT-8.6.3`:
   - Primary ranking population consists of the eligible sequential engine-cycle observations ($N = 100\text{ engines}$, $n = 13,096\text{ flight cycles}$, zero exclusions).
   - For each engine $i$, cumulative benchmark penalty is $S_i^{\text{cum}} = \sum_{t \in T_i} s(e_{i,t})$, where $s(\cdot)$ is the official exponential NASA benchmark scoring function.
   - The top-3 engines with the highest cumulative NASA penalty ($S_{(1)}^{\text{cum}} \ge S_{(2)}^{\text{cum}} \ge S_{(3)}^{\text{cum}}$) are selected for mandatory cycle-by-cycle multi-sensor trajectory audit.
   - Option A (Terminal snapshot) and Option C (Mean sequential) are relegated to secondary descriptive sensitivity comparisons and cannot override the primary selection or create new gates.
   - Inherent property disclosed: cumulative aggregation naturally provides engines with longer trajectories more opportunities to accumulate penalty.
   - Selection-boundary tie-handling ambiguity disclosed: in the absence of an approved baseline tie-breaker, exact ties at rank 3/4 boundary are flagged for Owner determination.
   - Official NASA benchmark ranking remains strictly distinct from Decision B5 linear asymmetric loss. Recorded under [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B9_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B9_v1.md) (`DEC-8.6-B9-v1`).
10. **Decision B10 Formally Retained as Sole Unresolved Decision:** Decision B10 (Sequential Bootstrap CI Method & Random Seed) remains the sole remaining Category B decision pending Project Owner determination.

---

## 2. Category A: Existing Locked Phase 8.0 Decisions & Authoritative Reconciliations

The following baseline parameters and constraints are locked by the frozen Phase 8.0 Preregistration ([`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md)) and remain strictly immutable:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                              CATEGORY A: LOCKED PHASE 8.0 PREREGISTERED BASELINES                      │
├────┬─────────────────────────────┬─────────────────────────────────┬────────────────────────────────────┤
│ #  │ Decision / Parameter        │ Preregistered Specification     │ Authoritative Source Document      │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A1 │ Frozen Champion Model       │ Phase 7 Final XGBoost Pipeline  │ models/phase7/final_xgboost_pipel_ │
│    │ Pipeline & Checkpoint       │ SHA-256 Verified                │ ine.joblib                         │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A2 │ Conformal Predictor Calibr. │ Phase 8.2 Inductive Calibrator  │ models/phase8/auxiliary/phase8_2_c_│
│    │                             │ nonconformity scores, alpha=0.05│ onformal_calibrator.joblib         │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A3 │ Sealed Test Predictions     │ Phase 8.5 Sealed Test Set Pred. │ results/phase8/phase8_5_sealed_te_ │
│    │ Record (FD001 N=100)        │ y_pred, y_true, lower/upper 95% │ st_predictions.csv                 │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A4 │ Gate 8.6 Primary Threshold  │ CRIT-8.6.1: DOR_15(y <= 50)     │ reports/phase8/phase8_0_acceptan_  │
│    │                             │ <= 6.0% (Late-Life Horizon H3)  │ ce_criteria.md (Gate 8.6)          │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A5 │ Gate 8.6 Conformal Coverage │ CRIT-8.6.2: 95% Marginal Cov.   │ reports/phase8/phase8_0_acceptan_  │
│    │                             │ >= 90.0% in Horizon H3 (y <= 50)│ ce_criteria.md (Gate 8.6)          │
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

* The late-life terminal test cohort ($y_i \le 50\text{ cycles}$) contains exactly $N = 33\text{ engines}$.
* $k = 1 \implies 1 / 33 = 3.0303\% \le 6.0000\%$ (**PASSES**).
* $k = 2 \implies 2 / 33 = 6.0606\% > 6.0000\%$ (**FAILS strictly under percentage threshold**).
* **Authoritative Owner Determination (Decision B1 Approved):** Strict percentage standard $\text{DOR}_{15}(y \le 50) \le 6.0000\%$ is enforced, permitting **at most one (1) engine** ($1/33 = 3.0303\%$). Rounding $6.0606\%$ down to $6.0\%$ is strictly prohibited (`DEC-8.6-B1-v1`).

---

## 3. Epistemic Classification: Retrospective Diagnostic / Failure-Risk Evaluation (Decision B7)

Pursuant to Project Owner Decision B7 ([`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B7_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B7_v1.md)), Addendum [`reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md) (`ADD-8.6-EPIST-001`), and Correction Notice [`reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md) (`CORR-8.6-EPIST-001`):

1. **Prior Exposure of Test Data:**  
   The true test labels of NASA C-MAPSS FD001 ($N=100\text{ engines}$) were fully unblinded and evaluated during Phase 8.5 fine-grained life-stage robustness analyses (`phase8_5_post_execution_forensic_audit_v1.md`).
2. **Prohibition of "Confirmatory" Claims:**  
   In clinical trials and high-integrity machine learning governance, a study cannot be characterized as a prospective or independent "confirmatory validation" if evaluation procedures, error metrics, or subcohort thresholds are formulated after prior exposure to the test labels.
3. **Formal Epistemic Designation:**  
   Phase 8.6 is formally designated as a **Retrospective Diagnostic / Failure-Risk Evaluation**.
4. **Historical Benchmark Status of Phase 8.0 Criteria:**  
   The numerical thresholds preregistered in Phase 8.0 serve as **historical benchmark performance targets**, not independent prospective validation bounds.
5. **Standardized Terminology:**  
   All descriptions referring to "primary confirmatory horizon" or "confirmatory criteria" are formally superseded by:
   $$\textbf{Primary Retrospective Diagnostic Evaluation Horizon} \quad \text{and} \quad \textbf{Historical Benchmark Performance Targets}$$
6. **Evidential Boundaries:**  
   Results describe retrospective diagnostic evidence for the frozen Phase 7 champion and Phase 8.2 calibrator under specified FD001 conditions. They must not be generalized into claims of prospective aviation safety, operational fleet effectiveness, or independently validated deployment readiness.

---

## 4. Statistical Power & Finite-Sample Limitation Analysis

The protocol explicitly disallows subjective or unsupported labels (such as "moderate power") for small-sample terminal cohorts.

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                SMALL-SAMPLE STATISTICAL PRECISION & ATTAINABLE BOUNDS                                  │
├─────────┬─────────────┬─────────────┬────────────────┬──────────────────┬──────────────────────────────────────────────┤
│ Horizon │ Sample Size │ Granularity │ 95% Exact CI   │ 95% Upper Bound  │ Statistical Limitation Finding               │
│ & Stage │ (Engines N) │ (1 Event)   │ (at k = 0)     │ (1-Sided CP)     │                                              │
├─────────┼─────────────┼─────────────┼────────────────┼──────────────────┼──────────────────────────────────────────────┤
│ H1      │ 7 engines   │ 14.2857%    │ [0.00, 40.96%] │ 34.82%           │ SEVERELY UNDERPOWERED. A single error yields │
│ (0-10 c)│ (Stage 1)   │ per unit    │ [Two-Sided CI] │ (1-Sided Bound)  │ 14.3%. Zero events leaves [0.0%, 41.0%] CI.  │
├─────────┼─────────────┼─────────────┼────────────────┼──────────────────┼──────────────────────────────────────────────┤
│ H2      │ 25 engines  │ 4.0000%     │ [0.00, 13.72%] │ 11.29%           │ LOW POWER. Approved under Decision B3 as     │
│ (0-30 c)│ (Stages 1-2)│ per unit    │ [Two-Sided CI] │ (Approved B3)    │ Secondary Retrospective Near-Failure Horizon.│
├─────────┼─────────────┼─────────────┼────────────────┼──────────────────┼──────────────────────────────────────────────┤
│ H3      │ 33 engines  │ 3.0303%     │ [0.00, 10.58%] │ 8.69%            │ PRIMARY RETROSPECTIVE DIAGNOSTIC HORIZON.    │
│ (0-50 c)│ (Stages 1-3)│ per unit    │ [Two-Sided CI] │ (1-Sided Bound)  │ At k=0, 1-sided (8.69%) and 2-sided (10.58%) │
│         │             │             │                │                  │ exceed 6.0%. At k=1, 2-sided CI [0.08, 15.79]│
└─────────┴─────────────┴─────────────┴────────────────┴──────────────────┴──────────────────────────────────────────────┘
```

---

## 5. Complete Mathematical Metric Specifications & Loss Functions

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
│    │ (Explorat.)│ ─────────────────────────── │ Unit: Physical Engine Unit     │ Missed Grounding      │
│    │            │           N_10              │ (Exploratory diagnostic only)  │ (NO pass/fail gate)   │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 6  │ FSR_30     │ ∑ 𝕀(y_i <= 30 ∧ ŷ_i > 30)   │ N_30 = ∑ 𝕀(y_i <= 30) = 25     │ Higher = Missed Depot │
│    │            │ ─────────────────────────── │ Unit: Physical Engine Unit     │ Turnaround Window     │
│    │            │           N_30              │                                │                       │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 7  │ UBBF_0.95  │ ∑ 𝕀(y_i < L̂_i,0.05 ∧ y_i<=30)│ N_30 = ∑ 𝕀(y_i <= 30) = 25     │ Higher = Conformal    │
│    │ & Raw Margin ─────────────────────────── │ Unit: Physical Engine Unit     │ Bound Failure         │
│    │            │           N_30              │                                │                       │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 8  │ L̄_κ(H) &   │ L_κ(e) = κ|e| if e>0; |e|   │ Cohort denominator |H|.        │ Asymmetric Loss &     │
│    │ RAIR_1,κ   │ RAIR = L̄_κ / MAE            │ Descriptive Sensitivity Metric │ Directional Bias      │
│    │ (Descript.)│ Defined as NA if MAE == 0   │ Primary κ=5:1; Sens: 2:1, 10:1 │ (NO pass/fail gate)   │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 9  │ S_i^cum    │ ∑ s(e_i,t) for t in T_i     │ N = 100 engines. Cumulative    │ Higher = Extreme NASA │
│    │ (CRIT-8.6.3│ s(e): Official NASA scoring │ over eligible sequential cycles│ Penalty Contributor   │
│    │ Option B)  │ e/10 for e>=0; -e/13 for e<0│ Top-3 engines audited cycle/cyc│ (Forensic Audit Gate) │
└────┴────────────┴─────────────────────────────┴────────────────────────────────┴───────────────────────┘
```

### 5.1 Exploratory Diagnostic Disposition of False-Safe Rate ($\text{FSR}_{10}$)
Pursuant to Project Owner Decision B8 (`DEC-8.6-B8-v1`):
1. **Exploratory Diagnostic Metric Only:** $\text{FSR}_{10}$ is classified strictly as an exploratory diagnostic metric. It is not an acceptance gate and possesses no pass/fail threshold. Draft proposals establishing `CRIT-8.6.4 (FSR_10 = 0.0%)` are formally rejected and superseded.
2. **Mandatory Dual Reporting:** Reports must explicitly state observed count $k$, applicable denominator ($N = 7$ for Stage 1 terminal test snapshots; $n = 17$ for sequential cycles if evaluated), observed proportion $k / N$, and exact Clopper–Pearson confidence intervals.
3. **Confirmatory Descriptor Prohibited:** $\text{FSR}_{10}$ shall not be described as an approved confirmatory gate or deployment requirement.

### 5.2 Descriptive Sensitivity Disposition of Relative Asymmetric Inflation Ratio ($\text{RAIR}$)
Pursuant to Project Owner Decision B8 (`DEC-8.6-B8-v1`):
1. **Descriptive Sensitivity Metric Only:** $\text{RAIR}$ measures the relative multiplier on loss imposed by directional overestimation bias compared to symmetric baseline loss ($\kappa = 1.0$). Draft proposals establishing `CRIT-8.6.5 (RAIR <= 3.50)` are formally rejected and removed. No pass/fail threshold shall be created.
2. **Mathematical Definition & Edge-Case Zero Handling:**
   $$\text{RAIR}_{p,\kappa}(\mathcal{P}) = \begin{cases} \frac{\overline{L}_{p,\kappa}(\mathcal{P})}{\overline{L}_{p,1.0}(\mathcal{P})}, & \text{if } \overline{L}_{p,1.0}(\mathcal{P}) > 0 \\ \text{NA}, & \text{if } \overline{L}_{p,1.0}(\mathcal{P}) = 0 \end{cases}$$
3. **Subordination to Absolute Loss:** $\text{RAIR}$ must not override or replace the primary asymmetric loss results $\overline{L}_\kappa(H)$ established under Decision B5.

### 5.3 Confirmation of Zero New Acceptance Gates
Under Project Owner Decisions B8 and B9, **zero new acceptance gates** are introduced. All formal gating remains strictly confined to preregistered Phase 8.0 criteria as reconciled by Decisions B1 through B7 and forensic audit criteria under Decision B9.

### 5.4 Standardization of `CRIT-8.6.3` Cumulative Sequential NASA Penalty Ranking (Decision B9)
Pursuant to Project Owner Decision B9 (`DEC-8.6-B9-v1`):
1. **Primary Ranking Standard:** Option B — Cumulative Sequential NASA Penalty Ranking ($S_i^{\text{cum}} = \sum_{t \in T_i} s(e_{i,t})$) is the sole primary ranking standard.
2. **Eligible Sequential Observation Population:** Evaluates all $n = 13,096$ flight cycles across all $N = 100$ engines in the FD001 test split (`test_FD001.txt`). There are zero observation-level exclusions.
3. **Preservation of Official NASA Function:** Employs the official exponential NASA benchmark scoring function $s(e)$ ($\exp(e/10)-1$ for $e \ge 0$; $\exp(-e/13)-1$ for $e < 0$), strictly distinct from Decision B5 linear asymmetric loss.
4. **Trajectory Length Property Disclosure:** Discloses that cumulative summation naturally provides engines with longer test trajectories more opportunities to accumulate penalty.
5. **Selection-Boundary Tie Handling Ambiguity:** Because the baseline protocol specifies no tie-breaker, if an exact tie occurs at the selection boundary ($S_{(3)}^{\text{cum}} == S_{(4)}^{\text{cum}}$), the tied engines must be flagged for explicit Project Owner determination rather than resolved via unapproved ad-hoc rules.

---

## 6. Sequential Metric Estimands: Cycle-Weighted vs. Engine-Weighted Formulations (Decision B6)

In sequential trajectory evaluation ($N_{\text{total}} = 13,096\text{ flight cycles}$ across $N = 100\text{ engines}$), both estimands are explicitly formulated pursuant to Project Owner Decision B6:

### 6.1 Estimand A: Primary Engine-Weighted Estimand ($\hat{\theta}_{\text{engine}}$)
$$\hat{\theta}_{\text{engine}} = \frac{1}{N} \sum_{i=1}^N \left( \frac{1}{T_i} \sum_{t=1}^{T_i} m(e_{i,t}) \right)$$
* Equal $1/N$ weight to every physical engine asset, preventing long trajectories from dominating fleet summaries.

### 6.2 Estimand B: Secondary Cycle-Weighted Estimand ($\hat{\theta}_{\text{cycle}}$)
$$\hat{\theta}_{\text{cycle}} = \frac{1}{N_{\text{total}}} \sum_{i=1}^N \sum_{t=1}^{T_i} m(e_{i,t})$$
* Pooled observation weighting, reflecting cumulative airborne flight-hour exposure.

### 6.3 Mandatory Reporting & Clustered Bootstrapping
* Mandatory separate reporting in dedicated columns; no conflation or substitution.
* Engine-clustered bootstrapping at the Engine ID level; cycles not independent.
* Specific bootstrap CI method and random seed reserved under Decision B10 (UNRESOLVED).

---

## 7. Category B: Methodological Decisions Status Register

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
│ B5 │ Asymmetric Loss Benchmark   │ Primary benchmark: κ = 5:1 (linear).  │ [X] OPTION 1 APPROVED       │
│    │ & Loss Function Definition  │ Sensitivity: 2:1 and 10:1. Linear loss│     (Primary κ=5:1, Sens:   │
│    │                             │ L_κ(e); Heuristic research weights.   │      2:1, 10:1; Linear L_κ) │
│    │                             │ Record: DEC-8.6-B5-v1 (2026-11-17)    │     Record: DEC-8.6-B5-v1   │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B6 │ Sequential Estimand Primacy │ Primary: Engine-Weighted. Secondary:  │ [X] OPTION 1 APPROVED       │
│    │ & Clustered Uncertainty     │ Cycle-Weighted. Mandatory separate    │     (Primary Engine-Wt,     │
│    │                             │ reporting. Engine-clustered bootstrap.│      Secondary Cycle-Wt;    │
│    │                             │ Record: DEC-8.6-B6-v1 (2026-11-17)    │      Clustered Boot; B10 Res│
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B7 │ Epistemic Classification    │ Classify Phase 8.6 as Retrospective   │ [X] OPTION 1 APPROVED       │
│    │ & Scope Boundaries          │ Diagnostic / Failure-Risk Evaluation. │     (Retrospective Diag.;   │
│    │                             │ (Label exposure in 8.5; Non-confirmatory│    ADD-8.6-EPIST-001)       │
│    │                             │ Record: DEC-8.6-B7-v1 (2026-11-17)    │     Record: DEC-8.6-B7-v1   │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B8 │ Exploratory Diagnostic Gates│ Adopt FSR_10 as exploratory diagnostic│ [X] OWNER APPROVED          │
│    │ & RAIR Disposition          │ metric only (no pass/fail gate); adopt│     (FSR_10 Exploratory;    │
│    │                             │ RAIR as descriptive sensitivity metric│      RAIR Descriptive;      │
│    │                             │ only (report NA if MAE=0); no gates.  │      Zero New Gates)        │
│    │                             │ Record: DEC-8.6-B8-v1 (2026-11-17)    │     Record: DEC-8.6-B8-v1   │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B9 │ CRIT-8.6.3 NASA Penalty     │ Adopt Option B: Cumulative sequential │ [X] OPTION B APPROVED       │
│    │ Ranking Standard            │ ranking (S_i^cum = ∑ s(e_i,t)) across │     (Cumulative Sequential  │
│    │                             │ eligible observations; top-3 audited. │      NASA Penalty Ranking;  │
│    │                             │ Record: DEC-8.6-B9-v1 (2026-11-17)    │      Record: DEC-8.6-B9-v1) │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B10│ Sequential Bootstrap CI     │ Adopt Empirical Percentile Bootstrap  │ [ ] UNRESOLVED              │
│    │ Method & Random Seed        │ with fixed pseudorandom Seed 42.      │     Pending Owner Decision  │
│    │                             │ Evaluate BCa bootstrap as sensitivity.│     (Option 1 Recommended)  │
└────┴─────────────────────────────┴───────────────────────────────────────┴─────────────────────────────┘
```

---

## 8. Category C: Unresolved Research Questions & Future Phase 9 Transfer Strategy

1. **Question C1: Operational Mitigation of Conformal Zero-Clipping:** Dispatch safety buffer offsets ($\hat{L}_{0.05} > 5$).
2. **Question C2: Phase-Lag Hazard from Temporal Smoothing:** Late-life overestimation risk from filtering.
3. **Question C3: Selection-Boundary Tie Handling:** Explicit protocol determination for resolving exact score ties at the rank 3/4 boundary under `CRIT-8.6.3` if encountered during future evaluation.
4. **Prospective Phase 9 External Transfer Evaluation Strategy (C-MAPSS FD003):** External transfer evaluation on FD003 subject to independent protocol and authorization. **Phase 9 has NOT started, and no Phase 9 activity may occur during Phase 8.6.**

---

## 9. Formal Project Owner Sign-Off Block

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        PHASE 8.6 PROTOCOL APPROVAL GATING (v12)                        │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Project Owner Authority:       Project Owner (Approvals Conveyed 2026-11-17)           │
│ Role / Title:                  Project Owner / Principal Research Authority            │
│ Date of Decision:              November 18, 2026 (Decisions B1 through B9 Approved)    │
│ Authentication Mode:           Explicit approval communicated via conversation session │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ DECISION STATUS ON PHASE 8.6 PROTOCOL v12:                                             │
│ [X] DECISION B1 APPROVED (Strict <= 1 engine / DOR_15 <= 6.0000% via DEC-8.6-B1-v1)   │
│ [X] DECISION B2 APPROVED (H3 Primary Retro. Diag. N=33, H2 Secondary N=25             │
│                           via DEC-8.6-B2-v1)                                           │
│ [X] DECISION B3 APPROVED (H2 Secondary Retro. Near-Failure N=25; 1-Sided 95% CP 11.29% │
│                           via DEC-8.6-B3-v1 & ADD-8.6-CI-H2-001)                       │
│ [X] DECISION B4 APPROVED (Primary tau=15, Sens: 30, 50; Strict > tau; H3 Primary,      │
│                           H2 Secondary via DEC-8.6-B4-v1)                              │
│ [X] DECISION B5 APPROVED (Primary kappa=5:1, Sens: 2:1, 10:1; Linear Loss L_kappa;     │
│                           Heuristic Weights via DEC-8.6-B5-v1)                         │
│ [X] DECISION B6 APPROVED (Primary Engine-Weighted, Secondary Cycle-Weighted;           │
│                           Engine-Clustered Boot.; B10 Reserved via DEC-8.6-B6-v1)      │
│ [X] DECISION B7 APPROVED (Retrospective Diagnostic / Failure-Risk Evaluation;          │
│                           ADD-8.6-EPIST-001 & CORR-8.6-EPIST-001 via DEC-8.6-B7-v1)    │
│ [X] DECISION B8 APPROVED (FSR_10 Exploratory Only; RAIR Descriptive Only;              │
│                           Zero New Acceptance Gates via DEC-8.6-B8-v1)                 │
│ [X] DECISION B9 APPROVED (Option B: Cumulative Sequential NASA Penalty Ranking;        │
│                           CRIT-8.6.3 Top-3 Outlier Audit via DEC-8.6-B9-v1)            │
│ [ ] DECISION B10 UNRESOLVED / PENDING OWNER DETERMINATION                              │
│                                                                                        │
│ OVERALL PROTOCOL GATING DECISION:                                                      │
│ [ ] APPROVED AS SUBMITTED (Authorize Phase 8.6 implementation and execution)           │
│ [ ] APPROVED WITH MODIFICATIONS (Implement specified adjustments before execution)    │
│ [ ] REJECTED / REVISE PROTOCOL (Require further methodological adjustments)            │
│ [X] PROTOCOL DESIGN UNDER REVIEW (Decision B10 pending)                                │
│                                                                                        │
│ EXECUTION AUTHORIZATION:                                                               │
│ [ ] IMPLEMENTATION & EXPERIMENTAL EXECUTION AUTHORIZED                                 │
│ [X] NOT AUTHORIZED (Planning and protocol definition phase only)                       │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

**Final Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
*Implementation and experimental execution remain strictly unauthorized until the Project Owner signs this register.*
