# FD001 IQR Outlier Investigation

## Method

This investigation preserves the Phase 2 pooled 1.5-IQR rule. For each sensor, Q1 and Q3 are computed from all rows in the 100 run-to-failure training engines; observations below `Q1 - 1.5 × IQR` or above `Q3 + 1.5 × IQR` are flagged for review. The same full-training bounds are then summarized by relative RUL stage and by engine. Stage definitions are the per-engine RUL thirds documented in [sensor correlation analysis](sensor_correlation_analysis.md).

The rule finds distribution tails; it does not identify corrupt measurements. No observation was removed, winsorized, or relabeled. Data-quality checks instead look for schema problems, missing/non-finite values, duplicate rows or engine-cycle keys, non-contiguous cycles, and file-hash changes.

## Results

| Sensor | Pooled flags | Share of all rows | Engines with at least one flag | Early flags | Intermediate flags | Late flags |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| sensor 9 | 1,686 | 8.17% | 50 / 100 | 0 | 3 | 1,683 |
| sensor 14 | 1,543 | 7.48% | 51 / 100 | 0 | 3 | 1,540 |
| sensor 6 | 406 | 1.97% | 62 / 100 | 285 | 113 | 8 |
| sensor 8 | 320 | 1.55% | 59 / 100 | 4 | 0 | 316 |
| sensor 11 | 167 | 0.81% | 80 / 100 | 0 | 0 | 167 |

For sensor 9, 99.8% of pooled-IQR flags occur in the late band; for sensor 14, 99.8% do as well. This concentration, together with the Phase 2 late-life sensor trends, indicates the pooled rule is flagging a trajectory-associated tail rather than a random set of rows. It does not prove that every flagged reading is physically valid. Sensor 9 flags occur in 50 engines (median 0.5 flagged rows per engine across all 100, maximum 76); sensor 14 flags occur in 51 engines (median 1, maximum 72). The unequal counts show flags are not evenly distributed across engines.

Sensor 6 has a pooled IQR of zero at the reported quantiles; the rule therefore marks values that differ from its central quartile value. Those 406 flags are spread over 62 engines and mostly occur in the early/intermediate bands. This is another reason to treat IQR flags as candidates rather than data errors.

The raw-file and schema audits found no missing cells, duplicate engine-cycle keys, or raw hash changes. No independent source of per-reading fault or corruption labels is available here, so this analysis cannot classify individual outliers as erroneous. No data cleaning is justified by these statistical flags alone.

## Artifacts

- `reports/tables/phase21_iqr_sensor_summary.csv` — pooled bounds and counts.
- `reports/tables/phase21_iqr_stage_summary.csv` — stage counts and rates using the same pooled bounds.
- `reports/tables/phase21_iqr_engine_summary.csv` — per-engine count, fraction, and cycle span.
- `reports/tables/phase21_iqr_flagged_observations.csv` — retained review rows with engine, cycle, RUL, stage, value, and bounds.
- `reports/figures/phase21_iqr_outliers_by_stage_and_cycle.png`
- `reports/figures/phase21_iqr_outlier_engine_counts.png`
