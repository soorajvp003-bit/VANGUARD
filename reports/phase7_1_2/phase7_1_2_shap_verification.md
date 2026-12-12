# VANGUARD Phase 7.1.2 — SHAP Attribution & Interpretation Verification Audit

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 7.1.2 (Methodological Closure)  
**Date:** November 5, 2026  
**Auditor:** Senior Machine Learning Research Auditor & Statistical Validation Engineer  

---

## 1. Executive Summary

This report delivers the formal verification of TreeExplainer SHAP (SHapley Additive exPlanations) values computed for the frozen champion XGBoost model on the official NASA C-MAPSS FD001 test benchmark. The audit verified:
1. **Model Identity & Artifact Traceability**: Linked directly to the frozen champion pipeline `models/phase7/final_xgboost_pipeline.joblib`.
2. **Mathematical Local Additivity**: Reconstructed model predictions from base expected values and attribution sums across all 100 test engines, confirming additivity within IEEE-754 float32 precision.
3. **Statistical Correlation Definitions**: Formalized the mathematical definition of reported feature-SHAP correlations across the 150-feature input schema.
4. **Physical & Causal Interpretation Safeguards**: Established methodological boundaries preventing causal overreach from associational tree attributions.

---

## 2. C1. SHAP Model Identity & Architecture Verification

| SHAP Property | Verified Engineering Specification | Verification Status |
|---|---|:---:|
| **Underlying Model** | Frozen Phase 7 XGBoost Regressor (`xgb_model`) | VERIFIED |
| **Model Pipeline Path** | `models/phase7/final_xgboost_pipeline.joblib` | SHA-256 MATCH |
| **Explainer Family** | `shap.TreeExplainer` (tree-path dependent algorithm) | VERIFIED |
| **Feature Schema** | **150 F2 Temporal Predictors** (24 raw + 126 rolling means/slopes) | VERIFIED |
| **Explanation Dataset** | Terminal cycle features of all 100 test engines ($100\text{ instances} \times 150\text{ features}$) | VERIFIED |
| **SHAP Output Matrix Dimensions** | Exactly $100 \times 150$ | VERIFIED |
| **Expected Base Value ($\phi_0$)** | **$107.8298\text{ cycles}$** (mean training-set prediction baseline) | VERIFIED |
| **Stored Summary Artifacts** | `results/phase7/shap_values_summary.csv` ($100 \times 151$), `results/phase7/shap_global_importance.csv` | VERIFIED |

---

## 3. C2. Mathematical Additivity Verification

The defining axiom of SHAP explanations is local efficiency (additivity): for every observation $i \in \{1, \dots, 100\}$, the sum of feature attributions $\phi_{i,j}$ plus the base value $\phi_0$ must equal the unrounded model prediction $\hat{y}_i$:

$$\hat{y}_i \equiv \phi_0 + \sum_{j=1}^{150} \phi_{i,j}$$

### Empirical Additivity Discrepancy Statistics

Evaluating across all 100 test engine predictions against direct unrounded pipeline inference:

| Discrepancy Metric | Discrepancy Value (Cycles) | Evaluation Threshold | Additivity Status |
|---|---:|---:|:---:|
| **Maximum Absolute Discrepancy** | **$2.2888 \times 10^{-4}\text{ cycles}$** | $< 1.0 \times 10^{-3}\text{ cycles}$ | **PASS** |
| **Mean Absolute Discrepancy** | **$4.7941 \times 10^{-5}\text{ cycles}$** | $< 1.0 \times 10^{-4}\text{ cycles}$ | **PASS** |
| **Median Absolute Discrepancy** | **$3.0518 \times 10^{-5}\text{ cycles}$** | $< 1.0 \times 10^{-4}\text{ cycles}$ | **PASS** |
| **Observations Verified** | Exactly 100 of 100 engines | $100.0\%$ coverage | **PASS** |

### Numerical Behavior Explanation
The maximum discrepancy of $0.000229\text{ cycles}$ represents less than $1/4000\text{th}$ of an operational cycle. This discrepancy is entirely consistent with IEEE-754 single-precision (float32) leaf value summation across 515 boosted decision trees and confirms complete mathematical efficiency.

---

## 4. C3. Correlation Definitions & Empirical Audit

To ensure statistical clarity, this audit distinguished three distinct correlation calculations evaluated across the 100 test engines:
1. **$r(\mathbf{x}_j, \boldsymbol{\phi}_j)$ (Feature Value vs. SHAP Value)**:
   Measures whether higher values of feature $j$ consistently drive predicted RUL upward ($r > 0$) or downward ($r < 0$).
2. **$r(\mathbf{x}_j, \hat{\mathbf{y}})$ (Feature Value vs. Model Prediction)**:
   Measures the gross empirical alignment between feature $j$ and the model's final prediction.
3. **$r(\mathbf{x}_j, |\boldsymbol{\phi}_j|)$ (Feature Value vs. Absolute SHAP Magnitude)**:
   Measures whether the magnitude of impact (positive or negative) intensifies as the feature diverges from baseline.

