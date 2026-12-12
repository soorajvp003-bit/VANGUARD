"""Controlled Phase 5 experiment construction and execution."""

from __future__ import annotations

import json
import time
import warnings
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.exceptions import ConvergenceWarning
from sklearn.pipeline import Pipeline

from vanguard.config import CYCLE_COLUMN, ID_COLUMN, RUL_COLUMN, RUL_CAP_DEFAULT
from vanguard.models.baseline import (
    MODEL_DISPLAY_NAMES,
    build_model_pipeline,
    model_configuration_rows,
    scaling_strategy,
    validate_predictor_columns,
)
from vanguard.models.evaluation import (
    calculate_metrics,
    per_engine_metrics,
    summarize_engine_metrics,
)
from vanguard.preprocessing.feature_engineering import (
    DEFAULT_TEMPORAL_WINDOWS,
    FeatureConfiguration,
    engineer_temporal_features,
    select_feature_configuration,
    temporal_feature_names,
)

TARGET_COLUMNS = (RUL_COLUMN, "RUL_capped")
MISSING_STRATEGIES = ("training_median_imputation", "startup_row_exclusion")
_RESULT_COLUMNS = [
    "experiment_id",
    "model_name",
    "feature_configuration",
    "temporal_feature_group",
    "predictor_columns",
    "predictor_count",
    "target_type",
    "missing_value_strategy",
    "scaling_strategy",
    "model_parameters",
    "training_row_count",
    "validation_row_count",
    "training_rows_before_strategy",
    "validation_rows_before_strategy",
    "training_rows_removed",
    "validation_rows_removed",
    "training_engine_count",
    "validation_engine_count",
    "rmse",
    "mae",
    "r2",
    "mean_engine_rmse",
    "median_engine_rmse",
    "mean_engine_mae",
    "median_engine_mae",
    "training_duration_seconds",
    "inference_duration_seconds",
    "random_seed",
    "execution_status",
    "execution_message",
]
_ENGINE_COLUMNS = [
    "experiment_id",
    "model_name",
    "feature_configuration",
    "target_type",
    "missing_value_strategy",
    "unit_number",
    "validation_row_count",
    "validation_rows_removed_for_warmup",
    "engine_rmse",
    "engine_mae",
]
_PREDICTION_COLUMNS = [
    "experiment_id",
    "model_name",
    "feature_configuration",
    "target_type",
    "unit_number",
    "time_in_cycles",
    "actual_rul",
    "predicted_rul",
    "residual",
]
_EXCLUSION_COLUMNS = [
    "experiment_id",
    "partition",
    "unit_number",
    "rows_before_strategy",
    "rows_removed",
    "rows_after_strategy",
]


@dataclass(frozen=True)
class ExperimentConfig:
    """One reproducible model/feature/target comparison."""

    experiment_id: str
    model_name: str
    feature_configuration: str
    temporal_feature_group: str
    predictor_columns: tuple[str, ...]
    target_column: str
    missing_value_strategy: str = "training_median_imputation"
    model_parameters: dict[str, Any] = field(default_factory=dict)
    random_seed: int = 42

    def validate(self) -> None:
        if not self.experiment_id.strip():
            raise ValueError("Experiment ID must not be empty")
        if self.model_name not in MODEL_DISPLAY_NAMES:
            raise ValueError(f"Unsupported model name: {self.model_name}")
        if not self.feature_configuration.strip() or not self.temporal_feature_group.strip():
            raise ValueError("Feature configuration and temporal group must be named")
        validate_predictor_columns(self.predictor_columns)
        if self.target_column not in TARGET_COLUMNS:
            raise ValueError(f"Target must be one of {TARGET_COLUMNS}")
        if self.missing_value_strategy not in MISSING_STRATEGIES:
            raise ValueError(f"Unknown missing-value strategy: {self.missing_value_strategy}")
        if self.random_seed < 0:
            raise ValueError("Random seed must be non-negative")


