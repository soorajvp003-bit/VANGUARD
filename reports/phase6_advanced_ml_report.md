# VANGUARD Phase 6 — Advanced ML Modeling

**Date:** 2026-11-05  
**Dataset:** NASA C-MAPSS FD001  
**Validation:** fixed Phase 2 seed-42 partition (80 training / 20 validation engines)  
**Modeling test-data access:** none; only `train_FD001.txt` was loaded by Phase 6 modeling.

## Executive summary

The controlled suite recorded **30 randomized-search trials** across XGBoost and LightGBM and **18 final validation experiments**. The primary model-selection criterion was mean five-fold GroupKFold RMSE on uncapped RUL using training engines only. The final validation engines were used for fixed comparative evaluation after model configurations were defined.

The fixed validation partition was already used in Phase 5, so it is a benchmark for comparison rather than an untouched test set. FD001 is simulated data and these measurements do not establish aircraft maintenance suitability.

## Research objectives and dataset

Phase 6 compares XGBoost and LightGBM with Phase 5, evaluates temporal feature representations, checks sensitivity to RUL capping, and records pooled, per-engine, runtime, and model-size measurements.

The training data contains 16,561 rows from 80 engines; validation contains 4,070 rows from 20 engines. The split matches Phase 2, Phase 4, and Phase 5 records with seed 42 and 0 overlapping engines.

## Experimental methodology

Hyperparameter search used `RandomizedSearchCV` with five `GroupKFold` folds grouped by engine ID. Raw F1 used 30 trials per model; F2 and F3 used 5 trials per model and configuration. The search evaluated uncapped RUL and selected by mean fold RMSE. Optuna was absent from the audited environment, so the built-in scikit-learn search was used.

All imputation is a median `SimpleImputer` inside the estimator pipeline. In CV, the imputer is fitted separately within each training fold. Tree models are not scaled. The startup-row exclusion sensitivity analysis runs on training-only grouped folds and drops rows with missing temporal predictors; it does not consult the final validation targets.

The optimization uses a single outer search job and at most two CPU threads per estimator. XGBoost tests `hist` and `approx`; LightGBM bagging is enabled with `subsample_freq=1`. Model versions, parameters, warnings, fold metrics, and timing records are stored in the tables.

## Models and feature configurations

- XGBoost: squared-error `XGBRegressor`, CPU execution, randomized ranges for estimators, depth, learning rate, row/column sampling, child weight, L1/L2 penalties, and tree method.
- LightGBM: regression `LGBMRegressor`, CPU execution, randomized ranges for estimators, leaves, depth, learning rate, row/column sampling, minimum child samples, and L1/L2 penalties. Bagging frequency is explicitly positive.
- F1: 21 sensors plus three operating settings (24 predictors).
- F2: raw features plus trailing means and slopes at 5, 10, and 20 cycles (150 predictors).
- F3: complete documented Phase 4 temporal representation (360 predictors).
- Sensitivity ablations: training-identified constant sensor removal and operating settings excluded.

The raw F1 default model runs are fixed library-default references. They do not participate in tuning or feature selection. The two target definitions are recorded in separate experiments; capped-target rows use parameters selected with uncapped training-only CV and are not ranked with uncapped rows.

## Hyperparameter optimization and cross-validation

| model_name | feature_configuration | trials | mean_cv_rmse | std_cv_rmse | mean_cv_mae | search_seconds |
| ---------- | --------------------- | ------ | ------------ | ----------- | ----------- | -------------- |
| xgboost    | F1_raw                | 30     | 44.402       | 2.529       | 31.694      | 4866.669       |

The best feature representation per model was selected using internal CV only:

| model_name | selected_feature_configuration | selected_trial_id                                                   | mean_cv_rmse | cv_rmse_sd | mean_cv_mae |
| ---------- | ------------------------------ | ------------------------------------------------------------------- | ------------ | ---------- | ----------- |
| lightgbm   | F2_temporal_means_slopes       | phase6_cv_lightgbm__F2_temporal_means_slopes__RUL__seed42__trial003 | 42.342       | 2.107      | 29.448      |
| xgboost    | F2_temporal_means_slopes       | phase6_cv_xgboost__F2_temporal_means_slopes__RUL__seed42__trial005  | 42.069       | 2.463      | 29.178      |

