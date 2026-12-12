# Phase 5.1 A4 — Reproducibility and Experimental Integrity

## A. Experiment tracking

- Unique experiment IDs: **True**.
- Reconstructed matrix IDs match all result rows: **True** (46 configurations checked).
- Status accounting: **True**. The saved table contains 45 `completed`, one `completed_with_warning`, and zero `failed` rows.
- Exact feature configuration, predictor order, model parameters, target, and missing-value strategy match the matrix: **True**.
- Configuration mismatches: `[]`.

## B. Metric recalculation

RMSE, MAE, and R² were independently recalculated from each experiment's saved prediction rows. Per-engine RMSE and MAE were grouped by engine ID and compared with the saved engine table. Numeric comparison tolerance is 1e-9.

- Pooled and per-engine metric comparisons all pass: **True**.
- Engine/experiment metric keys match: **True**.
- Maximum pooled metric difference across RMSE/MAE/R²: `0`.
- Maximum per-engine RMSE/MAE difference: `0`.
- Metric discrepancies: `[]`.
- Recalculated values for all 46 experiments are in `reports/phase5_audit/phase5_metric_recalculation.csv`.
- Saved prediction residuals match `predicted_rul - actual_rul`; pooled metrics use all retained prediction rows, and engine metrics use the same rows grouped by engine.
- Capped and uncapped labels are distinct result rows. Startup-row exclusion is present for four expanded runs; each removes exactly one row for each of 80 training engines and 20 validation engines. The recorded totals match the experiment result table: **True**.

## C. Leakage and data-flow review

- Seed-42 split is independently reconstructed from the raw training file and has zero engine overlap: **True**.
- Predictor lists exclude engine ID, cycle, `RUL`, and `RUL_capped`: **True**.
- Source audit of the Phase 5 notebook and model modules finds no official test trajectory/reference loading path: **True**. The audit itself loaded only the raw training file, split metadata, Phase 4 configuration CSV, and saved Phase 5 artifacts.
- Temporal feature provenance marks all features as current/past-only and target-independent: **True**. Existing Phase 4/5 tests also passed the future-value isolation checks.
- Phase 5 source fits the preprocessing/model pipeline with `train_x, train_y`, then calls `predict(validation_x)`. The SVR diagnostic independently confirms imputer medians and StandardScaler means match training rows and training engine IDs only. The Phase 5 test suite includes dedicated training-only imputer/scaler and validation-transformation tests.
- Feature configurations are reconstructed from the saved Phase 4 table; no validation-target correlation or outcome-driven feature selection is present in the matrix builder.

## Overall result

All reproducibility, score-recalculation, predictor-boundary, split, row-exclusion, and test-data access checks pass: **True**. No Phase 5 experiment results were changed or replaced.
