# VANGUARD Phase 8.0 — Research Questions & Hypotheses Preregistration

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 8.0 (Experimental Protocol Design & Preregistration)  
**Date:** November 5, 2026  
**Auditor / Lead Scientist:** Senior Machine Learning Research Scientist, Predictive Maintenance Specialist & Statistical Validation Engineer  

---

## 1. Scientific Motivation & Governance

In industrial predictive maintenance (PdM) of critical aerospace turbofan systems, point predictions of Remaining Useful Life (RUL) are insufficient for autonomous operational dispatch and maintenance planning. Reliable operational decision-making requires:
1. **Calibrated uncertainty quantification** that communicates the spread and shape of potential degradation trajectories.
2. **Statistically defensible prediction intervals** that achieve guaranteed coverage without catastrophic interval explosion.
3. **Rigorous stress testing against sensor corruption**, including noise, dropout, calibration drift, and packet loss.
4. **Life-stage degradation robustness**, guaranteeing that prognostic accuracy sharpens as failure approaches.
5. **Asymmetric failure risk modeling**, recognizing that overestimating RUL leads to uncontained in-flight mechanical failure, whereas underestimating RUL merely causes premature maintenance.

To eliminate hindsight bias, p-hacking, and post-hoc rationalization, all seven research questions and their accompanying testable, falsifiable hypotheses are preregistered below prior to any Phase 8 execution.

---

## 2. Formal Research Questions and Falsifiable Hypotheses

### Subphase 8.1: Uncertainty Quantification (UQ)

#### Research Question 1 (RQ1)
*How does prediction error vary across engines, cycle depths, and prognostic regimes, and does residual variance exhibit systematic heteroscedasticity as a function of predicted RUL?*

* **Theoretical Context**: Tree-based gradient boosting models trained with symmetric mean squared error (MSE) minimize expected squared residual across the fleet. In turbofans, early-life operations exhibit flat, un-degraded sensor readings (the healthy plateau), leading to regression-to-the-mean effects. Near failure, dynamic non-linear thermal wear produces steep sensor deviations.
* **Preregistered Hypothesis 1 (H1)**:
  Prediction errors exhibit pronounced heteroscedasticity and non-Gaussian error tails. Specifically, residual variance ($\sigma^2_e$) and mean absolute error are significantly higher in early life ($\text{RUL} > 100\text{ cycles}$) than in late life ($\text{RUL} \le 50\text{ cycles}$), satisfying:
  $$\frac{\text{MAE}(\text{Early Life})}{\text{MAE}(\text{Late Life})} \ge 3.0$$
  Furthermore, the global residual distribution exhibits positive skewness ($S > +0.50$) driven by plateau overestimation on healthy engines.

---

### Subphase 8.2: Prediction Interval Estimation (PIE)

#### Research Question 2 (RQ2)
*Can finite-sample, engine-aware prediction intervals be constructed that guarantee valid marginal coverage at $90\%$ and $95\%$ confidence levels without violating exchangeability across engine trajectories?*

* **Theoretical Context**: Standard conformal prediction assumes independent and identically distributed (i.i.d.) observations. Turbofan sensor streams are time-series trajectories with high autocorrelation, violating exchangeability at the observation level. However, exchangeability holds at the **engine level** under the C-MAPSS simulation protocol.
* **Preregistered Hypothesis 2 (H2)**:
  By establishing non-conformity scores on engine-grouped validation partitions (via Inductive Split-Conformal or Cross-Validation+), empirical prediction intervals can be constructed such that:
  1. For nominal $(1 - \alpha) = 0.90$, empirical test coverage satisfies $1 - \hat{\alpha} \ge 0.88$.
  2. For nominal $(1 - \alpha) = 0.95$, empirical test coverage satisfies $1 - \hat{\alpha} \ge 0.93$.
  3. Prediction intervals constructed via naive row-wise pooling without engine awareness exhibit severe engine-clustered coverage collapse.

---

### Subphase 8.3: Calibration Analysis

#### Research Question 3 (RQ3)
*Does the calibration of prediction intervals remain uniform across engine sub-fleets and operational life stages, or does interval efficiency degrade near failure?*

* **Theoretical Context**: A well-calibrated prediction interval must balance coverage with **sharpness** (interval width). An interval of width $[0, 300]$ trivially achieves $100\%$ coverage but provides zero actionable value to fleet maintenance managers.
* **Preregistered Hypothesis 3 (H3)**:
  While marginal coverage achieves the nominal target across the entire test fleet, life-stage conditional coverage exhibits systematic disparity:
  1. In early life ($RUL > 100$), intervals are conservative (over-coverage) with broad widths.
  2. In late life ($RUL \le 50$), intervals sharpen dramatically, but the asymmetric penalty of overestimation increases the localized Winkler Interval Score ($IS_\alpha$).
  3. Mean interval width $\bar{W}$ is strictly monotonic with respect to actual RUL:
     $$\bar{W}(\text{Late Life}) < \bar{W}(\text{Mid Life}) < \bar{W}(\text{Early Life})$$

