# VANGUARD Phase 8.0 — Master Experiment Design Matrix

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 8.0 (Experimental Protocol Design & Preregistration)  
**Date:** November 5, 2026  
**Auditor / Lead Scientist:** Senior Machine Learning Research Scientist, Predictive Maintenance Specialist & Statistical Validation Engineer  

---

## 1. Overview & Protocol Architecture

This document defines the comprehensive **Experiment Design Matrix** for Phase 8. Each subphase (8.1 through 8.7) is structured into formal, reproducible experimental specifications satisfying all thirteen preregistration dimensions.

---

## 2. Comprehensive Experiment Design Matrix

### Experiment 8.1 — Global & Per-Engine Uncertainty Quantification (UQ)

| Specification Dimension | Protocol Definition |
|---|---|
| **Experiment Identifier** | `EXP-8.1-UQ-ERROR-PROFILING` |
| **Research Question** | RQ1: Error distributions, heteroscedasticity, and per-engine variance. |
| **Preregistered Hypothesis** | H1: Early-life MAE is $\ge 3.0\times$ late-life MAE; global residuals exhibit positive skewness ($S > +0.50$). |
| **Independent Variables** | Operational cycle depth ($t$), ground-truth RUL ($y$), engine identity ($i \in \{1, \dots, 100\}$). |
| **Dependent Variables** | Point residual $e_i = \hat{y}_i - y_i$, absolute error $|e_i|$, relative percentage error, per-engine variance. |
| **Dataset & Engine Selection** | Official test set (`test_FD001.txt`, $N=100$ engines, terminal cycle evaluation against `RUL_FD001.txt`). Auxiliary validation cohort ($N=20$ engines, $4,070$ rows) for full-trajectory comparison. |
| **Control Condition** | Linear baseline residual assumptions (homoscedastic Gaussian error $\epsilon \sim \mathcal{N}(0, \sigma^2)$). |
| **Experimental Condition** | Observed empirical error distribution produced by frozen champion XGBoost pipeline (`models/phase7/final_xgboost_pipeline.joblib`). |
| **Evaluation Methodology** | Residual distribution analysis: Shapiro-Wilk test for normality, Breusch-Pagan test for heteroscedasticity, Spearman rank correlation between actual RUL and $|e_i|$, kernel density estimation (KDE). |
| **Statistical Metrics** | Mean bias ($\mu_e$), standard deviation ($\sigma_e$, `ddof=1` and `ddof=0`), skewness ($S$), kurtosis ($K$), MAE, RMSE, Median AE, interquartile range (IQR). |
| **Expected Outputs** | `results/phase8/uncertainty_distribution_metrics.csv`, `reports/figures/phase8_residual_distribution.png`, `reports/figures/phase8_heteroscedasticity_scatter.png`. |
| **Potential Limitations** | Official test labels are available only at terminal censored cycles ($N=100$); full trajectory residual profiling must be cross-referenced with held-out validation data ($N=4,070$). |
| **Reproducibility Rules** | Deterministic inference using frozen model binary; zero randomized subsampling. |
| **Acceptance Criteria** | Heteroscedasticity confirmed at $p < 0.01$; skewness and tail kurtosis fully quantified and documented. |

---

### Experiment 8.2 — Prediction Interval Estimation (PIE) via Engine-Aware Conformalization

