# VANGUARD Phase 8.5 — Fine-Grained Engine Life-Stage Robustness Report

**Dataset:** NASA C-MAPSS FD001  
**Model:** Frozen Phase 7 XGBoost champion  
**Status:** Executed; see machine-readable verification record

## Executive result

- CRIT-8.5.1 terminal MedAE progression: **FAIL**
- CRIT-8.5.2 terminal MedAE <= 3.50 cycles: **PASS**
- CRIT-8.5.3 exact 100-engine cohort support: **PASS**
- RQ5-H5 MAE progression: **FAIL**

## Terminal test snapshot metrics

| population                       | life_stage                    |   n |      mae |     rmse |    medae |      bias |   nasa_penalty_sum |   coverage_90_pct |   mean_width_90 |   winkler_90 |   coverage_95_pct |   mean_width_95 |   winkler_95 |   mae_ci95_low |   mae_ci95_high |   rmse_ci95_low |   rmse_ci95_high |   medae_ci95_low |   medae_ci95_high |   fleet_nasa_penalty_share_pct |
|:---------------------------------|:------------------------------|----:|---------:|---------:|---------:|----------:|-------------------:|------------------:|----------------:|-------------:|------------------:|----------------:|-------------:|---------------:|----------------:|----------------:|-----------------:|-----------------:|------------------:|-------------------------------:|
| official_test_terminal_snapshots | Stage 1: Terminal Imminent    |   7 |  2.33892 |  2.63405 |  2.01079 |  0.337836 |            1.72165 |          100      |         17.6021 |      17.6021 |          100      |         20.0386 |      20.0386 |        1.56804 |          3.3192 |         1.63896 |          3.61268 |          1.44247 |           2.99485 |                      0.0130776 |
| official_test_terminal_snapshots | Stage 2: Late Critical        |  18 |  8.12641 | 12.4109  |  5.45148 |  6.10853  |           64.2201  |           83.3333 |         26.4683 |      47.2363 |           94.4444 |         31.5176 |      50.1285 |        4.3376  |         13.252  |         5.88948 |         18.2253  |          2.0828  |           8.38721 |                      0.487813  |
| official_test_terminal_snapshots | Stage 3: Mid-Late Advisory    |   8 |  8.08879 | 11.017   |  4.66133 |  1.98107  |           16.4028  |           87.5    |         38.9461 |      46.0159 |           87.5    |         46.6008 |      49.6824 |        3.68028 |         13.6285 |         4.00216 |         16.6077  |          2.87764 |          14.0803  |                      0.124595  |
| official_test_terminal_snapshots | Stage 4: Mid-Life Operational |  34 | 29.6622  | 35.0844  | 29.572   | 23.5476   |         3822.6     |           79.4118 |         82.3968 |     124.239  |           85.2941 |         98.5915 |     123.199  |       23.4486  |         35.7586 |        28.7497  |         41.0075  |         14.9752  |          36.5436  |                     29.0363    |
| official_test_terminal_snapshots | Stage 5: Early-Life Healthy   |  33 | 26.3497  | 34.3719  | 18.8928  | 19.7332   |         9259.95    |           90.9091 |        108.273  |     141.545  |           96.9697 |        129.553  |     168.038  |       19.2744  |         34.8473 |        25.0192  |         43.0996  |         11.3198  |          31.8577  |                     70.3382    |

## Sequential test trajectory metrics

