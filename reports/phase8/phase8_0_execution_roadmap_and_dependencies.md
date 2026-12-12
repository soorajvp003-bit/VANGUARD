# VANGUARD Phase 8.0 — Execution Roadmap & Subphase Dependencies

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 8.0 (Experimental Protocol Design & Preregistration)  
**Date:** November 5, 2026  
**Auditor / Lead Scientist:** Senior Machine Learning Research Scientist, Systems Architect & Lead Auditor  

---

## 1. Overview

Phase 8 executes a rigorous sequence of statistical, inferential, and stress-testing evaluations on the frozen VANGUARD champion model (`models/phase7/final_xgboost_pipeline.joblib`).

To ensure reproducibility, eliminate data leakage, and guarantee methodological continuity, the subphases must be executed in a **strict topological sequence**. No subphase may commence until its upstream dependencies have satisfied their formal gate acceptance criteria and undergone cryptographic verification.

---

## 2. Dependency Graph & Workflow Architecture

The execution pipeline is structured into seven sequential modules (Phases 8.1 through 8.7), structured as follows:

```mermaid
flowchart TD
    subgraph P7["Frozen Baseline"]
        P7_Model["Frozen Phase 7 Champion Pipeline<br/>models/phase7/final_xgboost_pipeline.joblib"]
        P7_Preds["Phase 7 Official Predictions<br/>100 Test Engines (RMSE: 29.091)"]
    end

    subgraph Phase8_1["Phase 8.1: Uncertainty Quantification (UQ)"]
        UQ_Exec["Analyze Residuals & Heteroscedasticity<br/>Normality Tests, Skewness, Kurtosis"]
        UQ_Out["UQ Metrics & Error Profiles<br/>results/phase8/phase8_1_residual_distributions.csv"]
    end

    subgraph Phase8_2["Phase 8.2: Prediction Interval Estimation (PIE)"]
        PIE_Calib["Conformal Non-Conformity Scoring<br/>Split-Conformal / Grouped CV+"]
        PIE_Out["90% and 95% Prediction Intervals<br/>results/phase8/phase8_2_prediction_intervals.csv"]
    end

    subgraph Phase8_3["Phase 8.3: Calibration Analysis"]
        Calib_Exec["Marginal & Conditional Coverage<br/>Sharpness & Winkler Interval Scores"]
        Calib_Out["Calibration Metrics & Diagnostics<br/>results/phase8/phase8_3_calibration_metrics.csv"]
    end

    subgraph Phase8_4["Phase 8.4: Sensor Robustness"]
        Sens_Exec["In-Memory Synthetic Perturbations<br/>Noise, Missingness, Freeze, Dropout, Drift"]
        Sens_Out["Stress-Test Sensitivity Grids<br/>results/phase8/phase8_4_sensor_robustness.csv"]
    end

    subgraph Phase8_5["Phase 8.5: Engine Life-Stage Robustness"]
        Stage_Exec["Stratified Evaluation across 5 Life Stages<br/>0-10, 11-30, 31-50, 51-100, >100 cycles"]
        Stage_Out["Life-Stage Performance Matrix<br/>results/phase8/phase8_5_lifestage_robustness.csv"]
    end

    subgraph Phase8_6["Phase 8.6: Failure Risk Analysis"]
        Risk_Exec["Asymmetric Cost Analysis (DOR vs EUR)<br/>Late-Life Overestimation & Outlier Forensics"]
        Risk_Out["Risk Breakdown & Engine Forensics<br/>results/phase8/phase8_6_failure_risk.csv"]
    end

    subgraph Phase8_7["Phase 8.7: Final Reliability Evaluation"]
        Rel_Exec["Operational Reliability Index (ORI)<br/>Deployment Clearance Recommendation"]
        Rel_Out["Phase 8 Master Research Certification<br/>reports/phase8/phase8_master_certification.md"]
    end

    %% Dependency Connections
    P7_Model --> UQ_Exec
    P7_Preds --> UQ_Exec
    UQ_Exec --> UQ_Out

    UQ_Out --> PIE_Calib
    P7_Model --> PIE_Calib
    PIE_Calib --> PIE_Out

    PIE_Out --> Calib_Exec
    Calib_Exec --> Calib_Out

    P7_Model --> Sens_Exec
    Sens_Exec --> Sens_Out

    P7_Preds --> Stage_Exec
    PIE_Out --> Stage_Exec
    Sens_Out --> Stage_Exec
    Stage_Exec --> Stage_Out

    Stage_Out --> Risk_Exec
    PIE_Out --> Risk_Exec
    Risk_Exec --> Risk_Out

    Calib_Out --> Rel_Exec
    Sens_Out --> Rel_Exec
    Stage_Out --> Rel_Exec
    Risk_Out --> Rel_Exec
    Rel_Exec --> Rel_Out
```

---

## 3. Subphase Execution Specifications

