# VANGUARD Phase 8.5 — Post-Execution Forensic Audit Report
## Independent Technical, Statistical, and Reproducibility Audit of Fine-Grained Engine Life-Stage Robustness

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001 Turbofan Degradation Simulation  
**Subphase Under Audit:** Phase 8.5 — Fine-Grained Engine Life-Stage Robustness  
**Audit Type:** Post-Execution Forensic Audit, Statistical Verification & Reproducibility Assessment  
**Audit Mode:** STRICTLY READ-ONLY (Zero modifications to existing code, configurations, models, or data)  
**Lead Auditor:** Independent Senior Machine Learning Research Auditor, Statistical Validation Specialist, Reproducibility Engineer, and Digital Forensics Analyst  
**Date of Audit:** November 6, 2026  
**Audit Document:** [`reports/phase8/phase8_5_post_execution_forensic_audit_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_post_execution_forensic_audit_v1.md)  
**Machine-Readable Audit Record:** [`reports/phase8/phase8_5_post_execution_forensic_audit_v1.json`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_post_execution_forensic_audit_v1.json)  

---

## 1. Executive Summary

This document presents the independent post-execution forensic audit of **VANGUARD Phase 8.5 (Fine-Grained Engine Life-Stage Robustness)**. The audit was conducted under strict read-only constraints in accordance with established forensic engineering protocols. Every underlying dataset, model binary, calibrator, prediction record, intermediate metric table, statistical test, and markdown report was independently examined, hashed, and recalculated from scratch.

### 1.1 Dual-Track Audit Verdict Summary

To maintain scientific objectivity and adhere to modern ML auditing standards, this audit enforces an absolute distinction between **Execution and Methodological Integrity** and **Scientific Outcome / Hypothesis Validity**:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                 VANGUARD PHASE 8.5 AUDIT VERDICTS                      │
├─────────────────────────────────────────────────┬──────────────────────────────────────┤
│ TRACK A: EXECUTION & METHODOLOGICAL INTEGRITY   │ TRACK B: SCIENTIFIC HYPOTHESIS & RQ5 │
├─────────────────────────────────────────────────┼──────────────────────────────────────┤
│ Verdict: CERTIFIED                              │ Verdict: REJECTED / FAILED           │
│ • Byte-level immutability: 100% (6/6 artifacts) │ • CRIT-8.5.1 (MedAE progression):    │
│ • Test-label isolation: PROVEN AUDITABLE        │   FAILED (Stage 2/3 & 4/5 inversion) │
│ • Metric recalculation: 0.000000 discrepancy    │ • RQ5-H5 (MAE progression):          │
│ • Causal feature integrity: FULLY CAUSAL        │   FAILED (Non-monotonic progression) │
│ • Clustered bootstrap: RESAMPLING ACCURATE      │ • CRIT-8.5.2 (Terminal MedAE ≤ 3.5c):│
│ • Zero post-hoc alteration or concealment       │   PASSED (2.0108 cycles observed)    │
│ • Unit tests: 6 of 6 passed                     │ • EXT-8.5.2 (Interval contraction):  │
│                                                 │   PASSED (6.15× width contraction)   │
├─────────────────────────────────────────────────┴──────────────────────────────────────┤
│ OVERALL MILESTONE CLOSURE VERDICT: CONDITIONALLY CERTIFIED                             │
│ The experimental execution, data isolation, and reporting integrity are certified.     │
│ Closure of Phase 8.5 is conditional upon formal project-owner acknowledgment of the   │
│ failed monotonicity criteria and early-life trajectory volatility prior to Phase 8.6. │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

### 1.2 Key Findings at a Glance

1. **Cryptographic Immutability:** All six protected artifacts (Phase 7 champion model, Phase 8.2 conformal calibrator, three raw C-MAPSS FD001 text files, and sealed test predictions) match their expected SHA-256 digests byte-for-byte. Zero unauthorized modifications occurred.
2. **Prediction Sealing & Label Isolation:** Source code inspection, artifact schemas, and file timestamps confirm that all 13,096 sequential test predictions and conformal bounds were computed and sealed into [`results/phase8/phase8_5_sealed_test_predictions.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_sealed_test_predictions.csv) before the official ground-truth file [`data/raw/CMAPSS/RUL_FD001.txt`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/data/raw/CMAPSS/RUL_FD001.txt) was opened.
3. **Exact Numerical Reproducibility:** Independent recalculation of all point metrics (MAE, RMSE, MedAE, Bias), asymmetric NASA loss scores, Winkler interval scores, and empirical conformal coverage percentages matches the reported figures in [`results/phase8/phase8_5_lifestage_metrics.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_lifestage_metrics.csv) down to double-precision machine epsilon ($< 10^{-12}$).
4. **Honest Reporting of Failed Criteria:** The Phase 8.5 research report ([`reports/phase8/phase8_5_lifestage_robustness_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_lifestage_robustness_report.md)) and verification JSON ([`results/phase8/phase8_5_verification.json`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_verification.json)) transparently declare `CRIT-8.5.1` and `RQ5-H5` as **FAIL**. No goalpost shifting, metric substitution, or cohort filtering was attempted.
5. **Statistical Defensibility:** The Jonckheere–Terpstra permutation test ($J = 2581.0, p = 0.00010$) and Spearman rank correlation ($\rho = 0.80, p = 0.104$) were evaluated correctly on the terminal snapshot population. The engine-clustered block bootstrap correctly treated whole engine trajectories as the resampling unit, avoiding artificial degrees-of-freedom inflation.
6. **Dynamic Trajectory Stability Insights:** While terminal imminent error is exceptionally tight ($\text{MedAE} = 2.01\text{ cycles}$), intra-trajectory analysis revealed 158 prediction jumps exceeding $30\text{ cycles}$ across 74 engines. Forensic investigation proved that 145 of these jumps (91.8%) occur exclusively in Stage 5 ($y > 100\text{ cycles}$), where sensor telemetry resides on an un-degraded healthy plateau and tree-based regression splits exhibit leaf jitter. Zero jumps $>30\text{ cycles}$ occurred in Stage 1 ($y \le 10$) or Stage 2 ($11 \le y \le 30$).

---

## 2. Audit Scope and Read-Only Declaration

### 2.1 Mandate and Scope
The auditor was tasked with conducting an exhaustive post-execution digital forensics and statistical audit of Phase 8.5. The scope encompassed:
- Verifying the repository inventory and file integrity.
- Auditing cryptographic hashes of models, datasets, and predictions.
- Assessing protocol compliance against Phase 8.0 preregistered requirements and the Phase 8.5 methodological reconciliation addendum.
- Inspecting cohort partitions, boundary definitions, and sample counts.
- Verifying chronological prediction sealing and test-label insulation.
- Independently recalculating all terminal and sequential metrics.
- Auditing inferential statistical procedures (Jonckheere–Terpstra, Spearman rank, clustered bootstrap).
- Auditing intra-trajectory stability and feature causality.
- Verifying historical alignment with Phase 7 benchmarks.
- Auditing source code, error handling, tests, reports, and generated figures.

### 2.2 Strict Read-Only Execution Declaration
In strict adherence to Section 1 of the audit mandate:
- **Zero existing repository files were modified, overwritten, or moved.**
- No models were trained, fine-tuned, or re-saved.
- No predictions were regenerated or overwritten.
- No experimental criteria or cohort thresholds were modified.
- No Git working tree changes were made (`git status` remains completely clean).
- All independent verification calculations were conducted in-memory or emitted to stdout.
- Only the two authorized audit deliverables (`phase8_5_post_execution_forensic_audit_v1.md` and `phase8_5_post_execution_forensic_audit_v1.json`) are introduced into the repository.

