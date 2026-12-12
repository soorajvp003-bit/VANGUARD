"""Validation evaluation and warm-up sensitivity checks for Phase 6."""

from __future__ import annotations

import json
import pickle
import time
import warnings
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.model_selection import GroupKFold

from vanguard.config import CYCLE_COLUMN, ID_COLUMN
from vanguard.models.evaluation import calculate_metrics, per_engine_metrics
from vanguard.models.phase6_advanced import (
    PHASE6_MODEL_THREADS,
    PHASE6_RANDOM_SEED,
    build_advanced_pipeline,
    model_version,
)
from vanguard.models.phase6_optimization import grouped_fold_manifest


@dataclass
class ValidationRun:
    result: dict[str, Any]
    engine_metrics: pd.DataFrame
    predictions: pd.DataFrame
    fitted_pipeline: Any | None


def run_final_validation(
    training_features: pd.DataFrame,
    validation_features: pd.DataFrame,
    *,
    experiment_id: str,
    model_name: str,
    feature_configuration: str,
    predictor_columns: list[str] | tuple[str, ...],
    target_type: str,
    model_parameters: dict[str, Any],
    missing_value_strategy: str = "training_median_imputation",
    optimization_method: str = "RandomizedSearchCV_GroupKFold",
    optimization_seed: int = PHASE6_RANDOM_SEED,
    cv_fold_count: int = 5,
    cv_mean_rmse: float | None = None,
    cv_std_rmse: float | None = None,
    cv_mean_mae: float | None = None,
    n_jobs: int = PHASE6_MODEL_THREADS,
) -> ValidationRun:
    """Fit on the 80 training engines and evaluate once on fixed validation."""
    if target_type not in {"RUL", "RUL_capped"}:
        raise ValueError("target_type must be RUL or RUL_capped")
    if missing_value_strategy not in {"training_median_imputation", "startup_row_exclusion"}:
        raise ValueError("Unsupported missing-value strategy")
    predictors = list(predictor_columns)
    for partition_name, frame in (("training", training_features), ("validation", validation_features)):
        required = [ID_COLUMN, CYCLE_COLUMN, target_type, *predictors]
        missing = [column for column in required if column not in frame]
        if missing:
            raise ValueError(f"{partition_name} feature frame is missing columns: {missing}")
    train_engines = set(training_features[ID_COLUMN].unique())
    validation_engines = set(validation_features[ID_COLUMN].unique())
    overlap = sorted(train_engines.intersection(validation_engines))
    if overlap:
        raise ValueError(f"Training and final validation engine IDs overlap: {overlap}")

    train_mask = pd.Series(True, index=training_features.index)
    validation_mask = pd.Series(True, index=validation_features.index)
    if missing_value_strategy == "startup_row_exclusion":
        train_mask = training_features[predictors].notna().all(axis=1)
        validation_mask = validation_features[predictors].notna().all(axis=1)
        if training_features.loc[~train_mask].groupby(ID_COLUMN).size().gt(1).any():
            raise ValueError("Startup exclusion removed more than one row for a training engine")
        if validation_features.loc[~validation_mask].groupby(ID_COLUMN).size().gt(1).any():
            raise ValueError("Startup exclusion removed more than one row for a validation engine")
    train_used = training_features.loc[train_mask].copy()
    validation_used = validation_features.loc[validation_mask].copy()
    if train_used.empty or validation_used.empty:
        raise ValueError("Missing-value strategy removed every training or validation row")
    x_train = train_used.loc[:, predictors]
    y_train = train_used[target_type].to_numpy(dtype=float)
    x_validation = validation_used.loc[:, predictors]
    y_validation = validation_used[target_type].to_numpy(dtype=float)
    if not np.isfinite(y_train).all() or not np.isfinite(y_validation).all():
        raise ValueError("Target arrays must contain finite values")

    pipeline = build_advanced_pipeline(
        model_name,
        predictors,
        model_parameters=model_parameters,
        random_seed=PHASE6_RANDOM_SEED,
        n_jobs=n_jobs,
    )
    warning_messages: list[str] = []
    started = time.perf_counter()
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter("always")
        pipeline.fit(x_train, y_train)
    training_seconds = time.perf_counter() - started
    warning_messages = [str(item.message) for item in captured]
    started = time.perf_counter()
    prediction = np.asarray(pipeline.predict(x_validation), dtype=float).reshape(-1)
    inference_seconds = time.perf_counter() - started
    pooled = calculate_metrics(y_validation, prediction)
    predictions = pd.DataFrame({
        "experiment_id": experiment_id,
        "model_name": model_name,
        "feature_configuration": feature_configuration,
        "target_type": target_type,
        ID_COLUMN: validation_used[ID_COLUMN].to_numpy(dtype=int),
        CYCLE_COLUMN: validation_used[CYCLE_COLUMN].to_numpy(dtype=int),
        "actual_rul": y_validation,
        "predicted_rul": prediction,
        "residual": prediction - y_validation,
    })
    engine = per_engine_metrics(predictions)
    engine["experiment_id"] = experiment_id
    engine["model_name"] = model_name
    engine["feature_configuration"] = feature_configuration
    engine["target_type"] = target_type
    engine["missing_value_strategy"] = missing_value_strategy
    engine["validation_rows_removed_for_warmup"] = engine[ID_COLUMN].map(
        validation_features.loc[~validation_mask].groupby(ID_COLUMN).size()
    ).fillna(0).astype(int)
    model_size = len(pickle.dumps(pipeline, protocol=pickle.HIGHEST_PROTOCOL))
    result = {
        "experiment_id": experiment_id,
        "model_name": model_name,
        "model_version": model_version(model_name),
        "feature_configuration": feature_configuration,
        "predictor_columns": json.dumps(predictors),
        "predictor_count": len(predictors),
        "target_type": target_type,
        "missing_value_strategy": missing_value_strategy,
        "scaling_strategy": "none_tree_model",
        "model_parameters": json.dumps(model_parameters, sort_keys=True, default=_json_default),
        "optimization_method": optimization_method,
        "optimization_seed": optimization_seed,
        "cv_fold_count": cv_fold_count,
        "mean_cv_rmse": cv_mean_rmse,
        "std_cv_rmse": cv_std_rmse,
        "mean_cv_mae": cv_mean_mae,
        "training_row_count": int(len(train_used)),
        "validation_row_count": int(len(validation_used)),
        "training_rows_removed": int((~train_mask).sum()),
        "validation_rows_removed": int((~validation_mask).sum()),
        "training_engine_count": int(train_used[ID_COLUMN].nunique()),
        "validation_engine_count": int(validation_used[ID_COLUMN].nunique()),
        **pooled,
        "mean_engine_rmse": float(engine["engine_rmse"].mean()),
        "median_engine_rmse": float(engine["engine_rmse"].median()),
        "worst_engine_rmse": float(engine["engine_rmse"].max()),
        "best_engine_rmse": float(engine["engine_rmse"].min()),
        "mean_engine_mae": float(engine["engine_mae"].mean()),
        "median_engine_mae": float(engine["engine_mae"].median()),
        "training_duration_seconds": float(training_seconds),
        "inference_duration_seconds": float(inference_seconds),
        "model_size_bytes": int(model_size),
        "random_seed": PHASE6_RANDOM_SEED,
        "execution_status": "completed_with_warning" if warning_messages else "completed",
        "warning_messages": " | ".join(warning_messages),
        "training_engine_ids": json.dumps(sorted(int(value) for value in train_engines)),
        "validation_engine_ids": json.dumps(sorted(int(value) for value in validation_engines)),
        "engine_overlap_count": 0,
    }
    return ValidationRun(result, engine, predictions, pipeline)


