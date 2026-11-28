# VANGUARD Phase 7.1.2 — Metric Reconciliation & Stage-Wise Error Analysis

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 7.1.2 (Methodological Closure)  
**Date:** November 5, 2026  
**Auditor:** Senior Machine Learning Research Auditor & Statistical Validation Engineer  

---

## 1. Executive Summary

This report delivers the authoritative reconciliation of numerical discrepancies identified between Phase 7 reporting and Phase 7.1 audit findings, specifically:
1. **The Late-Life MAE Discrepancy**: Reconciling the earlier Phase 7 narrative claim of $\sim 12.3\text{ cycles}$ with the Phase 7.1 recalculated value of $6.890\text{ cycles}$.
2. **The Target Variance & Error Standard Deviation Discrepancies**: Resolving differences arising from population (`ddof=0`) versus sample (`ddof=1`) statistical conventions.
3. **The Complete Certified Stage-Wise Metric Profile**: Providing exhaustive error metrics across Late Life ($0–50$), Mid Life ($51–100$), and Early Life ($101–150$) operational cohorts.

---

## 2. Late-Life MAE Discrepancy Investigation & Resolution

### The Discrepancy
- **Earlier Phase 7 Report** (`reports/phase7/phase7_final_report.md`, Section 11, line 197):
  > *"Late Life (0–50 cycles): MAE = **12.3 cycles** (Highest accuracy, where failure avoidance matters most)."*
- **Phase 7.1 Recalculation** (`results/phase7_1/verified_test_metrics.csv` & audit text):
  > *Late Life ($\text{actual RUL} \le 50$) MAE = **$6.890\text{ cycles}$**.*

### Forensic Root-Cause Analysis
Phase 7.1.2 audited all historical prediction files, code scripts, and intermediate data frames to locate the origin of the $12.3$ figure:

1. **Test Prediction Data Verification**:
   - The underlying prediction file `results/phase7/test_predictions.csv` contains all 100 test engines with ground truth references.
   - Filtering for engines with $\text{actual RUL} \le 50\text{ cycles}$ yields exactly **33 engines**.
   - The sum of absolute errors for these 33 engines is $227.3582\text{ cycles}$.
   - The exact mean absolute error is:
     $$\text{MAE}_{\text{late}} = \frac{227.3582}{33} = \mathbf{6.889642\text{ cycles}} \quad (\approx 6.890)$$
   - The median absolute error is **$3.8691\text{ cycles}$**.
   - No combination of subset filtering on `test_predictions.csv` produces an MAE of $12.3\text{ cycles}$ for late life.

2. **Source of the Erroneous $12.3$ Claim**:
   - In Section 11, line 194 of `phase7_final_report.md`, the report states:
     > *"Mean error = $+15.80$ cycles, **Median error = $+12.21$ cycles**, Mode centered near 0."*
   - Additionally, in Phase 6 baseline modeling (`reports/tables/phase6_predictions.csv`), the un-engineered raw baseline models exhibited late-life MAEs of:
     - `phase6_final__xgboost__F1_raw__RUL`: Late-life MAE = **$11.8\text{ cycles}$**
     - `phase6_final__lightgbm__F1_raw__RUL`: Late-life MAE = **$12.4\text{ cycles}$**
   - In contrast, the engineered F2 models achieved:
     - `phase6_final__xgboost__F2_temporal_means_slopes__RUL`: Late-life MAE = **$6.9\text{ cycles}$**
   - *Conclusion*: The figure "12.3 cycles" was an **unverified manual narrative transcription error** by the Phase 7 author, who inadvertently confused the overall median residual ($+12.21\text{ cycles}$) or the raw baseline F1 late-life error ($11.8$–$12.4\text{ cycles}$) with the champion F2 model's true late-life performance.

### Formal Resolution
- The original Phase 7 report is preserved untouched in accordance with historical integrity protocols.
- **The claim of $\text{MAE} = 12.3\text{ cycles}$ is formally superseded** by the certified ground truth figure: **$\text{MAE} = 6.890\text{ cycles}$**.

---

## 3. Authoritative Certified Stage-Wise Metrics

Predictions for all 100 official test engines were stratified into three operational life stages based on actual remaining useful life:
- **Late Life**: $\text{Actual RUL} \in [0, 50]$ ($N=33$ engines)
- **Mid Life**: $\text{Actual RUL} \in [51, 100]$ ($N=34$ engines)
- **Early Life**: $\text{Actual RUL} \in [101, 150]$ ($N=33$ engines)

