from pathlib import Path

import pytest

from vanguard.config import BASE_COLUMNS, RAW_CMAPSS_DIR
from vanguard.data.loader import load_cmapss_file, load_fd001, load_rul_reference


def test_loader_reads_whitespace_and_assigns_schema(tmp_path: Path, engine_frame):
    source = tmp_path / "trajectory.txt"
    engine_frame.iloc[:3].to_csv(source, sep=" ", header=False, index=False)
    loaded = load_cmapss_file(source)
    assert loaded.columns.tolist() == BASE_COLUMNS
    assert len(loaded) == 3


def test_loader_rejects_wrong_column_count(tmp_path: Path):
    source = tmp_path / "short.txt"
    source.write_text("1 1 0.1 0.2\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Expected 26 columns"):
        load_cmapss_file(source)


def test_loader_rejects_missing_file(tmp_path: Path):
    with pytest.raises(FileNotFoundError):
        load_cmapss_file(tmp_path / "missing.txt")


def test_official_fd001_files_load_when_acquired():
    if not (RAW_CMAPSS_DIR / "train_FD001.txt").exists():
        pytest.skip("NASA FD001 raw files are not present")
    train, test, reference = load_fd001()
    assert train["unit_number"].nunique() == 100
    assert test["unit_number"].nunique() == 100
    assert len(reference) == 100


def test_rul_reference_rejects_wrong_length(tmp_path: Path):
    source = tmp_path / "rul.txt"
    source.write_text("10\n11\n", encoding="utf-8")
    assert load_rul_reference(source).tolist() == [10, 11]
