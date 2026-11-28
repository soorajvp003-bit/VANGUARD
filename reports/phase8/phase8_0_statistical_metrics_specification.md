# VANGUARD Phase 8.0 — Statistical Metrics Specification

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 8.0 (Experimental Protocol Design & Preregistration)  
**Date:** November 5, 2026  
**Auditor / Lead Scientist:** Senior Machine Learning Research Scientist, Predictive Maintenance Specialist & Statistical Validation Engineer  

---

## 1. Overview & Standardized Reporting Mandate

This specification standardizes all mathematical formulas, degrees of freedom, notation conventions, and statistical testing methodologies for Phase 8.

Every empirical table and report generated in Phase 8 must include:
1. Exact sample count ($N$) and engine count ($N_{\text{engines}}$).
2. Point metrics with defined rounding precision.
3. Non-parametric uncertainty estimates (95% bootstrap confidence intervals) where applicable.
4. Explicit distinction between population (`ddof=0`) and sample (`ddof=1`) standard deviations.

---

## 2. Primary Deterministic Point Metrics

Let $y_i$ denote the ground-truth Remaining Useful Life (RUL) for observation $i \in \{1, \dots, N\}$, and let $\hat{y}_i$ denote the model's unrounded prediction. The residual error is defined as:
$$e_i = \hat{y}_i - y_i$$
*(Positive values indicate overestimation / late maintenance; negative values indicate underestimation / early maintenance).*

### 2.1 Mean Absolute Error (MAE)
$$\text{MAE} = \frac{1}{N} \sum_{i=1}^N |e_i| = \frac{1}{N} \sum_{i=1}^N |\hat{y}_i - y_i|$$

### 2.2 Root Mean Squared Error (RMSE)
$$\text{RMSE} = \sqrt{\frac{1}{N} \sum_{i=1}^N e_i^2} = \sqrt{\frac{1}{N} \sum_{i=1}^N (\hat{y}_i - y_i)^2}$$

### 2.3 Median Absolute Error (MedAE)
$$\text{MedAE} = \text{Median}\left( \{|e_1|, |e_2|, \dots, |e_N|\} \right)$$
*(Robust against outlier engine distortions on the healthy plateau).*

### 2.4 Mean Prediction Error (Bias)
$$\text{Bias} = \bar{e} = \frac{1}{N} \sum_{i=1}^N (\hat{y}_i - y_i)$$

### 2.5 Error Standard Deviation ($\sigma_e$)
- **Sample Error Standard Deviation (`ddof=1`)**:
  $$s_e = \sqrt{\frac{1}{N - 1} \sum_{i=1}^N (e_i - \bar{e})^2}$$
- **Population Error Standard Deviation (`ddof=0`)**:
  $$\sigma_e = \sqrt{\frac{1}{N} \sum_{i=1}^N (e_i - \bar{e})^2}$$
*Identity relation*: $\text{RMSE}^2 = \sigma_e^2 + \text{Bias}^2$.

### 2.6 Coefficient of Determination ($R^2$)
In compliance with Phase 7.1.2 mathematical audit conventions and scikit-learn standard definitions (`ddof=0` for total variance):
$$R^2 = 1 - \frac{\text{MSE}}{\text{Var}_{\text{pop}}(y)} = 1 - \frac{\frac{1}{N} \sum_{i=1}^N (\hat{y}_i - y_i)^2}{\frac{1}{N} \sum_{i=1}^N (y_i - \bar{y})^2}$$

### 2.7 NASA Asymmetric Scoring Function ($S$)
The official NASA C-MAPSS scoring function penalizes late predictions (unconservative overestimation) exponentially more heavily than early predictions (conservative underestimation):
$$S = \sum_{i=1}^N h(d_i), \quad d_i = \hat{y}_i - y_i$$
$$h(d_i) = \begin{cases} 
e^{-d_i / 13} - 1, & d_i < 0 \quad (\text{Underestimation / Early}) \\ 
e^{d_i / 10} - 1, & d_i \ge 0 \quad (\text{Overestimation / Late}) 
\end{cases}$$

### 2.8 Bounded Prognostic Accuracy Percentages ($A_\tau$)
The proportion of engines whose prediction error falls within an operational tolerance window of $\pm \tau\text{ cycles}$:
$$A_\tau = \frac{1}{N} \sum_{i=1}^N \mathbb{I}(|e_i| \le \tau) \times 100\% \quad \text{for } \tau \in \{10, 20, 30\}$$

---

## 3. Conformal Prediction & Calibration Metrics

Let $[\hat{L}_{i,\alpha}, \hat{U}_{i,\alpha}]$ denote the lower and upper prediction bounds constructed for observation $i$ at nominal miscoverage rate $\alpha \in \{0.10, 0.05\}$ (corresponding to $90\%$ and $95\%$ nominal confidence).

