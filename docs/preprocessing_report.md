# FD001 Preprocessing Report

## Raw data and integrity

The original NASA ZIP and extracted `train_FD001.txt`, `test_FD001.txt`, and `RUL_FD001.txt` are retained under `data/raw/CMAPSS/` and excluded from Git. The loader reads whitespace-delimited numeric data into a new DataFrame. Validation checks required schema, numeric finite values, missing cells, positive integer engine/cycle keys, duplicate engine/cycle keys, and contiguous within-engine cycles. Source bytes are not edited.

## Labels

- Training label: `RUL = max(time_in_cycles for engine) - time_in_cycles`.
- Test label: `RUL = last_observed_cycle + official_RUL_reference - time_in_cycles`, aligned to ascending test engine IDs.
- The original RUL is uncapped. `add_capped_rul` can add a separate capped target; capping at 125 cycles is an optional comparison example, not the selected project target.
- Reconstruction is validated by matching each test engine's final-row label to `RUL_FD001.txt`.

## Engine-level split

The complete 100-engine training file is split before any scaling, with `validation_fraction=0.20` and `random_seed=42`. The resulting train partition contains 80 engines and 16,561 observations; validation contains 20 engines and 4,070 observations. Their engine-ID intersection is empty. The 100 official test trajectories remain separate. NASA numbers train and test engines independently, so the integer IDs repeat across those files; reused numbers do not identify the same engine.

See `reports/split_report.json` for the complete engine ID lists and verification fields.

## Scaling

`FrameScaler` supports `standard`, `minmax`, and `none`. The notebook fits each fitted scaler using only the 80 training engines' feature columns (three settings and 21 sensors), then reuses that fitted object for validation and test. `unit_number`, `time_in_cycles`, and RUL columns are preserved. No sensor is automatically dropped based on correlation or low variance.

Standard scaling is saved as a reproducible variant for future modeling comparisons; it is not declared the best preprocessing choice. Scaler parameters are written to `data/processed/scaler_metadata.json` alongside the transformed files.

## Feature handling

The EDA identifies constant sensors and investigates distributions, per-engine trends, outliers by the 1.5-IQR descriptive rule, operating settings, and correlations. No outlier rows are deleted and no feature selection is applied in Phase 2. Correlation is descriptive and does not establish redundancy or physical causation.

## Leakage controls

- Group membership is assigned by engine ID before any row/window examples are made.
- The official test set is not used to select features, fit scalers, or tune thresholds.
- Each transform is fit on training engines only and applied without refitting to held-out validation and official test data.
- Rolling/future sequence features and model training are out of scope in this phase.

## Phase 2.1 assurance addendum

The original seed-42 split remains the preprocessing baseline. Repeated group-aware validation splits are available for future robustness experiments and are recorded separately in `reports/repeated_split_report.json`; they do not replace or rewrite the baseline outputs. `ConstantFeatureFilter` is optional and is fitted on the baseline training partition only. The full-feature CSVs continue to retain all 21 sensors. Per-engine/stage correlation and outlier results are descriptive and make no automatic feature-removal or row-removal decisions. The independent scaler, test-RUL, processed-CSV, clean-environment, and reproducibility checks are documented in [the Phase 2.1 audit](phase2_final_audit.md).