---

## 3. Initial Repository Reconnaissance & Inventory

An exhaustive inspection of the repository was performed. The following inventory reflects the verified status of all assets relevant to Phase 8.5:

| Item Description | Expected Repository Location | File Size (Bytes) | Exists | Forensic Audit Status |
| :--- | :--- | :---: | :---: | :---: |
| **Phase 8.5 Source Implementation** | [`src/vanguard/phase8/phase8_5_lifestage_robustness.py`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/src/vanguard/phase8/phase8_5_lifestage_robustness.py) | 23,593 | YES | Verified (Fully audited) |
| **Phase 8.5 Unit & Governance Tests** | [`tests/test_phase8_5_lifestage.py`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/tests/test_phase8_5_lifestage.py) | 2,782 | YES | Verified (6/6 tests passing) |
| **Phase 8.5 Implementation Log** | [`reports/phase8/phase8_5_implementation_log.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_implementation_log.md) | 2,257 | YES | Verified (Governance records audited) |
| **Phase 8.5 Final Research Report** | [`reports/phase8/phase8_5_lifestage_robustness_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_lifestage_robustness_report.md) | 8,991 | YES | Verified (Consistency audited) |
| **Phase 8.5 Verification JSON** | [`results/phase8/phase8_5_verification.json`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_verification.json) | 4,898 | YES | Verified (Integrity corroborated) |
| **Terminal Sealed Predictions CSV** | [`results/phase8/phase8_5_sealed_test_predictions.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_sealed_test_predictions.csv) | 990,307 | YES | Verified (Sealed & immutable) |
| **Life-Stage Metrics CSV** | [`results/phase8/phase8_5_lifestage_metrics.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_lifestage_metrics.csv) | 4,045 | YES | Verified (100% recalculated) |
| **Trajectory Stability CSV** | [`results/phase8/phase8_5_trajectory_stability.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_trajectory_stability.csv) | 8,833 | YES | Verified (100% recalculated) |
| **Diagnostic Figure 1 (Error Boxes)** | [`reports/figures/phase8/phase8_5_lifestage_error_intervals.png`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/phase8/phase8_5_lifestage_error_intervals.png) | 53,952 | YES | Verified (Rendered accurately) |
| **Diagnostic Figure 2 (Trajectories)** | [`reports/figures/phase8/phase8_5_sequential_trajectories.png`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/phase8/phase8_5_sequential_trajectories.png) | 279,411 | YES | Verified (Rendered accurately) |
| **Phase 8.5 Scope Audit** | [`reports/phase8/phase8_5_preimplementation_scope_audit.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_preimplementation_scope_audit.md) | 31,791 | YES | Verified (Governing baseline) |
| **Methodological Reconciliation Addendum**| [`reports/phase8/phase8_5_methodological_reconciliation_addendum_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_methodological_reconciliation_addendum_v1.md) | 17,625 | YES | Verified (Governing protocol) |
| **Phase 8.0 Master Protocol** | [`reports/phase8/phase8_0_experimental_protocol.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_experimental_protocol.md) | 14,474 | YES | Verified (Preregistration root) |
| **Phase 8.0 Acceptance Criteria** | [`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md) | 8,920 | YES | Verified (Gate criteria root) |
| **Phase 8.0 Hypotheses & RQs** | [`reports/phase8/phase8_0_research_questions_and_hypotheses.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_research_questions_and_hypotheses.md) | 10,033 | YES | Verified (RQ5/H5 root) |
| **Phase 8.0 Dataset Strategy** | [`reports/phase8/phase8_0_dataset_and_validation_strategy.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_dataset_and_validation_strategy.md) | 10,540 | YES | Verified (Cohort rules root) |
| **Phase 8.4 Sensor Robustness Report** | [`reports/phase8/phase8_4_sensor_robustness_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_4_sensor_robustness_report.md) | 32,365 | YES | Verified (Historical predecessor) |
| **Phase 8.4 Documentation Addendum** | [`reports/phase8/phase8_4_documentation_addendum_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_4_documentation_addendum_v1.md) | 19,374 | YES | Verified (Sealed qualification) |
| **Phase 8.4 Addendum Verification Digest** | [`reports/phase8/phase8_4_addendum_verification_v1.txt`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_4_addendum_verification_v1.txt) | 1,349 | YES | Verified (Cryptographic digest) |
| **Phase 8.4 Independent Forensic Audit** | [`reports/phase8_4/phase8_4_independent_forensic_audit.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8_4/phase8_4_independent_forensic_audit.md) | 32,773 | YES | Verified (Predecessor verdict) |
| **Phase 7 Champion Pipeline** | [`models/phase7/final_xgboost_pipeline.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase7/final_xgboost_pipeline.joblib) | 2,163,564 | YES | Verified (Immutable champion) |
| **Phase 8.2 Conformal Calibrator** | [`models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib) | 65,710 | YES | Verified (Immutable calibrator) |
| **Raw Training Telemetry** | [`data/raw/CMAPSS/train_FD001.txt`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/data/raw/CMAPSS/train_FD001.txt) | 3,515,356 | YES | Verified (Raw reference) |
| **Raw Test Telemetry** | [`data/raw/CMAPSS/test_FD001.txt`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/data/raw/CMAPSS/test_FD001.txt) | 2,228,855 | YES | Verified (Raw test data) |
| **Raw Ground Truth Terminal RUL** | [`data/raw/CMAPSS/RUL_FD001.txt`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/data/raw/CMAPSS/RUL_FD001.txt) | 429 | YES | Verified (Official labels) |
| **Frozen Split Report** | [`data/processed/split_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/data/processed/split_report.md) | 1,164 | YES | Verified (Partition manifest) |
| **Phase 7 Reference Report** | [`reports/phase7/phase7_corrected_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase7/phase7_corrected_report.md) | 7,655 | YES | Verified (Benchmark baseline) |
| **Environment Configuration** | [`requirements.txt`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/requirements.txt) | 181 | YES | Verified (Dependency spec) |
| **Build Configuration** | [`pyproject.toml`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/pyproject.toml) | 391 | YES | Verified (Project metadata) |

*Finding:* 100% of expected assets are present at their specified paths. No missing files, phantom references, or corrupted artifacts were encountered.

---

## 4. Cryptographic Integrity Audit

Independent SHA-256 cryptographic hashes were calculated using Python's standard `hashlib` library. The results were compared against the authoritative preregistered digests:

