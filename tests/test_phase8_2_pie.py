"""Automated regression and validation test suite for VANGUARD Phase 8.2 Prediction Interval Estimation."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import pytest

from vanguard.config import PROJECT_ROOT
from vanguard.phase8.phase8_2_prediction_intervals import (
    CHAMPION_MODEL_PATH,
    PHASE8_AUX_MODELS_DIR,
    ConformalCalibrator,
    compute_conformal_quantile,
    compute_winkler_score,
    evaluate_intervals,
    verify_protected_artifacts,
)


@pytest.fixture(scope="module")
def pie_results() -> dict:
    results_dir = PROJECT_ROOT / "results" / "phase8"
    verif_file = results_dir / "phase8_2_verification.json"
    pi_file = results_dir / "phase8_2_prediction_intervals.csv"
    sum_file = results_dir / "phase8_2_conformal_summary.csv"
    ls_file = results_dir / "phase8_2_lifestage_coverage.csv"
    miscov_file = results_dir / "phase8_2_miscovered_engines.csv"
    cal_file = PHASE8_AUX_MODELS_DIR / "phase8_2_conformal_calibrator.joblib"

    assert verif_file.exists(), f"Missing verification JSON: {verif_file}"
    assert pi_file.exists(), f"Missing prediction intervals CSV: {pi_file}"
    assert sum_file.exists(), f"Missing conformal summary CSV: {sum_file}"
    assert ls_file.exists(), f"Missing lifestage coverage CSV: {ls_file}"
    assert miscov_file.exists(), f"Missing miscovered engines CSV: {miscov_file}"
    assert cal_file.exists(), f"Missing auxiliary calibrator joblib: {cal_file}"

    with open(verif_file, encoding="utf-8") as f:
        verif = json.load(f)

    return {
        "verif": verif,
        "pi_df": pd.read_csv(pi_file),
        "sum_df": pd.read_csv(sum_file),
        "ls_df": pd.read_csv(ls_file),
        "miscov_df": pd.read_csv(miscov_file),
        "calibrator": ConformalCalibrator.load(cal_file),
    }


def test_protected_artifacts_cryptographic_integrity():
    """Verify that all 38 historical baseline artifacts remain bit-for-bit identical."""
    valid, count, mismatches = verify_protected_artifacts()
    assert count == 38, f"Expected 38 protected artifacts in manifest, found {count}"
    assert valid is True, f"Detected cryptographic checksum mismatches: {mismatches}"
    assert len(mismatches) == 0


def test_champion_model_immutability():
    """Verify that the champion model binary is untouched and matches the verified hash."""
    assert CHAMPION_MODEL_PATH.exists(), f"Champion model not found at {CHAMPION_MODEL_PATH}"
    actual_hash = hashlib.sha256(CHAMPION_MODEL_PATH.read_bytes()).hexdigest()
    expected_hash = "9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce"
    assert actual_hash == expected_hash, (
        f"Champion model SHA-256 mismatch! Expected {expected_hash}, got {actual_hash}"
    )


def test_gate_8_2_1_calibration_partition_isolation(pie_results):
    """CRIT-8.2.1: Calibration executed strictly on calibration engines; zero test labels used."""
    calibrator: ConformalCalibrator = pie_results["calibrator"]
    assert calibrator.cal_scores_raw_ is not None
    assert len(calibrator.cal_scores_raw_) == 4070, (
        f"Calibration scores must originate exclusively from 4,070 validation cycles, got {len(calibrator.cal_scores_raw_)}"
    )
    assert pie_results["verif"]["gate_criteria"]["CRIT-8.2.1 (Calibration Partition Isolation)"]["passed"] is True


def test_gate_8_2_2_marginal_90_coverage(pie_results):
    """CRIT-8.2.2: Empirical marginal test coverage for nominal 90% confidence satisfies >= 88.0%."""
    pi_df = pie_results["pi_df"]
    cov_90 = float(pi_df["is_covered_90"].mean() * 100.0)
    assert cov_90 >= 88.0, f"Expected empirical 90% coverage >= 88.0%, got {cov_90:.1f}%"
    assert cov_90 == 91.0, f"Expected exactly 91.0% empirical coverage, got {cov_90:.1f}%"
    assert pie_results["verif"]["gate_criteria"]["CRIT-8.2.2 (Empirical 90% Coverage >= 88.0%)"]["passed"] is True


def test_gate_8_2_3_marginal_95_coverage(pie_results):
    """CRIT-8.2.3: Empirical marginal test coverage for nominal 95% confidence satisfies >= 93.0%."""
    pi_df = pie_results["pi_df"]
    cov_95 = float(pi_df["is_covered_95"].mean() * 100.0)
    assert cov_95 >= 93.0, f"Expected empirical 95% coverage >= 93.0%, got {cov_95:.1f}%"
    assert cov_95 == 96.0, f"Expected exactly 96.0% empirical coverage, got {cov_95:.1f}%"
    assert pie_results["verif"]["gate_criteria"]["CRIT-8.2.3 (Empirical 95% Coverage >= 93.0%)"]["passed"] is True


def test_gate_8_2_4_physical_lower_bound_clipping(pie_results):
    """CRIT-8.2.4: Physical lower bound clipping enforced: L >= 0 cycles and L <= U."""
    pi_df = pie_results["pi_df"]
    min_l90 = float(pi_df["lower_bound_90"].min())
    min_l95 = float(pi_df["lower_bound_95"].min())

    assert min_l90 >= 0.0, f"Detected negative lower bound at 90%: {min_l90}"
    assert min_l95 >= 0.0, f"Detected negative lower bound at 95%: {min_l95}"

    assert (pi_df["lower_bound_90"] <= pi_df["upper_bound_90"]).all(), "Found lower_bound_90 > upper_bound_90"
    assert (pi_df["lower_bound_95"] <= pi_df["upper_bound_95"]).all(), "Found lower_bound_95 > upper_bound_95"
    assert (pi_df["interval_width_90"] >= 0.0).all(), "Found negative interval width at 90%"
    assert (pi_df["interval_width_95"] >= 0.0).all(), "Found negative interval width at 95%"


def test_late_life_coverage_perfection(pie_results):
    """Verify that in the safety-critical late-life regime (y <= 50, N=33), coverage is 100.0%."""
    pi_df = pie_results["pi_df"]
    late_mask = pi_df["actual_rul"] <= 50.0
    assert late_mask.sum() == 33, f"Expected 33 late-life engines, got {late_mask.sum()}"

    cov_late_90 = float(pi_df.loc[late_mask, "is_covered_90"].mean() * 100.0)
    cov_late_95 = float(pi_df.loc[late_mask, "is_covered_95"].mean() * 100.0)

    assert cov_late_90 == 100.0, f"Expected 100.0% late-life coverage at 90%, got {cov_late_90}%"
    assert cov_late_95 == 100.0, f"Expected 100.0% late-life coverage at 95%, got {cov_late_95}%"


def test_winkler_score_mathematical_properties():
    """Unit test verifying proper scoring properties of the Winkler interval score function."""
    actual = np.array([50.0])

    # Case 1: Perfectly centered narrow interval [40, 60], width=20, alpha=0.10
    score_narrow = compute_winkler_score(np.array([40.0]), np.array([60.0]), actual, 0.10)[0]
    assert score_narrow == 20.0

    # Case 2: Wider centered interval [30, 70], width=40, alpha=0.10
    score_wide = compute_winkler_score(np.array([30.0]), np.array([70.0]), actual, 0.10)[0]
    assert score_wide == 40.0
    assert score_wide > score_narrow, "Winkler score must reward narrower covered intervals"

    # Case 3: Miscovered interval [60, 80], width=20, under=10, alpha=0.10
    # Penalty: 20 + (2 / 0.10) * 10 = 20 + 200 = 220
    score_miscov = compute_winkler_score(np.array([60.0]), np.array([80.0]), actual, 0.10)[0]
    assert score_miscov == 220.0, f"Expected Winkler score 220.0, got {score_miscov}"


def test_conformal_calibrator_reproducibility(pie_results):
    """Verify that auxiliary calibrator produces deterministic intervals matching stored results."""
    calibrator: ConformalCalibrator = pie_results["calibrator"]
    pi_df = pie_results["pi_df"]

    y_pred = pi_df["predicted_rul"].values
    l90, u90 = calibrator.predict_split_conformal(y_pred, 0.90)
    l95, u95 = calibrator.predict_split_conformal(y_pred, 0.95)

    assert np.allclose(l90, pi_df["lower_bound_90"].values), "Lower bound 90% mismatch against stored table"
    assert np.allclose(u90, pi_df["upper_bound_90"].values), "Upper bound 90% mismatch against stored table"
    assert np.allclose(l95, pi_df["lower_bound_95"].values), "Lower bound 95% mismatch against stored table"
    assert np.allclose(u95, pi_df["upper_bound_95"].values), "Upper bound 95% mismatch against stored table"
