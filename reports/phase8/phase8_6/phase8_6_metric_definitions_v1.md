# VANGUARD Phase 8.6 — Mathematical Metric Specifications & Denominator Conventions
## Formal Formulations for Failure Risk, Asymmetric Loss, and Late-Life Operational Hazards

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_metric_definitions_v1.md`  
**Date:** November 8, 2026 (2026-11-08)  
**Author / Governance Lead:** Senior Research Scientist, Predictive Maintenance Engineer, Statistical Methodologist, and Independent Research Governance Auditor  
**Status:** **PREREGISTERED SPECIFICATION / PENDING PROJECT OWNER APPROVAL**

---

## 1. Mathematical Notation & Foundational Definitions

Let $\mathcal{P}$ denote an evaluation population of turbofan engine observations indexed by $i \in \{1, \dots, N\}$, where each observation belongs to an identified physical engine unit $u(i) \in \{1, \dots, U\}$.

For each observation $i$:
* $y_i \in \mathbb{R}_{\ge 0}$: Ground-truth Remaining Useful Life (RUL), measured in operational flight cycles.
* $\hat{y}_i \in \mathbb{R}_{\ge 0}$: Unrounded point prediction of RUL produced by the frozen Phase 7 champion pipeline (`final_xgboost_pipeline.joblib`).
* $[\hat{L}_{i,\alpha}, \hat{U}_{i,\alpha}]$: Inductive split-conformal prediction interval produced by the frozen Phase 8.2 calibrator at nominal miscoverage rate $\alpha \in \{0.10, 0.05\}$.
* $e_i \equiv \hat{y}_i - y_i$: Signed prediction residual.
  * $e_i > 0 \implies$ **Overestimation (Late Maintenance):** The model predicts more remaining life than physically exists.
  * $e_i < 0 \implies$ **Underestimation (Early Maintenance):** The model predicts less remaining life than physically exists.
  * $e_i = 0 \implies$ Exact prognostic agreement.

### Directional Error Decompositions
To formalize asymmetric risk, we define positive overestimation magnitude $e_i^+$ and positive underestimation magnitude $e_i^-$:
$$e_i^+ \equiv \max(\hat{y}_i - y_i, 0) = \max(e_i, 0)$$
$$e_i^- \equiv \max(y_i - \hat{y}_i, 0) = \max(-e_i, 0)$$
Note the algebraic identities:
$$|e_i| = e_i^+ + e_i^-$$
$$e_i = e_i^+ - e_i^-$$

---

## 2. Work Package 8.6.1: Dangerous Overestimation Metrics

Overestimation in prognostic systems is inherently asymmetric in consequence:
* **Early-Life / Healthy Regime ($y > 100\text{ c}$):** An overestimation of $+20\text{ cycles}$ (predicting $140$ when $y=120$) is operationally harmless; both values indicate baseline cruise operations with no immediate maintenance intervention required.
* **Late-Life / Critical Regime ($y \le 10\text{ c}$):** An overestimation of $+20\text{ cycles}$ (predicting $25$ when $y=5$) is catastrophic; flight-line dispatch will clear the aircraft for routine revenue service, leading to potential in-flight shutdown (IFSD) or uncontained engine failure.

To quantify these distinct risk profiles, five formal overestimation metrics are established:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                               DANGEROUS OVERESTIMATION METRICS FRAMEWORK                               │
├────┬─────────────────────────────┬─────────────────────────────────┬──────────────────────────────────┤
│ ID │ Metric Name                 │ Primary Mathematical Formula    │ Conditioning / Denominator       │
├────┼─────────────────────────────┼─────────────────────────────────┼──────────────────────────────────┤
│ A  │ Overestimation Rate (OR)    │ OR = (1/N) ∑ 𝕀(e_i > 0)          │ Total population N               │
├────┼─────────────────────────────┼─────────────────────────────────┼──────────────────────────────────┤
│ B  │ Mean Positive Overest. (MPO)│ MPO_cond = E[e_i | e_i > 0]     │ Overestimated subset N+          │
│    │                             │ MPO_fleet = (1/N) ∑ e_i+        │ Total population N               │
├────┼─────────────────────────────┼─────────────────────────────────┼──────────────────────────────────┤
│ C  │ Severe Overest. Rate (SOR)  │ SOR_τ = (1/N) ∑ 𝕀(e_i > τ)      │ Total population N               │
├────┼─────────────────────────────┼─────────────────────────────────┼──────────────────────────────────┤
│ D  │ Dangerous Overest. Rate(DOR)│ DOR(h,τ) = P(e_i > τ | y_i <= h)│ Critical subpopulation (y <= h)  │
├────┼─────────────────────────────┼─────────────────────────────────┼──────────────────────────────────┤
│ E  │ Overestimation Severity(OS) │ Quantiles Q_p(e_i+) & Max(e_i+) │ Distribution of positive errors  │
└────┴─────────────────────────────┴─────────────────────────────────┴──────────────────────────────────┘
```

