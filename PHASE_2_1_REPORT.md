# VANGUARD — Phase 2.1 Completion and Verification Report

**Phase:** Technical improvements, quality assurance, and final verification  
**Completed:** 2026-11-03  
**Dataset:** NASA C-MAPSS FD001  
**Phase 3:** Not started; awaiting explicit user approval.

## A. Improvements Implemented

- Preserved the original seed-42 80/20 engine-level preprocessing split and added repeated `GroupShuffleSplit` support.
- Added optional, train-fitted constant-feature filtering with recorded fit provenance. The primary processed data remains full-feature.
- Added per-engine and RUL-stage correlation calculations, stage heatmaps, pair scatter plots, and engine-level correlation distributions.
- Added pooled-IQR outlier summaries by sensor, degradation stage, and engine, plus retained flagged-row details and figures.
- Added a leakage-safe sequence data utility and partition-aware train/validation wrapper. No sequence model was introduced.
- Investigated the Windows Jupyter pyzmq warning and documented the current non-fatal behavior.
- Added an artifact hash recorder/comparator and independently audited raw, intermediate, and processed data.

Key additions and updates include:

- `src/vanguard/analysis/correlations.py`, `src/vanguard/analysis/outliers.py`, `src/vanguard/data/sequences.py`.
- `src/vanguard/preprocessing/features.py`, `scaling.py`, and `splitting.py`.
- `scripts/run_phase21_analysis.py`, `scripts/verify_reproducibility.py`.
- `tests/test_phase21_analysis.py`, `tests/test_sequences.py`, `tests/test_processed_integrity.py`, and expanded preprocessing tests.
- `docs/sensor_correlation_analysis.md`, `outlier_analysis.md`, `jupyter_windows_warning.md`, `dataset_generalization_strategy.md`, `sequence_generation_design.md`, and `phase2_final_audit.md`.
- Updated `README.md`, `DEVELOPMENT_ROADMAP.md`, `docs/preprocessing_report.md`, and a cross-reference in the historical `PHASE_2_REPORT.md`.

## B. Validation Improvements

The existing baseline remains unchanged: `train_test_split` over sorted engine IDs, validation fraction 0.20, seed 42, 80 training engines/16,561 rows, and 20 validation engines/4,070 rows. Train/validation overlap is zero.

The new `repeated_engine_splits` utility accepts a validation fraction, split count, a root seed or explicit seeds, and produces deterministic complete-engine partitions. Five repeats were generated with root seed 42; all five have 80 train engines, 20 validation engines, and zero overlap. The exact derived seeds and all train/validation engine IDs are saved in `reports/repeated_split_report.json`; the comparison is in `reports/repeated_split_report.md`. The official test set is excluded from all split generation.

## C. Sensor Investigation

The six previously identified constant channels are each represented by one unique value in both the 100-engine training file and official test file: `sensor_1`, `sensor_5`, `sensor_10`, `sensor_16`, `sensor_18`, and `sensor_19`. Small nonzero standard deviations for sensors 5 and 16 are floating-point roundoff; their unique-value count is still one. StandardScaler and MinMaxScaler map each constant channel to a single value (zero) in train and test, so scaling adds no within-channel information.

The optional `ConstantFeatureFilter` learns constants from the baseline's 80 training engines and records fit rows, IDs, candidate features, and removed columns. It supports a disabled configuration that keeps all features. No constant feature was removed from the main processed CSVs.

The pooled sensor 9/14 correlation of 0.963 does not hold uniformly within engines: its per-engine median is 0.743, with range -0.092 to 0.992; 96% of engines are positive. Its per-engine stage median rises from 0.093 early to 0.728 late. Sensor 11/12 has a per-engine median of -0.799 and is negative in all complete trajectories; its per-engine median is -0.060 early and -0.729 late. Sensor 4/11 and sensor 8/13 were also examined. These changes show that pooled correlation alone does not establish redundancy; no correlated channel was removed. Full results and figures are documented in `docs/sensor_correlation_analysis.md`.

## D. Outlier Analysis

The original pooled 1.5-IQR counts were reproduced: sensor 9 has 1,686 flags (8.17% of rows) and sensor 14 has 1,543 (7.48%). Of those, 1,683 sensor 9 flags and 1,540 sensor 14 flags fall in the relative late-life band. Flags for these sensors are distributed across 50 and 51 engines respectively, with maxima of 76 and 72 rows in one engine. Sensor 6 also has 406 IQR flags despite an IQR of zero at its quartiles, illustrating that the rule can flag distribution shape rather than data corruption.

The raw/schema checks found no missing values, duplicate engine-cycle keys, or hash changes. No per-reading anomaly/corruption ground truth is available, so the IQR flags remain statistical review candidates. No observations were removed or altered. See `docs/outlier_analysis.md` and `reports/tables/phase21_iqr_*`.

## E. Environment Investigation

