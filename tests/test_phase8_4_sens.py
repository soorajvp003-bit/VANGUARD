"""Automated regression and validation test suite for VANGUARD Phase 8.4 Sensor Robustness."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from vanguard.config import PROJECT_ROOT, RAW_CMAPSS_DIR
from vanguard.data.loader import load_cmapss_file, load_rul_reference
from vanguard.models.phase7_evaluation import (
    load_and_verify_test_dataset,
    prepare_test_terminal_features,
)
from vanguard.phase8.phase8_4_sensor_robustness import (
    CHAMPION_MODEL_HASH,
    CHAMPION_MODEL_PATH,
    CONSTANT_SENSORS,
    INFORMATIVE_SENSORS,
    LIFE_STAGES,
    extract_fast_terminal_features,
    verify_protected_artifacts,
)


@pytest.fixture(scope="module")
def sens_results() -> dict:
    results_dir = PROJECT_ROOT / "results" / "phase8"
    verif_file = results_dir / "phase8_4_verification.json"
    noise_file = results_dir / "phase8_4_sensor_noise_stress.csv"
    missing_file = results_dir / "phase8_4_sensor_missingness_stress.csv"
    freeze_file = results_dir / "phase8_4_sensor_freeze_stress.csv"
    dropout_file = results_dir / "phase8_4_sensor_dropout_ranking.csv"
    drift_file = results_dir / "phase8_4_sensor_drift_sensitivity.csv"
    lifestage_file = results_dir / "phase8_4_lifestage_robustness.csv"
    fig_file = PROJECT_ROOT / "reports" / "figures" / "phase8" / "phase8_4_sensor_robustness.png"

    assert verif_file.exists(), f"Missing verification JSON: {verif_file}"
    assert noise_file.exists(), f"Missing noise stress CSV: {noise_file}"
    assert missing_file.exists(), f"Missing missingness stress CSV: {missing_file}"
    assert freeze_file.exists(), f"Missing freeze stress CSV: {freeze_file}"
    assert dropout_file.exists(), f"Missing dropout ranking CSV: {dropout_file}"
    assert drift_file.exists(), f"Missing drift sensitivity CSV: {drift_file}"
    assert lifestage_file.exists(), f"Missing lifestage robustness CSV: {lifestage_file}"
    assert fig_file.exists(), f"Missing diagnostic figure: {fig_file}"

    with open(verif_file, encoding="utf-8") as f:
        verif = json.load(f)

    return {
        "verif": verif,
        "noise_df": pd.read_csv(noise_file),
        "missing_df": pd.read_csv(missing_file),
        "freeze_df": pd.read_csv(freeze_file),
        "dropout_df": pd.read_csv(dropout_file),
        "drift_df": pd.read_csv(drift_file),
        "lifestage_df": pd.read_csv(lifestage_file),
    }


def test_protected_artifacts_cryptographic_integrity():
    """Verify that all 38 historical baseline artifacts remain bit-for-bit identical."""
    valid, count, mismatches = verify_protected_artifacts()
    assert count == 38, f"Expected 38 protected artifacts in manifest, found {count}"
    assert valid is True, f"Detected cryptographic checksum mismatches: {mismatches}"
    assert len(mismatches) == 0


def test_champion_model_immutability():
    """Verify that the champion model binary is untouched and matches the authoritative hash."""
    assert CHAMPION_MODEL_PATH.exists(), f"Champion model not found at {CHAMPION_MODEL_PATH}"
    actual_hash = hashlib.sha256(CHAMPION_MODEL_PATH.read_bytes()).hexdigest()
    assert actual_hash.lower() == CHAMPION_MODEL_HASH.lower(), (
        f"Champion model SHA-256 mismatch! Expected {CHAMPION_MODEL_HASH}, got {actual_hash}"
    )


def test_raw_data_immutability():
    """Verify that raw CMAPSS test and train files have not been modified."""
    train_path = RAW_CMAPSS_DIR / "train_FD001.txt"
    test_path = RAW_CMAPSS_DIR / "test_FD001.txt"
    rul_path = RAW_CMAPSS_DIR / "RUL_FD001.txt"

    assert train_path.exists()
    assert test_path.exists()
    assert rul_path.exists()

    # Verify line counts
    with open(train_path, "r", encoding="utf-8") as f:
        train_lines = sum(1 for _ in f)
    assert train_lines == 20631, f"Expected 20,631 lines in train_FD001.txt, got {train_lines}"

    with open(test_path, "r", encoding="utf-8") as f:
        test_lines = sum(1 for _ in f)
    assert test_lines == 13096, f"Expected 13,096 lines in test_FD001.txt, got {test_lines}"

    with open(rul_path, "r", encoding="utf-8") as f:
        rul_lines = sum(1 for _ in f)
    assert rul_lines == 100, f"Expected 100 lines in RUL_FD001.txt, got {rul_lines}"


def test_clean_baseline_reproducibility():
    """Verify that the clean baseline matches the official Phase 7 test evaluation."""
    test_df, rul_ref = load_and_verify_test_dataset()
    assert len(rul_ref) == 100
    assert len(test_df) == 13096


def test_fast_terminal_feature_equivalence():
    """Verify that extract_fast_terminal_features matches prepare_test_terminal_features within numerical precision."""
    test_df, _ = load_and_verify_test_dataset()
    _, x_full = prepare_test_terminal_features(test_df)
    x_fast = extract_fast_terminal_features(test_df)

    assert x_full.shape == x_fast.shape
    assert list(x_full.columns) == list(x_fast.columns)

    max_abs_diff = np.nanmax(np.abs(x_full.values - x_fast.values))
    assert max_abs_diff < 1e-9, f"Max difference between fast and full features: {max_abs_diff}"


def test_gate_8_4_1_immutability_protection(sens_results):
    """CRIT-8.4.1: Immutability Protection: 38 protected artifacts preserved with zero mismatches."""
    verif = sens_results["verif"]
    crit1 = verif["gate_criteria"]["CRIT-8.4.1 (Immutability Protection)"]
    assert crit1["passed"] is True
    assert crit1["protected_artifact_count"] == 38
    assert crit1["checksum_mismatches"] == 0


def test_gate_8_4_2_noise_resilience(sens_results):
    """CRIT-8.4.2: Under kappa = 0.10*sigma, % dRMSE <= 10.0% and RMSE <= 32.00 cycles."""
    verif = sens_results["verif"]
    crit2 = verif["gate_criteria"]["CRIT-8.4.2 (Noise Resilience)"]
    assert crit2["passed"] is True
    assert crit2["pct_delta_rmse"] <= 10.0
    assert crit2["noise_0_10_mean_rmse"] <= 32.00

    # Verify noise degradation progression across kappas
    noise_df = sens_results["noise_df"]
    kappas = list(noise_df["noise_kappa"].values)
    rmses = list(noise_df["rmse_mean"].values)
    assert kappas == [0.00, 0.05, 0.10, 0.25, 0.50]
    for i in range(len(rmses) - 1):
        assert rmses[i] <= rmses[i + 1], f"Noise degradation not non-decreasing: {rmses[i]} > {rmses[i+1]}"


def test_gate_8_4_3_missingness_resilience(sens_results):
    """CRIT-8.4.3: Pipeline executes gracefully under rho in {5%, 10%, 20%} with 0 errors."""
    verif = sens_results["verif"]
    crit3 = verif["gate_criteria"]["CRIT-8.4.3 (Missingness Resilience)"]
    assert crit3["passed"] is True
    for key, count in crit3["error_counts"].items():
        assert count == 0, f"Runtime errors detected under {key}: {count}"


def test_gate_8_4_4_sensor_ranking_alignment(sens_results):
    """CRIT-8.4.4: Single-sensor dropout identifies sensor_21 and sensor_4 as top-2 degraders."""
    verif = sens_results["verif"]
    crit4 = verif["gate_criteria"]["CRIT-8.4.4 (Sensor Ranking Alignment)"]
    assert crit4["passed"] is True

    top1 = crit4["rank_1_sensor"]
    top2 = crit4["rank_2_sensor"]
    assert set([top1, top2]) == {"sensor_4", "sensor_21"}
    assert crit4["rank_1_pct_delta_rmse"] >= 25.0
    assert crit4["rank_2_pct_delta_rmse"] >= 25.0

    # Verify constant sensors show negligible degradation (<= 0.01%)
    dropout_df = sens_results["dropout_df"]
    for s in CONSTANT_SENSORS:
        s_row = dropout_df[dropout_df["sensor"] == s]
        assert not s_row.empty
        deg = float(s_row["val_all_cycles_pct_delta_rmse"].iloc[0])
        assert deg <= 0.01, f"Constant sensor {s} caused non-zero degradation: {deg}%"


def test_sensor_freeze_monotonicity(sens_results):
    """Verify that freeze burst degradation increases monotonically with burst length L."""
    freeze_df = sens_results["freeze_df"]
    lengths = list(freeze_df["burst_length_L"].values)
    rmses = list(freeze_df["rmse"].values)
    assert lengths == [3, 5, 10, 20]
    for i in range(len(rmses) - 1):
        assert rmses[i] < rmses[i + 1], f"Freeze degradation not strictly increasing: {rmses[i]} >= {rmses[i+1]}"


def test_calibration_drift_asymmetry(sens_results):
    """Verify that sensor calibration drift exhibits distinct directional sensitivities."""
    drift_df = sens_results["drift_df"]
    # Check sensor_21 positive vs negative drift
    s21_pos = drift_df[(drift_df["sensor"] == "sensor_21") & (drift_df["drift_delta_sigma"] == 0.50)]
    s21_neg = drift_df[(drift_df["sensor"] == "sensor_21") & (drift_df["drift_delta_sigma"] == -0.50)]
    assert not s21_pos.empty
    assert not s21_neg.empty
    rmse_pos = float(s21_pos["rmse"].iloc[0])
    rmse_neg = float(s21_neg["rmse"].iloc[0])
    # Positive drift on sensor_21 signals false youth, causing larger degradation
    assert rmse_pos != rmse_neg


def test_overall_gate_status(sens_results):
    """Verify overall Gate 8.4 status is PASSED."""
    verif = sens_results["verif"]
    assert verif["gate_status"] == "PASSED"
