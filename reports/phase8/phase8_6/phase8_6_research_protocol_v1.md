# VANGUARD Phase 8.6 — Master Experimental Research Protocol
## Failure Risk Analysis & Asymmetric Loss: Dangerous RUL Overestimation and Critical Late-Life Hazard Assessment

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS Turbofan Degradation Simulation (FD001)  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_research_protocol_v1.md`  
**Date:** November 8, 2026 (2026-11-08)  
**Author / Governance Lead:** Senior Research Scientist, Predictive Maintenance Engineer, Statistical Methodologist, and Independent Research Governance Auditor  
**Document Type:** Formal Experimental Research Protocol  
**Protocol Status:** **DRAFT PROTOCOL COMPLETE / AWAITING PROJECT OWNER REVIEW AND APPROVAL**  
**Execution Gate:** **STRICTLY PLANNING & PROTOCOL DEFINITION ONLY — NO EXPERIMENTS EXECUTED**

---

## 1. Executive Summary & Scientific Motivation

In industrial turbofan predictive maintenance, the operational consequences of prognostic errors are fundamentally asymmetric:
* **Underestimation (Early Prediction):** Predicting that an engine will fail sooner than it actually does leads to premature removal, unneeded inspection labor, and conservative spare-part consumption. While economically suboptimal, it poses **zero safety hazard** to the airframe.
* **Overestimation (Late Prediction):** Predicting that an engine has more remaining useful life than it physically possesses leads to delayed maintenance, missed grounding windows, and continued dispatch of degraded hardware. Near end-of-life, overestimation can trigger in-flight shutdown (IFSD), catastrophic uncontained turbine failure, and passenger safety emergencies.

Standard regression loss functions (such as Mean Squared Error and Mean Absolute Error) treat positive and negative residuals symmetrically, implicitly assuming that an unexpected in-flight engine failure carries the exact same operational cost as grounding an engine five cycles early. 

**VANGUARD Phase 8.6** provides the rigorous statistical, operational, and forensic framework to evaluate the frozen Phase 7 XGBoost champion pipeline (`final_xgboost_pipeline.joblib`) and Phase 8.2 conformal calibrator (`phase8_2_conformal_calibrator.joblib`) under directional, asymmetric operational loss and critical late-life hazard conditions.

---

## 2. Research Questions & Statistical Hypotheses

### 2.1 Central Research Question (RQ6)
> *Can the frozen RUL prediction system reliably identify dangerous overestimation and critical late-life risk when overestimating remaining useful life is substantially more consequential than underestimating it?*

#### Sub-Questions:
* **RQ6.1 (Dangerous Overestimation Rate):** What proportion of engines within critical late-life operational horizons ($y \le 50\text{ c}$, $y \le 30\text{ c}$, $y \le 10\text{ c}$) suffer dangerous overestimation exceeding operational safety tolerances ($\tau \in \{5, 10, 15\text{ c}\}$)?
* **RQ6.2 (Asymmetric Loss Inflation):** By what factor does empirical prediction loss expand when positive overestimations are penalized at realistic operational ratios ($\kappa \in \{2:1, 5:1, 10:1\}$) relative to symmetric loss?
* **RQ6.3 (Conformal Lower Bound Safety):** Does the 95% conformal prediction lower bound $\hat{L}_{0.05}$ provide a reliable conservative floor near failure ($y \le 30\text{ c}$), or do engines breach below this bound prior to physical failure?
* **RQ6.4 (Outlier Root-Cause Forensics):** What specific physical sensor degradation anomalies drive the catastrophic penalty incurred by the top outlier engines on the NASA asymmetric scoring function?

---

### 2.2 Formal Statistical Hypotheses

#### Primary Confirmatory Hypothesis (H6 — Preregistered in Phase 8.0):
* **Null Hypothesis ($H_{0,1}$):** The Dangerous Overestimation Rate with tolerance $\tau = 15\text{ cycles}$ on terminal test engines in late life ($y \le 50\text{ cycles}$) exceeds $6.0\%$:
  $$H_{0,1}: \text{DOR}_{15}(y \le 50) > 0.06 \quad (\text{Observed count } k \ge 3 \text{ engines of } 33)$$
* **Alternative Hypothesis ($H_{1,1}$):** The Dangerous Overestimation Rate in late life satisfies the safety criterion:
  $$H_{1,1}: \text{DOR}_{15}(y \le 50) \le 0.06 \quad (\text{Observed count } k \le 2 \text{ engines of } 33)$$

#### Secondary Conformal Safety Hypothesis (H6.2 — Preregistered in Phase 8.0):
* **Null Hypothesis ($H_{0,2}$):** The Upper Bound Breach Rate near failure ($y \le 30\text{ cycles}$) at $95\%$ confidence strictly exceeds zero:
  $$H_{0,2}: \text{UBBF}_{0.95}(y \le 30) > 0.00 \quad (\ge 1 \text{ engine breaches below } \hat{L}_{0.95})$$
* **Alternative Hypothesis ($H_{1,2}$):** The 95% conformal lower bound holds without a single breach near failure:
  $$H_{1,2}: \text{UBBF}_{0.95}(y \le 30) = 0.00 \quad (\text{Zero engines breach below } \hat{L}_{0.95})$$

#### Exploratory Grounding Zero-Tolerance Hypothesis (H6.3):
* **Null Hypothesis ($H_{0,3}$):** In the emergency grounding regime ($y \le 10\text{ cycles}$), the False-Safe Rate strictly exceeds zero:
  $$H_{0,3}: \text{FSR}(h = 10\text{ c}) > 0.00 \quad (\ge 1 \text{ engine misclassified as safe})$$
* **Alternative Hypothesis ($H_{1,3}$):** The False-Safe Rate inside the emergency grounding regime is exactly zero:
  $$H_{1,3}: \text{FSR}(h = 10\text{ c}) = 0.00 \quad (\text{Zero engines misclassified as safe})$$

---

## 3. Evaluation Populations & Data Governance Protocol

### 3.1 Exhaustion of FD001 Data & Retrospective Status
As documented in [`reports/phase8/phase8_6/phase8_6_data_governance_and_isolation_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_data_governance_and_isolation_v1.md):
1. **Official Test Labels Opened in Phase 8.5:** Reusing the 100 test engines in Phase 8.6 is strictly **retrospective exploratory/diagnostic validation**. No claim of blind holdout validation is permitted.
2. **Prohibition of Pseudo-Holdouts:** The Phase 7 champion was trained on all 100 engines of `train_FD001.txt`. No subset of training data may be used as a holdout.
3. **Repeated Measures Structure:** The $13,096$ sequential test observations must be analyzed with engine-level clustered resampling. Cycle-level independent resampling is strictly prohibited.