---

### Metric A: Overestimation Rate (OR)
* **Mathematical Definition:**
  $$\text{OR}(\mathcal{P}) = \frac{1}{|\mathcal{P}|} \sum_{i \in \mathcal{P}} \mathbb{I}(\hat{y}_i > y_i)$$
* **Numerator:** Count of observations where predicted RUL strictly exceeds true RUL.
* **Denominator:** Total observation count $|\mathcal{P}|$ in the evaluated population.
* **Unit of Analysis:** Evaluated on terminal snapshots ($N=100$) and sequential cycles ($N=13,096$).
* **Interpretation:** Baseline indicator of model conservatism. $\text{OR} > 50\%$ indicates systematic unconservative bias; $\text{OR} < 50\%$ indicates conservative tendency.
* **Uncertainty Method:** 95% engine-clustered bootstrap confidence interval ($B = 2,000$).
* **Limitations:** Treats all overestimations equally, regardless of whether $e_i = 0.1\text{ c}$ or $e_i = 50\text{ c}$, and regardless of engine wear stage.

---

### Metric B: Mean Positive Overestimation (MPO)
We define both conditional and unconditional formulations:
1. **Conditional MPO ($\text{MPO}_{\text{cond}}$):** Average magnitude among overestimated cases:
   $$\text{MPO}_{\text{cond}}(\mathcal{P}) = \frac{\sum_{i \in \mathcal{P}} (\hat{y}_i - y_i) \mathbb{I}(\hat{y}_i > y_i)}{\sum_{i \in \mathcal{P}} \mathbb{I}(\hat{y}_i > y_i)}$$
2. **Fleet-Average MPO ($\text{MPO}_{\text{fleet}}$):** Expected positive error over the entire fleet:
   $$\text{MPO}_{\text{fleet}}(\mathcal{P}) = \frac{1}{|\mathcal{P}|} \sum_{i \in \mathcal{P}} \max(\hat{y}_i - y_i, 0)$$
* **Numerator:** Total cycle sum of positive overestimations.
* **Denominator:** Count of overestimated units ($\text{MPO}_{\text{cond}}$) vs total population size ($\text{MPO}_{\text{fleet}}$).
* **Interpretation:** Average cycle magnitude by which the model overshoots actual physical life.
* **Uncertainty Method:** Clustered bootstrap percentile interval ($B = 2,000$).
* **Limitations:** Sensitive to extreme outliers in early life where target capping produces large positive deviations.

---

### Metric C: Severe Overestimation Rate ($\text{SOR}_\tau$)
* **Mathematical Definition:**
  $$\text{SOR}_\tau(\mathcal{P}) = \frac{1}{|\mathcal{P}|} \sum_{i \in \mathcal{P}} \mathbb{I}(\hat{y}_i - y_i > \tau)$$
* **Candidate Tolerances:** $\tau \in \{15, 30, 50\text{ cycles}\}$.
* **Numerator:** Number of observations where overestimation exceeds the tolerance threshold $\tau$.
* **Denominator:** Total population size $|\mathcal{P}|$.
* **Interpretation:** Proportion of predictions displaying unacceptably large positive error. $\tau = 30\text{ cycles}$ represents an entire scheduled inspection interval; $\tau = 50\text{ cycles}$ represents a major maintenance phase.
* **Uncertainty Method:** Engine-clustered bootstrap confidence interval.
* **Limitations:** Fleet-wide metric; dominated by early-life plateau errors unless stratified by life stage.

