# Phase 5.1 A2 — Worst-Performing Engine Investigation

## Method

The analysis uses saved uncapped raw-baseline predictions and per-engine metrics only. It does not fit or modify any model. Signed residual is defined as **predicted RUL − actual RUL**: positive values are overestimates; negative values are underestimates. The 0–30-cycle RUL band is a descriptive near-failure band; it is not used for fitting.

## A. Difficult engines

| model_name | worst_engine_id | worst_engine_rmse | worst_engine_mae | best_engine_id | best_engine_rmse | best_engine_mae | top_five_engine_ids |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Linear Regression | 84 | 69.480 | 51.646 | 91 | 19.487 | 16.817 | 84,45,74,81,1 |
| Ridge Regression | 84 | 69.480 | 51.646 | 91 | 19.487 | 16.817 | 84,45,74,81,1 |
| Random Forest | 84 | 60.219 | 45.815 | 91 | 14.498 | 10.668 | 84,1,31,46,74 |
| SVR | 84 | 65.051 | 51.181 | 91 | 13.015 | 9.775 | 84,1,81,5,46 |

The following table lists the five highest-RMSE engines for each baseline. It includes MAE, average signed error, trajectory-level average actual/predicted RUL, and the final-cycle residual (actual RUL is zero at the end of these run-to-failure training-derived validation trajectories).

| model_display_name | extreme_role | unit_number | validation_row_count | engine_rmse | engine_mae | mean_actual_rul | mean_predicted_rul | mean_signed_residual | final_cycle | final_cycle_actual_rul | final_cycle_predicted_rul | final_cycle_signed_residual |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Linear Regression | worst_rank_1 | 84 | 267 | 69.480 | 51.646 | 133.000 | 83.072 | -49.928 | 267 | 0.000 | -22.022 | -22.022 |
| Linear Regression | worst_rank_2 | 45 | 158 | 50.331 | 45.670 | 78.500 | 122.114 | 43.614 | 158 | 0.000 | -39.946 | -39.946 |
| Linear Regression | worst_rank_3 | 74 | 166 | 41.942 | 36.712 | 82.500 | 117.377 | 34.877 | 166 | 0.000 | -16.077 | -16.077 |
| Linear Regression | worst_rank_4 | 81 | 240 | 41.929 | 30.836 | 119.500 | 99.412 | -20.088 | 240 | 0.000 | -9.016 | -9.016 |
| Linear Regression | worst_rank_5 | 1 | 192 | 38.629 | 33.656 | 95.500 | 124.384 | 28.884 | 192 | 0.000 | 8.784 | 8.784 |
| Random Forest | worst_rank_1 | 84 | 267 | 60.219 | 45.815 | 133.000 | 88.189 | -44.811 | 267 | 0.000 | 3.497 | 3.497 |
| Random Forest | worst_rank_2 | 1 | 192 | 48.067 | 39.212 | 95.500 | 132.919 | 37.419 | 192 | 0.000 | 6.010 | 6.010 |
| Random Forest | worst_rank_3 | 31 | 234 | 43.544 | 35.340 | 116.500 | 138.971 | 22.471 | 234 | 0.000 | 6.835 | 6.835 |
| Random Forest | worst_rank_4 | 46 | 256 | 41.385 | 34.179 | 127.500 | 134.159 | 6.659 | 256 | 0.000 | 1.469 | 1.469 |
| Random Forest | worst_rank_5 | 74 | 166 | 39.931 | 33.187 | 82.500 | 112.729 | 30.229 | 166 | 0.000 | 3.237 | 3.237 |
| Ridge Regression | worst_rank_1 | 84 | 267 | 69.480 | 51.646 | 133.000 | 83.071 | -49.929 | 267 | 0.000 | -22.020 | -22.020 |
| Ridge Regression | worst_rank_2 | 45 | 158 | 50.331 | 45.670 | 78.500 | 122.114 | 43.614 | 158 | 0.000 | -39.943 | -39.943 |
| Ridge Regression | worst_rank_3 | 74 | 166 | 41.942 | 36.713 | 82.500 | 117.377 | 34.877 | 166 | 0.000 | -16.077 | -16.077 |
| Ridge Regression | worst_rank_4 | 81 | 240 | 41.929 | 30.837 | 119.500 | 99.412 | -20.088 | 240 | 0.000 | -9.015 | -9.015 |
| Ridge Regression | worst_rank_5 | 1 | 192 | 38.629 | 33.656 | 95.500 | 124.384 | 28.884 | 192 | 0.000 | 8.784 | 8.784 |
| SVR | worst_rank_1 | 84 | 267 | 65.051 | 51.181 | 133.000 | 82.370 | -50.630 | 267 | 0.000 | 0.049 | 0.049 |
| SVR | worst_rank_2 | 1 | 192 | 43.464 | 34.956 | 95.500 | 125.667 | 30.167 | 192 | 0.000 | 0.714 | 0.714 |
| SVR | worst_rank_3 | 81 | 240 | 42.375 | 29.345 | 119.500 | 95.216 | -24.284 | 240 | 0.000 | 5.484 | 5.484 |
| SVR | worst_rank_4 | 5 | 269 | 41.518 | 29.912 | 134.000 | 105.497 | -28.503 | 269 | 0.000 | 4.275 | 4.275 |
| SVR | worst_rank_5 | 46 | 256 | 38.849 | 30.903 | 127.500 | 125.924 | -1.576 | 256 | 0.000 | 6.557 | 6.557 |

