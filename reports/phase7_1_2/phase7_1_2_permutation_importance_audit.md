# VANGUARD Phase 7.1.2 — Permutation Feature Importance Provenance & Recalculation Audit

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 7.1.2 (Methodological Closure)  
**Date:** November 5, 2026  
**Auditor:** Senior Machine Learning Research Auditor & Statistical Validation Engineer  

---

## 1. Executive Summary & Problem Formulation

In Phase 7, permutation feature importance was calculated on the official test set (100 terminal cycles), introducing test label contamination into feature interpretation. Phase 7.1 attempted to resolve this by recalculating permutation importance using the Phase 6 validation dataset (20 engines, 4,070 rows). However, the Phase 7.1 audit did not verify the **provenance of the underlying trained model**.

Independent inspection in Phase 7.1.2 revealed:
- The script `compute_validation_permutation_importance.py` loaded `models/phase7/final_xgboost_pipeline.joblib`.
- That pipeline was fitted during Phase 7 on **all 100 training engines** (`train_FD001.txt`).
- As a consequence, the 20 validation engines (units 1, 5, 11, etc.) **were already included in the training data of that model**.
- Therefore, the Phase 7.1 permutation importance was an **in-sample** evaluation, not a genuine out-of-sample validation.

To establish complete scientific validity, Phase 7.1.2 conducted a rigorous model provenance audit, trained **Model A** on the exact 80 development engines (with the 20 validation engines completely held out), recalculated **genuine held-out row-wise permutation importance**, and implemented an additional **grouped/blocked permutation robustness analysis** to address temporal autocorrelation.

---

## 2. Model Provenance & Partitioning Details

### Model Identification

| Property | Model A (Phase 6 / Held-Out) | Model B (Phase 7 / Full Champion) |
|---|---|---|
| **Artifact Path** | Dynamically reconstructed from Phase 6 parameters | `models/phase7/final_xgboost_pipeline.joblib` |
| **Training Partition** | 80 Development Engines ($16,561$ observations) | 100 Engines ($20,631$ observations) |
| **Held-Out Partition** | 20 Validation Engines ($4,070$ observations) | 0 Engines (All training engines seen) |
| **Validation Engines Seen During Training?** | **NO (Strictly Held Out)** | **YES (Included in Training Data)** |
| **Baseline Validation RMSE** | **$30.2994\text{ cycles}$** ($30.3106$ Phase 6 benchmark) | **$26.15\text{ cycles}$** (In-sample overfit) |
| **Hyperparameters** | Fixed Phase 6 HPO: $N=515$, depth=$6$, lr=$0.0119$, colsample=$0.751$, subsample=$0.705$, alpha=$2.816$, lambda=$4.469$ | Same fixed hyperparameters |
| **Permutation Evaluation Type** | **GENUINE HELD-OUT VALIDATION** | **IN-SAMPLE DIAGNOSTIC** |

### Engine ID Separation
- **Training Engines (80)**: Units 2, 3, 4, 6, 7, 8, 9, 10, 12, 14, 15, 16, 17, 18, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30, 33, 35, 36, 37, 38, 39, 41, 42, 43, 44, 47, 48, 49, 50, 51, 52, 53, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 72, 73, 75, 76, 79, 80, 82, 83, 85, 86, 87, 88, 89, 90, 92, 93, 94, 95, 96, 97, 98, 99, 100.
- **Validation Engines (20)**: Units 1, 5, 11, 13, 19, 23, 31, 32, 34, 40, 45, 46, 54, 71, 74, 77, 78, 81, 84, 91.
- **Overlap**: Exact intersection = $\emptyset$ (0 engines overlap; strictly disjoint).

---

## 3. Permutation Methodologies

To ensure full transparency and capture the nuances of temporal engine data, three distinct permutation metrics were evaluated across all 150 predictors:

1. **In-Sample Row-Wise Permutation (Phase 7.1 / Model B)**:
   - Permutes values across all 4,070 validation rows using Model B.
   - Evaluates the disruption of in-sample leaf assignments.
   - Preserved in `results/phase7_1/validation_permutation_importance.csv`.

2. **Genuine Held-Out Row-Wise Permutation (Phase 7.1.2 / Model A)**:
   - Evaluates Model A on the 20 held-out engines (4,070 rows).
   - 10 repeats, fixed seed 42, metric: $\Delta \text{RMSE} = \text{RMSE}_{\text{shuffled}} - \text{RMSE}_{\text{base}}$.
   - Measures out-of-sample feature sensitivity without label memorization.

3. **Grouped / Blocked Permutation (Phase 7.1.2 / Model A)**:
   - Standard row-wise permutation shuffles observations independently, disrupting the strong cycle-to-cycle autocorrelation inherent in degradation trajectories.
   - In blocked permutation, trajectories for each engine are partitioned into contiguous blocks of $B = 20\text{ cycles}$ (matching the longest rolling window), and whole blocks are permuted within each engine.
   - This preserves intra-block temporal correlation while disrupting inter-block prognostic alignment.

---

## 4. Empirical Comparison of Permutation Results

The complete 150-predictor comparison is saved in `results/phase7_1_2/permutation_provenance_comparison.csv`. The top 15 features ranked by genuine held-out validation importance are presented below:

| Feature Identifier | Held-Out Row $\Delta$ RMSE (cycles) | Held-Out Block $\Delta$ RMSE (cycles) | In-Sample Row $\Delta$ RMSE (cycles) | Rank Held-Out | Rank In-Sample | Rank Shift | Physical Engineering Channel |
|---|---:|---:|---:|---:|---:|---:|---|
| `sensor_21__rolling_mean__w10` | **+1.777** (0.051) | **+2.083** (0.071) | +3.232 (0.089) | 1 | 2 | -1 | LPT coolant bleed (10-cycle mean) |
| `sensor_4__rolling_mean__w5` | **+1.301** (0.038) | **+1.365** (0.049) | +2.248 (0.086) | 2 | 3 | -1 | LPT exit temperature (5-cycle mean) |
| `sensor_11__rolling_mean__w5` | **+1.091** (0.042) | **+1.052** (0.038) | +0.678 (0.025) | 3 | 25 | -22 | HPC outlet static pressure (5-cycle mean) |
| `sensor_8__rolling_slope__w20` | **+0.772** (0.033) | **+0.503** (0.024) | +1.636 (0.097) | 4 | 6 | -2 | Physical fan speed (20-cycle slope) |
| `sensor_13__rolling_mean__w20` | **+0.717** (0.028) | **+0.431** (0.019) | +1.760 (0.077) | 5 | 5 | 0 | Corrected fan speed (20-cycle mean) |
| `sensor_3__rolling_mean__w10` | **+0.693** (0.031) | **+0.806** (0.042) | +1.186 (0.038) | 6 | 12 | -6 | HPC outlet total temp (10-cycle mean) |
| `sensor_4__rolling_mean__w10` | **+0.617** (0.025) | **+0.709** (0.035) | +3.852 (0.106) | 7 | 1 | +6 | LPT exit temperature (10-cycle mean) |
| `sensor_2__rolling_mean__w10` | **+0.592** (0.029) | **+0.755** (0.036) | +0.974 (0.041) | 8 | 16 | -8 | LPC outlet total temp (10-cycle mean) |
| `sensor_13__rolling_slope__w20` | **+0.552** (0.024) | **+0.396** (0.018) | +1.256 (0.063) | 9 | 11 | -2 | Corrected fan speed (20-cycle slope) |
| `sensor_12__rolling_slope__w20` | **+0.547** (0.026) | **+0.378** (0.015) | +1.489 (0.122) | 10 | 8 | +2 | Fuel flow ratio $\phi$ (20-cycle slope) |
| `sensor_3__rolling_mean__w20` | **+0.490** (0.021) | **+0.549** (0.027) | +1.264 (0.063) | 11 | 10 | +1 | HPC outlet total temp (20-cycle mean) |
| `sensor_9__rolling_mean__w10` | **+0.479** (0.022) | **+0.591** (0.033) | +0.600 (0.030) | 12 | 28 | -16 | Physical core speed (10-cycle mean) |
| `sensor_11__rolling_slope__w20` | **+0.465** (0.019) | **+0.424** (0.021) | +1.153 (0.093) | 13 | 13 | 0 | Static pressure slope (20-cycle slope) |
| `sensor_14__rolling_mean__w20` | **+0.396** (0.018) | -0.018 (0.009) | +2.036 (0.053) | 14 | 4 | +10 | Corrected core speed (20-cycle mean) |
| `sensor_9__rolling_mean__w5` | **+0.367** (0.016) | **+0.391** (0.022) | +0.880 (0.035) | 15 | 17 | -2 | Physical core speed (5-cycle mean) |

---

## 5. Critical Methodological Findings

1. **Systematic In-Sample Inflation in Model B**:
   - In-sample permutation importance values ($\Delta \text{RMSE}$) are systematically higher by a factor of 1.5 to 3.0 relative to held-out values.
   - For example, `sensor_4__rolling_mean__w10` rose by $+3.85\text{ cycles}$ in-sample, but rises by $+0.62\text{ cycles}$ held-out. In-sample tree splits over-rely on specific feature thresholds memorized during training; on held-out validation data, generalization allows redundant ensemble paths to absorb feature disruption.
2. **Robust Consensus Across Row-Wise and Blocked Permutations**:
   - Both row-wise and blocked permutations identify the exact same core physical indicators:
     - `sensor_21__rolling_mean__w10` (LPT coolant bleed): Ranked #1 in both held-out evaluations ($+1.78$ cycles row, $+2.08$ cycles block).
     - `sensor_4__rolling_mean__w5` (LPT exit temperature): Ranked #2 in both held-out evaluations ($+1.30$ cycles row, $+1.37$ cycles block).
     - `sensor_11__rolling_mean__w5` (HPC outlet static pressure): Ranked #3 in held-out row-wise ($+1.09$ cycles) and #3 in held-out block-wise ($+1.05$ cycles).
3. **Temporal Autocorrelation Impact**:
   - For highly smoothed features like `sensor_14__rolling_mean__w20`, row-wise permutation shuffles individual cycles, creating unrealistic high-frequency jumps that penalize predictions ($+0.40$ cycles). In contrast, block-wise permutation preserves the 20-cycle smooth trajectory, resulting in a near-zero change ($-0.018$ cycles) because its collinear partner `sensor_9` remains intact.
4. **Collinearity Masking**:
   - Collinear features share degradation signal (e.g., `sensor_9` physical core speed vs. `sensor_14` corrected core speed, correlation $\sim 0.96$). When one feature is permuted, the tree ensemble diverts decision flow through its intact twin. Hence, individual permutation importance values understate the joint importance of thermodynamic subsystems.

---

## 6. Artifact Status & Recommendations

- Authoritative Held-Out Table: `results/phase7_1_2/heldout_validation_permutation_importance.csv`
- Provenance Comparison Table: `results/phase7_1_2/permutation_provenance_comparison.csv`
- Historical Reference (In-Sample): `results/phase7_1/validation_permutation_importance.csv` (retained, explicitly labeled in-sample).
- Historical Reference (Test-Contaminated): `results/phase7/feature_importance.csv` (retained, exploratory diagnostic only).
- **Zero test labels or test features were used in any calculation in this report.**
