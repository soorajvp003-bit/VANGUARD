import pandas as pd
import pytest

from vanguard.config import BASE_COLUMNS
from vanguard.data.sequences import generate_sequences, generate_train_validation_sequences
from vanguard.preprocessing.rul import add_training_rul


def _sequence_frame():
    rows = []
    for unit in (1, 2):
        for cycle in range(1, 9):
            row = [unit, cycle, 0.1, 0.01, -0.02]
            row += [float(sensor * 10 + cycle + unit) for sensor in range(1, 22)]
            rows.append(row)
    return add_training_rul(pd.DataFrame(rows, columns=BASE_COLUMNS))


def test_sequences_are_ordered_and_target_is_horizon_aligned():
    frame = _sequence_frame().sample(frac=1.0, random_state=4)
    batch = generate_sequences(
        frame, feature_columns=["sensor_2"], window_size=3, prediction_horizon=2, stride=2
    )
    first = batch.metadata.iloc[0]
    assert batch.inputs.shape[1:] == (3, 1)
    assert first.input_start_cycle == 1
    assert first.input_end_cycle == 3
    assert first.target_cycle == 5
    engine = frame.loc[frame.unit_number == first.unit_number].sort_values("time_in_cycles")
    assert batch.inputs[0, :, 0].tolist() == engine.loc[engine.time_in_cycles <= 3, "sensor_2"].tolist()
    assert batch.targets[0] == engine.loc[engine.time_in_cycles == 5, "RUL"].iloc[0]


def test_sequences_never_cross_engine_boundaries_and_partitions_are_disjoint():
    frame = _sequence_frame()
    training = frame.loc[frame.unit_number == 1]
    validation = frame.loc[frame.unit_number == 2]
    partitions = generate_train_validation_sequences(
        training, validation, feature_columns=["sensor_3"], window_size=4, prediction_horizon=1
    )
    assert set(partitions.training.metadata.unit_number) == {1}
    assert set(partitions.validation.metadata.unit_number) == {2}
    assert set(partitions.training.metadata.unit_number).isdisjoint(partitions.validation.metadata.unit_number)
    assert (partitions.training.metadata.target_cycle > partitions.training.metadata.input_end_cycle).all()

    with pytest.raises(ValueError, match="overlap"):
        generate_train_validation_sequences(
            frame, validation, feature_columns=["sensor_3"], window_size=4
        )


def test_sequences_reject_target_as_input_and_gap_cycles():
    frame = _sequence_frame()
    with pytest.raises(ValueError, match="cannot include target"):
        generate_sequences(frame, feature_columns=["RUL"], window_size=3)
    broken = frame.drop(frame.index[2])
    with pytest.raises(ValueError, match="contiguous"):
        generate_sequences(broken, feature_columns=["sensor_2"], window_size=3)