def evaluate_startup_exclusion_cv(
    features: pd.DataFrame,
    target: pd.Series | np.ndarray,
    groups: pd.Series | np.ndarray,
    *,
    model_name: str,
    feature_configuration: str,
    predictor_columns: list[str] | tuple[str, ...],
    model_parameters: dict[str, Any],
    n_splits: int = 5,
    random_seed: int = PHASE6_RANDOM_SEED,
    n_jobs: int = PHASE6_MODEL_THREADS,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Score temporal startup-row exclusion on training-only GroupKFold folds."""
    x = features.loc[:, list(predictor_columns)]
    y = np.asarray(target, dtype=float).reshape(-1)
    group_values = np.asarray(groups).reshape(-1)
    splitter, splits, manifest = grouped_fold_manifest(
        group_values,
        n_splits=n_splits,
        target=y,
    )
    del splitter
    fold_rows: list[dict[str, Any]] = []
    for fold_number, (train_indices, validation_indices) in enumerate(splits, start=1):
        x_train = x.iloc[train_indices]
        x_validation = x.iloc[validation_indices]
        y_train = y[train_indices]
        y_validation = y[validation_indices]
        train_keep = x_train.notna().all(axis=1).to_numpy()
        validation_keep = x_validation.notna().all(axis=1).to_numpy()
        if not train_keep.any() or not validation_keep.any():
            raise ValueError("Startup exclusion removed all rows from an internal fold")
        train_engine_ids = sorted(np.unique(group_values[train_indices]).tolist())
        validation_engine_ids = sorted(np.unique(group_values[validation_indices]).tolist())
        if set(train_engine_ids).intersection(validation_engine_ids):
            raise RuntimeError(f"Startup-exclusion fold {fold_number} has engine overlap")
        pipeline = build_advanced_pipeline(
            model_name,
            predictor_columns,
            model_parameters=model_parameters,
            random_seed=random_seed,
            n_jobs=n_jobs,
        )
        caught: list[str] = []
        with warnings.catch_warnings(record=True) as warning_records:
            warnings.simplefilter("always")
            pipeline.fit(x_train.loc[train_keep], y_train[train_keep])
        caught.extend(str(item.message) for item in warning_records)
        predicted = pipeline.predict(x_validation.loc[validation_keep])
        metrics = calculate_metrics(y_validation[validation_keep], predicted)
        fold_rows.append({
            "experiment_id": f"phase6_startup_exclusion_cv_{model_name}__{feature_configuration}__fold{fold_number}",
            "model_name": model_name,
            "feature_configuration": feature_configuration,
            "target_type": "RUL",
            "preprocessing_strategy": "startup_row_exclusion",
            "fold": fold_number,
            "training_rows": int(train_keep.sum()),
            "validation_rows": int(validation_keep.sum()),
            "training_rows_removed": int((~train_keep).sum()),
            "validation_rows_removed": int((~validation_keep).sum()),
            "training_engine_count": len(train_engine_ids),
            "validation_engine_count": len(validation_engine_ids),
            "training_engine_ids": json.dumps(train_engine_ids),
            "validation_engine_ids": json.dumps(validation_engine_ids),
            "engine_overlap_count": 0,
            "fold_rmse": metrics["rmse"],
            "fold_mae": metrics["mae"],
            "parameters": json.dumps(model_parameters, sort_keys=True, default=_json_default),
            "warning_messages": " | ".join(caught),
        })
    results = pd.DataFrame(fold_rows)
    summary = pd.DataFrame([{
        "experiment_id": f"phase6_startup_exclusion_cv_{model_name}__{feature_configuration}__summary",
        "model_name": model_name,
        "feature_configuration": feature_configuration,
        "target_type": "RUL",
        "preprocessing_strategy": "startup_row_exclusion",
        "fold_count": n_splits,
        "mean_cv_rmse": float(results["fold_rmse"].mean()),
        "std_cv_rmse": float(results["fold_rmse"].std(ddof=0)),
        "mean_cv_mae": float(results["fold_mae"].mean()),
        "std_cv_mae": float(results["fold_mae"].std(ddof=0)),
        "training_rows_removed_per_fold": json.dumps(results["training_rows_removed"].tolist()),
        "validation_rows_removed_per_fold": json.dumps(results["validation_rows_removed"].tolist()),
    }])
    return results, summary


def write_experiment_results_table(
    results: pd.DataFrame,
    destination: str | Path,
) -> Path:
    """Persist a measured experiment ledger after validating its identifiers."""
    if "experiment_id" not in results or results.empty:
        raise ValueError("Experiment result table must contain measured rows and experiment_id")
    if results["experiment_id"].duplicated().any():
        raise ValueError("Experiment result IDs must be unique")
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(path, index=False)
    return path


def _json_default(value: Any) -> Any:
    if isinstance(value, np.generic):
        return value.item()
    return str(value)
