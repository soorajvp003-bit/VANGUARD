"""Phase 7: Independent Test Evaluation, Generalization Analysis, and Explainability.

This module executes the unsealed independent evaluation of the champion Phase 6 model
(XGBoost with F2 temporal features) on the official NASA C-MAPSS FD001 test trajectories
and ground-truth terminal RUL references.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping, Sequence

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap
from sklearn.inspection import permutation_importance
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
import xgboost as xgb

from vanguard.config import (
    CYCLE_COLUMN,
    ID_COLUMN,
    OPERATING_SETTING_COLUMNS,
    PROJECT_ROOT,
    RAW_CMAPSS_DIR,
    REPORTS_DIR,
    RUL_COLUMN,
    SENSOR_COLUMNS,
)
from vanguard.data.loader import load_cmapss_file, load_rul_reference
from vanguard.data.validation import validate_engine_frame, validate_rul_reference
from vanguard.models.phase6_advanced import (
    PHASE6_MODEL_THREADS,
    PHASE6_RANDOM_SEED,
    build_advanced_pipeline,
    validate_predictor_columns,
)
from vanguard.preprocessing.feature_engineering import (
    DEFAULT_TEMPORAL_WINDOWS,
    engineer_temporal_features,
)
from vanguard.preprocessing.rul import add_training_rul

PHASE7_RESULTS_DIR = PROJECT_ROOT / "results" / "phase7"
PHASE7_MODELS_DIR = PROJECT_ROOT / "models" / "phase7"
PHASE7_PLOTS_DIR = PHASE7_RESULTS_DIR / "plots"
PHASE7_REPORTS_DIR = REPORTS_DIR / "phase7"


def compute_nasa_score(
    y_true: Sequence[float] | np.ndarray | pd.Series,
    y_pred: Sequence[float] | np.ndarray | pd.Series,
) -> float:
    """Calculate the standard NASA C-MAPSS asymmetric scoring function.

    Formula:
        d = y_pred - y_true
        s_i = exp(d / 10) - 1   for d >= 0 (late prediction / overestimation)
        s_i = exp(-d / 13) - 1  for d < 0  (early prediction / underestimation)
        total_score = sum(s_i)
    """
    y_t = np.asarray(y_true, dtype=float).ravel()
    y_p = np.asarray(y_pred, dtype=float).ravel()
    if len(y_t) != len(y_p):
        raise ValueError(f"Lengths do not match: {len(y_t)} vs {len(y_p)}")
    d = y_p - y_t
    penalties = np.where(d < 0, np.exp(-d / 13.0) - 1.0, np.exp(d / 10.0) - 1.0)
    return float(np.sum(penalties))


def compute_evaluation_metrics(
    y_true: Sequence[float] | np.ndarray | pd.Series,
    y_pred: Sequence[float] | np.ndarray | pd.Series,
) -> dict[str, float]:
    """Compute primary and secondary evaluation metrics on test RUL."""
    y_t = np.asarray(y_true, dtype=float).ravel()
    y_p = np.asarray(y_pred, dtype=float).ravel()
    errors = y_p - y_t
    abs_errors = np.abs(errors)

    rmse = float(np.sqrt(mean_squared_error(y_t, y_p)))
    mae = float(mean_absolute_error(y_t, y_p))
    r2 = float(r2_score(y_t, y_p))
    nasa = compute_nasa_score(y_t, y_p)

    return {
        "rmse": rmse,
        "mae": mae,
        "r2": r2,
        "nasa_score": nasa,
        "median_absolute_error": float(np.median(abs_errors)),
        "max_absolute_error": float(np.max(abs_errors)),
        "min_absolute_error": float(np.min(abs_errors)),
        "error_std": float(np.std(errors, ddof=1)),
        "pct_within_10": float(np.mean(abs_errors <= 10.0) * 100.0),
        "pct_within_20": float(np.mean(abs_errors <= 20.0) * 100.0),
        "pct_within_30": float(np.mean(abs_errors <= 30.0) * 100.0),
        "mean_error": float(np.mean(errors)),
    }


def load_and_verify_test_dataset(
    test_path: Path | str = RAW_CMAPSS_DIR / "test_FD001.txt",
    rul_path: Path | str = RAW_CMAPSS_DIR / "RUL_FD001.txt",
) -> tuple[pd.DataFrame, pd.Series]:
    """Load and audit the official FD001 test trajectories and ground-truth RUL."""
    test_df = load_cmapss_file(Path(test_path))
    validate_engine_frame(test_df)
    rul_ref = load_rul_reference(Path(rul_path))
    validate_rul_reference(rul_ref, expected_engines=100)

    if test_df[ID_COLUMN].nunique() != 100:
        raise ValueError(f"Expected 100 test engines, found {test_df[ID_COLUMN].nunique()}")
    if len(test_df) != 13096:
        raise ValueError(f"Expected 13,096 test rows, found {len(test_df)}")
    if len(rul_ref) != 100:
        raise ValueError(f"Expected 100 ground truth RUL values, found {len(rul_ref)}")

    return test_df, rul_ref


def build_f2_predictor_list() -> list[str]:
    """Reconstruct the exact 150 F2 predictor columns from Phase 6."""
    predictors = list(OPERATING_SETTING_COLUMNS)
    for sensor in SENSOR_COLUMNS:
        predictors.append(sensor)
        predictors.extend(f"{sensor}__rolling_mean__w{w}" for w in DEFAULT_TEMPORAL_WINDOWS)
        predictors.extend(f"{sensor}__rolling_slope__w{w}" for w in DEFAULT_TEMPORAL_WINDOWS)
    if len(predictors) != 150:
        raise ValueError(f"Expected 150 predictors, got {len(predictors)}")
    return predictors


def prepare_full_training_data(
    train_path: Path | str = RAW_CMAPSS_DIR / "train_FD001.txt",
    predictor_columns: Sequence[str] | None = None,
) -> tuple[pd.DataFrame, pd.Series]:
    """Engineer F2 temporal features on the complete 100-engine training dataset."""
    train_raw = load_cmapss_file(Path(train_path))
    validate_engine_frame(train_raw)
    train_labeled = add_training_rul(train_raw)

    preds = list(predictor_columns) if predictor_columns is not None else build_f2_predictor_list()
    validate_predictor_columns(preds)

    temporal_train = engineer_temporal_features(train_labeled)
    x_train = temporal_train.loc[:, preds].copy()
    y_train = temporal_train[RUL_COLUMN].astype(float).copy()
    return x_train, y_train


def prepare_test_terminal_features(
    test_df: pd.DataFrame,
    predictor_columns: Sequence[str] | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Transform test trajectories with F2 features and extract terminal cycle rows."""
    preds = list(predictor_columns) if predictor_columns is not None else build_f2_predictor_list()
    validate_predictor_columns(preds)

    temporal_test = engineer_temporal_features(test_df)
    terminal_mask = (
        temporal_test.groupby(ID_COLUMN)[CYCLE_COLUMN].transform("max") == temporal_test[CYCLE_COLUMN]
    )
    terminal_rows = temporal_test.loc[terminal_mask].sort_values(ID_COLUMN).reset_index(drop=True)

    if len(terminal_rows) != 100:
        raise ValueError(f"Expected 100 terminal rows, got {len(terminal_rows)}")

    x_test_terminal = terminal_rows.loc[:, preds].copy()
    return terminal_rows, x_test_terminal