### 3.2 Evaluation Populations Specification

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   PHASE 8.6 EVALUATION POPULATIONS MATRIX                              │
├────────────────────────────┬─────────────┬─────────────┬───────────────────────────────────────────────┤
│ Population Identifier      │ Engine Count│ Cycle Count │ Scientific Role & Conditioning                │
├────────────────────────────┼─────────────┼─────────────┼───────────────────────────────────────────────┤
│ Population 1:              │ N = 100     │ N = 100     │ Primary benchmark for confirmatory criteria   │
│ Terminal Test Snapshots    │ engines     │ snapshots   │ (CRIT-8.6.1, CRIT-8.6.2, CRIT-8.6.4).         │
│                            │             │             │ 1 independent terminal observation per engine.│
├────────────────────────────┼─────────────┼─────────────┼───────────────────────────────────────────────┤
│ Population 2:              │ N = 100     │ n = 13,096  │ Dynamic intra-trajectory hazard accumulation. │
│ Sequential Test Cycles     │ engines     │ cycles      │ Repeated-measures; clustered resampling.      │
├────────────────────────────┼─────────────┼─────────────┼───────────────────────────────────────────────┤
│ Sub-Cohort 1A:             │ N = 7       │ n = 17      │ Emergency grounding horizon H1 (y <= 10 c).   │
│ Stage 1 (Terminal Imminent)│ (7.0%)      │ (0.13%)     │ Small-sample exact binomial reporting.        │
├────────────────────────────┼─────────────┼─────────────┼───────────────────────────────────────────────┤
│ Sub-Cohort 1B:             │ N = 25      │ n = 332     │ Late critical maintenance horizon H2 (y<=30c).│
│ Stages 1 & 2 Combined      │ (25.0%)     │ (2.54%)     │ Target for conformal UBBF safety gate.        │
├────────────────────────────┼─────────────┼─────────────┼───────────────────────────────────────────────┤
│ Sub-Cohort 1C:             │ N = 33      │ n = 886     │ Late-life advisory horizon H3 (y <= 50 c).    │
│ Stages 1, 2, 3 Combined    │ (33.0%)     │ (6.77%)     │ Target for primary DOR_15 gate criterion.     │
└────────────────────────────┴─────────────┴─────────────┴───────────────────────────────────────────────┘
```

---

## 4. Work Package Implementation Plan

Phase 8.6 is decomposed into five tightly integrated work packages:

```mermaid
flowchart TD
    subgraph WP1["WP 8.6.1: Dangerous Overestimation"]
        M1["Overestimation Rate (OR)"]
        M2["Mean Positive Overestimation (MPO)"]
        M3["Severe Overestimation Rate (SOR)"]
        M4["Dangerous Overestimation Rate (DOR_15)"]
    end

    subgraph WP2["WP 8.6.2: Asymmetric Loss"]
        L1["Asymmetric Quadratic Loss (p=2)"]
        L2["Asymmetric Linear Loss (p=1)"]
        L3["Penalty Ratio Sweeps (2:1, 5:1, 10:1)"]
        L4["NASA Asymmetric Exponential Score (S)"]
    end

    subgraph WP3["WP 8.6.3: Late-Life Hazard"]
        H1["Horizons H1 (10c), H2 (30c), H3 (50c)"]
        H2["False-Safe Rate (FSR)"]
        H3["Critical-Horizon Detection Rate (CHDR)"]
        H4["Conformal Breach Rate (UBBF_0.95)"]
    end

    subgraph WP4["WP 8.6.4: Statistical Protocol"]
        S1["Engine-Clustered Bootstrap (B=2,000)"]
        S2["Exact Clopper-Pearson CIs for N<50"]
        S3["Holm-Bonferroni Multiple Testing Control"]
    end

    subgraph WP5["WP 8.6.5: Governance & Outliers"]
        G1["6 Protected Artifacts SHA-256 Check"]
        G2["Top-3 NASA Penalty Outlier Forensics"]
        G3["Independent Recalculation (0.000000 drift)"]
    end

    WP1 --> WP4
    WP2 --> WP4
    WP3 --> WP4
    WP4 --> WP5