| Specification Dimension | Protocol Definition |
|---|---|
| **Experiment Identifier** | `EXP-8.2-PIE-CONFORMAL-INTERVALS` |
| **Research Question** | RQ2: Construction of finite-sample $90\%$ and $95\%$ prediction intervals without violating engine exchangeability. |
| **Preregistered Hypothesis** | H2: Engine-aware conformalization achieves marginal test coverage $\ge 88\%$ at $90\%$ nominal and $\ge 93\%$ at $95\%$ nominal; naive row-wise calibration collapses under engine clustering. |
| **Independent Variables** | Nominal confidence level $(1 - \alpha) \in \{0.90, 0.95\}$, calibration methodology (Inductive Split-Conformal vs. Grouped CV+ vs. Naive Row-Wise). |
| **Dependent Variables** | Lower prediction bound $\hat{L}_{i,\alpha}$, upper prediction bound $\hat{U}_{i,\alpha}$, interval width $W_{i,\alpha} = \hat{U}_{i,\alpha} - \hat{L}_{i,\alpha}$. |
| **Dataset & Engine Selection** | Calibration set: 20 held-out validation engines ($4,070$ rows or $20$ terminal points) and 80-engine GroupKFold out-of-fold folds. Evaluation set: 100 official test engines. |
| **Control Condition** | Naive Gaussian parametric interval: $[\hat{y}_i - z_{\alpha/2} \cdot \text{RMSE}_{\text{val}}, \hat{y}_i + z_{\alpha/2} \cdot \text{RMSE}_{\text{val}}]$. |
| **Experimental Condition** | Distribution-free engine-grouped conformal prediction intervals: $[\hat{y}_i - \hat{q}_{1-\alpha}, \hat{y}_i + \hat{q}_{1-\alpha}]$, where non-conformity score $s_i = |y_i - \hat{y}_i|$ is evaluated across calibration engines. |
| **Evaluation Methodology** | Compute conformal non-conformity quantiles $\hat{q}_{1-\alpha} = \text{Quantile}\left(s, \frac{\lceil (n+1)(1-\alpha) \rceil}{n}\right)$ strictly on calibration data; project bounds onto test set predictions; enforce physical boundary clipping $\hat{L} \ge 0$. |
| **Statistical Metrics** | Empirical marginal coverage ($1 - \hat{\alpha}$), mean interval width ($\bar{W}$), median width, minimum/maximum width. |
| **Expected Outputs** | `results/phase8/prediction_intervals_test.csv`, `results/phase8/conformal_calibration_summary.csv`, `reports/figures/phase8_prediction_intervals_test.png`. |
| **Potential Limitations** | Finite calibration sample size ($N_{\text{val}}=20$ engines) limits resolution of extreme quantiles; CV+ across 80 development engines requires auxiliary model orchestration. |
| **Reproducibility Rules** | Deterministic calibration splits matching Phase 2 seed `42`; exact quantile algorithms (`numpy.quantile(method='higher')`). |
| **Acceptance Criteria** | Empirical coverage within $\pm 2.0\%$ of nominal targets ($[88.0\%, 92.0\%]$ for $90\%$; $[93.0\%, 97.0\%]$ for $95\%$). |

---

### Experiment 8.3 — Prediction Interval Calibration & Sharpness Analysis

| Specification Dimension | Protocol Definition |
|---|---|
| **Experiment Identifier** | `EXP-8.3-CAL-INTERVAL-EFFICIENCY` |
| **Research Question** | RQ3: Calibration uniformity, interval efficiency (sharpness), and life-stage coverage disparities. |
| **Preregistered Hypothesis** | H3: Marginal coverage meets targets, but conditional coverage exhibits early-life over-coverage and late-life width sharpening; Winkler Interval Score ($IS_\alpha$) penalizes late-life overestimation. |
| **Independent Variables** | Operational life stage (Early, Mid, Late), engine operating hours, nominal coverage $(0.90, 0.95)$. |
| **Dependent Variables** | Empirical coverage fraction, mean prediction interval width ($\bar{W}$), Winkler Interval Score ($IS_\alpha$). |
| **Dataset & Engine Selection** | Official test set ($N=100$ engines), segmented into Late ($N=33$), Mid ($N=34$), and Early ($N=33$) cohorts. |
| **Control Condition** | Fixed-width global conformal interval baseline. |
| **Experimental Condition** | Locally adaptive / normalized conformal intervals (scaling interval width by estimated local residual standard deviation or predicted life stage). |
| **Evaluation Methodology** | Stratified calibration evaluation across cohorts; calculation of Winkler Interval Score: $$IS_\alpha(L, U, y) = (U - L) + \frac{2}{\alpha}(L - y)\mathbb{I}(y < L) + \frac{2}{\alpha}(y - U)\mathbb{I}(y > U)$$ |
| **Statistical Metrics** | Winkler Interval Score ($IS_{0.90}, IS_{0.95}$), coverage error $|\hat{C} - (1-\alpha)|$, sharpness-to-error ratio, engine-level coverage variance. |
| **Expected Outputs** | `results/phase8/calibration_lifestage_metrics.csv`, `reports/figures/phase8_calibration_curve.png`, `reports/figures/phase8_interval_sharpness_lifestage.png`. |
| **Potential Limitations** | Stratified sample sizes ($N \approx 33$ per cohort) increase binomial sampling variance on empirical coverage ($\pm 5\%$). |
| **Reproducibility Rules** | Deterministic evaluation of equations over preregistered cohort masks. |
| **Acceptance Criteria** | Mean interval width in late life ($RUL \le 50$) strictly narrower than in early life; overall Winkler score documented with zero missing values. |

