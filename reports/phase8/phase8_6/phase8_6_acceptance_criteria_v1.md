# VANGUARD Phase 8.6 — Preregistered Acceptance Criteria & Gate Specifications
## Formal Decision Rules, Thresholds, and Gate Evaluation Standards

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_acceptance_criteria_v1.md`  
**Date:** November 8, 2026 (2026-11-08)  
**Author / Governance Lead:** Senior Research Scientist, Predictive Maintenance Engineer, Statistical Methodologist, and Independent Research Governance Auditor  
**Status:** **PROPOSED PREREGISTERED CRITERIA / AWAITING PROJECT OWNER REVIEW AND APPROVAL**

---

## 1. Purpose and Gate Authority

This specification establishes the formal preregistered acceptance criteria, statistical thresholds, and gate evaluation decision rules for **Stage Gate 8.6 (Failure Risk Analysis & Asymmetric Loss)** of Project VANGUARD.

In accordance with strict scientific integrity governance:
1. **Preregistration Lock:** All acceptance criteria, mathematical thresholds, and sample sizes defined in this document are established prior to any code implementation or experimental execution.
2. **Prohibition of Goalpost Moving:** No threshold, cohort boundary, or decision rule may be altered, relaxed, or discarded based on experimental outcomes.
3. **Preservation of Upstream Negative Findings:** Upstream failures from Phase 8.5 (the failure of MedAE progression `CRIT-8.5.1` and hypothesis `RQ5-H5`) remain permanently recorded as failed. Phase 8.6 cannot retroactively cure or overturn these failures.
4. **Epistemic Classification:** Criteria are explicitly bifurcated into **Confirmatory Criteria** (locked by historical Phase 8.0 preregistration) and **Exploratory Diagnostic Criteria** (formulated specifically for Phase 8.6 operational risk assessment).

---

## 2. Gate 8.6 Acceptance Criteria Registry

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                STAGE GATE 8.6 ACCEPTANCE CRITERIA MATRIX                                │
├────────────┬──────────────┬───────────────────────────────────────────┬──────────────┬──────────────────┤
│ Identifier │ Type         │ Formal Metric & Threshold Requirement     │ Target Pop.  │ Pre-req / Source │
├────────────┼──────────────┼───────────────────────────────────────────┼──────────────┼──────────────────┤
│ CRIT-8.6.1 │ Confirmatory │ DOR_15(y <= 50) <= 6.0% (<= 2 / 33 eng)   │ Terminal N=33│ Phase 8.0 Locked │
├────────────┼──────────────┼───────────────────────────────────────────┼──────────────┼──────────────────┤
│ CRIT-8.6.2 │ Confirmatory │ UBBF_0.95(y <= 30) = 0.0% (0 / 25 breach) │ Terminal N=25│ Phase 8.0 Locked │
├────────────┼──────────────┼───────────────────────────────────────────┼──────────────┼──────────────────┤
│ CRIT-8.6.3 │ Exploratory  │ Comprehensive root-cause multi-sensor     │ Top-3 NASA   │ Phase 8.0 Locked │
│            │ Forensic     │ trajectory audit for top-3 outlier engines│ Penalty Eng. │                  │
├────────────┼──────────────┼───────────────────────────────────────────┼──────────────┼──────────────────┤
│ CRIT-8.6.4 │ Exploratory  │ Emergency Grounding False-Safe Zero       │ Terminal N=7 │ Proposed Phase   │
│            │ Safety       │ Tolerance: FSR(h=10) = 0.0% (0 / 7 miss)  │ & Seq n=17   │ 8.6 Safety Gate  │
├────────────┼──────────────┼───────────────────────────────────────────┼──────────────┼──────────────────┤
│ CRIT-8.6.5 │ Exploratory  │ Asymmetric Loss Inflation Ratio (5:1):    │ Terminal N=33│ Proposed Phase   │
│            │ Economic     │ RAIR_2,5:1(y <= 50) <= 3.50               │ (Late Life)  │ 8.6 Risk Gate    │
├────────────┼──────────────┼───────────────────────────────────────────┼──────────────┼──────────────────┤
│ INT-8.6.1  │ Integrity    │ 100% SHA-256 byte match across all 6      │ 6 Protected  │ Mandatory Audit  │
│            │ (Hardware)   │ designated protected repository artifacts │ Assets       │ Protocol         │
├────────────┼──────────────┼───────────────────────────────────────────┼──────────────┼──────────────────┤
│ INT-8.6.2  │ Integrity    │ Engine-clustered bootstrap resampling     │ Fleet N=100  │ Mandatory Audit  │
│            │ (Statistical)│ executed with B >= 2,000 and seed = 42    │ Trajectories │ Protocol         │
├────────────┼──────────────┼───────────────────────────────────────────┼──────────────┼──────────────────┤
│ INT-8.6.3  │ Integrity    │ Independent recalculation verification    │ All Reported │ Mandatory Audit  │
│            │ (Numerical)  │ matches reported values with 0.000000 err │ Metrics      │ Protocol         │
└────────────┴──────────────┴───────────────────────────────────────────┴──────────────┴──────────────────┘
```

