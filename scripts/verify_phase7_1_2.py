"""Phase 7.1.2 Automated Verification Script.

Checks completeness of reports, result tables, metric reconciliations,
and verifies cryptographic preservation of all 38 historical artifacts.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def verify_phase7_1_2() -> bool:
    print("=" * 70)
    print("VANGUARD PHASE 7.1.2 VERIFICATION AUDIT")
    print("=" * 70)

    reports_dir = PROJECT_ROOT / "reports" / "phase7_1_2"
    results_dir = PROJECT_ROOT / "results" / "phase7_1_2"

    # 1. Check reports
    required_reports = [
        "phase7_1_2_permutation_provenance.md",
        "phase7_1_2_life_stage_reconciliation.md",
        "phase7_1_2_shap_verification.md",
        "phase7_1_2_artifact_integrity.md",
        "phase7_1_2_evaluation_comparability_corrected.md",
        "phase7_1_2_final_research_certification.md",
    ]

    print("\n[Check 1/5] Checking Required Reports in reports/phase7_1_2/...")
    missing_reports = [r for r in required_reports if not (reports_dir / r).exists()]
    if missing_reports:
        print(f"  FAILED: Missing reports: {missing_reports}")
        return False
    print(f"  -> All {len(required_reports)} reports present.")

    # 2. Check result tables
    required_results = [
        "phase7_1_2_permutation_importance.csv",
        "phase7_1_2_permutation_comparison.csv",
        "phase7_1_2_life_stage_metrics.csv",
        "phase7_1_2_prediction_integrity_check.csv",
        "phase7_1_2_shap_feature_audit.csv",
        "phase7_1_2_verification.json",
    ]

    print("\n[Check 2/5] Checking Required Tables in results/phase7_1_2/...")
    missing_results = [r for r in required_results if not (results_dir / r).exists()]
    if missing_results:
        print(f"  FAILED: Missing result files: {missing_results}")
        return False
    print(f"  -> All {len(required_results)} result artifacts present.")

    # 3. Check stage-wise metrics
    print("\n[Check 3/5] Verifying Stage-Wise Metrics...")
    stage_df = pd.read_csv(results_dir / "phase7_1_2_life_stage_metrics.csv")
    late_life = stage_df.loc[stage_df["life_stage"].str.startswith("Late life")].iloc[0]
    if late_life["engine_count"] != 33:
        print(f"  FAILED: Late life engine count expected 33, got {late_life['engine_count']}")
        return False
    if abs(late_life["mae"] - 6.889642) > 1e-4:
        print(f"  FAILED: Late life MAE expected 6.889642, got {late_life['mae']}")
        return False
    print(f"  -> Late life metrics verified: N=33, MAE={late_life['mae']:.4f}, Median AE={late_life['median_absolute_error']:.4f}")

    # 4. Check held-out permutation importance
    print("\n[Check 4/5] Verifying Held-Out Permutation Importance...")
    heldout_df = pd.read_csv(results_dir / "phase7_1_2_permutation_importance.csv")
    if len(heldout_df) != 150:
        print(f"  FAILED: Predictor count expected 150, got {len(heldout_df)}")
        return False
    top_feature = heldout_df.iloc[0]["feature"]
    if top_feature != "sensor_21__rolling_mean__w10":
        print(f"  FAILED: Top feature expected 'sensor_21__rolling_mean__w10', got {top_feature}")
        return False
    print(f"  -> Held-out permutation importance verified: 150 predictors, Top feature={top_feature} (+{heldout_df.iloc[0]['rmse_increase_mean_row']:.3f} c)")

    # 5. Check artifact preservation
    print("\n[Check 5/5] Checking Cryptographic Artifact Preservation (38 files)...")
    manifest_path = reports_dir / "preservation_manifest_phase7_1_2.csv"
    if not manifest_path.exists():
        print(f"  FAILED: Manifest missing: {manifest_path}")
        return False
    manifest = pd.read_csv(manifest_path)
    if len(manifest) != 38:
        print(f"  FAILED: Expected 38 protected files in manifest, got {len(manifest)}")
        return False
    mismatches = 0
    for _, row in manifest.iterrows():
        fpath = PROJECT_ROOT / row["path"]
        if not fpath.exists():
            print(f"  FAILED: Missing file: {row['path']}")
            mismatches += 1
            continue
        h = hashlib.sha256(fpath.read_bytes()).hexdigest()
        if h != row["sha256"]:
            print(f"  FAILED: Checksum mismatch for {row['path']}")
            mismatches += 1
    if mismatches > 0:
        print(f"  FAILED: {mismatches} checksum mismatches detected.")
        return False
    print(f"  -> All 38 protected artifacts cryptographically verified with 0 mismatches.")

    print("\n" + "=" * 70)
    print("PHASE 7.1.2 VERIFICATION RESULT: PASS")
    print("=" * 70)
    return True


if __name__ == "__main__":
    success = verify_phase7_1_2()
    sys.exit(0 if success else 1)