| Protected Artifact Description | Authoritative File Path | File Size (Bytes) | Authoritative Expected SHA-256 | Independently Calculated SHA-256 | Cryptographic Match Status |
| :--- | :--- | :---: | :--- | :--- | :---: |
| **Phase 7 Champion Pipeline** | `models/phase7/final_xgboost_pipeline.joblib` | 2,163,564 | `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce` | `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce` | **EXACT MATCH** |
| **Phase 8.2 Conformal Calibrator** | `models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib` | 65,710 | `d9ed1aa5e07209da642cf1e626dc11a30cf51411f9c0d1dfc4c562b5b98b7709` | `d9ed1aa5e07209da642cf1e626dc11a30cf51411f9c0d1dfc4c562b5b98b7709` | **EXACT MATCH** |
| **Raw Training Telemetry** | `data/raw/CMAPSS/train_FD001.txt` | 3,515,356 | `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8` | `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8` | **EXACT MATCH** |
| **Raw Test Telemetry** | `data/raw/CMAPSS/test_FD001.txt` | 2,228,855 | `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851` | `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851` | **EXACT MATCH** |
| **Raw Ground Truth Terminal RUL** | `data/raw/CMAPSS/RUL_FD001.txt` | 429 | `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca` | `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca` | **EXACT MATCH** |
| **Sealed Test Predictions CSV** | `results/phase8/phase8_5_sealed_test_predictions.csv` | 990,307 | `f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb` | `f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb` | **EXACT MATCH** |

### 4.1 Verification JSON Alignment
Inspection of [`results/phase8/phase8_5_verification.json`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_verification.json) reveals:
- Fields `protected_files_before` and `protected_files_after` record identical digests and byte lengths for all five historical protected assets.
- Field `sealed_prediction_sha256` records `f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb`, perfectly matching the physical artifact on disk.
- Field `protected_artifact_integrity_passed` is set to `true`.

*Conclusion:* Full byte-level integrity is established. None of the protected assets underwent modification during or after Phase 8.5 execution.

---

## 5. Experimental Protocol Compliance

The implementation in `phase8_5_lifestage_robustness.py` was compared against the governing protocol specifications in `phase8_0_experimental_protocol.md`, `phase8_0_acceptance_criteria.md`, `phase8_0_research_questions_and_hypotheses.md`, and `phase8_5_methodological_reconciliation_addendum_v1.md`.

### 5.1 Research Question 5 (RQ5)
- **Protocol Formulation:** Across five RUL life stages, does prognostic precision improve monotonically as engines approach run-to-failure?
- **Compliance Status:** Fully addressed by decomposing both terminal-snapshot ($N=100$) and sequential-trajectory ($N=13,096$) evaluations across the five cohorts.

### 5.2 Canonical Life Stages
The operational lifecycle boundaries defined in code (`STAGES` tuple and `assign_life_stage()` function) are:
- **Stage 1 (Terminal Imminent):** $0 \le y \le 10\text{ cycles}$
- **Stage 2 (Late Critical):** $11 \le y \le 30\text{ cycles}$
- **Stage 3 (Mid-Late Advisory):** $31 \le y \le 50\text{ cycles}$
- **Stage 4 (Mid-Life Operational):** $51 \le y \le 100\text{ cycles}$
- **Stage 5 (Early-Life Healthy):** $y > 100\text{ cycles}$

*Boundary Audit:*
- Integer discrete values: $\{0\dots10\}$, $\{11\dots30\}$, $\{31\dots50\}$, $\{51\dots100\}$, $\{101\dots\infty\}$.
- Verification test `test_life_stage_boundaries_are_exact_and_exhaustive()` in `tests/test_phase8_5_lifestage.py` verifies points: $0, 10, 11, 30, 31, 50, 51, 100, 101, 145$.
- Negative values and non-finite values are explicitly rejected with `ValueError`.
- Boundaries are mutually exclusive and collectively exhaustive. Zero gaps or overlaps exist.

### 5.3 Hypothesis 5 (H5)
- **Mathematical Statement:** $\text{MAE}(0–10) \le \text{MAE}(11–30) \le \text{MAE}(31–50) < \text{MAE}(51–100) < \text{MAE}(>100)$.
- **Implementation Audit:** Implemented in line 323 of `phase8_5_lifestage_robustness.py` as:
  ```python
  h5_mae_progression = bool(mae_order[0] <= mae_order[1] <= mae_order[2] < mae_order[3] < mae_order[4])
  ```
- **Compliance Status:** Exact mathematical implementation.

### 5.4 Confirmatory Acceptance Criteria
- **`CRIT-8.5.1`:** $\text{MedAE}(11–30) \le \text{MedAE}(31–50) < \text{MedAE}(51–100) < \text{MedAE}(>100)$.
  - Code check (lines 316–317): `crit_851 = bool(s2 <= s3 < s4 < s5)`. Correct.
- **`CRIT-8.5.2`:** Stage 1 terminal $\text{MedAE} \le 3.50\text{ cycles}$.
  - Code check (line 318): `crit_852 = bool(medae[STAGES[0][0]] <= 3.50)`. Correct.
- **`CRIT-8.5.3`:** Exactly 100 test engines across the five cohorts with support counts $[7, 18, 8, 34, 33]$.
  - Code check (line 320): `crit_853 = bool(sum(counts) == 100 and counts == EXPECTED_TERMINAL_COUNTS)`. Correct.

### 5.5 Exploratory Criteria
- **`EXT-8.5.1`:** Phase 7 late-life consistency ($y \le 50$, $N=33$: $\text{MAE} \approx 6.89\text{ c}, \text{RMSE} \approx 10.72\text{ c}$). Evaluated correctly.
- **`EXT-8.5.2`:** Stage 1 mean 90% prediction interval width is smaller than Stage 5 ($\bar{W}_{90}(\text{Stage 1}) < \bar{W}_{90}(\text{Stage 5})$). Evaluated correctly.
- **`EXT-8.5.3`:** Sequential trajectory stability and jump analysis ($> 30\text{ cycles}$). Evaluated correctly in `stability_df`.

### 5.6 Integrity Criteria
- **`INT-8.5.1`:** Champion and calibrator immutability (pre- and post-hash verification). Evaluated correctly.
- **`INT-8.5.2`:** Raw dataset immutability. Evaluated correctly.

*Conclusion:* The implementation faithfully adheres to the approved experimental protocol and methodological addendum. Zero goalposts or criteria were altered.

---

## 6. Dataset, Cohort, and Provenance Verification

An independent inspection of the test dataset and cohort stratification logic was conducted:

### 6.1 Cohort Population and Cardinality Verification
1. **Terminal Test Population:** Exactly 100 unique official test engines (`unit_number` $1 \dots 100$) are present in `test_FD001.txt`.
2. **Terminal Extraction Logic:** Grouping by `unit_number` and selecting `.tail(1)` extracts exactly 100 terminal cycles. No engines are omitted or duplicated.
3. **Terminal Cohort Distribution:**
   $$\text{Counts} = [N_1, N_2, N_3, N_4, N_5] = [7, 18, 8, 34, 33], \quad \sum_{k=1}^5 N_k = 100$$
   Exact match to the preregistered cohort specification.
4. **Sequential Trajectory Support:**
   $$\text{Total Cycles} = 13,096$$
   $$\text{Sequential Stage Counts} = [17, 315, 554, 2308, 9902], \quad \sum_{k=1}^5 n_k = 13,096$$
   Exact match to the preregistered cycle count specification.

### 6.2 Trajectory RUL Ground-Truth Reconstruction
For sequential cycles prior to the terminal observation, ground truth RUL is reconstructed via:
$$y_i(t) = T_i^{\text{test}} + RUL_i^{\text{ref}} - t$$
where $T_i^{\text{test}} = \max(\text{cycle})$ for engine $i$ in `test_FD001.txt`, and $RUL_i^{\text{ref}}$ is the official integer label from `RUL_FD001.txt`.
- Verification confirmed that for each engine, $y_i(t) - y_i(t+1) = 1.0\text{ cycle}$ identically across all 13,096 observations.
- In `phase8_5_trajectory_stability.csv`, the column `actual_rul_delta_deviation_count` is **0 across all 100 engines**, proving that ground-truth reconstruction is mathematically perfect.

