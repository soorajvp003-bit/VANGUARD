# VANGUARD Phase 3 — FD001 Exploratory Data Analysis Report

**Status:** Complete  
**Dataset:** NASA C-MAPSS FD001  
**Analysis date:** 2026-11-03  
**Analysis scope:** Descriptive analysis only; no feature filtering, scaling, sequence generation, or model fitting.

## What was analysed

The complete NASA training file contains 20,631 rows from 100 engines, with 26 columns: two identifiers, three operating settings, and 21 sensors. The preserved Phase 2 seed-42 split contains 16,561 rows from 80 training engines and 4,070 rows from 20 validation engines. The official test file contains 13,096 rows from 100 engines. All trajectory files passed schema and cycle-integrity validation; missing values and duplicate engine-cycle keys were zero.

Sensor distributions, correlations, lifecycle trends, and RUL associations below use only the **80 training engines**. The validation partition is used to verify the preserved split and compare lifecycle lengths; its sensor values do not inform feature candidates. The official test file is used only for structural, integrity, and observed-life counts. Its RUL reference is not loaded anywhere in the Phase 3 notebook.

The saved Phase 2 split report matches exactly after recomputing the split with the existing seed-42 utility. Training and validation engine IDs remain disjoint. No Phase 2 processed CSV or earlier figure was overwritten; Phase 3 artifacts use `phase3_` filenames.

## Dataset and lifecycle overview

| Partition | Engines | Rows | Columns | Cycle length: min / median / max |
| --- | ---: | ---: | ---: | ---: |
| NASA training file | 100 | 20,631 | 26 | 128 / 199 / 362 |
| Analysis training partition | 80 | 16,561 | 26 | 128 / 199 / 362 |
| Validation partition | 20 | 4,070 | 26 | 135 / 193.5 / 269 |
| Official test trajectories | 100 | 13,096 | 26 | 31 / 133.5 / 303 |

Training lifetimes vary substantially. The validation lifetime histogram overlaps much of the training range but has no trajectories longer than 269 cycles. This is a description of the fixed split, not a reason to change its membership.

The training RUL target was derived only within each of the 80 complete training trajectories. It ranges from 0 to 361 cycles; the row-level mean is 108.38, the median is 103, and the 25th/75th percentiles are 51/156. This histogram weights long-lived engines more heavily because they contribute more cycle rows. No RUL cap was applied in this analysis.

## Sensor distributions and variation

Six channels are exactly constant in the 80-engine training partition: `sensor_1`, `sensor_5`, `sensor_10`, `sensor_16`, `sensor_18`, and `sensor_19`. They each have one unique value. Their tiny nonzero standard deviations in some CSV summaries are floating-point roundoff, not additional distinct readings.

`sensor_6` is nonconstant but has only two observed values (21.60 and 21.61), zero IQR, a standard deviation of approximately 0.00136, and a modal-value share of 98.1%. It is a low-spread candidate for a later controlled comparison. Raw standard deviations across sensors are not directly comparable because sensor units are unspecified and magnitudes vary.

No sensor was removed. The full set remains available for Phase 4 comparisons. Sensor 6 and constant channels should be considered in explicit training-only ablations rather than removed based on EDA alone.

## Correlation and degradation behavior

The largest pooled sensor correlation in the 80-engine training partition is `sensor_9`/`sensor_14` at 0.965. Other strong pairs include `sensor_11`/`sensor_12` at -0.846, `sensor_4`/`sensor_11` at 0.828, and `sensor_8`/`sensor_13` at 0.826. Across complete engines, median correlations are 0.716, -0.799, 0.784, and 0.734 respectively. Sensor 9/14 is positive in 96.2% of engines; 11/12 is negative in all engines. Within-engine correlations for 9/14 strengthen from a median 0.093 in the early RUL band to 0.728 late in the trajectory. Pooled correlation therefore hides lifecycle and engine variation; none of these pairs is treated as redundant by default.

The first-versus-last-20%-of-life comparison finds the strongest median changes in `sensor_4` (+18.371, increasing in all 80 engines), `sensor_9` (+13.976, increasing in 72.5%), and `sensor_3` (+11.113, increasing in all engines). `sensor_7` (-1.733) and `sensor_12` (-1.473) decrease in all 80 engines. The normalized-life plots give each engine equal weight and show that the selected channels move in different directions and at different rates.

