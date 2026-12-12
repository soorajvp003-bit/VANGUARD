# VANGUARD Phase 5 — Baseline Modeling

**Dataset:** NASA C-MAPSS FD001  
**Phase date:** 2026-11-04  
**Validation split:** saved seed-42 engine partition (80 training engines / 20 validation engines)  
**Official test data:** not accessed for model selection

## Executive summary

The Phase 5 suite ran 46 declared experiments; 46 completed and 0 failed. The lowest pooled-row RMSE among the completed uncapped raw baselines was **Support Vector Regression** at **35.24 cycles**. This is a measured result on the fixed validation partition, not evidence of operational suitability. Per-engine variation and feature ablations are reported below and in the CSV artifacts.

## Objectives

Phase 5 establishes traditional-regression baselines, compares raw and causal temporal predictors, tests Phase 4 feature configurations and operating-setting ablations, compares uncapped and 125-cycle-capped targets, and measures validation variation across engines.

## Dataset and partition

Only the 20,631-row FD001 training trajectories were loaded for model development. The seed-42 split was recomputed from sorted engine IDs and checked against the saved Phase 2 metadata and Phase 4 verification report. Both labeled partitions were reconstructed from complete training trajectories; their rows match the saved Phase 2 labels after sorting by engine and cycle.

| Partition | Engines | Rows |
| --- | ---: | ---: |
| Training | 80 | 16,561 |
| Validation | 20 | 4,070 |

Train and validation engine IDs are disjoint. The official test trajectories and official test RUL reference were not opened or used.

## Experimental methodology

The matrix uses 46 controlled fits rather than a Cartesian product. All four regressors are compared on the full raw configuration and both target definitions. Ridge and Random Forest compare the Phase 4 constant-removal, EDA-candidate, correlated-eight, and settings-ablation configurations. They also compare raw-plus-rolling-means, raw-plus-means-and-slopes, and the complete Phase 4 temporal expansion. A separate expanded-feature comparison excludes only startup rows with missing temporal values. Two additional Ridge alpha values (0.1 and 10) provide a small regularization sensitivity check around alpha 1.

### Models

- **Linear Regression:** ordinary least squares.
- **Ridge Regression:** L2 penalty; alpha values 0.1, 1, and 10 were compared on the uncapped raw reference.
- **Random Forest:** 200 trees, `min_samples_leaf=2`, `max_features=1.0`, fixed random seed 42.
- **SVR:** RBF kernel, C=10, epsilon=0.1, tolerance=0.01, maximum 20,000 iterations, 512 MB kernel cache.

Full model settings are in `reports/tables/phase5_model_configurations.csv`; each experiment row stores its exact predictor list and effective estimator parameters.

## Feature configurations

Raw experiments use the 21 Phase 4 sensor columns and three operating settings unless the documented configuration excludes settings. The six Phase 3 EDA candidates are sensors 11, 12, 4, 7, 8, and 13. The correlated candidate uses those six plus sensors 9 and 14. The constant-removal configuration excludes only the six sensors identified as constant on training data. Correlation alone was not used to remove any sensor.

The temporal comparisons use trailing 5-, 10-, and 20-cycle windows from the existing Phase 4 transformer. Each row uses only current and prior observations from its own engine. The full expansion follows the documented Phase 4 360-column representation.

| model_name | feature_configuration | predictor_count | rmse | mae | mean_engine_rmse | median_engine_rmse |
| --- | --- | --- | --- | --- | --- | --- |
| Random Forest | temporal_means_and_slopes | 150 | 32.570 | 22.498 | 29.157 | 24.412 |
| Random Forest | temporal_expanded | 360 | 32.610 | 23.313 | 29.470 | 27.508 |
| Random Forest | temporal_rolling_means | 87 | 35.111 | 24.610 | 31.135 | 27.385 |
| Random Forest | full_sensors_21 | 24 | 35.259 | 25.772 | 32.402 | 33.293 |
| Random Forest | constants_removed | 18 | 35.268 | 25.772 | 32.400 | 33.282 |
| Random Forest | full_sensors_without_settings | 21 | 35.286 | 25.785 | 32.406 | 32.964 |
| Random Forest | correlated_candidate_eight | 11 | 36.055 | 26.372 | 33.319 | 34.192 |
| Random Forest | eda_priority_six | 9 | 40.574 | 30.766 | 37.522 | 38.533 |
| Random Forest | eda_priority_without_settings | 6 | 40.744 | 30.880 | 37.810 | 38.821 |
| Ridge Regression | temporal_expanded | 360 | 34.691 | 28.002 | 33.325 | 31.825 |
| Ridge Regression | temporal_rolling_means | 87 | 34.878 | 27.688 | 33.010 | 32.960 |
| Ridge Regression | temporal_means_and_slopes | 150 | 35.132 | 27.796 | 33.244 | 33.097 |
| Ridge Regression | full_sensors_without_settings | 21 | 38.124 | 30.102 | 35.372 | 35.438 |
| Ridge Regression | full_sensors_21 | 24 | 38.133 | 30.111 | 35.378 | 35.464 |
| Ridge Regression | constants_removed | 18 | 38.133 | 30.111 | 35.378 | 35.464 |
| Ridge Regression | correlated_candidate_eight | 11 | 38.470 | 30.437 | 35.770 | 35.934 |
| Ridge Regression | eda_priority_without_settings | 6 | 40.291 | 31.566 | 37.263 | 37.083 |
| Ridge Regression | eda_priority_six | 9 | 40.296 | 31.575 | 37.265 | 37.079 |