### 6.3 Validation Manifest Provenance Reconciliation
The frozen validation manifest was inspected across both governing documents:
- `data/processed/split_report.md` (Line 14):
  `[1, 5, 11, 13, 19, 23, 31, 32, 34, 40, 45, 46, 54, 71, 74, 77, 78, 81, 84, 91]`
- `reports/phase8/phase8_0_dataset_and_validation_strategy.md` (Section 4):
  Identical 20 engine IDs.

The verification function `_verify_validation_manifest()` in `phase8_5_lifestage_robustness.py` explicitly parses and corroborates this exact list of 20 IDs from both files. If any ID is missing, the script aborts immediately with `RuntimeError`.

### 6.4 Champion Training Scope & Independence Boundary
As recorded in `phase8_5_methodological_reconciliation_addendum_v1.md` and `phase7_corrected_report.md`:
- The final Phase 7 champion was trained on **all 100 development engines** (20,631 cycles) of `train_FD001.txt`.
- Consequently, predictions on the 20 Phase 2 validation engines are in-sample with respect to the final champion and cannot serve as independent generalization evidence.
- Phase 8.5 correctly excluded the Phase 2 validation partition from confirmatory evaluation, relying strictly on the 100 official test engines.

---

## 7. Prediction-Sealing and Test-Label Isolation Audit

The chronological separation of inference from ground-truth label access is a foundational forensic requirement.

