# VANGUARD Phase 8.6 — Project Owner Decision Register & Methodological Gating (v2)
## Independent Governance Audit, Preregistration Reconciliations, and Methodological Decision Matrix

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v2.md`  
**Date:** November 8, 2026 (2026-11-08)  
**Predecessor Document:** [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v1.md) (Preserved unchanged as historical evidence)  
**Lead Auditor & Methodologist:** Senior Research Scientist, Predictive Maintenance Engineer, Statistical Methodologist, and Independent Research Governance Auditor  
**Document Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Gate:** **IMPLEMENTATION AND EXPERIMENTAL EXECUTION REMAIN STRICTLY UNAUTHORIZED**

---

## 1. Executive Summary & Purpose of Revision v2

This document delivers Revision v2 of the **Phase 8.6 Project Owner Decision Register**, incorporating seven mandatory statistical, operational, and data-governance corrections.

The primary purposes of Revision v2 are:
1. **Reconcile the discrete integer threshold of `CRIT-8.6.1`:** Formally correct the allowable engine count under a strict $\le 6.0\%$ threshold for the $N=33$ late-life terminal test cohort ($2/33 = 6.0606\% > 6.0\%$, meaning at most $k=1$ engine satisfies $\le 6.0\%$).
2. **Qualify statistical power in late-life horizons:** Disclose the finite-sample limitations and attainable confidence bounds of $N=33$, $N=25$, and $N=7$ terminal cohorts rather than asserting that $N=33$ provides adequate statistical power.
3. **Formalize comprehensive mathematical definitions:** Provide exact formulas, numerators, denominators, units of analysis, risk directions, and uncertainty methods for all eight core metrics.
4. **Clarify the asymmetric loss domain rationale:** Clarify that commercial aviation maintenance cost multipliers provide an illustrative operational heuristic rather than an econometric proof of a $5:1$ squared loss penalty ratio.
5. **Deconstruct the conformal lower-bound safety metric (`UBBF`):** Clarify the physical and mathematical distinction between raw analytical lower bounds, zero-clipped bounds, and two-sided interval miscoverage.
6. **Bifurcate decision categories:** Clearly delineate decisions that can be approved immediately from those contingent on post-execution evidence.
7. **Document the prospective Phase 9 transfer strategy:** Formally record C-MAPSS FD003 as a prospective transfer study requiring a separate protocol and data-isolation audit, affirming that Phase 9 has not commenced.

---

## 2. Category A: Existing Locked Phase 8.0 Decisions & Authoritative Reconciliations

The following baseline parameters and constraints are locked by the frozen Phase 8.0 Preregistration ([`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md)):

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
│ A5 │ Conformal Safety Criterion  │ CRIT-8.6.2: UBBF_0.95(y<=30)=0% │ reports/phase8/phase8_0_acceptan_  │
│    │                             │ (Zero engines breach lower bnd) │ ce_criteria.md (Gate 8.6)          │
├────┼─────────────────────────────┼─────────────────────────────────┼────────────────────────────────────┤
│ A6 │ Outlier Forensics Mandate   │ CRIT-8.6.3: Top-3 NASA penalty  │ reports/phase8/phase8_0_acceptan_  │
│    │                             │ engines audited cycle-by-cycle  │ ce_criteria.md (Gate 8.6)          │
└────┴─────────────────────────────┴─────────────────────────────────┴────────────────────────────────────┘
```

### 2.1 Authoritative Reconciliation: Discrete Threshold of `CRIT-8.6.1`
In `reports/phase8/phase8_0_acceptance_criteria.md`, `CRIT-8.6.1` was preregistered as:
$$\text{DOR}_{15}(\text{Late Life}) \le 6.0\% \quad (\le 2 \text{ engines of } 33)$$

A rigorous mathematical examination reveals an internal tension between the percentage threshold and the parenthetical engine count:
* The late-life terminal evaluation cohort ($y_i \le 50\text{ cycles}$) comprises exactly $N = 33\text{ engines}$ ($7 \text{ in Stage 1} + 18 \text{ in Stage 2} + 8 \text{ in Stage 3}$).
* Evaluating discrete integer counts $k \in \{0, 1, 2, 3\}$ yields:
  * $k = 0 \implies \frac{0}{33} = 0.0000\% \le 6.0\%$ (**PASSES**)
  * $k = 1 \implies \frac{1}{33} = 3.0303\% \le 6.0\%$ (**PASSES**)
  * $k = 2 \implies \frac{2}{33} = 6.0606\% > 6.0\%$ (**FAILS strictly**)
  * $k = 3 \implies \frac{3}{33} = 9.0909\% > 6.0\%$ (**FAILS**)

**Auditor Reconciliation Finding:**
The parenthetical shorthand in Phase 8.0 `(\le 2 \text{ engines of } 33)` assumed loose visual rounding ($6.06\% \approx 6.0\%$). However, under strict unrounded floating-point execution, **two engines violate the $\le 6.0\%$ threshold**.

To uphold governance integrity without silently mutating locked criteria, Decision B1 submits this reconciliation to the Project Owner:
* **Option 1 (Strict Floating-Point Standard):** Require $\text{DOR}_{15} \le 6.0000\%$, permitting **at most 1 engine** ($k \le 1$).
* **Option 2 (Historical Parenthetical Intent):** Allow $k \le 2$ engines, explicitly documenting that the operational threshold is $\le 6.06\%$ ($2/33$).

---

## 3. Statistical Power & Small-Sample Limitation Analysis

The protocol must not assert that $N=33$ automatically provides "adequate statistical power." In small-sample prognostics, sample sizes impose hard limits on attainable precision:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                              SMALL-SAMPLE STATISTICAL POWER & ATTAINABLE PRECISION                     │
├─────────┬─────────────┬─────────────┬────────────────┬─────────────────────────────────────────────────┤
│ Horizon │ Sample Size │ Granularity │ Exact 95% CI   │ Methodological & Statistical Limitation         │
│         │ (Engines)   │ (1 / N)     │ (at k = 0)     │                                                 │
├─────────┼─────────────┼─────────────┼────────────────┼─────────────────────────────────────────────────┤
│ H1      │ N = 7       │ 14.29%      │ [0.00%, 40.96%]│ SEVERELY UNDERPOWERED. Single failure = 14.29%. │
│ (y<=10) │ (Stage 1)   │ per unit    │                │ Cannot rule out population failure rates > 40%. │
├─────────┼─────────────┼─────────────┼────────────────┼─────────────────────────────────────────────────┤
│ H2      │ N = 25      │ 4.00%       │ [0.00%, 13.72%]│ MODERATE POWER. Granularity: 4.0% per unit.     │
│ (y<=30) │ (Stages 1+2)│ per unit    │                │ Zero observed failures yields upper bound 13.7%.│
├─────────┼─────────────┼─────────────┼────────────────┼─────────────────────────────────────────────────┤
│ H3      │ N = 33      │ 3.03%       │ [0.00%, 10.58%]│ LIMITED POWER FOR 6.0% TEST. Even with zero     │
│ (y<=50) │ (Stages 1-3)│ per unit    │                │ errors (k=0), upper 95% CI (10.58%) exceeds 6.0%│
└─────────┴─────────────┴─────────────┴────────────────┴─────────────────────────────────────────────────┘
```

