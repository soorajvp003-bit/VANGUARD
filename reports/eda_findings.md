# Phase 3 EDA Findings

This summary is based on the preserved 80-engine training partition (seed 42). The official test-RUL reference was not loaded.

- The 80 training engines contain 16,561 rows; their lifecycle lengths range from 128 to 362 cycles, with a median of 199. Validation remains 20 disjoint engines/4,070 rows. The saved Phase 2 split report is unchanged.
- Uncapped training RUL ranges 0–361 cycles (row median 103; mean 108.38). Longer engines contribute more rows to this distribution.
- Six sensors are constant: 1, 5, 10, 16, 18, and 19. Sensor 6 has two values and zero IQR but is not constant. No channels were removed.
- Sensor 4 rises across the first/last life segments in all 80 training engines; sensor 3 also rises in all engines. Sensor 9 rises in 72.5%. Sensors 7 and 12 decrease in all engines.
- Top within-engine monotonic RUL associations are sensor 11 (-0.820 median Spearman), sensor 12 (+0.809), sensor 4 (-0.787), and sensor 7 (+0.776); these are exploratory candidates, not a final feature set.
- Pooled sensor 9/14 correlation is 0.965, but its per-engine median is 0.716 and stage-dependent. High pooled correlation alone does not establish redundancy.

The simulated benchmark, unspecified sensor units, absence of per-row anomaly labels, and lack of model validation limit what can be concluded. See [the full Phase 3 EDA report](phase3_eda_report.md) and the executed [EDA notebook](../notebooks/03_exploratory_data_analysis.ipynb). Phase 4 should compare full and explicitly filtered feature configurations using training-only fitting and the unchanged engine-level split.
