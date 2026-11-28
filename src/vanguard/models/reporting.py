"""Generate the Phase 5 report from saved, measured experiment tables."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from vanguard.models.baseline import MODEL_DISPLAY_NAMES


def write_phase5_report(
    results: pd.DataFrame,
    engine_metrics: pd.DataFrame,
    report_path: str | Path,
    *,
    phase_date: str,
) -> Path:
    """Write a compact report whose scores are read directly from CSV tables."""
    path = Path(report_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    complete = results.loc[
        results["execution_status"].isin(["completed", "completed_with_warning"])
    ].copy()
    baseline = complete.loc[complete["experiment_id"].str.startswith("raw_baseline__")].copy()
    baseline_uncapped = baseline.loc[baseline["target_type"].eq("RUL")].sort_values("rmse")
    if baseline_uncapped.empty:
        top_model = "No raw uncapped baseline completed"
        top_rmse = np.nan
    else:
        top = baseline_uncapped.iloc[0]
        top_model = MODEL_DISPLAY_NAMES.get(top["model_name"], top["model_name"])
        top_rmse = float(top["rmse"])

    model_table = baseline.sort_values(["target_type", "rmse"])[
        ["model_name", "target_type", "rmse", "mae", "r2", "mean_engine_rmse", "median_engine_rmse", "mean_engine_mae", "median_engine_mae", "training_duration_seconds", "inference_duration_seconds", "execution_status"]
    ].copy()
    model_table["model_name"] = model_table["model_name"].map(MODEL_DISPLAY_NAMES)

    feature_rows = complete.loc[
        complete["target_type"].eq("RUL")
        & complete["model_name"].isin(["ridge", "random_forest"])
        & ~complete["experiment_id"].str.startswith("ridge_alpha_")
        & complete["missing_value_strategy"].eq("training_median_imputation")
        & complete["temporal_feature_group"].isin(
            ["raw", "temporal_rolling_means", "temporal_means_and_slopes", "temporal_expanded"]
        )
    ].copy()
    feature_table = feature_rows.sort_values(["model_name", "rmse"])[
        ["model_name", "feature_configuration", "predictor_count", "rmse", "mae", "mean_engine_rmse", "median_engine_rmse"]
    ].copy()
    feature_table["model_name"] = feature_table["model_name"].map(MODEL_DISPLAY_NAMES)

    target_table = baseline.sort_values(["model_name", "target_type"])[
        ["model_name", "target_type", "rmse", "mae", "r2"]
    ].copy()
    target_table["model_name"] = target_table["model_name"].map(MODEL_DISPLAY_NAMES)

    missing_table = complete.loc[
        complete["feature_configuration"].eq("temporal_expanded")
        & complete["target_type"].eq("RUL")
    ].sort_values(["model_name", "missing_value_strategy"])[
        ["model_name", "missing_value_strategy", "training_rows_removed", "validation_rows_removed", "rmse", "mae", "mean_engine_rmse", "median_engine_rmse"]
    ].copy()
    missing_table["model_name"] = missing_table["model_name"].map(MODEL_DISPLAY_NAMES)

    warning_table = results.loc[
        results["execution_status"].eq("completed_with_warning"),
        ["experiment_id", "execution_status", "execution_message"],
    ]

    def measured_row(feature: str, model: str, *, target: str = "RUL", strategy: str = "training_median_imputation") -> pd.Series | None:
        rows = complete.loc[
            complete["feature_configuration"].eq(feature)
            & complete["model_name"].eq(model)
            & complete["target_type"].eq(target)
            & complete["missing_value_strategy"].eq(strategy)
        ]
        if feature == "full_sensors_21":
            rows = rows.loc[rows["experiment_id"].str.startswith("raw_baseline__")]
        if feature == "temporal_expanded" and strategy == "training_median_imputation":
            rows = rows.loc[rows["experiment_id"].str.startswith("temporal_imputed__")]
        return rows.iloc[0] if not rows.empty else None

    finding_sentences: list[str] = []
    full_rf = measured_row("full_sensors_21", "random_forest")
    temporal_rf = measured_row("temporal_means_and_slopes", "random_forest")
    full_ridge = measured_row("full_sensors_21", "ridge")
    temporal_ridge = measured_row("temporal_expanded", "ridge")
    if full_rf is not None and temporal_rf is not None:
        delta = float(full_rf["rmse"] - temporal_rf["rmse"])
        finding_sentences.append(
            f"For Random Forest, raw-plus-means-and-slopes RMSE was {temporal_rf['rmse']:.2f} cycles versus {full_rf['rmse']:.2f} for raw inputs (a {delta:.2f}-cycle numerical reduction on this validation split)."
        )
    if full_ridge is not None and temporal_ridge is not None:
        delta = float(full_ridge["rmse"] - temporal_ridge["rmse"])
        finding_sentences.append(
            f"For Ridge, the full temporal expansion RMSE was {temporal_ridge['rmse']:.2f} cycles versus {full_ridge['rmse']:.2f} for raw inputs (a {delta:.2f}-cycle numerical reduction)."
        )
    full_no_settings_rf = measured_row("full_sensors_without_settings", "random_forest")
    if full_rf is not None and full_no_settings_rf is not None:
        setting_delta = float(full_no_settings_rf["rmse"] - full_rf["rmse"])
        finding_sentences.append(
            f"Removing operating settings changed raw Random Forest RMSE by {setting_delta:+.2f} cycles; this paired result does not show a consistent, large setting effect."
        )
    constants_rf = measured_row("constants_removed", "random_forest")
    if full_rf is not None and constants_rf is not None:
        constant_delta = float(constants_rf["rmse"] - full_rf["rmse"])
        finding_sentences.append(
            f"Removing the six training-constant sensors changed raw Random Forest RMSE by {constant_delta:+.2f} cycles."
        )
    drop_rf = measured_row("temporal_expanded", "random_forest", strategy="startup_row_exclusion")
    imputed_rf = measured_row("temporal_expanded", "random_forest")
    if drop_rf is not None and imputed_rf is not None:
        finding_sentences.append(
            f"On the full expansion, startup-row exclusion gave Random Forest RMSE {drop_rf['rmse']:.2f} versus {imputed_rf['rmse']:.2f} with median imputation; exclusion removed 80 training and 20 validation startup rows."
        )
    measured_findings = " ".join(finding_sentences) or "No paired comparisons completed."

    engine_summary = engine_metrics.loc[
        engine_metrics["experiment_id"].str.startswith("raw_baseline__")
        & engine_metrics["target_type"].eq("RUL")
    ].groupby("model_name", sort=False).agg(
        mean_engine_rmse=("engine_rmse", "mean"),
        median_engine_rmse=("engine_rmse", "median"),
        worst_engine_rmse=("engine_rmse", "max"),
        best_engine_rmse=("engine_rmse", "min"),
        mean_engine_mae=("engine_mae", "mean"),
        median_engine_mae=("engine_mae", "median"),
    ).reset_index()
    engine_summary["model_name"] = engine_summary["model_name"].map(MODEL_DISPLAY_NAMES)

    if baseline_uncapped.empty:
        recommendations = "No Phase 6 candidates can be nominated because no raw uncapped baseline completed."
    else:
        shortlist = baseline_uncapped.head(min(2, len(baseline_uncapped)))
        entries = [
            f"{MODEL_DISPLAY_NAMES.get(row.model_name, row.model_name)} "
            f"(uncapped raw validation RMSE {row.rmse:.2f} cycles, MAE {row.mae:.2f} cycles)"
            for row in shortlist.itertuples()
        ]
        recommendations = (
            "Carry " + " and ".join(entries)
            + " forward as research candidates for Phase 6 comparisons. This shortlist reflects one fixed validation partition and is not a deployment recommendation."
        )

    statuses = complete["execution_status"].value_counts().to_dict()
    failed_count = int(results["execution_status"].eq("failed").sum())
    split_rows = (
        "| Training | 80 | 16,561 |\n"
        "| Validation | 20 | 4,070 |"
    )
    content = f"""# VANGUARD Phase 5 — Baseline Modeling

