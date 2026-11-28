# FD001 Exploratory Data Analysis Findings

All values below were computed from the downloaded NASA FD001 files using the inspection and EDA notebooks. These are descriptive observations from simulated benchmark trajectories.

## Dataset and quality

- Training: 20,631 rows, 100 complete engine trajectories; trajectory lengths range from 128 to 362 cycles (median 199).
- Test: 13,096 rows, 100 truncated trajectories; observed lengths range from 31 to 303 cycles (median 133.5).
- Both splits have the expected 26 columns, with zero missing cells, exact duplicate rows, or duplicate engine/cycle keys.
- Six sensors are constant in FD001: `sensor_1`, `sensor_5`, `sensor_10`, `sensor_16`, `sensor_18`, `sensor_19`.
- `op_setting_3` is constant at 100 in the training file; settings 1 and 2 vary in narrow ranges around zero.

## Early/late and per-engine trends

For each training engine, the notebook compares the mean of the first and last 20% of observed cycles. Across these 100 engine-level comparisons, the median late-minus-early changes are positive for `sensor_3` (+10.90), `sensor_4` (+18.37), and `sensor_9` (+15.27), and negative for `sensor_7` (-1.73), `sensor_12` (-1.47), `sensor_20` (-0.34), and `sensor_21` (-0.21). The direction is consistent across engines for sensors 3 and 4 upward, and 7, 12, 20, and 21 downward. `sensor_9` has a positive direction in 71% of engines, so its trend is less consistent.

These comparisons use run endpoints that are known in the run-to-failure training set. They support exploration of degradation behavior but do not identify an online failure threshold. The plots show three trajectories selected by observed length (shortest, closest to the median length, and longest): engines 39, 26, and 69, respectively.

## Correlations and outliers

Pooled Pearson correlations show substantial relationships among channels. The largest absolute correlation is `sensor_9` with `sensor_14` (0.963), followed by `sensor_11` with `sensor_12` (-0.847). `sensor_4` also correlates with `sensor_2` (0.715) and `sensor_3` (0.678). Pooled correlation can mix sensor co-movement and the effect of cycle progression, so these values are not used to remove features.

The notebook reports 1.5-IQR outlier counts per channel for inspection only. `sensor_9` has 1,686 pooled outlier rows (8.2%) and `sensor_14` has 1,543 (7.5%) under this descriptive rule. The benchmark contains noisy and evolving measurements; no outlier observations are removed in Phase 2. The source readme does not provide physical units for the sensor columns, so plots label their values as source units unspecified.

## Figures

Generated figures are stored under `reports/figures/`:

- `fd001_trajectory_lengths.png`
- `fd001_sensor_distributions.png`
- `fd001_operating_setting_distributions.png`
- `fd001_sensor_correlation.png`
- `fd001_representative_sensor_trajectories.png`
- `fd001_early_late_sensor_comparison.png`

The EDA notebook also writes sensor variability, trend, correlation, and outlier tables under `reports/tables/`.