---

### Metric D: Dangerous Overestimation Rate ($\text{DOR}$)
$\text{DOR}$ is the primary operational safety metric of Phase 8.6. It restricts the evaluation strictly to engines in a critical wear horizon ($y_i \le h$). Two distinct formulations are formalized:

#### Formulation D.1: Threshold-Margin Dangerous Overestimation ($\text{DOR}_{\text{margin}}(h, \tau)$)
Conditioned on an engine being in a critical operational state ($y_i \le h$), what fraction of engines have RUL overestimated by more than $\tau\text{ cycles}$?
$$\text{DOR}_{\text{margin}}(h, \tau) = \frac{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i \le h \;\land\; \hat{y}_i - y_i > \tau)}{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i \le h)}$$
* **Phase 8.0 Preregistered Primary Benchmark:** $h = 50\text{ cycles}$, $\tau = 15\text{ cycles}$:
  $$\text{DOR}_{15}(\text{Late Life}) \equiv \frac{\sum_{i=1}^{100} \mathbb{I}(y_i \le 50 \;\land\; \hat{y}_i - y_i > 15)}{\sum_{i=1}^{100} \mathbb{I}(y_i \le 50)}$$
  *(Preregistered Gate 8.6 threshold: $\text{DOR}_{15} \le 6.0\%$, corresponding to $\le 2$ engines out of $N=33$).*

#### Formulation D.2: Boundary-Crossing Dangerous Overestimation ($\text{DOR}_{\text{cross}}(h)$)
Conditioned on an engine being in a critical operational state ($y_i \le h$), what fraction of engines are predicted to be outside that critical state ($\hat{y}_i > h$)?
$$\text{DOR}_{\text{cross}}(h) = \frac{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i \le h \;\land\; \hat{y}_i > h)}{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i \le h)}$$
*(Note: $\text{DOR}_{\text{cross}}(h)$ is mathematically identical to the operational False-Safe Rate $\text{FSR}(h)$).*

* **Numerator:** Count of critical engines displaying dangerous overestimation.
* **Denominator:** Total count of genuinely critical engines ($y_i \le h$).
* **Interpretation:** Probability that an engine requiring immediate or near-term maintenance is misdiagnosed as safe.
* **Uncertainty Method:** For terminal snapshot populations ($N=7, 25, 33$), bootstrap resampling exhibits discrete jump artifacts. Therefore, **exact Clopper-Pearson binomial confidence intervals** must be reported alongside clustered bootstrap intervals.

---

### Metric E: Overestimation Severity (OS)
* **Mathematical Definition:** Empirical distribution of $e_i^+$ across the evaluated cohort:
  $$\text{OS}_p(\mathcal{P}) = \text{Quantile}_p\left(\{e_i^+ \mid i \in \mathcal{P}\}\right) \quad \text{for } p \in \{0.50, 0.75, 0.90, 0.95, 0.99\}$$
  $$\text{MaxOverest}(\mathcal{P}) = \max_{i \in \mathcal{P}} (\hat{y}_i - y_i)$$
* **Worst-Case Profiles:** Exhaustive tabular forensic trace of the top-5 worst overestimation engines, reporting engine ID, true RUL, predicted RUL, error magnitude, and conformal interval coverage.
* **Interpretation:** Captures the extreme tail of prognostic risk.

---

## 3. Work Package 8.6.2: Asymmetric Loss Framework

### 3.1 Mathematical Specification of the Loss Function
In maintenance operations, the penalty of late intervention ($e > 0$) exceeds that of premature removal ($e < 0$). We specify a parametric asymmetric loss family:
$$L_{p,\lambda}(y_i, \hat{y}_i) = \lambda_{\text{over}} \cdot \max(\hat{y}_i - y_i, 0)^p + \lambda_{\text{under}} \cdot \max(y_i - \hat{y}_i, 0)^p$$
Without loss of generality, we set $\lambda_{\text{under}} \equiv 1.0$ and parameterize the penalty asymmetry by the ratio $\kappa \equiv \lambda_{\text{over}} / \lambda_{\text{under}} = \lambda_{\text{over}}$.

