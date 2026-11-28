# VANGUARD Phase 7.1 — RUL Capping Claim Provenance & Verification Report
**Project**: VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset**: NASA C-MAPSS FD001  
**Stage**: Stage 7.1.9 — RUL Capping Claim Verification  
**Date**: November 5, 2026  
**Auditor**: Senior Machine Learning Research Auditor & Statistical Validation Engineer  

---

## 1. Executive Summary

This report documents the verification and provenance audit of the RUL capping performance claim cited in the Phase 7 technical report. The report recommended piecewise RUL capping at 125 cycles and cited a Phase 6 validation RMSE of **13.287 cycles** ($R^2 = 0.8986$).

### Headline Audit Findings
1. **Provenance Formally Verified**: The reported value of **13.28688 cycles** was traced directly to an authentic, pre-existing Phase 6 experimental record in `reports/tables/phase6_experiment_results.csv`.
2. **Identical Model & Feature Configuration**: The experiment utilized the exact same champion XGBoost hyperparameters (`n_estimators=515`, `max_depth=6`, `lr=0.0119`) and the exact same 150 F2 temporal features as the primary uncapped model.
3. **Essential Methodological Qualification**:
   - The 13.287 RMSE was measured against the **capped target** ($RUL_{\text{capped}} = \min(RUL, 125)$) on **4,070 pooled validation cycles**, not on terminal cycles or uncapped RUL.
   - Capping alters the target variable itself, setting all early-life values $> 125$ to a constant plateau of 125.
   - This eliminates early-life variance by mathematical construction. Therefore, citing 13.287 as a direct "accuracy improvement" over uncapped RMSE (30.311) without emphasizing the target change was methodologically misleading.

---

## 2. Experimental Record Audit Details

The exact record from `reports/tables/phase6_experiment_results.csv` was audited:

| Attribute | Audited Value |
|---|---|
| **Experiment ID** | `phase6_final__xgboost__F2_temporal_means_slopes__RUL_capped__training_median_imputation` |
| **Model Algorithm** | `xgboost` (version 3.2.0) |
| **Feature Configuration** | `F2_temporal_means_slopes` |
| **Predictor Count** | Exactly 150 predictors |
| **Target Formulation** | `RUL_capped` (Piecewise linear, cap = 125 cycles) |
| **Preprocessing Strategy**| `training_median_imputation` inside `Pipeline` |
| **Training Partition** | 80 engines (16,561 cycles) |
| **Validation Partition** | 20 engines (4,070 pooled cycles) |
| **Random Seed** | 42 |
| **Measured RMSE** | **13.286885 cycles** |
| **Measured MAE** | **9.302398 cycles** |
| **Measured $R^2$** | **0.898551** |
| **Mean Engine RMSE** | **13.4357 cycles** |
| **Worst Engine RMSE** | **23.9575 cycles** |

---

## 3. Comparison Between Uncapped and Capped Phase 6 Models

Both models evaluated on the same 20 validation engines (4,070 pooled observations):

| Model Variant | Target Type | Evaluated Target Range | Validation RMSE | Validation MAE | Validation $R^2$ |
|---|---|:---:|---:|---:|---:|
| **XGBoost F2 (Primary)** | `RUL` (Uncapped) | $[0, 362]$ cycles | **30.311 cycles** | **21.538 cycles** | **0.7868** |
| **XGBoost F2 (Secondary)**| `RUL_capped` (Capped 125) | $[0, 125]$ cycles | **13.287 cycles** | **9.302 cycles** | **0.8986** |
| **Numerical Delta** | — | — | **-17.024 cycles** | **-12.236 cycles** | **+0.1118** |

### Why Capping Produces Lower RMSE
1. In un-degraded engines ($t < 100$), physical sensor readings remain constant.
2. In the uncapped formulation, the model is penalized for failing to predict whether an un-degraded engine will fail in 150 cycles vs. 250 cycles—a distinction that is physically undetectable in the sensor stream.
3. In the capped formulation, the target for both cases is 125 cycles. The model easily learns to predict $\approx 125$ on the healthy plateau, eliminating the large early-life residuals.
4. However, the evaluation target itself is fundamentally different: capped RMSE measures error against a clipped threshold, whereas uncapped RMSE measures error against true total lifespan.

---

## 4. Policy for Future Phases (Phase 8+)

- In accordance with Phase 7.1 non-negotiable rules, **no new test-set experiments were conducted** using capped targets.
- The 13.287 RMSE is retained as a valid historical Phase 6 validation result, but must always be explicitly labeled as a **capped-target metric**, not a directly comparable uncapped baseline.