### 3.1 Empirical Prediction Interval Coverage ($1 - \hat{\alpha}$)
The proportion of ground-truth test targets captured within the estimated interval:
$$\text{Coverage}_{1-\alpha} = \frac{1}{N} \sum_{i=1}^N \mathbb{I}\left( \hat{L}_{i,\alpha} \le y_i \le \hat{U}_{i,\alpha} \right)$$
- **Target**: Coverage must achieve the nominal level within finite-sample statistical tolerance:
  $$\text{Coverage}_{0.90} \ge 0.88, \quad \text{Coverage}_{0.95} \ge 0.93$$

### 3.2 Mean Prediction Interval Width (Sharpness / Efficiency)
The average span between upper and lower bounds:
$$\bar{W}_{1-\alpha} = \frac{1}{N} \sum_{i=1}^N (\hat{U}_{i,\alpha} - \hat{L}_{i,\alpha})$$
*(Subject to physical lower clipping: $\hat{L}_{i,\alpha} = \max(0, \hat{L}_{i,\alpha})$).*

### 3.3 Winkler Interval Score ($IS_\alpha$)
The Winkler score is a strictly proper scoring rule that rewards narrow intervals while heavily penalizing miscoverage outside the bounds:
$$IS_\alpha(\hat{L}_i, \hat{U}_i, y_i) = (\hat{U}_i - \hat{L}_i) + \frac{2}{\alpha} (\hat{L}_i - y_i) \mathbb{I}(y_i < \hat{L}_i) + \frac{2}{\alpha} (y_i - \hat{U}_i) \mathbb{I}(y_i > \hat{U}_i)$$
The mean Winkler score across the evaluation cohort is:
$$\overline{IS}_\alpha = \frac{1}{N} \sum_{i=1}^N IS_\alpha(\hat{L}_i, \hat{U}_i, y_i)$$
*(Lower values indicate superior calibration and sharpness).*

---

## 4. Operational Risk & Safety Metrics

### 4.1 Dangerous Overestimation Rate ($\text{DOR}_\tau$)
The fraction of engines in critical late-life operational states ($y_i \le 50\text{ cycles}$) where the model overestimates remaining life by more than $\tau\text{ cycles}$:
$$\text{DOR}_\tau = \frac{\sum_{i=1}^N \mathbb{I}(\hat{y}_i - y_i > \tau \;\land\; y_i \le 50)}{\sum_{i=1}^N \mathbb{I}(y_i \le 50)} \times 100\% \quad \text{for } \tau \in \{5, 10, 15\}$$

### 4.2 Excessive Underestimation Rate ($\text{EUR}_\tau$)
The fraction of engines where the model underestimates remaining life by more than $\tau\text{ cycles}$, triggering premature maintenance:
$$\text{EUR}_\tau = \frac{1}{N} \sum_{i=1}^N \mathbb{I}(\hat{y}_i - y_i < -\tau) \times 100\% \quad \text{for } \tau \in \{15, 30\}$$

### 4.3 Upper Bound Breach Near Failure ($\text{UBBF}$)
The frequency with which actual failure occurs before the lower bound of the prediction interval:
$$\text{UBBF}_\alpha = \frac{\sum_{i=1}^N \mathbb{I}(y_i < \hat{L}_{i,\alpha} \;\land\; y_i \le 30)}{\sum_{i=1}^N \mathbb{I}(y_i \le 30)} \times 100\%$$
*(This represents an unmitigated safety breach where maintenance planning relies on a lower bound that fails).*

---

## 5. Stress Testing & Degradation Metrics

### 5.1 Relative Performance Degradation ($\% \Delta \text{RMSE}$)
Quantifies the percentage increase in RMSE under corrupted inputs relative to the pristine baseline:
$$\% \Delta \text{RMSE} = \frac{\text{RMSE}_{\text{perturbed}} - \text{RMSE}_{\text{baseline}}}{\text{RMSE}_{\text{baseline}}} \times 100\%$$
where $\text{RMSE}_{\text{baseline}} = 29.091304\text{ cycles}$.

### 5.2 Sensor Vulnerability Index (SVI)
The sensitivity of the pipeline to the complete ablation of raw sensor $s$:
$$\text{SVI}_s = \frac{\text{RMSE}(\text{dropout } s) - \text{RMSE}_{\text{baseline}}}{\text{RMSE}_{\text{baseline}}}$$

---

## 6. Uncertainty Estimation for Metrics (Bootstrap Protocol)

To prevent unsubstantiated claims of statistical significance:
1. All summary point metrics (MAE, RMSE, Coverage, $\overline{IS}$) must be reported alongside **$95\%$ non-parametric bootstrap confidence intervals**.
2. **Resampling Method**: Engine-clustered block bootstrap (resampling entire engine units with replacement over $B = 2,000$ iterations) to account for intra-engine time-series dependence.
3. Interval construction: Bias-corrected and accelerated ($\text{BC}_a$) or percentile bootstrap:
   $$\text{CI}_{0.95} = [\theta^*_{0.025}, \; \theta^*_{0.975}]$$
