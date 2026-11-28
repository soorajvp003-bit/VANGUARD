# VANGUARD Phase 7.1 — Initial Project Audit & Inspection Report
**Project**: VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset**: NASA C-MAPSS FD001 Turbofan Degradation Simulation  
**Stage**: Stage 7.1.1 — Complete Project Inspection  
**Date**: November 5, 2026  
**Auditor**: Senior Machine Learning Research Auditor, Statistical Validation Engineer and Scientific Documentation Specialist  

---

## 1. Project Directory Structure

The complete VANGUARD workspace was inspected following the completion of Phase 7:

```
VANGUARD/
├── data/
│   ├── raw/CMAPSS/               # Pristine raw files: train_FD001.txt, test_FD001.txt, RUL_FD001.txt
│   ├── interim/                  # Split and labeled CSVs: train_labeled.csv, validation_labeled.csv, test_FD001_labeled.csv
│   └── processed/                # Scaled feature matrices and split manifests
├── src/vanguard/
│   ├── analysis/                 # EDA, correlations, feature selection
│   ├── data/                     # Raw loaders, sequences, validation
│   ├── models/                   # Phase 5, Phase 6, Phase 6.1, and Phase 7 modules (phase7_evaluation.py)
│   ├── preprocessing/            # RUL calculation, splitting, scaling, feature engineering
│   └── visualization/            # Plotting modules across phases
├── tests/                        # 79 automated pytest tests across all phases (all passing)
├── notebooks/                    # 01 to 07_independent_test_evaluation.ipynb
├── models/phase7/                # Final champion XGBoost model, pipeline, and feature manifest
├── results/phase7/               # Original Phase 7 outputs: test_predictions.csv, test_metrics.csv, etc.
├── results/phase7/plots/         # Original Phase 7 plots: actual_vs_predicted_test.png, SHAP plots
├── reports/
│   ├── phase5_audit/             # Phase 5 post-implementation audit
│   ├── phase6_1_audit/           # Phase 6.1 audit (Status: PASS)
│   ├── phase7/                   # Phase 7 reports: phase7_initial_audit.md, phase7_final_report.md
│   └── phase7_1/                 # Current Phase 7.1 research audit directory
└── requirements.txt              # Environment dependencies (including shap==0.51.0)
```

---

## 2. Existing Phase 1–7 Artifacts

All key historical artifacts from Phases 1 through 7 were located and confirmed intact:
- **Phase 1–4**: Feature definitions, EDA findings, data loaders, and feature provenance tables.
- **Phase 5 & 5.1**: Baseline modeling tables (`phase5_experiment_results.csv`, `phase5_predictions.csv`) and audit documentation.
- **Phase 6 & 6.1**: Advanced modeling tables (`phase6_experiment_results.csv`, `phase6_hyperparameters.csv`, `phase6_predictions.csv`, `phase6_optimization_history.csv`, `phase6_cv_results.csv`), and comprehensive audit report (`reports/phase6_1_audit/PHASE6_1_AUDIT_REPORT.md`).
- **Phase 7**: Serialized pipeline (`models/phase7/final_xgboost_pipeline.joblib`), native booster (`models/phase7/final_xgboost_model.json`), test prediction records (`results/phase7/test_predictions.csv`), test metrics (`results/phase7/test_metrics.csv`), SHAP summary tables and plots, and technical report (`reports/phase7/phase7_final_report.md`).

---

## 3. Source Files Inspected

- `src/vanguard/models/phase7_evaluation.py`: Implements test dataset verification, terminal feature extraction, final model training, prediction, metric calculation, feature importance, and SHAP TreeExplainer routines.
- `scripts/run_phase7.py`: CLI execution script orchestrating the Phase 7 workflow.
- `scripts/verify_phase7.py`: Verification script validating Phase 7 artifacts.
- `tests/test_phase7_evaluation.py`: 10 pytest tests covering NASA scoring, dataset schema, feature alignment, model loading, and predictions.
- `notebooks/07_independent_test_evaluation.ipynb`: Fully executed Jupyter notebook with 22 cells containing outputs, tables, and embedded figures.

---

## 4. Existing Model Configuration

- **Model Type**: `XGBoostRegressor` wrapped in scikit-learn `Pipeline([('imputer', SimpleImputer(strategy='median', keep_empty_features=True)), ('model', XGBRegressor)])`.
- **Feature Schema**: `F2_temporal_means_slopes` (150 predictors: 3 settings, 21 raw sensors, 63 rolling means, 63 rolling slopes across windows 5, 10, 20 cycles).
- **Hyperparameters**:
  - `colsample_bytree`: 0.751157
  - `learning_rate`: 0.011926
  - `max_depth`: 6
  - `min_child_weight`: 9
  - `n_estimators`: 515
  - `reg_alpha`: 2.816441
  - `reg_lambda`: 4.468749
  - `subsample`: 0.704790
  - `tree_method`: "approx"
  - `random_state`: 42