### Recurrence across models

| unit_number | models_in_top_five |
| --- | --- |
| 1 | 4 |
| 84 | 4 |
| 74 | 3 |
| 81 | 3 |
| 45 | 2 |
| 46 | 2 |
| 5 | 1 |
| 31 | 1 |

Engines appearing in multiple models' top-five lists: 1 (4 models), 84 (4 models), 74 (3 models), 81 (3 models), 45 (2 models), and 46 (2 models). Repeated difficulty identifies where errors co-occur; it does not establish a shared physical cause.

## B. Error behaviour over RUL and operating cycles

### Errors by actual RUL band

| model_name | rul_bin | row_count | rmse | mae | mean_signed_residual | mean_absolute_actual_rul |
| --- | --- | --- | --- | --- | --- | --- |
| linear_regression | near failure: 0-30 | 620 | 24.685 | 19.553 | 1.199 | 15.000 |
| linear_regression | mid range: 31-125 | 1900 | 34.352 | 28.940 | 25.946 | 78.000 |
| linear_regression | high RUL: >125 | 1550 | 46.129 | 35.770 | -27.530 | 175.380 |
| random_forest | near failure: 0-30 | 620 | 9.115 | 6.082 | 4.366 | 15.000 |
| random_forest | mid range: 31-125 | 1900 | 35.037 | 27.226 | 21.012 | 78.000 |
| random_forest | high RUL: >125 | 1550 | 41.549 | 31.865 | -20.385 | 175.380 |
| ridge | near failure: 0-30 | 620 | 24.684 | 19.553 | 1.200 | 15.000 |
| ridge | mid range: 31-125 | 1900 | 34.352 | 28.940 | 25.946 | 78.000 |
| ridge | high RUL: >125 | 1550 | 46.129 | 35.770 | -27.531 | 175.380 |
| svr | near failure: 0-30 | 620 | 8.002 | 5.570 | 3.100 | 15.000 |
| svr | mid range: 31-125 | 1900 | 29.848 | 23.271 | 15.375 | 78.000 |
| svr | high RUL: >125 | 1550 | 46.301 | 35.870 | -29.688 | 175.380 |

### Errors by within-engine cycle phase

Each engine's observed cycles were divided into first, middle, and final thirds for this descriptive audit. This alignment is used only to summarize saved errors; it was not supplied to any model.

