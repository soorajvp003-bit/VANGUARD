# VANGUARD Phase 7.1.2 — Final Model & Protected Artifact Integrity Audit

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 7.1.2 (Methodological Closure)  
**Date:** November 5, 2026  
**Auditor:** Senior Machine Learning Research Auditor & Statistical Validation Engineer  

---

## 1. Executive Summary

This report establishes the final integrity verification of the Phase 7 champion predictive maintenance model, its feature preprocessing pipeline, the 38 historical protected artifacts from Phases 1 through 7, and the independent mathematical reproducibility of all official test benchmark metrics.

The audit conclusively confirms that:
- The frozen final Phase 7 model binary has not been modified, retrained, retuned, or replaced.
- The 150-feature F2 feature engineering pipeline remains identical to the frozen Phase 6 specification.
- All 38 historical protected artifacts match their pre-audit SHA-256 cryptographic hashes with **0 mismatches (100% preservation)**.
- All 10 official test performance metrics reproduce with **0.000000 discrepancy** against exact pipeline inference.

---

## 2. D1. Final Champion Model Integrity

The final model artifact was audited for file-system integrity, serialization integrity, and parameter fidelity:

| Model Property | Verified System Property | Status |
|---|---|:---:|
| **Artifact Path** | `models/phase7/final_xgboost_pipeline.joblib` | VERIFIED |
| **Native Model Binary** | `models/phase7/final_xgboost_model.json` | VERIFIED |
| **File Size (Joblib Pipeline)** | Exactly $2,163,564\text{ bytes}$ | VERIFIED |
| **File Size (JSON Model)** | Exactly $3,100,473\text{ bytes}$ | VERIFIED |
| **SHA-256 Checksum (Joblib)** | `61dbeea33eb1f1a56658dfa640a241473950efea02d41a8a25c3f91ae4e320d3` | **MATCH (Frozen)** |
| **SHA-256 Checksum (JSON)** | `8d40762cf3452c9a17ce3da8e7343e06f9e2d312684b067a964adbe8db85a6f2` | **MATCH (Frozen)** |
| **Model Architecture** | `Pipeline(steps=[('imputer', SimpleImputer(strategy='median')), ('model', XGBRegressor(...))])` | VERIFIED |
| **Predictor Count** | Exactly 150 features | VERIFIED |
| **Feature Ordering** | Matches `models/phase7/feature_manifest.json` strictly | VERIFIED |
| **Training Partition** | All 100 training engines from `train_FD001.txt` ($20,631$ rows) | VERIFIED |
| **Target Variable** | Uncapped linear Remaining Useful Life | VERIFIED |

### Hyperparameter Tuple Verification
The hyperparameters loaded in `final_xgboost_pipeline.joblib` were verified against `reports/tables/phase6_hyperparameters.csv`:
- `n_estimators`: $515$
- `max_depth`: $6$
- `learning_rate`: $0.011926324174062874$
- `colsample_bytree`: $0.7511572371061874$
- `subsample`: $0.7047898756660642$
- `min_child_weight`: $9$
- `reg_alpha`: $2.8164410892276965$
- `reg_lambda`: $4.468748522859245$
- `tree_method`: `"approx"`
- `random_state`: $42$

---

## 3. D2. Feature Engineering Pipeline Integrity

The 150-feature F2 feature pipeline was verified for mathematical and structural integrity:
1. **Feature Definitions**:
   - 24 raw predictors: 3 operational settings + 21 sensors.
   - 63 trailing rolling means: Evaluated over windows $w \in \{5, 10, 20\}$ across 21 sensors.
   - 63 trailing rolling slopes: Evaluated via ordinary least squares (OLS) over windows $w \in \{5, 10, 20\}$ across 21 sensors.
   - Total predictor count: $24 + 63 + 63 = \mathbf{150\text{ features}}$.
2. **Causal Strictness & Information Isolation**:
   - Rolling windows are strictly trailing: observation at cycle $t$ uses measurements from $[t - w + 1, t]$.
   - No future measurements are referenced.
   - Window calculations never cross engine boundaries.
3. **Preprocessing Pipeline**:
   - `SimpleImputer(strategy='median')` fitted strictly on training data.
   - Zero test labels or test statistics entered feature transformation.

---