def load_phase6_best_hyperparameters() -> dict[str, Any]:
    """Load the verified Phase 6 best hyperparameters for XGBoost F2."""
    hparams_path = REPORTS_DIR / "tables" / "phase6_hyperparameters.csv"
    if not hparams_path.exists():
        raise FileNotFoundError(f"Missing {hparams_path}")
    df = pd.read_csv(hparams_path)
    xgb_f2 = df.loc[
        (df["model_name"] == "xgboost") & (df["feature_configuration"] == "F2_temporal_means_slopes")
    ]
    if len(xgb_f2) == 0:
        raise ValueError("Could not find XGBoost F2 record in phase6_hyperparameters.csv")
    params_str = xgb_f2.iloc[0]["model_parameters"]
    return json.loads(params_str)


def train_and_save_final_model(
    x_train: pd.DataFrame,
    y_train: pd.Series,
    predictor_columns: Sequence[str],
    parameters: Mapping[str, Any],
    output_dir: Path = PHASE7_MODELS_DIR,
) -> Pipeline:
    """Train the final XGBoost pipeline on all 100 training engines and save artifacts."""
    output_dir.mkdir(parents=True, exist_ok=True)
    preds = list(predictor_columns)
    validate_predictor_columns(preds)

    pipeline = build_advanced_pipeline(
        "xgboost",
        preds,
        model_parameters=parameters,
        random_seed=PHASE6_RANDOM_SEED,
        n_jobs=PHASE6_MODEL_THREADS,
    )
    pipeline.fit(x_train, y_train)

    # Save pipeline object
    pipeline_path = output_dir / "final_xgboost_pipeline.joblib"
    joblib.dump(pipeline, pipeline_path)

    # Save native XGBoost booster
    xgb_estimator: xgb.XGBRegressor = pipeline.named_steps["model"]
    booster_path = output_dir / "final_xgboost_model.json"
    xgb_estimator.save_model(str(booster_path))

    # Save model configuration metadata
    config_record = {
        "model_name": "xgboost",
        "phase": "Phase 7 Final Full Training",
        "feature_configuration": "F2_temporal_means_slopes",
        "predictor_count": len(preds),
        "random_seed": PHASE6_RANDOM_SEED,
        "training_engines": 100,
        "training_rows": len(x_train),
        "hyperparameters": dict(parameters),
    }
    with open(output_dir / "model_configuration.json", "w", encoding="utf-8") as f:
        json.dump(config_record, f, indent=2)

    # Save feature manifest
    with open(output_dir / "feature_manifest.json", "w", encoding="utf-8") as f:
        json.dump({"predictor_columns": preds, "predictor_count": len(preds)}, f, indent=2)

    return pipeline


