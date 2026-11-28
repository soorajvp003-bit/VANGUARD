# Phase 5.1 A1 — SVR Convergence Investigation

## Scope and preserved result

This is an audit-only diagnostic. No Phase 5 source, result, prediction, or report was modified. The original capped result remains **RMSE 17.459018, MAE 11.492663, R² 0.824837**, status `completed_with_warning`. The original uncapped SVR result is RMSE 35.243316, status `completed`.

The saved Phase 5 configuration uses RBF SVR with C=10, epsilon=0.1, gamma=`scale`, tol=0.01, max_iter=20,000, cache_size=512 MB, and 24 raw predictors (three operating settings and 21 sensors). Its pipeline has median imputation followed by `StandardScaler` before SVR.

## Training-only preprocessing check

Two separately identified audit fits completed on the existing seed-42 split: the flagged capped-target exact-configuration repeat and the relaxed-tolerance comparison. Each used 16,561 training rows and 80 training engines; validation contained 4,070 rows and 20 engines. For each completed fitted pipeline, the imputer statistics match medians calculated from training predictors, the scaler means match the transformed training data, and stored fit-engine IDs match the training partition. Validation was used only for transform and diagnostic metric calculation.

## Diagnostic fits

The original uncapped Phase 5 SVR row is recorded as completed without a warning. A duplicate uncapped fit was started but stopped after about two minutes of CPU time without returning estimator status or metrics. The flagged capped row was repeated with its original parameters, and a separate comparison relaxed tolerance to 0.05 at max_iter=20,000. Higher-iteration attempts at max_iter=30,000 and 100,000 were stopped after about two minutes and more than three minutes of CPU time, respectively, before either returned fitted status or validation metrics. All three interrupted attempts are retained as separate rows with no scores; they are not treated as failed Phase 5 experiments. IDs and measured metrics are in `reports/phase5_audit/phase5_a1_svr_diagnostics.csv`.

| diagnostic_experiment_id | target_type | max_iter | tol | fit_status | n_iter | converged | rmse | mae | rmse_delta_vs_phase5 | mae_delta_vs_phase5 | max_prediction_abs_difference_vs_phase5 | training_only_imputer_and_scaler_verified |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| phase5_audit_a1_capped_repeat_original | RUL_capped | 20000 | 0.010 | 1.000 | 20000.000 | False | 17.459 | 11.493 | 0.000 | 0.000 | 0.000 | True |
| phase5_audit_a1_capped_maxiter20000_tol005 | RUL_capped | 20000 | 0.050 | 0.000 | 18724.000 | True | 17.458 | 11.492 | -0.001 | -0.000 | 0.027 | True |
| phase5_audit_a1_uncapped_repeat_original | RUL | 20000 | 0.010 |  |  | nan |  |  |  |  |  | nan |
| phase5_audit_a1_capped_maxiter30000_tol001 | RUL_capped | 30000 | 0.010 |  |  | nan |  |  |  |  |  | nan |
| phase5_audit_a1_capped_maxiter100000_tol001 | RUL_capped | 100000 | 0.010 |  |  | nan |  |  |  |  |  | nan |

In scikit-learn's fitted SVR, `fit_status_ == 0` indicates the solver reports convergence; `fit_status_ == 1` indicates it stopped before convergence, normally because the iteration limit was reached. This audit records the fitted estimator values directly. The original warning was limited to the capped raw SVR row: **1** of the two raw SVR target fits had `completed_with_warning`. The uncapped Phase 5 run and its audit repeat report `completed`.

### Effect on the reported score

The exact-configuration capped repeat changes pooled RMSE by +0.000000000 and MAE by +0.000000000 cycles from the saved values; its maximum prediction difference is 0 cycles. The tol=0.05 diagnostic changes RMSE by -0.000714 and MAE by -0.000229 cycles. Using an absolute 0.1-cycle comparison threshold for pooled RMSE and MAE, the measured score effect is **small** on this validation partition. This threshold is an audit description, not a statistical significance test. No score-effect conclusion can be drawn from the interrupted higher-iteration attempts.

### Conclusion

The max_iter=30,000 and max_iter=100,000 attempts were interrupted before a fitted status was returned; their convergence is inconclusive. The tol=0.05 diagnostic reached fit_status_=0 after 18,724 iterations. This relaxed-tolerance diagnostic is a separate configuration and does not replace the Phase 5 score or remove its warning. The higher-iteration attempts are inconclusive. Keep the original warning attached to the capped SVR record. Any later use of a converged capped SVR configuration must be recorded as a separate experiment and should compare its validation performance transparently.

## Finding classification

- **Low:** the capped SVR warning is a real convergence warning. The saved original result remains reproducible, and the completed tol=0.05 diagnostic score effect is below 0.1 cycle for both RMSE and MAE by the audit's stated threshold. Both higher-iteration attempts were interrupted without a score.
- **Informational:** only the capped-target raw SVR fit warned in the original two-target baseline; the uncapped fit did not.
