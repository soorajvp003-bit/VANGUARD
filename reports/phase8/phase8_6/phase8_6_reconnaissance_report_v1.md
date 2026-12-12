# VANGUARD Phase 8.6 — Repository Reconnaissance & Provenance Audit Report
## Upstream Artifact Inspection, Data Provenance, and Authoritative Input Registry

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_reconnaissance_report_v1.md`  
**Date:** November 8, 2026 (2026-11-08)  
**Author / Governance Lead:** Senior Research Scientist, Predictive Maintenance Engineer, Statistical Methodologist, and Independent Research Governance Auditor  
**Audit Mode:** STRICTLY READ-ONLY (No models executed, no metrics computed)  
**Current Gate Status:** **PHASE 8.6 — PROTOCOL DRAFTED / AWAITING PROJECT OWNER REVIEW AND APPROVAL**

---

## 1. Executive Summary & Purpose

In accordance with the VANGUARD experimental governance mandate, prior to finalizing the experimental protocol for **Phase 8.6 (Failure Risk Analysis & Asymmetric Loss: Dangerous RUL Overestimation and Critical Late-Life Hazard Assessment)**, a comprehensive, read-only reconnaissance of the entire project repository was performed.

The objectives of this reconnaissance were to:
1. Verify the exact byte-level integrity and SHA-256 digests of all designated protected assets.
2. Trace the provenance, feature definitions, and training populations of the frozen Phase 7 champion model and Phase 8.2 conformal calibrator.
3. Establish the epistemic status, schema, column mappings, and sample sizes of all candidate evaluation populations (test snapshots, sequential cycles, validation sets, training sets).
4. Review all upstream Phase 8 preregistration documents, criteria, reports, addenda, and forensic audits (Phase 8.0 through Phase 8.5).
5. Identify all data-governance constraints, population exhaustion issues, and potential methodological vulnerabilities.
6. Compile an authoritative input registry mapping every proposed Phase 8.6 experimental parameter to its verified source file.

---

## 2. Protected Artifact Inventory & Cryptographic Verification

A live, dynamic cryptographic audit of all protected assets was conducted on November 8, 2026. Exactly six designated protected artifacts exist in the repository. All six artifacts match their historical recorded SHA-256 digests byte-for-byte:

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                DESIGNATED PROTECTED ARTIFACT INTEGRITY REGISTRY                         │
├───────────────────────────────────────────────────────────┬───────────┬─────────────────────────────────┤
│ Relative Artifact Path                                    │ Size (B)  │ Verified SHA-256 Digest         │
├───────────────────────────────────────────────────────────┼───────────┼─────────────────────────────────┤
│ models/phase7/final_xgboost_pipeline.joblib               │ 2,163,564 │ 9a440c6c5c54cb1c9471368869166c0f│
│                                                           │           │ 037b8e121f54fc5551bb60eaa2a1a6ce│
├───────────────────────────────────────────────────────────┼───────────┼─────────────────────────────────┤
│ models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib│ 65,710  │ d9ed1aa5e07209da642cf1e626dc11a3│
│                                                           │           │ 0cf51411f9c0d1dfc4c562b5b98b7709│
├───────────────────────────────────────────────────────────┼───────────┼─────────────────────────────────┤
│ data/raw/CMAPSS/train_FD001.txt                           │ 3,515,356 │ 963b5e22825b34d8b21c69e1aeb4af3e│
│                                                           │           │ 647050eb672ee8834ba4b5d91d2de0f8│
├───────────────────────────────────────────────────────────┼───────────┼─────────────────────────────────┤
│ data/raw/CMAPSS/test_FD001.txt                            │ 2,228,855 │ 3cda7109ce17bafb5443f2ac926cfcf8│
│                                                           │           │ 8154b941b8c4cf95eb55d1ddd6f52851│
├───────────────────────────────────────────────────────────┼───────────┼─────────────────────────────────┤
│ data/raw/CMAPSS/RUL_FD001.txt                             │ 429       │ a19c8ec94931949d0485bdc35118206e│
│                                                           │           │ 9c81c4547b422efb9cf86f4ceddbceca│
├───────────────────────────────────────────────────────────┼───────────┼─────────────────────────────────┤
│ results/phase8/phase8_5_sealed_test_predictions.csv       │ 990,307   │ f3d386967df331b2eed391854d710098│
│                                                           │           │ 94d22eebe4b6f432035b05776f31eadb│
└───────────────────────────────────────────────────────────┴───────────┴─────────────────────────────────┘
```