The fold ledger includes 150 grouped fold records; all reported group folds have zero engine overlap. Full trial parameters and fold-level RMSE/MAE are available in `reports/tables/phase6_optimization_history.csv`, `phase6_cv_results.csv`, and `phase6_cv_fold_manifest.csv`.

## Final validation results

Pooled scores below use all retained validation rows; engine summaries average or take the median of the 20 engine-specific scores. Capped and uncapped target metrics are kept separate.

### Uncapped RUL

| experiment_id                                                                     | model_name | feature_configuration    | rmse   | mae    | r2    | mean_engine_rmse | median_engine_rmse | worst_engine_rmse | training_duration_seconds | inference_duration_seconds | model_size_bytes | execution_status |
| --------------------------------------------------------------------------------- | ---------- | ------------------------ | ------ | ------ | ----- | ---------------- | ------------------ | ----------------- | ------------------------- | -------------------------- | ---------------- | ---------------- |
| phase6_final__lightgbm__F1_constants_removed__RUL__training_median_imputation     | lightgbm   | F1_constants_removed     | 35.146 | 26.032 | 0.713 | 32.029           | 33.640             | 61.527            | 1.790                     | 0.186                      | 885084           | completed        |
| phase6_final__xgboost__F1_constants_removed__RUL__training_median_imputation      | xgboost    | F1_constants_removed     | 35.180 | 25.938 | 0.713 | 32.020           | 33.295             | 62.409            | 2.657                     | 0.055                      | 774612           | completed        |
| phase6_final__lightgbm__F1_raw__RUL__training_median_imputation                   | lightgbm   | F1_raw                   | 35.146 | 26.032 | 0.713 | 32.029           | 33.640             | 61.527            | 1.876                     | 0.181                      | 886946           | completed        |
| phase6_default_baseline__lightgbm__F1_raw__RUL__training_median_imputation        | lightgbm   | F1_raw                   | 35.675 | 26.004 | 0.705 | 32.710           | 34.194             | 61.486            | 2.707                     | 0.295                      | 1101682          | completed        |
| phase6_final__xgboost__F1_raw__RUL__training_median_imputation                    | xgboost    | F1_raw                   | 35.154 | 25.950 | 0.713 | 32.037           | 33.414             | 62.028            | 2.791                     | 0.055                      | 774526           | completed        |
| phase6_default_baseline__xgboost__F1_raw__RUL__training_median_imputation         | xgboost    | F1_raw                   | 35.587 | 25.895 | 0.706 | 32.547           | 33.696             | 61.773            | 3.564                     | 0.060                      | 1063206          | completed        |
| phase6_final__lightgbm__F1_without_settings__RUL__training_median_imputation      | lightgbm   | F1_without_settings      | 35.075 | 25.984 | 0.715 | 31.957           | 33.320             | 61.381            | 1.786                     | 0.249                      | 883369           | completed        |
| phase6_final__xgboost__F1_without_settings__RUL__training_median_imputation       | xgboost    | F1_without_settings      | 35.140 | 25.901 | 0.714 | 31.996           | 33.341             | 62.075            | 2.833                     | 0.053                      | 775137           | completed        |
| phase6_final__lightgbm__F2_temporal_means_slopes__RUL__training_median_imputation | lightgbm   | F2_temporal_means_slopes | 31.244 | 22.215 | 0.774 | 28.689           | 23.753             | 52.217            | 9.362                     | 0.292                      | 655812           | completed        |
| phase6_final__xgboost__F2_temporal_means_slopes__RUL__training_median_imputation  | xgboost    | F2_temporal_means_slopes | 30.311 | 21.538 | 0.787 | 27.677           | 23.595             | 51.309            | 62.607                    | 0.126                      | 2108583          | completed        |
| phase6_final__lightgbm__F3_full_temporal__RUL__training_median_imputation         | lightgbm   | F3_full_temporal         | 31.151 | 22.588 | 0.775 | 28.489           | 26.199             | 47.182            | 53.742                    | 0.652                      | 2095921          | completed        |
| phase6_final__xgboost__F3_full_temporal__RUL__training_median_imputation          | xgboost    | F3_full_temporal         | 31.103 | 22.409 | 0.776 | 28.411           | 26.037             | 50.162            | 128.025                   | 0.204                      | 2186699          | completed        |

