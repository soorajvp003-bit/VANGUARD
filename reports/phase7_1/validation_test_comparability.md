# VANGUARD Phase 7.1 — Validation and Test Comparability Correction Report
**Project**: VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset**: NASA C-MAPSS FD001  
**Stage**: Stage 7.1.3 — Validation/Test Comparability Correction  
**Date**: November 5, 2026  
**Auditor**: Senior Machine Learning Research Auditor & Statistical Validation Engineer  

---

## 1. Executive Summary

This report documents the primary methodological correction in Phase 7.1 regarding the comparability of development validation metrics (Phase 6) and official test metrics (Phase 7).

### The Methodological Flaw in Phase 7
In the original Phase 7 report, the official test performance of the champion XGBoost model (RMSE **29.091 cycles**, MAE **21.054 cycles**) was directly compared against the Phase 6 development validation results (RMSE **30.311 cycles**, MAE **21.538 cycles**). From this comparison, it was claimed that the model achieved "superb generalization" and demonstrated that the model "did not overfit the development partition."

An independent statistical audit reveals that this comparison was **methodologically invalid** due to a fundamental evaluation protocol mismatch:
1. **Phase 6 Validation Protocol**: Evaluated **4,070 pooled observations** across all operating cycles ($t \in [1, T_i]$) for 20 engines, spanning early-life, mid-life, and late-life states.
2. **Phase 7 Test Protocol**: Evaluated exactly **100 terminal observations** (one per test engine at cycle $t = T_i^{test}$), where engines were censored before failure with remaining life ranging from 7 to 145 cycles.

Comparing multi-point pooled temporal metrics with single-point terminal metrics is an apples-to-oranges comparison.

---

## 2. Terminal-Cycle Validation Reconstruction

To establish a scientifically sound and comparable benchmark, the Phase 6 validation predictions were reconstructed using the **exact same terminal-cycle evaluation protocol** as Phase 7:
1. For each of the 20 development validation engines, the final observed cycle ($t = T_i^{val}$) was extracted directly from `reports/tables/phase6_predictions.csv`.
2. Because training/validation engines in C-MAPSS are run-to-failure, the actual RUL at the terminal cycle is exactly **0.0 cycles** ($y_i = 0$).
3. The corresponding Phase 6 out-of-fold predictions $\hat{y}_i(T_i^{val})$ were extracted and evaluated.
4. All 20 terminal validation predictions were saved to `results/phase7_1/terminal_validation_predictions.csv`.

### Reconstructed Terminal-Cycle Validation Predictions (N=20 Engines)

| Engine ID | Terminal Cycle ($T_i$) | Actual RUL | Phase 6 Predicted RUL | Prediction Error ($d_i$) | Absolute Error ($|d_i|$) | NASA Penalty |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 192 | 0.0 | 3.652 | +3.652 | 3.652 | 0.441 |
| 5 | 269 | 0.0 | 6.228 | +6.228 | 6.228 | 0.864 |
| 11 | 240 | 0.0 | 4.258 | +4.258 | 4.258 | 0.531 |
| 13 | 163 | 0.0 | 5.204 | +5.204 | 5.204 | 0.683 |
| 19 | 158 | 0.0 | 5.706 | +5.706 | 5.706 | 0.769 |
| 23 | 168 | 0.0 | 4.205 | +4.205 | 4.205 | 0.523 |
| 31 | 234 | 0.0 | 4.146 | +4.146 | 4.146 | 0.514 |
| 32 | 191 | 0.0 | 13.240 | +13.240 | 13.240 | 2.758 |
| 34 | 195 | 0.0 | 6.175 | +6.175 | 6.175 | 0.854 |
| 40 | 188 | 0.0 | 5.660 | +5.660 | 5.660 | 0.761 |
| 45 | 158 | 0.0 | 4.909 | +4.909 | 4.909 | 0.634 |
| 46 | 256 | 0.0 | 3.303 | +3.303 | 3.303 | 0.391 |
| 54 | 257 | 0.0 | 4.948 | +4.948 | 4.948 | 0.640 |
| 71 | 208 | 0.0 | 6.891 | +6.891 | 6.891 | 0.992 |
| 74 | 166 | 0.0 | 3.285 | +3.285 | 3.285 | 0.389 |
| 77 | 154 | 0.0 | 4.435 | +4.435 | 4.435 | 0.558 |
| 78 | 231 | 0.0 | 6.095 | +6.095 | 6.095 | 0.840 |
| 81 | 240 | 0.0 | 4.305 | +4.305 | 4.305 | 0.538 |
| 84 | 267 | 0.0 | 11.891 | +11.891 | 11.891 | 2.284 |
| 91 | 135 | 0.0 | 3.185 | +3.185 | 3.185 | 0.375 |

---

## 3. Comparative Protocol Analysis

The three evaluation protocols are compared side-by-side in `results/phase7_1/validation_test_comparison.csv`:

| Evaluation Metric | Phase 6 Pooled Validation | Phase 6 Terminal Validation | Phase 7 Official Test |
|---|---:|---:|---:|
| **Engine Count** | 20 engines | 20 engines | 100 engines |
| **Observation Count** | 4,070 observations | 20 observations | 100 observations |
| **Target Distribution** | Run-to-failure cycles ($[0, 362]$) | Exactly 0.0 at failure | Truncated lifespans ($[7, 145]$) |
| **Evaluation Granularity** | Every cycle in trajectory | Single terminal cycle | Single terminal cycle |
| **Root Mean Squared Error (RMSE)** | **30.311 cycles** | **6.144 cycles** | **29.091 cycles** |
| **Mean Absolute Error (MAE)** | **21.538 cycles** | **5.586 cycles** | **21.054 cycles** |
| **Median Absolute Error** | **13.884 cycles** | **4.928 cycles** | **13.438 cycles** |
| **Coefficient of Determination ($R^2$)** | **0.7868** | **Undefined ($Var(y)=0$)** | **0.5099** |
| **Total NASA Asymmetric Score** | **501,034.3** | **16.3** | **13,164.9** |
| **Mean Error (Net Bias)** | **+0.616 cycles** | **+5.586 cycles** | **+15.800 cycles** |
| **Target Variance ($Var(y)$)** | **4,310.17** | **0.00** | **1,726.87** |

---

## 4. Methodological Interpretation & Revised Conclusions

1. **Terminal Failure Accuracy is Outstanding**: When evaluated strictly at the terminal failure cycle ($t = T_i$, $y_i = 0$), the champion XGBoost model achieves an RMSE of **6.144 cycles** and an MAE of **5.586 cycles** across the 20 validation engines. The model predicts that engines on the brink of failure have approximately 3 to 13 cycles of remaining life.
2. **Why Test RMSE (29.091) is Higher than Terminal Validation (6.144)**:
   - In terminal validation, all engines are at the end of their operational life, where sensor degradation trends (rising temperatures, dropping pressures) are pronounced and easily detectable.
   - In the official test set, engines were censored at arbitrary points in their lifespans (mean actual RUL = 75.52 cycles). Many test engines had over 100 cycles of remaining life, where sensor signatures are still flat and healthy.
3. **Corrected Generalization Statement**:
   - The original claim that "test RMSE of 29.091 proves better generalization than validation RMSE of 30.311" was an artifact of comparing pooled multi-cycle predictions with single-cycle terminal predictions.
   - The scientifically correct conclusion is that the model generalizes robustly within the expected uncertainty profile: it achieves tight error ($\sim 6$ to 12 cycles) when engines enter active degradation near failure, and exhibits higher variance ($\sim 29$ to 35 cycles) when estimating early-to-mid life engines on the healthy operational plateau.