### Key Statistical Limitations:
1. **Confidence Interval Infeasibility for $H_0$ Rejection:**  
   Because the upper bound of the exact 95% Clopper-Pearson confidence interval for $N=33$ at $k=0$ is $10.58\%$, it is mathematically impossible to reject a null hypothesis of $p > 6.0\%$ at significance level $\alpha = 0.05$ based on the confidence interval excluding the null.
2. **Sample Point Estimate Evaluation:**  
   Consequently, `CRIT-8.6.1` is strictly an **empirical sample criterion** ($k/33 \le 6.0\%$), rather than a formal hypothesis test with $80\%$ statistical power.
3. **Mandatory Dual Reporting:**  
   All binomial rates in Phase 8.6 must report both:
   * Point sample proportion: $\hat{p} = k / N$.
   * Exact Clopper-Pearson 95% confidence intervals derived from the Beta distribution:
     $$\text{CI} = \left[ B\left(\frac{\alpha}{2}; k, N-k+1\right), B\left(1-\frac{\alpha}{2}; k+1, N-k\right) \right]$$
4. **Unit of Analysis:**  
   For all terminal analyses, the unit of analysis is strictly the **physical engine unit** ($N=100$), ensuring independent observations. For sequential analyses ($N=13,096$), engine-clustered resampling must be applied.