@dataclass
class ExperimentRun:
    """Measured outputs from one experiment, including fitted provenance."""

    summary: dict[str, Any]
    engine_metrics: pd.DataFrame = field(default_factory=pd.DataFrame)
    predictions: pd.DataFrame = field(default_factory=pd.DataFrame)
    row_exclusions: pd.DataFrame = field(default_factory=pd.DataFrame)
    pipeline: Pipeline | None = None


def load_phase4_feature_configurations(
    table_path: str | Path,
) -> tuple[dict[str, FeatureConfiguration], pd.DataFrame]:
    """Load the approved Phase 4 configurations without consulting validation targets."""
    table = pd.read_csv(table_path)
    required = {
        "configuration",
        "sensor_columns",
        "operating_setting_count",
        "selection_basis",
    }
    missing = sorted(required.difference(table.columns))
    if missing:
        raise ValueError(f"Phase 4 feature table is missing columns: {missing}")
    configurations: dict[str, FeatureConfiguration] = {}
    for row in table.to_dict(orient="records"):
        name = str(row["configuration"])
        sensors = tuple(str(row["sensor_columns"]).split(","))
        setting_count = int(row["operating_setting_count"])
        if setting_count not in (0, 3):
            raise ValueError(f"Unsupported operating-setting count for {name}: {setting_count}")
        if name in configurations:
            raise ValueError(f"Duplicate Phase 4 configuration: {name}")
        configurations[name] = FeatureConfiguration(
            name=name,
            sensors=sensors,
            selection_basis=str(row["selection_basis"]),
            include_operating_settings=setting_count == 3,
        )
    required_names = {
        "full_sensors_21",
        "full_sensors_without_settings",
        "constants_removed",
        "eda_priority_six",
        "eda_priority_without_settings",
        "correlated_candidate_eight",
    }
    absent = sorted(required_names.difference(configurations))
    if absent:
        raise ValueError(f"Required Phase 4 configurations are absent: {absent}")
    return configurations, table


