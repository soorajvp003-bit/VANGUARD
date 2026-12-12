import numpy as np
import pandas as pd
import pytest

from vanguard.config import ID_COLUMN, CYCLE_COLUMN, BASE_COLUMNS
from vanguard.models.phase6_advanced import (
    build_advanced_estimator,
    build_advanced_pipeline,
    search_parameter_distributions,
)
from vanguard.models.phase6_data import load_phase6_data
from vanguard.models.phase6_experiment import (
    evaluate_startup_exclusion_cv,
    run_final_validation,
    write_experiment_results_table,
)
from vanguard.models.evaluation import calculate_metrics, per_engine_metrics
from vanguard.models.phase6_optimization import (
    grouped_fold_manifest,
    run_grouped_random_search,
)
from vanguard.preprocessing.rul import add_capped_rul, add_training_rul


def _grouped_data(engine_count=10, cycles_per_engine=8):
    rows = []
    for engine in range(1, engine_count + 1):
        for cycle in range(1, cycles_per_engine + 1):
            rows.append({
                ID_COLUMN: engine,
                CYCLE_COLUMN: cycle,
                "sensor_2": float(engine * 0.2 + cycle),
                "sensor_3": float(engine * 0.1 - cycle * 0.3),
                "RUL": float(cycles_per_engine - cycle),
                "RUL_capped": float(min(cycles_per_engine - cycle, 5)),
            })
    return pd.DataFrame(rows)


def _complete_base_frame(frame):
    """Add deterministic values for required FD001 columns absent in toy data."""
    result = frame.copy()
    for column in BASE_COLUMNS:
        if column not in result:
            result[column] = 0.0
    return result


def test_phase6_model_construction_and_lightgbm_bagging_are_active():
    xgb = build_advanced_estimator(
        "xgboost", model_parameters={"n_estimators": 5}, random_seed=42, n_jobs=1
    )
    lgb = build_advanced_estimator(
        "lightgbm",
        model_parameters={"n_estimators": 5, "subsample": 0.75, "subsample_freq": 1},
        random_seed=42,
        n_jobs=1,
    )
    assert xgb.get_params()["device"] == "cpu"
    assert lgb.get_params()["device_type"] == "cpu"
    assert lgb.get_params()["subsample"] == 0.75
    assert lgb.get_params()["subsample_freq"] == 1
    assert search_parameter_distributions("lightgbm")["model__subsample_freq"] == [1]
    with pytest.raises(ValueError, match="Unsupported"):
        build_advanced_estimator("unsupported")


@pytest.mark.parametrize("model_name", ["xgboost", "lightgbm"])
def test_phase6_models_are_reproducible(model_name):
    data = _grouped_data(engine_count=4, cycles_per_engine=6)
    x = data[["sensor_2", "sensor_3"]]
    y = data["RUL"]
    params = {"n_estimators": 12, "max_depth": 3, "num_leaves": 7}
    model1 = build_advanced_pipeline(model_name, x.columns, model_parameters=params, n_jobs=1)
    model2 = build_advanced_pipeline(model_name, x.columns, model_parameters=params, n_jobs=1)
    pred1 = model1.fit(x, y).predict(x)
    pred2 = model2.fit(x, y).predict(x)
    np.testing.assert_allclose(pred1, pred2, rtol=0, atol=1e-10)


def test_phase6_predictors_reject_targets_and_identifiers():
    for invalid in (
        ["sensor_2", ID_COLUMN],
        ["sensor_2", CYCLE_COLUMN],
        ["sensor_2", "RUL"],
        ["sensor_2", "RUL_capped"],
    ):
        with pytest.raises(ValueError, match="cannot be predictors"):
            build_advanced_pipeline("xgboost", invalid, n_jobs=1)


def test_group_kfold_keeps_all_engine_rows_in_one_fold():
    data = _grouped_data(engine_count=10)
    splitter, splits, manifest = grouped_fold_manifest(data[ID_COLUMN], n_splits=5)
    assert len(splits) == 5
    assert manifest["engine_overlap_count"].eq(0).all()
    assert manifest["validation_engine_count"].eq(2).all()
    assert len(list(splitter.split(np.zeros((len(data), 1)), groups=data[ID_COLUMN]))) == 5


