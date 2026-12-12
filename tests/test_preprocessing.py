import hashlib

import pytest

from vanguard.config import RAW_CMAPSS_DIR
from vanguard.preprocessing.scaling import FrameScaler
from vanguard.preprocessing.features import ConstantFeatureFilter
from vanguard.preprocessing.splitting import repeated_engine_splits, split_by_engine


def test_scaling_fit_is_reused_and_identifiers_are_preserved(engine_frame):
    training = engine_frame.loc[engine_frame.unit_number.isin([1, 2])].copy()
    validation = engine_frame.loc[engine_frame.unit_number == 3].copy()
    training["RUL"] = 10_000
    validation["RUL"] = 1
    scaler = FrameScaler("standard", ["sensor_1"]).fit(training)
    transformed = scaler.transform(validation)
    expected = (validation["sensor_1"] - training["sensor_1"].mean()) / training["sensor_1"].std(ddof=0)
    assert transformed["sensor_1"].tolist() == pytest.approx(expected.tolist())
    assert transformed["unit_number"].equals(validation["unit_number"])
    assert scaler.metadata()["mean"]["sensor_1"] == pytest.approx(training["sensor_1"].mean())
    assert scaler.metadata()["fit_engine_ids"] == [1, 2]
    assert scaler.metadata()["fit_row_count"] == len(training)
    assert scaler.metadata()["columns"] == ["sensor_1"]
    assert transformed["RUL"].equals(validation["RUL"])


def test_minmax_and_no_scaling_methods(engine_frame):
    columns = ["sensor_1"]
    minmax = FrameScaler("minmax", columns).fit(engine_frame).transform(engine_frame)
    unchanged = FrameScaler("none", columns).transform(engine_frame)
    assert minmax["sensor_1"].min() == pytest.approx(0.0)
    assert minmax["sensor_1"].max() == pytest.approx(1.0)
    assert unchanged["sensor_1"].equals(engine_frame["sensor_1"])


def test_scaler_handles_integer_valued_sensor_columns(engine_frame):
    engine_frame["sensor_17"] = engine_frame["sensor_17"].astype("int64")
    scaled = FrameScaler("standard", ["sensor_17"]).fit_transform(engine_frame)
    assert scaled["sensor_17"].dtype.kind == "f"
    assert scaled["unit_number"].equals(engine_frame["unit_number"])


def test_scaler_requires_fit_and_valid_method(engine_frame):
    scaler = FrameScaler("standard", ["sensor_1"])
    with pytest.raises(RuntimeError, match="fit on training"):
        scaler.transform(engine_frame)
    with pytest.raises(ValueError, match="method"):
        FrameScaler("robust", ["sensor_1"])


def test_engine_split_is_reproducible_and_disjoint(engine_frame):
    first = split_by_engine(engine_frame, validation_fraction=0.4, random_seed=7)
    second = split_by_engine(engine_frame, validation_fraction=0.4, random_seed=7)
    train_ids = set(first.train.unit_number.unique())
    validation_ids = set(first.validation.unit_number.unique())
    assert train_ids.isdisjoint(validation_ids)
    assert first.report == second.report
    assert first.report["engine_overlap_count"] == 0
    assert len(first.train) + len(first.validation) == len(engine_frame)


def test_repeated_engine_splits_are_reproducible_and_grouped(engine_frame):
    first = repeated_engine_splits(engine_frame, validation_fraction=0.4, n_splits=3, random_seed=19)
    second = repeated_engine_splits(engine_frame, validation_fraction=0.4, n_splits=3, random_seed=19)
    assert [split.report for split in first] == [split.report for split in second]
    assert len(first) == 3
    for split in first:
        train_ids = set(split.train.unit_number.unique())
        validation_ids = set(split.validation.unit_number.unique())
        assert train_ids.isdisjoint(validation_ids)
        assert split.report["engine_overlap_count"] == 0
        assert len(split.train) + len(split.validation) == len(engine_frame)
        assert split.report["train_engine_ids"] == sorted(train_ids)
        assert split.report["validation_engine_ids"] == sorted(validation_ids)

    explicit = repeated_engine_splits(
        engine_frame, validation_fraction=0.4, random_seeds=[11, 23]
    )
    assert [split.report["random_seed"] for split in explicit] == [11, 23]


def test_constant_feature_filter_is_optional_and_train_fitted(engine_frame):
    training = engine_frame.loc[engine_frame.unit_number.isin([1, 2])].copy()
    validation = engine_frame.loc[engine_frame.unit_number == 3].copy()
    training["sensor_1"] = 5.0
    validation["sensor_1"] = range(1, len(validation) + 1)
    before = training.copy(deep=True)

    filtered = ConstantFeatureFilter(["sensor_1", "sensor_2"]).fit(training)
    transformed_validation = filtered.transform(validation)
    assert filtered.removed_features_ == ["sensor_1"]
    assert "sensor_1" not in transformed_validation
    assert transformed_validation["unit_number"].equals(validation["unit_number"])
    assert transformed_validation["time_in_cycles"].equals(validation["time_in_cycles"])
    assert training.equals(before)
    assert filtered.metadata()["fit_engine_ids"] == [1, 2]

    retained = ConstantFeatureFilter(["sensor_1", "sensor_2"], enabled=False).fit(training)
    assert "sensor_1" in retained.transform(validation)
    assert retained.metadata()["removed_features"] == []


def test_loader_does_not_modify_raw_source_bytes():
    raw_path = RAW_CMAPSS_DIR / "train_FD001.txt"
    if not raw_path.exists():
        pytest.skip("NASA FD001 raw files are not present")
    before = hashlib.sha256(raw_path.read_bytes()).hexdigest()
    from vanguard.data.loader import load_cmapss_file

    load_cmapss_file(raw_path)
    after = hashlib.sha256(raw_path.read_bytes()).hexdigest()
    assert before == after
