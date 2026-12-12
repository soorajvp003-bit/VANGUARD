# VANGUARD Phase 7.1.2 — Evaluation Comparability & $R^2$ Generalization Audit (Corrected Version)

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 7.1.2 (Methodological Closure)  
**Date:** November 5, 2026  
**Auditor:** Senior Machine Learning Research Auditor & Statistical Validation Engineer  
**Document Status:** Corrected Version (Final Certified Revision)  

---

## 1. Executive Summary

A critical issue identified during independent review of Phase 7 and Phase 7.1 was the methodological conflation of two fundamentally distinct evaluation paradigms:
1. **The Phase 6 Run-to-Failure Endpoint Diagnostic** ($N=20$, ground truth $\text{RUL} = 0$, $\text{RMSE} = 6.144\text{ cycles}$).
2. **The Phase 7 Censored Terminal Test Evaluation** ($N=100$, ground truth $\text{RUL} \in [7, 145]$, $\text{RMSE} = 29.091\text{ cycles}$).

This corrected report provides complete scientific resolution by:
- Disentangling the operational and mathematical definitions of run-to-failure endpoints versus censored test trajectories.
- Rescinding claims of a direct like-for-like performance comparison between validation endpoint RMSE ($6.144$) and test RMSE ($29.091$).
- Explicitly establishing that pooled validation MSE ($918.732$) and censored test MSE ($846.304$) are **not directly comparable** due to fundamentally different observation protocols and sample structures.
- Qualifying physical sensor assertions at terminal failure endpoints to avoid unmeasured thermodynamic superlatives.
- Distinguishing observed prediction-error heterogeneity across life stages from formally quantified epistemic uncertainty.
- Correcting the test target description to the **"observed distribution of censored terminal RUL values"** and reconciling the true ground-truth mean to **$75.520\text{ cycles}$** (resolving the previously reported narrative figure of $\approx 75.08$).
- Providing a quantitative variance decomposition: $28.5\%$ of validation rows have $\text{RUL} > 145$, accounting for **$52.39\%$** of total validation sum-of-squares around the mean.
- Reconciling target variance calculations across population (`ddof=0`) and sample (`ddof=1`) statistical conventions.
- Formally contextualizing the $R^2$ counterfactual calculation ($0.803650$) as an illustrative mathematical thought experiment rather than an alternative test performance metric.

---

## 2. Run-to-Failure Endpoints vs. Censored Test Snapshots

### The Methodological Distinction

The two evaluations represent entirely different operational regimes, observation protocols, and target distributions:

| Dimension | Phase 6 Validation Endpoints | Phase 7 Official Test Snapshots |
|---|---|---|
| **Evaluation Objective** | RUL estimation error at observed run-to-failure endpoints | Operational remaining life prognosis on truncated trajectories |
| **Observation Protocol** | Engines run until functional failure | Engines truncated before functional failure (censored at final observed cycle) |
| **Sample Size ($N$)** | 20 terminal cycles (1 per validation engine) | 100 terminal cycles (1 per test engine) |
| **Actual RUL Distribution** | Degenerate single point: $\text{RUL} = 0$ for all engines | **Observed distribution of censored terminal RUL values**: $y \in [7, 145]$, mean $= \mathbf{75.520}$ |
| **Target Variance ($\sigma^2$)** | $\mathbf{0.000}$ (Zero variance) | $\mathbf{1,726.870}$ (Population) / $\mathbf{1,744.313}$ (Sample) |
| **RMSE (cycles)** | **$6.144$** | **$29.091$** |
| **MAE (cycles)** | **$5.586$** | **$21.054$** |
| **Coefficient of Determination ($R^2$)** | **Undefined** (Division by zero variance) | **$0.5099$** |
| **NASA Asymmetric Score** | **$16.3\text{ points}$** | **$13,164.9\text{ points}$** |

---

### Why They Are Not Directly Comparable

#### 1. Incommensurability of Observation Protocols & Sample Structures
Pooled validation MSE ($918.732$) and censored test MSE ($846.304$) are **not directly comparable** because their underlying observation protocols and sample structures differ fundamentally:
- **Pooled Validation Protocol**: Evaluates $4,070$ observations continuously along the complete multi-cycle operational lifespans of 20 engines ($RUL \in [0, 362]$). This protocol samples every stage of degradation, including hundreds of cycles along the early nominal health plateau as well as dynamic wear transitions.
- **Censored Test Protocol**: Evaluates $100$ single snapshot observations taken at the final observed cycle of each test trajectory, truncated before functional failure ($RUL \in [7, 145]$).
Consequently, the lower numerical MSE on the test set ($846.304$ vs. $918.732$) cannot be interpreted as superior model generalization without accounting for the profound differences in sample pooling, trajectory coverage, and life-stage representation.