def test_training_only_imputer_and_validation_transformation():
    training = pd.DataFrame({"sensor_2": [1.0, 3.0, np.nan], "sensor_3": [2.0, 4.0, 6.0]})
    validation = pd.DataFrame({"sensor_2": [10_000.0], "sensor_3": [20_000.0]})
    pipeline = build_advanced_pipeline(
        "xgboost", training.columns, model_parameters={"n_estimators": 3}, n_jobs=1
    )
    pipeline.fit(training, [1.0, 2.0, 3.0])
    fitted = pipeline.named_steps["imputer"]
    np.testing.assert_allclose(fitted.statistics_, [2.0, 4.0])
    before = fitted.statistics_.copy()
    transformed = fitted.transform(validation)
    assert transformed.shape == (1, 2)
    np.testing.assert_array_equal(fitted.statistics_, before)
    assert not any("scaler" in name for name, _ in pipeline.steps)


def test_randomized_search_records_grouped_fold_metrics_and_parameters():
    data = _grouped_data(engine_count=10, cycles_per_engine=5)
    result = run_grouped_random_search(
        data[["sensor_2", "sensor_3"]],
        data["RUL"],
        data[ID_COLUMN],
        model_name="xgboost",
        feature_configuration="F1_raw",
        n_iter=1,
        n_splits=5,
        random_seed=42,
        n_jobs=1,
    )
    assert len(result.history) == 1
    assert len(result.fold_results) == 5
    assert result.fold_results["engine_overlap_count"].eq(0).all()
    assert result.history.loc[0, "selected_by_cv_rmse"]
    assert result.history.loc[0, "optimization_method"] == "RandomizedSearchCV"
    assert result.best_parameters
    assert result.fold_results["fold_rmse"].notna().all()
    assert result.fold_results["fold_mae"].notna().all()


def test_grouped_search_rejects_capped_target_or_invalid_budget():
    data = _grouped_data(engine_count=5, cycles_per_engine=3)
    with pytest.raises(ValueError, match="uncapped RUL"):
        run_grouped_random_search(
            data[["sensor_2"]], data["RUL_capped"], data[ID_COLUMN],
            model_name="xgboost", feature_configuration="F1", target_type="RUL_capped",
        )
    with pytest.raises(ValueError, match="n_iter"):
        run_grouped_random_search(
            data[["sensor_2"]], data["RUL"], data[ID_COLUMN],
            model_name="xgboost", feature_configuration="F1", n_iter=0,
        )


def test_final_validation_generates_row_and_per_engine_metrics():
    data = _grouped_data(engine_count=10, cycles_per_engine=6)
    training = data.loc[data[ID_COLUMN] <= 8].copy()
    validation = data.loc[data[ID_COLUMN] >= 9].copy()
    run = run_final_validation(
        training,
        validation,
        experiment_id="phase6_unit_validation",
        model_name="xgboost",
        feature_configuration="F1_raw",
        predictor_columns=["sensor_2", "sensor_3"],
        target_type="RUL",
        model_parameters={"n_estimators": 5, "max_depth": 2},
        n_jobs=1,
    )
    assert run.result["training_engine_count"] == 8
    assert run.result["validation_engine_count"] == 2
    assert run.result["engine_overlap_count"] == 0
    assert len(run.predictions) == len(validation)
    assert len(run.engine_metrics) == 2
    assert run.result["rmse"] >= 0
    assert run.result["mae"] >= 0
    assert run.result["model_size_bytes"] > 0


def test_temporal_startup_exclusion_is_grouped_and_records_removed_rows():
    data = _grouped_data(engine_count=10, cycles_per_engine=6)
    data["sensor_2__slope"] = data.groupby(ID_COLUMN)["sensor_2"].diff()
    fold_rows, summary = evaluate_startup_exclusion_cv(
        data,
        data["RUL"],
        data[ID_COLUMN],
        model_name="xgboost",
        feature_configuration="F2_temporal_means_slopes",
        predictor_columns=["sensor_2", "sensor_3", "sensor_2__slope"],
        model_parameters={"n_estimators": 3, "max_depth": 2},
        n_splits=5,
        n_jobs=1,
    )
    assert len(fold_rows) == 5
    assert fold_rows["engine_overlap_count"].eq(0).all()
    assert fold_rows["training_rows_removed"].eq(8).all()
    assert fold_rows["validation_rows_removed"].eq(2).all()
    assert summary.loc[0, "fold_count"] == 5