---

### Subphase 8.4: Sensor Robustness & Environmental Corruption

#### Research Question 4 (RQ4)
*How resilient is the frozen Phase 7 champion pipeline against sensor signal corruption, including additive Gaussian noise, random packet loss, consecutive sensor freeze, individual sensor dropout, and systemic calibration drift?*

* **Theoretical Context**: Phase 7.1.2 established that `sensor_21` (LPT coolant bleed) and `sensor_4` (LPT exit temperature) are the dominant prognostic drivers. In operational flight regimes, sensor transducers experience electrical noise, mechanical vibration, fouling, and telemetry drops.
* **Preregistered Hypothesis 4 (H4)**:
  1. **Noise Tolerance**: The pipeline maintains stable performance (RMSE increase $\le 10\%$) under Gaussian noise perturbations up to $0.10 \times \sigma_{\text{sensor, train}}$, but degrades non-linearly when noise exceeds $0.25 \times \sigma$.
  2. **Top-Sensor Vulnerability**: Zeroing or dropping `sensor_21` or `sensor_4` induces disproportionate performance degradation ($\Delta \text{RMSE} \ge 25\%$), whereas dropping non-prognostic or constant sensors (`sensor_1`, `sensor_5`, `sensor_10`, `sensor_16`) induces zero statistically detectable degradation ($\Delta \text{RMSE} \le 1.0\%$).
  3. **Consecutive Packet Loss**: Consecutive missingness bursts ($k \ge 5\text{ cycles}$) degrade rolling slope features ($w=5, 10, 20$) significantly faster than rolling mean features.

---

### Subphase 8.5: Engine Life-Stage Robustness

#### Research Question 5 (RQ5)
*Across five fine-grained operational life stages ($0–10$, $11–30$, $31–50$, $51–100$, $>100$ cycles), does prognostic precision monotonically improve as engines progress toward run-to-failure endpoints?*

* **Theoretical Context**: Turbofan degradation mechanics dictate that physical wear acceleration manifests predominantly in the final 30–50 operating cycles. 
* **Preregistered Hypothesis 5 (H5)**:
  Model error metrics are strictly non-increasing as actual RUL approaches zero:
  $$\text{MAE}(0–10) \le \text{MAE}(11–30) \le \text{MAE}(31–50) < \text{MAE}(51–100) < \text{MAE}(>100)$$
  Specifically, within the critical terminal window ($RUL \le 10\text{ cycles}$), the median absolute error will not exceed **$3.5\text{ cycles}$**, demonstrating actionable operational fidelity for emergency grounding.

---

### Subphase 8.6: Failure Risk Analysis & Asymmetric Loss

#### Research Question 6 (RQ6)
*What proportion of prediction errors represent dangerous late-maintenance overestimations versus conservative early-maintenance underestimations, and what are the primary root causes of catastrophic prediction outliers?*

* **Theoretical Context**: The NASA C-MAPSS scoring metric penalizes overestimation ($\hat{y} - y > 0$) exponentially more severely ($e^{d/10}-1$) than underestimation ($e^{-d/13}-1$). In Phase 7, two engines (Engine 23 and Engine 78) contributed over $60\%$ of the entire fleet penalty.
* **Preregistered Hypothesis 6 (H6)**:
  1. Catastrophic outlier errors ($|e_i| > 50\text{ cycles}$) occur exclusively on engines censored during the early-life healthy plateau ($RUL > 100\text{ cycles}$).
  2. In the critical late-life window ($RUL \le 50\text{ cycles}$), dangerous overestimation exceeding $+15\text{ cycles}$ occurs in fewer than **$6.0\%$** of engines (at most 2 of the 33 engines).
  3. Dangerous overestimation is strongly correlated with sensor readings that deviate slower than the fleet-average degradation trajectory (atypical slow-wear physics).

---

### Subphase 8.7: Final Reliability Evaluation & Deployment Clearance

#### Research Question 7 (RQ7)
*Under what operational boundaries, maintenance thresholds, and sensor integrity conditions can the VANGUARD Phase 7 pipeline be certified as safe for autonomous production deployment?*

* **Theoretical Context**: Deployment certification requires establishing an operational envelope that specifies when predictions should be trusted, when prediction intervals require human maintenance review, and when sensor data corruption requires graceful degradation fallback.
* **Preregistered Hypothesis 7 (H7)**:
  A composite reliability score incorporating point-prediction precision, interval coverage, noise resilience, and late-life safety can be defined such that the champion pipeline satisfies the minimum threshold for **Aerospace Level 2 Maintenance Advisory Dispatch** ($\ge 85.0/100$ overall reliability score).

---

## 3. Preregistration Governance Statement

These seven research questions, hypotheses, and quantitative thresholds are formally locked. No hypothesis may be retroactively altered, replaced, or discarded based on experimental outcomes during Phase 8 execution.
