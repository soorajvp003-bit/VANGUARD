# VANGUARD Phase 8.6 — Project Owner Decision Register & Methodological Gating
## Governance Review, Preregistration Decisions, and Owner Sign-Off Form

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v1.md`  
**Date:** November 8, 2026 (2026-11-08)  
**Author / Governance Lead:** Senior Research Scientist, Predictive Maintenance Engineer, Statistical Methodologist, and Independent Research Governance Auditor  
**Document Status:** **PENDING PROJECT OWNER REVIEW AND APPROVAL**  
**Execution Gate:** **PHASE 8.6 IMPLEMENTATION IS NOT AUTHORIZED UNTIL THIS REGISTER IS SIGNED**

---

## 1. Purpose of the Decision Register

This Decision Register serves as the formal governance mechanism for the Project Owner to review, evaluate, and formally approve the methodological design, parameter choices, and evaluation standards for **Phase 8.6 (Failure Risk Analysis & Asymmetric Loss)**.

To maintain strict scientific transparency, decisions are structured into three distinct categories:
* **Category A:** Decisions supported by existing, locked project documentation (Phase 8.0 Preregistration).
* **Category B:** Proposed methodological decisions requiring explicit Project Owner review and approval.
* **Category C:** Unresolved technical questions and limitations requiring ongoing research tracking.

---

## 2. Category A: Decisions Supported by Existing Project Documentation

These parameters and constraints are already locked by the Phase 8.0 Master Plan and cannot be altered without violating project continuity:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                               CATEGORY A: EXISTING LOCKED PROJECT DECISIONS                            │
├────┬─────────────────────────────┬─────────────────────────────────┬──────────────────────────────────┤
│ #  │ Decision Area               │ Locked Specification            │ Governing Source Document        │
├────┼─────────────────────────────┼─────────────────────────────────┼──────────────────────────────────┤
│ A1 │ Frozen Champion Pipeline    │ final_xgboost_pipeline.joblib   │ Phase 7 Final Model Registry;    │
│    │                             │ (SHA-256: 9a440c6c... matching) │ reports/phase8/phase8_0_accep... │
├────┼─────────────────────────────┼─────────────────────────────────┼──────────────────────────────────┤
│ A2 │ Frozen Conformal Calibrator │ phase8_2_conformal_calibrator   │ Phase 8.2 Final Verification;    │
│    │                             │ (SHA-256: d9ed1aa5... matching) │ models/phase8/auxiliary/         │
├────┼─────────────────────────────┼─────────────────────────────────┼──────────────────────────────────┤
│ A3 │ Core Research Hypothesis H6 │ Dangerous overestimation rate   │ reports/phase8/phase8_0_research_│
│    │                             │ in late life (y <= 50) <= 6.0%  │ questions_and_hypotheses.md      │
├────┼─────────────────────────────┼─────────────────────────────────┼──────────────────────────────────┤
│ A4 │ Gate 8.6 Primary Criterion  │ CRIT-8.6.1: DOR_15(y<=50)<=6.0% │ reports/phase8/phase8_0_acceptan_│
│    │                             │ (<= 2 of 33 terminal engines)   │ ce_criteria.md (Gate 8.6)        │
├────┼─────────────────────────────┼─────────────────────────────────┼──────────────────────────────────┤
│ A5 │ Conformal Safety Criterion  │ CRIT-8.6.2: UBBF_0.95(y<=30)=0% │ reports/phase8/phase8_0_acceptan_│
│    │                             │ (Zero engines breach lower bnd) │ ce_criteria.md (Gate 8.6)        │
├────┼─────────────────────────────┼─────────────────────────────────┼──────────────────────────────────┤
│ A6 │ Outlier Forensics Mandate   │ CRIT-8.6.3: Top-3 NASA penalty  │ reports/phase8/phase8_0_acceptan_│
│    │                             │ engines fully audited           │ ce_criteria.md (Gate 8.6)        │
└────┴─────────────────────────────┴─────────────────────────────────┴──────────────────────────────────┘
```

---

## 3. Category B: Proposed Methodological Decisions Requiring Project Owner Approval