#### 2. Physical Degradation State & Qualified Sensor Claims
- At the terminal run-to-failure cycle ($y=0$), engines are at functional failure. Feature engineering rolling statistics capture the accumulated drift across trailing windows (as identified by permutation importance for features such as `sensor_21__rolling_mean__w10` and `sensor_4__rolling_mean__w5`), resulting in low terminal error ($\text{RMSE} = 6.144\text{ cycles}$, $\text{MAE} = 5.586\text{ cycles}$).
- *Methodological Qualification*: Previous descriptions asserting that specific thermodynamic channels (such as `sensor_4`, `sensor_21`, or `sensor_11`) were at "absolute maximum" or showed "pronounced drops" at endpoints are **qualified as unverified without explicit cycle-by-cycle thermodynamic sensor distribution plots**. While feature importance confirms that smoothed temporal statistics of these sensors dominate model splits, component-level thermodynamic extrema are not asserted as absolute physical laws in this evaluation.
- On the test set, trajectories are truncated before functional failure. Over $67\%$ of test engines have an actual RUL exceeding $50\text{ cycles}$, and $33\%$ exceed $100\text{ cycles}$. In early and mid life, engines operate along the nominal health plateau where wear indicators have not yet separated decisively from nominal operating noise.

#### 3. Error Dispersion vs. Epistemic Uncertainty
- Predicting remaining useful life from early-life snapshots exhibits higher **observed prediction-error dispersion across operational life stages** (late life $\text{MAE} = 6.890\text{ cycles}$ vs. mid life $\text{MAE} = 29.662\text{ cycles}$ and early life $\text{MAE} = 26.350\text{ cycles}$).
- *Methodological Distinction*: This empirically observed prediction-error heterogeneity across life cohorts must **not** be described as "epistemic variance" or "epistemic uncertainty." Formal epistemic uncertainty requires probabilistic or Bayesian uncertainty quantification (e.g., ensemble variance, conformal intervals, or dropout sampling), which was not modeled in this point-prediction architecture.

#### 4. Mathematical Incommensurability
- Because the ground-truth target variance on run-to-failure endpoints is zero ($\text{Var}(y) = 0$), the denominator of the coefficient of determination is zero, rendering $R^2$ mathematically **undefined**.
- Any claim that the model performs "five times better" on validation than on test conflates terminal failure detection with mid-trajectory prognosis.

---

### Correct Scientific Classification
- Both sets of metrics are scientifically valid and retained in project records.
- **Phase 6 Terminal Validation** is classified as: *RUL estimation error at observed run-to-failure endpoints* (measuring failure estimation accuracy at functional end of life).
- **Phase 7 Test Evaluation** is classified as: *Censored fleet prognosis benchmark* (measuring operational maintenance scheduling accuracy under trajectory truncation before functional failure).

---

## 3. Mathematical Reconciliation of Target Variance & $R^2$

### Reconciling the Test Target Mean Discrepancy ($75.520$ vs. $\approx 75.08$)
Previous drafts contained a minor discrepancy regarding the test target mean:
- Some narrative sections reported the mean test RUL as approximately $75.08\text{ cycles}$.
- In this audit, the test target mean was recalculated directly from the original 100 values in `data/raw/CMAPSS/RUL_FD001.txt`.

**Recalculation & Ordering Verification**:
- File: `data/raw/CMAPSS/RUL_FD001.txt`
- Total values: Exactly 100 lines.
- Sum of values: $7,552\text{ cycles}$.
- Exact Ground-Truth Mean:
  $$\mu_{\text{test}} = \frac{7552}{100} = \mathbf{75.520\text{ cycles}}$$
- Minimum: $7.0\text{ cycles}$; Maximum: $145.0\text{ cycles}$; Median: $76.500\text{ cycles}$.
- Engine ordering verification: Verified that row index $i$ in `RUL_FD001.txt` corresponds strictly to engine `unit_number = i + 1` across all 100 engines ($1$ to $100$).
- *Source of Discrepancy*: The previously reported figure of $\approx 75.08$ was an unverified narrative typographical transcription error in earlier draft text. The authoritative ground-truth value is **$75.520\text{ cycles}$**.

---

### Quantitative Variance Decomposition

Variance calculations and quantitative target range contributions were evaluated directly:

| Target Partition | Sample Size ($N$) | Mean (cycles) | Population Variance (`ddof=0`) | Sample Variance (`ddof=1`) | Observations with $\text{RUL} > 145$ | Sum-of-Squares Share from $\text{RUL} > 145$ |
|---|---:|---:|---:|---:|---:|---:|
| **Pooled Validation Target** (`val_f2['RUL']`) | 4,070 | 105.489 | **$4,310.172722$** | **$4,311.231993$** | 1,161 ($28.53\%$) | **$52.39\%$** |
| **Official Test Target** (`rul_ref`) | 100 | 75.520 | **$1,726.869600$** | **$1,744.312727$** | 0 ($0.00\%$) | **$0.00\%$** |

*Key Quantitative Finding*:
In the validation partition, $28.53\%$ of observations ($1,161$ rows) possess $\text{RUL} > 145\text{ cycles}$. Because squared distance from the mean increases quadratically, these $1,161$ rows account for **$52.39\%$** of the total validation sum-of-squares around the mean ($\sum (y_i - \bar{y})^2$). In contrast, the test set is bounded at $145\text{ cycles}$, with zero observations above $145$.

*Convention Clarification*:
- `scikit-learn`'s `r2_score` internally evaluates:
  $$R^2 = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2} = 1 - \frac{\text{MSE}}{\text{Var}(y, \text{ddof}=0)}$$
Hence, scikit-learn strictly uses **population variance (`ddof=0`)**.

---

### Empirical Application of the Formula
1. **Validation Performance**:
   $$\text{MSE}_{\text{val}} = 30.310592^2 = 918.732014$$
   $$R^2_{\text{val}} = 1 - \frac{918.732014}{4310.172722} = \mathbf{0.786846} \quad (\approx 0.787)$$

2. **Test Performance**:
   $$\text{MSE}_{\text{test}} = 29.091304^2 = 846.303941$$
   $$R^2_{\text{test}} = 1 - \frac{846.303941}{1726.869600} = \mathbf{0.509920} \quad (\approx 0.510)$$

---

## 4. Contextualizing the $R^2$ Counterfactual Calculation

### The Counterfactual Arithmetic
If the test set MSE is evaluated against the validation target variance:
$$R^2_{\text{counterfactual}} = 1 - \frac{846.303941}{4310.172722} = \mathbf{0.803650}$$

### Methodological Rule & Correction
1. **Illustrative Thought Experiment Only**:
   - The value **0.803650** must **never be reported as an alternative test metric** or cited as the "true" test performance of the model.
   - It is strictly an illustrative mathematical device demonstrating that $R^2$ is an unstandardized, scale-dependent metric that scales inversely with the denominator $\text{Var}(y)$.
2. **Rejection of Mono-Causal Explanations**:
   - Any claim that "target variance compression alone explains the drop in $R^2$" is **formally rejected**.
   - Multiple interrelated experimental factors drive the observed difference between validation and test $R^2$:
     - **Trajectory Censoring**: The test set evaluates isolated terminal snapshots; validation evaluates continuous multi-cycle degradation.
     - **Target Range Truncation**: The test set range is restricted to $[7, 145]$, excluding the $1,161$ validation rows with $\text{RUL} > 145$ (which account for $52.39\%$ of validation sum-of-squares).
     - **Absence of Terminal Failures**: The test set contains zero observations at failure ($y=0$), where model error is lowest ($\text{MAE} \approx 5.6$).
     - **Life-Stage Error Heterogeneity**: Prediction errors vary systematically across operational phases (e.g., late life $\text{MAE} \approx 6.89$ vs. mid life $\text{MAE} \approx 29.66$).

---

## 5. Summary & Methodological Takeaways

1. **Terminal failure diagnostics ($y=0$) and censored test evaluations ($y \in [7, 145]$) are fundamentally different tasks** and must not be presented as a direct like-for-like comparison.
2. **Pooled validation MSE ($918.732$) and censored test MSE ($846.304$) cannot be directly compared** to claim superior test generalization due to profound differences in sample structure and observation protocols.
3. **The true test target mean is verified as $75.520\text{ cycles}$**, correcting the previously reported narrative figure of $\approx 75.08$.
4. **$28.53\%$ of validation observations have $\text{RUL} > 145$, contributing $52.39\%$ of validation sum-of-squares**, quantitatively explaining the physical basis of target variance differences between the two partitions.
5. **$R^2$ depends directly on evaluation target variance**; the counterfactual value of $0.803650$ is an illustrative calculation, not a replacement test metric.
6. **Stage-wise error differences reflect observed error heterogeneity**, not formally measured epistemic uncertainty.