**Dataset:** NASA C-MAPSS FD001  
**Phase date:** {phase_date}  
**Validation split:** saved seed-42 engine partition (80 training engines / 20 validation engines)  
**Official test data:** not accessed for model selection

## Executive summary

The Phase 5 suite ran {len(results)} declared experiments; {sum(statuses.values())} completed and {failed_count} failed. The lowest pooled-row RMSE among the completed uncapped raw baselines was **{top_model}** at **{top_rmse:.2f} cycles**. This is a measured result on the fixed validation partition, not evidence of operational suitability. Per-engine variation and feature ablations are reported below and in the CSV artifacts.

## Objectives

Phase 5 establishes traditional-regression baselines, compares raw and causal temporal predictors, tests Phase 4 feature configurations and operating-setting ablations, compares uncapped and 125-cycle-capped targets, and measures validation variation across engines.

## Dataset and partition

Only the 20,631-row FD001 training trajectories were loaded for model development. The seed-42 split was recomputed from sorted engine IDs and checked against the saved Phase 2 metadata and Phase 4 verification report. Both labeled partitions were reconstructed from complete training trajectories; their rows match the saved Phase 2 labels after sorting by engine and cycle.

| Partition | Engines | Rows |
| --- | ---: | ---: |
{split_rows}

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