---

## 3. Detailed Specification of Confirmatory Criteria

### 3.1 `CRIT-8.6.1`: Late-Life Dangerous Overestimation Rate ($\text{DOR}_{15}$)
* **Formal Requirement:**
  $$\text{DOR}_{15}(\text{Late Life}) = \frac{\sum_{i=1}^{100} \mathbb{I}(y_i \le 50 \;\land\; \hat{y}_i - y_i > 15)}{\sum_{i=1}^{100} \mathbb{I}(y_i \le 50)} \le 6.0\%$$
* **Evaluation Population:** Official test terminal snapshots in Stages 1, 2, and 3 ($y_i \le 50\text{ cycles}$), comprising exactly $N = 33\text{ engines}$ ($7 + 18 + 8$).
* **Exact Integer Threshold:**
  $$\text{Count}(y_i \le 50 \;\land\; \hat{y}_i - y_i > 15) \le 2 \text{ engines}$$
  *(Note: $2 / 33 = 6.06\% \approx 6.0\%$; $3 / 33 = 9.09\% > 6.0\%$. Therefore, exactly $\le 2$ engines are permitted to exhibit overestimation $> 15\text{ cycles}$).*
* **Statistical Uncertainty Standard:** Report both the exact Clopper-Pearson 95% binomial confidence interval and the 95% engine-clustered bootstrap interval.
* **Disposition:** **MANDATORY CONFIRMATORY GATE CRITERION**. A count of $\ge 3$ engines constitutes a formal gate failure.

---

### 3.2 `CRIT-8.6.2`: Conformal Upper Bound Breach Near Failure ($\text{UBBF}_{0.95}$)
* **Formal Requirement:**
  $$\text{UBBF}_{0.95}(y \le 30) = \frac{\sum_{i=1}^{100} \mathbb{I}(y_i < \hat{L}_{i,0.05} \;\land\; y_i \le 30)}{\sum_{i=1}^{100} \mathbb{I}(y_i \le 30)} = 0.0\%$$
* **Evaluation Population:** Official test terminal snapshots in Stages 1 and 2 ($y_i \le 30\text{ cycles}$), comprising exactly $N = 25\text{ engines}$ ($7 + 18$).
* **Exact Integer Threshold:** Exactly **zero engines** ($0 / 25$) may suffer a failure where actual ground truth RUL is strictly less than the lower bound of the 95% conformal prediction interval $\hat{L}_{i,0.05} = \max(0, \hat{y}_i - 20.0386\text{ cycles})$.
* **Operational Rationale:** If an operator plans conservative grounding based on the 95% lower bound, an engine that fails before reaching that lower bound represents an uncontained safety breach.
* **Disposition:** **MANDATORY CONFIRMATORY GATE CRITERION**. Any breach ($k \ge 1$) constitutes an immediate gate failure.

---

### 3.3 `CRIT-8.6.3`: Outlier Engine Multi-Sensor Trajectory Forensics
* **Formal Requirement:**
  The top-3 engines contributing the largest share of the fleet-wide NASA asymmetric scoring penalty ($S$) must undergo an exhaustive, documented forensic trajectory audit.
* **Minimum Required Forensic Audit Elements:**
  1. Engine ID, actual RUL $y_i$, predicted RUL $\hat{y}_i$, residual error $e_i$, and total NASA penalty contribution.
  2. Complete cycle-by-cycle trajectory plot displaying predicted RUL vs ground truth RUL and 90%/95% conformal bounds.
  3. Sensor trajectory trace across key physical channels (T24: LPC outlet temp, T30: HPC outlet temp, T50: LPT outlet temp, P30: HPC outlet pressure, Ps30: static pressure, Nf: physical fan speed, Nc: physical core speed).
  4. Root-cause categorization: Determine whether the catastrophic penalty was driven by:
     - Uncharacteristic baseline sensor drift (sensor bias).
     - Rapid late-life accelerated degradation.
     - Early-life plateau target-capping artifact ($y > 100\text{ c}$).
     - Extreme decision-tree threshold toggling.