## Sensor relationships with RUL and potentially useful channels

The ranking uses the **median within-engine Spearman correlation** with uncapped training RUL, with direction consistency reported alongside it. The top exploratory candidates are:

| Sensor | Median within-engine Spearman with RUL | Direction consistency across 80 engines |
| --- | ---: | ---: |
| sensor_11 | -0.820 | 100% negative |
| sensor_12 | +0.809 | 100% positive |
| sensor_4 | -0.787 | 100% negative |
| sensor_7 | +0.776 | 100% positive |
| sensor_8 | -0.769 | 100% negative |
| sensor_13 | -0.762 | 100% negative |

`sensor_9` has a median within-engine correlation of -0.716, but its direction is consistent in 72.5% of engines, so its behavior is less uniform. These associations identify candidates for Phase 4 experiments, not a final feature list or proof of predictive value. The RUL target is derived from each run's observed endpoint, so correlation with RUL can reflect trajectory progression rather than a physical failure mechanism.

## Visualization and supporting tables

Eight figures were saved under `reports/figures/`, each with a title, labeled axes, and an interpretation in the notebook:

- `phase3_fd001_engine_lifecycles.png`
- `phase3_fd001_training_rul_distribution.png`
- `phase3_fd001_sensor_distributions.png`
- `phase3_fd001_sensor_correlation_heatmap.png`
- `phase3_fd001_sensor_normalized_lifecycle_profiles.png`
- `phase3_fd001_selected_sensor_vs_rul.png`
- `phase3_fd001_individual_engine_trajectories.png`
- `phase3_fd001_early_late_sensor_comparison.png`

Supporting partition, RUL, sensor, correlation, and engine-trend tables are in `reports/tables/phase3_*.csv`.

Notebook execution, split preservation, no-overlap status, test-RUL source check, and figure hashes are recorded in `reports/phase3_verification.json`.

## Verification

- The 21-cell EDA notebook executed end to end in the isolated Python 3.11 environment with zero stored cell errors.
- Recomputed split metadata exactly matches the saved seed-42 baseline: 80 training engines, 20 validation engines, zero engine overlap.
- The notebook source does not call `load_fd001` or `load_rul_reference`; it computes RUL only from training trajectories.
- All eight required Phase 3 figure files exist and are non-empty; their byte lengths and SHA-256 hashes are in `reports/phase3_verification.json`.
- The existing project test suite passed: 31 passed. Python compile checks passed.
- The known Windows pyzmq Proactor warning appeared during Jupyter execution; notebook execution completed successfully.

Phase 3 EDA is complete. Phase 4 feature engineering/model work remains pending and was not started.

## Limitations and unresolved issues

- C-MAPSS FD001 is simulated data; sensor units are unspecified and physical fault diagnoses cannot be inferred from these plots.
- The standard files do not label individual sensor observations as normal, anomalous, or corrupted.
- Correlation is not causation or proof of feature redundancy. Pooled associations can mix between-engine and within-engine effects.
- The row-level RUL distribution overweights long trajectories. Per-engine correlation and normalized-life summaries reduce, but do not eliminate, interpretive limitations.
- EDA does not establish out-of-sample predictive performance. No model, performance metric, or failure threshold was produced.
- The Windows pyzmq Proactor warning appears during notebook execution, as already documented in Phase 2.1; execution completed without notebook cell errors.

## Recommendations for Phase 4

1. Keep the seed-42 engine split and the official test set untouched during feature and model decisions.
2. Compare the full sensor set with explicitly defined training-only configurations: remove exact constants, optionally test sensor 6 separately, and evaluate the RUL-associated candidates above. Record each feature list and fit provenance.
3. Test any rolling, trend, or sequence features only after engine partitioning; generate train and validation examples independently and preserve target-cycle alignment.
4. Compare uncapped RUL with an explicitly documented cap as a target-design experiment. Do not choose a cap or feature set from official test RUL.
5. Report validation results at engine level and document where patterns vary across engines; do not interpret correlation rankings as model importance.

No Phase 4 feature engineering or model training was started in this phase.