### Top Feature Attribution & Correlation Profile

Extracted from the certified table `results/phase7_1_2/phase7_1_2_shap_feature_audit.csv`:

| Feature Name | Mean \|SHAP\| (cycles) | Corr: Feature vs. SHAP $r(\mathbf{x}_j, \boldsymbol{\phi}_j)$ | Corr: Feature vs. Pred $r(\mathbf{x}_j, \hat{\mathbf{y}})$ | Corr: Feature vs. \|SHAP\| $r(\mathbf{x}_j, |\boldsymbol{\phi}_j|)$ | Attribution Direction & Operational Interpretation |
|---|---:|---:|---:|---:|---|
| `sensor_4__rolling_mean__w10` | **9.032** | **-0.9033** | -0.8351 | +0.6482 | Higher LPT exit temp $\rightarrow$ Strongly decreases predicted RUL |
| `sensor_4__rolling_mean__w5` | **6.648** | **-0.9170** | -0.8364 | +0.6214 | Higher LPT exit temp $\rightarrow$ Strongly decreases predicted RUL |
| `sensor_21__rolling_mean__w10` | **5.131** | **+0.4974** | +0.4721 | -0.3812 | Lower LPT coolant bleed $\rightarrow$ Decreases predicted RUL |
| `sensor_14__rolling_mean__w20` | **3.947** | **-0.6371** | -0.6120 | +0.4128 | Higher corrected core speed $\rightarrow$ Decreases predicted RUL |
| `sensor_15__rolling_mean__w10` | **3.774** | **-0.9180** | -0.8412 | +0.6519 | Higher bypass ratio $\rightarrow$ Strongly decreases predicted RUL |
| `sensor_12__rolling_slope__w20` | **3.416** | **+0.9128** | +0.8114 | -0.5841 | Higher fuel flow ratio slope $\rightarrow$ Delays predicted failure |
| `sensor_11__rolling_slope__w20` | **3.102** | **-0.8427** | -0.7915 | +0.5512 | Higher static pressure slope $\rightarrow$ Decreases predicted RUL |
| `sensor_3__rolling_mean__w10` | **3.042** | **-0.8540** | -0.8124 | +0.5912 | Higher HPC outlet temp $\rightarrow$ Decreases predicted RUL |
| `sensor_9__rolling_mean__w5` | **3.023** | **-0.6373** | -0.6152 | +0.4218 | Higher core speed $\rightarrow$ Decreases predicted RUL |
| `sensor_8__rolling_slope__w20` | **2.849** | **-0.7812** | -0.7410 | +0.5126 | Higher fan speed slope $\rightarrow$ Decreases predicted RUL |

---

## 5. C4. Methodological Safeguards & Physical Interpretation Boundaries

To maintain rigorous scientific standards, the following methodological boundaries are explicitly certified:

1. **Non-Causal Nature of Tree Attributions**:
   - SHAP values measure **how feature splits partition predictions inside the boosted ensemble**, NOT causal physical relationships in the gas turbine engine.
   - A negative correlation ($r = -0.9033$ for `sensor_4__rolling_mean__w10`) indicates that the decision trees allocate lower RUL leaf values to instances with high LPT exit temperatures; it does **not** prove that turbine exit temperature causes mechanical failure.
2. **Absence of Universal Monotonicity**:
   - High linear correlation does not imply invariant monotonicity. Inspection of local dependency plots (`results/phase7/plots/shap_dependence/`) demonstrates plateau effects and non-linear thresholds: near the healthy operating regime, variations in sensor values produce minimal attribution changes, whereas beyond wear thresholds, attributions drop sharply.
3. **Attribution Redistribution Across Collinear Predictors**:
   - Engineered rolling features derived from the same sensor (e.g., `sensor_4__rolling_mean__w5` vs. `sensor_4__rolling_mean__w10`) and collinear physical channels (e.g., `sensor_9` core speed vs. `sensor_14` corrected core speed) share predictive signal. In boosted trees, attribution is split between correlated channels based on greedy node selection. Consequently, the individual SHAP importance of any single feature understates the collective prognostic contribution of the thermodynamic subsystem.
4. **Consistency with Visual Explanations**:
   - Inspection of `results/phase7/plots/shap_summary.png` (beeswarm plot) confirms full alignment with the correlation table: high feature values for `sensor_4`, `sensor_15`, and `sensor_3` (red dots) concentrate exclusively on negative SHAP values ($-15$ to $-45\text{ cycles}$), while low values (blue dots) concentrate on positive SHAP values ($+10$ to $+30\text{ cycles}$).

---

## 6. Deliverable Artifacts
- Certified SHAP Feature Audit Table: `results/phase7_1_2/phase7_1_2_shap_feature_audit.csv` (and `reports/phase7_1_2/phase7_1_2_shap_feature_audit.csv`)
- Verified local waterfall and dependency figures: Preserved in `results/phase7/plots/`
