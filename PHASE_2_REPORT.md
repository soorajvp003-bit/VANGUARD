# VANGUARD Phase 2 Completion Report

**Phase:** Environment Setup, Dataset Acquisition, EDA, and Data Preparation  
**Completed:** 2026-11-03  
**Dataset:** NASA C-MAPSS FD001  
**Model training:** Not performed; remains out of scope until Phase 3.

**Post-review note:** Phase 2.1 adds technical improvements and independent verification while preserving this historical Phase 2 record. See [PHASE_2_1_REPORT.md](PHASE_2_1_REPORT.md) for current audit evidence and regenerated artifact checks.

## A. Implementation summary

Phase 2 established an isolated, reproducible Python data workspace; acquired and validated FD001; implemented reusable data and preprocessing components; executed the inspection, EDA, and preprocessing notebooks; generated reports/figures; and added automated tests.

The repository now contains:

- `src/vanguard/`: shared configuration, C-MAPSS loading and validation, data-quality summaries, RUL construction, engine-level splitting, configurable scaling, feature investigation, and plots.
- `scripts/acquire_cmapss_fd001.py`: safe acquisition/extraction of the official NASA archive. It validates nested ZIP files and refuses to replace differing files.
- `notebooks/01_dataset_inspection.ipynb`, `02_exploratory_data_analysis.ipynb`, and `03_data_preprocessing.ipynb`.
- `tests/`: loader, schema, quality checks, RUL, scaling, split, and raw-file integrity coverage.
- `docs/`: dataset, EDA, and preprocessing reports; `reports/` contains generated figures, tables, inspection, and split reports.
- `requirements.txt`, `pyproject.toml`, `.gitignore`, and the project README.
- A project-local Git repository. Raw/interim/processed data and `.venv` are ignored by Git.

Python 3.11.9 was used. Verified direct dependency versions are NumPy 2.4.6, pandas 3.1.0, scikit-learn 1.9.1, Matplotlib 3.11.2, Seaborn 0.13.2, JupyterLab 4.6.5, ipykernel 6.31.0, and pytest 9.2.0. `pip check` reports no broken requirements.

## B. Dataset summary

The official NASA PCoE ZIP was downloaded on 2026-11-03. Its nested ZIP integrity checks passed. The original outer archive remains at `data/raw/CMAPSS/CMAPSSData.zip`; only the requested FD001 files were extracted.

| Split | Engines | Observations | Sensors | Trajectory length (min / median / max) |
| --- | ---: | ---: | ---: | --- |
| Train | 100 | 20,631 | 21 | 128 / 199 / 362 cycles |
| Test | 100 | 13,096 | 21 | 31 / 133.5 / 303 cycles |

Both files have the expected 26 numeric columns, with zero missing cells, zero exact duplicate rows, and zero duplicate engine/cycle keys. Engine cycles are positive, contiguous within each trajectory, and begin at cycle 1. Six sensors are constant in FD001: `sensor_1`, `sensor_5`, `sensor_10`, `sensor_16`, `sensor_18`, and `sensor_19`. `op_setting_3` is constant at 100 in training.

SHA-256 values for the outer archive and extracted files are in [dataset documentation](docs/dataset_documentation.md) and the local ignored `data/raw/CMAPSS/manifest.json`. NASA Open Data Portal metadata does not specify the archive license; redistribution terms remain unverified.

## C. EDA findings

The EDA used the run-to-failure training engines. For each engine it compared the first and last 20% of cycle observations. Median late-minus-early sensor means include:

- Increases: `sensor_3` +10.895 and `sensor_4` +18.371, with the same direction in all 100 engines. `sensor_9` increases by +15.267 at the median, with an upward direction in 71% of engines.
- Decreases: `sensor_7` -1.733, `sensor_12` -1.475, `sensor_20` -0.339, and `sensor_21` -0.207, with the same downward direction in all 100 engines.
- Highest pooled absolute Pearson correlation: `sensor_9` with `sensor_14` at 0.963; `sensor_11` with `sensor_12` is -0.847. Correlation was not used to remove features.
- Under the descriptive pooled 1.5-IQR rule, `sensor_9` has 1,686 flagged rows (8.2%) and `sensor_14` has 1,543 (7.5%). No rows were removed.

These are exploratory patterns in simulated trajectories, not confirmed physical fault signatures or online alarm rules. Sensor units are not specified in the source readme.

Generated figures under `reports/figures/`:

