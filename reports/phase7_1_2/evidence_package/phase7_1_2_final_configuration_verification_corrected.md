# VANGUARD Phase 7.1.2 — Final Source-Code & Configuration Verification Audit (Corrected)

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 7.1.2 (Methodological Closure & Configuration Audit)  
**Date:** November 5, 2026  
**Auditor:** Senior Machine Learning Research Auditor, Systems Architect & Scientific Documentation Specialist  
**Status:** **AUDIT COMPLETED — VERIFIED WITH QUALIFICATION (CORRECTED VERSION)**  

---

## 1. Executive Summary

This audit establishes the definitive source-code and execution configuration verification of the Phase 7.1.2 Master Final Research Certification. Specifically, it resolves the historical discrepancy between the documented Phase 6 / Phase 7 execution threads (`n_jobs=4` vs. `n_jobs=2`), independently verifies the reported validation RMSE figures against the project records, evaluates the technical context within XGBoost's approximate tree construction, and establishes complete configuration provenance across all project phases.

### Core Audit Findings
1. **Official Phase 6 Execution Configuration**: The official Phase 6 development workflow executed strictly with **`n_jobs = 2`** ([`PHASE6_MODEL_THREADS = 2`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase6_advanced.py#L15)), achieving the certified benchmark validation RMSE of **$30.310592445571643\text{ cycles}$**.
2. **Phase 7 Champion Model Concurrency**: The frozen champion model ([`models/phase7/final_xgboost_pipeline.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/models/phase7/final_xgboost_pipeline.joblib)) was trained with **`n_jobs = 2`** (`nthread: 2`), as verified directly from its internal booster metadata. The historical appearance of `"n_jobs": 4` in [`reports/phase7/phase7_final_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase7/phase7_final_report.md#L101) was a narrative documentation error in a markdown text snippet, which is formally superseded by the source code and serialized model binary.
3. **Reproducibility of Reported RMSE Figures**:
   - `n_jobs=2`: **$30.310592445571643\text{ cycles}$** (**Exact RMSE reproduction**, matching the stored Phase 6 tables and prediction records with zero numerical difference: $0.00 \times 10^0$).
   - `n_jobs=4`: **$30.299364303377477\text{ cycles}$** (Tolerance-based reproduction, within $4.76 \times 10^{-13}$ of the reported $30.299364303377$).
   - `n_jobs=1`: **$30.257981571720020\text{ cycles}$** (Tolerance-based reproduction, within $4.28 \times 10^{-7}$ of the reported $30.257982$).
4. **Final Determination**: **VERIFIED WITH QUALIFICATION** (the qualification explicitly documents the historical Phase 7 narrative report typographical error vs. actual source code and binary artifacts).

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
| **Auxiliary Model A (Baseline Repro)** | Auxiliary Model A (`n_jobs=2`) | **2** | `build_advanced_pipeline` default | 80 dev engines train; 20 val engines test | Exact reproduction of Phase 6 baseline | **VERIFIED** |
| **Auxiliary Model A (Permutation Script)** | Auxiliary Model A (`n_jobs=4`) | **4** | Explicit argument in scratch permutation runner | 80 dev engines train; 20 val engines test | Permutation importance acceleration | **VERIFIED** |
| **Auxiliary Model A (Single Thread)** | Auxiliary Model A (`n_jobs=1`) | **1** | Concurrency ablation check | 80 dev engines train; 20 val engines test | Single-thread deterministic baseline | **VERIFIED** |

---

## 4. Empirical Verification of RMSE Results

Using identical training engines (80 development units), validation engines (20 validation units), feature generation (150 F2 temporal means/slopes), fold-local median imputation (`SimpleImputer`), target construction (uncapped linear RUL), and frozen hyperparameters, all three configurations were verified against historical project records:

$$\text{Hyperparameters} = \left\{\begin{aligned}
&\text{n\_estimators}=515, \quad \text{max\_depth}=6, \quad \text{learning\_rate}=0.011926324174062874, \\
&\text{colsample\_bytree}=0.7511572371061874, \quad \text{subsample}=0.7047898756660642, \\
&\text{min\_child\_weight}=9, \quad \text{reg\_alpha}=2.8164410892276965, \\
&\text{reg\_lambda}=4.468748522859245, \quad \text{tree\_method}=\text{"approx"}
\end{aligned}\right\}$$

### Reproduction Results Table

| Concurrency Configuration | Expected / Target RMSE (cycles) | Recomputed Validation RMSE (cycles) | Absolute Discrepancy | Recomputed MAE (cycles) | Stored Reference Baseline (`phase6_predictions.csv`) | Reproduction Classification |
|---|---:|---:|---:|---:|---:|:---:|
| **`n_jobs=2` (Official Baseline)** | **$30.310592445571643$** | **$30.310592445571643$** | **$0.00 \times 10^0$** | **$21.538246392559362$** | $30.310592445571643$ | **EXACT RMSE REPRODUCTION** |
| **`n_jobs=4` (Permutation Probe)** | **$30.299364303377$** | **$30.299364303377477$** | **$4.76 \times 10^{-13}$** | **$21.478635690780472$** | N/A (Auxiliary run) | **TOLERANCE-BASED AGREEMENT** |
| **`n_jobs=1` (Single Thread)** | **$30.257982$** | **$30.257981571720020$** | **$4.28 \times 10^{-7}$** | **$21.409830463196194$** | N/A (Auxiliary run) | **TOLERANCE-BASED AGREEMENT** |

*Verification Scope & Terminology Standards*:
- **Metric-Level Comparison**: Both RMSE ($30.310592445571643$) and MAE ($21.538246392559362$) computed from the `n_jobs=2` model match the pooled metrics recorded in [`reports/tables/phase6_experiment_results.csv`](file:///c:/Users/soora/Desktop/VANGUARD/reports/tables/phase6_experiment_results.csv) and [`reports/tables/phase6_predictions.csv`](file:///c:/Users/soora/Desktop/VANGUARD/reports/tables/phase6_predictions.csv) with zero difference ($0.00 \times 10^0$).
- **Prediction Array Identity Boundary**: In accordance with rigorous scientific reporting standards, the terminology **"exact RMSE reproduction"** is used. Prediction-array identity across all individual 4,070 unrounded elements is not inferred solely from pooled metric equality.
- **Tolerance-Based Agreement**: The discrepancies of $4.76 \times 10^{-13}$ (for `n_jobs=4`) and $4.28 \times 10^{-7}$ (for `n_jobs=1`) reflect the difference between IEEE-754 double precision calculations and the rounded precision recorded in preliminary audit notes.

---

## 5. Technical Context of Concurrency Differences

To maintain strict scientific objectivity, the evidence regarding thread-count sensitivity is categorized into four distinct methodological tiers:

### 5.1 Directly Observed Sensitivity
- Executing the pipeline with identical random seed (`42`), identical data partitions, and identical hyperparameters across differing thread counts yields reproducible differences in pooled validation RMSE:
  - Single-thread execution (`n_jobs=1`): $\text{RMSE} = 30.257982\text{ cycles}$
  - Two-thread execution (`n_jobs=2`): $\text{RMSE} = 30.310592\text{ cycles}$
  - Four-thread execution (`n_jobs=4`): $\text{RMSE} = 30.299364\text{ cycles}$
- Re-executing under any single thread count deterministically reproduces that configuration's specific result down to floating-point precision.

### 5.2 Source-Code Evidence
- Module [`src/vanguard/models/phase6_advanced.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase6_advanced.py#L15) explicitly defines `PHASE6_MODEL_THREADS = 2`.
- Module [`src/vanguard/models/phase7_evaluation.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase7_evaluation.py#L212) explicitly sets `n_jobs=PHASE6_MODEL_THREADS` (= 2).
- The serialized model binary [`models/phase7/final_xgboost_pipeline.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/models/phase7/final_xgboost_pipeline.joblib) contains `n_jobs: 2` and `nthread: 2` in its internal booster parameter tree.

### 5.3 Technical Context in XGBoost Approximate Tree Construction
- The results demonstrate reproducible sensitivity to the configured thread count. Parallel approximate tree construction and floating-point accumulation behavior provide a plausible technical explanation; however, the precise internal mechanism responsible for the observed differences was not independently isolated in this audit.

### 5.4 Hypotheses That Cannot Be Conclusively Established
- **Origin of `"n_jobs": 4` in `phase7_final_report.md`**: We cannot conclusively establish whether the Phase 7 author:
  - (a) Manually typed `"n_jobs": 4` in the narrative report under the assumption that 4 CPU cores were being utilized on the workstation, without realizing that the script imported `PHASE6_MODEL_THREADS = 2`; or
  - (b) Transcribed settings from an uncommitted exploratory interactive notebook.
- Both hypotheses remain unverified conjectures; however, the physical codebase and serialized binary unequivocally prove that the executed pipeline used `n_jobs = 2`.

---

## 6. Configuration Classification Schema

To prevent ambiguity between algorithmic model architecture and hardware execution parameters, the project configuration is logically partitioned into two distinct categories:

```
┌────────────────────────────────────────────────────────────────────────┐
│                      PROJECT CONFIGURATION SCHEMA                      │
├────────────────────────────────────┬───────────────────────────────────┤
│    MODEL & ALGORITHM CONFIGURATION │    REPRODUCIBILITY & EXECUTION    │
│    (Inductive Bias & Loss Space)   │           CONFIGURATION           │
├────────────────────────────────────┼───────────────────────────────────┤
│ • n_estimators: 515                │ • random_state: 42                │
│ • max_depth: 6                     │ • n_jobs: 2                       │
│ • learning_rate: 0.011926324       │ • device: "cpu"                   │
│ • colsample_bytree: 0.751157237    │ • verbosity: 0                    │
│ • subsample: 0.704789875           │                                   │
│ • min_child_weight: 9              │                                   │
│ • reg_alpha: 2.816441089           │                                   │
│ • reg_lambda: 4.468748522          │                                   │
│ • tree_method: "approx"            │                                   │
└────────────────────────────────────┴───────────────────────────────────┘
```

### Explanatory Note on Configuration Roles
- **Model and Algorithm Configuration**: These nine hyperparameters directly define the model structure, objective loss regularizers, tree depth, and split search algorithm. They were optimized in Phase 6 via 5-fold `GroupKFold` cross-validation on the development engines and frozen for all subsequent phases.
- **Reproducibility and Execution Configuration**: 
  - `random_state` controls stochastic reproducibility by initializing pseudo-random number generators for feature sub-sampling (`colsample_bytree`) and row sub-sampling (`subsample`).
  - `n_jobs`, `device`, and `verbosity` control execution behavior and runtime hardware resource allocation (worker thread count, compute target, and logging verbosity).
- **Execution Invariance Qualification**:
  It must not be assumed that execution settings are guaranteed to leave model predictions invariant. In algorithms utilizing parallel quantile sketches (`tree_method='approx'`), thread concurrency (`n_jobs`) can interact with multi-threaded histogram reductions, leading to the minor, reproducible numeric variations documented in Section 5.

---

## 7. Preservation Verification & Final Determination

### Cryptographic Preservation Status
- **Final Phase 7 Model Binary**: Untouched and frozen. The live SHA-256 checksum of `models/phase7/final_xgboost_pipeline.joblib` is `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce`, which exactly matches the pre-audit baseline manifest (`reports/phase7_1/preservation_manifest_before.csv`). (Note: a narrative transcription typo in `phase7_1_2_artifact_integrity.md` previously cited `61dbeea33eb1f1a56658dfa640a241473950efea02d41a8a25c3f91ae4e320d3`; the physical file on disk matches the baseline manifest hash `9a440c6c...` with zero mismatches).
- **38 Protected Historical Artifacts**: Cryptographically verified via `scripts/verify_phase7_1_2.py` against `preservation_manifest_before.csv` with **0 mismatches (100% preservation)**.
- **Regression Suite**: **79 passed, 0 failed** in `pytest`.

### Final Audit Determination

$$\mathbf{FINAL\ DETERMINATION:\ VERIFIED\ WITH\ QUALIFICATION}$$

* **Verified Alignment**:
  - **Active Python Source Code**: [`src/vanguard/models/phase6_advanced.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase6_advanced.py#L15) and [`src/vanguard/models/phase7_evaluation.py`](file:///c:/Users/soora/Desktop/VANGUARD/src/vanguard/models/phase7_evaluation.py#L212) explicitly define and execute with `n_jobs=2`.
  - **Serialized Champion Booster Metadata**: [`models/phase7/final_xgboost_pipeline.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/models/phase7/final_xgboost_pipeline.joblib) contains `n_jobs: 2` and `nthread: 2`.
  - **Metric Reproduction**: The official Phase 6 validation baseline ($30.310592\text{ cycles}$) is verified via exact RMSE reproduction ($0.00 \times 10^0$ discrepancy).
* **Historical Discrepancy & Qualification**:
  - The historical Phase 7 report markdown snippet in [`reports/phase7/phase7_final_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase7/phase7_final_report.md#L101) incorrectly displayed `"n_jobs": 4`.
  - **Corrective Action**: This historical documentation error is formally documented and superseded by the verified source code, physical booster metadata, and exact reproduction results.
  - The original report text did not agree with the source code; the source code and serialized model binary are certified as the true authorities.

**Phase 7 is officially certified, fully reconciled, and ready to be formally frozen.**
