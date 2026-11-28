# VANGUARD Phase 8.6 — Consolidated Protocol Review & Governance Audit (v1)
## Comprehensive Methodological Inspection, Epistemic Verification, and Protocol Readiness Assessment

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_consolidated_protocol_review_v1.md`  
**Date:** November 28, 2026 (2026-11-28)  
**Lead Auditor & Methodologist:** Senior Machine Learning Research Auditor, Statistical Methodologist, and Protocol Governance Engineer  
**Audit Standard:** Formal Preregistration Gating, Methodological Integrity, Epistemic Rigor, and Reproducibility Auditing  
**Document Status:** **AUDIT COMPLETE — PROTOCOL READY WITH QUALIFICATIONS**  
**Execution Authorization Gate:** **STRICTLY NOT AUTHORIZED (EXECUTION EMBARGO ACTIVE)**

---

## 1. Executive Summary

This report presents the consolidated independent research governance and statistical methodology audit of the **VANGUARD Phase 8.6 Protocol (Failure Risk Analysis & Asymmetric Loss)**. Following the formalization and refinement of Project Owner Decision B10 (Sequential Bootstrap Confidence Interval Method & Random Seed) under [`DEC-8.6-B10-v2`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B10_v2.md) and [`REC-8.6-B10-001`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_b10_refinement_record_v1.md), all ten (10) Category B methodological decisions (B1 through B10) stand formally **OWNER APPROVED**.

This audit evaluated the compiled protocol across five foundational pillars:
1. **Project Owner Decision Consistency:** Verification of internal coherence across Decisions B1–B10 and reconciliation against early baseline drafts.
2. **Statistical Methodology Integrity:** Detailed verification of twelve (12) core mathematical, probabilistic, and ranking specifications.
3. **Epistemic Validity & Study Classification:** Rigorous verification that Phase 8.6 is designated as a Retrospective Diagnostic / Failure-Risk Evaluation, that label unblinding during Phase 8.5 is fully disclosed, and that prospective airworthiness or safety claims are strictly prohibited.
4. **Data and Artifact Governance:** Population auditing ($N=100$ engines, $n=13,096$ sequential cycles) and 100% cryptographic SHA-256 match across all seven (7) protected artifacts.
5. **Execution Authorization Boundary:** Strict enforcement of the execution embargo (`src/vanguard/phase8/phase8_6_failure_risk.py` does not exist; zero model inference, zero scoring, zero bootstrap resampling performed).

**Audit Verdict:** **`READY_WITH_QUALIFICATIONS`**  
The Phase 8.6 protocol is fully articulated, mathematically sound, epistemically aligned, and ready for transition to implementation code authoring upon explicit Project Owner authorization. **A readiness verdict does NOT constitute execution authorization.** Experimental execution remains strictly embargoed until formal execution sign-off is granted by the Project Owner.

---

## 2. Scope and Files Inspected

The audit encompassed a comprehensive inspection of all Phase 8.6 governance artifacts, baseline preregistration documents, predecessor decision records, and underlying data/model checkpoints:

### 2.1 Authoritative Phase 8.6 Protocol & Decision Registers
* Master Decision Register v15: [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v15.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v15.md) (Latest governing register)
* Master Decision Register v14: [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v14.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v14.md) (Superseded, preserved)
* Remaining Owner Decisions Tracker v13: [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v13.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v13.md) (Latest governing tracker)
* Remaining Owner Decisions Tracker v12: [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v12.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v12.md) (Superseded, preserved)

### 2.2 Formal Project Owner Decision Records (Category B)
* Decision B1: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B1_v1.md) (`DEC-8.6-B1-v1`)
* Decision B2: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B2_v1.md) (`DEC-8.6-B2-v1`)
* Decision B3: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md) (`DEC-8.6-B3-v1`)
* Decision B4: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B4_v1.md) (`DEC-8.6-B4-v1`)
* Decision B5: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B5_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B5_v1.md) (`DEC-8.6-B5-v1`)
* Decision B6: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B6_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B6_v1.md) (`DEC-8.6-B6-v1`)
* Decision B7: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B7_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B7_v1.md) (`DEC-8.6-B7-v1`)
* Decision B8: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B8_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B8_v1.md) (`DEC-8.6-B8-v1`)
* Decision B9: [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B9_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B9_v2.md) (`DEC-8.6-B9-v2`, superseding `DEC-8.6-B9-v1`)
* Decision B10 (v2): [`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B10_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B10_v2.md) (`DEC-8.6-B10-v2`, superseding `DEC-8.6-B10-v1`)

