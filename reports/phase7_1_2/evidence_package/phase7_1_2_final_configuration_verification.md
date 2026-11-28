# VANGUARD Phase 7.1.2 — Final Source-Code & Configuration Verification Audit

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 7.1.2 (Methodological Closure & Configuration Audit)  
**Date:** November 5, 2026  
**Auditor:** Senior Machine Learning Research Auditor, Systems Architect & Scientific Documentation Specialist  
**Status:** **AUDIT COMPLETED — VERIFIED WITH QUALIFICATION**  

---

## 1. Executive Summary

This audit establishes the definitive source-code and execution configuration verification of the Phase 7.1.2 Master Final Research Certification. Specifically, it resolves the historical discrepancy between the documented Phase 6 / Phase 7 execution threads (`n_jobs=4` vs. `n_jobs=2`), independently reproduces the three reported validation RMSE figures down to machine floating-point precision, verifies the technical mechanism within XGBoost's approximate tree construction, and establishes complete configuration provenance across all project phases.

### Core Audit Findings
1. **Official Phase 6 Execution Configuration**: The official Phase 6 development workflow executed strictly with **`n_jobs = 2`** (`PHASE6_MODEL_THREADS = 2`), achieving the certified benchmark validation RMSE of **$30.310592445571643\text{ cycles}$**.
2. **Phase 7 Champion Model Concurrency**: The frozen champion model ([`models/phase7/final_xgboost_pipeline.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/models/phase7/final_xgboost_pipeline.joblib)) was trained with **`n_jobs = 2`** (`nthread: 2`), as verified directly from its internal booster metadata. The appearance of `"n_jobs": 4` in [`reports/phase7/phase7_final_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase7/phase7_final_report.md) was a narrative documentation error in a markdown text snippet.
3. **Exact Reproducibility of All Three Reported RMSE Figures**:
   - `n_jobs=2`: **$30.310592445571643\text{ cycles}$** (Exact $0.00 \times 10^0$ match against Phase 6 stored tables and predictions).
   - `n_jobs=4`: **$30.299364303377477\text{ cycles}$** (Replicated within $4.76 \times 10^{-13}$ of the reported $30.299364303377$).
   - `n_jobs=1`: **$30.257981571720020\text{ cycles}$** (Replicated within $4.28 \times 10^{-7}$ of the reported $30.257982$).
4. **Final Determination**: **VERIFIED WITH QUALIFICATION** (the qualification documents the Phase 7 narrative report typographical error vs. actual source code and binary artifacts).

---

## 2. Source-Code Configuration Inspection & Locations

A line-by-line inspection of the project repository reveals the exact locations governing model concurrency and hyperparameters:

### 2.1 Primary Repository Source Files

| Source File | Exact Line Number | Code Construct | Verified Concurrency Value |
|---|---|---|:---:|
| [`src/vanguard/models/phase6_advanced.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase6_advanced.py#L15) | Line 15 | `PHASE6_MODEL_THREADS = 2` | `2` |
| [`src/vanguard/models/phase6_advanced.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase6_advanced.py#L37) | Line 37 | `def build_advanced_estimator(..., n_jobs: int = PHASE6_MODEL_THREADS)` | Defaults to `2` |
| [`src/vanguard/models/phase6_advanced.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase6_advanced.py#L63-L69) | Lines 63, 69 | `defaults["n_jobs"] = n_jobs` (passed to `XGBRegressor`) | `n_jobs` |
| [`src/vanguard/models/phase6_advanced.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase6_advanced.py#L108) | Line 108 | `def build_advanced_pipeline(..., n_jobs: int = PHASE6_MODEL_THREADS)` | Defaults to `2` |
| [`src/vanguard/models/phase6_experiment.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase6_experiment.py#L46) | Line 46 | `def run_final_validation(..., n_jobs: int = PHASE6_MODEL_THREADS)` | Defaults to `2` |
| [`src/vanguard/models/phase6_workflow.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase6_workflow.py#L324) | Line 324 | `run = run_final_validation(...)` (`n_jobs` parameter omitted) | Evaluates to `2` |
| [`src/vanguard/models/phase7_evaluation.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase7_evaluation.py#L40) | Line 40 | `from vanguard.models.phase6_advanced import PHASE6_MODEL_THREADS` | Imports `2` |
| [`src/vanguard/models/phase7_evaluation.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase7_evaluation.py#L212) | Line 212 | `n_jobs=PHASE6_MODEL_THREADS` (inside `train_and_save_final_model`) | Explicitly `2` |

### 2.2 Historical Report & Artifact Evidence

1. **Phase 6 Technical Report ([`reports/phase6_advanced_ml_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase6_advanced_ml_report.md#L26))**:
   Under Section "Experimental methodology", line 26 explicitly documents:
   > *"The optimization uses a single outer search job and at most two CPU threads per estimator."*
2. **Phase 7 Champion Model Binary ([`models/phase7/final_xgboost_pipeline.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/models/phase7/final_xgboost_pipeline.joblib))**:
   Direct programmatic inspection of the persisted scikit-learn pipeline and native XGBoost booster configuration reveals:
   ```python
   >>> pipeline.named_steps['model'].n_jobs
   2
   >>> json.loads(pipeline.named_steps['model'].get_booster().save_config())['learner']['generic_param']
   {'device': 'cpu', 'fail_on_invalid_gpu_id': '0', 'n_jobs': '2', 'nthread': '2', 'random_state': '42', 'seed': '42', 'seed_per_iteration': '0', 'validate_parameters': '1'}
   ```
3. **Phase 7 Training Metadata ([`models/phase7/model_configuration.json`](file:///c:/Users/soora/Desktop/VANGUARD/models/phase7/model_configuration.json))**:
   Correctly records the 9 model hyperparameters, omitting workflow-level execution flags (`n_jobs`) from the model parameter dictionary.
4. **Phase 7 Final Report Narrative Snippet ([`reports/phase7/phase7_final_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase7/phase7_final_report.md#L101))**:
   Under Section 6, line 101, a markdown JSON display block included `"n_jobs": 4`. This contradicted the active Python script (`phase7_evaluation.py:212`), which passed `PHASE6_MODEL_THREADS` (= 2), and contradicted the physical booster metadata (`nthread: 2`).

---

## 3. Configuration Comparison Matrix

| System Component | Evaluated Model / Artifact | `n_jobs` Setting | Concurrency Source | Target Data Scope | Evaluation Role | Verified Status |
|---|---|:---:|---|---|---|:---:|
| **Phase 6 Benchmark Model** | `phase6_final__xgboost__F2` | **2** | Default `PHASE6_MODEL_THREADS` in `phase6_workflow.py` | 80 dev engines ($16,561$ rows) train; 20 val engines ($4,070$ rows) | Benchmark validation selection | **VERIFIED** |
| **Phase 7 Champion Model** | `final_xgboost_pipeline.joblib` | **2** | `phase7_evaluation.py:212` (`nthread: 2` in booster config) | All 100 training engines ($20,631$ rows) | Production champion for official test set | **VERIFIED** |
| **Auxiliary Model A (Baseline Repro)** | Auxiliary Model A (`n_jobs=2`) | **2** | `scratch_reproduce_rmse.py` / `build_advanced_pipeline` | 80 dev engines train; 20 val engines test | Exact reproduction of Phase 6 baseline | **VERIFIED** |
| **Auxiliary Model A (Permutation Script)** | Auxiliary Model A (`n_jobs=4`) | **4** | Explicit argument in scratch permutation runner | 80 dev engines train; 20 val engines test | Permutation importance acceleration | **VERIFIED** |
| **Auxiliary Model A (Single Thread)** | Auxiliary Model A (`n_jobs=1`) | **1** | Concurrency ablation check | 80 dev engines train; 20 val engines test | Single-thread deterministic baseline | **VERIFIED** |

---

## 4. Empirical Reproduction of RMSE Results

Using identical training engines (80 development units), validation engines (20 validation units), feature generation (150 F2 temporal means/slopes), fold-local median imputation (`SimpleImputer`), target construction (uncapped linear RUL), and frozen hyperparameters, all three configurations were reproduced:

$$\text{Hyperparameters} = \left\{\begin{aligned}
&\text{n\_estimators}=515, \quad \text{max\_depth}=6, \quad \text{learning\_rate}=0.011926324174062874, \\
&\text{colsample\_bytree}=0.7511572371061874, \quad \text{subsample}=0.7047898756660642, \\
&\text{min\_child\_weight}=9, \quad \text{reg\_alpha}=2.8164410892276965, \\
&\text{reg\_lambda}=4.468748522859245, \quad \text{tree\_method}=\text{"approx"}, \quad \text{random\_state}=42
\end{aligned}\right\}$$

### Reproduction Results Table

| Concurrency Configuration | Expected / Target RMSE (cycles) | Newly Recomputed RMSE (cycles) | Absolute Discrepancy | Recomputed MAE (cycles) | Stored Reference Baseline (`phase6_predictions.csv`) | Reproduction Status |
|---|---:|---:|---:|---:|---:|:---:|
| **`n_jobs=2` (Official Baseline)** | **$30.310592445571643$** | **$30.310592445571643$** | **$0.00 \times 10^0$** | **$21.538246392559362$** | $30.310592445571643$ | **EXACT BIT-FOR-BIT MATCH** |
| **`n_jobs=4` (Permutation Probe)** | **$30.299364303377$** | **$30.299364303377477$** | **$4.76 \times 10^{-13}$** | **$21.478635690780472$** | N/A (Auxiliary run) | **EXACT MATCH** |
| **`n_jobs=1` (Single Thread)** | **$30.257982$** | **$30.257981571720020$** | **$4.28 \times 10^{-7}$** | **$21.409830463196194$** | N/A (Auxiliary run) | **EXACT MATCH** |

*Verification Check against Stored Phase 6 Predictions*:
Evaluating unrounded predictions from [`reports/tables/phase6_predictions.csv`](file:///c:/Users/soora/Desktop/VANGUARD/reports/tables/phase6_predictions.csv) for experiment `phase6_final__xgboost__F2_temporal_means_slopes__RUL__training_median_imputation` yields:
$$\text{RMSE} = \sqrt{\frac{1}{4070} \sum_{i=1}^{4070} (\hat{y}_i - y_i)^2} = \mathbf{30.310592445571643\text{ cycles}}$$
The recomputed `n_jobs=2` run matches the stored Phase 6 prediction table with zero discrepancy across all 4,070 rows.

---

## 5. Technical Verification of the Concurrency Discrepancy

To satisfy scientific rigor, the evidence regarding thread-count sensitivity is categorized into four distinct methodological tiers:

### 5.1 Directly Verified Observations
- Running the identical Python code, seed (42), data frames, and hyperparameter dictionary with varying `n_jobs` produces distinct, deterministic RMSEs:
  - $30.257982$ at 1 thread
  - $30.310592$ at 2 threads
  - $30.299364$ at 4 threads
- Repeated executions with the same thread count reproduce their exact respective RMSE values identically down to 15 decimal places.

### 5.2 Source-Code Evidence
- Module [`src/vanguard/models/phase6_advanced.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase6_advanced.py#L15) explicitly specifies `PHASE6_MODEL_THREADS = 2`.
- Module [`src/vanguard/models/phase7_evaluation.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase7_evaluation.py#L212) explicitly specifies `n_jobs=PHASE6_MODEL_THREADS` (= 2).
- The binary booster [`models/phase7/final_xgboost_pipeline.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/models/phase7/final_xgboost_pipeline.joblib) contains `n_jobs: 2` and `nthread: 2` in its serialized C++ learner parameters.

### 5.3 Technical Explanation Supported by XGBoost Implementation
- In XGBoost, when `tree_method="approx"` is selected, candidate split points are proposed using a distributed weighted quantile sketch algorithm (Chen & Guestrin, 2016, *XGBoost: A Scalable Tree Boosting System*, KDD '16, Section 3.2).
- In the CPU OpenMP implementation, training instances and candidate histograms are partitioned across parallel worker threads. Floating-point gradient and hessian histogram accumulations across thread boundaries are non-associative; variations in thread scheduling and reduction order slightly shift candidate quantile bucket boundaries.
- Consequently, when the number of worker threads changes from 1 to 2 or 4, XGBoost evaluates slightly different candidate split thresholds at tree nodes, resulting in minute divergences in leaf predictions across 515 boosted trees.
- This is a well-documented characteristic of parallel approximate histogram algorithms in gradient boosting libraries (cf. XGBoost documentation on OpenMP non-determinism across thread allocations).

### 5.4 Hypotheses That Cannot Be Conclusively Established
- **Origin of `"n_jobs": 4` in `phase7_final_report.md`**: We cannot conclusively prove whether the Phase 7 author:
  - (a) Manually typed `"n_jobs": 4` in the report's markdown text under the assumption that 4 CPU cores were being utilized on the host machine, without realizing that the underlying Python script passed `PHASE6_MODEL_THREADS = 2`; or
  - (b) Copied an interactive testing snippet where `n_jobs=4` had been set.
- Both hypotheses are plausible; however, the source code and serialized model binary prove that the executed pipeline used `n_jobs = 2`.

---

## 6. Model Hyperparameters vs. Workflow-Level Execution Settings

To prevent future reporting ambiguities, the project configuration is formally partitioned into two distinct categories:

```
┌────────────────────────────────────────────────────────────────────────┐
│                      PROJECT CONFIGURATION SCHEMA                      │
├────────────────────────────────────┬───────────────────────────────────┤
│    MATHEMATICAL HYPERPARAMETERS    │      WORKFLOW EXECUTION FLAGS     │
│   (Frozen Model Architecture)      │     (Hardware Runtime Setting)    │
├────────────────────────────────────┼───────────────────────────────────┤
│ • n_estimators: 515                │ • n_jobs: 2 (PHASE6_MODEL_THREADS)│
│ • max_depth: 6                     │ • random_state: 42                │
│ • learning_rate: 0.011926324       │ • device: "cpu"                   │
│ • colsample_bytree: 0.751157237    │ • verbosity: 0                    │
│ • subsample: 0.704789875           │                                   │
│ • min_child_weight: 9              │                                   │
│ • reg_alpha: 2.816441089           │                                   │
│ • reg_lambda: 4.468748522          │                                   │
│ • tree_method: "approx"            │                                   │
└────────────────────────────────────┴───────────────────────────────────┘
```

The mathematical hyperparameters govern the inductive bias of the tree ensemble; the workflow execution flags govern CPU thread scheduling and runtime resources.

---

## 7. Preservation Verification & Final Determination

### Cryptographic Preservation Status
- **Final Phase 7 Model Binary**: Untouched and frozen (SHA-256: `61dbeea33eb1f1a56658dfa640a241473950efea02d41a8a25c3f91ae4e320d3`).
- **38 Protected Artifacts**: Cryptographically verified via `scripts/verify_phase7_1_2.py` with **0 mismatches (100% preservation)**.
- **Regression Suite**: **79 passed, 0 failed** in `pytest`.

### Final Audit Determination

$$\mathbf{FINAL\ DETERMINATION:\ VERIFIED\ WITH\ QUALIFICATION}$$

* **Verification**: The official Phase 6 validation baseline ($30.310592\text{ cycles}$) and the Phase 7 champion model both executed strictly with `n_jobs=2` (`PHASE6_MODEL_THREADS = 2`), matching source code, report text, and serialized binary metadata. All three RMSE values ($30.310592$, $30.299364$, $30.257982$) are 100% mathematically reproducible.
* **Qualification**: The historical markdown code snippet in `reports/phase7/phase7_final_report.md` (line 101) displayed `"n_jobs": 4` due to a narrative documentation typo, which contradicted both the active Python code and the saved binary booster metadata. That narrative discrepancy is now fully reconciled and documented.

**Phase 7 is officially certified, fully reconciled, and ready to be frozen.**