### Capped RUL (125 cycles)

| model_name | feature_configuration    | rmse   | mae    | r2    | mean_engine_rmse | median_engine_rmse | training_duration_seconds | inference_duration_seconds | execution_status |
| ---------- | ------------------------ | ------ | ------ | ----- | ---------------- | ------------------ | ------------------------- | -------------------------- | ---------------- |
| lightgbm   | F1_raw                   | 17.048 | 13.036 | 0.833 | 16.465           | 15.552             | 1.794                     | 0.169                      | completed        |
| xgboost    | F1_raw                   | 16.992 | 12.812 | 0.834 | 16.379           | 15.589             | 2.839                     | 0.051                      | completed        |
| lightgbm   | F2_temporal_means_slopes | 13.637 | 9.794  | 0.893 | 13.424           | 12.353             | 9.921                     | 0.293                      | completed        |
| xgboost    | F2_temporal_means_slopes | 13.287 | 9.302  | 0.899 | 13.010           | 11.964             | 67.121                    | 0.151                      | completed        |
| lightgbm   | F3_full_temporal         | 13.775 | 9.667  | 0.891 | 13.334           | 12.540             | 54.956                    | 0.584                      | completed        |
| xgboost    | F3_full_temporal         | 13.676 | 9.762  | 0.893 | 13.282           | 12.859             | 129.032                   | 0.195                      | completed        |

### Phase 5 raw uncapped reference

| model_name        | rmse   | mae    | r2    | mean_engine_rmse | median_engine_rmse |
| ----------------- | ------ | ------ | ----- | ---------------- | ------------------ |
| svr               | 35.243 | 25.372 | 0.712 | 31.595           | 31.642             |
| random_forest     | 35.259 | 25.772 | 0.712 | 32.402           | 33.293             |
| linear_regression | 38.133 | 30.111 | 0.663 | 35.378           | 35.464             |
| ridge             | 38.133 | 30.111 | 0.663 | 35.378           | 35.464             |

Phase 5 and Phase 6 raw F1 use the same 24 predictor representation and uncapped target. The separate CV-selected representation comparison is selected on training-only folds; results should be interpreted as fixed-split research comparisons, not independent confirmation.

## Per-engine performance and difficult engines

For each model, the selected feature configuration is the one with the lowest mean training-only CV RMSE. The five highest engine RMSEs on final validation for those representations are:

| selected_model | unit_number | engine_rmse | engine_mae |
| -------------- | ----------- | ----------- | ---------- |
| lightgbm       | 84          | 52.217      | 39.429     |
| lightgbm       | 46          | 46.354      | 37.355     |
| lightgbm       | 1           | 43.059      | 32.600     |
| lightgbm       | 45          | 40.043      | 33.545     |
| lightgbm       | 31          | 36.424      | 27.724     |
| xgboost        | 84          | 51.309      | 38.934     |
| xgboost        | 46          | 45.676      | 37.086     |
| xgboost        | 1           | 40.276      | 31.888     |
| xgboost        | 45          | 39.413      | 34.460     |
| xgboost        | 77          | 36.071      | 29.225     |

Engine 84 remains in validation. Its signed residual profile (predicted minus actual) is plotted against Phase 5 Random Forest and SVR. A positive residual overestimates RUL; a negative residual underestimates it. These patterns are descriptive and do not identify physical fault mechanisms.

## Missing values, residuals, and computation

The fold-local imputer was the primary missing-value strategy. Startup-row exclusion was compared for F2/F3 on training-only CV with the selected per-configuration parameters. The comparison table records per-fold rows removed and grouped metrics:

