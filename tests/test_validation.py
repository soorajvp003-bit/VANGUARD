import numpy as np
import pytest

from vanguard.config import SENSOR_COLUMNS
from vanguard.data.validation import (
    dataset_quality_summary,
    sensor_variability_report,
    validate_engine_frame,
    validate_rul_reference,
)


def test_validation_accepts_well_formed_trajectories(engine_frame):
    validate_engine_frame(engine_frame)


def test_validation_rejects_missing_sensor(engine_frame):
    with pytest.raises(ValueError, match="Missing required"):
        validate_engine_frame(engine_frame.drop(columns=[SENSOR_COLUMNS[0]]))


def test_validation_rejects_missing_values(engine_frame):
    engine_frame.loc[0, SENSOR_COLUMNS[0]] = np.nan
    with pytest.raises(ValueError, match="Missing values"):
        validate_engine_frame(engine_frame)


def test_validation_rejects_duplicate_engine_cycle(engine_frame):
    duplicate = engine_frame.iloc[[0]].copy()
    with pytest.raises(ValueError, match="Duplicate engine/cycle"):
        validate_engine_frame(__import__("pandas").concat([engine_frame, duplicate]))


def test_validation_rejects_cycle_gaps(engine_frame):
    broken = engine_frame.drop(engine_frame.index[1])
    with pytest.raises(ValueError, match="missing or repeated cycle"):
        validate_engine_frame(broken)


def test_rul_reference_requires_finite_nonnegative_integers():
    validate_rul_reference([0, 10, 20], expected_engines=3)
    with pytest.raises(ValueError, match="non-negative integer"):
        validate_rul_reference([1.5])
    with pytest.raises(ValueError, match="non-finite"):
        validate_rul_reference([np.inf])


def test_quality_and_sensor_reports(engine_frame):
    summary = dataset_quality_summary(engine_frame)
    variability = sensor_variability_report(engine_frame)
    assert summary["engine_count"] == 5
    assert summary["sensor_count"] == 21
    assert variability["sensor"].nunique() == 21
    assert not variability["constant"].any()
