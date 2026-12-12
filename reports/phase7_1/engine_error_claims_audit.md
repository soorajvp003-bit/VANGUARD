# VANGUARD Phase 7.1 — Late-Life Accuracy & Engine Error Claims Audit
**Project**: VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset**: NASA C-MAPSS FD001  
**Stage**: Stage 7.1.7 — Engine Error & Life-Stage Verification  
**Date**: November 5, 2026  
**Auditor**: Senior Machine Learning Research Auditor & Statistical Validation Engineer  

---

## 1. Executive Summary

This report documents the empirical audit of claims made in Phase 7 regarding engine-level accuracy, late-life prediction fidelity, and the root causes of major prediction errors on the official test set.

### Headline Audit Findings
1. **Late-Life Accuracy Claims Contextualized**:
   - The Phase 7 report asserted "near-perfect late-life prediction" and "sub-cycle accuracy on engines entering degradation," citing Engine 100 ($|d| = 0.071$) and Engine 90 ($|d| = 0.254$).
   - An audit of the complete group of 33 late-life test engines ($\text{Actual RUL} \le 50$) reveals an aggregate **MAE of 6.890 cycles** and an **RMSE of 10.720 cycles**.
   - *Verdict*: While an MAE of 6.89 cycles on engines with up to 50 cycles remaining is clinically strong, describing it as "near-perfect sub-cycle accuracy" generalized isolated individual examples to the whole cohort. The claim is revised to state that the model achieves strong prognostic accuracy (MAE $\approx 6.9$ cycles) in late life.
2. **NASA Penalty Concentration Verified**:
   - Confirmed: **Engine 23** (4,450.8 penalty points, 33.8%) and **Engine 78** (3,513.4 penalty points, 26.7%) combined account for **60.5% (7,964.2 points)** of the total test set NASA score (13,164.9).
   - This mathematically proves that the high NASA score is driven by extreme exponential penalties on a tiny fraction of early-life overestimations, rather than pervasive model failure.
3. **Early-Life Plateau Correlation**:
   - The five worst engines (Engines 23, 78, 15, 67, 65) all exhibit actual RUL $> 75$ cycles. In this regime, physical turbofan degradation has not yet manifested in measurable sensor drifts.

---

## 2. Stratified Life-Stage Error Performance Table

The 100 test engines were stratified into three operational life stages based on actual ground-truth RUL:

| Operational Life Stage | Actual RUL Range | Engine Count | RMSE (cycles) | MAE (cycles) | Median Absolute Error | Mean Error (Bias) |
|---|:---:|:---:|---:|---:|---:|---:|
| **Late Life (Imminent Failure)** | $0 \le \text{RUL} \le 50$ | 33 engines | **10.720** | **6.890** | **3.869** | **+3.884** |
| **Mid Life (Active Degradation)** | $51 \le \text{RUL} \le 100$ | 34 engines | **35.084** | **29.662** | **29.572** | **+23.548** |
| **Early Life (Healthy Plateau)** | $101 \le \text{RUL} \le 150$ | 33 engines | **34.372** | **26.350** | **18.893** | **+19.733** |
| **Full Official Test Cohort** | All ($7 \le \text{RUL} \le 145$) | 100 engines | **29.091** | **21.054** | **13.438** | **+15.800** |

---

## 3. Detailed Audit of Specific Engine Claims

### A. Late-Life Exemplars vs. Cohort Reality
- **Selected Examples Cited in Phase 7**:
  - Engine 100: Actual RUL = 20.0, Pred RUL = 20.071, Error = $+0.071$ cycles.
  - Engine 90: Actual RUL = 28.0, Pred RUL = 28.254, Error = $+0.254$ cycles.
  - Engine 35: Actual RUL = 11.0, Pred RUL = 10.638, Error = $-0.362$ cycles.
- **Audit Findings**:
  - Across the 33 late-life engines, 14 engines had absolute errors $\le 3.0$ cycles, 22 had errors $\le 10.0$ cycles, and the worst late-life engine had an error of $29.2$ cycles (Engine 81: actual 8.0, predicted 37.2).
  - *Correction*: The narrative is updated to state that the model demonstrates low median error ($3.87$ cycles) in late life, while acknowledging that late-life errors range from $0.07$ to $29.2$ cycles.

### B. NASA Loss Concentration on Engines 23 and 78
- The asymmetric loss function penalizes positive errors ($d > 0$) as $\exp(d / 10) - 1$:
  - **Engine 23**: Actual RUL = 113.0, Predicted RUL = 197.011, $d = +84.011$.
    $$\text{Penalty} = \exp(8.4011) - 1 = 4,450.8 \quad (33.81\% \text{ of total})$$
  - **Engine 78**: Actual RUL = 107.0, Predicted RUL = 188.646, $d = +81.646$.
    $$\text{Penalty} = \exp(8.1646) - 1 = 3,513.4 \quad (26.69\% \text{ of total})$$
  - Combined penalty for 2 engines: **7,964.2 points (60.50%)**.
  - All other 98 test engines combined contribute only **5,200.7 points (39.50%)**.
- *Significance*: Over 60% of the reported NASA score is an artifact of the exponential penalty on two early-life engines whose degradation had not yet commenced.

---

## 4. Trajectory Length vs. Prediction Error Analysis

The hypothesis that short observation histories cause larger errors was evaluated:
- Engines with trajectory length $\le 100$ cycles ($N=34$): Mean Absolute Error = **22.56 cycles**.
- Engines with trajectory length $> 100$ cycles ($N=66$): Mean Absolute Error = **20.28 cycles**.
- Correlation between trajectory length and absolute error: **$r = -0.098$** (weak negative correlation).
- *Finding*: Trajectory length alone is not the primary driver of error. Rather, the **ratio of elapsed cycles to total lifespan** governs error: engines that are far from failure (low wear ratio) have sensor readings indistinguishable from healthy baseline engines, causing the model to default toward the training mean (~107 to 180 cycles).

---

## 5. Conclusion

Phase 7.1 formally qualifies the Phase 7 claims:
1. Late-life prediction is robust (MAE 6.89 cycles, median 3.87 cycles), but individual sub-cycle examples do not represent the entire late-life cohort.
2. The claim that Engines 23 and 78 generate $> 60\%$ of the NASA score is mathematically verified.
3. Early-life errors are caused by physical sensor plateauing rather than trajectory brevity alone.