*Cryptographic Verification Protocol Mandate:*
In Phase 8.6, read access to these six artifacts must be strictly read-only. No script, process, or temporary buffer may modify, overwrite, move, or re-save any of these files.

---

## 3. Champion Model & Calibrator Provenance Audit

### 3.1 Champion Model: `models/phase7/final_xgboost_pipeline.joblib`
- **Model Architecture:** Scikit-learn Pipeline encapsulating feature preprocessing and an `XGBRegressor`.
- **Hyperparameter Configuration:** (Authoritative source: [`models/phase7/model_configuration.json`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase7/model_configuration.json))
  - `n_estimators`: 515
  - `learning_rate`: 0.011926324174062874
  - `max_depth`: 6
  - `subsample`: 0.7047898756660642
  - `colsample_bytree`: 0.7511572371061874
  - `min_child_weight`: 9
  - `reg_alpha`: 2.8164410892276965
  - `reg_lambda`: 4.468748522859245
  - `tree_method`: `"approx"`
  - `random_seed`: 42
- **Feature Pipeline:** 150 engineered predictors (`F2_temporal_means_slopes`) derived from rolling window statistics ($w \in \{5, 10, 20\}$) across 14 operational sensor channels and settings. (Authoritative source: [`models/phase7/feature_manifest.json`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase7/feature_manifest.json)).
- **Training Population:**
  - Trained on **all 100 engines** of `train_FD001.txt` ($N = 20,631\text{ rows}$).
  - Target capping: Pieces-wise linear RUL target capped at $RUL_{\text{cap}} = 125\text{ cycles}$.
  - **Governance Consequence:** Because the champion model was trained on the entirety of `train_FD001.txt`, no subset of `train_FD001.txt` can serve as an independent holdout population for evaluating the champion in Phase 8.6.

### 3.2 Conformal Calibrator: `models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib`
- **Methodology:** Inductive Split-Conformal Prediction (non-conformity score: absolute residual $|y - \hat{y}|$).
- **Calibration Partition:** Fitted on the 20 held-out validation engines from the Phase 2 split report ($4,070\text{ cycles}$):
  `Units: [1, 5, 11, 13, 19, 23, 31, 32, 34, 40, 45, 46, 54, 71, 74, 77, 78, 81, 84, 91]`.
- **Calculated Non-Conformity Quantiles:**
  - $\hat{q}_{0.90} = 17.602138\text{ cycles}$ ($90\%$ nominal confidence).
  - $\hat{q}_{0.95} = 20.038561\text{ cycles}$ ($95\%$ nominal confidence).
- **Interval Bounds:** $[\max(0, \hat{y}_i - \hat{q}_\alpha), \hat{y}_i + \hat{q}_\alpha]$.

---

## 4. Evaluation Populations & Data Schema Audit

The repository contains three primary tabular data structures relevant to Phase 8.6:

### 4.1 Population A: Official Test Terminal Snapshots ($N = 100\text{ engines}$)
- **Source File:** Derived by taking the terminal cycle $T_i = \max(t)$ for each unit in `data/raw/CMAPSS/test_FD001.txt` and joining with `data/raw/CMAPSS/RUL_FD001.txt`.
- **Sample Size:** Exactly 100 engine units.
- **Wear Cohort Stratification:** (Preregistered Phase 8.0 / verified Phase 8.5)
  - **Stage 1 (Terminal Imminent):** $0 \le y \le 10\text{ cycles}$ $\rightarrow$ $N = 7$ engines ($7.0\%$).
  - **Stage 2 (Late Critical):** $11 \le y \le 30\text{ cycles}$ $\rightarrow$ $N = 18$ engines ($18.0\%$).
  - **Stage 3 (Mid-Late Advisory):** $31 \le y \le 50\text{ cycles}$ $\rightarrow$ $N = 8$ engines ($8.0\%$).
  - **Stage 4 (Mid-Life Operational):** $51 \le y \le 100\text{ cycles}$ $\rightarrow$ $N = 34$ engines ($34.0\%$).
  - **Stage 5 (Early-Life Healthy):** $y > 100\text{ cycles}$ $\rightarrow$ $N = 33$ engines ($33.0\%$).
- **Combined Late-Life Horizons:**
  - $H_1$ ($y \le 10\text{ c}$): $N = 7$ engines.
  - $H_2$ ($y \le 30\text{ c}$): $N = 25$ engines ($7 + 18$).
  - $H_3$ ($y \le 50\text{ c}$): $N = 33$ engines ($7 + 18 + 8$).

### 4.2 Population B: Official Test Sequential Cycles ($N = 13,096\text{ cycles}$)
- **Source File:** [`results/phase8/phase8_5_sealed_test_predictions.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_sealed_test_predictions.csv).
- **Exact Schema:**
  - `unit_number` (int): Engine identifier ($1 \dots 100$).
  - `time_in_cycles` (int): Operational flight cycle index ($1 \dots T_i$).
  - `predicted_rul` (float64): Unrounded point prediction $\hat{y}_{i,t}$.
  - `lower_90` (float64): Conformal lower bound at $90\%$ confidence ($\max(0, \hat{y} - 17.6021)$).
  - `upper_90` (float64): Conformal upper bound at $90\%$ confidence ($\hat{y} + 17.6021$).
  - `lower_95` (float64): Conformal lower bound at $95\%$ confidence ($\max(0, \hat{y} - 20.0386)$).
  - `upper_95` (float64): Conformal upper bound at $95\%$ confidence ($\hat{y} + 20.0386$).
- **Reconstructed Ground Truth:**
  $$y_{i,t} = T_i - t + RUL_i^{\text{ref}}$$
- **Sequential Wear Cohort Counts:**
  - Stage 1 ($0 \le y \le 10\text{ c}$): $n = 17$ cycles ($0.13\%$).
  - Stage 2 ($11 \le y \le 30\text{ c}$): $n = 315$ cycles ($2.41\%$).
  - Stage 3 ($31 \le y \le 50\text{ c}$): $n = 554$ cycles ($4.23\%$).
  - Stage 4 ($51 \le y \le 100\text{ c}$): $n = 2,308$ cycles ($17.62\%$).
  - Stage 5 ($y > 100\text{ c}$): $n = 9,902$ cycles ($75.61\%$).
  - Total: $n = 13,096$ observations across 100 engines.

### 4.3 Population C: Phase 2 Inductive Validation Set ($N = 20\text{ engines}$, $4,070\text{ cycles}$)
- **Source File:** Documented in [`data/processed/split_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/data/processed/split_report.md).
- **Units:** `[1, 5, 11, 13, 19, 23, 31, 32, 34, 40, 45, 46, 54, 71, 74, 77, 78, 81, 84, 91]`.
- **Note:** While used to calibrate the conformal intervals in Phase 8.2, these engines were included in the Phase 7 training run. They cannot be used as an independent validation holdout for model point predictions.

---