We evaluate three candidate functional forms:

#### 1. Asymmetric Quadratic Loss ($p = 2$) — Primary Candidate
$$L_{2,\kappa}(y, \hat{y}) = \begin{cases} 
\kappa \cdot (\hat{y} - y)^2, & \hat{y} \ge y \quad (\text{Overestimation}) \\ 
1.0 \cdot (y - \hat{y})^2, & \hat{y} < y \quad (\text{Underestimation}) 
\end{cases}$$
*Properties:* Differentiable everywhere except at $e=0$. Heavily penalizes large overestimations, consistent with risk-averse engineering optimization.

#### 2. Asymmetric Linear Loss ($p = 1$) — Robust Secondary Candidate
$$L_{1,\kappa}(y, \hat{y}) = \begin{cases} 
\kappa \cdot (\hat{y} - y), & \hat{y} \ge y \\ 
1.0 \cdot (y - \hat{y}), & \hat{y} < y 
\end{cases}$$
*Properties:* Proportional to the pinball loss utilized in quantile regression. Robust to extreme outliers; preserves direct cycle units.

#### 3. Asymmetric Huber / Hybrid Loss — Bounded Derivative Candidate
$$L_{\text{Huber},\kappa,\delta}(y, \hat{y}) = \begin{cases} 
\frac{1}{2} c(e) \cdot e^2, & |e| \le \delta \\ 
c(e) \cdot \delta \left(|e| - \frac{1}{2}\delta\right), & |e| > \delta 
\end{cases} \quad \text{where } c(e) = \begin{cases} \kappa, & e \ge 0 \\ 1.0, & e < 0 \end{cases}$$
*(Transition threshold fixed at $\delta = 10\text{ cycles}$).*

#### 4. Historical NASA Exponential Scoring Function ($S$) — Reference Baseline
$$S = \sum_{i=1}^N h(d_i), \quad d_i = \hat{y}_i - y_i$$
$$h(d_i) = \begin{cases} 
e^{-d_i / 13} - 1, & d_i < 0 \quad (\text{Underestimation}) \\ 
e^{d_i / 10} - 1, & d_i \ge 0 \quad (\text{Overestimation}) 
\end{cases}$$

---

### 3.2 Candidate Penalty Ratios ($\kappa = \lambda_{\text{over}} : \lambda_{\text{under}}$)
We formulate three candidate asymmetry ratios:
* **Ratio 1 ($2:1$):** Conservative industrial floor; moderate penalty differential.
* **Ratio 2 ($5:1$):** Primary operational maintenance benchmark; reflects standard aerospace ratio of unscheduled shop repair cost to scheduled inspection downtime.
* **Ratio 3 ($10:1$):** Severe flight-safety stress test; reflects extreme risk aversion for critical line dispatch.

#### Domain-Based Justification for $5:1$ as Primary Ratio:
In commercial turbofan fleet management, an unexpected in-service engine removal (consequent to overestimating remaining life until in-flight vibration or temperature exceedance forces an airframe diversion) incurs logistical disruption, unscheduled charter flights, passenger accommodation, and expedited engine replacement. Industry studies estimate the cost ratio of unscheduled line-maintenance diversions to scheduled depot-level overhauls as approximately $4:1$ to $6:1$. Therefore, $\kappa = 5:1$ represents an authentic operational weighting.  
*Governance Restriction:* The choice of $5:1$ is preregistered based on operational domain principles, not post-hoc inspection of which ratio yields favorable numbers.

---

### 3.3 Loss Aggregation & Relative Inflation Metrics
To facilitate comparison with standard symmetric metrics (MAE and RMSE), the protocol specifies two aggregate metrics:

1. **Mean Asymmetric Loss ($\overline{L}_{p,\kappa}$):**
   $$\overline{L}_{p,\kappa}(\mathcal{P}) = \frac{1}{|\mathcal{P}|} \sum_{i \in \mathcal{P}} L_{p,\kappa}(y_i, \hat{y}_i)$$
   - For $p=1$, Root Mean Asymmetric Loss is $\text{RMAL}_{1,\kappa} = \overline{L}_{1,\kappa}$.
   - For $p=2$, Root Mean Asymmetric Loss is $\text{RMAL}_{2,\kappa} = \sqrt{\overline{L}_{2,\kappa}}$.