### Phase 8.1 — Uncertainty Quantification (UQ)
* **Preconditions**:
  * Frozen Phase 7 model (`final_xgboost_pipeline.joblib`) verified via SHA-256.
  * Baseline test predictions loaded from `reports/tables/phase6_predictions.csv` or reproduced with champion.
* **Execution Module**: `src/vanguard/phase8/phase8_1_uncertainty_quantification.py`
* **Core Tasks**:
  1. Extract full residual series: $e_i = y_i - \hat{y}_i$ for test ($N=100$) and validation ($N=4,070$).
  2. Compute parametric and non-parametric summary statistics (Mean, Median, Std, IQR, Skewness, Kurtosis).
  3. Perform normality hypothesis tests (Shapiro-Wilk, D'Agostino-Pearson $K^2$).
  4. Perform heteroscedasticity tests (Breusch-Pagan, White test) against predicted RUL $\hat{y}$ and cycle $t$.
  5. Generate residual diagnostic plots (Q-Q plot, residuals vs. predicted RUL, residuals vs. true RUL).
* **Deliverables**:
  * `results/phase8/phase8_1_residual_distributions.csv`
  * `results/phase8/phase8_1_heteroscedasticity_tests.json`
  * `reports/figures/phase8/phase8_1_residual_diagnostics.png`
  * `reports/phase8/phase8_1_uncertainty_quantification_report.md`
* **Gate Check**: Acceptance Criteria Gate 8.1.

---

### Phase 8.2 — Prediction Interval Estimation (PIE)
* **Preconditions**: Gate 8.1 passed; Phase 8.1 residuals certified.
* **Execution Module**: `src/vanguard/phase8/phase8_2_prediction_intervals.py`
* **Core Tasks**:
  1. Establish calibration set non-conformity scores:
     * *Primary Protocol (Option A)*: Inductive split-conformal calibration on the 20 held-out validation engines ($N_{\text{cal}} = 4,070$ trajectory points; $N_{\text{cal,term}} = 20$ terminal points).
     * *Sensitivity Protocol (Option B)*: Grouped CV+ non-conformity scores across 5 development folds.
  2. Calibrate conformal prediction intervals for nominal $1 - \alpha = 0.90$ and $1 - \alpha = 0.95$:
     $$q_{1-\alpha} = \text{Quantile}\left(s_1, \dots, s_n; \frac{\lceil (n+1)(1-\alpha) \rceil}{n}\right)$$
  3. Compute engine-level prediction intervals:
     $$\hat{L}_{i,\alpha} = \max\left(0, \hat{y}_i - q_{1-\alpha}\right), \quad \hat{U}_{i,\alpha} = \hat{y}_i + q_{1-\alpha}$$
  4. Implement heteroscedastic local conformal prediction (scaling $q$ by local error estimate $\hat{\sigma}(x)$).
* **Deliverables**:
  * `results/phase8/phase8_2_prediction_intervals.csv`
  * `models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib`
  * `reports/figures/phase8/phase8_2_prediction_interval_fan.png`
  * `reports/phase8/phase8_2_prediction_interval_report.md`
* **Gate Check**: Acceptance Criteria Gate 8.2.

---

### Phase 8.3 — Calibration Analysis
* **Preconditions**: Gate 8.2 passed; intervals generated.
* **Execution Module**: `src/vanguard/phase8/phase8_3_calibration_analysis.py`
* **Core Tasks**:
  1. Calculate empirical marginal coverage:
     $$\text{Coverage}_\alpha = \frac{1}{N} \sum_{i=1}^N \mathbb{I}\left(y_i \in [\hat{L}_{i,\alpha}, \hat{U}_{i,\alpha}]\right)$$
  2. Calculate sharpness metrics (Mean, Median, Std of interval width $W_{i,\alpha} = \hat{U}_{i,\alpha} - \hat{L}_{i,\alpha}$).
  3. Calculate Winkler Interval Score ($IS_\alpha$) across fleet and stratified segments.
  4. Construct empirical calibration curves (nominal confidence vs. empirical coverage over $\alpha \in [0.01, 0.50]$).
  5. Identify and catalog all miscovered engines with failure root-cause hypotheses.
* **Deliverables**:
  * `results/phase8/phase8_3_calibration_metrics.csv`
  * `results/phase8/phase8_3_miscovered_engines.csv`
  * `reports/figures/phase8/phase8_3_calibration_curve.png`
  * `reports/phase8/phase8_3_calibration_analysis_report.md`
* **Gate Check**: Acceptance Criteria Gate 8.3.

---

### Phase 8.4 — Sensor Robustness & Fault Tolerance
* **Preconditions**: Gate 8.1 passed; champion model frozen.
* **Execution Module**: `src/vanguard/phase8/phase8_4_sensor_robustness.py`
* **Core Tasks**:
  1. Build an in-memory test perturbation pipeline (cloning test DataFrames prior to feature engineering).
  2. Evaluate Gaussian noise injection: $\kappa \in \{0.05, 0.10, 0.25, 0.50\}$ across all 14 informative sensors.
  3. Evaluate random MCAR missingness: $\rho \in \{1\%, 5\%, 10\%, 20\%, 30\%\}$ handled by median imputer.
  4. Evaluate consecutive freeze bursts: $L \in \{5, 10, 20\}$ cycles of sensor value freezing.
  5. Evaluate single-sensor knockout/dropout across all 14 informative sensors individually.
  6. Evaluate linear calibration drift: $\delta \in \{\pm 1\%, \pm 3\%, \pm 5\%\}$ per 100 cycles.
  7. Measure metric degradations ($\Delta \text{RMSE}, \Delta \text{MAE}, \Delta \text{NASA Score}$).
* **Deliverables**:
  * `results/phase8/phase8_4_sensor_robustness_grid.csv`
  * `results/phase8/phase8_4_sensor_dropout_ranking.csv`
  * `reports/figures/phase8/phase8_4_robustness_heatmaps.png`
  * `reports/phase8/phase8_4_sensor_robustness_report.md`
* **Gate Check**: Acceptance Criteria Gate 8.4.

---

### Phase 8.5 — Engine Life-Stage Robustness
* **Preconditions**: Gates 8.1, 8.2, 8.3, and 8.4 completed.
* **Execution Module**: `src/vanguard/phase8/phase8_5_lifestage_robustness.py`
* **Core Tasks**:
  1. Stratify the 100 test terminal engines into five canonical operational bins:
     * Stage 1: Terminal Imminent ($0 \le y \le 10\text{ cycles}$)
     * Stage 2: Late Critical ($11 \le y \le 30\text{ cycles}$)
     * Stage 3: Mid-Late Advisory ($31 \le y \le 50\text{ cycles}$)
     * Stage 4: Mid-Life Operational ($51 \le y \le 100\text{ cycles}$)
     * Stage 5: Early-Life Healthy ($y > 100\text{ cycles}$)
  2. Compute localized RMSE, MAE, Median AE, Bias, Coverage ($90\%, 95\%$), and Winkler score per bin.
  3. Cross-validate against Phase 7 reference late-life metrics ($y \le 50\text{ cycles}$: MAE 6.8896, RMSE 10.7196).
  4. Trace intra-trajectory stability across sample engines spanning each life stage.
* **Deliverables**:
  * `results/phase8/phase8_5_lifestage_metrics.csv`
  * `reports/figures/phase8/phase8_5_lifestage_error_intervals.png`
  * `reports/phase8/phase8_5_lifestage_robustness_report.md`
* **Gate Check**: Acceptance Criteria Gate 8.5.

---

### Phase 8.6 — Failure Risk Analysis & Forensics
* **Preconditions**: Gates 8.1 through 8.5 completed.
* **Execution Module**: `src/vanguard/phase8/phase8_6_failure_risk.py`
* **Core Tasks**:
  1. Compute asymmetric risk rates: Dangerous Overestimation Rate (DOR) and Excessive Underestimation Rate (EUR) for margins $m \in \{5, 10, 15, 20\}$.
  2. Audit critical late-life failure risk ($y \le 30\text{ cycles}$): verify that zero engines suffer catastrophic overestimation ($\hat{y} - y > 20$).
  3. Conduct full root-cause forensic investigations on all severe outlier engines (e.g., engines with $|e_i| > 40\text{ cycles}$ or upper bound breaches $y > \hat{U}_{0.95}$).
* **Deliverables**:
  * `results/phase8/phase8_6_risk_metrics.csv`
  * `results/phase8/phase8_6_outlier_forensics.csv`
  * `reports/figures/phase8/phase8_6_risk_boundary_scatter.png`
  * `reports/phase8/phase8_6_failure_risk_report.md`
* **Gate Check**: Acceptance Criteria Gate 8.6.

---

### Phase 8.7 — Final Reliability Evaluation & Clearance
* **Preconditions**: All upstream gates (8.1 through 8.6) formally passed.
* **Execution Module**: `src/vanguard/phase8/phase8_7_final_reliability.py`
* **Core Tasks**:
  1. Compute the composite Operational Reliability Index (ORI):
     $$\text{ORI} = 0.25 S_{\text{acc}} + 0.20 S_{\text{cal}} + 0.20 S_{\text{rob}} + 0.20 S_{\text{stage}} + 0.15 S_{\text{risk}}$$
  2. Generate the comprehensive Phase 8 Master Certification Report.
  3. Compile the complete Phase 8 Artifact Registry (`phase8_artifact_manifest.csv`) with SHA-256 hashes.
  4. Issue an authoritative, defensible deployment clearance recommendation (Unconditional Approval, Conditional Clearance with Safeguards, or Quarantine).
* **Deliverables**:
  * `reports/phase8/phase8_master_certification.md`
  * `reports/phase8/phase8_artifact_manifest.csv`
  * `results/phase8/phase8_7_reliability_index.json`
* **Gate Check**: Acceptance Criteria Gate 8.7.
