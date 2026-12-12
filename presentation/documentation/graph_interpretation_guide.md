# VANGUARD Graph & Visualization Interpretation Guide

Every interactive Plotly figure (`src/vanguard/app/charts.py`) and offline research validation figure (`results/`) is documented below with exact axes, algorithms, domain interpretation, limitations, and causal guarantees.

---

## Part A — Live Dashboard Interactive Visualizations (`src/vanguard/app/charts.py`)

### 1. Causal Historical Replay Trajectory (`create_replay_trajectory_figure` — Page 3, PDF Page 3)
- **Chart Title:** Engine RUL Trajectory Replay (`Future Model Predictions (Retrospective Context)` when enabled)
- **X-Axis:** Operating Cycle (`1` to observable `max_cycle`)
- **Y-Axis:** Remaining Useful Life (RUL, cycles)
- **Visual Encoding:**
  - **Solid cyan line (`cycles <= t`):** Causal historical point predictions computed sequentially up to the active operating cycle `t`.
  - **Shaded conformal band (`cycles <= t`):** Normalized Conformal `90%` (`q = 1.9284`) or `95%` (`q = 2.3074`) prediction interval clipped at `>= 0`.
  - **Glowing cyan vertical marker:** Active operating cycle `t`.
  - **Dashed muted curve (`cycles > t`, optional):** Retrospective future *model predictions* (never true RUL labels, never influences cycle `t` estimates).
- **Engineering Meaning:** Shows how predicted RUL declines and how heteroscedastic uncertainty narrows sharply as the engine enters late-life degradation (where failure signatures intensify).
- **Mistake to Avoid:** Do NOT read the dashed `cycles > t` curve as ground-truth RUL; in FD001 test mode, true RUL labels live in sealed `RUL_FD001.txt` and are never read by the UI.

### 2. Conformal Uncertainty Gauge (`create_conformal_gauge_figure` — Page 3, PDF Page 3)
- **X-Axis / Arc:** Remaining Useful Life (`0` to upper range)
- **Visual Encoding:** Radial Plotly gauge needle at `predicted_rul`, with nested `90%` and `95%` conformal interval bands and risk color zones (`Critical <= 25`, `Warning <= 60`, `Advisory <= 100`, `Normal > 100` — illustrative UI thresholds).
- **Engineering Meaning:** Communicates point estimate together with calibrated operational safety margin (`lower_bound`).

### 3. Multi-Sensor Telemetry Trends (`create_sensor_trends_figure` — Page 4, PDF Page 2)
- **X-Axis:** Operating Cycle (`1..t`, strictly causal)
- **Y-Axis:** Raw Sensor Reading (in verified physical units, e.g., `°R`, `psia`, `rpm`) across vertically stacked facets
- **Engineering Meaning:** Tracks multi-subsystem co-evolution (e.g., rising HPC outlet temperature `sensor_3`, LPT outlet temperature `sensor_4`, and physical core speed `sensor_9` alongside falling HPC static/total pressure `sensor_7`/`sensor_11`/`sensor_12`).

### 4. Rolling Mean & Volatility Band (`create_rolling_sensor_figure` — Page 4 Tab 1, PDF Page 4)
- **X-Axis:** Operating Cycle (`1..t`)
- **Y-Axis:** Sensor Value (physical unit)
- **Visual Encoding:** Faded raw trace, crisp rolling mean curve over window `W`, and `±1σ` shaded rolling standard deviation envelope.
- **Engineering Meaning:** Separates cycle-to-cycle measurement noise from persistent mechanical drift; expanding volatility often signals incipient instability.

### 5. First-Difference Velocity / Rate-of-Change (`create_rate_of_change_figure` — Page 4 Tab 1)
- **X-Axis:** Operating Cycle (`2..t`)
- **Y-Axis:** `Δ Sensor / Δ Cycle` (physical unit per cycle)
- **Visual Encoding:** Raw 1-step difference spikes + smoothed velocity trendline.
- **Engineering Meaning:** Detects degradation acceleration points where parameter slopes transition from quasi-stationary baseline to runaway wear.

### 6. Variable-Channel Pearson Correlation Heatmap (`create_correlation_heatmap_figure` — Page 4 Tab 2, PDF Page 4)
- **X & Y Axes:** Active variable sensor channels (filtered strictly to `cycle <= t`)
- **Color Scale:** Diverging colormap (`r = -1.0` blue through `0` to `+1.0` red)
- **Engineering Meaning:** Exposes coupled thermodynamic subsystems (e.g., strong inverse coupling between temperatures `sensor_2`/`sensor_4` and flow/pressure ratios `sensor_7`/`sensor_12`/`sensor_20`/`sensor_21`).
- **Mistake to Avoid:** **Correlation is not causation.** Co-movement reflects shared thermodynamic load and degradation progression, not independent causal drivers.

### 7. 2D Phase-Space Degradation Manifold (`create_phase_space_figure` — Page 4 Tab 3)
- **X-Axis / Y-Axis:** User-selected sensor pair `(Sensor X, Sensor Y)` over `cycle <= t`
- **Color Scale:** Operating cycle progression (early cool color -> late warm highlight) with explicit Start and Current markers.
- **Engineering Meaning:** Visualizes engine state-space migration away from its healthy initial attractor basin toward the terminal fault manifold.

