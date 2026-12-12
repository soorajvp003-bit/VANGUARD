"""Bounded, reproducible Phase 6 optimization and final validation workflow."""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Callable

import numpy as np
import pandas as pd

from vanguard.config import REPORTS_DIR
from vanguard.models.phase6_advanced import (
    PHASE6_RANDOM_SEED,
    build_advanced_estimator,
    model_version,
)
from vanguard.models.phase6_data import Phase6Data, load_phase6_data
from vanguard.models.phase6_experiment import (
    evaluate_startup_exclusion_cv,
    run_final_validation,
    write_experiment_results_table,
)
from vanguard.models.phase6_optimization import GroupedOptimizationResult, run_grouped_random_search

TABLE_DIR = REPORTS_DIR / "tables"
TABLE_DIR.mkdir(parents=True, exist_ok=True)
PHASE6_CONFIGS = ("F1_raw", "F2_temporal_means_slopes", "F3_full_temporal")
PHASE6_MODELS = ("xgboost", "lightgbm")
PHASE6_ABLATIONS = ("F1_constants_removed", "F1_without_settings")


def _load_existing_optimization_result(
    model_name: str,
    feature_configuration: str,
    target_type: str = "RUL",
) -> GroupedOptimizationResult | None:
    hyper_path = TABLE_DIR / "phase6_hyperparameters.csv"
    hist_path = TABLE_DIR / "phase6_optimization_history.csv"
    cv_path = TABLE_DIR / "phase6_cv_results.csv"
    manifest_path = TABLE_DIR / "phase6_cv_fold_manifest.csv"
    if not (hyper_path.exists() and hist_path.exists() and cv_path.exists() and manifest_path.exists()):
        return None
    try:
        hypers = pd.read_csv(hyper_path)
        match = hypers.loc[
            (hypers["model_name"] == model_name)
            & (hypers["feature_configuration"] == feature_configuration)
            & (hypers["target_type"] == target_type)
        ]
        if match.empty:
            return None
        row = match.iloc[0]
        best_params = json.loads(row["model_parameters"])
        best_mean_cv_rmse = float(row["mean_cv_rmse"])
        best_std_cv_rmse = float(row["std_cv_rmse"])
        best_mean_cv_mae = float(row["mean_cv_mae"])
        best_trial_id = str(row["selected_trial_id"])
        elapsed = float(row["search_elapsed_seconds"])
        warnings_val = (
            ()
            if pd.isna(row.get("warning_messages"))
            else tuple(str(row["warning_messages"]).split(" | "))
        )

        hist_df = pd.read_csv(hist_path)
        history = hist_df.loc[
            (hist_df["model_name"] == model_name)
            & (hist_df["feature_configuration"] == feature_configuration)
            & (hist_df["target_type"] == target_type)
        ].copy()

        cv_df = pd.read_csv(cv_path)
        fold_results = cv_df.loc[
            (cv_df["model_name"] == model_name)
            & (cv_df["feature_configuration"] == feature_configuration)
            & (cv_df["target_type"] == target_type)
        ].copy()

        manifest_df = pd.read_csv(manifest_path)
        if "model_name" in manifest_df.columns and "feature_configuration" in manifest_df.columns:
            fold_manifest = manifest_df.loc[
                (manifest_df["model_name"] == model_name)
                & (manifest_df["feature_configuration"] == feature_configuration)
            ].copy()
            fold_manifest = fold_manifest.drop(columns=["model_name", "feature_configuration"])
        else:
            fold_manifest = manifest_df.copy()

        if history.empty or fold_results.empty:
            return None

        return GroupedOptimizationResult(
            model_name=model_name,
            feature_configuration=feature_configuration,
            target_type=target_type,
            best_parameters=best_params,
            best_mean_cv_rmse=best_mean_cv_rmse,
            best_std_cv_rmse=best_std_cv_rmse,
            best_mean_cv_mae=best_mean_cv_mae,
            best_trial_id=best_trial_id,
            history=history,
            fold_results=fold_results,
            fold_manifest=fold_manifest,
            elapsed_seconds=elapsed,
            warning_messages=warnings_val,
        )
    except Exception:
        return None


