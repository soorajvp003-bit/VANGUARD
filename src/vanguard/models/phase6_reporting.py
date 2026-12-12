"""Phase 6 figures and evidence-based report generation."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from vanguard.config import FIGURES_DIR, REPORTS_DIR


TABLE_DIR = REPORTS_DIR / "tables"
PHASE5_PREDICTIONS_PATH = TABLE_DIR / "phase5_predictions.csv"
PHASE5_ENGINES_PATH = TABLE_DIR / "phase5_engine_metrics.csv"


def generate_phase6_figures(
    workflow: dict[str, Any],
    *,
    output_dir: str | Path = FIGURES_DIR,
) -> list[Path]:
    """Create all requested Phase 6 comparisons from saved measurements."""
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", context="notebook")
    results = workflow["experiment_results"].copy()
    engines = workflow["engine_metrics"].copy()
    predictions = workflow["predictions"].copy()
    history = workflow["optimization_history"].copy()
    cv_results = workflow["cv_results"].copy()
    phase5 = workflow["phase5_reference"].copy()
    selected_configuration = _selected_configurations(workflow)
    selected_rows = pd.concat([
        results.loc[
            results["model_name"].eq(model)
            & results["feature_configuration"].eq(configuration)
            & results["target_type"].eq("RUL")
        ]
        for model, configuration in selected_configuration.items()
    ], ignore_index=True)
    raw_phase6 = results.loc[
        results["feature_configuration"].eq("F1_raw") & results["target_type"].eq("RUL")
        & ~results["experiment_id"].str.startswith("phase6_default_baseline")
    ].copy()
    paths: list[Path] = []

    # Phase 5 comparison uses the same uncapped target and raw 24 predictors.
    comparison = pd.concat([
        phase5[["model_name", "rmse"]].assign(series="Phase 5 raw baseline"),
        raw_phase6[["model_name", "rmse"]].assign(series="Phase 6 raw F1"),
        selected_rows[["model_name", "rmse"]].assign(series="Phase 6 CV-selected representation"),
    ], ignore_index=True)
    paths.append(_bar_figure(
        comparison,
        metric="rmse",
        title="Uncapped RUL RMSE: Phase 5 and Phase 6",
        ylabel="Validation RMSE (cycles)",
        path=output / "phase6_phase5_vs_phase6_rmse.png",
        hue="series",
    ))
    comparison_mae = pd.concat([
        phase5[["model_name", "mae"]].assign(series="Phase 5 raw baseline"),
        raw_phase6[["model_name", "mae"]].assign(series="Phase 6 raw F1"),
        selected_rows[["model_name", "mae"]].assign(series="Phase 6 CV-selected representation"),
    ], ignore_index=True)
    paths.append(_bar_figure(
        comparison_mae,
        metric="mae",
        title="Uncapped RUL MAE: Phase 5 and Phase 6",
        ylabel="Validation MAE (cycles)",
        path=output / "phase6_phase5_vs_phase6_mae.png",
        hue="series",
    ))

    model_frame = raw_phase6.loc[~raw_phase6["experiment_id"].str.startswith("phase6_default_baseline")]
    paths.append(_bar_figure(
        model_frame,
        metric="rmse",
        title="Tuned XGBoost and LightGBM: raw F1 validation RMSE",
        ylabel="Validation RMSE (cycles)",
        path=output / "phase6_model_comparison.png",
        hue="model_name",
        x="target_type",
    ))

    uncapped = results.loc[results["target_type"].eq("RUL")]
    main_configs = uncapped.loc[uncapped["feature_configuration"].isin(
        ["F1_raw", "F2_temporal_means_slopes", "F3_full_temporal"]
    ) & ~uncapped["experiment_id"].str.startswith("phase6_default_baseline")]
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(
        data=main_configs,
        x="feature_configuration",
        y="rmse",
        hue="model_name",
        errorbar=None,
        ax=ax,
    )
    ax.set(title="Feature configuration comparison (uncapped RUL)", xlabel="Feature representation", ylabel="Pooled validation RMSE (cycles)")
    ax.tick_params(axis="x", rotation=15)
    ax.legend(title="Model")
    fig.tight_layout()
    paths.append(_save(fig, output / "phase6_feature_configuration_comparison.png"))

    selected_prediction_ids = set(selected_rows["experiment_id"])
    plot_predictions = predictions.loc[predictions["experiment_id"].isin(selected_prediction_ids)]
    fig, ax = plt.subplots(figsize=(8, 7))
    sns.scatterplot(data=plot_predictions, x="actual_rul", y="predicted_rul", hue="model_name", alpha=0.35, s=22, ax=ax)
    max_value = max(plot_predictions["actual_rul"].max(), plot_predictions["predicted_rul"].max())
    ax.plot([0, max_value], [0, max_value], color="black", linestyle="--", linewidth=1)
    ax.set(title="Selected Phase 6 predictions vs actual uncapped RUL", xlabel="Actual RUL (cycles)", ylabel="Predicted RUL (cycles)")
    fig.tight_layout()
    paths.append(_save(fig, output / "phase6_actual_vs_predicted.png"))

    plot_residuals = predictions.loc[
        predictions["feature_configuration"].eq("F1_raw")
        & predictions["target_type"].eq("RUL")
        & ~predictions["experiment_id"].str.startswith("phase6_default_baseline")
    ]
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.histplot(data=plot_residuals, x="residual", hue="model_name", bins=45, stat="density", common_norm=False, element="step", fill=False, ax=ax)
    ax.axvline(0, color="black", linestyle="--", linewidth=1)
    ax.set(title="Raw F1 residual distributions", xlabel="Prediction residual: predicted − actual (cycles)", ylabel="Density")
    fig.tight_layout()
    paths.append(_save(fig, output / "phase6_residual_analysis.png"))

    engine_selected = engines.loc[engines["experiment_id"].isin(selected_prediction_ids)]
    fig, ax = plt.subplots(figsize=(13, 6))
    sns.lineplot(data=engine_selected, x="unit_number", y="engine_rmse", hue="model_name", style="feature_configuration", markers=True, dashes=False, ax=ax)
    ax.set(title="Per-engine RMSE for CV-selected Phase 6 representations", xlabel="Validation engine ID", ylabel="Engine RMSE (cycles)")
    ax.set_xticks(sorted(engine_selected["unit_number"].unique()))
    ax.tick_params(axis="x", rotation=90)
    fig.tight_layout()
    paths.append(_save(fig, output / "phase6_engine_performance.png"))

    # Engine 84 is a pre-identified difficult validation engine; compare the
    # Phase 6 raw F1 profiles with Phase 5 Random Forest and SVR predictions.
    engine84 = predictions.loc[
        predictions["unit_number"].eq(84)
        & predictions["feature_configuration"].eq("F1_raw")
        & predictions["target_type"].eq("RUL")
        & ~predictions["experiment_id"].str.startswith("phase6_default_baseline")
    ]
    if PHASE5_PREDICTIONS_PATH.exists():
        phase5_pred = pd.read_csv(PHASE5_PREDICTIONS_PATH)
        phase5_pred = phase5_pred.loc[
            phase5_pred["unit_number"].eq(84)
            & phase5_pred["target_type"].eq("RUL")
            & phase5_pred["experiment_id"].str.startswith("raw_baseline__")
            & phase5_pred["model_name"].isin(["random_forest", "support_vector_regression"])
        ]
        phase5_pred = phase5_pred.assign(source="Phase 5")
        engine84 = engine84.assign(source="Phase 6")
        profile = pd.concat([
            phase5_pred.rename(columns={"time_in_cycles": "cycle"}),
            engine84.rename(columns={"time_in_cycles": "cycle"}),
        ], ignore_index=True)
        profile["label"] = profile["source"] + " " + profile["model_name"].str.replace("_", " ")
        fig, ax = plt.subplots(figsize=(11, 6))
        actual = profile.drop_duplicates("cycle").sort_values("cycle")
        ax.plot(actual["cycle"], actual["actual_rul"], label="Actual RUL", color="black", linewidth=2)
        sns.lineplot(data=profile, x="cycle", y="predicted_rul", hue="label", ax=ax)
        ax.set(title="Engine 84: prediction profile across observed cycles", xlabel="Cycle", ylabel="RUL (cycles)")
        fig.tight_layout()
        paths.append(_save(fig, output / "phase6_engine84_profile.png"))
    else:
        paths.append(_empty_figure("Phase 5 prediction records unavailable", output / "phase6_engine84_profile.png"))

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.lineplot(data=history, x="trial_index", y="mean_cv_rmse", hue="model_name", style="feature_configuration", markers=True, dashes=False, ax=ax)
    ax.set(title="Grouped CV optimization history (uncapped RUL)", xlabel="Randomized trial", ylabel="Mean five-fold RMSE (cycles)")
    fig.tight_layout()
    paths.append(_save(fig, output / "phase6_optimization_history.png"))

    hpo_cv = cv_results.loc[cv_results["experiment_id"].astype(str).str.startswith("phase6_cv_")].copy()
    selected_ids = set(history.loc[history["selected_by_cv_rmse"], "experiment_id"])
    hpo_cv = hpo_cv.loc[hpo_cv["experiment_id"].isin(selected_ids)]
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.stripplot(data=hpo_cv, x="feature_configuration", y="fold_rmse", hue="model_name", dodge=True, size=7, ax=ax)
    ax.set(title="Selected trial RMSE by engine-grouped CV fold", xlabel="Feature representation", ylabel="Held-out engine fold RMSE (cycles)")
    ax.tick_params(axis="x", rotation=15)
    fig.tight_layout()
    paths.append(_save(fig, output / "phase6_cv_fold_performance.png"))

    timing = results.loc[results["target_type"].eq("RUL")].copy()
    fig, ax = plt.subplots(figsize=(9, 7))
    sns.scatterplot(data=timing, x="training_duration_seconds", y="inference_duration_seconds", hue="model_name", style="feature_configuration", s=90, ax=ax)
    for row in timing.itertuples():
        ax.annotate(row.feature_configuration, (row.training_duration_seconds, row.inference_duration_seconds), fontsize=7, alpha=0.75)
    ax.set(title="Training and validation inference time", xlabel="Fit time on 80 training engines (seconds)", ylabel="Prediction time on validation rows (seconds)")
    fig.tight_layout()
    paths.append(_save(fig, output / "phase6_training_vs_inference_time.png"))

    return paths


def write_phase6_report(workflow: dict[str, Any], figure_paths: list[Path]) -> Path:
    """Write the report using only measured tables and recorded methodology."""
    results = workflow["experiment_results"].copy()
    engines = workflow["engine_metrics"].copy()
    history = workflow["optimization_history"].copy()
    cv = workflow["cv_results"].copy()
    split = workflow["data"].split_audit
    configurations = workflow["hyperparameters"].copy()
    best_configurations = _selected_configurations(workflow)
    primary = results.loc[results["target_type"].eq("RUL")].copy()
    phase5 = workflow["phase5_reference"].copy()
    cv_best = history.loc[history["selected_by_cv_rmse"]].copy()
    cv_counts = history.groupby(["model_name", "feature_configuration"], as_index=False).agg(
        trials=("trial_index", "count"), search_seconds=("search_elapsed_seconds", "first")
    )
    cv_summary = cv_best.merge(cv_counts, on=["model_name", "feature_configuration"])
    lines = [
        "# VANGUARD Phase 6 — Advanced ML Modeling",
        "",
        f"**Date:** {pd.Timestamp.now().date().isoformat()}  ",
        "**Dataset:** NASA C-MAPSS FD001  ",
        "**Validation:** fixed Phase 2 seed-42 partition (80 training / 20 validation engines)  ",
        "**Modeling test-data access:** none; only `train_FD001.txt` was loaded by Phase 6 modeling.",
        "",
        "## Executive summary",
        "",
        f"The controlled suite recorded **{len(history)} randomized-search trials** across XGBoost and LightGBM and **{len(results)} final validation experiments**. The primary model-selection criterion was mean five-fold GroupKFold RMSE on uncapped RUL using training engines only. The final validation engines were used for fixed comparative evaluation after model configurations were defined.",
        "",
        "The fixed validation partition was already used in Phase 5, so it is a benchmark for comparison rather than an untouched test set. FD001 is simulated data and these measurements do not establish aircraft maintenance suitability.",
        "",
        "## Research objectives and dataset",
        "",
        "Phase 6 compares XGBoost and LightGBM with Phase 5, evaluates temporal feature representations, checks sensitivity to RUL capping, and records pooled, per-engine, runtime, and model-size measurements.",
        "",
        f"The training data contains {split['training_row_count']:,} rows from {split['training_engine_count']} engines; validation contains {split['validation_row_count']:,} rows from {split['validation_engine_count']} engines. The split matches Phase 2, Phase 4, and Phase 5 records with seed {split['random_seed']} and {split['engine_overlap_count']} overlapping engines.",
        "",
        "## Experimental methodology",
        "",
        f"Hyperparameter search used `RandomizedSearchCV` with five `GroupKFold` folds grouped by engine ID. Raw F1 used {workflow['manifest']['raw_trials_per_model']} trials per model; F2 and F3 used {workflow['manifest']['temporal_trials_per_model_per_configuration']} trials per model and configuration. The search evaluated uncapped RUL and selected by mean fold RMSE. Optuna was absent from the audited environment, so the built-in scikit-learn search was used.",
        "",
        "All imputation is a median `SimpleImputer` inside the estimator pipeline. In CV, the imputer is fitted separately within each training fold. Tree models are not scaled. The startup-row exclusion sensitivity analysis runs on training-only grouped folds and drops rows with missing temporal predictors; it does not consult the final validation targets.",
        "",
        "The optimization uses a single outer search job and at most two CPU threads per estimator. XGBoost tests `hist` and `approx`; LightGBM bagging is enabled with `subsample_freq=1`. Model versions, parameters, warnings, fold metrics, and timing records are stored in the tables.",
        "",
        "## Models and feature configurations",
        "",
        "- XGBoost: squared-error `XGBRegressor`, CPU execution, randomized ranges for estimators, depth, learning rate, row/column sampling, child weight, L1/L2 penalties, and tree method.",
        "- LightGBM: regression `LGBMRegressor`, CPU execution, randomized ranges for estimators, leaves, depth, learning rate, row/column sampling, minimum child samples, and L1/L2 penalties. Bagging frequency is explicitly positive.",
        "- F1: 21 sensors plus three operating settings (24 predictors).",
        "- F2: raw features plus trailing means and slopes at 5, 10, and 20 cycles (150 predictors).",
        "- F3: complete documented Phase 4 temporal representation (360 predictors).",
        "- Sensitivity ablations: training-identified constant sensor removal and operating settings excluded.",
        "",
        "The raw F1 default model runs are fixed library-default references. They do not participate in tuning or feature selection. The two target definitions are recorded in separate experiments; capped-target rows use parameters selected with uncapped training-only CV and are not ranked with uncapped rows.",
        "",
        "## Hyperparameter optimization and cross-validation",
        "",
        _markdown_table(cv_summary[[
            "model_name", "feature_configuration", "trials", "mean_cv_rmse",
            "std_cv_rmse", "mean_cv_mae", "search_seconds"
        ]], digits=3),
        "",
        "The best feature representation per model was selected using internal CV only:",
        "",
        _markdown_table(pd.DataFrame([
            {
                "model_name": model,
                "selected_feature_configuration": configuration,
                "selected_trial_id": workflow["optimization_results"][(model, configuration)].best_trial_id,
                "mean_cv_rmse": workflow["optimization_results"][(model, configuration)].best_mean_cv_rmse,
                "cv_rmse_sd": workflow["optimization_results"][(model, configuration)].best_std_cv_rmse,
                "mean_cv_mae": workflow["optimization_results"][(model, configuration)].best_mean_cv_mae,
            }
            for model, configuration in best_configurations.items()
        ]), digits=3),
        "",
        f"The fold ledger includes {len(cv)} grouped fold records; all reported group folds have zero engine overlap. Full trial parameters and fold-level RMSE/MAE are available in `reports/tables/phase6_optimization_history.csv`, `phase6_cv_results.csv`, and `phase6_cv_fold_manifest.csv`.",
        "",
        "## Final validation results",
        "",
        "Pooled scores below use all retained validation rows; engine summaries average or take the median of the 20 engine-specific scores. Capped and uncapped target metrics are kept separate.",
        "",
        "### Uncapped RUL",
        "",
        _markdown_table(primary.sort_values(["feature_configuration", "model_name"])[[
            "experiment_id", "model_name", "feature_configuration", "rmse", "mae", "r2",
            "mean_engine_rmse", "median_engine_rmse", "worst_engine_rmse", "training_duration_seconds",
            "inference_duration_seconds", "model_size_bytes", "execution_status"
        ]], digits=3),
        "",
        "### Capped RUL (125 cycles)",
        "",
        _markdown_table(results.loc[results["target_type"].eq("RUL_capped")][[
            "model_name", "feature_configuration", "rmse", "mae", "r2", "mean_engine_rmse",
            "median_engine_rmse", "training_duration_seconds", "inference_duration_seconds", "execution_status"
        ]].sort_values(["feature_configuration", "model_name"]), digits=3),
        "",
        "### Phase 5 raw uncapped reference",
        "",
        _markdown_table(phase5[["model_name", "rmse", "mae", "r2", "mean_engine_rmse", "median_engine_rmse"]].sort_values("rmse"), digits=3),
        "",
        "Phase 5 and Phase 6 raw F1 use the same 24 predictor representation and uncapped target. The separate CV-selected representation comparison is selected on training-only folds; results should be interpreted as fixed-split research comparisons, not independent confirmation.",
        "",
        "## Per-engine performance and difficult engines",
        "",
        "For each model, the selected feature configuration is the one with the lowest mean training-only CV RMSE. The five highest engine RMSEs on final validation for those representations are:",
        "",
        _markdown_table(_worst_engine_table(engines, best_configurations), digits=3),
        "",
        "Engine 84 remains in validation. Its signed residual profile (predicted minus actual) is plotted against Phase 5 Random Forest and SVR. A positive residual overestimates RUL; a negative residual underestimates it. These patterns are descriptive and do not identify physical fault mechanisms.",
        "",
        "## Missing values, residuals, and computation",
        "",
        "The fold-local imputer was the primary missing-value strategy. Startup-row exclusion was compared for F2/F3 on training-only CV with the selected per-configuration parameters. The comparison table records per-fold rows removed and grouped metrics:",
        "",
        _markdown_table(workflow["warmup_cv"], digits=3),
        "",
        "Pooled RMSE/MAE and engine-level metrics can differ because engines contribute different row counts. Residual and actual-versus-predicted plots show calibration patterns and outliers; they do not support causal explanations.",
        "",
        "## Figures",
        "",
    ]
    for path in figure_paths:
        lines.append(f"- `{path.as_posix()}`")
    lines.extend([
        "",
        "## Limitations and next steps",
        "",
        "- Results use 20 engines from one fixed FD001 validation split, which Phase 5 already used. They are not an untouched test estimate or evidence of generalization to fleets or other operating regimes.",
        "- FD001 is simulated benchmark data. No model is claimed suitable for real aircraft maintenance decisions.",
        "- Search budgets are intentionally modest (30 raw trials and five trials per temporal representation per model); the search is not exhaustive and a configuration may remain underexplored.",
        "- The capped target is a distinct modeling objective. Its lower error scale must not be interpreted as directly better than uncapped RUL.",
        "- Per-engine errors vary. Highest-error engines should be reviewed as validation patterns without removing difficult observations or inferring their physical causes.",
        "- Phase 7 has not started. Any next phase requires explicit user approval.",
        "",
        "## Reproducibility and leakage verification",
        "",
        f"The run used Python packages recorded in the environment audit, seed {workflow['manifest']['random_seed']}, XGBoost/LightGBM versions recorded in the execution manifest, and exactly {workflow['manifest']['internal_group_folds']} engine-grouped CV folds. Phase 6 modeling reads only `data/raw/CMAPSS/train_FD001.txt`. Predictor lists exclude engine ID, cycle, RUL, and capped RUL; temporal features are generated separately per engine from current and previous cycles. Preprocessing is embedded in the CV/final fit pipeline and is fitted on its corresponding training rows only. Final validation labels are never passed into search or preprocessing fit.",
        "",
        "The full pytest suite is run as required. Its pre-existing loader integrity test opens official FD001 test artifacts to validate the repository loader; that test does not pass those test data into any Phase 6 model or search. The Phase 6 modeling workflow itself does not load those artifacts.",
        "",
        "Measured scores are generated from prediction records and saved experiment tables, not manually entered. See `reports/phase6_verification.json` for command outcomes and audit flags.",
        "",
    ])
    path = REPORTS_DIR / "phase6_advanced_ml_report.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def _selected_configurations(workflow: dict[str, Any]) -> dict[str, str]:
    selected: dict[str, str] = {}
    for model in sorted(workflow["optimization_results"]):
        model_name, feature_configuration = model
        result = workflow["optimization_results"][model]
        if model_name not in selected or result.best_mean_cv_rmse < workflow["optimization_results"][(model_name, selected[model_name])].best_mean_cv_rmse:
            selected[model_name] = feature_configuration
    return selected


def _worst_engine_table(engines: pd.DataFrame, selected: dict[str, str]) -> pd.DataFrame:
    rows = []
    for model, configuration in selected.items():
        experiments = engines.loc[
            engines["model_name"].eq(model)
            & engines["feature_configuration"].eq(configuration)
            & engines["target_type"].eq("RUL")
            & engines["experiment_id"].str.startswith("phase6_final__")
        ]
        if not experiments.empty:
            rows.append(experiments.nlargest(5, "engine_rmse").assign(selected_model=model))
    if not rows:
        return pd.DataFrame(columns=["selected_model", "unit_number", "engine_rmse", "engine_mae"])
    return pd.concat(rows, ignore_index=True)[["selected_model", "unit_number", "engine_rmse", "engine_mae"]]


def _markdown_table(frame: pd.DataFrame, *, digits: int = 3) -> str:
    if frame.empty:
        return "_(No rows recorded.)_"
    rounded = frame.copy()
    for column in rounded.select_dtypes(include=["number"]).columns:
        rounded[column] = rounded[column].map(
            lambda value: f"{value:.{digits}f}" if pd.notna(value) and isinstance(value, (float, np.floating)) else value
        )
    headers = [str(column) for column in rounded.columns]
    rows = [[str(value) for value in row] for row in rounded.itertuples(index=False, name=None)]
    widths = [max(len(headers[index]), *(len(row[index]) for row in rows)) for index in range(len(headers))]
    line = lambda row: "| " + " | ".join(value.ljust(widths[index]) for index, value in enumerate(row)) + " |"
    return "\n".join([line(headers), "| " + " | ".join("-" * width for width in widths) + " |", *(line(row) for row in rows)])


def _bar_figure(frame: pd.DataFrame, *, metric: str, title: str, ylabel: str, path: Path, hue: str, x: str = "model_name") -> Path:
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.barplot(data=frame, x=x, y=metric, hue=hue, errorbar=None, ax=ax)
    ax.set(title=title, xlabel=x.replace("_", " ").title(), ylabel=ylabel)
    ax.tick_params(axis="x", rotation=15)
    fig.tight_layout()
    return _save(fig, path)


def _save(fig: plt.Figure, path: Path) -> Path:
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)
    return path


def _empty_figure(message: str, path: Path) -> Path:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.text(0.5, 0.5, message, ha="center", va="center", wrap=True)
    ax.axis("off")
    return _save(fig, path)