### 2.3 Refinements, Addenda, Corrections, & Verification Records
* B10 Refinement Record: [`reports/phase8/phase8_6/phase8_6_b10_refinement_record_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_b10_refinement_record_v1.md) (`REC-8.6-B10-001`)
* B10 Verification Report: [`reports/phase8/phase8_6/phase8_6_owner_decision_B10_verification.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_owner_decision_B10_verification.md)
* B9 Reconciliation Record: [`reports/phase8/phase8_6/phase8_6_b9_reconciliation_record_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_b9_reconciliation_record_v1.md) (`REC-8.6-B9-001`)
* B8 Verification Report: [`reports/phase8/phase8_6/phase8_6_owner_decision_B8_verification.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_owner_decision_B8_verification.md)
* H2 CI Addendum: [`reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_h2_confidence_interval_convention_addendum.md) (`ADD-8.6-CI-H2-001`)
* Epistemic Addendum: [`reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_classification_addendum.md) (`ADD-8.6-EPIST-001`)
* Epistemic Correction Notice: [`reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md) (`CORR-8.6-EPIST-001`)

### 2.4 Baseline Preregistration & Historical Documents
* Locked Phase 8.0 Criteria: [`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md)
* Phase 8.6 Baseline Acceptance Criteria Draft: [`reports/phase8/phase8_6/phase8_6_acceptance_criteria_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_acceptance_criteria_v1.md)
* Phase 8.6 Baseline Research Protocol Draft: [`reports/phase8/phase8_6/phase8_6_research_protocol_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_research_protocol_v1.md)
* Phase 8.6 Baseline Metric Definitions: [`reports/phase8/phase8_6/phase8_6_metric_definitions_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_metric_definitions_v1.md)
* Phase 8.6 Data Governance & Isolation: [`reports/phase8/phase8_6/phase8_6_data_governance_and_isolation_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_data_governance_and_isolation_v1.md)
* Phase 8.5 Sealed Test Predictions: [`results/phase8/phase8_5_sealed_test_predictions.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_sealed_test_predictions.csv)
* Phase 8.5 Diagnostic Report: [`reports/phase8/phase8_5_diagnostic_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_diagnostic_report.md)

---

## 3. B10 Documentation Refinements Performed

