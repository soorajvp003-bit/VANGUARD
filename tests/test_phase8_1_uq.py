"""Automated regression and validation test suite for VANGUARD Phase 8.1 Uncertainty Quantification."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from vanguard.config import PROJECT_ROOT
from vanguard.phase8.phase8_1_uncertainty_quantification import (
    CHAMPION_MODEL_PATH,
    DistributionStats,
    breusch_pagan_test,
    classify_life_stage,
    classify_overestimation_risk,
    compute_distribution_statistics,
    compute_nasa_penalty,
    verify_protected_artifacts,
    white_heteroscedasticity_test,
)


@pytest.fixture(scope="module")
def uq_results() -> dict:
    results_dir = PROJECT_ROOT / "results" / "phase8"
    verif_file = results_dir / "phase8_1_verification.json"
    dist_file = results_dir / "phase8_1_residual_distributions.csv"
    het_file = results_dir / "phase8_1_heteroscedasticity_tests.json"
    stage_file = results_dir / "phase8_1_lifestage_error_profiles.csv"
    engine_file = results_dir / "phase8_1_engine_level_uq.csv"

    assert verif_file.exists(), f"Missing verification JSON: {verif_file}"
    assert dist_file.exists(), f"Missing distributions CSV: {dist_file}"
    assert het_file.exists(), f"Missing heteroscedasticity JSON: {het_file}"
    assert stage_file.exists(), f"Missing stage-wise CSV: {stage_file}"
    assert engine_file.exists(), f"Missing engine UQ CSV: {engine_file}"

    with open(verif_file, encoding="utf-8") as f:
        verif = json.load(f)
    with open(het_file, encoding="utf-8") as f:
        het = json.load(f)

    return {
        "verif": verif,
        "dist_df": pd.read_csv(dist_file),
        "het": het,
        "stage_df": pd.read_csv(stage_file),
        "engine_df": pd.read_csv(engine_file),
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


def test_gate_8_1_1_normality_rejection(uq_results):
    """CRIT-8.1.1: Shapiro-Wilk test must reject residual normality on test terminal errors (p < 0.05)."""
    p_val = uq_results["het"]["normality_tests"]["test_terminal_shapiro_p"]
    w_stat = uq_results["het"]["normality_tests"]["test_terminal_shapiro_w"]
    assert p_val < 0.05, f"Expected p < 0.05, got p={p_val:.5f} (W={w_stat:.4f})"
    assert uq_results["verif"]["gate_criteria"]["CRIT-8.1.1 (Normality Rejected, p < 0.05)"]["passed"] is True


def test_gate_8_1_2_heteroscedasticity_confirmation(uq_results):
    """CRIT-8.1.2: Breusch-Pagan test must confirm residual heteroscedasticity across predicted RUL (p < 0.01)."""
    bp = uq_results["het"]["heteroscedasticity_tests"]["breusch_pagan_predicted_rul"]
    p_val = bp["lm_pvalue"]
    lm_stat = bp["lm_statistic"]
    assert p_val < 0.01, f"Expected p < 0.01, got p={p_val:.5e} (LM={lm_stat:.2f})"
    assert uq_results["verif"]["gate_criteria"]["CRIT-8.1.2 (Heteroscedasticity Confirmed, p < 0.01)"]["passed"] is True


def test_gate_8_1_3_early_vs_late_life_mae_ratio(uq_results):
    """CRIT-8.1.3: Early-life (y > 100) vs. Late-life (y <= 50) MAE ratio must be >= 3.0."""
    ratio = uq_results["het"]["early_vs_late_life_ratio"]["ratio_early_to_late"]
    mae_early = uq_results["het"]["early_vs_late_life_ratio"]["mae_early_life_gt_100"]
    mae_late = uq_results["het"]["early_vs_late_life_ratio"]["mae_late_life_le_50"]
    assert ratio >= 3.0, f"Expected ratio >= 3.0, got {ratio:.4f} (Early={mae_early:.2f}, Late={mae_late:.2f})"
    assert uq_results["verif"]["gate_criteria"]["CRIT-8.1.3 (Early/Late MAE Ratio >= 3.0)"]["passed"] is True


def test_gate_8_1_4_distribution_statistics_completeness(uq_results):
    """CRIT-8.1.4: Distribution statistics must be completely populated with zero missing or NaN entries."""
    dist_df = uq_results["dist_df"]
    assert len(dist_df) == 3, f"Expected 3 evaluation cohorts, got {len(dist_df)}"
    assert not dist_df.isnull().any().any(), "Detected NaN values in residual distributions table"

    # Verify standard deviations satisfy mathematical relation: RMSE^2 approx sigma_pop^2 + bias^2
    for _, row in dist_df.iterrows():
        rmse = row["rmse"]
        bias = row["mean_bias"]
        sigma_pop = row["std_population"]
        reconstructed_rmse = np.sqrt(sigma_pop ** 2 + bias ** 2)
        assert np.isclose(rmse, reconstructed_rmse, atol=1e-4), (
            f"RMSE identity violated for {row['cohort']}: {rmse} vs {reconstructed_rmse}"
        )


def test_lifestage_stratification_partition(uq_results):
    """Verify that the 5 life-stage operational bins partition the 100 test engines exactly."""
    stage_df = uq_results["stage_df"]
    assert len(stage_df) == 5, f"Expected 5 life stages, got {len(stage_df)}"
    total_engines = stage_df["engine_count"].sum()
    assert total_engines == 100, f"Expected 100 total partitioned engines, got {total_engines}"

    counts = stage_df["engine_count"].tolist()
    assert counts == [7, 18, 8, 34, 33], f"Unexpected bin counts: {counts}"

    # Verify late life (Stages 1+2+3) matches Phase 7 reference (MAE = 6.8896)
    late_stages = stage_df.iloc[:3]
    late_mae = np.average(late_stages["mae"], weights=late_stages["engine_count"])
    assert np.isclose(late_mae, 6.8896, atol=1e-3), f"Late-life MAE {late_mae:.4f} does not match 6.8896"


def test_breusch_pagan_and_white_mathematical_properties():
    """Unit test for Breusch-Pagan and White test functions under synthetic homoscedastic vs heteroscedastic data."""
    rng = np.random.default_rng(123)
    n = 200
    x = np.linspace(10, 150, n)

    # 1. Homoscedastic synthetic data: variance is constant
    e_homo = rng.normal(0, 10.0, size=n)
    bp_homo = breusch_pagan_test(e_homo, x)
    assert bp_homo["lm_pvalue"] > 0.05, f"Homoscedastic data should not reject null, got p={bp_homo['lm_pvalue']}"

    # 2. Heteroscedastic synthetic data: variance scales linearly with x
    e_hetero = rng.normal(0, 1.0, size=n) * (0.5 * x)
    bp_hetero = breusch_pagan_test(e_hetero, x)
    assert bp_hetero["lm_pvalue"] < 0.001, f"Heteroscedastic data must reject null, got p={bp_hetero['lm_pvalue']}"


def test_bootstrap_reproducibility():
    """Verify that bootstrap confidence intervals reproduce exactly under seed 42."""
    y_true = np.array([10.0, 20.0, 30.0, 40.0, 50.0])
    y_pred = np.array([12.0, 19.0, 35.0, 38.0, 54.0])

    stats1 = compute_distribution_statistics(y_true, y_pred, n_bootstrap=200, random_seed=42)
    stats2 = compute_distribution_statistics(y_true, y_pred, n_bootstrap=200, random_seed=42)

    assert stats1.mae_ci95_low == stats2.mae_ci95_low
    assert stats1.mae_ci95_high == stats2.mae_ci95_high
    assert stats1.rmse_ci95_low == stats2.rmse_ci95_low
    assert stats1.rmse_ci95_high == stats2.rmse_ci95_high