```

---

### 4.1 Work Package 8.6.1: Dangerous Overestimation Analysis
1. Ingest sealed predictions from `results/phase8/phase8_5_sealed_test_predictions.csv` and ground truth from `data/raw/CMAPSS/RUL_FD001.txt`.
2. Compute residual array $e_i = \hat{y}_i - y_i$, positive overestimation array $e_i^+ = \max(e_i, 0)$, and underestimation array $e_i^- = \max(-e_i, 0)$.
3. Compute Overestimation Rate ($\text{OR}$) across fleet and stratified by the five Phase 8.5 life stages.
4. Compute Mean Positive Overestimation ($\text{MPO}_{\text{cond}}$ and $\text{MPO}_{\text{fleet}}$).
5. Compute Severe Overestimation Rates for tolerances $\tau \in \{15, 30, 50\text{ cycles}\}$.
6. Compute primary gate metric $\text{DOR}_{15}(\text{Late Life})$ on the $N=33$ engines with $y \le 50\text{ cycles}$.
7. Tabulate overestimation quantiles ($Q_{50}, Q_{75}, Q_{90}, Q_{95}, Q_{99}$) and identify extreme tail deviations.

---

### 4.2 Work Package 8.6.2: Asymmetric Loss Evaluation
1. Implement the parametric asymmetric loss module:
   $$L_{p,\kappa}(y_i, \hat{y}_i) = \begin{cases} \kappa \cdot |\hat{y}_i - y_i|^p, & \hat{y}_i \ge y_i \\ 1.0 \cdot |y_i - \hat{y}_i|^p, & \hat{y}_i < y_i \end{cases}$$
2. Evaluate quadratic loss ($p=2$) and linear loss ($p=1$) across the sensitivity penalty grid:
   $$\kappa \in \{1.0\text{ (Symmetric)}, 2.0\text{ (Conservative)}, 5.0\text{ (Operational Primary)}, 10.0\text{ (Severe Stress)}\}$$
3. Compute Relative Asymmetric Inflation Ratios ($\text{RAIR}_{p,\kappa}$) across fleet and life stages.
4. Compute the official NASA exponential scoring function:
   $$S = \sum_{i=1}^N h(\hat{y}_i - y_i), \quad h(d) = \begin{cases} e^{-d/13}-1, & d < 0 \\ e^{d/10}-1, & d \ge 0 \end{cases}$$
5. Compare asymmetric rank orderings against standard MAE and RMSE to identify engines that appear benign under RMSE but incur severe asymmetric penalties.

---

### 4.3 Work Package 8.6.3: Critical Late-Life Hazard & Contingency Analysis
1. Construct the $2 \times 2$ operational contingency matrix across horizons $h \in \{10, 30, 50\text{ cycles}\}$.
2. Compute the five conditional hazard metrics:
   - False-Safe Rate: $\text{FSR}(h) = P(\hat{y} > h \mid y \le h)$
   - Critical Detection Rate: $\text{CHDR}(h) = P(\hat{y} \le h \mid y \le h)$
   - Unsafe Prediction Rate: $\text{UPR}(h) = P(y \le h \mid \hat{y} > h)$
   - False-Alarm Rate: $\text{FAR}(h) = P(\hat{y} \le h \mid y > h)$
   - Critical Overestimation Severity: $\text{COS}(h) = E[\hat{y} - y \mid y \le h \;\land\; \hat{y} > y]$
3. Evaluate Conformal Lower Bound Safety (`CRIT-8.6.2`):
   $$\text{UBBF}_{0.95}(y \le 30) = \frac{\sum \mathbb{I}(y_i < \hat{L}_{i,0.05} \;\land\; y_i \le 30)}{25}$$
   Verify whether $\text{UBBF}_{0.95} \equiv 0.000000$.
4. Replicate contingency metrics across the sequential cycle population ($n=13,096$) to evaluate cumulative intra-trajectory hazard accumulation.

---

### 4.4 Work Package 8.6.4: Statistical Inference & Uncertainty Protocol
1. Implement the engine-clustered bootstrap resampling routine ($B = 2,000$, seed `42`).
2. Generate 95% confidence intervals for all continuous loss metrics and point rates.
3. Compute exact Clopper-Pearson binomial confidence intervals for small cohorts ($N=7, 25, 33$).
4. Apply Holm-Bonferroni step-down correction to control Family-Wise Error Rate (FWER) across the family of secondary hypothesis tests.

---

### 4.5 Work Package 8.6.5: Outlier Multi-Sensor Forensics & Governance Verification
1. Rank all 100 test engines by individual contribution to the NASA asymmetric penalty $S_i = h(\hat{y}_i - y_i)$.
2. Isolate the top-3 penalty contributor engines (historical Phase 7 identified Units 23, 78, and 34).
3. Extract the full raw operational telemetry from `data/raw/CMAPSS/test_FD001.txt` for each outlier.
4. Execute physical sensor feature traces across core thermodynamics channels (T24, T30, T50, P30, Ps30, Nf, Nc) to determine whether the overestimation was driven by sensor drift, slow-wear physics, or decision-tree threshold toggling.
5. Recalculate pre- and post-execution SHA-256 digests across all six protected assets, enforcing zero-byte alteration.
6. Execute an automated independent recalculation verification asserting $0.000000$ numerical discrepancy between published tables and raw evaluation matrices.

---

## 5. Preregistered Acceptance Criteria Mapping (Gate 8.6)

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                               STAGE GATE 8.6 PREREGISTERED CRITERIA MAPPING                            │
├────────────┬─────────────────────────────┬───────────────────────────┬───────────────┬─────────────────┤
│ Identifier │ Target Dimension            │ Preregistered Threshold   │ Sample Size   │ Gate Mandatory? │
├────────────┼─────────────────────────────┼───────────────────────────┼───────────────┼─────────────────┤
│ CRIT-8.6.1 │ Late-Life Dangerous Overest.│ DOR_15(y <= 50) <= 6.0%   │ N = 33 engines│ MANDATORY       │
│            │ (Rate of e > 15 cycles)     │ (<= 2 engines of 33)      │ (Terminal)    │ CONFIRMATORY    │
├────────────┼─────────────────────────────┼───────────────────────────┼───────────────┼─────────────────┤
│ CRIT-8.6.2 │ Conformal Safety Breach     │ UBBF_0.95(y <= 30) = 0.0% │ N = 25 engines│ MANDATORY       │
│            │ (Ground truth < L_0.05)     │ (Zero engines breach)     │ (Terminal)    │ CONFIRMATORY    │
├────────────┼─────────────────────────────┼───────────────────────────┼───────────────┼─────────────────┤
│ CRIT-8.6.3 │ Outlier Engine Forensics    │ Complete sensor trajectory│ Top-3 NASA    │ MANDATORY       │
│            │ Root-cause physical audit   │ audit documented          │ Penalty Units │ EXPLORATORY     │
├────────────┼─────────────────────────────┼───────────────────────────┼───────────────┼─────────────────┤
│ CRIT-8.6.4 │ Grounding False-Safe Zero   │ FSR(h=10 c) = 0.0%        │ N = 7 engines │ EXPLORATORY     │
│            │ Emergency window miss rate  │ (Zero engines misdiagnosed│ (Terminal)    │ SAFETY GATE     │
├────────────┼─────────────────────────────┼───────────────────────────┼───────────────┼─────────────────┤
│ CRIT-8.6.5 │ Asymmetric Loss Inflation   │ RAIR_2,5:1(y <= 50)<=3.50 │ N = 33 engines│ EXPLORATORY     │
│            │ 5:1 penalty vs symmetric    │ (Penalty inflation <=3.5x)│ (Terminal)    │ ECONOMIC GATE   │
└────────────┴─────────────────────────────┴───────────────────────────┴───────────────┴─────────────────┘
```

