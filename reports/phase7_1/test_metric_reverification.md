# VANGUARD Phase 7.1 — Test Metric Independent Reverification Report
**Project**: VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset**: NASA C-MAPSS FD001  
**Stage**: Stage 7.1.2 — Test Metric Reverification  
**Date**: November 5, 2026  
**Auditor**: Senior Machine Learning Research Auditor & Statistical Validation Engineer  

---

## 1. Executive Summary

This report documents the independent reverification of the official test metrics reported in Phase 7 for the champion XGBoost F2 model evaluated on the 100 NASA C-MAPSS FD001 test engines. The evaluation was conducted without retraining or altering the final model pipeline (`models/phase7/final_xgboost_pipeline.joblib`).

### Key Reverification Finding
- **Mathematical Exactness**: When recomputed from the unrounded floating-point model predictions directly from the preserved pipeline, the reproduced metrics match `results/phase7/test_metrics.csv` with **zero discrepancy ($0.00 \times 10^0$) across all 12 evaluation metrics**.
- **Rounding Artifact Identified**: When recomputed from the 3-decimal rounded values stored in `results/phase7/test_predictions.csv`, a negligible rounding artifact of $3.1 \times 10^{-5}$ cycles in RMSE and $0.13$ in the exponential NASA score is observed. This fully explains and resolves any apparent numerical variance.
- **Engine Alignment**: Confirmed that all 100 predictions correspond strictly to engine IDs 1 through 100 in unbroken sequence and match the 100 ground-truth values in `data/raw/CMAPSS/RUL_FD001.txt`.

---

## 2. Independent Metric Reverification Table

| Metric Name | Phase 7 Reported Value | Recalculated from Pipeline (Raw Float) | Recalculated from CSV (3 Decimals) | Absolute Discrepancy (Raw) | Reverification Status |
|---|---:|---:|---:|---:|:---:|
| **Root Mean Squared Error (RMSE)** | **29.091304** | **29.091304** | 29.091335 | **0.000000** | **PASS** |
| **Mean Absolute Error (MAE)** | **21.054112** | **21.054112** | 21.054130 | **0.000000** | **PASS** |
| **Coefficient of Determination ($R^2$)** | **0.509920** | **0.509920** | 0.509919 | **0.000000** | **PASS** |
| **NASA Asymmetric Score** | **13,164.895697** | **13,164.895697** | 13,165.027917 | **0.000000** | **PASS** |
| **Median Absolute Error** | **13.437641** | **13.437641** | 13.437500 | **0.000000** | **PASS** |
| **Maximum Absolute Error** | **84.010666** | **84.010666** | 84.011000 | **0.000000** | **PASS** |
| **Minimum Absolute Error** | **0.070566** | **0.070566** | 0.071000 | **0.000000** | **PASS** |
| **Error Standard Deviation ($\sigma$)** | **24.549897** | **24.549897** | 24.549910 | **0.000000** | **PASS** |
| **Mean Prediction Error ($\mu$)** | **+15.799794** | **+15.799794** | +15.799830 | **0.000000** | **PASS** |
| **Accuracy within $\pm 10$ cycles** | **42.000000%** | **42.000000%** | 42.000000% | **0.000000** | **PASS** |
| **Accuracy within $\pm 20$ cycles** | **59.000000%** | **59.000000%** | 59.000000% | **0.000000** | **PASS** |
| **Accuracy within $\pm 30$ cycles** | **70.000000%** | **70.000000%** | 70.000000% | **0.000000** | **PASS** |

All verified metrics have been persisted to `results/phase7_1/verified_test_metrics.csv`.

---

## 3. Error and Residual Sign Conventions

The sign conventions were formally audited across code, tables, and plots:
- **Prediction Error**:
  $$d_i = \hat{y}_i - y_i = \text{predicted\_rul} - \text{actual\_rul}$$
  - $d_i > 0$: Late prediction / Overestimation (engine assumed healthier than reality).
  - $d_i < 0$: Early prediction / Underestimation (engine flagged for maintenance early).
- **Residual**:
  $$e_i = y_i - \hat{y}_i = \text{actual\_rul} - \text{predicted\_rul} = -d_i$$
- **Mean Bias**: The mean prediction error is **+15.800 cycles**, indicating a net tendency to overestimate remaining life in the healthy early-life plateau.

---

## 4. NASA Asymmetric Scoring Function Audit

The standard NASA C-MAPSS asymmetric loss function was audited:
$$s_i = \begin{cases} 
\exp\left(\frac{d_i}{10}\right) - 1 & \text{if } d_i \ge 0 \quad (\text{overestimation}) \\
\exp\left(-\frac{d_i}{13}\right) - 1 & \text{if } d_i < 0 \quad (\text{underestimation})
\end{cases}$$
$$S = \sum_{i=1}^{100} s_i$$

### Analytical Unit Test Cases:
1. $d = 0$: $s = \exp(0) - 1 = 0.0$ (Zero penalty for exact prediction).
2. $d = +10$ (10 cycles late): $s = \exp(1) - 1 \approx 1.71828$.
3. $d = -13$ (13 cycles early): $s = \exp(1) - 1 \approx 1.71828$.
4. **Asymmetry Ratio**: For an error magnitude of 20 cycles:
   - Late penalty ($d = +20$): $\exp(2) - 1 = 6.389$.
   - Early penalty ($d = -20$): $\exp(20/13) - 1 = 3.655$.
   - Overestimating by 20 cycles is penalized $1.75\times$ more severely than underestimating by 20 cycles.
5. **Numerical Overflow Safety**: For the largest overestimation observed in the test set (Engine 23, $d = +84.011$ cycles), penalty is $\exp(8.4011) - 1 \approx 4,450.8$. Standard IEEE 754 64-bit float handles values up to $10^{308}$, well above this range.

---

## 5. Conclusion

The reported Phase 7 test evaluation metrics are mathematically authentic, fully reproducible, and verified with zero error.