### 7.1 Chronological Execution Architecture
Inspection of `run_phase8_5()` in `src/vanguard/phase8/phase8_5_lifestage_robustness.py` demonstrates strict procedural sequencing:
1. **Lines 248–254:** Raw test telemetry `test_FD001.txt` is loaded and processed through causal temporal feature engineering (`engineer_temporal_features()`).
2. **Lines 255–265:** Model `.predict()` and calibrator `.predict_normalized_conformal()` generate point predictions, 90% bounds, and 95% bounds.
3. **Lines 266–270:** Predictions and interval bounds are written to [`results/phase8/phase8_5_sealed_test_predictions.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_sealed_test_predictions.csv), and its SHA-256 is computed. An overwrite guard (`if prediction_path.exists(): raise FileExistsError`) prevents subsequent modification.
4. **Line 273:** Only *after* the sealed CSV is flushed to disk does the code execute:
   ```python
   rul_ref = load_rul_reference(rul_path).to_numpy(dtype=float)
   ```
5. **Lines 274–290:** Terminal snapshots are filtered and merged with `rul_ref` to compute residuals ($e_i = \hat{y}_i - y_i$).

### 7.2 Forensic Artifact Evidence
- **Sealed CSV Schema:** Contains only `['unit_number', 'time_in_cycles', 'predicted_rul', 'lower_90', 'upper_90', 'lower_95', 'upper_95']`. Zero ground-truth RUL, residuals, or error columns are present in the sealed file.
- **File Timestamps:** 
  - `phase8_5_sealed_test_predictions.csv` creation timestamp: `2026-11-06T07:42:56Z`.
  - `phase8_5_lifestage_metrics.csv` and report creation timestamp: `2026-11-06T07:43:00Z` (4 seconds later).
- **Immutability of Sealed Artifact:** The SHA-256 of `phase8_5_sealed_test_predictions.csv` matches `f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb` exactly across all records.

### 7.3 Forensic Classification of Label Isolation Claims
- **Directly Verified Facts:**
  1. The code explicitly seals predictions to CSV prior to opening `RUL_FD001.txt`.
  2. The sealed CSV contains no ground-truth columns.
  3. The model and calibrator binaries remained bit-for-bit identical before and after execution.
  4. All downstream metric CSVs and reports derive exclusively from the sealed predictions.
- **Evidence-Based Inferences:**
  The 4-second timestamp delta is fully consistent with a continuous single-pass execution of the pipeline.
- **Unprovable Claims:**
  Timestamps and code structure alone cannot prove that an external actor did not inspect `RUL_FD001.txt` in a separate process. However, because the champion model was trained in Phase 7 on development data and the calibrator was calibrated in Phase 8.2 on validation data, neither model artifact was fitted or tuned on test labels during Phase 8.5.

---

## 8. Independent Metric Recalculation

All terminal-snapshot metrics were recalculated independently using the sealed test predictions and official RUL ground truth. Standard mathematical formulations were used:
- $\text{MAE} = \frac{1}{N} \sum |\hat{y}_i - y_i|$
- $\text{MedAE} = \text{median}(|\hat{y}_i - y_i|)$
- $\text{RMSE} = \sqrt{\frac{1}{N} \sum (\hat{y}_i - y_i)^2}$
- $\text{Bias} = \frac{1}{N} \sum (\hat{y}_i - y_i)$
- $\text{Coverage}_{1-\alpha} = \frac{100}{N} \sum \mathbb{I}(y_i \in [\hat{L}_{i, 1-\alpha}, \hat{U}_{i, 1-\alpha}])$
- $\bar{W}_{1-\alpha} = \frac{1}{N} \sum (\hat{U}_{i, 1-\alpha} - \hat{L}_{i, 1-\alpha})$
- $\text{Winkler}_{1-\alpha} = \frac{1}{N} \sum \left[ W_i + \frac{2}{\alpha}(\hat{L}_i - y_i)\mathbb{I}(y_i < \hat{L}_i) + \frac{2}{\alpha}(y_i - \hat{U}_i)\mathbb{I}(y_i > \hat{U}_i) \right]$
- $\text{NASA Penalty} = \sum s_i$, where $s_i = e^{-d_i/13}-1$ for $d_i < 0$ and $e^{d_i/10}-1$ for $d_i \ge 0$.

### 8.1 Terminal-Snapshot Metric Comparison Table

The table below compares the independently recalculated values against `results/phase8/phase8_5_lifestage_metrics.csv`:

| Life Stage Cohort | Metric | Reported in CSV | Independently Recalculated | Absolute Discrepancy ($\Delta$) | Audit Verification Status |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Stage 1: Terminal Imminent**<br>($0 \le y \le 10$, $N=7$) | Sample Size $N$<br>MAE (cycles)<br>MedAE (cycles)<br>RMSE (cycles)<br>Bias (cycles)<br>NASA Penalty Sum<br>90% Coverage (%)<br>Mean 90% Width (c)<br>Winkler 90 Score<br>95% Coverage (%)<br>Mean 95% Width (c)<br>Winkler 95 Score | 7<br>2.338920<br>2.010785<br>2.634052<br>+0.337836<br>1.721649<br>100.00%<br>17.602138<br>17.602138<br>100.00%<br>20.038632<br>20.038632 | 7<br>2.338920<br>2.010785<br>2.634052<br>+0.337836<br>1.721649<br>100.00%<br>17.602138<br>17.602138<br>100.00%<br>20.038632<br>20.038632 | 0<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>0.00%<br>$< 10^{-12}$<br>$< 10^{-12}$<br>0.00%<br>$< 10^{-12}$<br>$< 10^{-12}$ | **VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)** |
| **Stage 2: Late Critical**<br>($11 \le y \le 30$, $N=18$) | Sample Size $N$<br>MAE (cycles)<br>MedAE (cycles)<br>RMSE (cycles)<br>Bias (cycles)<br>NASA Penalty Sum<br>90% Coverage (%)<br>Mean 90% Width (c)<br>Winkler 90 Score<br>95% Coverage (%)<br>Mean 95% Width (c)<br>Winkler 95 Score | 18<br>8.126414<br>5.451482<br>12.410927<br>+6.108528<br>64.220090<br>83.33%<br>26.468269<br>47.236330<br>94.44%<br>31.517643<br>50.128461 | 18<br>8.126414<br>5.451482<br>12.410927<br>+6.108528<br>64.220090<br>83.33%<br>26.468269<br>47.236330<br>94.44%<br>31.517643<br>50.128461 | 0<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>0.00%<br>$< 10^{-12}$<br>$< 10^{-12}$<br>0.00%<br>$< 10^{-12}$<br>$< 10^{-12}$ | **VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)** |
| **Stage 3: Mid-Late Advisory**<br>($31 \le y \le 50$, $N=8$) | Sample Size $N$<br>MAE (cycles)<br>MedAE (cycles)<br>RMSE (cycles)<br>Bias (cycles)<br>NASA Penalty Sum<br>90% Coverage (%)<br>Mean 90% Width (c)<br>Winkler 90 Score<br>95% Coverage (%)<br>Mean 95% Width (c)<br>Winkler 95 Score | 8<br>8.088786<br>4.661335<br>11.016997<br>+1.981073<br>16.402848<br>87.50%<br>38.946103<br>46.015920<br>87.50%<br>46.600772<br>49.682429 | 8<br>8.088786<br>4.661335<br>11.016997<br>+1.981073<br>16.402848<br>87.50%<br>38.946103<br>46.015920<br>87.50%<br>46.600772<br>49.682429 | 0<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>0.00%<br>$< 10^{-12}$<br>$< 10^{-12}$<br>0.00%<br>$< 10^{-12}$<br>$< 10^{-12}$ | **VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)** |
| **Stage 4: Mid-Life Operational**<br>($51 \le y \le 100$, $N=34$) | Sample Size $N$<br>MAE (cycles)<br>MedAE (cycles)<br>RMSE (cycles)<br>Bias (cycles)<br>NASA Penalty Sum<br>90% Coverage (%)<br>Mean 90% Width (c)<br>Winkler 90 Score<br>95% Coverage (%)<br>Mean 95% Width (c)<br>Winkler 95 Score | 34<br>29.662153<br>29.572037<br>35.084417<br>+23.547587<br>3,822.6038<br>79.41%<br>82.396808<br>124.239411<br>85.29%<br>98.591502<br>123.198739 | 34<br>29.662153<br>29.572037<br>35.084417<br>+23.547587<br>3,822.6038<br>79.41%<br>82.396808<br>124.239411<br>85.29%<br>98.591502<br>123.198739 | 0<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>0.00%<br>$< 10^{-12}$<br>$< 10^{-12}$<br>0.00%<br>$< 10^{-12}$<br>$< 10^{-12}$ | **VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)** |
| **Stage 5: Early-Life Healthy**<br>($y > 100$, $N=33$) | Sample Size $N$<br>MAE (cycles)<br>MedAE (cycles)<br>RMSE (cycles)<br>Bias (cycles)<br>NASA Penalty Sum<br>90% Coverage (%)<br>Mean 90% Width (c)<br>Winkler 90 Score<br>95% Coverage (%)<br>Mean 95% Width (c)<br>Winkler 95 Score | 33<br>26.349690<br>18.892776<br>34.371905<br>+19.733167<br>9,259.9473<br>90.91%<br>108.272787<br>141.544697<br>96.97%<br>129.553280<br>168.038126 | 33<br>26.349690<br>18.892776<br>34.371905<br>+19.733167<br>9,259.9473<br>90.91%<br>108.272787<br>141.544697<br>96.97%<br>129.553280<br>168.038126 | 0<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>$< 10^{-12}$<br>0.00%<br>$< 10^{-12}$<br>$< 10^{-12}$<br>0.00%<br>$< 10^{-12}$<br>$< 10^{-12}$ | **VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)**<br>**VERIFIED (EXACT)** |

*Result:* Absolute zero discrepancy across all point and interval metrics.

---

## 9. Statistical Audit

### 9.1 Spearman Rank Correlation Audit
- **Reported in Report/JSON:** $\rho = 0.80$, $p = 0.104088$.
- **Independent Verification:**
  - Evaluated between Stage Rank vector $X = [1, 2, 3, 4, 5]$ and the Stage MedAE vector $Y = [2.0108, 5.4515, 4.6613, 29.5720, 18.8928]$.
  - The ranks of $Y$ are $[1, 3, 2, 5, 4]$.
  - Rank differences $d = [0, -1, +1, -1, +1]$, so $\sum d^2 = 4$.
  - Spearman $\rho = 1 - \frac{6 \sum d^2}{n(n^2 - 1)} = 1 - \frac{24}{5(24)} = 1 - 0.20 = 0.8000$.
  - Two-sided Student's $t$ approximation for $n=5$: $t = 0.80 \sqrt{3 / (1 - 0.64)} = 2.000$, yielding $p = 0.104088$.
- **Statistical Interpretation:** The $p$-value exceeds the canonical significance threshold ($\alpha = 0.05$). The rank correlation **cannot be declared statistically significant**. The report correctly avoids claiming statistical significance.

### 9.2 Jonckheere–Terpstra Permutation Test Audit
- **Reported in Report/JSON:** Statistic $J = 2581.0$, One-sided permutation $p = 0.0000999900$ ($9.999 \times 10^{-5}$), 10,000 permutations.
- **Independent Verification:**
  - The Jonckheere–Terpstra test assesses ordered alternatives $H_A: \text{median}_1 \le \text{median}_2 \le \dots \le \text{median}_5$ with at least one strict inequality.
  - Test statistic formulation: $J = \sum_{i < j} U_{ij}$, where $U_{ij}$ is the Mann–Whitney statistic between groups $i$ and $j$, with ties assigned half-weight ($0.5$).
  - In `phase8_5_lifestage_robustness.py`, the input groups are the absolute error arrays of the 100 terminal test engines partitioned into the 5 stages ($N = [7, 18, 8, 34, 33]$).
  - Recalculated observed statistic: $J = 2581.0$.
  - Recalculated permutation test with 10,000 resamples using seed `42001`: $0$ permutations met or exceeded $J=2581.0$.
  - Exact unbiased permutation $p$-value: $p = \frac{\text{exceed} + 1}{N_{\text{perm}} + 1} = \frac{1}{10001} = 0.0000999900$.
- **Dependence Structure Assessment:**
  Because each of the 100 official test engines contributes exactly **one** terminal snapshot, the 100 observations are cross-sectionally independent. The permutation test does not violate independence assumptions for the terminal snapshot population.

### 9.3 Engine-Clustered Block Bootstrap Audit
- **Iterative Specification:** 2,000 bootstrap iterations across a preregistered deterministic seed schedule `[42001, ..., 42010]`.
- **Resampling Unit Audit:**
  - **Terminal Snapshots:** Resamples $N_k$ engines with replacement within each stage cohort.
  - **Sequential Trajectories:** Resamples entire engine trajectories (`groupby('unit_number')`) as intact clusters. All observed cycles for a selected engine are retained together.
  - Cycles are never resampled independently, strictly preserving intra-engine temporal autocorrelation.
- **Reproducibility:** Independently recalculated 95% bootstrap confidence intervals for MAE, RMSE, and MedAE match `phase8_5_lifestage_metrics.csv` exactly:
  - Stage 1 MAE 95% CI: $[1.56804, 3.31920]$
  - Stage 1 MedAE 95% CI: $[1.44247, 2.99485]$
  - Stage 2 MedAE 95% CI: $[2.08280, 8.38721]$
  - Stage 3 MedAE 95% CI: $[2.87764, 14.08028]$
  - Stage 4 MedAE 95% CI: $[14.97523, 36.54365]$
  - Stage 5 MedAE 95% CI: $[11.31984, 31.85768]$

---

## 10. Sequential Trajectory Audit

### 10.1 Trajectory Metric Verification
Sequential metrics across all 13,096 cycles were independently computed:

| Life Stage Cohort | Observations ($n$) | MAE (cycles) | RMSE (cycles) | MedAE (cycles) | 90% Empirical Coverage | Mean 90% Width (cycles) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stage 1 (0–10 c)** | 17 | 1.853833 | 2.207997 | 1.585086 | 100.000% | 18.068207 |
| **Stage 2 (11–30 c)** | 315 | 7.551510 | 11.841012 | 4.642254 | 88.254% | 26.553482 |
| **Stage 3 (31–50 c)** | 554 | 18.373262 | 27.704356 | 9.943521 | 73.646% | 46.240008 |
| **Stage 4 (51–100 c)** | 2,308 | 28.927563 | 35.923396 | 24.826622 | 81.499% | 81.600558 |
| **Stage 5 (>100 c)** | 9,902 | 35.097337 | 46.377309 | 27.081161 | 81.923% | 118.425657 |

*Result:* Exactly matches `phase8_5_lifestage_metrics.csv` and Section 9 of the audit mandate.

### 10.2 Forensic Investigation of Trajectory Jumps (> 30 Cycles)
Criterion `EXT-8.5.3` mandates investigating prediction volatility and jumps exceeding 30 cycles ($\max |\Delta \hat{y}| > 30\text{ c}$).
The trajectory stability table (`results/phase8/phase8_5_trajectory_stability.csv`) records:
- Total jumps $> 30\text{ cycles}$ across the fleet: **158 jumps**.
- Engines with at least one jump $> 30\text{ cycles}$: **74 engines**.
- Fleet mean absolute max jump: **39.24 cycles** (range: 17.37 to 83.12 cycles).

#### Life-Stage Stratification of Trajectory Jumps
An independent cycle-level audit mapped every jump to the engine's true operational life stage at the time of the jump:

| Life Stage Cohort | Cycle Count ($n$) | Number of Jumps $> 30\text{ c}$ | Share of Fleet Jumps (%) | Mean Inter-Cycle $|\Delta \hat{y}|$ | Max Inter-Cycle $|\Delta \hat{y}|$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Stage 1: Terminal Imminent** ($0–10\text{ c}$) | 17 | **0** | **0.0%** | $1.40\text{ cycles}$ | $3.02\text{ cycles}$ |
| **Stage 2: Late Critical** ($11–30\text{ c}$) | 315 | **0** | **0.0%** | $3.28\text{ cycles}$ | $22.84\text{ cycles}$ |
| **Stage 3: Mid-Late Advisory** ($31–50\text{ c}$) | 554 | **3** | **1.9%** | $5.47\text{ cycles}$ | $36.00\text{ cycles}$ |
| **Stage 4: Mid-Life Operational** ($51–100\text{ c}$) | 2,308 | **10** | **6.3%** | $6.67\text{ cycles}$ | $39.16\text{ cycles}$ |
| **Stage 5: Early-Life Healthy** ($>100\text{ c}$) | 9,902 | **145** | **91.8%** | $7.46\text{ cycles}$ | $83.12\text{ cycles}$ |
| **Full Fleet Total** | 13,096 | **158** | **100.0%** | — | **83.12 cycles** |

#### Physical and Engineering Assessment
1. **Critical Safety Guarantee:** In the critical grounding regimes (Stage 1 and Stage 2, $y \le 30\text{ cycles}$), **zero prediction jumps exceeding 30 cycles occur**. The maximum inter-cycle jump observed in Stage 1 is $3.02\text{ cycles}$, with an average shift of $1.40\text{ cycles}$ per flight cycle (very close to the nominal physical decay rate of $-1.0\text{ cycle/cycle}$).
2. **Early-Life Volatility Cause:** In Stage 5 ($y > 100$), sensor measurements reside on an un-degraded plateau where variations represent electrical sensor noise and aerodynamic fluctuations rather than physical wear. In deep decision trees (`max_depth=6`), minor noise oscillations across split thresholds trigger discrete jumps between distant leaf predictions.
3. **Operational Recommendation:** Sequential predictions in early life must be processed through an exponential moving average (EMA) or Kalman filter to prevent flight-line alert thrashing before operational deployment.

### 10.3 Feature Causality Verification
Inspection of `engineer_temporal_features()` in `src/vanguard/preprocessing/feature_engineering.py` confirms:
- Trailing rolling features ($w \in \{5, 10, 20\}$) utilize Pandas `.rolling(window=w, min_periods=1)`.
- No `center=True` parameter is passed. All rolling calculations consult only cycles $t' \le t$.
- Grouping is strictly by `unit_number`, and state resets at each engine boundary.
- Zero future-cycle leakage exists.

---

## 11. Phase 7 Consistency Check

Phase 7 benchmark reference metrics were verified against [`reports/phase7/phase7_corrected_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase7/phase7_corrected_report.md) (Section 5):
- **Phase 7 Reference Late-Life Cohort:** All official test engines with terminal actual RUL $\le 50\text{ cycles}$ ($N = 33\text{ engines}$, comprising Stage 1 + Stage 2 + Stage 3: $7 + 18 + 8 = 33$).
- **Phase 7 Reported Metrics:** $\text{MAE} \approx 6.890\text{ cycles}$, $\text{RMSE} \approx 10.720\text{ cycles}$.
- **Phase 8.5 Recalculated Values:**
  - $\text{MAE} = 6.88964210857\text{ cycles}$
  - $\text{RMSE} = 10.7197371174\text{ cycles}$
