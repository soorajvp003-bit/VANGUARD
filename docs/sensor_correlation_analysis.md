# FD001 Sensor Correlation Analysis

## Method

The analysis uses the 100 run-to-failure engines in the FD001 training file. It reports correlations descriptively and does not select or remove sensors.

Per-engine Pearson correlations were calculated for four pairs selected from the Phase 2 pooled-correlation table: sensor 9/14, sensor 11/12, sensor 4/11, and sensor 8/13. Pairwise correlations were calculated over each complete engine trajectory and separately within three retrospective RUL bands. For each engine, RUL is divided by that engine's maximum RUL: **early** is greater than 2/3, **intermediate** is greater than 1/3 through 2/3, and **late** is at most 1/3. Boundaries are therefore relative to each trajectory, not fixed cycle counts. Each per-engine stage estimate uses at least five observations.

The stage bands are analysis bins based on the supplied run-to-failure labels. They are not physical fault stages or online alarm rules. Pooled stage correlations use all rows in a stage; per-engine stage correlations give each engine its own estimate and expose between-engine variation.

## Results

| Pair | Whole-trajectory engine median r (range) | Engines with same sign | Early engine median r | Intermediate median r | Late median r | Pooled stage r: early / intermediate / late |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| sensor 9 / 14 | 0.743 (-0.092 to 0.992) | 96% positive | 0.093 | 0.232 | 0.728 | 0.798 / 0.853 / 0.984 |
| sensor 11 / 12 | -0.799 (-0.890 to -0.611) | 100% negative | -0.060 | -0.204 | -0.729 | -0.666 / -0.653 / -0.772 |
| sensor 4 / 11 | 0.781 (0.633 to 0.879) | 100% positive | 0.049 | 0.148 | 0.708 | 0.614 / 0.599 / 0.756 |
| sensor 8 / 13 | 0.724 (0.130 to 0.895) | 100% positive | 0.039 | 0.123 | 0.639 | 0.702 / 0.688 / 0.818 |

All 100 engines yielded estimates for each listed pair and stage. The previous pooled whole-training correlations of 0.963 for sensor 9/14 and -0.847 for sensor 11/12 are stronger than many per-engine and early/intermediate estimates. Sensor 9/14 is positive in most engines but varies from a small negative value to near-perfect correlation. Sensor 11/12 is consistently negative across complete trajectories, while its early-stage median is close to zero and its magnitude increases late in life. The other two pairs also show much stronger within-engine association late in life than in early/intermediate bands.

These shifts show why a pooled coefficient alone is not a redundancy test. Correlation can reflect shared trajectory progression, engine-to-engine variation, or within-stage co-movement. The data do not establish sensor interchangeability, causal relationships, or physical fault signatures.

## Artifacts

- `reports/tables/phase21_per_engine_sensor_correlations.csv`
- `reports/tables/phase21_per_engine_stage_sensor_correlations.csv`
- `reports/tables/phase21_pooled_stage_sensor_correlations.csv`
- `reports/figures/phase21_sensor_correlation_distributions.png`
- `reports/figures/phase21_sensor_correlation_stage_heatmaps.png`

The scatter figure samples at most 2,500 training rows with a fixed seed for legibility. The correlation tables use all training rows/engines. Correlated features remain available in the full-feature configuration.