def test_capped_target_preserves_uncapped_rul_alignment():
    data = _complete_base_frame(
        _grouped_data(engine_count=3, cycles_per_engine=8).drop(columns="RUL_capped")
    )
    labeled = add_training_rul(data)
    capped = add_capped_rul(labeled, cap=5)
    assert capped["RUL"].equals(labeled["RUL"])
    assert capped["RUL_capped"].equals(capped["RUL"].clip(upper=5))
    assert capped[[ID_COLUMN, CYCLE_COLUMN]].equals(labeled[[ID_COLUMN, CYCLE_COLUMN]])


def test_phase4_temporal_features_remain_current_past_and_aligned():
    data = _complete_base_frame(_grouped_data(engine_count=2, cycles_per_engine=8))
    from vanguard.preprocessing.feature_engineering import engineer_temporal_features

    original = engineer_temporal_features(data, sensors=["sensor_2"], windows=(3,))
    changed = data.copy()
    changed.loc[(changed[ID_COLUMN] == 1) & (changed[CYCLE_COLUMN] == 8), "sensor_2"] += 1000
    modified = engineer_temporal_features(changed, sensors=["sensor_2"], windows=(3,))
    np.testing.assert_allclose(
        original.loc[original[CYCLE_COLUMN] < 8, "sensor_2__rolling_mean__w3"],
        modified.loc[modified[CYCLE_COLUMN] < 8, "sensor_2__rolling_mean__w3"],
    )
    assert original[[ID_COLUMN, CYCLE_COLUMN, "RUL"]].equals(data[[ID_COLUMN, CYCLE_COLUMN, "RUL"]])


def test_phase6_data_uses_saved_split_and_documented_feature_dimensions():
    data = load_phase6_data()
    assert data.split_audit["matches_phase2"]
    assert data.split_audit["matches_phase4"]
    assert data.split_audit["matches_phase5"]
    assert data.split_audit["engine_overlap_count"] == 0
    assert data.predictor_columns["F1_raw"] and len(data.predictor_columns["F1_raw"]) == 24
    assert len(data.predictor_columns["F2_temporal_means_slopes"]) == 150
    assert len(data.predictor_columns["F3_full_temporal"]) == 360
    assert not data.feature_provenance["uses_future_readings"].any()
    assert not data.feature_provenance["uses_rul_target"].any()


def test_phase6_experiment_table_writer_requires_unique_measured_ids(tmp_path):
    table = pd.DataFrame([
        {"experiment_id": "phase6_a", "model_name": "xgboost", "rmse": 1.0},
        {"experiment_id": "phase6_b", "model_name": "lightgbm", "rmse": 2.0},
    ])
    destination = write_experiment_results_table(table, tmp_path / "phase6_results.csv")
    assert destination.exists()
    assert pd.read_csv(destination)["experiment_id"].tolist() == ["phase6_a", "phase6_b"]
    with pytest.raises(ValueError, match="unique"):
        write_experiment_results_table(pd.concat([table, table.iloc[[0]]]), destination)


def test_phase6_pooled_and_per_engine_metrics_match_known_values():
    predictions = pd.DataFrame({
        ID_COLUMN: [1, 1, 2, 2],
        "actual_rul": [0.0, 2.0, 0.0, 4.0],
        "predicted_rul": [1.0, 1.0, 0.0, 2.0],
    })
    pooled = calculate_metrics(predictions["actual_rul"], predictions["predicted_rul"])
    engine = per_engine_metrics(predictions).set_index(ID_COLUMN)
    assert pooled["rmse"] == pytest.approx(np.sqrt(1.5))
    assert pooled["mae"] == pytest.approx(1.0)
    assert pooled["r2"] == pytest.approx(5.0 / 11.0)
    assert engine.loc[1, "engine_rmse"] == pytest.approx(1.0)
    assert engine.loc[2, "engine_rmse"] == pytest.approx(np.sqrt(2.0))
    assert engine.loc[1, "engine_mae"] == pytest.approx(1.0)


def test_engine_84_remains_in_fixed_validation_partition():
    data = load_phase6_data()
    assert 84 in set(data.validation[ID_COLUMN])
    assert 84 not in set(data.training[ID_COLUMN])

