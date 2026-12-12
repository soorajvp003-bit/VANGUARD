import numpy as np
import pandas as pd

from vanguard.analysis.correlations import assign_rul_stages, sensor_pair_correlations
from vanguard.analysis.outliers import investigate_iqr_outliers
from vanguard.config import BASE_COLUMNS
from vanguard.preprocessing.rul import add_training_rul


def _long_frame(engine_count=3, cycles=30):
    rows = []
    for unit in range(1, engine_count + 1):
        for cycle in range(1, cycles + 1):
            row = [unit, cycle, 0.1, 0.01, -0.02]
            row += [float(sensor * 10 + cycle + unit) for sensor in range(1, 22)]
            rows.append(row)
    frame = pd.DataFrame(rows, columns=BASE_COLUMNS)
    frame["sensor_14"] = frame["sensor_9"] * 2 + 1
    frame["sensor_12"] = -frame["sensor_11"]
    return add_training_rul(frame)


def test_rul_stage_assignment_is_relative_and_complete():
    frame = _long_frame(engine_count=1, cycles=30)
    staged = assign_rul_stages(frame)
    assert set(staged.degradation_stage.unique()) == {"early", "intermediate", "late"}
    assert staged.groupby("degradation_stage").size().to_dict() == {
        "early": 10, "intermediate": 10, "late": 10
    }
    assert np.allclose(staged.rul_fraction_remaining.max(), 1.0)


def test_per_engine_correlations_capture_pair_directions():
    frame = _long_frame()
    whole, stages = sensor_pair_correlations(frame)
    p914 = whole.query("sensor_1 == 'sensor_9' and sensor_2 == 'sensor_14'")
    p1112 = whole.query("sensor_1 == 'sensor_11' and sensor_2 == 'sensor_12'")
    assert len(p914) == 3 and (p914.pearson_r > 0.99).all()
    assert len(p1112) == 3 and (p1112.pearson_r < -0.99).all()
    assert set(stages.degradation_stage) == {"early", "intermediate", "late"}


def test_iqr_analysis_reports_stage_and_engine_counts_without_dropping_rows():
    frame = _long_frame()
    frame.loc[(frame.unit_number == 1) & (frame.time_in_cycles == 30), "sensor_9"] = 10000
    original = frame.copy(deep=True)
    sensor, stage, engine = investigate_iqr_outliers(frame)
    row = sensor.loc[sensor.sensor == "sensor_9"].iloc[0]
    assert row.outlier_count > 0
    assert set(stage.degradation_stage) == {"early", "intermediate", "late"}
    assert len(engine) == frame.unit_number.nunique() * 21
    assert len(frame) == len(original) and frame.equals(original)

