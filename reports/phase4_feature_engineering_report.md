# VANGUARD Phase 4 — Feature Engineering and Selection Report

**Status:** Complete  
**Completed:** 2026-11-03  
**Dataset:** NASA C-MAPSS FD001  
**Scope:** Feature construction and descriptive selection analysis only; no model fitting or predictive evaluation.

## Summary

Phase 4 adds reusable, per-engine temporal feature functions; controlled sensor and operating-setting configurations; both uncapped and 125-cycle-capped RUL targets; training-only feature-quality and multicollinearity analyses; six figures; 15 CSV summary tables; automated tests; and this report set.

The saved seed-42 engine-level split is unchanged: 80 training engines / 16,561 rows and 20 validation engines / 4,070 rows, with zero overlap. The split was recomputed from the original training trajectories and matched the Phase 2 split report exactly. The notebook did not load official test trajectories or the test RUL reference. No learned preprocessing, feature scaling, imputation, model training, hyperparameter tuning, or predictive evaluation was performed.

## Implemented features

For each configured sensor, the transformer supports:

- Original per-cycle measurement.
- First-order difference from the previous cycle.
- Trailing rolling mean, population standard deviation (`ddof=0`), minimum, and maximum.
- Trailing ordinary-least-squares slope per cycle.
- Windows of 5, 10, and 20 cycles.

The transform sorts each engine by cycle and computes features separately per engine. Each output row remains aligned to its own engine, cycle, uncapped RUL, and capped RUL. Rolling statistics use `min_periods=1`, so partial history is available from the first cycle. Difference and slope features require two observations and remain missing on the first cycle of each engine. These expected values are not imputed in Phase 4.

The feature provenance table records the source sensor, operation, window, minimum-period rule, engine grouping, cycle ordering, whether the transform uses future data or RUL, and learned-fit scope. Identifier, cycle, and target columns are retained as metadata/targets but are excluded from predictors. No eventual lifetime or normalized lifecycle percentage is used as an input.

## Feature configurations and dimensions

Sixteen controlled configurations are documented in [feature configurations](feature_configurations.md) and `reports/tables/phase4_feature_configurations.csv`. They cover the full 21 sensors, exact-constant removal, a separate sensor-6 experiment, the six Phase 3 candidate sensors, additional correlated channels, eight symmetric correlated-pair variants, and operating-setting inclusion ablations.

Predictor dimensions exclude engine ID, cycle, and both RUL targets:

| Configuration | Base predictors | Temporal predictors |
| --- | ---: | ---: |
| All 21 sensors + 3 settings | 24 | 360 |
| All 21 sensors, no settings | 21 | 357 |
| Remove six training constants + 3 settings | 18 | 258 |
| Remove constants and sensor 6 + 3 settings | 17 | 241 |
| Sensor 6 diagnostic + 3 settings | 4 | 20 |
| Six EDA candidate sensors + 3 settings | 9 | 105 |
| Six EDA candidate sensors, no settings | 6 | 102 |
| Eight correlated candidate sensors + 3 settings | 11 | 139 |
| Each of eight correlated-pair sensitivities + 3 settings | 8 | 88 |

No configuration was declared the winner. The counts show that temporal expansion increases dimensionality substantially and that exact constant removal is a meaningful comparison, not a preselected requirement.

## Sensor and operating-setting findings

Training-only inspection found six exactly constant sensors: `sensor_1`, `sensor_5`, `sensor_10`, `sensor_16`, `sensor_18`, and `sensor_19`. Sensor 6 has two observed values (21.60 and 21.61), zero IQR, standard deviation 0.001364, and modal-value share 98.104%. It is constant within 36.25% of engines but varies in the pooled data. These channels remain in the full configuration; constant and low-spread alternatives are explicit ablations.

`op_setting_1` and `op_setting_2` vary within all 80 training engines. `op_setting_3` is constant at 100. The strongest absolute pooled Pearson correlations between either varying setting and any sensor are small (0.0127 for setting 1 and 0.0068 for setting 2); the largest absolute median within-engine associations are 0.0168 and 0.0132. This does not establish that settings improve prediction, so simple setting-conditioned normalization was not introduced. Settings remain available as context and have no-settings comparisons.

## Correlation, stability, and feature quality

The only raw settings/sensor pair with absolute pooled Pearson correlation at least 0.95 is `sensor_9`/`sensor_14` at +0.965. The largest VIF values among the 17 variable base features are 18.76 for sensor 9, 18.16 for sensor 14, 5.94 for sensor 11, and 5.23 for sensor 12. These diagnose collinearity but do not make a removal decision.

Per-engine cycle trends are directionally consistent for several sensors: median Spearman coefficients are +0.820 for sensor 11, +0.787 for sensor 4, +0.769 for sensor 8, +0.762 for sensor 13, -0.809 for sensor 12, and -0.776 for sensor 7. Sensor 9's median is +0.716, with an increasing direction in 72.5% of engines. These are trajectory descriptions, not predictive scores.

Among the temporal features for the six priority sensors, the 10- and 20-cycle rolling means for sensor 11 correlate at 0.994; the corresponding pair for sensor 12 correlates at 0.993. Overlapping trailing windows therefore introduce substantial redundancy. The full temporal expansion contains 103 features constant on observed training rows: 17 columns for each of six constant sensors, plus constant setting 3.

