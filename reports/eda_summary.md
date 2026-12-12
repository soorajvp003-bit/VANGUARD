# FD001 EDA Summary

Computed from the NASA training trajectories. No data rows or sensors were removed.

## Per-engine sensor trends

For each engine, compare the mean of the first and last 20% of its observed training cycles. The table is a descriptive analysis of complete run-to-failure trajectories.

| sensor | median_late_minus_early | engines_increasing_fraction | median_within_engine_spearman_cycle_corr |
| --- | --- | --- | --- |
| sensor_4 | 18.371 | 1.000 | 0.784 |
| sensor_9 | 15.267 | 0.710 | 0.739 |
| sensor_3 | 10.895 | 1.000 | 0.637 |
| sensor_14 | 8.782 | 0.580 | 0.663 |
| sensor_17 | 2.851 | 1.000 | 0.661 |
| sensor_7 | -1.733 | 0.000 | -0.774 |
| sensor_12 | -1.475 | 0.000 | -0.808 |
| sensor_2 | 0.889 | 1.000 | 0.671 |
| sensor_11 | 0.545 | 1.000 | 0.819 |
| sensor_20 | -0.339 | 0.000 | -0.706 |
| sensor_21 | -0.207 | 0.000 | -0.708 |
| sensor_13 | 0.127 | 1.000 | 0.762 |
| sensor_8 | 0.126 | 1.000 | 0.768 |
| sensor_15 | 0.072 | 1.000 | 0.721 |
| sensor_6 | 0.000 | 0.510 | 0.126 |

## Highest pooled correlations

Pooled correlations can reflect cycle progression and sensor co-movement. They are not a reason by themselves to remove features.

| feature_1 | feature_2 | pearson_r | absolute_r |
| --- | --- | --- | --- |
| sensor_9 | sensor_14 | 0.963 | 0.963 |
| sensor_11 | sensor_12 | -0.847 | 0.847 |
| sensor_4 | sensor_11 | 0.830 | 0.830 |
| sensor_8 | sensor_13 | 0.826 | 0.826 |
| sensor_7 | sensor_11 | -0.823 | 0.823 |
| sensor_4 | sensor_12 | -0.816 | 0.816 |
| sensor_7 | sensor_12 | 0.813 | 0.813 |
| sensor_4 | sensor_7 | -0.793 | 0.793 |
| sensor_12 | sensor_13 | -0.788 | 0.788 |
| sensor_8 | sensor_12 | -0.787 | 0.787 |

## IQR outlier counts

Counts use the pooled 1.5-IQR rule and are retained for review only; no observations were dropped.

| sensor | iqr_outlier_rows | row_fraction |
| --- | --- | --- |
| sensor_9 | 1686 | 0.082 |
| sensor_14 | 1543 | 0.075 |
| sensor_6 | 406 | 0.020 |
| sensor_8 | 320 | 0.016 |
| sensor_11 | 167 | 0.008 |
| sensor_3 | 165 | 0.008 |
| sensor_13 | 161 | 0.008 |
| sensor_12 | 146 | 0.007 |
| sensor_21 | 136 | 0.007 |
| sensor_2 | 128 | 0.006 |
| sensor_15 | 120 | 0.006 |
| sensor_4 | 120 | 0.006 |
| sensor_20 | 117 | 0.006 |
| sensor_7 | 110 | 0.005 |
| sensor_17 | 81 | 0.004 |
| sensor_5 | 0 | 0.000 |
| sensor_1 | 0 | 0.000 |
| sensor_10 | 0 | 0.000 |
| sensor_16 | 0 | 0.000 |
| sensor_19 | 0 | 0.000 |
| sensor_18 | 0 | 0.000 |

Figures are saved under `reports/figures/`. See `docs/eda_findings.md` for the reviewed interpretation and benchmark limitations.
