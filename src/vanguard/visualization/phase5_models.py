"""Reproducible Phase 5 baseline comparison figures."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from vanguard.models.baseline import MODEL_DISPLAY_NAMES

_PALETTE = "colorblind"


def save_phase5_visualizations(
    results: pd.DataFrame,
    engine_metrics: pd.DataFrame,
    predictions: pd.DataFrame,
    figure_dir: str | Path,
) -> list[Path]:
    """Create all required Phase 5 plots from generated result tables."""
    destination = Path(figure_dir)
    destination.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", context="notebook", palette=_PALETTE)
    complete = results.loc[results["execution_status"].isin(["completed", "completed_with_warning"])].copy()
    baseline = complete.loc[
        complete["experiment_id"].str.startswith("raw_baseline__")
    ].copy()
    if baseline.empty:
        raise ValueError("No completed raw baseline experiments are available for plotting")

    saved = [
        _plot_metric_comparison(baseline, "rmse", "RMSE", destination / "phase5_model_comparison_rmse.png"),
        _plot_metric_comparison(baseline, "mae", "MAE", destination / "phase5_model_comparison_mae.png"),
        _plot_actual_vs_predicted(predictions, destination / "phase5_actual_vs_predicted.png"),
        _plot_residual_analysis(predictions, destination / "phase5_residual_analysis.png"),
        _plot_engine_performance(engine_metrics, destination / "phase5_engine_performance.png"),
        _plot_feature_comparison(complete, destination / "phase5_feature_configuration_comparison.png"),
        _plot_target_comparison(baseline, destination / "phase5_target_comparison.png"),
        _plot_runtime(complete, destination / "phase5_training_vs_inference_time.png"),
    ]
    return saved


def _plot_metric_comparison(
    baseline: pd.DataFrame,
    metric: str,
    metric_label: str,
    path: Path,
) -> Path:
    fig, ax = plt.subplots(figsize=(9, 5.5), constrained_layout=True)
    sns.barplot(
        data=baseline,
        x="model_name",
        y=metric,
        hue="target_type",
        order=list(MODEL_DISPLAY_NAMES),
        ax=ax,
    )
    ax.set_title(f"Raw baseline model comparison: {metric_label}")
    ax.set_xlabel("Model")
    ax.set_ylabel(f"{metric_label} (cycles)")
    ax.set_xticks(range(len(MODEL_DISPLAY_NAMES)))
    ax.set_xticklabels([MODEL_DISPLAY_NAMES.get(label, label) for label in list(MODEL_DISPLAY_NAMES)], rotation=12)
    ax.legend(title="Target", labels=["Uncapped RUL", "RUL capped at 125"])
    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return path


def _plot_actual_vs_predicted(predictions: pd.DataFrame, path: Path) -> Path:
    baseline = predictions.loc[
        predictions["experiment_id"].str.startswith("raw_baseline__")
        & predictions["target_type"].eq("RUL")
    ]
    models = [name for name in MODEL_DISPLAY_NAMES if name in set(baseline["model_name"])]
    fig, axes = plt.subplots(2, 2, figsize=(11, 10), sharex=True, sharey=True, constrained_layout=True)
    for ax, model_name in zip(axes.flat, models, strict=False):
        group = baseline.loc[baseline["model_name"].eq(model_name)]
        sns.scatterplot(data=group, x="actual_rul", y="predicted_rul", s=11, alpha=0.35, edgecolor=None, ax=ax)
        lower = min(group["actual_rul"].min(), group["predicted_rul"].min())
        upper = max(group["actual_rul"].max(), group["predicted_rul"].max())
        ax.plot([lower, upper], [lower, upper], linestyle="--", color="black", linewidth=1)
        ax.set_title(MODEL_DISPLAY_NAMES[model_name])
        ax.set_xlabel("Actual uncapped RUL (cycles)")
        ax.set_ylabel("Predicted uncapped RUL (cycles)")
    for ax in axes.flat[len(models):]:
        ax.set_visible(False)
    fig.suptitle("Raw baseline predictions on held-out validation engines")
    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return path


def _plot_residual_analysis(predictions: pd.DataFrame, path: Path) -> Path:
    baseline = predictions.loc[
        predictions["experiment_id"].str.startswith("raw_baseline__")
        & predictions["target_type"].eq("RUL")
    ]
    models = [name for name in MODEL_DISPLAY_NAMES if name in set(baseline["model_name"])]
    fig, axes = plt.subplots(2, 2, figsize=(11, 8), sharex=True, sharey=True, constrained_layout=True)
    for ax, model_name in zip(axes.flat, models, strict=False):
        group = baseline.loc[baseline["model_name"].eq(model_name)]
        sns.histplot(data=group, x="residual", bins=45, stat="density", element="step", fill=False, ax=ax)
        ax.axvline(0, color="black", linestyle="--", linewidth=1)
        ax.set_title(MODEL_DISPLAY_NAMES[model_name])
        ax.set_xlabel("Residual (predicted − actual RUL, cycles)")
        ax.set_ylabel("Density")
    for ax in axes.flat[len(models):]:
        ax.set_visible(False)
    fig.suptitle("Raw baseline residual distributions (uncapped target)")
    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return path


def _plot_engine_performance(engine_metrics: pd.DataFrame, path: Path) -> Path:
    selected = engine_metrics.loc[
        engine_metrics["experiment_id"].str.startswith("raw_baseline__")
        & engine_metrics["target_type"].eq("RUL")
    ]
    fig, ax = plt.subplots(figsize=(13, 6), constrained_layout=True)
    sns.lineplot(
        data=selected,
        x="unit_number",
        y="engine_rmse",
        hue="model_name",
        hue_order=list(MODEL_DISPLAY_NAMES),
        marker="o",
        ax=ax,
    )
    ax.set_title("Per-engine validation RMSE by raw baseline model")
    ax.set_xlabel("Validation engine ID")
    ax.set_ylabel("Engine RMSE (cycles)")
    ax.set_xticks(sorted(selected["unit_number"].unique()))
    ax.tick_params(axis="x", rotation=45)
    ax.legend(title="Model", labels=[MODEL_DISPLAY_NAMES[name] for name in MODEL_DISPLAY_NAMES])
    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return path


def _plot_feature_comparison(results: pd.DataFrame, path: Path) -> Path:
    selected = results.loc[
        results["target_type"].eq("RUL")
        & results["model_name"].isin(["ridge", "random_forest"])
        & ~results["experiment_id"].str.startswith("ridge_alpha_")
        & results["missing_value_strategy"].eq("training_median_imputation")
        & results["temporal_feature_group"].isin(
            ["raw", "temporal_rolling_means", "temporal_means_and_slopes", "temporal_expanded"]
        )
    ].copy()
    selected["display_group"] = selected["feature_configuration"].replace(
        {
            "full_sensors_21": "Raw: all sensors/settings",
            "full_sensors_without_settings": "Raw: no settings",
            "constants_removed": "Raw: constants removed",
            "eda_priority_six": "Raw: EDA six + settings",
            "eda_priority_without_settings": "Raw: EDA six, no settings",
            "correlated_candidate_eight": "Raw: correlated eight",
            "temporal_rolling_means": "Raw + rolling means",
            "temporal_means_and_slopes": "Raw + means + slopes",
            "temporal_expanded": "Full temporal expansion",
        }
    )
    order = [
        "Raw: all sensors/settings",
        "Raw: no settings",
        "Raw: constants removed",
        "Raw: EDA six + settings",
        "Raw: EDA six, no settings",
        "Raw: correlated eight",
        "Raw + rolling means",
        "Raw + means + slopes",
        "Full temporal expansion",
    ]
    fig, axes = plt.subplots(2, 1, figsize=(13, 10), sharex=True, constrained_layout=True)
    for ax, model_name in zip(axes, ["ridge", "random_forest"], strict=True):
        group = selected.loc[selected["model_name"].eq(model_name)]
        sns.barplot(data=group, x="display_group", y="rmse", order=order, ax=ax)
        ax.set_title(MODEL_DISPLAY_NAMES[model_name])
        ax.set_ylabel("Validation RMSE (cycles)")
        ax.set_xlabel("")
    axes[-1].set_xticks(range(len(order)))
    axes[-1].set_xticklabels(order, rotation=22, ha="right")
    fig.suptitle("Feature configuration comparison (uncapped RUL)")
    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return path


def _plot_target_comparison(baseline: pd.DataFrame, path: Path) -> Path:
    fig, ax = plt.subplots(figsize=(10, 5.5), constrained_layout=True)
    sns.barplot(data=baseline, x="model_name", y="rmse", hue="target_type", order=list(MODEL_DISPLAY_NAMES), ax=ax)
    ax.set_title("Uncapped versus capped RUL baseline results")
    ax.set_xlabel("Model")
    ax.set_ylabel("Validation RMSE (cycles; target scales differ)")
    ax.set_xticks(range(len(MODEL_DISPLAY_NAMES)))
    ax.set_xticklabels([MODEL_DISPLAY_NAMES[name] for name in MODEL_DISPLAY_NAMES], rotation=12)
    ax.legend(title="Target", labels=["Uncapped RUL", "RUL capped at 125"])
    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return path


def _plot_runtime(results: pd.DataFrame, path: Path) -> Path:
    fig, ax = plt.subplots(figsize=(9, 6), constrained_layout=True)
    sns.scatterplot(
        data=results,
        x="training_duration_seconds",
        y="inference_duration_seconds",
        hue="model_name",
        style="target_type",
        alpha=0.8,
        ax=ax,
    )
    ax.set_title("Training and validation inference time by experiment")
    ax.set_xlabel("Training duration (seconds)")
    ax.set_ylabel("Validation inference duration (seconds)")
    ax.legend(title="Model / target", bbox_to_anchor=(1.02, 1), loc="upper left")
    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return path
