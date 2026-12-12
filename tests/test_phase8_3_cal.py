"""Automated regression and validation test suite for VANGUARD Phase 8.3 Calibration Analysis."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from vanguard.config import PROJECT_ROOT
from vanguard.phase8.phase8_3_calibration_analysis import (
    CHAMPION_MODEL_PATH,
    compute_clopper_pearson_ci,
    compute_wilson_score_ci,
    compute_signed_boundary_distance,
    evaluate_calibration_curve,
    verify_protected_artifacts,
)


@pytest.fixture(scope="module")
def cal_results() -> dict:
    results_dir = PROJECT_ROOT / "results" / "phase8"
    verif_file = results_dir / "phase8_3_verification.json"
    metrics_file = results_dir / "phase8_3_calibration_metrics.csv"
    curve_file = results_dir / "phase8_3_calibration_curve.csv"
    lifestage_file = results_dir / "phase8_3_lifestage_calibration.csv"
    diag_file = results_dir / "phase8_3_engine_calibration_diagnostics.csv"
    miscov_file = results_dir / "phase8_3_miscovered_engines.csv"
    fig_file = PROJECT_ROOT / "reports" / "figures" / "phase8" / "phase8_3_calibration_diagnostics.png"

    assert verif_file.exists(), f"Missing verification JSON: {verif_file}"
    assert metrics_file.exists(), f"Missing calibration metrics CSV: {metrics_file}"
    assert curve_file.exists(), f"Missing calibration curve CSV: {curve_file}"
    assert lifestage_file.exists(), f"Missing lifestage calibration CSV: {lifestage_file}"
    assert diag_file.exists(), f"Missing engine diagnostics CSV: {diag_file}"
    assert miscov_file.exists(), f"Missing miscovered engines CSV: {miscov_file}"
    assert fig_file.exists(), f"Missing diagnostic figure: {fig_file}"

    with open(verif_file, encoding="utf-8") as f:
        verif = json.load(f)

    return {
        "verif": verif,
        "metrics_df": pd.read_csv(metrics_file),
        "curve_df": pd.read_csv(curve_file),
        "lifestage_df": pd.read_csv(lifestage_file),
        "diag_df": pd.read_csv(diag_file),
        "miscov_df": pd.read_csv(miscov_file),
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


def test_gate_8_3_1_late_life_width_sharpening(cal_results):
    """CRIT-8.3.1: Late-life interval width W_0.90(Late Life) < W_0.90(Fleet)."""
    verif = cal_results["verif"]
    crit1 = verif["gate_criteria"]["CRIT-8.3.1 (Late-Life Width Sharpening)"]
    assert crit1["passed"] is True

    late_w = crit1["late_life_width_90"]
    fleet_w = crit1["fleet_width_90"]
    assert late_w < fleet_w, f"Late life width {late_w} must be less than fleet width {fleet_w}"
    assert np.isclose(late_w, 79.802068, atol=1e-3)
    assert np.isclose(fleet_w, 96.653093, atol=1e-3)

    # Verify stage-wise width monotonicity in lifestage_df
    ls_df = cal_results["lifestage_df"]
    widths = ls_df["mean_width_90"].values
    assert len(widths) == 5
    for i in range(len(widths) - 1):
        assert widths[i] <= widths[i + 1], f"Width not non-decreasing: stage {i} ({widths[i]}) > stage {i+1} ({widths[i+1]})"


def test_gate_8_3_2_winkler_score_tabulation(cal_results):
    """CRIT-8.3.2: Fleet and life-stage Winkler interval scores tabulated and finite."""
    verif = cal_results["verif"]
    crit2 = verif["gate_criteria"]["CRIT-8.3.2 (Winkler Score Tabulation)"]
    assert crit2["passed"] is True

    fleet_is90 = crit2["fleet_winkler_90"]
    fleet_is95 = crit2["fleet_winkler_95"]
    assert np.isfinite(fleet_is90) and fleet_is90 > 0.0
    assert np.isfinite(fleet_is95) and fleet_is95 > 0.0
    assert np.isclose(fleet_is90, 122.66193, atol=1e-3)
    assert np.isclose(fleet_is95, 133.61104, atol=1e-3)

    # Check life-stage Winkler scores are finite and non-negative
    ls_df = cal_results["lifestage_df"]
    assert (ls_df["mean_winkler_90"] > 0.0).all()
    assert (ls_df["mean_winkler_95"] > 0.0).all()
    assert np.all(np.isfinite(ls_df["mean_winkler_90"]))
    assert np.all(np.isfinite(ls_df["mean_winkler_95"]))


def test_gate_8_3_3_engine_miscoverage_and_boundary_distances(cal_results):
    """CRIT-8.3.3: Signed boundary distances evaluated for all 100 test engines, miscovered engines cataloged."""
    verif = cal_results["verif"]
    crit3 = verif["gate_criteria"]["CRIT-8.3.3 (Engine Miscoverage & Boundary Distances)"]
    assert crit3["passed"] is True

    diag_df = cal_results["diag_df"]
    assert len(diag_df) == 100, f"Expected 100 evaluated test engines, got {len(diag_df)}"
    assert "signed_boundary_distance_90" in diag_df.columns
    assert "signed_boundary_distance_95" in diag_df.columns

    miscov_df = cal_results["miscov_df"]
    assert len(miscov_df) == 9, f"Expected exactly 9 miscovered engines at 90%, got {len(miscov_df)}"
    assert (miscov_df["actual_rul"] >= 63.0).all(), "All miscovered engines must have RUL >= 63.0 (zero late-life breaches)"

    # Check 95% miscovered engines count
    miscov_95 = diag_df[~diag_df["is_covered_95"]]
    assert len(miscov_95) == 4, f"Expected exactly 4 miscovered engines at 95%, got {len(miscov_95)}"
    assert (miscov_95["actual_rul"] >= 77.0).all(), "All 95% miscovered engines must have RUL >= 77.0"


def test_calibration_curve_metrics(cal_results):
    """Verify calibration curve error metrics (ECE, RMSCE, MaxCE)."""
    verif = cal_results["verif"]
    cal_err = verif["calibration_error_summary"]["split_conformal"]

    ece = cal_err["expected_calibration_error_pct"]
    rmsce = cal_err["rms_calibration_error_pct"]
    max_dev = cal_err["max_calibration_error_pct"]

    assert ece <= 2.0, f"ECE {ece:.2f}% exceeds threshold 2.0%"
    assert rmsce <= 3.0, f"RMSCE {rmsce:.2f}% exceeds threshold 3.0%"
    assert max_dev <= 7.0, f"MaxCE {max_dev:.2f}% exceeds threshold 7.0%"

    # Conformal calibration must significantly outperform uncalibrated naive Gaussian
    gaussian_ece = verif["calibration_error_summary"]["naive_gaussian"]["expected_calibration_error_pct"]
    assert ece < gaussian_ece / 2.0, f"Conformal ECE {ece:.2f}% must be < half Gaussian ECE {gaussian_ece:.2f}%"


def test_clopper_pearson_and_wilson_properties():
    """Unit test verifying exact binomial confidence interval computation."""
    # Test extreme cases (proportions in [0, 1])
    low_0, high_0 = compute_clopper_pearson_ci(0, 100, 0.95)
    assert low_0 == 0.0
    assert 0.0 < high_0 < 0.10

    low_100, high_100 = compute_clopper_pearson_ci(100, 100, 0.95)
    assert 0.90 < low_100 < 1.0
    assert high_100 == 1.0

    # Test N=100, k=91 (90% nominal)
    low_cp, high_cp = compute_clopper_pearson_ci(91, 100, 0.95)
    assert 0.83 < low_cp < 0.84
    assert 0.95 < high_cp < 0.96

    # Wilson score interval for N=100, k=91
    low_w, high_w = compute_wilson_score_ci(91, 100, 0.95)
    assert 0.83 < low_w < 0.845
    assert 0.95 < high_w < 0.96

    # Check nominal coverage 0.90 is within the 95% CI
    assert low_cp <= 0.90 <= high_cp
    assert low_w <= 0.90 <= high_w


def test_life_stage_partition_completeness(cal_results):
    """Verify that life-stage partition contains exactly 100 test engines with 100% late-life coverage."""
    ls_df = cal_results["lifestage_df"]
    assert ls_df["engine_count"].sum() == 100, "Sum of engine counts across stages must be 100"
    expected_counts = [7, 18, 8, 34, 33]
    assert list(ls_df["engine_count"].values) == expected_counts

    # Stages 1, 2, 3 (Late Life) must have 100% coverage at both 90% and 95%
    for i in range(3):
        assert ls_df.loc[i, "coverage_90_pct"] == 100.0
        assert ls_df.loc[i, "coverage_95_pct"] == 100.0
        assert ls_df.loc[i, "miscovered_90_count"] == 0
        assert ls_df.loc[i, "miscovered_95_count"] == 0