| population                      | life_stage                    |    n |      mae |    rmse |    medae |      bias |   nasa_penalty_sum |   coverage_90_pct |   mean_width_90 |   winkler_90 |   coverage_95_pct |   mean_width_95 |   winkler_95 |   mae_ci95_low |   mae_ci95_high |   rmse_ci95_low |   rmse_ci95_high |   medae_ci95_low |   medae_ci95_high |
|:--------------------------------|:------------------------------|-----:|---------:|--------:|---------:|----------:|-------------------:|------------------:|----------------:|-------------:|------------------:|----------------:|-------------:|---------------:|----------------:|----------------:|-----------------:|-----------------:|------------------:|
| official_test_sequential_cycles | Stage 1: Terminal Imminent    |   17 |  1.85383 |  2.208  |  1.58509 |   0.24367 |        3.25074     |          100      |         18.0682 |      18.0682 |          100      |         20.5627 |      20.5627 |        1.28221 |         2.77281 |         1.40709 |          3.14472 |          1.24288 |           2.33248 |
| official_test_sequential_cycles | Stage 2: Late Critical        |  315 |  7.55151 | 11.841  |  4.64225 |   5.56538 |     1391.52        |           88.254  |         26.5535 |      41.9326 |           93.3333 |         31.7379 |      45.504  |        5.20129 |        10.9758  |         7.33757 |         16.361   |          3.24224 |           6.29857 |
| official_test_sequential_cycles | Stage 3: Mid-Late Advisory    |  554 | 18.3733  | 27.7044 |  9.94352 |  15.2673  |   245407           |           73.6462 |         46.24   |     114.631  |           81.9495 |         55.3283 |     131.857  |       12.2082  |        25.878   |        18.3085  |         37.1626  |          6.85085 |          16.3094  |
| official_test_sequential_cycles | Stage 4: Mid-Life Operational | 2308 | 28.9276  | 35.9234 | 24.8266  |  25.8095  |        1.19477e+06 |           81.4991 |         81.6006 |     121.165  |           92.1577 |         97.6388 |     126.627  |       25.0089  |        33.4666  |        31.5008  |         40.8138  |         19.7312  |          30.5948  |
| official_test_sequential_cycles | Stage 5: Early-Life Healthy   | 9902 | 35.0973  | 46.3773 | 27.0812  | -11.4396  |        3.07724e+07 |           81.9228 |        118.426  |     229.59   |           86.5583 |        141.702  |     298.933  |       29.9893  |        40.3333  |        39.0215  |         53.3545  |         23.3965  |          31.4177  |

## Trajectory stability

|       |   unit_number |   cycle_count |   mean_predicted_delta |   std_predicted_delta |   mean_delta_error_from_minus_one |   max_abs_prediction_jump |   jumps_over_30_count |   actual_rul_delta_deviation_count |
|:------|--------------:|--------------:|-----------------------:|----------------------:|----------------------------------:|--------------------------:|----------------------:|-----------------------------------:|
| count |      100      |      100      |             100        |             100       |                       100         |                  100      |             100       |                                100 |
| mean  |       50.5    |      130.96   |              -0.680588 |              10.1128  |                         0.319412  |                   39.2388 |               1.58    |                                  0 |
| std   |       29.0115 |       53.5935 |               0.317604 |               2.54405 |                         0.317604  |                   13.5838 |               1.52541 |                                  0 |
| min   |        1      |       31      |              -1.59356  |               5.48351 |                        -0.593559  |                   17.3652 |               0       |                                  0 |
| 25%   |       25.75   |       88.75   |              -0.910556 |               8.39434 |                         0.0894442 |                   29.8367 |               0       |                                  0 |
| 50%   |       50.5    |      133.5    |              -0.690226 |              10.1915  |                         0.309774  |                   37.2121 |               1       |                                  0 |
| 75%   |       75.25   |      164.25   |              -0.45798  |              11.3321  |                         0.54202   |                   46.5595 |               2       |                                  0 |
| max   |      100      |      303      |               0.152631 |              20.5146  |                         1.15263   |                   83.12   |               6       |                                  0 |

## Statistical trend diagnostics

- Spearman rho (stage rank vs MedAE): 0.8; p=0.10408804
- Jonckheere-Terpstra permutation statistic: 2581; one-sided p=9.9990001e-05; permutations=10000

## Data isolation and limitations

All official test predictions and frozen normalized-conformal bounds were written to the sealed prediction CSV before the official RUL reference was loaded. The champion was trained on all 100 development engines; therefore the Phase 2 validation trajectories are not independent champion validation evidence and are excluded from confirmatory results.

The Phase 8.4 validation-population discrepancy was not altered by this phase. Its historical validation sensor-ranking evidence remains qualified as documented in the methodological reconciliation addendum.

## Integrity

Protected model and raw-data integrity after execution: **PASS**
Sealed prediction SHA-256: `f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb`
See `results/phase8/phase8_5_verification.json` for complete hashes, cohort counts, and gate values.