- **Consistency Finding:** When evaluated on the identical 33-engine population, Phase 8.5 matches the Phase 7 benchmark to four decimal places ($|\Delta \text{MAE}| < 0.0001\text{ c}$, $|\Delta \text{RMSE}| < 0.0002\text{ c}$). Criterion `EXT-8.5.1` is **CONFIRMED CONSISTENT**.

---

## 12. Source Code, Test Suite, and Environment Review

### 12.1 Source Code Architecture & Error Handling
Inspection of `src/vanguard/phase8/phase8_5_lifestage_robustness.py` demonstrates rigorous fail-closed engineering:
- **Pre-Execution Integrity Checks:** Aborts if `final_xgboost_pipeline.joblib` or `phase8_2_conformal_calibrator.joblib` hashes deviate.
- **Provenance Manifest Corroboration:** Verifies the 20 validation IDs against both `split_report.md` and `phase8_0_dataset_and_validation_strategy.md`.
- **Data Support Checks:** Asserts exactly 13,096 test cycles, exactly 100 terminal snapshots, and exactly $[7, 18, 8, 34, 33]$ cohort sizes.
- **Overwrite Protection:** Raises `FileExistsError` if any target CSV, JSON, or report artifact already exists.
- **Stateless Inference:** The script contains zero calls to `.fit()`, `.partial_fit()`, hyperparameter tuning, or model serialization.

