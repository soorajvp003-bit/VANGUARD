"""CPU-first XGBoost and LightGBM estimators for Phase 6."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from importlib.metadata import PackageNotFoundError, version
from typing import Any

from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

from vanguard.models.baseline import validate_predictor_columns

PHASE6_RANDOM_SEED = 42
PHASE6_MODEL_THREADS = 2
PHASE6_MODEL_NAMES = ("xgboost", "lightgbm")


def model_version(model_name: str) -> str:
    """Return the installed distribution version for an advanced model."""
    distributions = {"xgboost": "xgboost", "lightgbm": "lightgbm"}
    if model_name not in distributions:
        raise ValueError(f"Unsupported Phase 6 model: {model_name}")
    try:
        return version(distributions[model_name])
    except PackageNotFoundError as error:
        raise RuntimeError(
            f"{distributions[model_name]} is required for Phase 6; install the project dependency."
        ) from error


def build_advanced_estimator(
    model_name: str,
    *,
    model_parameters: Mapping[str, Any] | None = None,
    random_seed: int = PHASE6_RANDOM_SEED,
    n_jobs: int = PHASE6_MODEL_THREADS,
) -> Any:
    """Construct one deterministic CPU estimator without fitting it."""
    if model_name not in PHASE6_MODEL_NAMES:
        raise ValueError(f"Unsupported Phase 6 model: {model_name}")
    if n_jobs < 1:
        raise ValueError("n_jobs must be a positive integer")
    parameters = dict(model_parameters or {})
    if model_name == "xgboost":
        try:
            from xgboost import XGBRegressor
        except ImportError as error:
            raise RuntimeError("Install the xgboost Phase 6 dependency") from error
        defaults: dict[str, Any] = {
            "objective": "reg:squarederror",
            "eval_metric": "rmse",
            "tree_method": "hist",
            "device": "cpu",
            "n_estimators": 400,
            "max_depth": 5,
            "learning_rate": 0.05,
            "subsample": 0.8,
            "colsample_bytree": 0.8,
            "min_child_weight": 1.0,
            "reg_alpha": 0.0,
            "reg_lambda": 1.0,
            "n_jobs": n_jobs,
            "random_state": random_seed,
            "verbosity": 0,
        }
        defaults.update(parameters)
        defaults["device"] = "cpu"
        defaults["n_jobs"] = n_jobs
        defaults["random_state"] = random_seed
        return XGBRegressor(**defaults)

    try:
        from lightgbm import LGBMRegressor
    except ImportError as error:
        raise RuntimeError("Install the lightgbm Phase 6 dependency") from error
    defaults = {
        "objective": "regression",
        "n_estimators": 400,
        "num_leaves": 31,
        "max_depth": 8,
        "learning_rate": 0.05,
        "subsample": 0.8,
        "subsample_freq": 1,
        "colsample_bytree": 0.8,
        "min_child_samples": 20,
        "reg_alpha": 0.0,
        "reg_lambda": 1.0,
        "device_type": "cpu",
        "n_jobs": n_jobs,
        "random_state": random_seed,
        "verbosity": -1,
    }
    defaults.update(parameters)
    defaults["device_type"] = "cpu"
    defaults["subsample_freq"] = max(1, int(defaults.get("subsample_freq", 1)))
    defaults["n_jobs"] = n_jobs
    defaults["random_state"] = random_seed
    return LGBMRegressor(**defaults)


def build_advanced_pipeline(
    model_name: str,
    predictor_columns: Sequence[str],
    *,
    model_parameters: Mapping[str, Any] | None = None,
    random_seed: int = PHASE6_RANDOM_SEED,
    n_jobs: int = PHASE6_MODEL_THREADS,
) -> Pipeline:
    """Build a fold-safe median imputer followed by an unscaled tree model."""
    validate_predictor_columns(predictor_columns)
    estimator = build_advanced_estimator(
        model_name,
        model_parameters=model_parameters,
        random_seed=random_seed,
        n_jobs=n_jobs,
    )
    return Pipeline([
        ("imputer", SimpleImputer(strategy="median", keep_empty_features=True)),
        ("model", estimator),
    ])


def search_parameter_distributions(model_name: str) -> dict[str, Any]:
    """Return the controlled Phase 6 randomized-search space."""
    if model_name not in PHASE6_MODEL_NAMES:
        raise ValueError(f"Unsupported Phase 6 model: {model_name}")
    from scipy.stats import loguniform, randint, uniform

    if model_name == "xgboost":
        return {
            "model__n_estimators": randint(200, 1001),
            "model__max_depth": randint(3, 9),
            "model__learning_rate": loguniform(0.01, 0.15),
            "model__subsample": uniform(0.7, 0.3),
            "model__colsample_bytree": uniform(0.7, 0.3),
            "model__min_child_weight": randint(1, 11),
            "model__reg_alpha": uniform(0.0, 5.0),
            "model__reg_lambda": uniform(1.0, 9.0),
            "model__tree_method": ["hist", "approx"],
        }
    return {
        "model__n_estimators": randint(200, 1001),
        "model__num_leaves": randint(15, 64),
        "model__max_depth": randint(3, 11),
        "model__learning_rate": loguniform(0.01, 0.15),
        "model__subsample": uniform(0.7, 0.3),
        "model__subsample_freq": [1],
        "model__colsample_bytree": uniform(0.7, 0.3),
        "model__min_child_samples": randint(10, 101),
        "model__reg_alpha": uniform(0.0, 5.0),
        "model__reg_lambda": uniform(0.0, 10.0),
    }