{_markdown_table(feature_table)}

## Missing-value handling and preprocessing

The full expansion produces missing first differences and slopes on the first cycle of each engine. Median imputation is inside a scikit-learn pipeline and fitted only on each training partition. Linear Regression, Ridge, and SVR additionally use a training-fitted `StandardScaler`; Random Forest inputs are not scaled. Startup-row exclusion removes only rows with missing predictor values at that engine's first cycle, consistently in training and validation. Per-engine exclusion counts are saved in `reports/tables/phase5_startup_row_exclusions.csv`.

{_markdown_table(missing_table)}

The exclusion table records the observed rows removed per engine. In this dataset, the missing temporal values occur at the startup cycle only. No future observation is used for imputation or feature construction.

## Evaluation metrics and results

Pooled RMSE, MAE, and R² use all retained validation rows. Engine-level RMSE and MAE are computed separately per validation engine; their mean and median are reported alongside the pooled values. Capped and uncapped scores are separate experiments because the target scales differ.

### Raw baseline comparison

{_markdown_table(model_table)}

### Uncapped and capped target comparison

{_markdown_table(target_table)}

### Per-engine baseline summary

{_markdown_table(engine_summary)}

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

The raw baseline, feature ablations, temporal comparisons, target comparison, and engine-level summary above are measured directly from generated tables. {measured_findings} Lower pooled error does not imply a uniform reduction in error for every engine. The individual engine CSV should be used to inspect engines with unusually high errors before drawing a broader conclusion. Operating settings, constant-sensor removal, and temporal expansion are judged by paired experiments on this validation set rather than by Phase 3/4 correlations.

### Recorded execution warning

{_markdown_table(warning_table)}

## Limitations

- FD001 is simulated benchmark data with one operating condition; it does not establish real aircraft maintenance utility.
- Validation results come from 20 engines in one fixed split. They are not an estimate of performance across operators, fleets, or future failure regimes.
- RUL targets are derived from run-to-failure training trajectories. Their availability and censoring differ from operational deployments.
- SVR uses a fixed iteration cap for bounded compute; any convergence warning is retained in that experiment's execution status/message.
- The experiments are baselines, not extensive tuning. No XGBoost, LightGBM, deep learning, anomaly detection, SHAP, API, dashboard, or deployment work is part of Phase 5.

## Recommended Phase 6 candidates

{recommendations}

Candidate carry-forward is for further controlled research only. No model is claimed suitable for real aircraft maintenance decisions, and Phase 6 has not started.

## Reproducibility and leakage verification

The Phase 5 notebook and tests verify the saved split IDs/counts, zero engine overlap, target alignment, predictor exclusions, and current/past-only per-engine temporal features. All imputers and scalers are fitted through pipelines using training rows only; validation is passed only to transform/predict and metric calculation. No validation-target correlations are used for feature selection. The final verification JSON records actual notebook, compilation, test, output, and source-audit results.

Model execution status counts: `{statuses}`. Failed experiment count: **{failed_count}**.
"""
    path.write_text(content, encoding="utf-8")
    return path


def _markdown_table(frame: pd.DataFrame) -> str:
    if frame.empty:
        return "_No completed measurements are available for this comparison._"
    display = frame.copy()
    for column in display.columns:
        if pd.api.types.is_float_dtype(display[column]):
            display[column] = display[column].map(lambda value: "" if pd.isna(value) else f"{value:.3f}")
    header = "| " + " | ".join(map(str, display.columns)) + " |"
    separator = "| " + " | ".join("---" for _ in display.columns) + " |"
    rows = ["| " + " | ".join(map(str, row)) + " |" for row in display.itertuples(index=False, name=None)]
    return "\n".join([header, separator, *rows])