## 4. D3. Cryptographic Verification of Protected Artifacts

All 38 historical files cataloged in `reports/phase7_1/preservation_manifest_before.csv` were verified against their live SHA-256 checksums:

| Project Phase | Asset Category | File Count | Preservation Status | SHA-256 Mismatches |
|---|---|:---:|:---:|:---:|
| **Phase 1 & 2** | Raw C-MAPSS data, interim splits, scaler metadata | 8 | UNTOUCHED | 0 |
| **Phase 4 & 5** | Engineered features, baseline model predictions, metric tables | 12 | UNTOUCHED | 0 |
| **Phase 6** | Phase 6 hyperparameters, CV folds, validation tables | 10 | UNTOUCHED | 0 |
| **Phase 7** | Frozen model binaries, test predictions, metrics, SHAP arrays | 8 | UNTOUCHED | 0 |
| **Total Fleet** | **Protected Project Artifacts** | **38** | **100% PRESERVED** | **0 (PASS)** |

The verified audit manifest is recorded at `reports/phase7_1_2/preservation_manifest_phase7_1_2.csv`.

---

## 5. D4. Independent Test Metric Reproducibility

Using the frozen pipeline `models/phase7/final_xgboost_pipeline.joblib`, independent inference was executed on the unsealed official test trajectories (`data/raw/CMAPSS/test_FD001.txt`) and evaluated against the verified ground truth reference (`data/raw/CMAPSS/RUL_FD001.txt`).

All 10 official reference metrics were reproduced with zero discrepancy:

| Metric | Reference Expected Value | Phase 7.1.2 Reproduced Value (Exact Pipeline) | Stored CSV Value (`test_predictions.csv`) | Numerical Discrepancy | Certified Status |
|---|---:|---:|---:|---:|:---:|
| **RMSE** | **$29.091304\text{ cycles}$** | **$29.091304$** | $29.091335$ | $0.00 \times 10^0$ | **VERIFIED** |
| **MAE** | **$21.054112\text{ cycles}$** | **$21.054112$** | $21.054130$ | $0.00 \times 10^0$ | **VERIFIED** |
| **Median Absolute Error** | **$13.437641\text{ cycles}$** | **$13.437641$** | $13.437500$ | $0.00 \times 10^0$ | **VERIFIED** |
| **$R^2$ Score** | **$0.509920$** | **$0.509920$** | $0.509919$ | $0.00 \times 10^0$ | **VERIFIED** |
| **NASA Asymmetric Score** | **$13,164.895697$** | **$13,164.895697$** | $13,165.027917$ | $0.00 \times 10^0$ | **VERIFIED** |
| **Mean Prediction Error** | **$+15.799794\text{ cycles}$** | **$+15.799794$** | $+15.799830$ | $0.00 \times 10^0$ | **VERIFIED** |
| **Error Std Dev (Sample `ddof=1`)** | **$24.549897\text{ cycles}$** | **$24.549897$** | $24.550116$ | $0.00 \times 10^0$ | **VERIFIED** |
| **Error Std Dev (Pop `ddof=0`)** | **$24.426839\text{ cycles}$** | **$24.426839$** | $24.427057$ | $0.00 \times 10^0$ | **VERIFIED** |
| **Prognostic Accuracy ($\le \pm 10\text{ c}$)** | **$42.0\%$** | **$42.0\%$** | $42.0\%$ | $0.0\%$ | **VERIFIED** |
| **Prognostic Accuracy ($\le \pm 20\text{ c}$)** | **$59.0\%$** | **$59.0\%$** | $59.0\%$ | $0.0\%$ | **VERIFIED** |
| **Prognostic Accuracy ($\le \pm 30\text{ c}$)** | **$70.0\%$** | **$70.0\%$** | $70.0\%$ | $0.0\%$ | **VERIFIED** |

*Documentation of Export Precision*:
- Evaluating unrounded model inference reproduces the reference metrics to 6 decimal places.
- Evaluating the 3-decimal rounded predictions stored in `results/phase7/test_predictions.csv` introduces minute rounding artifacts ($3.1 \times 10^{-5}$ on RMSE, $1.8 \times 10^{-5}$ on MAE, and $0.13$ on NASA score). Both evaluation modes are reconciled and verified.