The following eight critical decisions are formally submitted to the Project Owner for review, adjustment, or approval:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                           CATEGORY B: DECISIONS REQUIRING PROJECT OWNER APPROVAL                       │
├────┬─────────────────────────────┬───────────────────────────────────────┬─────────────────────────────┤
│ #  │ Decision Focus              │ Proposed Methodological Recommendation│ Owner Determination         │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B1 │ Primary Critical Horizon    │ Adopt Horizon H3 (y <= 50 cycles)     │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ Reason: N=33 provides adequate power. │ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B2 │ Secondary Critical Horizon  │ Adopt Horizon H2 (y <= 30 cycles)     │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ Reason: N=25 aligns with UBBF and S1+2│ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B3 │ Severe Overest. Tolerance   │ Primary: τ = 15 cycles (CRIT-8.6.1)   │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ Sensitivity: τ = 30 and 50 cycles     │ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B4 │ Primary Penalty Ratio       │ Primary: κ = 5:1 (over:under)         │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ Sensitivity: 2:1 and 10:1             │ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B5 │ Primary Evaluation Pop.     │ Primary: Terminal Snapshots (N=100)   │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ Secondary: Sequential Cycles (13,096) │ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B6 │ Epistemic Study Status      │ Designate Phase 8.6 as Retrospective  │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ Exploratory / Diagnostic Validation   │ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B7 │ Proposed Exploratory Gates  │ Adopt CRIT-8.6.4 (FSR_10 = 0.0%) and  │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ CRIT-8.6.5 (RAIR_2,5:1 <= 3.50)       │ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B8 │ Future Independent Strategy │ Preregister Phase 9 Transfer Study on │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ C-MAPSS FD003 as external confirmation│ [ ] MODIFICATION REQUESTED  │
└────┴─────────────────────────────┴───────────────────────────────────────┴─────────────────────────────┘
```

### Detailed Rationale for Proposed Decisions:

* **Decision B1 & B2 (Critical Horizons $H_3$ vs $H_2$ vs $H_1$):**
  - Horizon $H_1$ ($y \le 10$) comprises only $N=7$ engines ($7.0\%$ of fleet). With $N=7$, a single misclassification yields an error rate of $14.3\%$, making it statistically underpowered for a $6.0\%$ gate threshold.
  - Horizon $H_3$ ($y \le 50$) comprises $N=33$ engines ($33.0\%$ of fleet). An error rate of $\le 2/33 = 6.06\%$ is statistically testable and matches the Phase 7 benchmark.
  - *Recommendation:* $H_3$ ($y \le 50$) as primary confirmatory horizon; $H_2$ ($y \le 30$) as secondary operational horizon; $H_1$ ($y \le 10$) as exploratory diagnostic horizon.

* **Decision B4 (Primary Asymmetric Penalty Ratio $\kappa = 5:1$):**
  - Commercial aviation engine maintenance data indicates that the direct cost and disruption multiplier of an unscheduled line engine replacement versus a planned shop visit ranges from $4\times$ to $6\times$.
  - Setting $\kappa = 5:1$ reflects authentic operational economics without relying on post-hoc tuning.

* **Decision B5 (Primary Evaluation Population):**
  - Confirmatory gate decisions must be anchored on **Terminal Snapshots ($N=100$)**, where each engine provides exactly one independent terminal prediction.
  - Sequential cycle evaluations ($N=13,096$) must be treated as repeated measures and evaluated via engine-level clustered bootstrap to assess intra-trajectory hazard accumulation.

* **Decision B6 (Epistemic Status of Phase 8.6):**
  - Because test labels were unsealed during Phase 8.5, Phase 8.6 is strictly an **exploratory retrospective diagnostic evaluation**.
  - Formally labeling it as such upholds scientific integrity and prevents false claims of blind holdout validation.

* **Decision B8 (Independent Validation Strategy):**
  - Because all 100 training engines and all 100 test engines of FD001 have been exposed, no unexamined FD001 data exists.
  - A separate, future validation protocol using single-operating-condition engines from C-MAPSS FD003 is recommended for independent confirmation.

---

## 4. Category C: Unresolved Technical & Research Questions

The following engineering questions are documented for ongoing research tracking:

1. **Question C1: Conformal Lower Bound Conservatism at Low RUL:**
   - The Phase 8.2 conformal non-conformity quantile ($\hat{q}_{0.95} = 20.04\text{ cycles}$) was fitted globally.
   - For an engine with true RUL $y=5$ and point prediction $\hat{y}=5$, the unclipped lower bound is $\hat{L}_{0.05} = 5 - 20.04 = -15.04\text{ c}$, which is clipped to $0.0\text{ c}$.
   - Does zero-clipping at low RUL mask underlying prediction variance? (Phase 8.6 will compute raw unclipped bounds to evaluate this).
2. **Question C2: Asymmetric Loss Calibration vs Post-Hoc Thresholding:**
   - Can asymmetric loss be mitigated in operational deployment simply by subtracting a safety margin (e.g., predicting $\hat{y} - 5\text{ cycles}$ near failure), or does asymmetric loss require retrained objective functions? (Phase 8.6 will investigate threshold offsets analytically).
3. **Question C3: Integration of Temporal Smoothing for Flight-Line Dispatch:**
   - Phase 8.5 established that unsmoothed predictions should not be used directly in flight-line dispatch due to early-life jitter (145 jumps in Stage 5).
   - How does temporal smoothing (e.g. exponential moving average or Kalman filtering) affect late-life hazard rates? (Documented for post-8.6 operational envelope design).

---

## 5. Formal Project Owner Sign-Off Block

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        PHASE 8.6 PROTOCOL APPROVAL GATING                              │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Project Owner Authority:       [ PENDING REVIEW ]                                      │
│ Role / Title:                  Project Owner / Principal Research Authority            │
│ Date of Decision:              [ PENDING REVIEW ]                                      │
│ Authentication Mode:           Explicit approval communicated via conversation session │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ DECISION ON PHASE 8.6 PROTOCOL:                                                        │
│ [ ] APPROVED AS SUBMITTED (Authorize Phase 8.6 implementation and execution)           │
│ [ ] APPROVED WITH MODIFICATIONS (Implement specified adjustments before execution)    │
│ [ ] REJECTED / REVISE PROTOCOL (Require further methodological adjustments)            │
│                                                                                        │
│ EXECUTION AUTHORIZATION:                                                               │
│ [ ] IMPLEMENTATION & EXECUTION AUTHORIZED                                              │
│ [X] NOT AUTHORIZED (Planning and protocol definition phase only)                       │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

*Note:* In accordance with the execution gate, Phase 8.6 implementation code and experimental execution remain **STRICTLY PROHIBITED** until the Project Owner explicitly checks "IMPLEMENTATION & EXECUTION AUTHORIZED".