---

## 4. Complete Mathematical Metric Specifications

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
│ 2  │ OR         │ (1/N) ∑ 𝕀(e_i > 0)          │ Total population N (100 or     │ >50% = Unconservative │
│    │            │                             │ 13,096). Unit: Engine or Cycle │ <50% = Conservative   │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 3  │ SOR_τ      │ (1/N) ∑ 𝕀(e_i > τ)          │ Total population N.            │ Higher = Elevated     │
│    │            │ for τ ∈ {15, 30, 50}        │ Unit: Engine or Cycle          │ Tail Risk             │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 4  │ DOR(h, τ)  │ ∑ 𝕀(e_i > τ ∧ y_i <= h)     │ N_h = ∑ 𝕀(y_i <= h)            │ Higher = Increased    │
│    │            │ ─────────────────────────── │ Unit: Physical Engine Unit     │ Horizon Hazard        │
│    │            │           N_h               │                                │                       │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 5  │ FSR_10     │ ∑ 𝕀(ŷ_i > 10 ∧ y_i <= 10)   │ N_10 = ∑ 𝕀(y_i <= 10) = 7      │ Higher = Catastrophic │
│    │            │ ─────────────────────────── │ Unit: Physical Engine Unit     │ (Missed Grounding)    │
│    │            │           N_10              │                                │                       │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 6  │ FSR_30     │ ∑ 𝕀(ŷ_i > 30 ∧ y_i <= 30)   │ N_30 = ∑ 𝕀(y_i <= 30) = 25     │ Higher = Operational  │
│    │            │ ─────────────────────────── │ Unit: Physical Engine Unit     │ (Missed Maintenance)  │
│    │            │           N_30              │                                │                       │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 7  │ UBBF_0.95  │ ∑ 𝕀(y_i < L̂_i,0.05 ∧ y_i<=30)│ N_30 = ∑ 𝕀(y_i <= 30) = 25     │ Higher = Conformal    │
│    │            │ ─────────────────────────── │ Unit: Physical Engine Unit     │ Bound Failure         │
│    │            │           N_30              │                                │                       │
├────┼────────────┼─────────────────────────────┼────────────────────────────────┼───────────────────────┤
│ 8  │ RAIR_2,5:1 │ L̄_{2, 5:1}(Late Life)       │ L̄_{2, 1:1}(Late Life) [MSE]    │ Higher = Asymmetric   │
│    │            │ ─────────────────────────── │ Unit: Ratio of Cohort Means    │ Penalty Inflation     │
│    │            │ L̄_{2, 1:1}(Late Life)       │                                │                       │
└────┴────────────┴─────────────────────────────┴────────────────────────────────┴───────────────────────┘
```

### Detailed Structural Breakdown of Each Metric:

#### 1. Dangerous Overestimation Rate ($\text{DOR}_{15}$):
* **Formula:** $\text{DOR}_{15} = \frac{1}{N_{\text{late}}} \sum_{i \in \mathcal{P}_{\text{late}}} \mathbb{I}(\hat{y}_i - y_i > 15\text{ cycles})$ where $\mathcal{P}_{\text{late}} = \{i \mid y_i \le 50\}$.
* **Numerator:** Count of terminal engines with $y_i \le 50$ where prediction error exceeds $+15\text{ cycles}$.
* **Denominator:** Exactly $N_{\text{late}} = 33\text{ engines}$.
* **Unit of Analysis:** Physical engine unit.
* **Direction of Risk:** Positive error in late life delays scheduled shop visits; higher values indicate operational failure.
* **Aggregation:** Fleet proportion; exact Clopper-Pearson 95% CI + engine-clustered bootstrap CI ($B=2,000$).

#### 2. Ordinary Overestimation Rate ($\text{OR}$):
* **Formula:** $\text{OR} = \frac{1}{N} \sum_{i=1}^N \mathbb{I}(\hat{y}_i > y_i)$.
* **Numerator:** Count of predictions where $\hat{y}_i > y_i$.
* **Denominator:** Fleet size $N$ ($100$ engines or $13,096$ cycles).
* **Unit of Analysis:** Engine unit (terminal) or flight cycle (sequential).
* **Direction of Risk:** Overall directional bias; values $> 50\%$ reflect non-conservative calibration.
* **Aggregation:** Population mean; engine-clustered bootstrap CI.

#### 3. Severe Overestimation Rate ($\text{SOR}_\tau$):
* **Formula:** $\text{SOR}_\tau = \frac{1}{N} \sum_{i=1}^N \mathbb{I}(\hat{y}_i - y_i > \tau)$ for $\tau \in \{15, 30, 50\text{ cycles}\}$.
* **Numerator:** Count of predictions exceeding error tolerance $\tau$.
* **Denominator:** Total population size $N$.
* **Unit of Analysis:** Engine unit or cycle.
* **Direction of Risk:** Quantifies frequency of large positive overshoots across all life stages.
* **Aggregation:** Proportion; engine-clustered bootstrap CI.

#### 4. Generalized Dangerous Overestimation Rate ($\text{DOR}(h, \tau)$):
* **Formula:** $\text{DOR}(h, \tau) = \frac{\sum_{i=1}^N \mathbb{I}(y_i \le h \;\land\; \hat{y}_i - y_i > \tau)}{\sum_{i=1}^N \mathbb{I}(y_i \le h)}$.
* **Numerator:** Critical engines ($y \le h$) with overestimation $> \tau$.
* **Denominator:** Count of engines in critical horizon $h$ ($N_h$).
* **Unit of Analysis:** Engine unit.
* **Direction of Risk:** Evaluates risk containment across varying horizon and error thresholds.
* **Aggregation:** Proportion; exact binomial + clustered bootstrap CI.

#### 5. False-Safe Rate at Horizon 10 ($\text{FSR}_{10}$):
* **Formula:** $\text{FSR}_{10} = \frac{\sum_{i=1}^N \mathbb{I}(y_i \le 10 \;\land\; \hat{y}_i > 10)}{\sum_{i=1}^N \mathbb{I}(y_i \le 10)}$.
* **Numerator:** Emergency grounding engines ($y \le 10$) predicted as safe ($\hat{y} > 10$).
* **Denominator:** Exactly $N = 7\text{ engines}$ (Stage 1).
* **Unit of Analysis:** Engine unit.
* **Direction of Risk:** Catastrophic airworthiness hazard; failure to ground an engine within 10 cycles of failure.
* **Aggregation:** Proportion; exact Clopper-Pearson binomial CI.

#### 6. False-Safe Rate at Horizon 30 ($\text{FSR}_{30}$):
* **Formula:** $\text{FSR}_{30} = \frac{\sum_{i=1}^N \mathbb{I}(y_i \le 30 \;\land\; \hat{y}_i > 30)}{\sum_{i=1}^N \mathbb{I}(y_i \le 30)}$.
* **Numerator:** Late-critical engines ($y \le 30$) predicted as safe ($\hat{y} > 30$).
* **Denominator:** Exactly $N = 25\text{ engines}$ (Stages 1 and 2).
* **Unit of Analysis:** Engine unit.
* **Direction of Risk:** Operational maintenance miss; failure to initiate scheduled depot turnaround.
* **Aggregation:** Proportion; exact Clopper-Pearson binomial CI.

#### 7. Conformal Upper Bound Breach Near Failure ($\text{UBBF}_{0.95}$):
* **Formula:** $\text{UBBF}_{0.95} = \frac{\sum_{i=1}^N \mathbb{I}(y_i < \hat{L}_{i,0.05} \;\land\; y_i \le 30)}{\sum_{i=1}^N \mathbb{I}(y_i \le 30)}$.
* **Numerator:** Engines with $y \le 30$ where actual failure occurs strictly before the 95% lower bound $\hat{L}_{i,0.05}$.
* **Denominator:** Exactly $N = 25\text{ engines}$.
* **Unit of Analysis:** Engine unit.
* **Direction of Risk:** Statistical guarantee breach; conservative lower bound fails to protect against early failure.
* **Aggregation:** Proportion; exact Clopper-Pearson binomial CI.

#### 8. Relative Asymmetric Inflation Ratio ($\text{RAIR}_{2,5:1}$):
* **Formula:** $\text{RAIR}_{2,5:1} = \frac{\frac{1}{N_{\text{late}}} \sum_{i \in \mathcal{P}_{\text{late}}} \left[ 5.0 \cdot (e_i^+)^2 + 1.0 \cdot (e_i^-)^2 \right]}{\frac{1}{N_{\text{late}}} \sum_{i \in \mathcal{P}_{\text{late}}} (\hat{y}_i - y_i)^2}$.
* **Numerator:** Mean asymmetric quadratic loss with $5:1$ overestimation penalty on late-life engines ($y \le 50$).
* **Denominator:** Mean squared error (symmetric $1:1$ loss) on the same late-life engines.
* **Unit of Analysis:** Ratio of cohort averages ($N=33$).
* **Direction of Risk:** Values $> 1.0$ quantify the penalty multiplier driven by directional overestimation.
* **Aggregation:** Ratio statistic; engine-clustered bootstrap percentile CI.

---

## 5. Methodological Rationale for Asymmetric Loss & Mapping Limitations

### 5.1 Clarification of the Operational Rationale for $\kappa = 5:1$
In Revision v1, the choice of $\kappa = 5:1$ was supported by citing commercial maintenance cost multipliers. Revision v2 explicitly clarifies the epistemic boundaries of this rationale:
1. **The Cost Multiplier is an Illustrative Domain Heuristic, Not a Formal Proof:**  
   In airline operations, unscheduled in-service engine removals (incurring emergency aircraft leasing, unscheduled ferry flights, expedited component routing, and passenger disruption) often incur costs estimated at $4\times$ to $6\times$ the cost of a scheduled, planned depot visit.
2. **Non-Linearity of Statistical-to-Financial Mapping:**  
   Statistical loss operates on squared prediction cycles $(\hat{y} - y)^2$. Real-world financial costs are complex, step-wise functions dependent on airline flight schedules, spare-engine pooling agreements, and airframe routing. A mathematical penalty ratio of $\kappa = 5.0$ in cycle space does **not** equal a literal $5:1$ financial dollar loss.
3. **Proposed Methodological Role:**  
   The $5:1$ penalty ratio is proposed as an **illustrative operational stress-test benchmark**, reflecting directional risk aversion in maintenance engineering, rather than an econometric model of airline balance sheets.

### 5.2 Formal Sensitivity Grid
To ensure methodological defensibility regardless of penalty assumptions, Phase 8.6 will compute all asymmetric loss metrics across a three-point sensitivity grid:
* $\kappa = 2:1$ (Conservative Industrial Baseline: minimal directional penalty).
* $\kappa = 5:1$ (Primary Proposed Operational Benchmark: standard risk-averse weighting).
* $\kappa = 10:1$ (Severe Stress Benchmark: extreme safety-critical flight dispatch weighting).

---

## 6. Conformal Lower-Bound Safety Metric ($\text{UBBF}$) & Zero-Clipping Deconstruction

### 6.1 Clarification of What $\text{UBBF}$ Measures
`CRIT-8.6.2` evaluates **Upper Bound Breach Near Failure** ($\text{UBBF}$). The term requires precise mathematical disambiguation:
* **Two-Sided Interval Miscoverage:** An observation falls outside the interval if $y_i < \hat{L}_i$ OR $y_i > \hat{U}_i$.
* **Lower-Bound Breach (Conservative Failure):** An observation breaches the lower bound if $y_i < \hat{L}_i$. In predictive maintenance, this is the **critical failure direction**: the engine physically failed *before* the predicted lower bound indicated it would fail.
* *(Nomenclature Note: Historically termed "Upper Bound Breach" in Phase 8.0 because from an error standpoint, the residual overshoots the bound; mathematically it represents ground truth falling below the lower prediction bound $y < \hat{L}$).*

### 6.2 The Zero-Clipping Mathematical Artifact
In the Phase 8.2 calibrator, physical constraints enforce zero-clipping on the lower bound:
$$\hat{L}_{i,0.05} = \max\left(0, \hat{y}_i - \hat{q}_{0.05}\right) \quad \text{where } \hat{q}_{0.05} = 20.038561\text{ cycles}$$

This creates a critical mathematical condition near failure:
* For any engine where the point prediction $\hat{y}_i \le 20.0386\text{ cycles}$, the clipped lower bound is identically zero: $\hat{L}_{i,0.05} = 0.0\text{ cycles}$.
* Because actual physical remaining life cannot be negative ($y_i \ge 0$), the condition $y_i < \hat{L}_{i,0.05}$ becomes:
  $$y_i < 0.0 \implies \text{MATHEMATICALLY IMPOSSIBLE FOR REAL DATA}$$
* **Methodological Consequence:** For any engine predicted near failure ($\hat{y} \le 20.04$), a lower bound breach is **precluded by definition due to zero-clipping**, regardless of how inaccurate the model is!

### 6.3 Mandatory Dual Evaluation Protocol for `UBBF`
To prevent misleading claims of perfect safety manufactured by zero-clipping, Phase 8.6 will evaluate and report **both** metrics:
1. **Clipped Operational Breach Rate ($\text{UBBF}_{\text{clip}}$):** Evaluates physical breaches below the operational dispatch bound $\hat{L}_{i,0.05} = \max(0, \hat{y}_i - \hat{q}_{0.05})$.
2. **Unclipped Analytical Residual Margin ($\text{UBBF}_{\text{raw}}$):** Evaluates whether the positive prediction error exceeds the conformal quantile:
   $$e_i = \hat{y}_i - y_i > \hat{q}_{0.05} \approx 20.0386\text{ cycles}$$
   *(If $e_i > \hat{q}_{0.05}$, the unclipped analytical lower bound $\hat{y}_i - \hat{q}_{0.05}$ was strictly greater than true life $y_i$, representing an authentic conformal quantile failure).*

*Calibrator Immutability:* The Phase 8.2 calibrator remains 100% frozen. No recalibration or bound adjustment will occur.  
*Governance Affirmation:* Zero observed breaches in a finite sample ($0/25$) will **not** be interpreted as mathematical proof of zero underlying failure risk.

---

## 7. Category B: Proposed Methodological Decisions Requiring Project Owner Approval

The following decisions are structured to distinguish those ready for immediate approval from those requiring post-execution empirical review:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                           CATEGORY B: METHODOLOGICAL DECISIONS FOR OWNER APPROVAL                      │
├────┬─────────────────────────────┬───────────────────────────────────────┬─────────────────────────────┤
│ #  │ Decision Area               │ Proposed Methodological Recommendation│ Owner Determination Status  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B1 │ CRIT-8.6.1 Integer Threshold│ Formalize allowable late-life count as│ [ ] OPTION 1: Strict <=1 eng│
│    │ Reconciliation              │ Option 1: k <= 1 engine (strict 6.0%) │ [ ] OPTION 2: Intent <=2 eng│
│    │                             │ Option 2: k <= 2 engines (intent 6.06%│ [ ] SPECIFY ALTERNATIVE     │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B2 │ Primary Critical Horizon    │ Adopt Horizon H3 (y <= 50 cycles, N=33│ [ ] APPROVED AS SUBMITTED   │
│    │                             │ as primary confirmatory horizon.      │ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B3 │ Secondary Operational Horiz.│ Adopt Horizon H2 (y <= 30 cycles, N=25│ [ ] APPROVED AS SUBMITTED   │
│    │                             │ for UBBF and operational maintenance. │ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B4 │ Severe Overest. Tolerance   │ Primary: τ = 15 cycles (CRIT-8.6.1)   │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ Sensitivity grid: τ = 30 and 50 cycles│ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B5 │ Primary Penalty Ratio       │ Primary benchmark: κ = 5:1.           │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ Sensitivity grid: 2:1 and 10:1.       │ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B6 │ Primary Evaluation Pop.     │ Primary: Terminal Snapshots (N=100).  │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ Secondary: Sequential Cycles (13,096).│ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B7 │ Epistemic Study Status      │ Designate Phase 8.6 as Retrospective  │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ Exploratory / Diagnostic Validation.  │ [ ] MODIFICATION REQUESTED  │
├────┼─────────────────────────────┼───────────────────────────────────────┼─────────────────────────────┤
│ B8 │ Proposed Exploratory Gates  │ Adopt CRIT-8.6.4 (FSR_10 = 0.0%) and  │ [ ] APPROVED AS SUBMITTED   │
│    │                             │ CRIT-8.6.5 (RAIR_2,5:1 <= 3.50).      │ [ ] MODIFICATION REQUESTED  │
└────┴─────────────────────────────┴───────────────────────────────────────┴─────────────────────────────┘
```