2. **Relative Asymmetric Inflation Ratio ($\text{RAIR}_{p,\kappa}$):**
   The ratio of asymmetric loss to symmetric baseline loss ($\kappa = 1.0$):
   $$\text{RAIR}_{p,\kappa}(\mathcal{P}) = \frac{\overline{L}_{p,\kappa}(\mathcal{P})}{\overline{L}_{p,1.0}(\mathcal{P})}$$
   *Interpretation:* Measures the exact penalty multiplier imposed on the pipeline by its directional overestimation bias. If the model had zero overestimation ($e_i \le 0 \;\forall i$), $\text{RAIR} \equiv 1.000$.

*Operational Limitation Warning:*  
Mathematical loss functions are stylized abstractions. A calculated loss of $1,250$ does not imply a monetary cost of $\$1,250$, nor does it directly map to an airworthiness certification probability.

---

## 4. Work Package 8.6.3: Critical Late-Life Hazard Analysis

### 4.1 Contingency Formulation for Critical Horizon $h$
Let $h$ denote a critical RUL horizon threshold. Any prognostic prediction creates a binary classification decision:
* **Actual State:** Critical ($y_i \le h$) vs Non-Critical ($y_i > h$).
* **Predicted State:** Declared Critical ($\hat{y}_i \le h$) vs Declared Safe ($\hat{y}_i > h$).