* **Disposition:** **MANDATORY FORENSIC EXPLORATORY CRITERION**. Required for closure documentation.

---

## 4. Detailed Specification of Proposed Exploratory Criteria

### 4.1 `CRIT-8.6.4`: Emergency Grounding False-Safe Zero Tolerance ($\text{FSR}_{10}$)
* **Formal Requirement:**
  $$\text{FSR}(h = 10\text{ c}) = \frac{\sum_{i=1}^{100} \mathbb{I}(y_i \le 10 \;\land\; \hat{y}_i > 10)}{\sum_{i=1}^{100} \mathbb{I}(y_i \le 10)} = 0.0\%$$
* **Evaluation Population:** Official test terminal snapshots in Stage 1 ($y_i \le 10\text{ cycles}$), comprising exactly $N = 7\text{ engines}$.
* **Exact Integer Threshold:** Exactly **zero engines** ($0 / 7$) with true RUL $\le 10\text{ cycles}$ may be predicted as having RUL $> 10\text{ cycles}$.
* **Sequential Corroboration:** Across the $n = 17$ sequential cycles with true RUL $\le 10\text{ cycles}$, count of predictions $\hat{y}_{i,t} > 10\text{ cycles}$ must be documented and evaluated.
* **Disposition:** **EXPLORATORY SAFETY CRITERION** (Awaiting Project Owner formal endorsement).

---

### 4.2 `CRIT-8.6.5`: Late-Life Asymmetric Loss Inflation Ratio ($\text{RAIR}_{2,5:1}$)
* **Formal Requirement:**
  $$\text{RAIR}_{2,5:1}(\text{Late Life}) = \frac{\overline{L}_{2,5:1}(y \le 50)}{\overline{L}_{2,1.0}(y \le 50)} \le 3.50$$
* **Evaluation Population:** Official test terminal snapshots in Stages 1, 2, and 3 ($y_i \le 50\text{ cycles}$, $N=33$).
* **Operational Rationale:** Under a 5:1 overestimation penalty ($\kappa = 5.0$), an un-penalized symmetric loss would yield $\text{RAIR} \approx 3.0$ if errors were evenly distributed. A ratio $\le 3.50$ confirms that late-life errors are not disproportionately dominated by positive overestimations.
* **Disposition:** **EXPLORATORY RISK BENCHMARK**.

---

## 5. Stage Gate 8.6 Evaluation & Decision Rules

Upon future experimental execution and audit, Stage Gate 8.6 will render one of three formal dispositions:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                              STAGE GATE 8.6 DECISION LOGIC                             │
├──────────────────────────┬─────────────────────────────────────────────────────────────┤
│ Gate Outcome             │ Decision Criteria & Governance Action                       │
├──────────────────────────┼─────────────────────────────────────────────────────────────┤
│ FULLY PASSED             │ • All three Confirmatory Criteria (CRIT-8.6.1, 8.6.2, 8.6.3)│
│ (Unconditional Pass)     │   PASS decisively.                                          │
│                          │ • All Integrity Criteria (INT-8.6.1, 8.6.2, 8.6.3) PASS.    │
│                          │ • Action: Authorized to draft Phase 8.7 protocol.           │
├──────────────────────────┼─────────────────────────────────────────────────────────────┤
│ CONDITIONALLY PASSED     │ • Primary confirmatory criteria PASS, but exploratory safety│
│ (Passed with Quals)      │   criteria (e.g. CRIT-8.6.4 or 8.6.5) reveal actionable     │
│                          │   operational limitations (e.g. FSR > 0% in sequential run).│
│                          │ • Action: Requires Project Owner formal review,             │
│                          │   qualification acknowledgment, and conditional sign-off.   │
├──────────────────────────┼─────────────────────────────────────────────────────────────┤
│ GATE FAILED              │ • Either CRIT-8.6.1 (DOR_15 > 6.0%) or CRIT-8.6.2           │
│ (Rejection / Retraining) │   (UBBF_0.95 > 0.0%) FAILS.                                 │
│                          │ • Action: Phase 8.7 progression is STRICTLY BLOCKED.        │
│                          │   Mandatory issue of Failure Notice and recommendation for  │
│                          │   asymmetric loss retraining in Phase 9.                    │
└──────────────────────────┴─────────────────────────────────────────────────────────────┘
```

These preregistered decision rules ensure that Phase 8.6 will produce an unambiguous, statistically defensible outcome.
