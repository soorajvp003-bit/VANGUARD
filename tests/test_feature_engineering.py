import numpy as np
import pandas as pd
import pytest

from vanguard.config import ID_COLUMN, SENSOR_COLUMNS
from vanguard.preprocessing.feature_engineering import (
    DEFAULT_TEMPORAL_WINDOWS,
    build_feature_configurations,
    engineer_temporal_features,
    select_feature_configuration,
    temporal_feature_names,
    temporal_feature_provenance,
)
from vanguard.preprocessing.splitting import split_by_engine


def _small_trajectories(engine_frame):
    frame = engine_frame.copy()
    values = {
        1: [1.0, 2.0, 4.0],
        2: [100.0, 200.0, 300.0, 400.0],
        3: [9.0, 8.0],
        4: [3.0, 4.0, 5.0, 6.0, 7.0],
        5: [20.0, 22.0, 24.0],
    }
    for engine_id, sensor_values in values.items():
        mask = frame.unit_number == engine_id
        frame.loc[mask, "sensor_1"] = sensor_values
    frame["RUL"] = frame.groupby("unit_number").time_in_cycles.transform("max") - frame.time_in_cycles
    frame["RUL_capped"] = frame["RUL"].clip(upper=2)
    return frame


def test_trailing_rolling_features_use_current_and_past_cycles(engine_frame):
    frame = _small_trajectories(engine_frame)
    result = engineer_temporal_features(frame, sensors=["sensor_1"], windows=(2, 3))
    engine = result.loc[result.unit_number == 1]
    assert engine["sensor_1__rolling_mean__w2"].tolist() == pytest.approx([1.0, 1.5, 3.0])
    assert engine["sensor_1__rolling_std__w2"].tolist() == pytest.approx([0.0, 0.5, 1.0])
    assert engine["sensor_1__rolling_min__w2"].tolist() == [1.0, 1.0, 2.0]
    assert engine["sensor_1__rolling_max__w2"].tolist() == [1.0, 2.0, 4.0]
    assert engine["sensor_1__rolling_slope__w2"].iloc[1:].tolist() == pytest.approx([1.0, 2.0])
    assert engine["sensor_1__rolling_slope__w3"].iloc[2] == pytest.approx(1.5)
    assert engine["sensor_1__diff_1"].iloc[1:].tolist() == pytest.approx([1.0, 2.0])


def test_temporal_features_never_cross_engine_boundaries(engine_frame):
    frame = _small_trajectories(engine_frame)
    result = engineer_temporal_features(frame, sensors=["sensor_1"], windows=(3,))
    first_row_engine_two = result.loc[(result.unit_number == 2) & (result.time_in_cycles == 1)].iloc[0]
    assert first_row_engine_two["sensor_1__rolling_mean__w3"] == pytest.approx(100.0)
    assert np.isnan(first_row_engine_two["sensor_1__diff_1"])
    assert np.isnan(first_row_engine_two["sensor_1__rolling_slope__w3"])


def test_temporal_transform_sorts_cycles_and_preserves_target_alignment(engine_frame):
    frame = _small_trajectories(engine_frame).sample(frac=1, random_state=19)
    result = engineer_temporal_features(frame, sensors=["sensor_1"], windows=(2,))
    assert result[["unit_number", "time_in_cycles"]].equals(
        result.sort_values(["unit_number", "time_in_cycles"])[["unit_number", "time_in_cycles"]].reset_index(drop=True)
    )
    expected = frame.sort_values(["unit_number", "time_in_cycles"])[
        ["unit_number", "time_in_cycles", "RUL", "RUL_capped"]
    ].reset_index(drop=True)
    actual = result[["unit_number", "time_in_cycles", "RUL", "RUL_capped"]]
    pd.testing.assert_frame_equal(actual, expected)


def test_temporal_features_do_not_depend_on_future_sensor_values(engine_frame):
    frame = _small_trajectories(engine_frame)
    cutoff = 2
    original = engineer_temporal_features(frame, sensors=["sensor_1"], windows=(2, 3))
    changed = frame.copy()
    future = (changed.unit_number == 1) & (changed.time_in_cycles > cutoff)
    changed.loc[future, "sensor_1"] = 10_000.0
    modified = engineer_temporal_features(changed, sensors=["sensor_1"], windows=(2, 3))
    columns = [column for column in original if "__" in column or column == "sensor_1"]
    left = original.loc[(original.unit_number == 1) & (original.time_in_cycles <= cutoff), columns]
    right = modified.loc[(modified.unit_number == 1) & (modified.time_in_cycles <= cutoff), columns]
    pd.testing.assert_frame_equal(left.reset_index(drop=True), right.reset_index(drop=True))