---

### Experiment 8.4 — Sensor Robustness & Environmental Stress Testing

| Specification Dimension | Protocol Definition |
|---|---|
| **Experiment Identifier** | `EXP-8.4-ROB-SENSOR-STRESS` |
| **Research Question** | RQ4: Pipeline resilience against additive Gaussian noise, missingness, sensor freeze, dropout, and calibration drift. |
| **Preregistered Hypothesis** | H4: Stable performance under noise $\le 0.10\sigma$; severe degradation ($>25\%$ RMSE increase) under dropout of `sensor_21` or `sensor_4`; robust against non-prognostic sensor corruption. |
| **Independent Variables** | 1. Gaussian noise level: $\kappa \in \{0.00, 0.10, 0.25, 0.50\} \times \sigma_{\text{sensor, train}}$.<br>2. Random missingness: $\rho \in \{0\%, 5\%, 10\%, 20\%\}$.<br>3. Consecutive missingness bursts: $b \in \{0, 3, 5, 10\text{ cycles}\}$.<br>4. Sensor dropout: Single-sensor zeroing across all 21 sensors.<br>5. Sensor calibration drift: Constant shift $\delta \in \{\pm 0.25\sigma, \pm 0.50\sigma, \pm 1.0\sigma\}$ on top sensors. |
| **Dependent Variables** | Test RMSE, test MAE, test NASA score, performance degradation ratio $\Delta \text{RMSE} / \text{RMSE}_{\text{base}}$, prediction interval coverage degradation. |
| **Dataset & Engine Selection** | Official test set raw inputs (`test_FD001.txt`, $100$ engines). In-memory perturbation applied to raw sensor columns prior to temporal feature extraction. **Original raw data files are never modified.** |
| **Control Condition** | Uncorrupted Phase 7 baseline inference ($\text{RMSE} = 29.0913$, $\text{MAE} = 21.0541$). |
| **Experimental Condition** | Perturbed raw sensor matrix fed through the frozen F2 feature engineering pipeline and median imputer into champion model inference. |
| **Evaluation Methodology** | 10 randomized perturbation seeds per stochastic condition (fixed master seeds $42001$ to $42010$); mean and standard deviation of metrics computed across runs. |
| **Statistical Metrics** | $\Delta \text{RMSE}$, percentage degradation ($\% \Delta \text{RMSE}$), degradation slope, robustness survival threshold (maximum perturbation where $\Delta \text{RMSE} \le 15\%$). |
| **Expected Outputs** | `results/phase8/sensor_noise_stress_results.csv`, `results/phase8/sensor_dropout_impact.csv`, `results/phase8/sensor_drift_sensitivity.csv`, `reports/figures/phase8_sensor_noise_degradation.png`, `reports/figures/phase8_sensor_dropout_ranking.png`. |
| **Potential Limitations** | Perturbing raw inputs cascades through 126 rolling mean and slope features, causing compound non-linear distortions that reflect true operational telemetry degradation. |
| **Reproducibility Rules** | Explicit PRNG seed schedule; all perturbations generated deterministically in memory. |
| **Acceptance Criteria** | Pipeline handles up to $10\%$ random missingness via median imputer without code exceptions; top-2 sensors (`sensor_21`, `sensor_4`) confirmed as primary failure modes. |