## RUL target configurations

The notebook preserves uncapped RUL and adds `RUL_capped = min(RUL, 125)` for training and validation. Training uncapped RUL spans 0–361 cycles (median 103, mean 108.38); capped training RUL has median 103 and mean 86.96. Validation uncapped RUL spans 0–268 cycles (median 101, mean 105.49); capped validation RUL has median 101 and mean 86.30. The cap is a design comparison only; Phase 4 does not select a target.

## Figures and generated artifacts

Six Phase 4 figures were saved without replacing Phase 2 or Phase 3 artifacts:

| Figure | Interpretation |
| --- | --- |
| `phase4_operating_setting_distributions.png` | Settings 1 and 2 vary; setting 3 is constant. |
| `phase4_setting_sensor_relationships.png` | Fixed-seed scatters show the strongest pooled setting/sensor pairs remain weakly associated. |
| `phase4_base_feature_correlations.png` | Displays variable base channels and the sensor 9/14 correlation. |
| `phase4_feature_configuration_dimensions.png` | Shows the predictor-count cost of temporal expansion and channel subsets. |
| `phase4_temporal_feature_example.png` | Shows a current/past-only rolling mean and slope for a representative training engine. |
| `phase4_temporal_feature_warmup.png` | Shows first-cycle missingness only for differences and slopes. |

Fifteen `reports/tables/phase4_*.csv` files record the partition check, 16 configurations, sensor quality/stability, setting relationships, correlations/VIF, temporal provenance/quality/redundancy/missingness, and target summaries. Figure sizes and hashes, split metadata, and leakage checks are recorded in `reports/phase4_verification.json`.

## Leakage and integrity checks

- Recomputed split metadata matches the Phase 2 report: seed 42, validation fraction 0.20, 80/20 engines, zero overlap.
- The notebook loads only the raw training file and the existing labeled train/validation partitions. It does not load test trajectories or the official test RUL reference; a source-level audit confirms this.
- Sensor constants and all descriptive feature-selection evidence are computed from the 80 training engines. Validation feature rows are transformed independently with deterministic per-engine operations; no validation data fits parameters.
- Rolling features are trailing and grouped by engine. Tests change future sensor values and confirm earlier features remain identical.
- Identifiers, cycle indices, and RUL targets are excluded from the model predictor lists. Uncapped RUL is preserved when the capped target is added.
- Phase 4 figures and tables use `phase4_` filenames; Phase 2/3 artifacts remain intact.

## Testing and notebook execution

- `notebooks/04_feature_engineering.ipynb` executed end to end with zero stored cell errors.
- Python `compileall` passed for `src`, `scripts`, and `tests`.
- `pytest -q`: **40 passed** (31 existing tests and 9 Phase 4 tests).
- The Phase 4 tests cover rolling values/slopes, engine boundary isolation, ordering, RUL alignment, future-data isolation, expected missing values, independent train/validation transformation, reproducibility, and configuration dimensions/provenance.
- The known Windows pyzmq Proactor event-loop warning appeared during notebook execution; it is nonfatal and all cells completed.

The first notebook verification attempt also exposed that a notebook may start with its working directory set to `notebooks/`. The project-root reference was changed to the package's shared `PROJECT_ROOT`, and the complete rerun passed. A floating-point slope check was centered before rolling sums so exactly constant sensors retain exactly zero slopes.

## Limitations and unresolved issues

- FD001 is simulated data; sensor units are unspecified and the analysis cannot establish physical fault mechanisms.
- The data has no per-row anomaly labels. No anomaly detector, failure-risk rule, or RUL threshold is produced here.
- A sensor's lifecycle trend or RUL association does not establish out-of-sample usefulness. No predictive performance or winning feature set exists yet.
- The first cycle per engine has missing first-difference and slope values. Phase 5 must explicitly compare a training-fitted imputation strategy with dropping only affected startup rows, while keeping cycle/target alignment.
- Highly overlapping temporal windows may create collinearity and extra cost. Phase 5 should add temporal feature groups in staged ablations rather than interpreting every expanded column as independent evidence.
- Setting correlations are weak and do not decide whether settings help supervised prediction; the no-settings variants are reserved for Phase 5.
- No test-set transformation, test score, or transfer claim was made.

## Recommendations for Phase 5

1. Preserve the seed-42 engine split and keep the official test data sealed during feature/model selection.
2. Compare uncapped and capped targets on the same engine-level validation set, reporting each target's configuration and metric scale.
3. Begin with the full raw feature set and explicit constant-removal, EDA-candidate, and operating-setting ablations. Record exact columns and provenance for every run.
4. Add temporal features in stages (for example, raw inputs, then rolling means/slopes, then other summaries/windows) to measure the cost and benefit of the 360-column full representation.
5. Handle first-cycle missing values without future information and fit any imputer or scaler on training data only.
6. Report validation results across engines and retain per-engine variation; do not use correlation or VIF as a substitute for measured model performance.

Phase 5 baseline modeling was not started in this phase.
