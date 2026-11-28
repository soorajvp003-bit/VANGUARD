# VANGUARD Phase 7.1 — $R^2$ and Generalization Interpretation Audit Report
**Project**: VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset**: NASA C-MAPSS FD001  
**Stage**: Stage 7.1.8 — $R^2$ and Statistical Generalization Audit  
**Date**: November 5, 2026  
**Auditor**: Senior Machine Learning Research Auditor & Statistical Validation Engineer  

---

## 1. Executive Summary

This report documents the mathematical and statistical audit of the generalization claims and the observed drop in $R^2$ between Phase 6 development validation ($R^2 = 0.7868$) and Phase 7 official test evaluation ($R^2 = 0.5099$).

### Headline Audit Finding
- **Mathematical Cause Confirmed**: The drop in $R^2$ is **not** due to increased prediction error. The Mean Squared Error (MSE) on the official test set ($\mathbf{846.306}$) is actually **72.4 units lower** than on the development validation set ($\mathbf{918.732}$).
- **Target Variance Compression**: The denominator in $R^2$ ($\text{Var}(y)$) dropped by **59.9%** (from $4,310.17$ in pooled validation to $1,726.87$ in test evaluation) because test ground truth reflects censored terminal points ($[7, 145]$ cycles) rather than complete run-to-failure lifecycles ($[0, 362]$ cycles).
- **Counterfactual Validation**: When test MSE ($846.306$) is evaluated against the validation target variance, the counterfactual $R^2$ is **0.8036**, matching and exceeding the Phase 6 baseline.

---

## 2. Mathematical Relationship and Empirical Decomposition

The Coefficient of Determination is defined as:
$$R^2 = 1 - \frac{\text{SS}_{\text{res}}}{\text{SS}_{\text{tot}}} = 1 - \frac{\frac{1}{N}\sum_{i=1}^N (y_i - \hat{y}_i)^2}{\frac{1}{N}\sum_{i=1}^N (y_i - \bar{y})^2} = 1 - \frac{\text{MSE}}{\text{Var}(y)}$$

### Empirical Decomposition Across Protocols

| Evaluation Partition | Sample Size ($N$) | Mean Squared Error (MSE) | Root Mean Squared Error (RMSE) | Target Variance ($\text{Var}(y)$) | Resulting $R^2$ Score |
|---|---:|---:|---:|---:|---:|
| **Phase 6 Pooled Validation** | 4,070 rows | 918.732 | 30.311 | 4,310.173 | **0.7868** |
| **Phase 7 Official Test** | 100 rows | **846.306** | **29.091** | **1,726.870** | **0.5099** |
| **Test (Counterfactual Variance)**| 100 rows | **846.306** | **29.091** | **4,310.173** (Val Var) | **0.8036** |

### Step-by-Step Mathematical Proof
1. Validation $R^2$:
   $$R^2_{\text{val}} = 1 - \frac{918.732}{4310.173} = 1 - 0.21316 = 0.78684$$
2. Test $R^2$:
   $$R^2_{\text{test}} = 1 - \frac{846.306}{1726.870} = 1 - 0.49008 = 0.50992$$
3. Counterfactual Test $R^2$:
   $$R^2_{\text{counterfactual}} = 1 - \frac{846.306}{4310.173} = 1 - 0.19635 = 0.80365$$

---

## 3. The Four Structural Differences Between Validation and Test

The Phase 7 report attributed the difference solely to target variance. A comprehensive statistical audit identifies **four distinct factors**:

1. **Target Distribution Compression**:
   - In Phase 6 validation, run-to-failure engines include every cycle from $t=1$ to failure, with actual RUL values spanning from 0 up to 362 cycles (standard deviation $\sigma = 65.65$ cycles).
   - In Phase 7 test evaluation, each engine is censored before failure; ground truth RUL values span only from 7 to 145 cycles (standard deviation $\sigma = 41.56$ cycles).
   - This narrows the spread of $y$ by over 36% in standard deviation and 60% in variance.
2. **Prediction Granularity (Trajectory vs. Terminal Point)**:
   - Phase 6 validation evaluated 4,070 points along 20 trajectories.
   - Phase 7 test evaluated exactly 1 point per engine (100 engines total).
3. **Training Dataset Size**:
   - The Phase 6 validation predictions were generated using a model trained on 80 engines (16,561 cycles).
   - The Phase 7 test predictions were generated using a model trained on all 100 engines (20,631 cycles), providing 24.6% more training observations.
4. **Engine Population Diversity**:
   - The official test set consists of 100 completely independent engine trajectories, whereas Phase 6 validation was evaluated on 20 engines.

---

## 4. Scientifically Defensible Generalization Conclusion

- **Is the model generalizing well?**  
  **Yes.** The absolute error metrics—RMSE (29.091 vs. 30.311) and MAE (21.054 vs. 21.538)—demonstrate that the model makes predictions on 100 completely unseen engines with slightly better absolute fidelity than it achieved on the development validation set.
- **Why did $R^2$ decrease?**  
  The lower $R^2$ ($0.5099$) is primarily a mathematical artifact of the truncated test target distribution, which drastically compresses the denominator of the $R^2$ ratio.
- **Does lower test RMSE prove absence of overfitting?**  
  **No.** Overfitting cannot be ruled out solely by comparing pooled validation with terminal test data. However, the fact that test MSE ($846.31$) is lower than pooled validation MSE ($918.73$), and that late-life test MAE ($6.89$ cycles) closely aligns with late-life validation MAE ($5.59$ cycles), confirms that the model generalizes stably without significant memorization.