### 8. Early vs. Late Distributional Drift Histograms (`create_sensor_distribution_figure` — Page 4 Tab 4)
- **X-Axis:** Sensor Value (physical unit)
- **Y-Axis:** Cycle Frequency / Density
- **Visual Encoding:** Overlaid translucent histograms comparing the **Early Baseline** (first `25%` of cycles in `[1..t]`) against the **Current Recent Window** (last `25%` of cycles strictly within `[1..t]`).
- **Causal Guarantee:** Tested in `tests/test_dashboard_upgrade.py` under post-`t` sensor corruption — neither window reads any observation `> t`.

### 9. Multi-Engine RUL & Sensor Comparison (`create_multi_engine_rul_figure`, `create_multi_engine_sensor_figure` — Page 5)
- **X-Axis:** Operating Cycle (`normalized=False`) OR Lifecycle Elapsed `%` (`0%–100%`, `normalized=True`)
- **Y-Axis:** Predicted RUL (cycles) or selected sensor measurement
- **Engineering Meaning:** Enables benchmarking engines with very different total lifespans (e.g., `Unit 31` vs `Unit 100`) on a common normalized timeline.

---

## Part B — Validated Offline Research & Model Validation Figures (`presentation/assets/graphs/`)

| Plot File | Axes & Content | Key Validated Finding | Governance / Interpretation Note |
| :--- | :--- | :--- | :--- |
| `phase6_model_comparison.png` | Tuned `XGBoost` vs `LightGBM` Fold-1 Validation RMSE (`~35` cycles raw F1) | Confirms XGBoost and LightGBM achieved near-identical F1 validation performance prior to Phase 7 multi-feature finalization | Raw F1 comparison only; Phase 7 final model uses `150` engineered features |
| `actual_vs_predicted_test.png` | Ground-Truth RUL vs. Predicted RUL across `N=100` official FD001 test engines | Tight clustering near `y=x` identity in critical late-life zone (`RUL <= 40`); wider upward scatter when actual `RUL > 70` | Visualizes `RMSE = 29.091`, `MAE = 21.054`, `R2 = 0.5099` on official test set |
| `error_vs_actual_rul.png` | Actual RUL vs. Prediction Error (`Predicted - Actual`) with `±20` cycle tolerance band | Late-life (`0–40` cycles) errors stay tightly bounded (`MAE <= 8.13` up to 50c), whereas mid/early life (`>50` cycles) exhibits positive overestimation bias (`mean_error = +15.80` overall) | Motivated heteroscedastic Normalized Conformal scaling in Phase 8.2 |
| `residual_distribution.png` | Histogram & KDE of `(Actual - Predicted)` residuals on `N=100` test engines | Mean `-15.8` cycles (`std = 24.5`), asymmetric left tail due to model over-predicting long-RUL truncated test histories | `Actual - Predicted = -15.80` equals `Predicted - Actual = +15.80` |
| `accuracy_by_rul_range.png` | Tolerance hit rates (`<=10`, `<=20`, `<=30` cycles) stratified by actual RUL regime | Overall test hit rates: `42.0%` within `10c`, `59.0%` within `20c`, `70.0%` within `30c` — dramatically higher in late life | Explains why point error must be paired with uncertainty intervals |
| `shap_bar.png` & `shap_summary.png` | Mean `|SHAP|` & directional beeswarm contributions across top engineered features | Confirms multi-horizon rolling means, EWMA trends, and pressure/temperature channels drive RUL reductions | Exposes true multivariate signal hierarchy (`150` predictors) |
| `feature_importance_gain_weight.png` & `permutation_importance.png` | XGBoost tree gain/split weight vs permutation RMSE degradation | Triangulates SHAP rankings with model-agnostic permutation impact | Guards against tree-split bias toward high-cardinality rolling features |
| `phase8_1_residual_diagnostics.png` | Heteroscedastic error scaling & residual diagnostics (`val_rmse = 30.31`) | Proves residual variance grows monotonically with predicted RUL (`σ(ŷ) = max(5.0, 0.1911·ŷ + 1.2648)`) | Direct empirical justification for Normalized Conformal calibration |
| `phase8_2_prediction_intervals.png` | 4-panel Conformal Fan Chart, Reliability Curve, Width Clipping, and Life-Stage Coverage | Split-Conformal (`91.0%` @ `90%`, `96.0%` @ `95%`); Normalized Conformal sharpens late-life width to `27.61–32.74` cycles (`86.0%`/`92.0%` overall test coverage) | Dashboard uses Normalized Conformal for practical late-life sharpness; minor under-coverage on mid-life `51–100c` (`85.29%` at `95%` nominal) |
| `phase8_5_lifestage_error_intervals.png` | Terminal FD001 error & 95% interval widths across Stages S1–S5 | S1 (`0–10c`): `MAE 2.34, Cov 100%, W95 20.04`; S2 (`11–30c`): `MAE 8.13, Cov 94.44%`; S4 (`51–100c`): `MAE 29.66, Cov 85.29%` | Grounds Phase 8.5 `CLOSED_WITH_QUALIFICATIONS` verdict |
| `fd001_representative_sensor_trajectories.png` & `fd001_sensor_correlation.png` | Multi-engine trajectories (`sensor_4, 9, 7, 12`) & pooled FD001 variable channel correlations | Establishes monotonic degradation directions and justifies dropping the `7` quasi-constant channels during feature engineering | Foundational Phase 3 EDA evidence |