## 5. Review of Upstream Phase 8 Protocols & Findings

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   UPSTREAM PHASE FINDINGS & STATUS MATRIX                              │
├───────────┬───────────────────────────────────┬───────────────────┬────────────────────────────────────┤
│ Phase     │ Focus                             │ Formal Verdict    │ Key Finding Relevant to Phase 8.6  │
├───────────┼───────────────────────────────────┼───────────────────┼────────────────────────────────────┤
│ Phase 8.0 │ Research Questions & Hypotheses   │ PREREGISTERED     │ Locked RQ6, H6, and Gate 8.6       │
│           │ Acceptance Criteria               │ LOCKED            │ criteria: DOR_15 <= 6.0%, UBBF=0%  │
├───────────┼───────────────────────────────────┼───────────────────┼────────────────────────────────────┤
│ Phase 8.1 │ Uncertainty Quantification (UQ)   │ CERTIFIED         │ Heteroscedastic error expansion:   │
│           │ Residual distribution modeling    │ PASSED            │ variance expands sharply at high y │
├───────────┼───────────────────────────────────┼───────────────────┼────────────────────────────────────┤
│ Phase 8.2 │ Prediction Interval Estimation    │ CERTIFIED         │ Conformal 90% and 95% intervals    │
│           │ Split-conformal calibration       │ PASSED            │ achieve 91.0% and 96.0% coverage   │
├───────────┼───────────────────────────────────┼───────────────────┼────────────────────────────────────┤
│ Phase 8.3 │ Conformal Sharpness Analysis      │ CERTIFIED         │ Interval width contracts 6.15x     │
│           │ Conditional efficiency            │ PASSED            │ from Stage 5 down to Stage 1       │
├───────────┼───────────────────────────────────┼───────────────────┼────────────────────────────────────┤
│ Phase 8.4 │ Sensor Noise Robustness           │ CONDITIONALLY     │ Model robust to Gaussian noise;    │
│           │ Stress testing (sigma=0.01..0.10) │ CERTIFIED         │ dual-population qualification noted│
├───────────┼───────────────────────────────────┼───────────────────┼────────────────────────────────────┤
│ Phase 8.5 │ Fine-Grained Life-Stage Robustness│ CLOSED WITH       │ Track A Certified; Track B Failed; │
│           │ Monotonicity & Trajectory Jitter  │ QUALIFICATIONS    │ Error non-monotonic; 145 jumps in  │
│           │                                   │                   │ Stage 5; 0 jumps in Stage 1 & 2    │
└───────────┴───────────────────────────────────┴───────────────────┴────────────────────────────────────┘
```

### Critical Findings from Phase 8.5 Directly Impinging on Phase 8.6:
1. **Error Non-Monotonicity (Hypothesis H5 & CRIT-8.5.1 Failure):**
   - Stage 2 MedAE ($5.45\text{ c}$) was higher than Stage 3 MedAE ($4.66\text{ c}$).
   - Stage 4 MedAE ($29.57\text{ c}$) was higher than Stage 5 MedAE ($18.89\text{ c}$).
   - In late life ($y \le 50\text{ c}$), the champion model exhibits a slight positive bias in Stage 2 ($+6.11\text{ c}$) and Stage 3 ($+1.98\text{ c}$), creating the exact condition that triggers dangerous overestimation.
2. **Terminal Grounding Precision (`CRIT-8.5.2` Passed Decisively):**
   - In Stage 1 ($0 \le y \le 10\text{ c}$), MedAE was **$2.0108\text{ cycles}$** ($95\%\text{ CI: } [1.44, 2.99]\text{ c}$), with low bias ($+0.34\text{ c}$).
   - This indicates that inside the emergency grounding window ($y \le 10$), the model point predictions are tightly centered near failure.
3. **NASA Asymmetric Penalty Concentration:**
   - Over **$99.3\%$** of the fleet-wide NASA asymmetric penalty is incurred by engines in Stage 4 ($29.0\%$) and Stage 5 ($70.3\%$).
   - In late life ($y \le 50$), total NASA penalty was only $82.34$ points ($0.63\%$ of fleet total).
4. **Trajectory Jitter Distribution:**
   - Jumps $> 30\text{ cycles}$ occurred almost exclusively in Stage 5 ($145 / 158 = 91.8\%$).
   - In Stages 1 and 2 ($y \le 30$), **zero jumps $> 30\text{ cycles}$ occurred**.

---

## 6. Critical Data-Governance Restrictions & Holdout Analysis

### 6.1 Epistemic Status of the 100 Official Test Engines
- During Phase 8.5, the file `data/raw/CMAPSS/RUL_FD001.txt` was unsealed, and test residuals were computed.
- **Epistemic Conclusion:** The 100 test engines can **no longer be characterized as an untouched, blind holdout**.
- Evaluating these 100 engines in Phase 8.6 constitutes **retrospective exploratory validation**.
- While Phase 8.0 preregistered Gate 8.6 criteria on these engines, the evaluation must be explicitly transparent about this retrospective status. No claim of untouched blind confirmation may be made.

### 6.2 Exhaustion of FD001 Data
- All 100 engines of `train_FD001.txt` were used to fit the Phase 7 champion model.
- All 100 engines of `test_FD001.txt` have had their ground truth exposed.
- **Result:** There are **zero virgin engines** remaining in the NASA C-MAPSS FD001 dataset.
- To execute a genuinely independent confirmatory validation in the future, the project must design a transfer validation study (e.g., using single-operating-condition engines from C-MAPSS FD003, or synthetic turbofan simulation trajectories).

### 6.3 Repeated-Measures Structure of Sequential Telemetry
- The $13,096$ sequential test cycles are longitudinal measurements across the same 100 engines (mean trajectory length: $130.96\text{ cycles}$).
- **Prohibition:** Individual cycles cannot be treated as independent identically distributed (i.i.d.) observations.
- All statistical uncertainty estimation, confidence intervals, and hypothesis tests must use **engine-level clustered resampling**.

---

## 7. Authoritative Input Registry for Phase 8.6

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                     PHASE 8.6 AUTHORITATIVE INPUT REGISTRY                             │
├───────────────────────────────┬───────────────────────────────────────────────────┬────────────────────┤
│ Proposed Experimental Input   │ Exact Authoritative Source File                   │ Verified Digest    │
├───────────────────────────────┼───────────────────────────────────────────────────┼────────────────────┤
│ Champion Pipeline             │ models/phase7/final_xgboost_pipeline.joblib       │ 9a440c6c5c54cb1c...│
│ Conformal Calibrator          │ models/phase8/auxiliary/phase8_2_...calibrator    │ d9ed1aa5e07209da...│
│ Raw Test Telemetry            │ data/raw/CMAPSS/test_FD001.txt                    │ 3cda7109ce17bafb...│
│ Raw Terminal Ground Truth     │ data/raw/CMAPSS/RUL_FD001.txt                     │ a19c8ec94931949d...│
│ Sealed Test Predictions (CSV) │ results/phase8/phase8_5_sealed_test_predictions.cs│ f3d386967df331b2...│
│ Phase 8.0 Acceptance Gate     │ reports/phase8/phase8_0_acceptance_criteria.md    │ Text match         │
│ Phase 8.0 Research Questions  │ reports/phase8/phase8_0_research_questions_and... │ Text match         │
│ Phase 8.0 Metrics Spec        │ reports/phase8/phase8_0_statistical_metrics_sp... │ Text match         │
│ Phase 8.5 Lifestage Metrics   │ results/phase8/phase8_5_lifestage_metrics.csv     │ CSV match          │
│ Phase 8.5 Trajectory Stability│ results/phase8/phase8_5_trajectory_stability.csv  │ CSV match          │
│ Phase 8.5 Final Closure Record│ reports/phase8/phase8_5_final_closure_record_v2.md│ v2 record match    │
└───────────────────────────────────────────────────────────────────────────────────┴────────────────────┘
```

---

## 8. Reconnaissance Sign-Off & Status Determination

This reconnaissance confirms that all required inputs for Phase 8.6 are present, cryptographically verified, and fully understood in terms of data provenance and statistical limitations.

**Execution Status:** **NO EXPERIMENTS EXECUTED — PLANNING ONLY**  
**Gate Status:** **PHASE 8.6 — PROTOCOL DRAFTED / AWAITING PROJECT OWNER REVIEW AND APPROVAL**