def build_phase5_experiment_matrix(
    training: pd.DataFrame,
    validation: pd.DataFrame,
    phase4_configuration_path: str | Path,
    *,
    random_seed: int = 42,
    temporal_feature_frames: tuple[pd.DataFrame, pd.DataFrame] | None = None,
) -> tuple[list[ExperimentConfig], pd.DataFrame, pd.DataFrame]:
    """Build the staged, bounded Phase 5 matrix from documented Phase 4 inputs."""
    _validate_partition_frames(training, validation)
    configurations, source_table = load_phase4_feature_configurations(phase4_configuration_path)
    feature_frames: dict[str, tuple[pd.DataFrame, pd.DataFrame, tuple[str, ...], str]] = {}
    feature_inventory: list[dict[str, Any]] = []

    raw_configuration_names = [
        "full_sensors_21",
        "full_sensors_without_settings",
        "constants_removed",
        "eda_priority_six",
        "eda_priority_without_settings",
        "correlated_candidate_eight",
    ]
    for configuration_name in raw_configuration_names:
        configuration = configurations[configuration_name]
        train_frame = select_feature_configuration(training, configuration)
        validation_frame = select_feature_configuration(validation, configuration)
        predictor_columns = tuple(
            column
            for column in train_frame.columns
            if column not in {ID_COLUMN, CYCLE_COLUMN, *TARGET_COLUMNS}
        )
        feature_frames[configuration_name] = (
            train_frame,
            validation_frame,
            predictor_columns,
            "raw",
        )
        feature_inventory.append(
            _feature_inventory_row(configuration_name, "raw", predictor_columns)
        )

    full_configuration = configurations["full_sensors_21"]
    if temporal_feature_frames is None:
        training_temporal = engineer_temporal_features(
            training,
            sensors=full_configuration.sensors,
            windows=DEFAULT_TEMPORAL_WINDOWS,
            include_operating_settings=True,
        )
        validation_temporal = engineer_temporal_features(
            validation,
            sensors=full_configuration.sensors,
            windows=DEFAULT_TEMPORAL_WINDOWS,
            include_operating_settings=True,
        )
    else:
        training_temporal, validation_temporal = temporal_feature_frames
        _validate_temporal_frame_alignment(training, training_temporal, "training")
        _validate_temporal_frame_alignment(validation, validation_temporal, "validation")
    full_temporal_columns = tuple(
        temporal_feature_names(
            full_configuration.sensors,
            DEFAULT_TEMPORAL_WINDOWS,
            include_operating_settings=True,
        )
    )
    mean_columns = tuple(
        column for column in full_temporal_columns if "__rolling_mean__" in column
    )
    slope_columns = tuple(
        column for column in full_temporal_columns if "__rolling_slope__" in column
    )
    raw_columns = tuple(
        ["op_setting_1", "op_setting_2", "op_setting_3", *full_configuration.sensors]
    )
    temporal_groups = {
        "temporal_rolling_means": (*raw_columns, *mean_columns),
        "temporal_means_and_slopes": (*raw_columns, *mean_columns, *slope_columns),
        "temporal_expanded": full_temporal_columns,
    }
    for group_name, columns in temporal_groups.items():
        selected_columns = tuple(columns)
        frame_columns = [
            ID_COLUMN,
            CYCLE_COLUMN,
            *TARGET_COLUMNS,
            *selected_columns,
        ]
        feature_frames[group_name] = (
            training_temporal.loc[:, frame_columns].copy(),
            validation_temporal.loc[:, frame_columns].copy(),
            selected_columns,
            group_name,
        )
        feature_inventory.append(_feature_inventory_row(group_name, group_name, selected_columns))

    experiments: list[ExperimentConfig] = []

    def add_experiment(
        *,
        matrix_name: str,
        model_name: str,
        target_column: str,
        feature_key: str,
        missing_strategy: str = "training_median_imputation",
        model_parameters: dict[str, Any] | None = None,
    ) -> None:
        _, _, predictors, temporal_group = feature_frames[feature_key]
        experiments.append(
            ExperimentConfig(
                experiment_id=(
                    f"{matrix_name}__{feature_key}__{model_name}__{target_column.lower()}__"
                    f"{missing_strategy}"
                ),
                model_name=model_name,
                feature_configuration=feature_key,
                temporal_feature_group=temporal_group,
                predictor_columns=predictors,
                target_column=target_column,
                missing_value_strategy=missing_strategy,
                model_parameters=dict(model_parameters or {}),
                random_seed=random_seed,
            )
        )

    # A: all four model families on the full raw reference, both target types.
    for model_name in MODEL_DISPLAY_NAMES:
        for target in TARGET_COLUMNS:
            add_experiment(
                matrix_name="raw_baseline",
                model_name=model_name,
                target_column=target,
                feature_key="full_sensors_21",
            )

    # B/C/D/F/G: paired target comparisons on fixed, Phase 4 feature ablations.
    raw_ablation_names = [
        "full_sensors_without_settings",
        "constants_removed",
        "eda_priority_six",
        "eda_priority_without_settings",
        "correlated_candidate_eight",
    ]
    for feature_key in raw_ablation_names:
        for model_name in ("ridge", "random_forest"):
            for target in TARGET_COLUMNS:
                add_experiment(
                    matrix_name="raw_ablation",
                    model_name=model_name,
                    target_column=target,
                    feature_key=feature_key,
                )

    # E/G: progressively add documented, trailing-only temporal feature groups.
    temporal_feature_keys = [
        "temporal_rolling_means",
        "temporal_means_and_slopes",
        "temporal_expanded",
    ]
    for feature_key in temporal_feature_keys:
        for model_name in ("ridge", "random_forest"):
            for target in TARGET_COLUMNS:
                add_experiment(
                    matrix_name="temporal_imputed",
                    model_name=model_name,
                    target_column=target,
                    feature_key=feature_key,
                )

    # G: explicitly pair median imputation with startup-row exclusion for the
    # full Phase 4 expansion; the imputed runs are already in the temporal set.
    for model_name in ("ridge", "random_forest"):
        for target in TARGET_COLUMNS:
            add_experiment(
                matrix_name="temporal_expanded_startup_drop",
                model_name=model_name,
                target_column=target,
                feature_key="temporal_expanded",
                missing_strategy="startup_row_exclusion",
            )

    # A small, predeclared Ridge regularization sensitivity (uncapped target).
    for alpha in (0.1, 10.0):
        add_experiment(
            matrix_name=f"ridge_alpha_{str(alpha).replace('.', '_')}",
            model_name="ridge",
            target_column=RUL_COLUMN,
            feature_key="full_sensors_21",
            model_parameters={"alpha": alpha},
        )

    ids = [experiment.experiment_id for experiment in experiments]
    if len(ids) != len(set(ids)):
        raise RuntimeError("Experiment matrix contains duplicate experiment IDs")
    for experiment in experiments:
        experiment.validate()
    model_table = model_configuration_rows(random_seed)
    inventory_table = pd.DataFrame(feature_inventory)
    return experiments, model_table, inventory_table