| experiment_id                                                           | model_name | feature_configuration    | target_type | preprocessing_strategy | fold_count | mean_cv_rmse | std_cv_rmse | mean_cv_mae | std_cv_mae | training_rows_removed_per_fold | validation_rows_removed_per_fold |
| ----------------------------------------------------------------------- | ---------- | ------------------------ | ----------- | ---------------------- | ---------- | ------------ | ----------- | ----------- | ---------- | ------------------------------ | -------------------------------- |
| phase6_startup_exclusion_cv_xgboost__F2_temporal_means_slopes__summary  | xgboost    | F2_temporal_means_slopes | RUL         | startup_row_exclusion  | 5          | 42.034       | 2.431       | 29.100      | 1.380      | [64, 64, 64, 64, 64]           | [16, 16, 16, 16, 16]             |
| phase6_startup_exclusion_cv_xgboost__F3_full_temporal__summary          | xgboost    | F3_full_temporal         | RUL         | startup_row_exclusion  | 5          | 42.794       | 2.508       | 29.588      | 1.610      | [64, 64, 64, 64, 64]           | [16, 16, 16, 16, 16]             |
| phase6_startup_exclusion_cv_lightgbm__F2_temporal_means_slopes__summary | lightgbm   | F2_temporal_means_slopes | RUL         | startup_row_exclusion  | 5          | 42.336       | 2.018       | 29.400      | 1.286      | [64, 64, 64, 64, 64]           | [16, 16, 16, 16, 16]             |
| phase6_startup_exclusion_cv_lightgbm__F3_full_temporal__summary         | lightgbm   | F3_full_temporal         | RUL         | startup_row_exclusion  | 5          | 42.967       | 2.627       | 29.548      | 1.620      | [64, 64, 64, 64, 64]           | [16, 16, 16, 16, 16]             |

Pooled RMSE/MAE and engine-level metrics can differ because engines contribute different row counts. Residual and actual-versus-predicted plots show calibration patterns and outliers; they do not support causal explanations.

## Figures

- `C:/Users/soora/Desktop/VANGUARD/reports/figures/phase6_phase5_vs_phase6_rmse.png`
- `C:/Users/soora/Desktop/VANGUARD/reports/figures/phase6_phase5_vs_phase6_mae.png`
- `C:/Users/soora/Desktop/VANGUARD/reports/figures/phase6_model_comparison.png`
- `C:/Users/soora/Desktop/VANGUARD/reports/figures/phase6_feature_configuration_comparison.png`
- `C:/Users/soora/Desktop/VANGUARD/reports/figures/phase6_actual_vs_predicted.png`
- `C:/Users/soora/Desktop/VANGUARD/reports/figures/phase6_residual_analysis.png`
- `C:/Users/soora/Desktop/VANGUARD/reports/figures/phase6_engine_performance.png`
- `C:/Users/soora/Desktop/VANGUARD/reports/figures/phase6_engine84_profile.png`
- `C:/Users/soora/Desktop/VANGUARD/reports/figures/phase6_optimization_history.png`
- `C:/Users/soora/Desktop/VANGUARD/reports/figures/phase6_cv_fold_performance.png`
- `C:/Users/soora/Desktop/VANGUARD/reports/figures/phase6_training_vs_inference_time.png`

## Limitations and next steps

- Results use 20 engines from one fixed FD001 validation split, which Phase 5 already used. They are not an untouched test estimate or evidence of generalization to fleets or other operating regimes.
- FD001 is simulated benchmark data. No model is claimed suitable for real aircraft maintenance decisions.
- Search budgets are intentionally modest (30 raw trials and five trials per temporal representation per model); the search is not exhaustive and a configuration may remain underexplored.
- The capped target is a distinct modeling objective. Its lower error scale must not be interpreted as directly better than uncapped RUL.
- Per-engine errors vary. Highest-error engines should be reviewed as validation patterns without removing difficult observations or inferring their physical causes.
- Phase 7 has not started. Any next phase requires explicit user approval.

## Reproducibility and leakage verification

The run used Python packages recorded in the environment audit, seed 42, XGBoost/LightGBM versions recorded in the execution manifest, and exactly 5 engine-grouped CV folds. Phase 6 modeling reads only `data/raw/CMAPSS/train_FD001.txt`. Predictor lists exclude engine ID, cycle, RUL, and capped RUL; temporal features are generated separately per engine from current and previous cycles. Preprocessing is embedded in the CV/final fit pipeline and is fitted on its corresponding training rows only. Final validation labels are never passed into search or preprocessing fit.

The full pytest suite is run as required. Its pre-existing loader integrity test opens official FD001 test artifacts to validate the repository loader; that test does not pass those test data into any Phase 6 model or search. The Phase 6 modeling workflow itself does not load those artifacts.

Measured scores are generated from prediction records and saved experiment tables, not manually entered. See `reports/phase6_verification.json` for command outcomes and audit flags.