This partitions the population into four fundamental quadrants:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        CRITICAL HORIZON DECISION CONTINGENCY MATRIX                    │
├───────────────────────────────┬───────────────────────────┬────────────────────────────┤
│                               │ Predicted Critical (ŷ<=h) │ Predicted Safe (ŷ>h)       │
├───────────────────────────────┼───────────────────────────┼────────────────────────────┤
│ Actual Critical (y <= h)      │ True Critical (TC)        │ False-Safe (FS) [DANGEROUS]│
│                               │ Action: Ground engine     │ Action: Clear for flight   │
├───────────────────────────────┼───────────────────────────┼────────────────────────────┤
│ Actual Non-Critical (y > h)   │ False-Alarm (FA)          │ True-Safe (TS)             │
│                               │ Action: Premature inspect │ Action: Routine operation  │
└───────────────────────────────┴───────────────────────────┴────────────────────────────┘
```

---

### 4.2 Five Conditioned Hazard Metrics
To prevent mathematical conflation, each metric's exact conditional denominator is locked:

#### 1. False-Safe Rate ($\text{FSR}(h)$) — The Critical Miss Rate
* **Mathematical Definition:**
  $$\text{FSR}(h) = P(\hat{y} > h \mid y \le h) = \frac{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i \le h \;\land\; \hat{y}_i > h)}{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i \le h)} = \frac{\text{FS}}{\text{TC} + \text{FS}}$$
* **Conditioning:** Conditioned strictly on engines that are **actually critical**.
* **Operational Consequence:** Catastrophic failure to alert maintenance. The engine is within $h\text{ cycles}$ of failure, but the system clears it as safe.

#### 2. Critical-Horizon Detection Rate ($\text{CHDR}(h)$) — Sensitivity / Recall
* **Mathematical Definition:**
  $$\text{CHDR}(h) = P(\hat{y} \le h \mid y \le h) = \frac{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i \le h \;\land\; \hat{y}_i \le h)}{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i \le h)} = \frac{\text{TC}}{\text{TC} + \text{FS}} = 1 - \text{FSR}(h)$$
* **Conditioning:** Conditioned strictly on engines that are **actually critical**.
* **Operational Consequence:** The fraction of impending failures successfully captured inside the maintenance grounding net.

#### 3. Unsafe Prediction Rate ($\text{UPR}(h)$) — Clearance Contamination
* **Mathematical Definition:**
  $$\text{UPR}(h) = P(y \le h \mid \hat{y} > h) = \frac{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i \le h \;\land\; \hat{y}_i > h)}{\sum_{i \in \mathcal{P}} \mathbb{I}(\hat{y}_i > h)} = \frac{\text{FS}}{\text{TS} + \text{FS}}$$
* **Conditioning:** Conditioned strictly on predictions **declared safe by the model**.
* **Operational Consequence:** Post-test hazard probability. When an operator receives a "safe" prediction, what is the probability that the engine is actually in critical danger?

#### 4. False-Alarm Rate ($\text{FAR}(h)$) — False Positive Rate
* **Mathematical Definition:**
  $$\text{FAR}(h) = P(\hat{y} \le h \mid y > h) = \frac{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i > h \;\land\; \hat{y}_i \le h)}{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i > h)} = \frac{\text{FA}}{\text{TS} + \text{FA}}$$
* **Conditioning:** Conditioned strictly on engines that are **actually safe**.
* **Operational Consequence:** Logistic burden. Aircraft grounded prematurely for scheduled maintenance when physical engine life remains.

#### 5. Critical Overestimation Severity ($\text{COS}(h)$)
* **Mathematical Definition:**
  $$\text{COS}(h) = E\left[\hat{y} - y \mid y \le h \;\land\; \hat{y} > y\right] = \frac{\sum_{i \in \mathcal{P}} (\hat{y}_i - y_i) \mathbb{I}(y_i \le h \;\land\; \hat{y}_i > y_i)}{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i \le h \;\land\; \hat{y}_i > y_i)}$$
* **Conditioning:** Conditioned strictly on critical engines that suffer overestimation.
* **Operational Consequence:** Average cycle margin of error among critical mispredictions.

---

### 4.3 Conformal Safety Metric: Upper Bound Breach Near Failure ($\text{UBBF}$)
In a safety-critical maintenance protocol, operators may rely on the **conformal lower bound** $\hat{L}_{i,\alpha}$ as a guaranteed conservative threshold (planning maintenance before $\hat{L}$ reaches zero).  
If the actual engine failure occurs before the predicted lower bound ($y_i < \hat{L}_{i,\alpha}$), the conformal guarantee has failed dangerously:

$$\text{UBBF}_\alpha(h) = \frac{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i < \hat{L}_{i,\alpha} \;\land\; y_i \le h)}{\sum_{i \in \mathcal{P}} \mathbb{I}(y_i \le h)}$$
* **Phase 8.0 Preregistered Primary Benchmark (`CRIT-8.6.2`):**
  Nominal confidence $95\%$ ($\alpha = 0.05$), critical horizon $h = 30\text{ cycles}$ (Stages 1 & 2, $N=25$ terminal engines):
  $$\text{UBBF}_{0.95}(y \le 30) \equiv \frac{\sum_{i=1}^{100} \mathbb{I}(y_i < \hat{L}_{i,0.05} \;\land\; y_i \le 30)}{\sum_{i=1}^{100} \mathbb{I}(y_i \le 30)}$$
  *(Preregistered Gate 8.6 requirement: $\text{UBBF}_{0.95} = 0.0\%$, meaning zero engines breach below $\hat{L}_{0.95}$).*

---

## 5. Statistical Supportability Assessment of Proposed Horizons

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                              CRITICAL RUL HORIZON STATISTICAL POWER ANALYSIS                           │
├─────────┬──────────────────────┬─────────────┬─────────────┬───────────────────────────────────────────┤
│ Horizon │ Wear Cohorts Aligned │ Terminal N  │ Sequent. n  │ Statistical Power & Granularity Assessment│
├─────────┼──────────────────────┼─────────────┼─────────────┼───────────────────────────────────────────┤
│ H1      │ Stage 1 (0-10 c)     │ 7 engines   │ 17 cycles   │ SEVERELY UNDERPOWERED for confirmatory    │
│ (y<=10) │ Terminal Imminent    │ (7.0%)      │ (0.13%)     │ testing. A single error yields FSR=14.3%. │
│         │                      │             │             │ 95% Clopper-Pearson CI spans [0.0, 41.0%].│
├─────────┼──────────────────────┼─────────────┼─────────────┼───────────────────────────────────────────┤
│ H2      │ Stages 1 & 2 (0-30 c)│ 25 engines  │ 332 cycles  │ MODERATE POWER. Granularity: 4.0% per unit│
│ (y<=30) │ Late Critical        │ (25.0%)     │ (2.54%)     │ Supportable for UBBF and FSR bounds.      │
├─────────┼──────────────────────┼─────────────┼─────────────┼───────────────────────────────────────────┤
│ H3      │ Stages 1, 2, 3(0-50c)│ 33 engines  │ 886 cycles  │ FULLY SUPPORTABLE. Granularity: 3.03%/unit│
│ (y<=50) │ Late Life Advisory   │ (33.0%)     │ (6.77%)     │ Exactly matches Phase 7 & 8.0 definitions │
└─────────┴──────────────────────┴─────────────┴─────────────┴───────────────────────────────────────────┘
```

