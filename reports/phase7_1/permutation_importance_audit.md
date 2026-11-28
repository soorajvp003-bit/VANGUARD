# VANGUARD Phase 7.1 — Permutation Feature Importance Audit Report
**Project**: VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset**: NASA C-MAPSS FD001  
**Stage**: Stage 7.1.4 — Permutation Feature Importance Correction  
**Date**: November 5, 2026  
**Auditor**: Senior Machine Learning Research Auditor & Statistical Validation Engineer  

---

## 1. Executive Summary

This report documents the methodological correction applied to the permutation feature importance analysis.

### The Protocol Violation in Phase 7
In Phase 7, permutation feature importance was calculated by shuffling predictors on the **official FD001 test dataset** (the 100 terminal test observations) and measuring the degradation in test RMSE. While computationally feasible, evaluating feature importance on the official test set violates standard ML experimentation guidelines: the official test set must remain reserved strictly for final, uncorrupted model evaluation and must not be used for feature attribution, model interpretation, or post-hoc diagnostic probing.

### Methodological Correction
To restore scientific rigor:
1. Permutation feature importance was **recalculated exclusively on training-derived validation data**, utilizing the 20-engine development validation partition (4,070 observations across engines 1, 5, 11, ..., 91).
2. The final champion XGBoost model was evaluated as a **fixed, frozen model** without retraining or hyperparameter re-tuning.
3. Permutation importance was measured as the increase in validation RMSE ($\Delta \text{RMSE} = \text{RMSE}_{\text{permuted}} - \text{RMSE}_{\text{baseline}}$) over 10 repeated shuffles per feature with a fixed random seed (`seed=42`).
4. The original Phase 7 test-set permutation results are preserved in `results/phase7/feature_importance.csv` and clearly re-labeled as exploratory post-hoc artifacts.

---

## 2. Corrected Validation Permutation Importance Results

The corrected permutation importance results across all 150 predictors are recorded in `results/phase7_1/validation_permutation_importance.csv`. The top 20 most influential features are displayed below:

| Rank | Feature Name | Permutation Importance ($\Delta$ RMSE in Cycles) | Error Std ($\sigma$) | Physical Channel Description |
|---:|---|---:|---:|---|
| 1 | `sensor_4__rolling_mean__w10` | **+3.852** | 0.106 | LPT exit temperature (10-cycle mean) |
| 2 | `sensor_21__rolling_mean__w10` | **+3.232** | 0.089 | LPT coolant bleed (10-cycle mean) |
| 3 | `sensor_4__rolling_mean__w5` | **+2.248** | 0.086 | LPT exit temperature (5-cycle mean) |
| 4 | `sensor_14__rolling_mean__w20` | **+2.036** | 0.053 | Corrected core speed (20-cycle mean) |
| 5 | `sensor_13__rolling_mean__w20` | **+1.760** | 0.077 | Corrected fan speed (20-cycle mean) |
| 6 | `sensor_8__rolling_slope__w20` | **+1.636** | 0.097 | Physical fan speed (20-cycle slope) |
| 7 | `sensor_9__rolling_mean__w20` | **+1.613** | 0.114 | Physical core speed (20-cycle mean) |
| 8 | `sensor_12__rolling_slope__w20` | **+1.489** | 0.122 | Fuel flow ratio $\phi$ (20-cycle slope) |
| 9 | `sensor_11__rolling_mean__w20` | **+1.463** | 0.021 | Static pressure at HPC outlet (20-cycle mean) |
| 10 | `sensor_3__rolling_mean__w20` | **+1.264** | 0.063 | Total temp at HPC outlet (20-cycle mean) |
| 11 | `sensor_13__rolling_slope__w20` | **+1.256** | 0.063 | Corrected fan speed (20-cycle slope) |
| 12 | `sensor_3__rolling_mean__w10` | **+1.186** | 0.038 | Total temp at HPC outlet (10-cycle mean) |
| 13 | `sensor_11__rolling_slope__w20` | **+1.153** | 0.093 | Static pressure (20-cycle slope) |
| 14 | `sensor_7__rolling_mean__w20` | **+1.080** | 0.050 | Total pressure at HPC outlet (20-cycle mean) |
| 15 | `sensor_8__rolling_mean__w20` | **+1.076** | 0.041 | Physical fan speed (20-cycle mean) |
| 16 | `sensor_15__rolling_mean__w10` | **+1.066** | 0.066 | Bypass ratio (10-cycle mean) |
| 17 | `sensor_9__rolling_slope__w20` | **+0.985** | 0.055 | Physical core speed (20-cycle slope) |
| 18 | `sensor_2__rolling_mean__w20` | **+0.963** | 0.047 | Total temp at LPC outlet (20-cycle mean) |
| 19 | `sensor_17__rolling_mean__w20` | **+0.932** | 0.036 | Bleed Enthalpy (20-cycle mean) |
| 20 | `sensor_4__rolling_slope__w20` | **+0.915** | 0.057 | LPT exit temperature (20-cycle slope) |

Visual figure generated at [validation_permutation_importance.png](file:///C:/Users/soora/Desktop/VANGUARD/results/phase7_1/plots/validation_permutation_importance.png).

---

## 3. Physical & Methodological Insights

1. **Complete Concordance with SHAP & Native Gain**:
   - `sensor_4__rolling_mean__w10` and `sensor_21__rolling_mean__w10` are the top two features in both SHAP global attribution and training-derived permutation importance. Shuffling either feature single-handedly increases validation RMSE by more than **3.2 to 3.8 cycles**.
2. **Dominance of Trailing Temporal Statistics**:
   - 20 of the top 20 features are **trailing rolling means and slopes**.
   - Raw instantaneous sensor readings (`sensor_4`, `sensor_11`, etc.) rank much lower, confirming that smoothed degradation trajectories and rate-of-change dynamics carry the essential prognostic signal.
3. **Collinearity and Underestimation Effect**:
   - Several sensor pairs are known from Phase 3 EDA to be strongly correlated (e.g., `sensor_9` core speed vs. `sensor_14` corrected core speed, correlation $\sim 0.96$; `sensor_11` static pressure vs. `sensor_12` fuel flow ratio).
   - In permutation importance, when one correlated feature is permuted, the decision trees can partially substitute the intact correlated partner. Consequently, the individual permutation importance values for collinear pairs underestimate their joint importance.

---

## 4. Status of Original Phase 7 Test Permutation Results

The original Phase 7 permutation table (`results/phase7/feature_importance.csv`) has been preserved untouched to maintain complete reproducibility of the Phase 7 report. It is now explicitly classified in project records as an exploratory post-hoc diagnostic, while `results/phase7_1/validation_permutation_importance.csv` serves as the authoritative, methodologically sound permutation importance benchmark.