---

### Experiment 8.5 — Fine-Grained Engine Life-Stage Robustness

| Specification Dimension | Protocol Definition |
|---|---|
| **Experiment Identifier** | `EXP-8.5-STG-LIFESTAGE-PROFILING` |
| **Research Question** | RQ5: Monotonic accuracy progression across five operational life stages ($0–10$, $11–30$, $31–50$, $51–100$, $>100$). |
| **Preregistered Hypothesis** | H5: Error metrics are strictly non-increasing as RUL approaches zero; terminal cohort ($0–10\text{ cycles}$) achieves median absolute error $\le 3.5\text{ cycles}$. |
| **Independent Variables** | Five fine-grained life-stage cohorts: Critical Terminal ($0 \le y \le 10$), Imminent Failure ($11 \le y \le 30$), Late Life ($31 \le y \le 50$), Mid Life ($51 \le y \le 100$), Early Life ($y > 100$). |
| **Dependent Variables** | Cohort sample count ($N_k$), cohort RMSE, cohort MAE, cohort Median AE, cohort Mean Bias, cohort NASA score contribution ($S_k$). |
| **Dataset & Engine Selection** | Official test set ($N=100$ engines), segmented into the five mutually exclusive and collectively exhaustive cohorts. |
| **Control Condition** | Coarse three-stage Phase 7.1.2 baseline ($0–50$, $51–100$, $101–150$). |
| **Experimental Condition** | Fine-grained 5-stage stratification evaluated on frozen champion model predictions. |
| **Evaluation Methodology** | Masking predictions by ground truth RUL; independent metric evaluation within each cohort mask. |
| **Statistical Metrics** | RMSE, MAE, Median AE, Mean Error ($\hat{y} - y$), NASA penalty sum, percentage of total fleet NASA penalty. |
| **Expected Outputs** | `results/phase8/lifestage_finegrained_metrics.csv`, `reports/figures/phase8_lifestage_finegrained_error.png`, `reports/figures/phase8_nasa_penalty_distribution.png`. |
| **Potential Limitations** | The critical terminal cohort ($0 \le y \le 10$) contains a small engine support count in FD001 ($N \approx 5$ to $8$ engines), requiring nonparametric median reporting alongside mean metrics. |
| **Reproducibility Rules** | Fixed boundary definitions $[0, 10], [11, 30], [31, 50], [51, 100], [101, \infty)$. |
| **Acceptance Criteria** | Monotonic accuracy progression verified; terminal cohort Median AE $\le 3.5\text{ cycles}$. |

---

### Experiment 8.6 — Failure Risk Analysis & Asymmetric Loss Optimization