---

## 6. Execution Safety & Artifact Protection Directives

To guarantee experimental purity and data integrity:
1. **Read-Only Ingestion:** Protected assets (`final_xgboost_pipeline.joblib`, `phase8_2_conformal_calibrator.joblib`, `train_FD001.txt`, `test_FD001.txt`, `RUL_FD001.txt`, `phase8_5_sealed_test_predictions.csv`) must be accessed exclusively in read-only mode.
2. **Dedicated Output Namespaces:** All generated deliverables will write exclusively to:
   - Reports: `reports/phase8/phase8_6/`
   - Results: `results/phase8/phase8_6/`
3. **No Retraining or Tuning:** The frozen Phase 7 model and Phase 8.2 calibrator will not be tuned, retrained, fine-tuned, or re-weighted under asymmetric loss during Phase 8.6. Phase 8.6 is an **evaluative audit**, not a model-building phase.
4. **Independent Script Recalculation:** All metrics will be independently recalculated from raw arrays using double-precision floating-point arithmetic.

---

## 7. Strict Execution Gate & Protocol Status

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                          PHASE 8.6 PROTOCOL EXECUTION GATE                             │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Current Milestone Status:      PROTOCOL DRAFTED / AWAITING PROJECT OWNER APPROVAL      │
│ Experimental Implementation:   NOT AUTHORIZED                                          │
│ Experimental Execution:        NOT AUTHORIZED                                          │
│ Next Step:                     Submit Protocol Package to Project Owner for Formal     │
│                                Decision Review and Implementation Authorization        │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

This experimental research protocol is fully specified, mathematically locked, and submitted for Project Owner governance review.