## Missing-value handling and preprocessing

The full expansion produces missing first differences and slopes on the first cycle of each engine. Median imputation is inside a scikit-learn pipeline and fitted only on each training partition. Linear Regression, Ridge, and SVR additionally use a training-fitted `StandardScaler`; Random Forest inputs are not scaled. Startup-row exclusion removes only rows with missing predictor values at that engine's first cycle, consistently in training and validation. Per-engine exclusion counts are saved in `reports/tables/phase5_startup_row_exclusions.csv`.

| model_name | missing_value_strategy | training_rows_removed | validation_rows_removed | rmse | mae | mean_engine_rmse | median_engine_rmse |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Random Forest | startup_row_exclusion | 80 | 20 | 32.729 | 23.429 | 29.565 | 27.308 |
| Random Forest | training_median_imputation | 0 | 0 | 32.610 | 23.313 | 29.470 | 27.508 |
| Ridge Regression | startup_row_exclusion | 80 | 20 | 34.498 | 27.847 | 33.090 | 31.632 |
| Ridge Regression | training_median_imputation | 0 | 0 | 34.691 | 28.002 | 33.325 | 31.825 |

The exclusion table records the observed rows removed per engine. In this dataset, the missing temporal values occur at the startup cycle only. No future observation is used for imputation or feature construction.

## Evaluation metrics and results

Pooled RMSE, MAE, and R² use all retained validation rows. Engine-level RMSE and MAE are computed separately per validation engine; their mean and median are reported alongside the pooled values. Capped and uncapped scores are separate experiments because the target scales differ.

### Raw baseline comparison

| model_name | target_type | rmse | mae | r2 | mean_engine_rmse | median_engine_rmse | mean_engine_mae | median_engine_mae | training_duration_seconds | inference_duration_seconds | execution_status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Support Vector Regression | RUL | 35.243 | 25.372 | 0.712 | 31.595 | 31.642 | 24.260 | 25.236 | 6.591 | 3.585 | completed |
| Random Forest | RUL | 35.259 | 25.772 | 0.712 | 32.402 | 33.293 | 25.042 | 23.412 | 5.042 | 0.115 | completed |
| Linear Regression | RUL | 38.133 | 30.111 | 0.663 | 35.378 | 35.464 | 29.326 | 29.966 | 0.060 | 0.004 | completed |
| Ridge Regression | RUL | 38.133 | 30.111 | 0.663 | 35.378 | 35.464 | 29.326 | 29.966 | 0.029 | 0.003 | completed |
| Random Forest | RUL_capped | 17.106 | 12.451 | 0.832 | 16.456 | 15.993 | 12.726 | 11.898 | 5.244 | 0.119 | completed |
| Support Vector Regression | RUL_capped | 17.459 | 11.493 | 0.825 | 16.378 | 15.126 | 11.880 | 10.596 | 7.071 | 3.521 | completed_with_warning |
| Linear Regression | RUL_capped | 20.411 | 16.484 | 0.761 | 20.086 | 19.896 | 16.915 | 17.385 | 0.033 | 0.003 | completed |
| Ridge Regression | RUL_capped | 20.411 | 16.484 | 0.761 | 20.086 | 19.896 | 16.915 | 17.385 | 0.028 | 0.003 | completed |

### Uncapped and capped target comparison

| model_name | target_type | rmse | mae | r2 |
| --- | --- | --- | --- | --- |
| Linear Regression | RUL | 38.133 | 30.111 | 0.663 |
| Linear Regression | RUL_capped | 20.411 | 16.484 | 0.761 |
| Random Forest | RUL | 35.259 | 25.772 | 0.712 |
| Random Forest | RUL_capped | 17.106 | 12.451 | 0.832 |
| Ridge Regression | RUL | 38.133 | 30.111 | 0.663 |
| Ridge Regression | RUL_capped | 20.411 | 16.484 | 0.761 |
| Support Vector Regression | RUL | 35.243 | 25.372 | 0.712 |
| Support Vector Regression | RUL_capped | 17.459 | 11.493 | 0.825 |

### Per-engine baseline summary

