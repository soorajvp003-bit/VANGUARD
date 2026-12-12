import pytest

from vanguard.preprocessing.rul import add_capped_rul, add_test_rul, add_training_rul


def test_training_rul_is_engine_relative(engine_frame):
    result = add_training_rul(engine_frame)
    first_engine = result.loc[result.unit_number == 1, "RUL"].tolist()
    assert first_engine == [2, 1, 0]
    assert "RUL" not in engine_frame.columns


def test_test_rul_uses_official_final_cycle_values(engine_frame):
    test = engine_frame.loc[engine_frame.unit_number.isin([1, 2])].copy()
    result = add_test_rul(test, [10, 20])
    final_rows = result.sort_values("time_in_cycles").groupby("unit_number").tail(1)
    assert final_rows.sort_values("unit_number")["RUL"].tolist() == [10, 20]
    assert result.loc[result.unit_number == 1, "RUL"].tolist() == [12, 11, 10]


def test_test_rul_rejects_reference_length_mismatch(engine_frame):
    with pytest.raises(ValueError, match="for 5 test engines"):
        add_test_rul(engine_frame, [1, 2])


def test_rul_cap_is_configurable_and_preserves_original(engine_frame):
    labeled = add_training_rul(engine_frame)
    capped = add_capped_rul(labeled, cap=1)
    assert capped["RUL"].equals(labeled["RUL"])
    assert capped["RUL_capped"].max() == 1
    with pytest.raises(ValueError, match="positive integer"):
        add_capped_rul(labeled, cap=0)
