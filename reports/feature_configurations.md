# VANGUARD Phase 4 — Feature Configurations

**Dataset:** NASA C-MAPSS FD001  
**Feature-selection evidence:** 80 training engines / 16,561 cycles, seed 42  
**Validation:** 20 separate engines / 4,070 cycles  
**Model fitting:** Not performed

## Counting convention

All configurations preserve the same train/validation engine membership. Counts below are predictor columns only: engine ID and cycle are metadata, while `RUL` and `RUL_capped` are target columns and are excluded from predictors.

The base configuration contains the selected raw sensors and, when enabled, the three operating settings. Each selected sensor expands to 17 temporal predictors: its current reading, first difference, and five statistics (rolling mean, population standard deviation, minimum, maximum, and OLS slope) for each of the 5-, 10-, and 20-cycle windows. Therefore:

- Base count = selected sensor count + included setting count.
- Expanded count = 17 × selected sensor count + included setting count.

Partial trailing windows are used from the first cycle. The first difference and slopes require two points and are missing only on each engine's first row. No imputation or scaling is fitted in Phase 4.

## Primary configurations

| Configuration | Sensors | Settings | Base predictors | Temporal predictors | Purpose |
| --- | ---: | ---: | ---: | ---: | --- |
| `full_sensors_21` | 21 | 3 | 24 | 360 | Full reference configuration. |
| `full_sensors_without_settings` | 21 | 0 | 21 | 357 | Operating-setting context ablation. |
| `constants_removed` | 15 | 3 | 18 | 258 | Remove only six channels constant in the training partition. |
| `constants_and_sensor6_removed` | 14 | 3 | 17 | 241 | Sensitivity check that also removes low-spread sensor 6. |
| `sensor6_diagnostic_only` | 1 | 3 | 4 | 20 | Isolate sensor 6 for diagnosis; not a standalone recommendation. |
| `eda_priority_six` | 6 | 3 | 9 | 105 | Sensors 11, 12, 4, 7, 8, and 13. |
| `eda_priority_without_settings` | 6 | 0 | 6 | 102 | Operating-setting ablation for the priority sensors. |
| `correlated_candidate_eight` | 8 | 3 | 11 | 139 | Priority six plus sensors 9 and 14. |

The six channels identified as constant from training values are sensors 1, 5, 10, 16, 18, and 19. Their removal is represented as an explicit configuration; the full configuration keeps them available. Sensor 6 remains in `constants_removed` because it is nonconstant. The separate sensor-6 configuration tests its low spread without presuming that it is uninformative.

## Correlated-pair sensitivity configurations

Eight symmetric variants each retain sensors 4 and 7 and choose one sensor from each pair: 9/14, 11/12, and 8/13. Each variant has five sensors, eight base predictors with settings, and 88 expanded predictors. The eight variants are recorded separately in `reports/tables/phase4_feature_configurations.csv`; no member of a correlated pair was selected as the preferred channel.

These configurations investigate redundancy without treating pooled correlation as proof that two measurements are interchangeable. Their predictive value can only be assessed in Phase 5 against the same engine-level validation partition.

## Target configurations

The training and validation partitions each retain both targets:

| Partition | Target | Minimum | Median | Mean | Maximum |
| --- | --- | ---: | ---: | ---: | ---: |
| Training | Uncapped RUL | 0 | 103 | 108.38 | 361 |
| Training | RUL capped at 125 | 0 | 103 | 86.96 | 125 |
| Validation | Uncapped RUL | 0 | 101 | 105.49 | 268 |
| Validation | RUL capped at 125 | 0 | 101 | 86.30 | 125 |

The uncapped target is preserved without modification. The cap of 125 is an experimental design choice, not a selected optimum. The official test trajectories and their RUL reference were not read.

## Phase 5 use

Start with a small, explicit comparison: full raw inputs, constant-only removal, the six EDA candidates, and the settings-inclusion ablation. Add temporal windows and correlated-pair variants in documented ablations. Fit any learned imputer or scaler on training engines only, preserve target-cycle alignment, and do not choose a configuration from test data. No configuration is declared a winner in Phase 4.
