"""Leakage-safe sklearn pipelines for the Phase 5 baseline models."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVR

FORBIDDEN_PREDICTORS = frozenset(
    {"unit_number", "time_in_cycles", "RUL", "RUL_capped"}
)
MODEL_DISPLAY_NAMES = {
    "linear_regression": "Linear Regression",
    "ridge": "Ridge Regression",
    "random_forest": "Random Forest",
    "svr": "Support Vector Regression",
}


def validate_predictor_columns(columns: Sequence[str]) -> tuple[str, ...]:
    """Validate an ordered predictor list and reject identifiers or targets."""
    selected = tuple(columns)
    if not selected:
        raise ValueError("At least one predictor column is required")
    if len(set(selected)) != len(selected):
        raise ValueError("Predictor columns must be unique")
    prohibited = [
        column
        for column in selected
        if column in FORBIDDEN_PREDICTORS
        or column.lower().startswith("rul")
        or column.lower() in {"target", "label", "failure_cycle", "terminal_cycle"}
    ]
    if prohibited:
        raise ValueError(f"Identifiers or target-derived columns cannot be predictors: {prohibited}")
    return selected


def model_defaults(random_seed: int = 42) -> dict[str, dict[str, Any]]:
    """Return the fixed, deliberately small Phase 5 model configurations."""
    return {
        "linear_regression": {},
        "ridge": {"alpha": 1.0},
        "random_forest": {
            "n_estimators": 200,
            "min_samples_leaf": 2,
            "max_features": 1.0,
            "n_jobs": -1,
            "random_state": random_seed,
        },
        "svr": {
            "kernel": "rbf",
            "C": 10.0,
            "epsilon": 0.1,
            "gamma": "scale",
            "tol": 0.01,
            "max_iter": 20_000,
            "cache_size": 512,
        },
    }


def build_estimator(
    model_name: str,
    *,
    model_parameters: Mapping[str, Any] | None = None,
    random_seed: int = 42,
) -> Any:
    """Construct one of the four approved sklearn regressors."""
    defaults = model_defaults(random_seed)
    if model_name not in defaults:
        raise ValueError(f"Unknown baseline model: {model_name}")
    parameters = {**defaults[model_name], **dict(model_parameters or {})}
    if model_name == "linear_regression":
        return LinearRegression(**parameters)
    if model_name == "ridge":
        return Ridge(**parameters)
    if model_name == "random_forest":
        return RandomForestRegressor(**parameters)
    return SVR(**parameters)


def scaling_strategy(model_name: str) -> str:
    """Name the preprocessing scale applied to a model's numeric inputs."""
    if model_name not in MODEL_DISPLAY_NAMES:
        raise ValueError(f"Unknown baseline model: {model_name}")
    return "none" if model_name == "random_forest" else "standard_scaler"


def build_model_pipeline(
    model_name: str,
    predictor_columns: Sequence[str],
    *,
    model_parameters: Mapping[str, Any] | None = None,
    random_seed: int = 42,
) -> Pipeline:
    """Build a training-fitted imputer/scaler and estimator as one pipeline.

    The caller must fit this pipeline on training rows only. The imputer uses
    median values; linear, Ridge, and RBF-SVR inputs are standardized. Random
    Forest inputs are imputed without scaling.
    """
    columns = validate_predictor_columns(predictor_columns)
    numeric_steps: list[tuple[str, Any]] = [
        ("imputer", SimpleImputer(strategy="median", keep_empty_features=True))
    ]
    scale = scaling_strategy(model_name)
    if scale == "standard_scaler":
        numeric_steps.append(("scaler", StandardScaler()))
    numeric_pipeline = Pipeline(numeric_steps)
    preprocessing = ColumnTransformer(
        [("numeric", numeric_pipeline, list(columns))],
        remainder="drop",
        verbose_feature_names_out=False,
    )
    estimator = build_estimator(
        model_name,
        model_parameters=model_parameters,
        random_seed=random_seed,
    )
    return Pipeline([("preprocessor", preprocessing), ("regressor", estimator)])


def model_configuration_rows(random_seed: int = 42) -> pd.DataFrame:
    """Describe model settings used by the baseline suite."""
    defaults = model_defaults(random_seed)
    configurations: list[tuple[str, dict[str, Any], str]] = []
    for name in MODEL_DISPLAY_NAMES:
        configurations.append((name, defaults[name], "primary"))
    for alpha in (0.1, 10.0):
        configurations.append(("ridge", {"alpha": alpha}, "regularization_sensitivity"))
    rows = []
    for model_name, parameters, role in configurations:
        rows.append(
            {
                "model_name": model_name,
                "display_name": MODEL_DISPLAY_NAMES[model_name],
                "configuration_role": role,
                "model_parameters": _json_parameters(parameters),
                "scaling_strategy": scaling_strategy(model_name),
                "random_seed": random_seed,
                "notes": _configuration_notes(model_name, parameters),
            }
        )
    return pd.DataFrame(rows)


def _configuration_notes(model_name: str, parameters: Mapping[str, Any]) -> str:
    if model_name == "linear_regression":
        return "Ordinary least squares; median imputation and StandardScaler fitted on training rows."
    if model_name == "ridge":
        return f"L2 regularization alpha={parameters['alpha']}; median imputation and StandardScaler fitted on training rows."
    if model_name == "random_forest":
        return "200 trees, leaf size 2, all predictors eligible per split; median imputation and no scaling."
    return "RBF kernel; C=10, epsilon=0.1, tolerance=0.01, max_iter=20000, cache_size=512 MB."


def _json_parameters(parameters: Mapping[str, Any]) -> str:
    import json

    return json.dumps(dict(parameters), sort_keys=True, default=str)