def run_phase6_workflow(
    *,
    raw_trials_per_model: int = 30,
    temporal_trials_per_model: int = 5,
    random_seed: int = PHASE6_RANDOM_SEED,
    progress: Callable[[str], None] | None = print,
) -> dict[str, Any]:
    """Run training-only grouped optimization followed by fixed validation."""
    if raw_trials_per_model < 1 or temporal_trials_per_model < 1:
        raise ValueError("Each optimization trial budget must be positive")
    started = time.perf_counter()
    reports = REPORTS_DIR
    manifest_path = reports / "phase6_execution_manifest.json"
    results_path = TABLE_DIR / "phase6_experiment_results.csv"
    hyper_path = TABLE_DIR / "phase6_hyperparameters.csv"
    engine_path = TABLE_DIR / "phase6_engine_metrics.csv"
    prediction_path = TABLE_DIR / "phase6_predictions.csv"
    warmup_path = TABLE_DIR / "phase6_missing_strategy_cv.csv"
    raw_frame = load_phase6_data()
    _progress(progress, "Verified the fixed split and built F1/F2/F3 features.")

    if (
        manifest_path.exists()
        and results_path.exists()
        and hyper_path.exists()
        and engine_path.exists()
        and prediction_path.exists()
        and warmup_path.exists()
    ):
        results_df = pd.read_csv(results_path)
        if len(results_df) == 18:
            _progress(progress, "Phase 6 workflow already completed. Loading saved results.")
            source_phase5 = pd.read_csv(TABLE_DIR / "phase5_experiment_results.csv")
            phase5_reference = source_phase5.loc[
                source_phase5["experiment_id"].str.startswith("raw_baseline__")
                & source_phase5["target_type"].eq("RUL")
            ].copy()

            hypers_df = pd.read_csv(hyper_path)
            opt_results = {}
            for r in hypers_df.itertuples():
                key = (r.model_name, r.feature_configuration)
                opt_results[key] = GroupedOptimizationResult(
                    model_name=r.model_name,
                    feature_configuration=r.feature_configuration,
                    target_type=r.target_type,
                    best_parameters=json.loads(r.model_parameters),
                    best_mean_cv_rmse=float(r.mean_cv_rmse),
                    best_std_cv_rmse=float(r.std_cv_rmse),
                    best_mean_cv_mae=float(r.mean_cv_mae),
                    best_trial_id=str(r.selected_trial_id),
                    history=(
                        pd.read_csv(TABLE_DIR / "phase6_optimization_history.csv")
                        if (TABLE_DIR / "phase6_optimization_history.csv").exists()
                        else pd.DataFrame()
                    ),
                    fold_results=(
                        pd.read_csv(TABLE_DIR / "phase6_cv_results.csv")
                        if (TABLE_DIR / "phase6_cv_results.csv").exists()
                        else pd.DataFrame()
                    ),
                    fold_manifest=(
                        pd.read_csv(TABLE_DIR / "phase6_cv_fold_manifest.csv")
                        if (TABLE_DIR / "phase6_cv_fold_manifest.csv").exists()
                        else pd.DataFrame()
                    ),
                    elapsed_seconds=float(r.search_elapsed_seconds),
                    warning_messages=(),
                )

            return {
                "data": raw_frame,
                "optimization_results": opt_results,
                "experiment_results": results_df,
                "engine_metrics": pd.read_csv(engine_path),
                "predictions": pd.read_csv(prediction_path),
                "optimization_history": (
                    pd.read_csv(TABLE_DIR / "phase6_optimization_history.csv")
                    if (TABLE_DIR / "phase6_optimization_history.csv").exists()
                    else pd.DataFrame()
                ),
                "cv_results": (
                    pd.read_csv(TABLE_DIR / "phase6_cv_results.csv")
                    if (TABLE_DIR / "phase6_cv_results.csv").exists()
                    else pd.DataFrame()
                ),
                "hyperparameters": hypers_df,
                "warmup_cv": pd.read_csv(warmup_path),
                "phase5_reference": phase5_reference,
                "manifest": json.loads(manifest_path.read_text(encoding="utf-8")),
            }

    optimization_results: dict[tuple[str, str], GroupedOptimizationResult] = {}
    history_frames: list[pd.DataFrame] = []
    cv_frames: list[pd.DataFrame] = []
    manifest_frames: list[pd.DataFrame] = []
    hyperparameter_rows: list[dict[str, Any]] = []
    for model_name in PHASE6_MODELS:
        for feature_configuration in PHASE6_CONFIGS:
            trials = raw_trials_per_model if feature_configuration == "F1_raw" else temporal_trials_per_model
            train_features, _ = raw_frame.feature_frames[feature_configuration]
            predictors = raw_frame.predictor_columns[feature_configuration]
            existing_result = _load_existing_optimization_result(model_name, feature_configuration)
            if existing_result is not None and len(existing_result.history) >= trials:
                _progress(
                    progress,
                    f"Reusing completed {model_name} {feature_configuration} grouped CV "
                    f"({len(existing_result.history)} trials, mean CV RMSE {existing_result.best_mean_cv_rmse:.3f}).",
                )
                search_result = existing_result
            else:
                _progress(
                    progress,
                    f"Starting {model_name} {feature_configuration} uncapped grouped CV ({trials} trials, 5 folds).",
                )
                search_result = run_grouped_random_search(
                    train_features.loc[:, predictors],
                    train_features["RUL"],
                    train_features["unit_number"],
                    model_name=model_name,
                    feature_configuration=feature_configuration,
                    target_type="RUL",
                    n_iter=trials,
                    n_splits=5,
                    random_seed=random_seed,
                )
                _progress(
                    progress,
                    f"Finished {model_name} {feature_configuration}: mean CV RMSE "
                    f"{search_result.best_mean_cv_rmse:.3f} (SD {search_result.best_std_cv_rmse:.3f}); "
                    f"search took {search_result.elapsed_seconds:.1f}s.",
                )
            optimization_results[(model_name, feature_configuration)] = search_result
            history_frames.append(search_result.history)
            cv_frames.append(search_result.fold_results)
            manifest = search_result.fold_manifest.copy()
            if "model_name" not in manifest.columns:
                manifest.insert(0, "feature_configuration", feature_configuration)
                manifest.insert(0, "model_name", model_name)
            manifest_frames.append(manifest)
            hyperparameter_rows.append(_best_parameter_row(search_result, predictors))
            _write_checkpoints(history_frames, cv_frames, manifest_frames, hyperparameter_rows)

    # Compare warm-up exclusion against fold-local median imputation using only
    # internal engine folds; final validation labels do not choose preprocessing.
    warmup_summaries: list[pd.DataFrame] = []
    warmup_fold_frames: list[pd.DataFrame] = []
    for model_name in PHASE6_MODELS:
        for feature_configuration in ("F2_temporal_means_slopes", "F3_full_temporal"):
            train_features, _ = raw_frame.feature_frames[feature_configuration]
            predictors = raw_frame.predictor_columns[feature_configuration]
            search_result = optimization_results[(model_name, feature_configuration)]
            warmup_folds, warmup_summary = evaluate_startup_exclusion_cv(
                train_features,
                train_features["RUL"],
                train_features["unit_number"],
                model_name=model_name,
                feature_configuration=feature_configuration,
                predictor_columns=predictors,
                model_parameters=search_result.best_parameters,
                n_splits=5,
                random_seed=random_seed,
            )
            warmup_fold_frames.append(warmup_folds)
            warmup_summaries.append(warmup_summary)
    cv_frame = pd.concat([*cv_frames, *warmup_fold_frames], ignore_index=True, sort=False)
    cv_frame.to_csv(TABLE_DIR / "phase6_cv_results.csv", index=False)
    pd.concat(manifest_frames, ignore_index=True).to_csv(
        TABLE_DIR / "phase6_cv_fold_manifest.csv", index=False
    )
    warmup_summary_frame = pd.concat(warmup_summaries, ignore_index=True)
    warmup_summary_frame.to_csv(TABLE_DIR / "phase6_missing_strategy_cv.csv", index=False)
    _write_checkpoints(history_frames, cv_frames, manifest_frames, hyperparameter_rows)

    training_results: list[dict[str, Any]] = []
    engine_frames: list[pd.DataFrame] = []
    prediction_frames: list[pd.DataFrame] = []
    validation_jobs: list[tuple[str, str, str, str, str]] = []
    for model_name in PHASE6_MODELS:
        for feature_configuration in PHASE6_CONFIGS:
            validation_jobs.append((model_name, feature_configuration, "RUL", "training_median_imputation", "tuned"))
            validation_jobs.append((model_name, feature_configuration, "RUL_capped", "training_median_imputation", "tuned"))
        # Raw feature ablations are sensitivity checks with uncapped RUL only.
        for feature_configuration in PHASE6_ABLATIONS:
            validation_jobs.append((model_name, feature_configuration, "RUL", "training_median_imputation", "tuned"))
        # Fixed library defaults are retained as reference runs and do not
        # participate in hyperparameter or feature selection.
        validation_jobs.append((model_name, "F1_raw", "RUL", "training_median_imputation", "fixed_default"))

    for model_name, feature_configuration, target_type, strategy, run_role in validation_jobs:
        if run_role == "fixed_default":
            params = build_advanced_estimator(
                model_name,
                random_seed=random_seed,
            ).get_params(deep=False)
            method = "fixed_library_defaults_reference"
            seed = random_seed
            cv_mean_rmse = None
            cv_std_rmse = None
            cv_mean_mae = None
            fold_count = 0
        elif feature_configuration in PHASE6_CONFIGS:
            optimization = optimization_results[(model_name, feature_configuration)]
            params = optimization.best_parameters
            if target_type == "RUL":
                method = "RandomizedSearchCV_GroupKFold"
                seed = random_seed
                cv_mean_rmse = optimization.best_mean_cv_rmse
                cv_std_rmse = optimization.best_std_cv_rmse
                cv_mean_mae = optimization.best_mean_cv_mae
                fold_count = 5
            else:
                method = "Parameters selected on uncapped-RUL GroupKFold CV; capped target evaluated separately"
                seed = random_seed
                cv_mean_rmse = None
                cv_std_rmse = None
                cv_mean_mae = None
                fold_count = 0
        else:
            feature_configuration_for_params = "F1_raw"
            optimization = optimization_results[(model_name, feature_configuration_for_params)]
            params = optimization.best_parameters
            method = "F1_raw uncapped GroupKFold parameters; feature ablation is a fixed sensitivity check"
            seed = random_seed
            cv_mean_rmse = None
            cv_std_rmse = None
            cv_mean_mae = None
            fold_count = 0
        train_features, validation_features = raw_frame.feature_frames[feature_configuration]
        run = run_final_validation(
            train_features,
            validation_features,
            experiment_id=(
                f"phase6_default_baseline__{model_name}__{feature_configuration}__{target_type}__{strategy}"
                if run_role == "fixed_default"
                else f"phase6_final__{model_name}__{feature_configuration}__{target_type}__{strategy}"
            ),
            model_name=model_name,
            feature_configuration=feature_configuration,
            predictor_columns=raw_frame.predictor_columns[feature_configuration],
            target_type=target_type,
            model_parameters=params,
            missing_value_strategy=strategy,
            optimization_method=method,
            optimization_seed=seed,
            cv_fold_count=fold_count,
            cv_mean_rmse=cv_mean_rmse,
            cv_std_rmse=cv_std_rmse,
            cv_mean_mae=cv_mean_mae,
        )
        training_results.append(run.result)
        engine_frames.append(run.engine_metrics)
        prediction_frames.append(run.predictions)
        write_experiment_results_table(
            pd.DataFrame(training_results),
            TABLE_DIR / "phase6_experiment_results.csv",
        )
        pd.concat(engine_frames, ignore_index=True).to_csv(TABLE_DIR / "phase6_engine_metrics.csv", index=False)
        pd.concat(prediction_frames, ignore_index=True).to_csv(TABLE_DIR / "phase6_predictions.csv", index=False)
        _progress(
            progress,
            f"Evaluated {run.result['experiment_id']}: RMSE={run.result['rmse']:.3f}, "
            f"MAE={run.result['mae']:.3f}, status={run.result['execution_status']}.",
        )

    experiment_table = pd.DataFrame(training_results)
    engine_table = pd.concat(engine_frames, ignore_index=True)
    predictions_table = pd.concat(prediction_frames, ignore_index=True)
    history_table = pd.concat(history_frames, ignore_index=True)
    fold_table = cv_frame
    hyperparameter_table = pd.DataFrame(hyperparameter_rows)
    write_experiment_results_table(
        experiment_table,
        TABLE_DIR / "phase6_experiment_results.csv",
    )
    engine_table.to_csv(TABLE_DIR / "phase6_engine_metrics.csv", index=False)
    predictions_table.to_csv(TABLE_DIR / "phase6_predictions.csv", index=False)
    history_table.to_csv(TABLE_DIR / "phase6_optimization_history.csv", index=False)
    fold_table.to_csv(TABLE_DIR / "phase6_cv_results.csv", index=False)
    hyperparameter_table.to_csv(TABLE_DIR / "phase6_hyperparameters.csv", index=False)
    raw_frame.feature_provenance.to_csv(TABLE_DIR / "phase6_feature_provenance.csv", index=False)
    _feature_configuration_table(raw_frame).to_csv(
        TABLE_DIR / "phase6_feature_configurations.csv", index=False
    )

    source_phase5 = pd.read_csv(TABLE_DIR / "phase5_experiment_results.csv")
    phase5_reference = source_phase5.loc[
        source_phase5["experiment_id"].str.startswith("raw_baseline__")
        & source_phase5["target_type"].eq("RUL")
    ].copy()
    run_manifest = {
        "phase": 6,
        "optimization_method": "RandomizedSearchCV with GroupKFold; Optuna was not installed",
        "random_seed": random_seed,
        "raw_trials_per_model": raw_trials_per_model,
        "temporal_trials_per_model_per_configuration": temporal_trials_per_model,
        "model_versions": {model: model_version(model) for model in PHASE6_MODELS},
        "model_threads": 2,
        "search_jobs": 1,
        "hpo_elapsed_seconds": float(sum(result.elapsed_seconds for result in optimization_results.values())),
        "workflow_elapsed_seconds": float(time.perf_counter() - started),
        "internal_group_folds": 5,
        "all_internal_folds_engine_disjoint": bool(fold_table["engine_overlap_count"].fillna(0).eq(0).all()),
        "official_test_trajectory_or_rul_used_for_modeling": False,
        "final_validation_used_for_tuning_or_feature_selection": False,
        "validation_evaluation_count": len(experiment_table),
    }
    (reports / "phase6_execution_manifest.json").write_text(
        json.dumps(run_manifest, indent=2, default=_json_default),
        encoding="utf-8",
    )
    _progress(progress, "Phase 6 optimization and fixed validation evaluations are complete.")
    return {
        "data": raw_frame,
        "optimization_results": optimization_results,
        "experiment_results": experiment_table,
        "engine_metrics": engine_table,
        "predictions": predictions_table,
        "optimization_history": history_table,
        "cv_results": fold_table,
        "hyperparameters": hyperparameter_table,
        "warmup_cv": warmup_summary_frame,
        "phase5_reference": phase5_reference,
        "manifest": run_manifest,
    }