| model_name | mean_engine_rmse | median_engine_rmse | worst_engine_rmse | best_engine_rmse | mean_engine_mae | median_engine_mae |
| --- | --- | --- | --- | --- | --- | --- |
| Linear Regression | 35.378 | 35.464 | 69.480 | 19.487 | 29.326 | 29.966 |
| Ridge Regression | 35.378 | 35.464 | 69.480 | 19.487 | 29.326 | 29.966 |
| Random Forest | 32.402 | 33.293 | 60.219 | 14.498 | 25.042 | 23.412 |
| Support Vector Regression | 31.595 | 31.642 | 65.051 | 13.015 | 24.260 | 25.236 |

Complete pooled metrics are in `reports/tables/phase5_experiment_results.csv`; per-engine metrics are in `reports/tables/phase5_engine_metrics.csv`. Prediction rows used by the plots are preserved in `reports/tables/phase5_predictions.csv`.

## Visualization interpretations

- `phase5_model_comparison_rmse.png` and `phase5_model_comparison_mae.png` compare the raw baselines by target definition.
- `phase5_actual_vs_predicted.png` shows pooled row predictions against the identity line; points from one engine are not independent samples.
- `phase5_residual_analysis.png` displays raw uncapped residual distributions by baseline model.
- `phase5_engine_performance.png` makes between-engine differences visible alongside pooled scores.
- `phase5_feature_configuration_comparison.png` compares Ridge and Random Forest across raw and staged temporal inputs using uncapped RUL.
- `phase5_target_comparison.png` places target definitions side by side; the target scales differ above 125 cycles.
- `phase5_training_vs_inference_time.png` shows measured fit and validation prediction durations for each run.

Plots are descriptive summaries of this fixed split. They do not establish performance on another split, fleet, or physical engine.

## Results interpretation

The raw baseline, feature ablations, temporal comparisons, target comparison, and engine-level summary above are measured directly from generated tables. For Random Forest, raw-plus-means-and-slopes RMSE was 32.57 cycles versus 35.26 for raw inputs (a 2.69-cycle numerical reduction on this validation split). For Ridge, the full temporal expansion RMSE was 34.69 cycles versus 38.13 for raw inputs (a 3.44-cycle numerical reduction). Removing operating settings changed raw Random Forest RMSE by +0.03 cycles; this paired result does not show a consistent, large setting effect. Removing the six training-constant sensors changed raw Random Forest RMSE by +0.01 cycles. On the full expansion, startup-row exclusion gave Random Forest RMSE 32.73 versus 32.61 with median imputation; exclusion removed 80 training and 20 validation startup rows. Lower pooled error does not imply a uniform reduction in error for every engine. The individual engine CSV should be used to inspect engines with unusually high errors before drawing a broader conclusion. Operating settings, constant-sensor removal, and temporal expansion are judged by paired experiments on this validation set rather than by Phase 3/4 correlations.

### Recorded execution warning

| experiment_id | execution_status | execution_message |
| --- | --- | --- |
| raw_baseline__full_sensors_21__svr__rul_capped__training_median_imputation | completed_with_warning | Solver terminated early (max_iter=20000).  Consider pre-processing your data with StandardScaler or MinMaxScaler. |

## Limitations

- FD001 is simulated benchmark data with one operating condition; it does not establish real aircraft maintenance utility.
- Validation results come from 20 engines in one fixed split. They are not an estimate of performance across operators, fleets, or future failure regimes.
- RUL targets are derived from run-to-failure training trajectories. Their availability and censoring differ from operational deployments.
- SVR uses a fixed iteration cap for bounded compute; any convergence warning is retained in that experiment's execution status/message.
- The experiments are baselines, not extensive tuning. No XGBoost, LightGBM, deep learning, anomaly detection, SHAP, API, dashboard, or deployment work is part of Phase 5.

## Recommended Phase 6 candidates

Carry Support Vector Regression (uncapped raw validation RMSE 35.24 cycles, MAE 25.37 cycles) and Random Forest (uncapped raw validation RMSE 35.26 cycles, MAE 25.77 cycles) forward as research candidates for Phase 6 comparisons. This shortlist reflects one fixed validation partition and is not a deployment recommendation.

Candidate carry-forward is for further controlled research only. No model is claimed suitable for real aircraft maintenance decisions, and Phase 6 has not started.

## Reproducibility and leakage verification

The Phase 5 notebook and tests verify the saved split IDs/counts, zero engine overlap, target alignment, predictor exclusions, and current/past-only per-engine temporal features. All imputers and scalers are fitted through pipelines using training rows only; validation is passed only to transform/predict and metric calculation. No validation-target correlations are used for feature selection. The final verification JSON records actual notebook, compilation, test, output, and source-audit results.

Model execution status counts: `{'completed': 45, 'completed_with_warning': 1}`. Failed experiment count: **0**.