- `fd001_trajectory_lengths.png`
- `fd001_sensor_distributions.png`
- `fd001_operating_setting_distributions.png`
- `fd001_sensor_correlation.png`
- `fd001_representative_sensor_trajectories.png`
- `fd001_early_late_sensor_comparison.png`

Sensor variability, trend, pooled correlation, and outlier tables are under `reports/tables/`.

## D. Preprocessing summary

- Training RUL is `max(engine cycle) - current cycle`; the observed target range is 0–361 cycles.
- Test RUL is reconstructed as `last observed cycle + official final-cycle RUL - current cycle`. Every reconstructed test engine's final-row value matches its official reference. The reference has 100 values, ranging from 7 to 145 cycles.
- Optional capping at 125 cycles adds `RUL_capped` while preserving uncapped `RUL`; the cap is a comparison setting, not a selected modeling target.
- The seed-42, 20% validation split is made by engine before preprocessing. Train has 80 engines/16,561 rows; validation has 20 engines/4,070 rows. There are zero shared engine IDs between those two partitions.
- NASA restarts `unit_number` independently in the train and test files. Reused numeric IDs therefore do not indicate the same engine; official test trajectories and their RUL reference remain a separate dataset.
- `FrameScaler` supports no scaling, StandardScaler, and MinMaxScaler. Standard and MinMax variants were fitted on the 24 setting/sensor feature columns from training engines only, then applied without refitting to validation and test. IDs, cycles, and RUL columns are retained.
- No sensor selection or outlier removal was applied. All 21 sensor channels remain available for future experiments.

Processed CSVs and fitted scaler parameters are under ignored `data/interim/` and `data/processed/`. The complete grouped split report is at `reports/split_report.json` and `reports/split_report.md`.

## E. Leakage prevention

- Validation membership is assigned by unique engine ID before target labeling or scaling. No engine occurs in both training and validation.
- The official test file is not used for feature selection, validation, or scaler fitting. Its RUL reference is used only to reconstruct the test labels.
- Scaler metadata records the training-only feature fit; tests verify held-out values are transformed using those parameters.
- Source hashes were verified before and after processing; an automated test checks that loading does not change raw training bytes.
- No future-window features or model fitting were introduced in Phase 2.

## F. Testing and verification

- `pytest -v`: **22 passed**.
- All three notebooks executed with the project `vanguard` kernel and contain no stored cell errors.
- Python `compileall`: passed.
- `pip check`: no broken requirements.
- Raw archive and all three extracted file hashes match the acquisition manifest.
- Processed artifact manifest lists 11 generated artifacts and their hashes.
- JupyterLab 4.6.5 and the project-local `vanguard` kernel are available.

Resolved implementation issues:

1. An initial notebook assertion treated repeated train/test unit numbers as overlapping engines. The check now enforces non-overlap only between training and validation trajectories, while the official test file stays separate.
2. pandas 3 rejected float scaling output assigned into integer-valued `sensor_17`. The scaler now casts only selected feature columns to float before assignment; a regression test covers it.
3. Constant channels produced undefined values and blank areas in the correlation plot. Constants are omitted from the correlation visualization only and remain in every raw and processed dataset.

Jupyter execution on Windows emits a pyzmq Proactor event-loop `RuntimeWarning` and selects a compatibility thread; notebook execution still completes successfully.

## G. Phase status

| Phase 2 deliverable | Status |
| --- | --- |
| Python 3.11 environment and Jupyter support | **Completed** |
| Project organization and versioned requirements | **Completed** |
| Official FD001 acquisition and integrity checks | **Completed** |
| Reusable loader, validation, and data inventory | **Completed** |
| Inspection and EDA notebooks, reports, and figures | **Completed** |
| Sensor trend/correlation/outlier investigation | **Completed** |
| Modular RUL, split, and scaling components | **Completed** |
| Train/test RUL labels and optional cap | **Completed** |
| Reproducible engine-level train/validation split | **Completed** |
| Automated tests and notebook execution | **Completed** |
| Technical documentation and Phase 2 report | **Completed** |
| Dataset redistribution license verification | **Partially completed** — portal metadata has no specified license; no redistribution is assumed. |
| Model training, anomaly model, SHAP, API, dashboard, Docker | **Pending Phase 3 and later; not part of Phase 2** |

**Phase 2 is complete and ready for review. Do not start Phase 3 until the user approves Phase 2.**