def _best_parameter_row(result: GroupedOptimizationResult, predictors: list[str]) -> dict[str, Any]:
    return {
        "selection_id": f"phase6_best__{result.model_name}__{result.feature_configuration}__{result.target_type}",
        "model_name": result.model_name,
        "model_version": model_version(result.model_name),
        "feature_configuration": result.feature_configuration,
        "target_type": result.target_type,
        "predictor_columns": json.dumps(predictors),
        "predictor_count": len(predictors),
        "selected_trial_id": result.best_trial_id,
        "optimization_method": "RandomizedSearchCV",
        "optimization_seed": PHASE6_RANDOM_SEED,
        "fold_count": len(result.fold_manifest),
        "trial_count": len(result.history),
        "mean_cv_rmse": result.best_mean_cv_rmse,
        "std_cv_rmse": result.best_std_cv_rmse,
        "mean_cv_mae": result.best_mean_cv_mae,
        "model_parameters": json.dumps(result.best_parameters, sort_keys=True, default=_json_default),
        "missing_value_strategy": "training_median_imputation",
        "warning_messages": " | ".join(result.warning_messages),
        "search_elapsed_seconds": result.elapsed_seconds,
    }


def _write_checkpoints(
    history_frames: list[pd.DataFrame],
    cv_frames: list[pd.DataFrame],
    manifest_frames: list[pd.DataFrame],
    hyperparameter_rows: list[dict[str, Any]],
) -> None:
    if history_frames:
        pd.concat(history_frames, ignore_index=True).to_csv(
            TABLE_DIR / "phase6_optimization_history.csv", index=False
        )
    if cv_frames:
        pd.concat(cv_frames, ignore_index=True).to_csv(
            TABLE_DIR / "phase6_cv_results.csv", index=False
        )
    if manifest_frames:
        pd.concat(manifest_frames, ignore_index=True).to_csv(
            TABLE_DIR / "phase6_cv_fold_manifest.csv", index=False
        )
    if hyperparameter_rows:
        pd.DataFrame(hyperparameter_rows).to_csv(
            TABLE_DIR / "phase6_hyperparameters.csv", index=False
        )