def run_test_evaluation(
    pipeline: Pipeline,
    terminal_metadata: pd.DataFrame,
    x_test_terminal: pd.DataFrame,
    rul_reference: pd.Series,
) -> tuple[pd.DataFrame, dict[str, float]]:
    """Generate terminal RUL predictions and evaluate against official test ground truth."""
    predicted_rul = pipeline.predict(x_test_terminal)
    actual_rul = rul_reference.to_numpy(dtype=float)

    unit_numbers = terminal_metadata[ID_COLUMN].to_numpy(dtype=int)
    last_cycles = terminal_metadata[CYCLE_COLUMN].to_numpy(dtype=int)

    error = predicted_rul - actual_rul
    abs_error = np.abs(error)
    sq_error = error**2

    nasa_penalties = np.where(
        error < 0,
        np.exp(-error / 13.0) - 1.0,
        np.exp(error / 10.0) - 1.0,
    )

    pred_df = pd.DataFrame({
        "unit_number": unit_numbers,
        "last_observed_cycle": last_cycles,
        "actual_rul": actual_rul,
        "predicted_rul": np.round(predicted_rul, 3),
        "prediction_error": np.round(error, 3),
        "absolute_error": np.round(abs_error, 3),
        "squared_error": np.round(sq_error, 3),
        "nasa_penalty": np.round(nasa_penalties, 3),
    })

    metrics = compute_evaluation_metrics(actual_rul, predicted_rul)
    return pred_df, metrics