| model_name | cycle_phase | row_count | rmse | mae | mean_signed_residual | mean_actual_rul |
| --- | --- | --- | --- | --- | --- | --- |
| linear_regression | final third | 1356 | 30.982 | 25.440 | 16.571 | 34.796 |
| linear_regression | first third | 1357 | 47.963 | 37.200 | -30.533 | 176.136 |
| linear_regression | middle third | 1357 | 33.190 | 27.690 | 19.405 | 105.483 |
| random_forest | final third | 1353 | 23.707 | 14.459 | 10.458 | 34.740 |
| random_forest | first third | 1355 | 43.326 | 33.608 | -22.086 | 176.254 |
| random_forest | middle third | 1362 | 35.905 | 29.214 | 19.683 | 105.369 |
| ridge | final third | 1355 | 30.935 | 25.403 | 16.511 | 34.818 |
| ridge | first third | 1361 | 47.919 | 37.172 | -30.402 | 175.961 |
| ridge | middle third | 1354 | 33.242 | 27.726 | 19.477 | 105.374 |
| svr | final third | 1357 | 21.338 | 13.348 | 7.916 | 34.838 |
| svr | first third | 1359 | 48.215 | 37.812 | -30.532 | 176.054 |
| svr | middle third | 1354 | 30.725 | 24.939 | 11.720 | 105.470 |

### Worst-engine cycle profiles

`reports/figures/phase5_audit_engine_error_profiles.png` plots signed residual by observed cycle for the five worst engines for each raw model. Positive traces indicate overestimation and negative traces indicate underestimation. A RUL-band and cycle-phase pattern can be described from the tables, but the plot alone cannot identify a causal sensor or engine mechanism.

## C. Temporal-model comparison

Per-engine temporal/raw comparison uses the saved paired predictions, grouped by validation engine.

| comparison | engine_count | engines_improved | engines_worsened | engines_tied | mean_engine_rmse_change | median_engine_rmse_change | largest_improvement_cycles | largest_degradation_cycles |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Random Forest: raw vs raw + rolling means + slopes | 20 | 16 | 4 | 0 | -3.245 | -3.973 | 10.659 | 8.009 |
| Random Forest: raw vs full temporal expansion | 20 | 14 | 6 | 0 | -2.932 | -3.765 | 10.864 | 6.385 |
| Ridge: raw vs full temporal expansion | 20 | 14 | 6 | 0 | -2.053 | -2.196 | 13.663 | 11.807 |

The temporal comparison is model-specific: Random Forest is paired with means/slopes and full expansion; Ridge is paired with full expansion. It is not a claim that one temporal design improves every engine or every model.

## Interpretation

For linear_regression, the highest row-bin RMSE was in `high RUL: >125` (46.13) and the lowest was in `near failure: 0-30` (24.68); row counts are shown above. For random_forest, the highest row-bin RMSE was in `high RUL: >125` (41.55) and the lowest was in `near failure: 0-30` (9.12); row counts are shown above. For ridge, the highest row-bin RMSE was in `high RUL: >125` (46.13) and the lowest was in `near failure: 0-30` (24.68); row counts are shown above. For svr, the highest row-bin RMSE was in `high RUL: >125` (46.30) and the lowest was in `near failure: 0-30` (8.00); row counts are shown above. Engines in at least three models' top-five lists: 1 (4 models), 84 (4 models), 74 (3 models), and 81 (3 models). Cycle-phase summaries are included as an additional view; differences across cycle phases are associations in these saved validation predictions, not evidence of cause.

All four raw baselines have their highest row-bin RMSE above 125 cycles and lowest in the 0–30-cycle band. The first observed cycle third has RMSE between 43.33 and 48.22 cycles, compared with 21.34–30.98 in the final third. Mean signed residual shifts from −22.1 to −30.5 cycles in the first third (underestimation) to +7.9 to +16.6 in the final third (overestimation). The saved predictions therefore show larger errors earlier in life on this split, with bias direction changing over the trajectory; they do not show error increasing near failure on average.

Engine 84 is the worst by RMSE for all four baselines. Its mean signed residual is negative for each (about −44.8 to −50.6 cycles), indicating substantial RUL underestimation over the full trajectory; at the final cycle, however, residuals range from −22.0 for Linear/Ridge to +3.5 for Random Forest and +0.05 for SVR. Overestimation also appears in the other high-error trajectories: engines 45, 74, and 1 have positive mean signed residuals for the applicable baselines, as shown in the worst-engine table. These differences describe prediction behavior and do not identify a cause.

No root cause is assigned without supporting physical metadata. FD001 is simulated data, and the audit has no maintenance labels or engine fault annotations.