def test_train_and_validation_are_transformed_separately_and_reproducibly(engine_frame):
    training, validation, _ = split_by_engine(engine_frame, validation_fraction=0.4, random_seed=42)
    train_result = engineer_temporal_features(training, sensors=["sensor_2"], windows=(2, 3))
    train_repeat = engineer_temporal_features(training, sensors=["sensor_2"], windows=(2, 3))
    validation_result = engineer_temporal_features(validation, sensors=["sensor_2"], windows=(2, 3))
    pd.testing.assert_frame_equal(train_result, train_repeat)
    assert set(train_result.unit_number).isdisjoint(validation_result.unit_number)
    assert train_result.groupby("unit_number").time_in_cycles.min().eq(1).all()
    assert validation_result.groupby("unit_number").time_in_cycles.min().eq(1).all()


def test_missing_values_are_limited_to_engine_startup_features(engine_frame):
    frame = _small_trajectories(engine_frame)
    result = engineer_temporal_features(frame, sensors=["sensor_1"], windows=(2, 4))
    derived = [column for column in result if "__" in column]
    assert result[derived].isna().sum().sum() == result.unit_number.nunique() * 3
    for _, engine in result.groupby("unit_number"):
        first = engine.iloc[0]
        assert pd.isna(first["sensor_1__diff_1"])
        assert pd.isna(first["sensor_1__rolling_slope__w2"])
        assert pd.isna(first["sensor_1__rolling_slope__w4"])
        assert engine.iloc[1:][derived].notna().all().all()


def test_constant_sensor_slopes_remain_zero_without_roundoff(engine_frame):
    frame = _small_trajectories(engine_frame)
    frame["sensor_5"] = 14.62
    result = engineer_temporal_features(frame, sensors=["sensor_5"], windows=(2, 3))
    for window in (2, 3):
        slopes = result[f"sensor_5__rolling_slope__w{window}"].dropna()
        assert slopes.eq(0.0).all()


def test_configuration_selection_is_based_on_training_only(engine_frame):
    training = engine_frame.loc[engine_frame.unit_number.isin([1, 2])].copy()
    validation = engine_frame.loc[engine_frame.unit_number == 3].copy()
    training["sensor_1"] = 5.0
    validation["sensor_1"] = np.arange(len(validation), dtype=float) + 20.0
    configurations = build_feature_configurations(training)
    constants_removed = next(item for item in configurations if item.name == "constants_removed")
    assert "sensor_1" not in constants_removed.sensors
    transformed_validation = select_feature_configuration(validation, constants_removed)
    assert "sensor_1" not in transformed_validation
    assert transformed_validation.unit_number.equals(validation.unit_number)
    assert transformed_validation.time_in_cycles.equals(validation.time_in_cycles)


def test_configuration_dimensions_and_provenance_are_consistent(engine_frame):
    training = engine_frame.copy()
    constant_sensors = ["sensor_1", "sensor_5", "sensor_10", "sensor_16", "sensor_18", "sensor_19"]
    for sensor in constant_sensors:
        training[sensor] = 1.0
    configurations = build_feature_configurations(training)
    by_name = {configuration.name: configuration for configuration in configurations}
    assert len(configurations) == 16
    assert len(by_name["full_sensors_21"].sensors) == 21
    assert len(by_name["constants_removed"].sensors) == 15
    assert len(by_name["constants_and_sensor6_removed"].sensors) == 14
    assert len(by_name["sensor6_diagnostic_only"].sensors) == 1
    assert len(by_name["eda_priority_six"].sensors) == 6
    assert len(by_name["correlated_candidate_eight"].sensors) == 8
    for configuration in configurations:
        names = temporal_feature_names(
            configuration.sensors,
            DEFAULT_TEMPORAL_WINDOWS,
            include_operating_settings=configuration.include_operating_settings,
        )
        provenance = temporal_feature_provenance(
            configuration.sensors,
            DEFAULT_TEMPORAL_WINDOWS,
            include_operating_settings=configuration.include_operating_settings,
        )
        assert len(names) == configuration.temporal_feature_count()
        assert len(names) == len(set(names))
        assert provenance.feature.tolist() == names
        assert provenance.uses_future_readings.eq(False).all()
        assert provenance.uses_rul_target.eq(False).all()
        assert set(configuration.sensors).issubset(SENSOR_COLUMNS)
    no_settings = by_name["full_sensors_without_settings"]
    assert no_settings.base_feature_count == 21
    assert no_settings.temporal_feature_count() == 357
    assert "op_setting_1" not in temporal_feature_names(
        no_settings.sensors,
        DEFAULT_TEMPORAL_WINDOWS,
        include_operating_settings=False,
    )

