"""Engine-grouped randomized search and fold-level Phase 6 evidence."""

from __future__ import annotations

import json
import time
import warnings
from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd
from sklearn.model_selection import GroupKFold, RandomizedSearchCV

from vanguard.config import ID_COLUMN
from vanguard.models.phase6_advanced import (
    PHASE6_MODEL_THREADS,
    PHASE6_RANDOM_SEED,
    build_advanced_pipeline,
    model_version,
    search_parameter_distributions,
)


@dataclass(frozen=True)
class GroupedOptimizationResult:
    model_name: str
    feature_configuration: str
    target_type: str
    best_parameters: dict[str, Any]
    best_mean_cv_rmse: float
    best_std_cv_rmse: float
    best_mean_cv_mae: float
    best_trial_id: str
    history: pd.DataFrame
    fold_results: pd.DataFrame
    fold_manifest: pd.DataFrame
    elapsed_seconds: float
    warning_messages: tuple[str, ...]


def grouped_fold_manifest(
    groups: np.ndarray | pd.Series,
    *,
    n_splits: int = 5,
    target: np.ndarray | pd.Series | None = None,
) -> tuple[GroupKFold, list[tuple[np.ndarray, np.ndarray]], pd.DataFrame]:
    """Build and explicitly verify engine-disjoint GroupKFold partitions."""
    group_values = np.asarray(groups).reshape(-1)
    if group_values.size == 0 or pd.isna(group_values).any():
        raise ValueError("Group labels must be non-empty and finite")
    unique_groups = np.unique(group_values)
    if len(unique_groups) < n_splits:
        raise ValueError("Number of distinct engines must be at least n_splits")
    if n_splits < 2:
        raise ValueError("n_splits must be at least 2")
    y = np.zeros(group_values.shape[0], dtype=float) if target is None else np.asarray(target)
    if y.shape[0] != group_values.shape[0]:
        raise ValueError("Target and group arrays must have the same row count")

    splitter = GroupKFold(n_splits=n_splits)
    placeholder = np.zeros((group_values.shape[0], 1), dtype=np.uint8)
    splits = list(splitter.split(placeholder, y, group_values))
    manifest: list[dict[str, Any]] = []
    for fold_number, (train_indices, validation_indices) in enumerate(splits, start=1):
        train_engines = sorted(np.unique(group_values[train_indices]).tolist())
        validation_engines = sorted(np.unique(group_values[validation_indices]).tolist())
        overlap = sorted(set(train_engines).intersection(validation_engines))
        if overlap:
            raise RuntimeError(f"GroupKFold fold {fold_number} has engine overlap: {overlap}")
        manifest.append({
            "fold": fold_number,
            "training_rows": int(len(train_indices)),
            "validation_rows": int(len(validation_indices)),
            "training_engine_count": int(len(train_engines)),
            "validation_engine_count": int(len(validation_engines)),
            "training_engine_ids": json.dumps(train_engines),
            "validation_engine_ids": json.dumps(validation_engines),
            "engine_overlap_count": 0,
        })
    return splitter, splits, pd.DataFrame(manifest)