def run_experiment(
    training: pd.DataFrame,
    validation: pd.DataFrame,
    configuration: ExperimentConfig,
    *,
    feature_frames: tuple[pd.DataFrame, pd.DataFrame] | None = None,
) -> ExperimentRun:
    """Fit on training rows, transform/predict validation, and record metrics."""
    configuration.validate()
    _validate_partition_frames(training, validation)
    _validate_target_alignment(training)
    _validate_target_alignment(validation)
    if feature_frames is None:
        training_features, validation_features = training, validation
    else:
        training_features, validation_features = feature_frames
        _validate_temporal_frame_alignment(training, training_features, "training")
        _validate_temporal_frame_alignment(validation, validation_features, "validation")
    _validate_partition_frames(training_features, validation_features)
    for partition_name, frame in (("training", training), ("validation", validation)):
        feature_frame = training_features if partition_name == "training" else validation_features
        missing = [column for column in configuration.predictor_columns if column not in feature_frame]
        if missing:
            raise ValueError(f"{partition_name} frame is missing predictors: {missing}")
        if configuration.target_column not in feature_frame:
            raise ValueError(f"{partition_name} frame is missing {configuration.target_column}")

    original_train_count = len(training_features)
    original_validation_count = len(validation_features)
    train_work, train_removed = _apply_missing_strategy(
        training_features, configuration.predictor_columns, configuration.missing_value_strategy
    )
    validation_work, validation_removed = _apply_missing_strategy(
        validation_features, configuration.predictor_columns, configuration.missing_value_strategy
    )
    train_x = train_work.loc[:, configuration.predictor_columns]
    validation_x = validation_work.loc[:, configuration.predictor_columns]
    train_y = train_work[configuration.target_column].to_numpy(dtype=float)
    validation_y = validation_work[configuration.target_column].to_numpy(dtype=float)
    if not np.isfinite(train_y).all() or not np.isfinite(validation_y).all():
        raise ValueError("Target values must be finite")

    pipeline = build_model_pipeline(
        configuration.model_name,
        configuration.predictor_columns,
        model_parameters=configuration.model_parameters,
        random_seed=configuration.random_seed,
    )
    warning_messages: list[str] = []
    fit_start = time.perf_counter()
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter("always")
        pipeline.fit(train_x, train_y)
    training_seconds = time.perf_counter() - fit_start
    warning_messages = [
        str(item.message)
        for item in captured
        if issubclass(item.category, Warning)
    ]
    pipeline.fit_row_count_ = len(train_work)
    pipeline.fit_engine_ids_ = sorted(int(value) for value in train_work[ID_COLUMN].unique())
    pipeline.fit_feature_columns_ = list(configuration.predictor_columns)

    inference_start = time.perf_counter()
    predicted = np.asarray(pipeline.predict(validation_x), dtype=float).reshape(-1)
    inference_seconds = time.perf_counter() - inference_start
    pooled_metrics = calculate_metrics(validation_y, predicted)
    prediction_frame = pd.DataFrame(
        {
            "experiment_id": configuration.experiment_id,
            "model_name": configuration.model_name,
            "feature_configuration": configuration.feature_configuration,
            "target_type": configuration.target_column,
            ID_COLUMN: validation_work[ID_COLUMN].to_numpy(dtype=int),
            CYCLE_COLUMN: validation_work[CYCLE_COLUMN].to_numpy(dtype=int),
            "actual_rul": validation_y,
            "predicted_rul": predicted,
            "residual": predicted - validation_y,
        }
    )
    engine_frame = per_engine_metrics(prediction_frame)
    engine_frame["experiment_id"] = configuration.experiment_id
    engine_frame["model_name"] = configuration.model_name
    engine_frame["feature_configuration"] = configuration.feature_configuration
    engine_frame["target_type"] = configuration.target_column
    engine_frame["missing_value_strategy"] = configuration.missing_value_strategy
    engine_frame["validation_rows_removed_for_warmup"] = engine_frame[ID_COLUMN].map(
        validation_removed
    ).fillna(0).astype(int)
    engine_frame = engine_frame.loc[:, _ENGINE_COLUMNS]
    engine_summary = summarize_engine_metrics(engine_frame)

    exclusion_frame = _exclusion_frame(
        configuration.experiment_id,
        training,
        validation,
        train_removed,
        validation_removed,
    )
    status = "completed_with_warning" if warning_messages else "completed"
    message = " | ".join(warning_messages)
    summary = {
        "experiment_id": configuration.experiment_id,
        "model_name": configuration.model_name,
        "feature_configuration": configuration.feature_configuration,
        "temporal_feature_group": configuration.temporal_feature_group,
        "predictor_columns": json.dumps(list(configuration.predictor_columns)),
        "predictor_count": len(configuration.predictor_columns),
        "target_type": configuration.target_column,
        "missing_value_strategy": configuration.missing_value_strategy,
        "scaling_strategy": scaling_strategy(configuration.model_name),
        "model_parameters": _serialize_model_parameters(
            pipeline.named_steps["regressor"].get_params(deep=False)
        ),
        "training_row_count": len(train_work),
        "validation_row_count": len(validation_work),
        "training_rows_before_strategy": original_train_count,
        "validation_rows_before_strategy": original_validation_count,
        "training_rows_removed": sum(train_removed.values()),
        "validation_rows_removed": sum(validation_removed.values()),
        "training_engine_count": train_work[ID_COLUMN].nunique(),
        "validation_engine_count": validation_work[ID_COLUMN].nunique(),
        **pooled_metrics,
        **engine_summary,
        "training_duration_seconds": training_seconds,
        "inference_duration_seconds": inference_seconds,
        "random_seed": configuration.random_seed,
        "execution_status": status,
        "execution_message": message,
    }
    return ExperimentRun(
        summary=summary,
        engine_metrics=engine_frame,
        predictions=prediction_frame,
        row_exclusions=exclusion_frame,
        pipeline=pipeline,
    )


