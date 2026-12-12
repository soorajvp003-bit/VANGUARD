# Phase 2 Final Technical Audit

**Audit date:** 2026-11-03  
**Scope:** FD001 data foundation and Phase 2.1 additions. No model training or Phase 3 components were included.

## Method and sources inspected

The audit independently recomputed the seed-42 engine split, training and test RUL labels, and training-fitted scaler transforms from the local raw data. It compared those results with the interim and processed CSVs, checked raw hashes against the acquisition manifest, executed notebooks and the Phase 2.1 analysis script from a fresh Python 3.11 environment, and compared generated-output hashes across the working and fresh environments.

Inspected implementation and verification sources:

- `notebooks/03_data_preprocessing.ipynb` — split, labels, scaler fit/transform, and artifact generation.
- `notebooks/01_dataset_inspection.ipynb` and `notebooks/02_exploratory_data_analysis.ipynb` — now read train/test sensor files without loading the official test-RUL reference.
- `src/vanguard/preprocessing/scaling.py`, `rul.py`, `splitting.py`, and `features.py`.
- `src/vanguard/data/loader.py` and `src/vanguard/data/sequences.py`.
- `scripts/run_phase21_analysis.py`, `scripts/verify_reproducibility.py`, and `scripts/acquire_cmapss_fd001.py`.
- `tests/test_processed_integrity.py`, `tests/test_preprocessing.py`, `tests/test_sequences.py`, and `tests/test_phase21_analysis.py`.
- `data/raw/CMAPSS/manifest.json`, `data/interim/`, `data/processed/`, and generated files under `reports/`.

## Five-point audit results

| Audit | Result | Evidence |
| --- | --- | --- |
| 1. Scaler fitting | **Pass** | Notebook 3 fits StandardScaler and MinMaxScaler on `train_labeled` after the 80/20 engine split, then calls `transform` on train, validation, and test. `FrameScaler` records fit row count and engine IDs. Metadata reports 16,561 fit rows, 80 train engine IDs, and 24 setting/sensor features. Processed-artifact tests independently refit on the expected train partition and compare transformed outputs. |
| 2. Test-RUL isolation | **Pass** | Only Notebook 3's test-label construction and tests that validate it load/consume the official reference. Notebook 1, Notebook 2, and the Phase 2.1 sensor-analysis script load the raw train/test trajectory files directly. The reference is passed to `add_test_rul`; it is not passed to splitting, filtering, feature selection, or scaler fitting. All final test-row labels match the reference. |
| 3. Processed-data integrity | **Pass** | All nine labeled/scaled CSVs have expected row and engine counts, 28 columns, and zero missing cells. IDs, cycles, uncapped/capped RUL are preserved exactly in scaled outputs. Recomputed training, validation, and test RUL labels match interim files; independently transformed feature values match both scaling variants within `1e-12`. Raw archive and extracted-file hashes match the manifest. |
| 4. Clean-environment notebook execution | **Pass** | Created ignored `.venv-phase21`, installed `requirements.txt`, installed the editable package, and registered a local `vanguard` kernel. All three notebooks executed in order with no stored error outputs. `pip check` reported no broken requirements. The non-fatal Windows pyzmq warning appeared in both environments. |
| 5. End-to-end reproducibility | **Pass** | Regenerated notebook and Phase 2.1 analysis outputs from the pinned requirements in the clean environment. `scripts/verify_reproducibility.py --compare` compared 45 artifacts: **45 matched, 0 differences**. The initial comparison found one outlier plot changed because of default unseeded strip-plot jitter; the jitter was disabled, then the complete comparison passed. |

### Processed artifact counts

| Partition | Engines | Rows | RUL min/max |
| --- | ---: | ---: | ---: |
| Training | 80 | 16,561 | 0 / 361 |
| Validation | 20 | 4,070 | 0 / 268 |
| Official test | 100 | 13,096 | 7 / 340 |

Each labeled and scaled file preserves `unit_number`, `time_in_cycles`, the 24 operating-setting/sensor columns, `RUL`, and `RUL_capped`. The official test engine IDs are a separate ID namespace and are not compared to training IDs for leakage; train/validation IDs are disjoint.

Raw checksums independently revalidated on 2026-11-03:

- `CMAPSSData.zip`: `c9c5dec12a945a82e8bb4446589d7fb3cc057b5e5d81fa1a12e25ee9912ad3b2`
- `train_FD001.txt`: `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8`
- `test_FD001.txt`: `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851`
- `RUL_FD001.txt`: `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca`

The machine-readable artifact comparison is `reports/phase21_reproducibility_check.json`; its reference inventory is `reports/phase21_reproducibility_reference.json`.

## Tests and verification commands

- `.venv-phase21\Scripts\python.exe -m pytest -v` — **31 passed**.
- `.venv-phase21\Scripts\python.exe -m compileall -q src scripts tests` — passed.
- `.venv-phase21\Scripts\python.exe -m pip check` — no broken requirements.
- `scripts/acquire_cmapss_fd001.py` — archive CRC and existing extracted-file checks passed; no differing raw files were replaced.
- Three `jupyter nbconvert --execute --inplace` runs with the fresh `vanguard` kernel — passed; notebook JSON contains no error outputs.
- `scripts/run_phase21_analysis.py` — passed and regenerated reports/tables/figures.
- `scripts/verify_reproducibility.py --compare` — 45 artifacts matched exactly.

## Issues found and fixes

1. Notebook 1 previously summarized the official test-RUL reference even though it did not affect modeling. Notebook 1, Notebook 2, and the Phase 2.1 analysis script now read train/test trajectory files without loading that reference. Notebook 3 consumes it only to reconstruct test labels.
2. The first processed-integrity test compared source row indices even though CSVs are intentionally written without indices. The test now resets the expected index; data values were already correct.
3. The first clean-environment artifact comparison found an unseeded visual jitter difference. The strip plot now uses deterministic placement, and the final comparison has zero differences.
4. The Windows Proactor/pyzmq warning reproduces in the fresh environment. With current pyzmq and Tornado versions, the notebook continues successfully via Tornado's selector thread; no unverified event-loop policy change was applied. See [the warning investigation](jupyter_windows_warning.md).

## Remaining limitations

- C-MAPSS is simulated benchmark data. It does not establish physical fault signatures, deployment safety, or real-engine performance.
- The standard files do not provide per-row anomaly/corruption labels; IQR flags cannot be classified as faulty or valid one by one.
- FD002-FD004 were not downloaded or evaluated. Generalization is documented as a future plan only.
- Direct requirements are pinned, while transitive packages are resolved when an environment is created. The clean-environment and hash comparison passed with the versions resolved on the audit date; a complete transitive lock file is not currently maintained.
- NASA Open Data metadata does not specify redistribution terms. No redistribution is assumed.
- No RUL predictor, anomaly model, SHAP workflow, API, dashboard, or Docker deployment was implemented.