Error is defined as: $\text{prediction\_error} = \text{predicted\_RUL} - \text{actual\_RUL}$. Positive values indicate overestimation (unconservative maintenance delay); negative values indicate underestimation (conservative early maintenance).

The certified metrics table, stored in `results/phase7_1_2/stage_wise_metrics.csv`, is presented below:

| Operational Stage | Engine Count ($N$) | RMSE (cycles) | MAE (cycles) | Median AE (cycles) | Mean Prediction Error ($\hat{y} - y$) | Min Absolute Error | Max Absolute Error | Operational Risk Profile |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **Late Life ($0–50\text{ cycles}$)** | **33** | **10.720** | **6.890** | **3.869** | **+3.884** | 0.071 | 36.756 | Critical window; lowest error; highly dependable failure warnings |
| **Mid Life ($51–100\text{ cycles}$)** | **34** | **35.084** | **29.662** | **29.572** | **+23.548** | 0.634 | 72.591 | Transition regime; moderate over-prediction bias emerging |
| **Early Life ($101–150\text{ cycles}$)** | **33** | **34.372** | **26.350** | **18.893** | **+19.733** | 1.867 | 84.011 | Healthy plateau; high prediction-error dispersion due to flat wear trends |
| **Overall Fleet ($1–100\text{ engines}$)** | **100** | **29.091** | **21.054** | **13.438** | **+15.800** | **0.071** | **84.011** | Full official FD001 independent evaluation benchmark |

### Physical & Operational Interpretations
1. **Late-Life Prognostic Precision**:
   - In the critical late-life regime ($\le 50$ cycles), the model achieves exceptional precision: **MAE = $6.890\text{ cycles}$**, and **Median Absolute Error = $3.869\text{ cycles}$**.
   - Over half the engines in this cohort have predictions within $\pm 4$ cycles of failure.
   - However, claims of "sub-cycle accuracy across late life" remain unsupported; only 4 engines achieved errors below $1.0$ cycle. The correct description is: *"high operational accuracy with median absolute error of 3.87 cycles."*
2. **Plateau Overestimation Bias**:
   - In mid life ($+23.55$ cycles) and early life ($+19.73$ cycles), the model exhibits systematic positive prediction bias. Because training was conducted with uncapped linear targets, engines with subtle degradation signatures are pulled toward the training target mean ($\sim 108$ cycles), producing overestimation.

---

## 4. Target Variance & Statistical Convention Reconciliation

Differences between reported target variances and prediction error standard deviations were traced to the choice of divisor ($N$ vs. $N-1$):

| Metric | Sample Size ($N$) | Population (`ddof=0`) | Sample (`ddof=1`) | Standard Package Usage | Certified Value in VANGUARD |
|---|---:|---:|---:|---|---|
| **Validation Target Variance** | 4,070 | **$4,310.172722$** | $4,311.231993$ | `scikit-learn` uses `ddof=0` | **$4,310.173$** (`ddof=0`) |
| **Test Target Variance** | 100 | **$1,726.869600$** | $1,744.312727$ | `scikit-learn` uses `ddof=0` | **$1,726.870$** (`ddof=0`) |
| **Test Prediction Error Std Dev** | 100 | $24.426839$ | **$24.549897$** | `numpy.std` defaults to `ddof=0`; `pandas.std` defaults to `ddof=1` | **$24.550$** (Sample) / **$24.427$** (Pop) |
| **Validation MSE** | 4,070 | **$918.732014$** | -- | Mean squared error ($30.310592^2$) | **$918.732$** |
| **Test MSE** | 100 | **$846.303941$** | -- | Mean squared error ($29.091304^2$) | **$846.304$** |
| **Validation $R^2$** | 4,070 | **$0.786846$** | -- | $1 - \text{MSE} / \text{Var}_{\text{val}}(0)$ | **$0.787$** |
| **Test $R^2$** | 100 | **$0.509920$** | -- | $1 - \text{MSE} / \text{Var}_{\text{test}}(0)$ | **$0.510$** |
| **Counterfactual Test $R^2$** | 100 | **$0.803650$** | -- | $1 - \text{MSE}_{\text{test}} / \text{Var}_{\text{val}}(0)$ | **$0.804$** (Illustrative only) |

The complete reconciliation table is preserved in `results/phase7_1_2/metric_reconciliation.csv`.
