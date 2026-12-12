# VANGUARD Phase 8.0 — Artifact Preservation & Immutability Policy

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 8.0 (Experimental Protocol Design & Preregistration)  
**Date:** November 5, 2026  
**Auditor / Lead Scientist:** Senior Machine Learning Research Scientist, Cryptographic Validation Engineer & Research Auditor  

---

## 1. Objective and Scope

This policy establishes the formal cryptographic preservation rules and repository immutability constraints governing **Phase 8 (Uncertainty Quantification, Prediction Interval Estimation, Calibration Analysis, Sensor Robustness, Engine Life-stage Robustness, Failure Risk Analysis, and Final Reliability Evaluation)**.

Phase 7 officially concluded with Phase 7.1.3 cryptographic certification, verifying that all 38 core project artifacts remain identical to their historical baselines. Phase 8 operates under strict isolation: **historical artifacts are read-only**, and all Phase 8 outputs are quarantined in designated Phase 8 namespaces.

---

## 2. Protected Historical Artifacts (Phases 1–7)

A total of **38 protected artifacts** spanning Phases 1 through 7 are permanently frozen under strict cryptographic immutability. No process, script, agent, or manual action in Phase 8 is permitted to write, overwrite, modify, move, or delete any of these files.

### 2.1 Protected Artifact Inventory

The protected inventory encompasses:

1. **Raw C-MAPSS FD001 Benchmark Data**:
   * `data/raw/CMAPSS/train_FD001.txt`
   * `data/raw/CMAPSS/test_FD001.txt`
   * `data/raw/CMAPSS/RUL_FD001.txt`
   * `data/raw/CMAPSS/readme.txt`
2. **Phase 2 Development Splits & Feature Matrices**:
   * `data/processed/train_features.parquet`
   * `data/processed/val_features.parquet`
   * `data/processed/test_features.parquet`
   * `data/processed/split_manifest.json`
3. **Phase 6 Benchmark Models, Artifacts & Metrics**:
   * `models/phase6/` (all XGBoost, LightGBM, Random Forest baseline pipelines and feature metadata)
   * `reports/tables/phase6_metrics.csv`
   * `reports/tables/phase6_predictions.csv`
   * `reports/tables/phase6_cv_fold_manifest.csv`
   * `reports/phase6/` (all Phase 6 audit reports and technical summaries)
4. **Phase 7 Final Champion Pipeline & Verification Manifests**:
   * `models/phase7/final_xgboost_pipeline.joblib` (SHA-256: `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce`)
   * `models/phase7/feature_names.json`
   * `models/phase7/training_manifest.json`
   * `reports/phase7/` (all Phase 7 reports, summaries, and verification tables)
   * `reports/phase7_1/` (all Phase 7.1/7.1.2 audit reconciliation reports, tables, and scripts)
   * `reports/phase7_1/preservation_manifest_phase7_1_2.csv`
   * `reports/phase7_1/phase7_1_3_cryptographic_reconciliation.md`

---

## 3. Mandatory Immutability Rules

The execution of any Phase 8 subphase must adhere to the following four inviolable rules:

### Rule 1: Zero Overwrite of Historical Models
The champion model `models/phase7/final_xgboost_pipeline.joblib` must never be refitted, fine-tuned, re-serialized, or modified. Phase 8 performs inference and residual analysis using this frozen pipeline.

### Rule 2: In-Memory Sensor Perturbations Only
In Experiment 8.4 (Sensor Robustness & Fault Tolerance), synthetic sensor corruption (Gaussian noise, missing values, consecutive freezes, single-sensor dropouts, calibration drift) must be applied **strictly in memory** on deep copies of the test data. The physical files `data/raw/CMAPSS/test_FD001.txt` and `data/processed/test_features.parquet` must never be touched, modified, or replaced.

### Rule 3: Isolated Directory Namespace for Phase 8 Artifacts
All newly generated scripts, outputs, tables, calibration models, and figures created during Phase 8 must reside strictly within dedicated Phase 8 directories:
* `src/vanguard/phase8/` (source code and execution scripts)
* `reports/phase8/` (protocol documents, audit reports, markdown deliverables)
* `results/phase8/` (tabular metrics, coverage tables, stress-test result grids)
* `models/phase8/auxiliary/` (auxiliary calibration artifacts, conformal score arrays, quantile calibrators)
* `reports/figures/phase8/` (visualizations, calibration curves, interval plots, sensitivity heatmaps)

### Rule 4: Mandatory Cryptographic Verification Pre- and Post-Run
Before starting any experimental script and immediately after its completion, the automated verification script:
```powershell
python scripts/verify_phase7_1_2.py
```
must be executed. If any checksum mismatch or missing protected file is detected, execution must halt immediately, and the anomaly must be logged and reconciled before proceeding.

---

## 4. Phase 8 Directory Architecture

```
VANGUARD/
├── data/
│   ├── raw/CMAPSS/               [PROTECTED / READ-ONLY]
│   └── processed/                [PROTECTED / READ-ONLY]
├── models/
│   ├── phase6/                   [PROTECTED / READ-ONLY]
│   ├── phase7/                   [PROTECTED / READ-ONLY]
│   └── phase8/
│       └── auxiliary/            [NEW: Auxiliary calibration models & conformal residuals]
├── reports/
│   ├── phase6/                   [PROTECTED / READ-ONLY]
│   ├── phase7/                   [PROTECTED / READ-ONLY]
│   ├── phase7_1/                 [PROTECTED / READ-ONLY]
│   ├── figures/phase8/           [NEW: Phase 8 plots, calibration curves & diagrams]
│   └── phase8/                   [NEW: Phase 8 protocols, audits, and final certification]
├── results/
│   └── phase8/                   [NEW: Tabular CSVs, sensitivity grids, and metric records]
└── src/vanguard/
    ├── phase8/                   [NEW: Phase 8 modular Python modules and test harnesses]
    └── ...                       [EXISTING / FROZEN]
```

---

## 5. Phase 8 Artifact Registry Schema

Upon completion of Phase 8, all newly created artifacts will be registered in `reports/phase8/phase8_artifact_manifest.csv` using the standard schema:

| Column Header | Data Type | Description |
| :--- | :--- | :--- |
| `artifact_id` | String | Unique identifier (e.g., `ART-8.2-01`) |
| `relative_path` | String | Repository-relative path with forward slashes (e.g., `results/phase8/phase8_2_prediction_intervals.csv`) |
| `file_type` | String | MIME / File category (`CSV`, `Markdown`, `Joblib`, `PNG`, `JSON`) |
| `sha256` | String | 64-character hexadecimal SHA-256 cryptographic hash |
| `byte_size` | Integer | Exact file size in bytes |
| `generating_subphase`| String | Subphase responsible (`Phase 8.1`, `Phase 8.2`, etc.) |
| `generating_script`  | String | Path to execution script producing the artifact |
| `description` | String | Detailed description of content and role |
| `is_auxiliary` | Boolean | `True` for auxiliary models/quantiles; `False` for final reports/tables |

---

## 6. Execution Protocol for Subphase Certification

Prior to declaring any subphase complete:
1. All generated data files must be verified for numeric integrity (no `NaN`, no infinite values, bounded ranges).
2. All figures must be exported at 300 DPI in PNG format to `reports/figures/phase8/`.
3. The cryptographic verification script `scripts/verify_phase7_1_2.py` must report `38 of 38 verified, 0 mismatches`.
4. The test suite `pytest tests/` must report all passing tests.
5. All newly created files must be appended to the live Phase 8 manifest.