*Methodological Determination:*
1. $H_3$ ($y \le 50\text{ cycles}$) is designated as the **Primary Confirmatory Horizon** because it provides adequate sample size ($N=33$) and preserves historical continuity with Phase 7 and Phase 8.0 preregistration.
2. $H_2$ ($y \le 30\text{ cycles}$) is designated as the **Secondary Operational Horizon** ($N=25$).
3. $H_1$ ($y \le 10\text{ cycles}$) is designated as an **Exploratory Diagnostic Horizon** ($N=7$). Its sample size is statistically inadequate for independent confirmatory gating, but its zero-error safety is crucial for emergency grounding audit.

---

## 6. Metric Registry Summary

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                PHASE 8.6 COMPLETE METRICS REGISTRY SUMMARY                              │
├───────┬───────────────────────────────┬────────────┬─────────────────────────────┬──────────────────────┤
│ ID    │ Metric Name                   │ Type       │ Population                  │ Statistical Method   │
├───────┼───────────────────────────────┼────────────┼─────────────────────────────┼──────────────────────┤
│ M-1   │ Overestimation Rate (OR)      │ Point Rate │ Terminal (100) & Seq(13,096)│ Clustered Bootstrap  │
│ M-2   │ Mean Positive Overest. (MPO)  │ Continuous │ Terminal (100) & Seq(13,096)│ Clustered Bootstrap  │
│ M-3   │ Severe Overest. Rate (SOR_15) │ Point Rate │ Terminal (100) & Seq(13,096)│ Clustered Bootstrap  │
│ M-4   │ Severe Overest. Rate (SOR_30) │ Point Rate │ Terminal (100) & Seq(13,096)│ Clustered Bootstrap  │
│ M-5   │ Dangerous Overest. (DOR_15)   │ Gate Target│ Terminal (33) & Seq (886)   │ Clopper-Pearson + C-B│
│ M-6   │ Mean Asymmetric Loss (L_2,5:1)│ Continuous │ Terminal (100) & Seq(13,096)│ Clustered Bootstrap  │
│ M-7   │ Relative Asymmetric Inflation │ Ratio      │ Terminal (100) & Seq(13,096)│ Clustered Bootstrap  │
│ M-8   │ False-Safe Rate (FSR_30)      │ Operational│ Terminal (25) & Seq (332)   │ Clopper-Pearson + C-B│
│ M-9   │ False-Safe Rate (FSR_10)      │ Exploratory│ Terminal (7) & Seq (17)     │ Exact Binomial       │
│ M-10  │ Critical Detection Rate (CHDR)│ Operational│ Terminal (33, 25, 7)        │ Clopper-Pearson + C-B│
│ M-11  │ Unsafe Prediction Rate (UPR)  │ Operational│ Terminal (100) & Seq(13,096)│ Clustered Bootstrap  │
│ M-12  │ False-Alarm Rate (FAR)        │ Operational│ Terminal (100) & Seq(13,096)│ Clustered Bootstrap  │
│ M-13  │ Upper Bound Breach (UBBF_0.95)│ Gate Target│ Terminal (25) & Seq (332)   │ Exact Binomial Zero  │
└───────┴───────────────────────────────┴────────────┴─────────────────────────────┴──────────────────────┘
```

This specification establishes unalterable mathematical definitions, unambiguous conditioning, and consistent population boundaries for Phase 8.6.