| Specification Dimension | Protocol Definition |
|---|---|
| **Experiment Identifier** | `EXP-8.6-RSK-ASYMMETRIC-HAZARD` |
| **Research Question** | RQ6: Quantification of dangerous overestimation vs. conservative underestimation; root-cause diagnosis of catastrophic outliers. |
| **Preregistered Hypothesis** | H6: Catastrophic errors ($|e_i| > 50\text{ c}$) occur exclusively on plateau engines ($y > 100$); dangerous late-life overestimation ($e_i > +15\text{ c}$ on $y \le 50$) occurs in $\le 6.0\%$ of engines. |
| **Independent Variables** | Error directionality (Positive = Overestimation, Negative = Underestimation), critical threshold $\tau \in \{5, 10, 15, 20\text{ cycles}\}$, operational life stage. |
| **Dependent Variables** | Dangerous Overestimation Rate (DOR), Excessive Underestimation Rate (EUR), Asymmetric Loss Ratio, Engine Outlier Hazard Index. |
| **Dataset & Engine Selection** | Official test set ($N=100$ engines). Detailed multi-sensor trajectory trace on high-penalty engines (Engine 23, Engine 78, Engine 35, etc.). |
| **Control Condition** | Symmetric zero-mean Gaussian risk assumption ($P(e > \tau) = P(e < -\tau)$). |
| **Experimental Condition** | Asymmetric industrial operational risk framework evaluated on empirical model predictions. |
| **Evaluation Methodology** | 1. Calculate Dangerous Overestimation Rate: $\text{DOR}_\tau = \frac{1}{N} \sum_{i=1}^N \mathbb{I}(\hat{y}_i - y_i > \tau \text{ and } y_i \le 50)$.<br>2. Perform forensic physical trace on outlier engines comparing sensor trends against fleet wear envelopes. |
| **Statistical Metrics** | $\text{DOR}_5, \text{DOR}_{10}, \text{DOR}_{15}$, $\text{EUR}_{10}, \text{EUR}_{20}$, NASA asymmetric score breakdown, false dispatch probability. |
| **Expected Outputs** | `results/phase8/failure_risk_metrics.csv`, `results/phase8/outlier_engine_forensic_trace.csv`, `reports/figures/phase8_risk_asymmetry_matrix.png`, `reports/figures/phase8_outlier_engine_trajectories.png`. |
| **Potential Limitations** | Uncapped training target in Phase 7 inherently permits early-life overestimation; analysis must decouple healthy plateau over-prediction from fatal late-life overestimation. |
| **Reproducibility Rules** | Deterministic risk formulas evaluated against certified test prediction table. |
| **Acceptance Criteria** | $\text{DOR}_{15} \le 6.0\%$ in the late-life regime ($RUL \le 50$); complete forensic physical explanation documented for top-3 outlier engines. |

---

### Experiment 8.7 — Final Reliability Evaluation & Deployment Certification

| Specification Dimension | Protocol Definition |
|---|---|
| **Experiment Identifier** | `EXP-8.7-REL-DEPLOYMENT-SYNTHESIS` |
| **Research Question** | RQ7: Synthesis of multi-dimensional reliability envelope and clearance for autonomous production advisory dispatch. |
| **Preregistered Hypothesis** | H7: The champion pipeline satisfies the composite benchmark for Aerospace Level 2 Maintenance Advisory Dispatch ($\ge 85.0/100$ reliability score). |
| **Independent Variables** | Operational stress factors: Sensor noise tolerance, interval coverage validity, late-life precision, maximum risk exposure. |
| **Dependent Variables** | Multi-attribute Operational Reliability Index (ORI), deployment clearance status (CERTIFIED, CONDITIONAL, REJECTED). |
| **Dataset & Engine Selection** | Synthesis of all empirical results from Experiments 8.1 through 8.6. |
| **Control Condition** | Unvalidated point-prediction deployment (heuristic rule-based dispatch). |
| **Experimental Condition** | Risk-bounded, interval-calibrated predictive maintenance dispatch framework. |
| **Evaluation Methodology** | Weighted multi-criteria decision analysis (MCDA) scoring four critical operational dimensions: Point Precision (30%), Interval Reliability (25%), Sensor Fault Tolerance (25%), Asymmetric Safety (20%). |
| **Statistical Metrics** | Composite Reliability Score ($0–100$), Safe Operating Envelope boundaries (maximum permissible sensor noise, minimum cycle depth for trusted dispatch). |
| **Expected Outputs** | `results/phase8/reliability_evaluation_matrix.csv`, `reports/phase8_final_reliability_report.md`, `reports/figures/phase8_reliability_radar_chart.png`. |
| **Potential Limitations** | Ground truth beyond C-MAPSS simulation domain is unavailable; deployment recommendations are valid strictly for FD001 operating conditions (sea-level, single operating condition). |
| **Reproducibility Rules** | Deterministic scoring algorithm with pre-registered weights. |
| **Acceptance Criteria** | Composite Reliability Score $\ge 85.0/100$; explicit operating envelope published with definitive safety limits. |
