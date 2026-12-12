# VANGUARD Phase 8.6 — Project Owner Decision Record
## Decision B10: Sequential Bootstrap Confidence Interval Method & Random Seed

**Decision Record ID:** `DEC-8.6-B10-v1`  
**Decision Reference:** Category B Methodological Decision B10  
**Decision Area:** `B10 — Sequential Bootstrap CI Method and Random Seed`  
**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Approved Standard:** **Option A — Empirical Percentile Bootstrap as Primary CI Method, with BCa Bootstrap as Sensitivity Analysis**  
**Governing Document:** [`reports/phase8/phase8_6/phase8_6_research_protocol_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_research_protocol_v1.md)  
**Decision Register:** [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v14.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v14.md)  
**Decision Tracker:** [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v12.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v12.md)  
**Date of Determination:** November 28, 2026 (2026-11-28)  
**Approval Source:** Project Owner explicit approval communicated in conversation session  
**Digital Signature:** Not claimed  
**Execution Authorization:** NOT GRANTED (Protocol design and governance review only)  
**Execution Embargo:** STRICTLY ACTIVE  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW / EXECUTION NOT AUTHORIZED`

---

## 1. Project Owner Official Determination

The Project Owner has formally reviewed the candidate bootstrap confidence interval methodologies and pseudorandom initialization seeds for sequential trajectory uncertainty estimation and has approved Decision B10:

```
========================================================================================
                          PROJECT OWNER OFFICIAL DETERMINATION (B10)
========================================================================================
Decision ID:             Decision B10 (DEC-8.6-B10-v1)
Decision Area:           Sequential Bootstrap CI Method and Random Seed
Status:                  OWNER APPROVED — OPTION A
Approval Date:           November 28, 2026 (2026-11-28)
Approved Standard:       Option A: Empirical Percentile Bootstrap as primary CI method,
                         with Bias-Corrected and Accelerated (BCa) Bootstrap as sensitivity
Bootstrap Replicates:    B = 2,000 resamples
Random Seed:             Fixed pseudorandom Seed 42 (matching Phase 8.2 calibrator)
Confidence Level:        95% (nominal coverage α = 0.05, two-sided [0.025, 0.975])
Resampling Unit:         Physical Engine ID (Cluster resampling; complete trajectories)
Cycle Resampling Rule:   Independent resampling of individual cycles is STRICTLY PROHIBITED
Primary Estimand:        Engine-Weighted Estimand (θ̂_engine)
Secondary Estimand:      Cycle-Weighted Estimand (θ̂_cycle)
Audit Trail Status:      Final outstanding Category B decision resolved (B1–B10 complete)
Preregistration Status:  Phase 8.0 preregistration remains strictly unchanged
Execution Authorization: NOT GRANTED (Planning and protocol definition phase only)
Milestone Status:        PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW / EXECUTION NOT AUTHORIZED
========================================================================================
```

---

## 2. Approved Methodological Specifications & Parameters Table

The authoritative methodological parameters approved by the Project Owner under Decision B10 are formalized below:

| Parameter | Approved Specification | Methodological Role & Verification Rule |
|:---|:---|:---|
| **Primary CI Method** | **Empirical Percentile Bootstrap** | Primary reported confidence interval: $[\hat{\theta}^*_{0.025}, \hat{\theta}^*_{0.975}]$. Computationally robust, distribution-free, and directly verifiable. |
| **Sensitivity CI Method** | **BCa Bootstrap (Bias-Corrected & Accelerated)** | Secondary sensitivity interval adjusting for median bias ($z_0$) and skewness ($a$). Reported alongside percentile CIs to verify tail stability. |
| **Bootstrap Replicates** | **$B = 2,000$** | High-precision Monte Carlo replicate count providing stable tail percentile estimation at $\alpha = 0.05$. |
| **Random Seed** | **`42`** | Deterministic pseudorandom generator seed ensuring exact numerical reproducibility across environments (matching Phase 8.2 calibration). |
| **Confidence Level** | **95%** ($\alpha = 0.05$) | Nominal two-sided confidence interval covering the 2.5th to 97.5th percentiles of the replicate distribution. |
| **Resampling Unit** | **Physical Engine ID** | Resampling unit is the discrete powerplant asset ($\text{Engine ID} \in \{1, \dots, 100\}$). |
| **Sampling Procedure** | **Sample with Replacement** | Draw $N = 100$ engine IDs with replacement from the 100-engine test fleet. |
| **Resampled Data** | **Retain Complete Trajectory** | Retain all sequential engine-cycle observations of each selected engine intact: $\{(i_k^*, t) \mid t \in \{1, \dots, T_{i_k^*}\}\}$. |
| **Primary Sequential Estimand** | **Engine-Weighted ($\hat{\theta}_{\text{engine}}$)** | Equal $1/N$ weight to each physical engine asset: $\frac{1}{N} \sum_{i=1}^N \left(\frac{1}{T_i} \sum_{t=1}^{T_i} m(e_{i,t})\right)$. |
| **Secondary Sequential Estimand**| **Cycle-Weighted ($\hat{\theta}_{\text{cycle}}$)** | Pooled observation weighting: $\frac{1}{N_{\text{total}}} \sum_{i=1}^N \sum_{t=1}^{T_i} m(e_{i,t})$, reflecting cumulative operating-cycle exposure. |

---

## 3. Authoritative 8-Step Bootstrap Procedure

To ensure exact reproducibility and prevent divergence during future authorized implementation, the Project Owner has codified the mandatory 8-step bootstrap inference procedure:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                        AUTHORITATIVE 8-STEP ENGINE-CLUSTERED BOOTSTRAP PROCEDURE                       │
├────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. Engine Cluster Resampling:                                                                          │
│    From the sequential evaluation population of N = 100 physical engines (containing n = 13,096 total   │
│    sequential engine-cycle observations), draw 100 engine IDs uniformly at random with replacement:   │
│                                  {i_1^*, i_2^*, ..., i_{100}^*}                                        │
│    using pseudorandom seed 42.                                                                         │
│                                                                                                        │
│ 2. Complete Trajectory Retention:                                                                      │
│    For every sampled engine ID i_k^*, retain its complete sequential operating trajectory intact:      │
│                            {(i_k^*, t) | t ∈ {1, ..., T_{i_k^*}}}                                      │
│    where T_{i_k^*} ranges from 31 to 303 engine operating cycles.                                      │
│                                                                                                        │
│ 3. Preservation of Duplicate Engine Clusters:                                                          │
│    When an engine ID is selected multiple times in a bootstrap sample, treat each selection as a       │
│    distinct, independent realization of that engine's trajectory. Trajectories must not be merged      │
│    or deduplicated.                                                                                    │
│                                                                                                        │
│ 4. Independent Dual-Estimand Calculation per Replicate:                                                │
│    For each bootstrap replicate b ∈ {1, ..., 2,000}, independently calculate both sequential           │
│    estimands on the resampled dataset:                                                                 │
│      - Engine-Weighted Replicate:  θ̂_{engine}^{*(b)}                                                   │
│      - Cycle-Weighted Replicate:   θ̂_{cycle}^{*(b)}                                                    │
│                                                                                                        │
│ 5. Shared Resampling Alignment:                                                                        │
│    The exact same underlying engine-level bootstrap resamples {i_{b,1}^*, ..., i_{b,100}^*} must be     │
│    utilized when evaluating and comparing the engine-weighted and cycle-weighted estimands, and when   │
│    contrasting the primary Percentile and sensitivity BCa confidence intervals.                        │
│                                                                                                        │
│ 6. Primary Confidence Interval Construction (Empirical Percentile):                                    │
│    Sort the B = 2,000 bootstrap estimates in ascending order: θ̂_{(1)}^* ≤ θ̂_{(2)}^* ≤ ... ≤ θ̂_{(B)}^*. │
│    Construct the primary 95% confidence interval using the empirical percentiles:                      │
│                            CI_{0.95}^{perc} = [θ̂_{(50)}^*, θ̂_{(1950)}^*]                                │
│    corresponding to the 2.5th and 97.5th percentiles of the replicate distribution.                   │
│                                                                                                        │
│ 7. Sensitivity Confidence Interval Construction (BCa):                                                 │
│    Calculate the bias-correction parameter z_0 and acceleration parameter a (via jackknife influence  │
│    values at the engine-cluster level), and construct the BCa confidence interval:                     │
│                            CI_{0.95}^{BCa} = [θ̂_{(α_1 B)}^*, θ̂_{(α_2 B)}^*]                           │
│    Report BCa intervals as formal sensitivity analyses alongside the primary percentile intervals.     │
│                                                                                                        │
│ 8. Provenance & Environment Recording:                                                                 │
│    The evaluation audit log must record the random-number generator algorithm (e.g., MT19937 or        │
│    NumPy PCG64), software library versions, operating system, seed (42), and exact replicate count     │
│    (B = 2,000) for full cryptographic auditability.                                                    │
└────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

> [!CAUTION]
> **Strict Cluster Resampling Mandate:**  
> Individual engine-cycle observations must **never** be independently resampled. Because sequential observations within an engine trajectory share unobserved hardware characteristics, manufacturing variations, and autocorrelated sensor degradation, treating individual cycles as independent draws violates exchangeability and severely understates estimation uncertainty. Resampling must occur exclusively at the **discrete physical engine level**.

---

## 4. Statistical Rationale, Estimand Concordance, & Sensitivity Framework

### 4.1 Justification for Empirical Percentile as Primary
1. **Computational Stability:** Empirical percentile intervals do not require secondary numerical approximations (such as jackknife derivatives across 100 clusters) that can introduce numerical instability in complex multi-sensor trajectory summaries.
2. **Distribution-Free Bounds:** The empirical percentile method directly reflects the empirical sampling distribution of the test fleet without imposing distributional normality assumptions.
3. **Cross-Phase Alignment:** Using Seed `42` directly aligns Phase 8.6 with the random-state conventions established during Phase 8.2 inductive conformal calibration, ensuring uniform methodological lineage across VANGUARD.

### 4.2 Role of BCa as Sensitivity Analysis
While the percentile bootstrap is robust and standard, non-linear metrics (such as the asymmetric loss ratio $\text{RAIR}$ or threshold-based overestimation rates) may exhibit moderate skewness in finite samples ($N=100$). The BCa interval provides a formal check on tail asymmetry:
- If percentile and BCa intervals are closely aligned, tail symmetry is confirmed.
- If divergence is observed, the degree of skewness is quantitatively characterized and documented in the diagnostic report without invalidating the primary percentile bounds.

### 4.3 Preservation of Small-Cohort Finite Sample Rules
For terminal snapshot evaluations on small sub-cohorts ($N=7, 25, 33$):
- Bootstrap resampling exhibits discrete granularity artifacts (jump discontinuities).
- Therefore, as ratified under Decision B3 (`DEC-8.6-B3-v1` / `ADD-8.6-CI-H2-001`), **exact Clopper–Pearson binomial confidence intervals** must be reported for discrete event counts in small cohorts.
- Clustered bootstrap resampling applies to sequential trajectory metrics across the full $N=100$ fleet ($n=13,096$ observations).

---

## 5. Audit Trail & Resolution of Final Category B Decision

With the approval of Decision B10, **all ten Category B Methodological Decisions (B1 through B10) are now formally approved by the Project Owner**:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                              CATEGORY B DECISION STATUS AUDIT TRAIL (COMPLETE)                         │
├────┬─────────────────────────────┬─────────────────────────────────┬─────────────────┬────────────────┤
│ #  │ Decision Area               │ Approved Standard               │ Formal Record   │ Approval Date  │
├────┼─────────────────────────────┼─────────────────────────────────┼─────────────────┼────────────────┤
│ B1 │ CRIT-8.6.1 Integer Count    │ Strict <= 1 eng (DOR15 <= 6.0%) │ DEC-8.6-B1-v1   │ 2026-11-17     │
│ B2 │ Diagnostic Horizon Focus    │ H3 Primary (N=33), H2 Secondary │ DEC-8.6-B2-v1   │ 2026-11-17     │
│ B3 │ Near-Failure H. & CI Bound  │ H2 Secondary; 1-Sided 95% CP    │ DEC-8.6-B3-v1   │ 2026-11-17     │
│    │                             │ Bound 11.29% (ADD-8.6-CI-H2-001)│                 │                │
│ B4 │ Severe Overest. Grid & Ineq.│ Benchmark τ=15, Sens 30, 50; >  │ DEC-8.6-B4-v1   │ 2026-11-17     │
│ B5 │ Asymmetric Loss Penalty     │ Benchmark κ=5:1, Sens 2:1, 10:1;│ DEC-8.6-B5-v1   │ 2026-11-17     │
│    │                             │ Linear Loss L_κ; Heuristic Wts  │                 │                │
│ B6 │ Sequential Estimand Primacy │ Primary Engine-Weighted;        │ DEC-8.6-B6-v1   │ 2026-11-17     │
│    │                             │ Secondary Cycle-Weighted; Dual  │                 │                │
│ B7 │ Epistemic Study Status      │ Retrospective Diagnostic Eval.  │ DEC-8.6-B7-v1   │ 2026-11-17     │
│    │                             │ (ADD-8.6-EPIST-001, CORR-001)   │                 │                │
│ B8 │ Exploratory Diagnostic Gates│ FSR10 Exploratory; RAIR Descr.; │ DEC-8.6-B8-v1   │ 2026-11-17     │
│    │                             │ Zero New Acceptance Gates       │                 │                │
│ B9 │ CRIT-8.6.3 NASA Ranking     │ Option B: Cumulative Sequential;│ DEC-8.6-B9-v2   │ 2026-11-18     │
│    │                             │ Boundary Ties to Owner (REC-001)│                 │                │
│ B10│ Sequential Bootstrap CI &   │ Option A: Percentile Primary;   │ DEC-8.6-B10-v1  │ 2026-11-28     │
│    │ Random Seed                 │ BCa Sensitivity; B=2000, Seed 42│ (THIS RECORD)   │                │
└────┴─────────────────────────────┴─────────────────────────────────┴─────────────────┴────────────────┘
```

**Status Summary:** There are zero remaining unresolved Category B decisions. All methodological questions submitted to the Project Owner have been adjudicated.

---

## 6. Preservation of Approved Preceding Decisions

Decision B10 operates in strict harmony with all previously approved Project Owner determinations:
1. **Decision B6 Integration:** Decision B6 formally approved the engine-clustered resampling requirement and estimand dual-reporting. Decision B10 fulfills the reservation specified in `DEC-8.6-B6-v1` (§3.2) by establishing the confidence interval method (Percentile primary, BCa sensitivity) and the fixed random seed (42).
2. **Decision B9 Integration:** The cumulative sequential NASA ranking ($S_i^{\text{cum}} = \sum s(e_{i,t})$) and top-3 forensic audit mandate are preserved without modification.
3. **Decisions B1–B5, B7–B8 Invariance:** All previous horizons, loss formulations, diagnostic gating rules, and epistemic boundaries remain strictly untouched.

---

## 7. Governance Boundaries & Prohibitions

In accordance with strict VANGUARD research integrity guidelines:
- **Preregistration Immutability:** The frozen Phase 8.0 preregistration (`reports/phase8/phase8_0_acceptance_criteria.md`, SHA-256: `f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c`) remains byte-for-byte unmodified.
- **Zero New Acceptance Gates:** Decision B10 introduces zero new acceptance criteria or gating thresholds.
- **Protocol Consolidation Required:** The resolution of Decision B10 resolves all Category B decisions; however, it does **not** constitute final consolidated protocol sign-off or authorization for execution.
- **Execution Embargo Active:** Zero experimental code implementation (`src/vanguard/phase8/phase8_6_failure_risk.py` does not exist), zero model inference, zero prediction generation, zero metric calculation, zero bootstrap resampling execution, and zero model retraining or recalibration occurred.
- **Phase 9 Inactive:** Phase 9 remains completely inactive.
- **Execution Authorization Withheld:** Authorization for Phase 8.6 implementation and experimental execution is **NOT GRANTED**.

---

## 8. Official Decision Status Sign-Off Block

- **Decision ID:** `DEC-8.6-B10-v1`
- **Status:** **`OWNER APPROVED — OPTION A`**
- **Approved CI Standard:** Empirical Percentile Bootstrap (Primary) with BCa Bootstrap (Sensitivity)
- **Replicate Count:** $B = 2,000$ engine-clustered bootstrap iterations
- **Random Seed:** `42`
- **Resampling Unit:** Physical engine ID (complete trajectory retention; cycle-level resampling prohibited)
- **Category B Completion Status:** **10 of 10 DECISIONS APPROVED (100% RESOLVED)**
- **Milestone Status:** **`PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW / EXECUTION NOT AUTHORIZED`**
- **Execution Authorization:** **NOT GRANTED**
- **Execution Embargo:** **STRICTLY ACTIVE**