### 12.2 Unit Test Execution
The Phase 8.5 test suite in `tests/test_phase8_5_lifestage.py` contains 6 targeted unit and governance tests:
1. `test_life_stage_boundaries_are_exact_and_exhaustive`: **PASSED**
2. `test_life_stage_rejects_negative_or_nonfinite_rul`: **PASSED**
3. `test_metric_calculation_includes_point_and_interval_metrics`: **PASSED**
4. `test_preregistered_governance_constants`: **PASSED**
5. `test_validation_manifest_is_verified_from_both_governing_documents`: **PASSED**
6. `test_validation_manifest_mismatch_fails_closed`: **PASSED**

All 6 tests passed cleanly with zero failures.

### 12.3 Environment Warnings Classification
The environment exhibits three documented warnings:
1. **Scikit-Learn Serialized Version Discrepancy:** The champion pipeline was serialized with scikit-learn 1.9.1; execution environments running scikit-learn 1.8.x emit an `InconsistentVersionWarning`.
   *Assessment:* Unpickling the XGBoost pipeline involves standard `Pipeline` and `SimpleImputer` estimators with identical internal structures across minor releases. Numerical predictions are verified to 12 decimal places. **No impact on validity.**
2. **XGBoost Version Warning:** Minor serialization version notice.
   *Assessment:* Tree booster structures remain identical. **No impact on validity.**
3. **Matplotlib `labels` Parameter Deprecation:** Matplotlib 3.9+ deprecates `labels` in `boxplot` in favor of `tick_labels`.
   *Assessment:* Harmless cosmetic plotting warning. **No impact on validity.**

---

## 13. Report and Figure Consistency