def run_experiments(
    training: pd.DataFrame,
    validation: pd.DataFrame,
    configurations: list[ExperimentConfig],
    *,
    progress_callback: Any | None = None,
    temporal_feature_frames: tuple[pd.DataFrame, pd.DataFrame] | None = None,
) -> list[ExperimentRun]:
    """Run every declared experiment and retain explicit failures in the ledger."""
    needs_temporal = any(config.temporal_feature_group != "raw" for config in configurations)
    if needs_temporal and temporal_feature_frames is None:
        temporal_feature_frames = (
            engineer_temporal_features(training),
            engineer_temporal_features(validation),
        )
    runs: list[ExperimentRun] = []
    for index, configuration in enumerate(configurations, start=1):
        if progress_callback is not None:
            progress_callback(index, len(configurations), configuration)
        try:
            selected_frames = (
                temporal_feature_frames
                if configuration.temporal_feature_group != "raw"
                else None
            )
            runs.append(
                run_experiment(
                    training,
                    validation,
                    configuration,
                    feature_frames=selected_frames,
                )
            )
        except Exception as error:
            runs.append(
                ExperimentRun(
                    summary=_failed_result_row(
                        configuration,
                        training,
                        validation,
                        error,
                    )
                )
            )
    return runs


def experiment_results_table(runs: list[ExperimentRun]) -> pd.DataFrame:
    """Build the experiment-level CSV table from measured run records."""
    rows = [run.summary for run in runs]
    table = pd.DataFrame(rows)
    for column in _RESULT_COLUMNS:
        if column not in table:
            table[column] = np.nan
    return table.loc[:, _RESULT_COLUMNS]


