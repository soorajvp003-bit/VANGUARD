"""Unit and governance tests for Phase 8.5; no model inference or labels are loaded."""
from pathlib import Path
import numpy as np
import pandas as pd
import pytest

from vanguard.phase8.phase8_5_lifestage_robustness import (
    assign_life_stage, _metric_values, _verify_validation_manifest,
    CHAMPION_SHA256, CALIBRATOR_SHA256, BOOTSTRAP_ITERATIONS,
)


def test_life_stage_boundaries_are_exact_and_exhaustive():
    values = np.array([0, 10, 11, 30, 31, 50, 51, 100, 101, 145], dtype=float)
    labels = assign_life_stage(values)
    assert list(labels) == [
        "Stage 1: Terminal Imminent", "Stage 1: Terminal Imminent",
        "Stage 2: Late Critical", "Stage 2: Late Critical",
        "Stage 3: Mid-Late Advisory", "Stage 3: Mid-Late Advisory",
        "Stage 4: Mid-Life Operational", "Stage 4: Mid-Life Operational",
        "Stage 5: Early-Life Healthy", "Stage 5: Early-Life Healthy",
    ]


def test_life_stage_rejects_negative_or_nonfinite_rul():
    with pytest.raises(ValueError): assign_life_stage([-1])
    with pytest.raises(ValueError): assign_life_stage([np.nan])


def test_metric_calculation_includes_point_and_interval_metrics():
    y = np.array([10., 20., 30.]); p = np.array([11., 18., 35.])
    lo90, hi90 = y - 5, y + 5
    lo95, hi95 = y - 7, y + 7
    result = _metric_values(y, p, lo90, hi90, lo95, hi95)
    assert result["n"] == 3
    assert result["mae"] == pytest.approx(2.6666667)
    assert result["medae"] == pytest.approx(2.0)
    assert result["coverage_90_pct"] == 100.0
    assert result["coverage_95_pct"] == 100.0


def test_preregistered_governance_constants():
    assert BOOTSTRAP_ITERATIONS == 2000
    assert CHAMPION_SHA256 == "9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce"
    assert CALIBRATOR_SHA256 == "d9ed1aa5e07209da642cf1e626dc11a30cf51411f9c0d1dfc4c562b5b98b7709"


def test_validation_manifest_is_verified_from_both_governing_documents(tmp_path):
    (tmp_path / "data/processed").mkdir(parents=True)
    (tmp_path / "reports/phase8").mkdir(parents=True)
    ids = "1, 5, 11, 13, 19, 23, 31, 32, 34, 40, 45, 46, 54, 71, 74, 77, 78, 81, 84, 91"
    (tmp_path / "data/processed/split_report.md").write_text(ids)
    (tmp_path / "reports/phase8/phase8_0_dataset_and_validation_strategy.md").write_text(ids)
    assert len(_verify_validation_manifest(tmp_path)) == 20


def test_validation_manifest_mismatch_fails_closed(tmp_path):
    (tmp_path / "data/processed").mkdir(parents=True)
    (tmp_path / "reports/phase8").mkdir(parents=True)
    (tmp_path / "data/processed/split_report.md").write_text("81, 82, 83")
    (tmp_path / "reports/phase8/phase8_0_dataset_and_validation_strategy.md").write_text("81, 82, 83")
    with pytest.raises(RuntimeError): _verify_validation_manifest(tmp_path)