def run_grouped_random_search(
    features: pd.DataFrame,
    target: pd.Series | np.ndarray,
    groups: pd.Series | np.ndarray,
    *,
    model_name: str,
    feature_configuration: str,
    target_type: str = "RUL",
    n_iter: int = 30,
    n_splits: int = 5,
    random_seed: int = PHASE6_RANDOM_SEED,
    n_jobs: int = PHASE6_MODEL_THREADS,
) -> GroupedOptimizationResult:
    """Tune uncapped RUL with row metrics scored only on held-out engines."""
    if model_name not in {"xgboost", "lightgbm"}:
        raise ValueError("model_name must be xgboost or lightgbm")
    if target_type != "RUL":
        raise ValueError("Phase 6 model selection must use uncapped RUL")
    if n_iter < 1:
        raise ValueError("n_iter must be positive")
    if features.empty or not features.columns.is_unique:
        raise ValueError("Features must be non-empty with unique columns")
    x = features.copy()
    y = np.asarray(target, dtype=float).reshape(-1)
    group_values = np.asarray(groups).reshape(-1)
    if len(x) != len(y) or len(y) != len(group_values):
        raise ValueError("Feature, target, and group row counts must match")
    if not np.isfinite(y).all():
        raise ValueError("Optimization target must contain finite values")

    splitter, splits, fold_manifest = grouped_fold_manifest(
        group_values,
        n_splits=n_splits,
        target=y,
    )
    pipeline = build_advanced_pipeline(
        model_name,
        x.columns.tolist(),
        random_seed=random_seed,
        n_jobs=n_jobs,
    )
    search = RandomizedSearchCV(
        estimator=pipeline,
        param_distributions=search_parameter_distributions(model_name),
        n_iter=n_iter,
        scoring={
            "rmse": "neg_root_mean_squared_error",
            "mae": "neg_mean_absolute_error",
        },
        refit=False,
        cv=splitter,
        n_jobs=1,
        pre_dispatch=1,
        random_state=random_seed,
        return_train_score=False,
        error_score="raise",
        verbose=0,
    )
    caught: list[str] = []
    started = time.perf_counter()
    with warnings.catch_warnings(record=True) as warning_records:
        warnings.simplefilter("always")
        search.fit(x, y, groups=group_values)
    elapsed = time.perf_counter() - started
    caught.extend(str(item.message) for item in warning_records)
    cv_results = search.cv_results_
    mean_rmse_scores = -np.asarray(cv_results["mean_test_rmse"], dtype=float)
    best_index = int(np.nanargmin(mean_rmse_scores))
    best_params = {
        key.removeprefix("model__"): value
        for key, value in cv_results["params"][best_index].items()
    }
    fold_rows: list[dict[str, Any]] = []
    history_rows: list[dict[str, Any]] = []
    package_version = model_version(model_name)
    for trial_index, params_with_prefix in enumerate(cv_results["params"], start=1):
        trial_id = (
            f"phase6_cv_{model_name}__{feature_configuration}__{target_type}__"
            f"seed{random_seed}__trial{trial_index:03d}"
        )
        params = {
            key.removeprefix("model__"): value
            for key, value in params_with_prefix.items()
        }
        mean_rmse = float(-cv_results["mean_test_rmse"][trial_index - 1])
        mean_mae = float(-cv_results["mean_test_mae"][trial_index - 1])
        std_rmse = float(cv_results["std_test_rmse"][trial_index - 1])
        std_mae = float(cv_results["std_test_mae"][trial_index - 1])
        rank = int(cv_results["rank_test_rmse"][trial_index - 1])
        history_row = {
            "experiment_id": trial_id,
            "trial_index": trial_index,
            "model_name": model_name,
            "model_version": package_version,
            "feature_configuration": feature_configuration,
            "target_type": target_type,
            "predictor_columns": json.dumps(x.columns.tolist()),
            "predictor_count": int(x.shape[1]),
            "optimization_method": "RandomizedSearchCV",
            "optimization_seed": int(random_seed),
            "fold_count": int(n_splits),
            "training_rows": int(len(x)),
            "training_engine_count": int(len(unique_group_ids(group_values))),
            "parameters": json.dumps(params, sort_keys=True, default=_json_default),
            "mean_cv_rmse": mean_rmse,
            "std_cv_rmse": std_rmse,
            "mean_cv_mae": mean_mae,
            "std_cv_mae": std_mae,
            "mean_fit_seconds": float(cv_results["mean_fit_time"][trial_index - 1]),
            "std_fit_seconds": float(cv_results["std_fit_time"][trial_index - 1]),
            "mean_score_seconds": float(cv_results["mean_score_time"][trial_index - 1]),
            "rank_by_mean_cv_rmse": rank,
            "selected_by_cv_rmse": trial_index - 1 == best_index,
            "warning_messages": json.dumps(caught),
            "search_elapsed_seconds": float(elapsed),
        }
        for split_index in range(n_splits):
            fold_row = {
                "experiment_id": trial_id,
                "trial_index": trial_index,
                "model_name": model_name,
                "feature_configuration": feature_configuration,
                "target_type": target_type,
                "fold": split_index + 1,
                "fold_rmse": float(-cv_results[f"split{split_index}_test_rmse"][trial_index - 1]),
                "fold_mae": float(-cv_results[f"split{split_index}_test_mae"][trial_index - 1]),
                "training_rows": int(len(splits[split_index][0])),
                "validation_rows": int(len(splits[split_index][1])),
                "training_engine_count": int(fold_manifest.iloc[split_index]["training_engine_count"]),
                "validation_engine_count": int(fold_manifest.iloc[split_index]["validation_engine_count"]),
                "training_engine_ids": fold_manifest.iloc[split_index]["training_engine_ids"],
                "validation_engine_ids": fold_manifest.iloc[split_index]["validation_engine_ids"],
                "engine_overlap_count": 0,
                "parameters": history_row["parameters"],
            }
            fold_rows.append(fold_row)
        history_rows.append(history_row)

    history = pd.DataFrame(history_rows)
    fold_results = pd.DataFrame(fold_rows)
    best = history.iloc[best_index]
    return GroupedOptimizationResult(
        model_name=model_name,
        feature_configuration=feature_configuration,
        target_type=target_type,
        best_parameters=best_params,
        best_mean_cv_rmse=float(best["mean_cv_rmse"]),
        best_std_cv_rmse=float(best["std_cv_rmse"]),
        best_mean_cv_mae=float(best["mean_cv_mae"]),
        best_trial_id=str(best["experiment_id"]),
        history=history,
        fold_results=fold_results,
        fold_manifest=fold_manifest,
        elapsed_seconds=float(elapsed),
        warning_messages=tuple(caught),
    )


def unique_group_ids(groups: np.ndarray) -> list[Any]:
    """Return stable scalar group IDs for experiment ledgers."""
    return sorted(np.unique(np.asarray(groups)).tolist())


def _json_default(value: Any) -> Any:
    if isinstance(value, np.generic):
        return value.item()
    return str(value)
