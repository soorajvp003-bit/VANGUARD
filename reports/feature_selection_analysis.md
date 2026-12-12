# VANGUARD Phase 4 — Feature Selection Analysis

**Analysis population:** seed-42 training partition only (80 engines, 16,561 rows)  
**Validation use:** partition integrity, separately transformed feature rows, and target summaries  
**Official test use:** none

This report records descriptive evidence for later controlled comparisons. It does not select a final feature list or make predictive claims.

## Sensor variation and stability

Six sensors have exactly one unique value across the training partition: `sensor_1`, `sensor_5`, `sensor_10`, `sensor_16`, `sensor_18`, and `sensor_19`. A few have tiny machine-precision standard deviations in pandas, but each has one unique observed value. All are retained in the full feature configuration and omitted only in the explicit `constants_removed` configuration.

`sensor_6` has two values, 21.60 and 21.61; its IQR is 0, standard deviation is 0.001364, and modal-value share is 98.104%. It is nonconstant in the pooled training data but constant within 36.25% of training engines. Its within-engine progression is weak and less consistent than the leading candidates. This supports testing it separately, not automatically deleting it.

Per-engine Spearman sensor/cycle trends are consistent for several channels. Median coefficients and direction consistency across the 80 training engines include:

| Sensor | Median within-engine Spearman with cycle | Engines increasing | Engines decreasing |
| --- | ---: | ---: | ---: |
| sensor_11 | +0.820 | 100% | 0% |
| sensor_4 | +0.787 | 100% | 0% |
| sensor_8 | +0.769 | 100% | 0% |
| sensor_13 | +0.762 | 100% | 0% |
| sensor_9 | +0.716 | 72.5% | 27.5% |
| sensor_12 | -0.809 | 0% | 100% |
| sensor_7 | -0.776 | 0% | 100% |

These describe behavior over observed engine trajectories. They do not measure future predictive value. Sensor units are unspecified, so absolute raw spreads are not ranked across different channels.

## Operating settings and normalization

| Setting | Unique values | Standard deviation | Engines with within-engine variation | Finding |
| --- | ---: | ---: | ---: | --- |
| `op_setting_1` | 156 | 0.002191 | 100% | Varies across cycles and engines. |
| `op_setting_2` | 13 | 0.000293 | 100% | Varies across cycles and engines. |
| `op_setting_3` | 1 | 0 | 0% | Constant at 100 in FD001 training. |

The strongest pooled setting/sensor linear associations are very small: the maximum absolute pooled Pearson correlation is 0.0127 for setting 1 and 0.0068 for setting 2. Their largest absolute median within-engine correlations are 0.0168 and 0.0132, respectively. Setting 3 is constant, so its correlations are undefined.

These diagnostics do not demonstrate a benefit from operating-condition normalization. No condition-normalization transform was added. The settings are retained in the standard configurations and have paired no-settings ablations so Phase 5 can test their contextual value under the same validation split. Their predictive utility remains unknown until modeling.

## Correlation and multicollinearity

The raw-feature correlation and VIF analysis uses only nonconstant settings/sensors from the training engines. The only pair with absolute pooled Pearson correlation at or above 0.95 is `sensor_9`/`sensor_14` at +0.965. This matches the Phase 3 EDA. The largest VIF values are:

| Feature | VIF |
| --- | ---: |
| sensor_9 | 18.76 |
| sensor_14 | 18.16 |
| sensor_11 | 5.94 |
| sensor_12 | 5.23 |
| sensor_8 | 4.65 |
| sensor_13 | 4.65 |
| sensor_4 | 4.50 |
| sensor_7 | 4.28 |

VIF is a descriptive diagnostic computed against the other variable base features; it is not a hard threshold for removal. The explicit correlated-pair configurations compare alternate members without presuming one is redundant.

Among rolling features for the six Phase 3 priority sensors, overlapping windows are strongly correlated. For example, sensor 11 rolling means at 10 and 20 cycles have Pearson r=0.994; sensor 12 has r=0.993. Similar high correlations occur for other sensors' nested rolling means. This is expected from overlapping trailing windows and will increase dimensionality without necessarily adding independent information. The full temporal feature table records the top 100 pairwise correlations at |r| >= 0.98 for this priority subset.

## Temporal feature quality and alignment

The full configuration has 360 predictors (three settings plus 17 features for each of 21 sensors). Of these, 103 are constant on observed training rows: 17 derived/raw columns for each of the six constant sensors, plus constant `op_setting_3`. This confirms that feature expansion multiplies constant dimensions unless a configuration omits them.

The first difference and each of the three rolling slopes are missing on exactly the first row of each engine. For the training partition, this is 80 missing values per feature across 84 feature columns (21 sensors × 4 features), or 6,720 expected warm-up cells. Rolling mean, population standard deviation, min, and max use `min_periods=1` and have no warm-up missing values. Rows, identifiers, cycles, and both targets remain present; Phase 4 performs no imputation.

All feature transformations are grouped by engine and sorted by cycle. First differences reset at each engine boundary. Slopes use actual per-cycle trend on contiguous C-MAPSS trajectories. Each feature has a provenance row with its source channel, transform, window, minimum periods, grouping/order keys, fit scope, and future/target-use flags.

The predictor lists exclude engine ID, cycle number, uncapped RUL, and capped RUL. RUL is preserved only as a target. No normalized lifetime, terminal cycle, or future sensor observation is used as a predictor.

## Selection conclusion

The evidence supports controlled comparisons of the full channels, exact-constant removal, sensor 6, the Phase 3 candidate set, correlated-pair alternatives, and settings inclusion. Correlation, trend consistency, and VIF are not sufficient grounds to declare a model feature winner. No feature set was selected in this phase.

Tables backing these findings are under `reports/tables/phase4_*.csv`; the executed notebook and its split/leakage/figure checks are recorded in `reports/phase4_verification.json`.