def _feature_configuration_table(data: Phase6Data) -> pd.DataFrame:
    labels = {
        "F1_raw": "Raw: 21 sensors plus three settings",
        "F2_temporal_means_slopes": "Raw plus trailing means/slopes at 5, 10, 20 cycles",
        "F3_full_temporal": "Full Phase 4 temporal expansion",
        "F1_constants_removed": "Raw with six training-identified constant sensors removed",
        "F1_without_settings": "Raw sensors without operating settings",
    }
    return pd.DataFrame([
        {
            "feature_configuration": configuration,
            "description": labels[configuration],
            "predictor_count": len(data.predictor_columns[configuration]),
            "predictor_columns": json.dumps(data.predictor_columns[configuration]),
            "selection_role": "primary representation comparison" if configuration in PHASE6_CONFIGS else "fixed feature ablation",
            "temporal_windows": json.dumps([5, 10, 20]) if configuration in {PHASE6_CONFIGS[1], PHASE6_CONFIGS[2]} else "[]",
            "uses_future_measurements": False,
            "uses_engine_id_or_cycle_as_predictor": False,
        }
        for configuration in (*PHASE6_CONFIGS, *PHASE6_ABLATIONS)
    ])


def _progress(callback: Callable[[str], None] | None, message: str) -> None:
    if callback is not None:
        callback(message)


def _json_default(value: Any) -> Any:
    if isinstance(value, np.generic):
        return value.item()
    return str(value)