def compute_feature_importance(
    pipeline: Pipeline,
    x_test_terminal: pd.DataFrame,
    y_test: pd.Series,
    predictor_columns: Sequence[str],
) -> pd.DataFrame:
    """Extract native XGBoost feature importances and permutation importance."""
    xgb_model: xgb.XGBRegressor = pipeline.named_steps["model"]
    imputer = pipeline.named_steps["imputer"]
    x_imp = pd.DataFrame(imputer.transform(x_test_terminal), columns=predictor_columns)

    booster = xgb_model.get_booster()
    score_gain = booster.get_score(importance_type="gain")
    score_weight = booster.get_score(importance_type="weight")
    score_cover = booster.get_score(importance_type="cover")

    pred_list = list(predictor_columns)
    gain_by_col: dict[str, float] = {}
    weight_by_col: dict[str, int] = {}
    cover_by_col: dict[str, float] = {}

    for k, v in score_gain.items():
        col_name = pred_list[int(k[1:])] if (k.startswith("f") and k[1:].isdigit()) else k
        gain_by_col[col_name] = float(v)

    for k, v in score_weight.items():
        col_name = pred_list[int(k[1:])] if (k.startswith("f") and k[1:].isdigit()) else k
        weight_by_col[col_name] = int(v)

    for k, v in score_cover.items():
        col_name = pred_list[int(k[1:])] if (k.startswith("f") and k[1:].isdigit()) else k
        cover_by_col[col_name] = float(v)

    # Permutation importance on test terminal observations
    perm = permutation_importance(
        xgb_model,
        x_imp,
        y_test,
        n_repeats=10,
        random_state=PHASE6_RANDOM_SEED,
        scoring="neg_root_mean_squared_error",
    )

    rows = []
    norm_importances = xgb_model.feature_importances_
    for i, col in enumerate(pred_list):
        rows.append({
            "feature": col,
            "gain": gain_by_col.get(col, 0.0),
            "weight": weight_by_col.get(col, 0),
            "cover": cover_by_col.get(col, 0.0),
            "normalized_importance": float(norm_importances[i]) if i < len(norm_importances) else 0.0,
            "permutation_importance_mean": float(perm.importances_mean[i]),
            "permutation_importance_std": float(perm.importances_std[i]),
        })

    df = pd.DataFrame(rows).sort_values("gain", ascending=False).reset_index(drop=True)
    return df


def run_shap_explainability(
    pipeline: Pipeline,
    x_test_terminal: pd.DataFrame,
    pred_df: pd.DataFrame,
    predictor_columns: Sequence[str],
    plots_dir: Path = PHASE7_PLOTS_DIR,
) -> tuple[np.ndarray, shap.Explanation]:
    """Compute SHAP TreeExplainer values and generate global/local explanation plots."""
    xgb_model: xgb.XGBRegressor = pipeline.named_steps["model"]
    imputer = pipeline.named_steps["imputer"]
    x_imp = pd.DataFrame(imputer.transform(x_test_terminal), columns=predictor_columns)

    explainer = shap.TreeExplainer(xgb_model)
    explanation = explainer(x_imp)
    shap_values = explanation.values

    # 1. Global summary beeswarm plot
    fig, ax = plt.subplots(figsize=(10, 8))
    shap.summary_plot(shap_values, x_imp, max_display=20, show=False)
    plt.title("SHAP Global Feature Impact (Top 20 Features — FD001 Test Set)", fontsize=13, pad=15)
    plt.tight_layout()
    plt.savefig(plots_dir / "shap_summary.png", dpi=160, bbox_inches="tight")
    plt.close()

    # 2. Global mean absolute SHAP bar plot
    fig, ax = plt.subplots(figsize=(10, 8))
    shap.plots.bar(explanation, max_display=20, show=False)
    plt.title("SHAP Mean |SHAP Value| (Global Importance — FD001 Test Set)", fontsize=13, pad=15)
    plt.tight_layout()
    plt.savefig(plots_dir / "shap_bar.png", dpi=160, bbox_inches="tight")
    plt.close()

    # 3. SHAP dependence plots for top 3 features
    dep_dir = plots_dir / "shap_dependence"
    dep_dir.mkdir(parents=True, exist_ok=True)
    mean_abs_shap = np.mean(np.abs(shap_values), axis=0)
    top_feature_idx = np.argsort(mean_abs_shap)[::-1][:3]
    for idx in top_feature_idx:
        feat_name = predictor_columns[idx]
        fig, ax = plt.subplots(figsize=(8, 6))
        shap.dependence_plot(feat_name, shap_values, x_imp, show=False, ax=ax)
        plt.title(f"SHAP Dependence: {feat_name}", fontsize=12)
        plt.tight_layout()
        safe_name = feat_name.replace("__", "_")
        plt.savefig(dep_dir / f"shap_dependence_{safe_name}.png", dpi=160, bbox_inches="tight")
        plt.close()

    # 4. Local waterfall plots for representative test engines
    local_dir = plots_dir / "shap_local"
    local_dir.mkdir(parents=True, exist_ok=True)

    # Identify representative cases:
    # - Best: lowest absolute error
    # - Median: median absolute error
    # - Worst: highest absolute error
    # - Max overestimation: largest positive error
    # - Max underestimation: largest negative error (most negative)
    best_row_idx = int(pred_df["absolute_error"].idxmin())
    worst_row_idx = int(pred_df["absolute_error"].idxmax())
    median_val = pred_df["absolute_error"].median()
    median_row_idx = int((pred_df["absolute_error"] - median_val).abs().idxmin())
    max_over_idx = int(pred_df["prediction_error"].idxmax())
    max_under_idx = int(pred_df["prediction_error"].idxmin())

    representatives = [
        ("best_performing", best_row_idx),
        ("median_error", median_row_idx),
        ("worst_performing", worst_row_idx),
        ("max_overestimation", max_over_idx),
        ("max_underestimation", max_under_idx),
    ]

    for label, row_i in representatives:
        unit = int(pred_df.iloc[row_i]["unit_number"])
        act = float(pred_df.iloc[row_i]["actual_rul"])
        pred = float(pred_df.iloc[row_i]["predicted_rul"])
        fig, ax = plt.subplots(figsize=(9, 7))
        shap.plots.waterfall(explanation[row_i], max_display=12, show=False)
        plt.title(f"SHAP Local: Engine {unit} ({label})\nActual RUL: {act}, Pred RUL: {pred}", fontsize=11)
        plt.tight_layout()
        plt.savefig(local_dir / f"shap_waterfall_engine_{unit}_{label}.png", dpi=160, bbox_inches="tight")
        plt.close()

    return shap_values, explanation