The warning reproduced in both the original and fresh Windows environments during notebook execution. Versions were Python 3.11.9, JupyterLab 4.6.5, ipykernel 6.31.0, pyzmq 27.2.0, and Tornado 6.6. At review time pyzmq 27.2.0 was the latest available version. Pinned project dependencies were not upgraded.

The warning reports that the Proactor event loop lacks `add_reader`; pyzmq uses Tornado's selector-thread fallback. All notebooks still executed with no cell errors and produced matching outputs. The safe project workaround is to retain this working configuration and accept the warning; no global event-loop policy change or suppression was added. See `docs/jupyter_windows_warning.md`.

## F. Dataset Generalization

FD001 has one operating condition and one modeled fault mode (HPC degradation), so it does not test regime shifts or multiple fault modes. NASA's catalog lists FD002 as six conditions/one mode, FD003 as one condition/two modes (HPC and fan), and FD004 as six conditions/two modes. Their training/test engine counts are respectively 260/259, 100/100, and 248/249, compared with FD001's 100/100. FD002 is recommended as the first future extension, followed by FD003 and then FD004. No additional data were downloaded and no generalization performance is claimed. Source links and the future protocol are in `docs/dataset_generalization_strategy.md`.

## G. Sequence Generation Readiness

`generate_sequences` supports configurable window size, prediction horizon, and stride. It sorts and validates contiguous cycles within each engine, builds windows independently by engine, records input and target cycle/RUL metadata, and rejects IDs/cycles/targets as features. `generate_train_validation_sequences` first verifies disjoint engine IDs and generates each partition independently. Positive horizons target a later RUL row without exposing its sensor values to the input window. The official test partition remains separate.

The utility has no model-training code and is not used in the current preprocessing outputs. Sequence tests cover engine boundaries, chronology, horizon alignment, target exclusion, cycle gaps, and train/validation disjointness. See `docs/sequence_generation_design.md`.

## H. Independent Audit

All five audits passed:

1. **Scaler fitting:** Both fitted scalers use only the 80 baseline training engines and 24 feature columns. Metadata records 16,561 fit rows and the exact training engine IDs. Validation/test are transformed with the fitted objects.
2. **Test-RUL isolation:** Current inspection and EDA notebooks and Phase 2.1 analysis do not load the official reference. Notebook 3 uses it only in `add_test_rul`; it is not used by splitting, feature filtering, or scaler fitting. Final-cycle labels match all official test references.
3. **Processed data:** Nine labeled/scaled CSVs have the expected row/engine counts, 28 columns, and zero missing cells. IDs, cycles, RUL, and capped RUL are preserved. Independent label reconstruction and scaler transformation matched the saved files. Raw archive and three extracted-file SHA-256 values match the acquisition manifest.
4. **Clean environment:** A separate ignored `.venv-phase21` was built from `requirements.txt`, the editable project was installed, and the local `vanguard` kernel was registered. All three notebooks executed without stored cell errors; `pip check` was clean.
5. **Reproducibility:** Notebook and Phase 2.1 outputs were regenerated from the fresh environment. All 45 compared generated artifacts matched byte-for-byte. An initial unseeded plot-jitter difference was fixed before the final comparison.

The audit methodology, files inspected, checksums, issue log, and limitations are in `docs/phase2_final_audit.md`. Machine-readable comparison results are in `reports/phase21_reproducibility_check.json`.

## I. Test Summary

- `pytest -v` in the clean environment: **31 passed, 0 failed**.
- `compileall` for `src`, `scripts`, and `tests`: passed.
- `pip check`: no broken requirements.
- Dataset acquisition/integrity helper: outer/inner ZIP checks and raw file hashes passed; no raw file was replaced.
- Notebook execution: all three notebooks passed in both environments; no stored cell errors. The documented pyzmq warning remains non-fatal.
- Output verification: 45 artifacts compared, zero differences.

## J. Phase Status

| Phase 2.1 task | Status |
| --- | --- |
| Repeated engine-level validation support and split reports | **Completed** |
| Constant sensor audit and optional filter | **Completed** |
| Per-engine and RUL-stage sensor correlation analysis | **Completed** |
| IQR outlier analysis by stage and engine | **Completed** |
| Windows pyzmq warning investigation | **Completed** — warning persists; working fallback is documented |
| FD001-FD004 generalization strategy | **Completed** |
| Leakage-safe sequence utility and tests | **Completed** |
| Independent five-point audit | **Completed** |
| Automated tests and clean-environment verification | **Completed** |
| Documentation and reproducibility report | **Completed** |
| Dataset redistribution license verification | **Partially completed** — NASA portal metadata does not specify a license; no redistribution is assumed |
| Phase 3 models, anomaly detection, SHAP, API, dashboard, and Docker | **Pending explicit user approval; not started** |

**Phase 2.1 is complete and ready for review. No model training was performed.**
