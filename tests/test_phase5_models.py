"""Phase 5 model, leakage, and metric regression tests."""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVR

from vanguard.config import ID_COLUMN, REPORTS_DIR
from vanguard.models.baseline import build_model_pipeline, validate_predictor_columns
from vanguard.models.evaluation import calculate_metrics, per_engine_metrics
from vanguard.models.experiment import (
    ExperimentConfig,
    build_phase5_experiment_matrix,
    engine_metrics_table,
    experiment_results_table,
    run_experiment,
    run_experiments,
)
from vanguard.preprocessing.feature_engineering import engineer_temporal_features
from vanguard.preprocessing.rul import add_capped_rul, add_training_rul
from vanguard.preprocessing.splitting import split_by_engine


def _labeled_partitions(engine_frame: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    split = split_by_engine(engine_frame, validation_fraction=0.4, random_seed=42)
    training = add_capped_rul(add_training_rul(split.train), cap=125)
    validation = add_capped_rul(add_training_rul(split.validation), cap=125)
    return training, validation


def _configuration(
    *,
    experiment_id: str = "phase5_test_ridge",
    model_name: str = "ridge",
    predictors: tuple[str, ...] = ("sensor_2", "sensor_3"),
    missing_strategy: str = "training_median_imputation",
    model_parameters: dict[str, object] | None = None,
) -> ExperimentConfig:
    return ExperimentConfig(
        experiment_id=experiment_id,
        model_name=model_name,
        feature_configuration="test_fixture",
        temporal_feature_group="raw",
        predictor_columns=predictors,
        target_column="RUL",
        missing_value_strategy=missing_strategy,
        model_parameters=dict(model_parameters or {}),
        random_seed=42,
    )


def test_all_required_baseline_models_construct_with_expected_pipelines():
    expected = {
        "linear_regression": LinearRegression,
        "ridge": Ridge,
        "random_forest": RandomForestRegressor,
        "svr": SVR,
    }
    for name, estimator_class in expected.items():
        pipeline = build_model_pipeline(name, ["sensor_2", "op_setting_1"])
        assert isinstance(pipeline, Pipeline)
        assert isinstance(pipeline.named_steps["regressor"], estimator_class)
        numeric = pipeline.named_steps["preprocessor"].transformers[0][1]
        assert isinstance(numeric.named_steps["imputer"], SimpleImputer)
        if name == "random_forest":
            assert "scaler" not in numeric.named_steps
        else:
            assert isinstance(numeric.named_steps["scaler"], StandardScaler)


def test_predictor_validation_rejects_identifiers_and_targets():
    assert validate_predictor_columns(["sensor_2", "op_setting_1"]) == (
        "sensor_2",
        "op_setting_1",
    )
    for invalid in (
        ["unit_number", "sensor_2"],
        ["time_in_cycles"],
        ["RUL"],
        ["RUL_capped"],
        ["sensor_2", "RUL_normalized"],
    ):
        with pytest.raises(ValueError, match="cannot be predictors"):
            validate_predictor_columns(invalid)


def test_experiment_configuration_validation_rejects_unsupported_inputs():
    valid = _configuration()
    valid.validate()
    with pytest.raises(ValueError, match="Target must"):
        _configuration().__class__(
            **{**valid.__dict__, "target_column": "RUL_future"}
        ).validate()
    with pytest.raises(ValueError, match="Unknown missing-value strategy"):
        _configuration().__class__(
            **{**valid.__dict__, "missing_value_strategy": "backfill"}
        ).validate()


def test_phase5_matrix_uses_documented_features_and_excludes_non_predictors(engine_frame):
    training, validation = _labeled_partitions(engine_frame)
    experiments, model_table, feature_inventory = build_phase5_experiment_matrix(
        training,
        validation,
        REPORTS_DIR / "tables" / "phase4_feature_configurations.csv",
    )
    assert len(experiments) == 46
    assert set(model_table["model_name"]) == {
        "linear_regression",
        "ridge",
        "random_forest",
        "svr",
    }
    inventory = feature_inventory.set_index("feature_configuration")["predictor_count"]
    assert inventory["full_sensors_21"] == 24
    assert inventory["constants_removed"] == 18
    assert inventory["eda_priority_six"] == 9
    assert inventory["eda_priority_without_settings"] == 6
    assert inventory["correlated_candidate_eight"] == 11
    assert inventory["temporal_expanded"] == 360
    for experiment in experiments:
        experiment.validate()
        assert not {"unit_number", "time_in_cycles", "RUL", "RUL_capped"}.intersection(
            experiment.predictor_columns
        )


def test_training_fitted_imputer_and_scaler_transform_validation_only(engine_frame):
    training, validation = _labeled_partitions(engine_frame)
    training.loc[training.index[0], "sensor_2"] = np.nan
    validation.loc[:, "sensor_2"] = 100_000.0
    original_validation = validation.copy(deep=True)
    run = run_experiment(training, validation, _configuration())
    assert run.summary["execution_status"] == "completed"
    assert run.summary["training_row_count"] == len(training)
    assert run.summary["validation_row_count"] == len(validation)
    np.testing.assert_allclose(
        run.pipeline.fit_engine_ids_, sorted(training[ID_COLUMN].unique())
    )
    numeric = run.pipeline.named_steps["preprocessor"].named_transformers_["numeric"]
    imputer = numeric.named_steps["imputer"]
    expected_medians = training[["sensor_2", "sensor_3"]].median().to_numpy()
    np.testing.assert_allclose(imputer.statistics_, expected_medians)
    scaler = numeric.named_steps["scaler"]
    imputed_training = imputer.transform(training[["sensor_2", "sensor_3"]])
    np.testing.assert_allclose(scaler.mean_, imputed_training.mean(axis=0))
    transformed_validation = run.pipeline.named_steps["preprocessor"].transform(
        validation[["sensor_2", "sensor_3"]]
    )
    assert np.isfinite(transformed_validation).all()
    pd.testing.assert_frame_equal(validation, original_validation)
    assert len(run.predictions) == len(validation)


def test_random_forest_experiment_is_reproducible(engine_frame):
    training, validation = _labeled_partitions(engine_frame)
    config = _configuration(
        experiment_id="rf_reproducibility",
        model_name="random_forest",
        model_parameters={"n_estimators": 8, "n_jobs": 1, "min_samples_leaf": 1},
    )
    first = run_experiment(training, validation, config)
    second = run_experiment(training, validation, config)
    np.testing.assert_array_equal(
        first.predictions["predicted_rul"], second.predictions["predicted_rul"]
    )
    assert first.summary["rmse"] == second.summary["rmse"]


def test_pooled_and_per_engine_metrics_are_correct():
    metrics = calculate_metrics([1, 2, 3], [1, 2, 5])
    assert metrics["rmse"] == pytest.approx(np.sqrt(4 / 3))
    assert metrics["mae"] == pytest.approx(2 / 3)
    assert metrics["r2"] == pytest.approx(-1.0)
    frame = pd.DataFrame(
        {
            "unit_number": [1, 1, 2, 2],
            "actual_rul": [1, 3, 2, 4],
            "predicted_rul": [2, 3, 0, 6],
        }
    )
    result = per_engine_metrics(frame)
    assert result["unit_number"].tolist() == [1, 2]
    assert result["engine_rmse"].tolist() == pytest.approx([np.sqrt(0.5), 2.0])
    assert result["engine_mae"].tolist() == pytest.approx([0.5, 2.0])


def test_startup_row_exclusion_drops_only_missing_first_cycle_rows(engine_frame):
    training, validation = _labeled_partitions(engine_frame)
    training_features = engineer_temporal_features(
        training, sensors=["sensor_2"], windows=(2,)
    )
    validation_features = engineer_temporal_features(
        validation, sensors=["sensor_2"], windows=(2,)
    )
    predictors = ("sensor_2__diff_1", "sensor_2__rolling_slope__w2")
    config = _configuration(
        experiment_id="startup_row_drop",
        predictors=predictors,
        missing_strategy="startup_row_exclusion",
    )
    run = run_experiment(training_features, validation_features, config)
    assert run.summary["training_rows_removed"] == training_features[ID_COLUMN].nunique()
    assert run.summary["validation_rows_removed"] == validation_features[ID_COLUMN].nunique()
    assert run.row_exclusions["rows_removed"].eq(1).all()
    assert (
        run.row_exclusions["rows_before_strategy"]
        - run.row_exclusions["rows_removed"]
        == run.row_exclusions["rows_after_strategy"]
    ).all()
    assert run.engine_metrics["validation_rows_removed_for_warmup"].eq(1).all()


def test_missing_non_startup_values_are_rejected_for_row_exclusion(engine_frame):
    training, validation = _labeled_partitions(engine_frame)
    training["sensor_2"] = training["sensor_2"].astype(float)
    first_engine = training[ID_COLUMN].iloc[0]
    non_startup_index = training.index[
        (training[ID_COLUMN] == first_engine)
        & (training["time_in_cycles"] > training.loc[training[ID_COLUMN] == first_engine, "time_in_cycles"].min())
    ][0]
    training.loc[non_startup_index, "sensor_2"] = np.nan
    config = _configuration(missing_strategy="startup_row_exclusion")
    with pytest.raises(ValueError, match="non-startup"):
        run_experiment(training, validation, config)


def test_experiment_tables_are_generated_from_measured_runs(engine_frame):
    training, validation = _labeled_partitions(engine_frame)
    run = run_experiment(training, validation, _configuration())
    results = experiment_results_table([run])
    engines = engine_metrics_table([run])
    assert len(results) == 1
    assert results.loc[0, "execution_status"] == "completed"
    assert results.loc[0, "predictor_count"] == 2
    assert results.loc[0, "validation_engine_count"] == validation[ID_COLUMN].nunique()
    assert results.loc[0, "rmse"] == pytest.approx(run.summary["rmse"])
    assert len(engines) == validation[ID_COLUMN].nunique()
    assert set(engines["experiment_id"]) == {run.summary["experiment_id"]}


def test_experiment_runner_supplies_engineered_temporal_features(engine_frame):
    training, validation = _labeled_partitions(engine_frame)
    config = ExperimentConfig(
        experiment_id="temporal_runner_wiring",
        model_name="ridge",
        feature_configuration="temporal_rolling_means",
        temporal_feature_group="temporal_rolling_means",
        predictor_columns=("sensor_2", "sensor_2__rolling_mean__w5"),
        target_column="RUL",
        random_seed=42,
    )
    runs = run_experiments(training, validation, [config])
    assert len(runs) == 1
    assert runs[0].summary["execution_status"] == "completed"
    assert len(runs[0].predictions) == len(validation)


def test_train_validation_engine_separation_and_target_alignment(engine_frame):
    training, validation = _labeled_partitions(engine_frame)
    overlap_engine = training[ID_COLUMN].iloc[0]
    overlapping_validation = pd.concat(
        [validation, training.loc[training[ID_COLUMN].eq(overlap_engine)]],
        ignore_index=True,
    )
    with pytest.raises(ValueError, match="overlap"):
        run_experiment(training, overlapping_validation, _configuration())

    temporal = engineer_temporal_features(training, sensors=["sensor_2"], windows=(2,))
    ordered = training.sort_values(["unit_number", "time_in_cycles"]).reset_index(drop=True)
    pd.testing.assert_frame_equal(
        temporal[["unit_number", "time_in_cycles", "RUL", "RUL_capped"]],
        ordered[["unit_number", "time_in_cycles", "RUL", "RUL_capped"]],
    )


def test_temporal_features_do_not_use_future_measurements(engine_frame):
    training, _ = _labeled_partitions(engine_frame)
    original = engineer_temporal_features(training, sensors=["sensor_2"], windows=(2, 3))
    changed = training.copy()
    engine_id = int(changed[ID_COLUMN].iloc[0])
    changed.loc[
        (changed[ID_COLUMN] == engine_id) & (changed["time_in_cycles"] > 2),
        "sensor_2",
    ] = -50_000.0
    modified = engineer_temporal_features(changed, sensors=["sensor_2"], windows=(2, 3))
    columns = ["sensor_2", *[name for name in original if name.startswith("sensor_2__")]]
    original_prefix = original.loc[
        (original[ID_COLUMN] == engine_id) & (original["time_in_cycles"] <= 2), columns
    ].reset_index(drop=True)
    modified_prefix = modified.loc[
        (modified[ID_COLUMN] == engine_id) & (modified["time_in_cycles"] <= 2), columns
    ].reset_index(drop=True)
    pd.testing.assert_frame_equal(original_prefix, modified_prefix)