---

## 8. Category C: Unresolved Research Questions & Future Phase 9 Transfer Strategy

The following items are formally logged for research tracking:

1. **Question C1: Mitigation of Zero-Clipping Artifacts in Flight Dispatch:**  
   Investigate whether operational flight-line dispatch should utilize an asymmetric offset threshold (e.g., dispatch clearance only when $\hat{L}_{0.05} > 5.0\text{ c}$) to restore positive safety margins near failure.
2. **Question C2: Impact of Temporal Smoothing on Late-Life Hazard Rates:**  
   Phase 8.5 established that early-life raw predictions require temporal smoothing. Future work must confirm that temporal smoothing filters do not induce phase lag that inflates late-life overestimation.
3. **Proposed Phase 9 External Transfer Evaluation Strategy (C-MAPSS FD003):**  
   * **Context:** Because all 100 training engines and all 100 test engines of FD001 have been exposed, an untouched confirmatory validation within FD001 is impossible.
   * **Proposed Strategy:** Design a future transfer study evaluating the frozen Phase 7 champion on C-MAPSS FD003 (which shares Sea-Level static operational conditions with FD001 but introduces an additional failure mode).
   * **Strict Governance Safeguard:** Phase 9 transfer testing is a prospective proposal only. It is subject to a separate experimental protocol, an independent data-isolation audit, and explicit Project Owner authorization. **Phase 9 has NOT started, and no Phase 9 implementation may occur during Phase 8.6.**

---

## 9. Formal Project Owner Sign-Off Block

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        PHASE 8.6 PROTOCOL APPROVAL GATING (v2)                         │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ Project Owner Authority:       [ PENDING REVIEW ]                                      │
│ Role / Title:                  Project Owner / Principal Research Authority            │
│ Date of Decision:              [ PENDING REVIEW ]                                      │
│ Authentication Mode:           Explicit approval communicated via conversation session │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ DECISION ON PHASE 8.6 PROTOCOL v2:                                                     │
│ [ ] APPROVED AS SUBMITTED (Authorize Phase 8.6 implementation and execution)           │
│ [ ] APPROVED WITH MODIFICATIONS (Implement specified adjustments before execution)    │
│ [ ] REJECTED / REVISE PROTOCOL (Require further methodological adjustments)            │
│                                                                                        │
│ EXECUTION AUTHORIZATION:                                                               │
│ [ ] IMPLEMENTATION & EXECUTION AUTHORIZED                                              │
│ [X] NOT AUTHORIZED (Planning and protocol definition phase only)                       │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

**Final Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
*Implementation and experimental execution remain strictly unauthorized until the Project Owner signs this register.*