def generate_evaluation_plots(
    pred_df: pd.DataFrame,
    importance_df: pd.DataFrame,
    plots_dir: Path = PHASE7_PLOTS_DIR,
) -> list[Path]:
    """Generate all required performance, residual, and feature importance figures."""
    plots_dir.mkdir(parents=True, exist_ok=True)
    generated = []

    actual = pred_df["actual_rul"]
    predicted = pred_df["predicted_rul"]
    residual = actual - predicted  # residual = actual - predicted
    error = predicted - actual     # error = predicted - actual

    # 1. Actual vs Predicted RUL Scatter Plot
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.scatter(actual, predicted, color="#1f77b4", alpha=0.75, edgecolors="k", s=50, label="Test Engines (N=100)")
    max_lim = max(actual.max(), predicted.max()) + 15
    ax.plot([0, max_lim], [0, max_lim], "r--", linewidth=2, label="Ideal Line (y = x)")
    ax.fill_between([0, max_lim], [0, max_lim - 20], [0, max_lim + 20], color="gray", alpha=0.15, label="±20 Cycles Band")
    ax.set_xlim(0, max_lim)
    ax.set_ylim(0, max_lim)
    ax.set_xlabel("Actual RUL (Cycles)", fontsize=12)
    ax.set_ylabel("Predicted RUL (Cycles)", fontsize=12)
    ax.set_title("Phase 7: Actual vs. Predicted RUL on Official FD001 Test Set", fontsize=13)
    ax.legend(loc="upper left")
    ax.grid(True, linestyle="--", alpha=0.5)
    p1 = plots_dir / "actual_vs_predicted_test.png"
    fig.savefig(p1, dpi=160, bbox_inches="tight")
    plt.close()
    generated.append(p1)

    # 2. Residual Distribution Plot & Histogram
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    ax1.hist(residual, bins=20, color="#2ca02c", edgecolor="black", alpha=0.7, density=True)
    # Add simple normal KDE fit line
    mean_res, std_res = residual.mean(), residual.std()
    x_norm = np.linspace(residual.min() - 5, residual.max() + 5, 100)
    y_norm = (1 / (std_res * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x_norm - mean_res) / std_res) ** 2)
    ax1.plot(x_norm, y_norm, "r-", linewidth=2, label=f"Normal Fit (μ={mean_res:.1f}, σ={std_res:.1f})")
    ax1.axvline(0, color="k", linestyle="--", linewidth=1.5)
    ax1.set_xlabel("Residual (Actual - Predicted RUL)", fontsize=11)
    ax1.set_ylabel("Density", fontsize=11)
    ax1.set_title("Residual Distribution (Actual - Predicted)", fontsize=12)
    ax1.legend()
    ax1.grid(True, linestyle="--", alpha=0.5)

    ax2.boxplot(residual, vert=True, patch_artist=True, boxprops=dict(facecolor="#aec7e8"))
    ax2.axhline(0, color="r", linestyle="--")
    ax2.set_ylabel("Residual (Cycles)", fontsize=11)
    ax2.set_title("Residual Box Plot", fontsize=12)
    ax2.grid(True, linestyle="--", alpha=0.5)
    p2 = plots_dir / "residual_distribution.png"
    fig.savefig(p2, dpi=160, bbox_inches="tight")
    plt.close()
    generated.append(p2)

    # 3. Prediction Error vs Actual RUL
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.scatter(actual, error, color="#ff7f0e", alpha=0.75, edgecolors="k", s=45)
    ax.axhline(0, color="k", linestyle="--", linewidth=1.5)
    ax.axhline(20, color="gray", linestyle=":", label="±20 Cycles Tolerance")
    ax.axhline(-20, color="gray", linestyle=":")
    ax.set_xlabel("Actual RUL (Cycles)", fontsize=12)
    ax.set_ylabel("Prediction Error (Predicted - Actual)", fontsize=12)
    ax.set_title("Prediction Error vs. Actual RUL", fontsize=13)
    ax.legend()
    ax.grid(True, linestyle="--", alpha=0.5)
    p3 = plots_dir / "error_vs_actual_rul.png"
    fig.savefig(p3, dpi=160, bbox_inches="tight")
    plt.close()
    generated.append(p3)

    # 4. Error by RUL Range
    bins = [0, 50, 100, 150]
    labels = ["0-50 (Late Life)", "51-100 (Mid Life)", "101-150 (Early Life)"]
    pred_df["rul_range"] = pd.cut(pred_df["actual_rul"], bins=bins, labels=labels)
    range_stats = pred_df.groupby("rul_range", observed=False)["absolute_error"].agg(["mean", "std", "count"])

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(labels, range_stats["mean"], yerr=range_stats["std"], capsize=5, color="#17becf", edgecolor="black", alpha=0.8)
    ax.set_ylabel("Mean Absolute Error (Cycles)", fontsize=11)
    ax.set_title("Mean Absolute Error by RUL Range", fontsize=12)
    ax.grid(True, linestyle="--", alpha=0.5, axis="y")
    p4 = plots_dir / "accuracy_by_rul_range.png"
    fig.savefig(p4, dpi=160, bbox_inches="tight")
    plt.close()
    generated.append(p4)

    # 5. Native Feature Importance (Gain & Weight)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7))
    top20_gain = importance_df.head(20).sort_values("gain", ascending=True)
    ax1.barh(top20_gain["feature"], top20_gain["gain"], color="#3b528b", edgecolor="black")
    ax1.set_xlabel("Gain", fontsize=11)
    ax1.set_title("Top 20 Features by XGBoost Gain", fontsize=12)
    ax1.grid(True, linestyle="--", alpha=0.5, axis="x")

    top20_weight = importance_df.sort_values("weight", ascending=False).head(20).sort_values("weight", ascending=True)
    ax2.barh(top20_weight["feature"], top20_weight["weight"], color="#5ec962", edgecolor="black")
    ax2.set_xlabel("Weight (Frequency)", fontsize=11)
    ax2.set_title("Top 20 Features by XGBoost Split Weight", fontsize=12)
    ax2.grid(True, linestyle="--", alpha=0.5, axis="x")
    plt.tight_layout()
    p5 = plots_dir / "feature_importance_gain_weight.png"
    fig.savefig(p5, dpi=160, bbox_inches="tight")
    plt.close()
    generated.append(p5)

    # 6. Permutation Importance
    fig, ax = plt.subplots(figsize=(10, 7))
    top20_perm = importance_df.sort_values("permutation_importance_mean", ascending=False).head(20).sort_values("permutation_importance_mean", ascending=True)
    ax.barh(top20_perm["feature"], top20_perm["permutation_importance_mean"], xerr=top20_perm["permutation_importance_std"], color="#9467bd", edgecolor="black", capsize=3)
    ax.set_xlabel("Permutation Importance (RMSE degradation)", fontsize=11)
    ax.set_title("Top 20 Features by Permutation Importance", fontsize=12)
    ax.grid(True, linestyle="--", alpha=0.5, axis="x")
    plt.tight_layout()
    p6 = plots_dir / "permutation_importance.png"
    fig.savefig(p6, dpi=160, bbox_inches="tight")
    plt.close()
    generated.append(p6)

    return generated