In response to the independent audit of the initial Decision B10 record (`DEC-8.6-B10-v1`), three minor refinements were codified under [`REC-8.6-B10-001`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_b10_refinement_record_v1.md) and incorporated into [`DEC-8.6-B10-v2`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B10_v2.md) and [`phase8_6_protocol_decision_register_v15.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v15.md):

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                              SUMMARY OF B10 DOCUMENTATION REFINEMENTS                                  │
├───────────────────┬─────────────────────────────────────────────────┬──────────────────────────────────┤
│ Refinement Area   │ Superseded Phrasing / Draft Standard            │ Refined Protocol Standard        │
├───────────────────┼─────────────────────────────────────────────────┼──────────────────────────────────┤
│ 1. Quantile       │ Silently presumed standard linear interpolation │ Explicitly documented as an      │
│    Calculation    │ or omitted mathematical interpolation formula.  │ implementation specification     │
│    Convention     │                                                 │ requiring explicit protocol      │
│                   │                                                 │ confirmation in code; applied    │
│                   │                                                 │ identically across both          │
│                   │                                                 │ sequential estimands.            │
├───────────────────┼─────────────────────────────────────────────────┼──────────────────────────────────┤
│ 2. Reproducibility│ Stated that fixed seed 42 "guarantees exact     │ "Reproducibility is supported by │
│    Wording        │ reproducibility across environments."           │ recording the fixed seed, random-│
│                   │                                                 │ number generator algorithm,      │
│                   │                                                 │ software/library versions, and   │
│                   │                                                 │ computational environment. Exact │
│                   │                                                 │ numerical equivalence across     │
│                   │                                                 │ different environments is not    │
│                   │                                                 │ guaranteed solely by fixing the  │
│                   │                                                 │ seed."                           │
├───────────────────┼─────────────────────────────────────────────────┼──────────────────────────────────┤
│ 3. Monte Carlo    │ Stated that B=2,000 "guarantees high precision  │ Clarified that B=2,000 represents│
│    Precision      │ for extreme percentiles without qualification." │ the approved computational       │
│    Disclosure     │                                                 │ budget (shall not be altered);   │
│                   │                                                 │ explicitly acknowledged that     │
│                   │                                                 │ percentile endpoints exhibit     │
│                   │                                                 │ finite Monte Carlo sampling      │
│                   │                                                 │ variability (SE ≈ 0.0035 for     │
│                   │                                                 │ α=0.025), requiring disclosure.  │
└───────────────────┴─────────────────────────────────────────────────┴──────────────────────────────────┘
```

All approved core parameters of Decision B10 remain strictly unaltered:
- Primary CI method: Empirical Percentile Bootstrap.
- Sensitivity CI method: Bias-Corrected and Accelerated (BCa) Bootstrap.
- Replicate count: Exactly $B = 2,000$.
- Pseudorandom seed: Fixed at `42`.
- Nominal confidence level: $95\%$ ($\alpha = 0.05$).
- Resampling unit: Physical Engine ID ($N=100$) with replacement.
- Trajectory integrity: Complete trajectory retention intact; cycle-level independent resampling strictly prohibited.
- Estimand alignment: Primary Engine-Weighted ($\hat{\theta}_{\text{engine}}$), Secondary Cycle-Weighted ($\hat{\theta}_{\text{cycle}}$), evaluated on identical resamples.

---

## 4. Project Owner Decision Consistency Matrix (B1 through B10)

All ten (10) Category B decisions have been formally evaluated for cross-document consistency. Zero unapproved or conflicting criteria remain in the governing registers:

| ID | Decision Area | Approved Resolution | Governing Record | Cross-Register Coherence |
|---|---|---|---|---|
| **B1** | CRIT-8.6.1 Standard | Option 1: Strict $\le 6.0000\%$ ($\le 1$ engine on $N=33$; 2 engines fails) | `DEC-8.6-B1-v1` | **Fully Consistent.** Overrides outdated "$\le 2$" draft text. |
| **B2** | Diagnostic Horizons | H3 ($y \le 50$, $N=33$) Primary; H2 ($y \le 30$, $N=25$) Secondary | `DEC-8.6-B2-v1` | **Fully Consistent.** Harmonized across B1, B2, B4, B7. |
| **B3** | Near-Failure H2 & CI | H2 ($y \le 30$, $N=25$) Secondary; 1-sided 95% Clopper–Pearson $U \approx 11.29\%$ | `DEC-8.6-B3-v1`, `ADD-8.6-CI-H2-001` | **Fully Consistent.** Mathematical formula verified. |
| **B4** | Severe Overestimation | Primary $\tau = 15$; Sensitivity $\tau \in \{30, 50\}$; Strict inequality $\hat{y} - y > \tau$ | `DEC-8.6-B4-v1` | **Fully Consistent.** Aligned with Gate 8.6 criteria. |
| **B5** | Asymmetric Loss | Linear Loss $L_\kappa(e)$; Primary $\kappa = 5:1$; Sensitivity $\kappa \in \{2:1, 10:1\}$ | `DEC-8.6-B5-v1` | **Fully Consistent.** Heuristic weights, MAE reported. |
| **B6** | Sequential Estimands | Primary Engine-Weighted ($\hat{\theta}_{\text{engine}}$); Secondary Cycle-Weighted ($\hat{\theta}_{\text{cycle}}$) | `DEC-8.6-B6-v1` | **Fully Consistent.** Clustered bootstrap alignment verified. |
| **B7** | Epistemic Status | Retrospective Diagnostic / Failure-Risk Evaluation; non-confirmatory | `DEC-8.6-B7-v1`, `ADD-8.6-EPIST-001`, `CORR-8.6-EPIST-001` | **Fully Consistent.** Reconciles historical confirmatory text. |
| **B8** | Diagnostic Metrics | $\text{FSR}_{10}$ exploratory only; $\text{RAIR}$ descriptive only; zero new gates | `DEC-8.6-B8-v1` | **Fully Consistent.** Unapproved CRIT-8.6.4/8.6.5 rejected. |
| **B9** | NASA Penalty Ranking | Option B: Cumulative sequential ranking across all $n=13,096$ obs; ties to Owner | `DEC-8.6-B9-v2`, `REC-8.6-B9-001` | **Fully Consistent.** Top-3 selection and audit standardized. |
| **B10**| Bootstrap Methodology| Option A: Empirical Percentile Primary, BCa Sensitivity, $B=2,000$, Seed `42` | `DEC-8.6-B10-v2`, `REC-8.6-B10-001` | **Fully Consistent.** Engine-clustered, 3 refinements embedded. |

---

## 5. Statistical Methodology Audit (12 Core Verification Items)

A rigorous mathematical and algorithmic audit of the twelve core protocol specifications confirmed complete theoretical soundness:

### 5.1 Item 1: Strict $\text{DOR}_{15}$ Threshold ($\le 6.0000\%$, at most 1 engine)
Under Decision B1 (`DEC-8.6-B1-v1`), the primary late-life overestimation criterion is defined on the $N=33$ engines in Horizon H3 ($y \le 50\text{ cycles}$):
$$\text{DOR}_{15}(y \le 50) = \frac{k}{33} \times 100\% \le 6.0000\%$$
- If $k = 0$: $\text{DOR}_{15} = 0.0000\% \le 6.0000\%$ (PASS)
- If $k = 1$: $\text{DOR}_{15} = 1/33 \times 100\% = 3.0303\% \le 6.0000\%$ (PASS)
- If $k = 2$: $\text{DOR}_{15} = 2/33 \times 100\% = 6.0606\% > 6.0000\%$ (STRICT FAIL)  
The strict percentage threshold prevents rounding laxity and strictly permits at most 1 engine.

### 5.2 Item 2: Horizon Designation Hierarchy (H3 Primary / H2 Secondary)
- **Primary Diagnostic Horizon H3:** $y \le 50\text{ cycles}$ ($N=33\text{ engines}$, $33.0\%$ of test fleet). Evaluates late-life deterioration regime with adequate statistical sample size.
- **Secondary Near-Failure Horizon H2:** $y \le 30\text{ cycles}$ ($N=25\text{ engines}$, $25.0\%$ of test fleet). Evaluates operational near-failure maintenance dispatch regime.
- **Exploratory Subgroup H1:** $y \le 15\text{ cycles}$ ($N=7\text{ engines}$, $7.0\%$ of test fleet). High Monte Carlo and binomial variance; strictly exploratory descriptive reporting.

### 5.3 Item 3: Near-Failure H2 Clopper–Pearson Upper Bound ($U \approx 11.29\%$)
Under Decision B3 (`DEC-8.6-B3-v1`) and Addendum `ADD-8.6-CI-H2-001`, when zero dangerous overestimations are observed on Horizon H2 ($k = 0$ out of $N = 25$ engines), the exact one-sided 95% Clopper–Pearson upper confidence bound is:
$$U = 1 - (1 - 0.95)^{1/25} = 1 - (0.05)^{1/25} = 1 - 0.887147 = 0.112853 \approx 11.29\%$$
The standard Rule of Three approximation ($3/N = 3/25 = 12.00\%$) may be referenced as an informal heuristic, but $11.29\%$ is the binding exact preregistered figure.

### 5.4 Item 4: Severe Overestimation Sensitivity Grid ($\tau \in \{15, 30, 50\}$)
Under Decision B4 (`DEC-8.6-B4-v1`), severe overestimation is defined by strict inequality:
$$E_i(\tau) = \mathbb{I}(\hat{y}_i - y_i > \tau)$$
- Primary Benchmark: $\tau = 15\text{ cycles}$.
- Sensitivity Margins: $\tau = 30\text{ cycles}$ and $\tau = 50\text{ cycles}$.
Boundary cases $\hat{y}_i - y_i = \tau$ are strictly classified as non-events ($0$). Both H3 and H2 cohorts are evaluated across the full grid.

### 5.5 Item 5: Asymmetric Linear Absolute Loss Framework ($L_\kappa(e)$)
Under Decision B5 (`DEC-8.6-B5-v1`), asymmetric loss for residual $e = \hat{y} - y$ is:
$$L_\kappa(e) = \begin{cases} \kappa \cdot e = \kappa \cdot (\hat{y} - y) & \text{if } e > 0 \\ -e = y - \hat{y} & \text{if } e \le 0 \end{cases}$$
- Primary Weight: $\kappa = 5:1$ (5-fold penalty for overestimating remaining life).
- Sensitivity Weights: $\kappa \in \{2:1, 10:1\}$.
- Heuristic research weights: explicitly documented as research scoring heuristics, not derived from empirical airline cost data. MAE ($L_{1.0}$) must be reported alongside $L_\kappa$.

### 5.6 Item 6: Sequential Trajectory Estimand Primacy
Under Decision B6 (`DEC-8.6-B6-v1`), two sequential estimands are mandated across $N=100$ engines and $n=13,096$ cycles:
1. **Primary Estimand (Engine-Weighted, $\hat{\theta}_{\text{engine}}$):**
   $$\hat{\theta}_{\text{engine}} = \frac{1}{N} \sum_{i=1}^N \left( \frac{1}{T_i} \sum_{t=1}^{T_i} m(e_{i,t}) \right)$$
   Assigns equal $1/N$ weight to each physical turbine engine, reflecting fleet-asset reliability.
2. **Secondary Estimand (Cycle-Weighted, $\hat{\theta}_{\text{cycle}}$):**
   $$\hat{\theta}_{\text{cycle}} = \frac{1}{N_{\text{total}}} \sum_{i=1}^N \sum_{t=1}^{T_i} m(e_{i,t})$$
   Assigns equal weight to each flight operating cycle ($N_{\text{total}} = 13,096$), reflecting cumulative flight exposure.
Mandatory rule: both estimands must be calculated and reported separately; pooling without distinction is prohibited.

### 5.7 Item 7: Engine-Clustered Bootstrap Architecture
Under Decisions B6 and B10, sequential observations within an engine trajectory are auto-correlated time series. Therefore:
- The resampling unit is the discrete physical **Engine ID** ($N=100$).
- 100 Engine IDs are drawn uniformly with replacement: $i_1^*, \dots, i_{100}^*$.
- For each selected engine, its complete trajectory $\{(i_k^*, t) \mid t = 1, \dots, T_{i_k^*}\}$ is copied intact into the bootstrap sample.
- **Cycle-level independent resampling is strictly prohibited.**

### 5.8 Item 8: Dual Bootstrap Confidence Interval Methodology (Percentile Primary + BCa Sensitivity)
Under Decision B10 (`DEC-8.6-B10-v2`):
- **Primary CI Method:** Empirical Percentile Bootstrap ($[\hat{\theta}^*_{0.025}, \hat{\theta}^*_{0.975}]$). Transformation-invariant, stable under mild skewness, computationally robust.
- **Sensitivity CI Method:** Bias-Corrected and Accelerated (BCa) Bootstrap. Calculates acceleration $a$ via jackknife influence values across $N=100$ engines and bias-correction $z_0$ via normal quantile transform of bootstrap distribution.
- **Replicate Budget:** Exactly $B = 2,000$ iterations.
- **Seed:** Fixed pseudorandom Seed `42`.

### 5.9 Item 9: False-Safe Rate ($\text{FSR}_{10}$) Disposition
Under Decision B8 (`DEC-8.6-B8-v1`):
$$\text{FSR}_{10} = \frac{\sum_{i=1}^{N_{\text{crit}}} \mathbb{I}(\hat{y}_i > 10)}{N_{\text{crit}}}$$
- Evaluated on $N_{\text{crit}} = 7$ engines ($y_i \le 10\text{ cycles}$).
- Strictly retained as an **exploratory diagnostic metric**.
- Report: observed event count $k$, denominator $N=7$, and rate $k/7$.
- Zero acceptance thresholds. Not an approved confirmatory gate.

### 5.10 Item 10: Relative Asymmetric Inflation Ratio ($\text{RAIR}$) Disposition
Under Decision B8 (`DEC-8.6-B8-v1`):
$$\text{RAIR}(\kappa) = \frac{\overline{L}_\kappa(H)}{\overline{L}_{1.0}(H)} = \frac{\frac{1}{N} \sum_{i \in H} L_\kappa(e_i)}{\frac{1}{N} \sum_{i \in H} |e_i|}$$
- Numerator: Mean asymmetric loss at $\kappa$.
- Denominator: Mean absolute error ($\kappa = 1.0$).
- Division by zero: If $\text{MAE} == 0$, $\text{RAIR} = \text{NA}$.
- Strictly retained as an **auxiliary descriptive sensitivity metric**.
- All unapproved acceptance gates (e.g., proposed $\text{RAIR} \le 3.50$) are formally rejected.

### 5.11 Item 11: `CRIT-8.6.3` NASA Benchmark Scoring Function & Cumulative Sequential Ranking
Under Decision B9 (`DEC-8.6-B9-v2`):
$$s(e) = \begin{cases} \exp\left(-\frac{e}{13}\right) - 1 & \text{if } e < 0 \quad (\text{early prediction / underestimation}) \\ \exp\left(\frac{e}{10}\right) - 1 & \text{if } e \ge 0 \quad (\text{late prediction / overestimation}) \end{cases}$$
where error $e = \hat{y} - y$.
- Primary Ranking Standard: Option B — Cumulative Sequential NASA Penalty Ranking:
  $$S_i^{\text{cum}} = \sum_{t=1}^{T_i} s(e_{i,t})$$
- Evaluated across all $n=13,096$ sequential observations for $N=100$ engines in `test_FD001.txt`. Zero exclusions.

### 5.12 Item 12: `CRIT-8.6.3` Top-3 Outlier Selection and Selection-Boundary Tie Protocol
Under Decision B9 (`DEC-8.6-B9-v2`) and Reconciliation Record `REC-8.6-B9-001`:
- Engines are sorted in descending order of cumulative penalty: $S_{(1)}^{\text{cum}} \ge S_{(2)}^{\text{cum}} \ge S_{(3)}^{\text{cum}} \ge \dots$
- The top-3 engines are selected for cycle-by-cycle trajectory forensics.
- **Selection-Boundary Tie Escalation Protocol:** If an exact numerical tie occurs at the third-place boundary ($S_{(3)}^{\text{cum}} == S_{(4)}^{\text{cum}}$), the implementation script shall NOT apply an arbitrary heuristic (such as lowest engine ID or highest cycle count). Instead, it must document all tied engines, pause automated selection, and escalate the tie to the Project Owner for determination.

---

## 6. Epistemic Validity & Study Classification Audit

The audit evaluated epistemic compliance pursuant to Project Owner Decision B7 (`DEC-8.6-B7-v1`), Technical Addendum `ADD-8.6-EPIST-001`, and Technical Correction Notice `CORR-8.6-EPIST-001`:

1. **Disclosure of Label Unblinding:**
   NASA C-MAPSS FD001 true test labels (`RUL_FD001.txt`) were formally unblinded and evaluated during Phase 8.5 (fine-grained life-stage robustness evaluation; see [`reports/phase8/phase8_5_diagnostic_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_diagnostic_report.md)). Consequently, the FD001 test set is an exposed, post-hoc evaluation cohort, not an unblinded confirmatory holdout.
2. **Formal Epistemic Classification:**
   Phase 8.6 is formally classified as a **Retrospective Diagnostic / Failure-Risk Evaluation**.
   - Phase 8.6 is NOT independent confirmatory validation.
   - The FD001 terminal test cohort is NOT an untouched validation benchmark.
3. **Scientific Purpose:**
   Phase 8.6 findings characterize the retrospective failure-risk profile, asymmetric error penalties, and late-life behavior of the frozen Phase 7 champion and Phase 8.2 conformal calibrator strictly under the specified historical FD001 evaluation conditions.
4. **Prospective Claim Prohibition:**
   Results must not be generalized into prospective claims of operational aviation readiness, flight-critical safety compliance, or airworthiness certification.
5. **Reconciliation of Baseline Document Language:**
   Early draft files (`phase8_6_research_protocol_v1.md`, `phase8_6_acceptance_criteria_v1.md`) that utilized legacy terms such as "confirmatory evaluation" or "confirmatory gates" are superseded by `DEC-8.6-B7-v1` and Register v15.

---

## 7. Data and Artifact Integrity Audit

### 7.1 Population Counts and Alignment
The audit verified exact population sizes across all evaluation tiers:
- Total test fleet size: $N = 100$ physical turbine engines (`test_FD001.txt`, `RUL_FD001.txt`).
- Total sequential observations: $n = 13,096$ operating cycles across 100 engines.
- Late-life diagnostic cohort H3 ($y \le 50\text{ cycles}$): Exactly $N = 33$ engines.
- Operational near-failure cohort H2 ($y \le 30\text{ cycles}$): Exactly $N = 25$ engines.
- Exploratory critical near-failure subgroup H1 ($y \le 15\text{ cycles}$): Exactly $N = 7$ engines.
- Critical threshold cohort for $\text{FSR}_{10}$ ($y \le 10\text{ cycles}$): Exactly $N = 7$ engines (engines 31, 35, 43, 60, 72, 81, 82).

### 7.2 Sealed Predictions and Model Checkpoints
- Model Checkpoint: Phase 7 Final XGBoost Pipeline checkpoint (`models/phase7/final_xgboost_pipeline.joblib`) is intact, unedited, and frozen.
- Conformal Calibrator: Phase 8.2 Inductive Conformal Calibrator (`models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib`) is intact, unedited, and frozen ($\alpha = 0.05$, $q_{\text{val}} = 29.8390\text{ cycles}$).
- Sealed Predictions: Phase 8.5 Sealed Predictions CSV (`results/phase8/phase8_5_sealed_test_predictions.csv`) contains exactly 100 rows matching the 100 terminal test engines with fields `unit`, `y_pred`, `y_true`, `conformal_lower_95`, `conformal_upper_95`.

### 7.3 Cryptographic SHA-256 Digest Verification Table
A dynamic cryptographic checksum audit was performed on all seven (7) protected project assets. Every live file hash matches the locked preregistered digest exactly (100% verification):

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                             CRYPTOGRAPHIC SHA-256 DIGEST VERIFICATION TABLE                                             │
├────┬────────────────────────────────────────────────────────┬──────────────────────────────────────────────────────────────────┬────────┤
│ #  │ Protected Artifact Path                                │ Verified SHA-256 Digest                                          │ Match  │
├────┼────────────────────────────────────────────────────────┼──────────────────────────────────────────────────────────────────┼────────┤
│ 1  │ reports/phase8/phase8_0_acceptance_criteria.md         │ f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c │ MATCH  │
│ 2  │ models/phase7/final_xgboost_pipeline.joblib            │ 9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce │ MATCH  │
│ 3  │ models/phase8/auxiliary/phase8_2_conformal_calibrat... │ d9ed1aa5e07209da642cf1e626dc11a30cf51411f9c0d1dfc4c562b5b98b7709 │ MATCH  │
│ 4  │ data/raw/CMAPSS/train_FD001.txt                        │ 963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8 │ MATCH  │
│ 5  │ data/raw/CMAPSS/test_FD001.txt                         │ 3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851 │ MATCH  │
│ 6  │ data/raw/CMAPSS/RUL_FD001.txt                          │ a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca │ MATCH  │
│ 7  │ results/phase8/phase8_5_sealed_test_predictions.csv    │ f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb │ MATCH  │
└────┴────────────────────────────────────────────────────────┴──────────────────────────────────────────────────────────────────┴────────┘
```

---

## 8. Identified Discrepancies and Unresolved Issues

### 8.1 Discrepancies in Predecessor Baseline Drafts (Reconciled)
During the audit, three discrepancies were noted between the early pre-decision working drafts and the authoritative Project Owner decision records:
1. **Integer Count vs Percentage Standard Gap:**
   * *Baseline Draft Text (`phase8_6_acceptance_criteria_v1.md`, `phase8_6_research_protocol_v1.md`):* Written as `CRIT-8.6.1: DOR_15(y <= 50) <= 6.0% (<= 2 / 33 eng)`.
   * *Governing Determination:* Formally superseded by Decision B1 (`DEC-8.6-B1-v1`). Strict percentage evaluation $1/33 = 3.0303\% \le 6.0000\%$ (PASS), whereas $2/33 = 6.0606\% > 6.0000\%$ (STRICT FAIL). The allowable integer count is at most 1 engine.
2. **Proposed Unapproved Acceptance Gates:**
   * *Baseline Draft Text (`phase8_6_acceptance_criteria_v1.md`):* Proposed `CRIT-8.6.4` ($\text{FSR}_{10} = 0.0\%$) and `CRIT-8.6.5` ($\text{RAIR} \le 3.50$).
   * *Governing Determination:* Formally superseded by Decision B8 (`DEC-8.6-B8-v1`). The Project Owner explicitly rejected both as binding gates. $\text{FSR}_{10}$ is strictly exploratory, and $\text{RAIR}$ is strictly descriptive. Zero new gates are permitted beyond CRIT-8.6.1, CRIT-8.6.2, and CRIT-8.6.3.
3. **Epistemic Framing Discrepancy:**
   * *Baseline Draft Text (`phase8_6_research_protocol_v1.md`):* Characterized the evaluation as "confirmatory verification."
   * *Governing Determination:* Formally superseded by Decision B7 (`DEC-8.6-B7-v1`) and `ADD-8.6-EPIST-001`. Phase 8.6 is strictly a Retrospective Diagnostic / Failure-Risk Evaluation.

### 8.2 Unresolved Implementation Specification: Quantile Interpolation Method
Decision B10 establishes Empirical Percentile Bootstrap as the primary CI method. As highlighted in `REC-8.6-B10-001`, statistical software libraries offer multiple quantile interpolation conventions (e.g., NumPy `method='linear'` / Type 7 vs Type 8 or Type 6). This parameter does not represent a governance conflict, but is an implementation specification that must be explicitly declared in the implementation code header (e.g., NumPy standard `method='linear'`) and applied identically to both estimands.

---

## 9. Required Corrective Actions for Future Implementation Code

When the Project Owner explicitly authorizes experimental implementation, the author of `src/vanguard/phase8/phase8_6_failure_risk.py` must adhere strictly to the following binding specifications:

1. **Governance Alignment:** Implement criteria strictly according to [`phase8_6_protocol_decision_register_v15.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v15.md), `DEC-8.6-B1-v1` through `B10-v2`, and ignore legacy draft wording in `acceptance_criteria_v1.md`.
2. **Strict DOR15 Evaluation:** Enforce `dor_15 <= 0.060000` (permitting at most 1 engine on $N=33$).
3. **Gate Boundaries:** Enforce only Gates 8.6.1, 8.6.2, and 8.6.3. Treat $\text{FSR}_{10}$ as exploratory reporting and $\text{RAIR}$ as descriptive sensitivity.
4. **Ranking Population:** Compute cumulative sequential NASA penalty across all $n=13,096$ cycles in `test_FD001.txt`.
5. **Exact-Tie Handling:** Implement boundary check at 3rd place; if tied, raise/log escalation and halt automatic ranking.
6. **Bootstrap Architecture:** Resample discrete Engine IDs with replacement ($B=2,000$, Seed `42`), keeping full trajectories intact. Implement percentile primary CI and BCa sensitivity CI, declaring `method='linear'` explicitly.
7. **Dual Estimand Reporting:** Compute and print separate tables for Engine-Weighted ($\hat{\theta}_{\text{engine}}$) and Cycle-Weighted ($\hat{\theta}_{\text{cycle}}$) estimands.
8. **Epistemic Disclaimers:** Embed the retrospective diagnostic classification and prospective flight-safety prohibitions into all generated report headers and log summaries.

---

## 10. Final Protocol Readiness Verdict

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                 FINAL PROTOCOL READINESS VERDICT                                       │
├────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ Audit Determination:           READY_WITH_QUALIFICATIONS                                               │
│ Decision Governance Status:    10 of 10 Category B Decisions Formally OWNER APPROVED                   │
│ Predecessor Registers:         Registers v1 through v14 Preserved; Register v15 Authoritative          │
│ Methodological Soundness:      12 Core Statistical Items Fully Audited and Verified                   │
│ Epistemic Alignment:           Retrospective Diagnostic Designation Formally Reconciled                │
│ Artifact Cryptographic Status: 7 of 7 Protected Assets 100% SHA-256 Verified                           │
│ Execution Embargo Status:      STRICTLY ACTIVE — IMPLEMENTATION CODE DOES NOT EXIST                    │
├────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ AUDIT QUALIFICATIONS:                                                                                  │
│ 1. Readiness does NOT equal Execution Authorization. Implementation and execution remain embargoed.   │
│ 2. Implementation script must explicitly declare the quantile interpolation convention (e.g. linear). │
│ 3. Implementation script must strictly bind to Register v15 and Owner Decision Records B1–B10,        │
│    disregarding unapproved thresholds or legacy phrasing in early working draft documents.             │
└────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

**Final Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW / EXECUTION NOT AUTHORIZED**  
*Implementation and experimental execution remain strictly unauthorized until the Project Owner signs the protocol register.*