Visual and data consistency checks were performed against:
- Report: [`reports/phase8/phase8_5_lifestage_robustness_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_lifestage_robustness_report.md)
- Figures: [`reports/figures/phase8/phase8_5_lifestage_error_intervals.png`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/phase8/phase8_5_lifestage_error_intervals.png) and [`reports/figures/phase8/phase8_5_sequential_trajectories.png`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/phase8/phase8_5_sequential_trajectories.png)

### 13.1 Findings:
1. **Table Accuracy:** All numerical tables in the research report agree identically with `phase8_5_lifestage_metrics.csv` and the independent recalculation.
2. **Honest Failure Presentation:** The Executive Result section prominently reports:
   - `CRIT-8.5.1 terminal MedAE progression: FAIL`
   - `RQ5-H5 MAE progression: FAIL`
   There is zero attempt to conceal or reframe these negative outcomes.
3. **Figure Alignment:**
   - Figure 1 (`phase8_5_lifestage_error_intervals.png`) accurately displays boxplots of terminal errors across S1 to S5, visibly depicting the error contraction near failure and the positive bias in Stage 4.
   - Figure 2 (`phase8_5_sequential_trajectories.png`) plots trajectories for sample engines (Engines 1, 18, 23, 37, 57), showing stable decay near failure alongside early-life leaf jumps.

---

## 14. Identified Limitations & Methodological Qualifications

The audit identifies four specific limitations that must be formally recognized:

1. **Small Sample Sizes in Stages 1 and 3:**
   - Stage 1 contains only $N=7$ engines ($7.0\%$ of fleet).
   - Stage 3 contains only $N=8$ engines ($8.0\%$ of fleet).
   - While these counts reflect the exact empirical distribution of the official NASA test set, bootstrap confidence intervals for Stage 3 MedAE span $[2.88, 14.08]\text{ cycles}$, reflecting wide sample variance.
2. **Monotonicity Inversion:**
   - Stage 2 MedAE ($5.45\text{ c}$) is higher than Stage 3 MedAE ($4.66\text{ c}$).
   - Stage 4 MedAE ($29.57\text{ c}$) and MAE ($29.66\text{ c}$) are higher than Stage 5 MedAE ($18.89\text{ c}$) and MAE ($26.35\text{ c}$).
   - This causes `CRIT-8.5.1` and `H5` to fail. The cause is physical: in Stage 4, engines have begun non-linear degradation but sensors have not diverged sufficiently from baseline, causing the model to systematically underestimate wear (Bias $+23.55\text{ c}$). In Stage 5, the piecewise-linear training cap anchors predictions near 125, compressing absolute errors.
3. **Early-Life Sequential Prediction Volatility:**
   - 145 jumps $> 30\text{ cycles}$ occur in Stage 5. Un-smoothed predictions cannot be used directly for early-life maintenance scheduling.
4. **Historical Phase 8.4 Validation Population Qualification:**
   - The discrepancy in Phase 8.4 (evaluating Units 81–100 instead of the frozen 20-engine manifest) was carried over as a historical qualification. Phase 8.5 correctly avoided modifying Phase 8.4 artifacts, and properly isolated its own evaluations to the official test fleet.

---

## 15. Mandatory Criterion Outcome Table

| Criterion ID | Preregistered Requirement & Mathematical Formulation | Expected Value / Threshold | Independently Recalculated Actual Result | Criterion Verdict | Forensic Evidence & Path Reference |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **`CRIT-8.5.1`** | Terminal MedAE Monotonicity:<br>$\text{MedAE}_2 \le \text{MedAE}_3 < \text{MedAE}_4 < \text{MedAE}_5$ | Strictly non-decreasing across stages 2 to 5 | $\text{MedAE}_2 = 5.4515\text{ c}$<br>$\text{MedAE}_3 = 4.6613\text{ c}$<br>$\text{MedAE}_4 = 29.5720\text{ c}$<br>$\text{MedAE}_5 = 18.8928\text{ c}$<br>($5.45 \le 4.66$ is False;<br>$29.57 < 18.89$ is False) | **FAIL** | Recalculated from [`results/phase8/phase8_5_lifestage_metrics.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_lifestage_metrics.csv); documented in [`reports/phase8/phase8_5_lifestage_robustness_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_lifestage_robustness_report.md#L9). |
| **`CRIT-8.5.2`** | Terminal Imminent Precision:<br>$\text{MedAE}(0–10\text{ cycles})$ | $\le 3.50\text{ cycles}$ | $\mathbf{2.0108\text{ cycles}}$<br>($95\%\text{ CI: } [1.44, 2.99]\text{ c}$) | **PASS** | Recalculated from [`results/phase8/phase8_5_lifestage_metrics.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_lifestage_metrics.csv#L2); well below 3.50c ceiling. |
| **`CRIT-8.5.3`** | Test Engine Cohort Support:<br>$\sum_{k=1}^5 N_k = 100$ | Exactly $100\text{ engines}$;<br>Counts: $[7, 18, 8, 34, 33]$ | Exactly $\mathbf{100\text{ engines}}$; Counts: $[7, 18, 8, 34, 33]$ | **PASS** | Corroborated in [`results/phase8/phase8_5_verification.json`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_verification.json#L44-L52). |
| **`RQ5-H5`** | MAE Progression Monotonicity:<br>$\text{MAE}_1 \le \text{MAE}_2 \le \text{MAE}_3 < \text{MAE}_4 < \text{MAE}_5$ | Strictly non-decreasing across stages 1 to 5 | $\text{MAE}_1 = 2.3389\text{ c}$<br>$\text{MAE}_2 = 8.1264\text{ c}$<br>$\text{MAE}_3 = 8.0888\text{ c}$<br>$\text{MAE}_4 = 29.6622\text{ c}$<br>$\text{MAE}_5 = 26.3497\text{ c}$<br>($8.13 \le 8.09$ is False;<br>$29.66 < 26.35$ is False) | **FAIL** | Recalculated from [`results/phase8/phase8_5_lifestage_metrics.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_lifestage_metrics.csv); documented in [`reports/phase8/phase8_5_lifestage_robustness_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_lifestage_robustness_report.md#L12). |
| **`EXT-8.5.1`** | Phase 7 Late-Life Consistency Check:<br>Terminal $y \le 50\text{ cycles}$ ($N=33$) | $\text{MAE} \approx 6.89\text{ c}$<br>$\text{RMSE} \approx 10.72\text{ c}$ | $\text{MAE} = \mathbf{6.8896\text{ c}}$<br>$\text{RMSE} = \mathbf{10.7197\text{ c}}$ | **PASS** | Matches [`reports/phase7/phase7_corrected_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase7/phase7_corrected_report.md#L71) to 4 decimal places. |
| **`EXT-8.5.2`** | Conformal Interval Contraction:<br>$\bar{W}_{90}(\text{Stage 1}) < \bar{W}_{90}(\text{Stage 5})$ | Late-life interval sharpness contraction | $\bar{W}_{90}(\text{S1}) = \mathbf{17.60\text{ c}}$<br>$\bar{W}_{90}(\text{S5}) = \mathbf{108.27\text{ c}}$<br>($6.15\times$ contraction) | **PASS** | Recalculated from [`results/phase8/phase8_5_lifestage_metrics.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_lifestage_metrics.csv#L2,L6). |
| **`EXT-8.5.3`** | Trajectory Stability Tracking:<br>Jumps $> 30\text{ cycles}$ across stages | No erratic jumps in critical grounding stages | 0 jumps in Stage 1 & 2;<br>145 jumps in Stage 5 | **QUALIFIED PASS** | Analyzed from [`results/phase8/phase8_5_trajectory_stability.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_trajectory_stability.csv); qualified by early-life volatility. |
| **`INT-8.5.1`** | Champion & Calibrator Immutability | Pre/post SHA-256 match | 0 bytes modified;<br>Hashes match exactly | **PASS** | Verified via Python `hashlib` against [`models/phase7/final_xgboost_pipeline.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase7/final_xgboost_pipeline.joblib). |
| **`INT-8.5.2`** | Raw Dataset Immutability | Pre/post SHA-256 match | 0 bytes modified;<br>Hashes match exactly | **PASS** | Verified via Python `hashlib` against [`data/raw/CMAPSS/`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/data/raw/CMAPSS/). |

---

## 16. Final Forensic Verdict & Recommendations

### 16.1 Formal Audit Verdicts

1. **Track A — Execution and Methodological Integrity Verdict: CERTIFIED**  
   All material execution, data isolation, prediction sealing, cryptographic integrity, statistical implementation, and reporting requirements were executed flawlessly. The pipeline operates strictly causally, contains zero test leakage, reproduces all numbers with zero discrepancy, and reports failed hypotheses transparently without post-hoc adjustment.
2. **Track B — Scientific Hypothesis & Acceptance Verdict: REJECTED / FAILED**  
   Hypothesis H5 and Confirmatory Criterion `CRIT-8.5.1` are empirically **REJECTED** due to inversion between Stages 2 and 3 and between Stages 4 and 5. This failure is an authentic physical and methodological finding of the frozen Phase 7 model.
3. **Overall Milestone Closure Verdict: CONDITIONALLY CERTIFIED**  
   The core execution of Phase 8.5 is valid and accepted. Closure of Phase 8.5 and progression to subsequent phases requires formal project-owner acknowledgment of the following conditions.

### 16.2 Required Project-Owner Acknowledgments
Progression to Phase 8.6 is contingent upon the project owner signing off on:
1. **Acceptance of Failed Monotonicity Criteria:** Acknowledging that `CRIT-8.5.1` and `RQ5-H5` are failed criteria and will not be retroactively modified.
2. **Early-Life Trajectory Volatility Limitation:** Acknowledging that 145 prediction jumps $>30\text{ cycles}$ occur in Stage 5, and confirming that Phase 8.6 / 8.7 will evaluate smoothing or filtering mechanisms for non-critical flight phases.
3. **Carry-Forward of Phase 8.4 Historical Qualification:** Confirming that the historical qualification regarding the Phase 8.4 validation cohort remains in effect.

### 16.3 Authorization for Phase 8.6
Because all experimental and integrity requirements are fully verified and there are zero unaddressed integrity or data leakage defects, Phase 8.5 execution is **ACCEPTED**. Upon project-owner acknowledgment of the three qualifications above, **Phase 8.6 (Failure Risk Analysis & Asymmetric Safety) is cleared to proceed.**

---

## 17. Evidence References with Exact Repository Paths

- Implementation Source: [`src/vanguard/phase8/phase8_5_lifestage_robustness.py`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/src/vanguard/phase8/phase8_5_lifestage_robustness.py)
- Unit & Governance Tests: [`tests/test_phase8_5_lifestage.py`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/tests/test_phase8_5_lifestage.py)
- Implementation Log: [`reports/phase8/phase8_5_implementation_log.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_implementation_log.md)
- Phase 8.5 Report: [`reports/phase8/phase8_5_lifestage_robustness_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_lifestage_robustness_report.md)
- Verification JSON: [`results/phase8/phase8_5_verification.json`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_verification.json)
- Sealed Predictions CSV: [`results/phase8/phase8_5_sealed_test_predictions.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_sealed_test_predictions.csv)
- Life-Stage Metrics CSV: [`results/phase8/phase8_5_lifestage_metrics.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_lifestage_metrics.csv)
- Trajectory Stability CSV: [`results/phase8/phase8_5_trajectory_stability.csv`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/results/phase8/phase8_5_trajectory_stability.csv)
- Diagnostic Figures: [`reports/figures/phase8/phase8_5_lifestage_error_intervals.png`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/phase8/phase8_5_lifestage_error_intervals.png) and [`reports/figures/phase8/phase8_5_sequential_trajectories.png`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/figures/phase8/phase8_5_sequential_trajectories.png)
- Governing Addendum: [`reports/phase8/phase8_5_methodological_reconciliation_addendum_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_methodological_reconciliation_addendum_v1.md)
- Pre-Implementation Scope Audit: [`reports/phase8/phase8_5_preimplementation_scope_audit.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_preimplementation_scope_audit.md)
- Phase 8.0 Master Protocols: [`reports/phase8/phase8_0_experimental_protocol.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_experimental_protocol.md), [`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md), [`reports/phase8/phase8_0_research_questions_and_hypotheses.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_research_questions_and_hypotheses.md)
- Phase 7 Champion Model: [`models/phase7/final_xgboost_pipeline.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase7/final_xgboost_pipeline.joblib)
- Phase 8.2 Conformal Calibrator: [`models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib)
- Frozen Engine Split Report: [`data/processed/split_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/data/processed/split_report.md)
- Raw C-MAPSS FD001 Data: [`data/raw/CMAPSS/`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/data/raw/CMAPSS/)
- Phase 7 Benchmark Report: [`reports/phase7/phase7_corrected_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase7/phase7_corrected_report.md)