def engine_metrics_table(runs: list[ExperimentRun]) -> pd.DataFrame:
    """Build the validation engine-level CSV table from measured predictions."""
    frames = [run.engine_metrics for run in runs if not run.engine_metrics.empty]
    if not frames:
        return pd.DataFrame(columns=_ENGINE_COLUMNS)
    return pd.concat(frames, ignore_index=True).loc[:, _ENGINE_COLUMNS]


def prediction_table(runs: list[ExperimentRun]) -> pd.DataFrame:
    """Build row-level predictions used by the saved Phase 5 plots."""
    frames = [run.predictions for run in runs if not run.predictions.empty]
    if not frames:
        return pd.DataFrame(columns=_PREDICTION_COLUMNS)
    return pd.concat(frames, ignore_index=True).loc[:, _PREDICTION_COLUMNS]


def row_exclusion_table(runs: list[ExperimentRun]) -> pd.DataFrame:
    """List startup rows removed per engine and partition for warm-up runs."""
    frames = [run.row_exclusions for run in runs if not run.row_exclusions.empty]
    if not frames:
        return pd.DataFrame(columns=_EXCLUSION_COLUMNS)
    return pd.concat(frames, ignore_index=True).loc[:, _EXCLUSION_COLUMNS]


def _apply_missing_strategy(
    frame: pd.DataFrame,
    predictor_columns: tuple[str, ...],
    strategy: str,
) -> tuple[pd.DataFrame, dict[int, int]]:
    missing_rows = frame.loc[:, predictor_columns].isna().any(axis=1)
    if strategy == "training_median_imputation" or not missing_rows.any():
        return frame.copy(), {int(engine): 0 for engine in frame[ID_COLUMN].unique()}
    first_cycles = frame.groupby(ID_COLUMN, sort=False)[CYCLE_COLUMN].transform("min")
    non_startup = missing_rows & frame[CYCLE_COLUMN].ne(first_cycles)
    if non_startup.any():
        offenders = frame.loc[non_startup, [ID_COLUMN, CYCLE_COLUMN]].head().to_dict("records")
        raise ValueError(f"Startup-row exclusion found missing non-startup rows: {offenders}")
    removed = (
        frame.loc[missing_rows]
        .groupby(ID_COLUMN, sort=True)
        .size()
        .to_dict()
    )
    removed_counts = {
        int(engine): int(removed.get(engine, 0)) for engine in frame[ID_COLUMN].unique()
    }
    return frame.loc[~missing_rows].copy(), removed_counts


def _exclusion_frame(
    experiment_id: str,
    training: pd.DataFrame,
    validation: pd.DataFrame,
    training_removed: dict[int, int],
    validation_removed: dict[int, int],
) -> pd.DataFrame:
    if not any(training_removed.values()) and not any(validation_removed.values()):
        return pd.DataFrame(columns=_EXCLUSION_COLUMNS)
    rows: list[dict[str, Any]] = []
    for partition, frame, counts in (
        ("training", training, training_removed),
        ("validation", validation, validation_removed),
    ):
        before = frame.groupby(ID_COLUMN, sort=True).size()
        for engine in sorted(counts):
            removed = int(counts[engine])
            rows.append(
                {
                    "experiment_id": experiment_id,
                    "partition": partition,
                    ID_COLUMN: engine,
                    "rows_before_strategy": int(before.loc[engine]),
                    "rows_removed": removed,
                    "rows_after_strategy": int(before.loc[engine]) - removed,
                }
            )
    return pd.DataFrame(rows, columns=_EXCLUSION_COLUMNS)