- **Training Set**: Full 100 engines from `train_FD001.txt` (20,631 cycles, mean target RUL: 107.81 cycles).

---

## 5. Existing Validation Data Availability

- `data/interim/validation_labeled.csv`: Exactly 20 engines (`unit_number` 1, 5, 11, 13, 19, 23, 31, 32, 34, 40, 45, 46, 54, 71, 74, 77, 78, 81, 84, 91), totaling 4,070 observations.
- `reports/tables/phase6_predictions.csv`: Contains all 4,070 row-level out-of-fold validation predictions from Phase 6, including cycle index, actual RUL, predicted RUL, and residuals.
- **Terminal Validation Points**: For all 20 validation engines, the terminal cycles (cycle $T_i^{val}$ where actual RUL = 0.0) are completely recoverable from `phase6_predictions.csv`.

---

## 6. Existing Test Prediction Availability

- `results/phase7/test_predictions.csv`: Exactly 100 rows corresponding to engines 1 through 100 at their last observed cycle.
- Columns: `unit_number`, `last_observed_cycle`, `actual_rul`, `predicted_rul`, `prediction_error`, `absolute_error`, `squared_error`, `nasa_penalty`.
- All engine IDs 1..100 are strictly continuous and match `data/raw/CMAPSS/RUL_FD001.txt`.

---

## 7. Existing Feature Importance Methodology

- **Native Importance**: Extracted from XGBoost booster using `get_score(importance_type="gain")`, `weight`, and `cover`. Mapped via predictor index to column names.
- **Permutation Importance**: In Phase 7, permutation importance was computed on the 100 test terminal observations. While technically functional, this violated experimental protocol by using the test set for feature attribution rather than reserving it solely for final evaluation.

---

## 8. Existing Sensor Mapping

- Phase 7 report incorrectly identified `sensor_21` as "HPT coolant bleed" (which is actually `sensor_20` W31). `sensor_21` is Low Pressure Turbine (LPT) coolant bleed (W32).
- Other key sensors (`sensor_4`: LPT exit temperature; `sensor_15`: bypass ratio) were correctly mapped.

---

## 9. Existing Metric Implementation

- Metric definitions: `prediction_error = predicted_RUL - actual_RUL`, `residual = actual_RUL - predicted_RUL`.
- NASA asymmetric score:
  $d_i = \hat{y}_i - y_i$. If $d_i \ge 0$, penalty $= \exp(d_i / 10) - 1$; if $d_i < 0$, penalty $= \exp(-d_i / 13) - 1$.
- Evaluated on test predictions: RMSE 29.091, MAE 21.054, $R^2$ 0.5099, NASA score 13,164.9.

---

## 10. Identified Discrepancies and Methodological Concerns

1. **Validation vs. Test Protocol Mismatch**: Phase 6 validation reported pooled multi-cycle metrics (4,070 rows, RMSE 30.311), while Phase 7 test reported single terminal-cycle metrics (100 rows, RMSE 29.091). Directly comparing them was methodologically invalid.
2. **Permutation Importance on Test Set**: Official test data was used for permutation importance in Phase 7.
3. **Sensor 21 Naming Error**: Labeled as "HPT coolant bleed" instead of "LPT coolant bleed".
4. **Generalization Claims Overstatement**: Claiming "near-perfect late-life prediction" and that lower test RMSE proved zero overfitting without noting the protocol and granularity differences.
5. **RUL Capping Claim Context**: Phase 6 validation RMSE of 13.287 cycles was cited without clarifying that it was evaluated on a capped target ($RUL_{capped} \le 125$) on pooled cycles.

---

## 11. Planned Execution Sequence for Phase 7.1

1. Create preservation manifest before any modifications (`preservation_manifest_before.csv`).
2. Reverity all test metrics and document precision nuances (`test_metric_reverification.md`).
3. Extract Phase 6 terminal validation predictions and compute comparable terminal validation metrics (`validation_test_comparability.md`, `terminal_validation_predictions.csv`, `validation_test_comparison.csv`).
4. Recompute permutation importance on training-derived validation data without touching the test set (`validation_permutation_importance.csv`, `permutation_importance_audit.md`).
5. Audit and correct sensor mappings against authoritative NASA documentation (`sensor_mapping_reference.csv`, `sensor_mapping_audit.md`).
6. Audit SHAP explainability additivity and directional claims (`shap_audit.md`).
7. Audit late-life accuracy and engine error claims with stratified statistics (`engine_error_claims_audit.md`).
8. Analyze $R^2$ variance mathematics and counterfactual scenarios (`generalization_interpretation_audit.md`).
9. Audit provenance of RUL capping results (`rul_capping_claim_audit.md`).
10. Generate corrected technical documentation (`phase7_corrected_report.md` and `phase7_1_final_research_audit.md`).
11. Run automated verification and test suite (`phase7_1_verification.json`).
12. Verify preservation manifest after completion (`preservation_manifest_after.csv`).