def _validate_partition_frames(training: pd.DataFrame, validation: pd.DataFrame) -> None:
    required = {ID_COLUMN, CYCLE_COLUMN, *TARGET_COLUMNS}
    for name, frame in (("training", training), ("validation", validation)):
        missing = sorted(required.difference(frame.columns))
        if missing:
            raise ValueError(f"{name} partition is missing required columns: {missing}")
        if frame.empty:
            raise ValueError(f"{name} partition must not be empty")
        if frame[[ID_COLUMN, CYCLE_COLUMN]].duplicated().any():
            raise ValueError(f"{name} partition contains duplicate engine/cycle keys")
    train_engines = set(training[ID_COLUMN].unique())
    validation_engines = set(validation[ID_COLUMN].unique())
    overlap = train_engines.intersection(validation_engines)
    if overlap:
        raise ValueError(f"Train/validation engine overlap detected: {sorted(overlap)}")


def _validate_target_alignment(frame: pd.DataFrame) -> None:
    if RUL_COLUMN in frame and "RUL_capped" in frame:
        expected = frame[RUL_COLUMN].clip(upper=RUL_CAP_DEFAULT).astype(frame["RUL_capped"].dtype)
        if not expected.equals(frame["RUL_capped"]):
            raise ValueError("Capped and uncapped RUL targets are misaligned")


def _validate_temporal_frame_alignment(
    source: pd.DataFrame,
    temporal: pd.DataFrame,
    partition_name: str,
) -> None:
    required = {ID_COLUMN, CYCLE_COLUMN, *TARGET_COLUMNS}
    missing = sorted(required.difference(temporal.columns))
    if missing:
        raise ValueError(f"{partition_name} temporal features are missing columns: {missing}")
    expected = source.sort_values([ID_COLUMN, CYCLE_COLUMN]).reset_index(drop=True)
    actual = temporal.sort_values([ID_COLUMN, CYCLE_COLUMN]).reset_index(drop=True)
    columns = [ID_COLUMN, CYCLE_COLUMN, *TARGET_COLUMNS]
    if len(expected) != len(actual) or not expected[columns].equals(actual[columns]):
        raise ValueError(f"{partition_name} temporal features changed cycle or target alignment")


def _failed_result_row(
    configuration: ExperimentConfig,
    training: pd.DataFrame,
    validation: pd.DataFrame,
    error: Exception,
) -> dict[str, Any]:
    return {
        "experiment_id": configuration.experiment_id,
        "model_name": configuration.model_name,
        "feature_configuration": configuration.feature_configuration,
        "temporal_feature_group": configuration.temporal_feature_group,
        "predictor_columns": json.dumps(list(configuration.predictor_columns)),
        "predictor_count": len(configuration.predictor_columns),
        "target_type": configuration.target_column,
        "missing_value_strategy": configuration.missing_value_strategy,
        "scaling_strategy": scaling_strategy(configuration.model_name),
        "model_parameters": _serialize_model_parameters(configuration.model_parameters),
        "training_row_count": np.nan,
        "validation_row_count": np.nan,
        "training_rows_before_strategy": len(training),
        "validation_rows_before_strategy": len(validation),
        "training_rows_removed": np.nan,
        "validation_rows_removed": np.nan,
        "training_engine_count": training[ID_COLUMN].nunique(),
        "validation_engine_count": validation[ID_COLUMN].nunique(),
        "rmse": np.nan,
        "mae": np.nan,
        "r2": np.nan,
        "mean_engine_rmse": np.nan,
        "median_engine_rmse": np.nan,
        "mean_engine_mae": np.nan,
        "median_engine_mae": np.nan,
        "training_duration_seconds": np.nan,
        "inference_duration_seconds": np.nan,
        "random_seed": configuration.random_seed,
        "execution_status": "failed",
        "execution_message": f"{type(error).__name__}: {error}",
    }


def _feature_inventory_row(
    name: str,
    temporal_group: str,
    predictors: tuple[str, ...],
) -> dict[str, Any]:
    return {
        "feature_configuration": name,
        "temporal_feature_group": temporal_group,
        "predictor_count": len(predictors),
        "predictor_columns": json.dumps(list(predictors)),
    }


def _serialize_model_parameters(parameters: Any) -> str:
    return json.dumps(parameters, sort_keys=True, default=_json_default)


def _json_default(value: Any) -> Any:
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, Path):
        return str(value)
    return repr(value)
