# VANGUARD Phase 8.5 — Methodological Reconciliation & Implementation Protocol Addendum v1

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** 8.5 — Fine-Grained Engine Life-Stage Robustness  
**Document type:** Methodological reconciliation addendum to the frozen Phase 8.0 preregistration  
**Date:** 2026-11-06  
**Status:** Draft for project-owner review; implementation remains gated on approval of this addendum

---

## 1. Purpose and authority

This addendum resolves repository-level inconsistencies identified during read-only inspection of the VANGUARD repository and the Phase 8.5 pre-implementation scope audit.

It supplements, and does not silently rewrite, the Phase 8.0 preregistration. The original Phase 8.0 research questions, life-stage boundaries, metrics, hypotheses, acceptance thresholds, and test-label isolation rules remain in force unless this addendum explicitly qualifies their implementation.

The governing source hierarchy for Phase 8.5 is:

1. Frozen Phase 8.0 preregistration documents, including the Experimental Protocol, Experiment Design Matrix, Acceptance Criteria, Research Questions and Hypotheses, Dataset & Validation Strategy, Statistical Metrics Specification, Execution Roadmap, Artifact Preservation Policy, and Risk Register.
2. Verified repository artifacts and provenance records, including the Phase 2 split report, dataset manifest, source implementation, and frozen model artifacts.
3. Phase 8.4 forensic audit and sealed documentation addendum, subject to the qualifications recorded below.
4. Phase 8.5 pre-implementation scope audit, as a planning and traceability document.

Where a report's narrative conflicts with executable code or a frozen manifest, the conflict must be disclosed and reconciled; a narrative statement alone does not override the underlying partition provenance.

## 2. Validation partition: authoritative resolution

### 2.1 Frozen partition

The repository's `data/processed/split_report.md` records the Phase 2 engine-level split created by `split_by_engine()` using sorted engine IDs, `train_test_split`, `validation_fraction=0.2`, and `random_seed=42`.

The recorded validation engine IDs are:

```text
[1, 5, 11, 13, 19, 23, 31, 32, 34, 40,
 45, 46, 54, 71, 74, 77, 78, 81, 84, 91]
```

The split report records 20 validation engines and 4,070 observations, with zero train/validation engine overlap. The Phase 8.0 Dataset & Validation Strategy independently lists the same 20 engine IDs as the Strategy A inductive validation cohort.

**Resolution:** This exact 20-engine list is the authoritative Phase 2 validation partition. The description “Units 81–100” is not an acceptable substitute for the frozen split.

### 2.2 Phase 8.4 implementation discrepancy

Read-only source inspection of `src/vanguard/phase8/phase8_4_sensor_robustness.py` found the validation frame selected using:

```python
val_raw = train_clean[train_clean["unit_number"] > 80].copy()
```

This selects Units 81–100, not the Phase 2 validation manifest. Of those 20 units, only Units 81, 84, and 91 belong to the frozen validation cohort; the other 17 belong to the development/training partition.

Accordingly, the Phase 8.4 sensor-dropout evaluation described as a 20-engine held-out validation evaluation did not use the frozen held-out cohort. It used a mixed population containing three validation engines and seventeen training engines.

**Governance treatment:**

- Do not edit or overwrite the sealed Phase 8.4 report, forensic audit, addendum, verification record, source files, or historical results as part of Phase 8.5.
- Do not describe the Phase 8.4 `Units 81–100` population as the Phase 2 held-out validation cohort.
- Phase 8.4's validation-population sensor-ranking result must be explicitly qualified as a mixed-population analysis, not independent held-out validation evidence.
- Preserve the Phase 8.4 conditional certification status. This addendum does not upgrade it.
- Any future correction or re-analysis of Phase 8.4 must be separately authorized, versioned, and reported as a correction; it must not be silently folded into Phase 8.5.

## 3. Champion training provenance and validation evidence

The Phase 7 corrected technical report states that the final champion was trained on the complete 100-engine `train_FD001.txt` development dataset (20,631 observations).

Therefore, predictions from the final Phase 7 champion on any of those 100 development engines—including the 20-engine Phase 2 validation partition—are in-sample with respect to the final champion. They are not independent held-out validation predictions.

**Resolution for Phase 8.5:**

1. The primary confirmatory evaluation of the frozen Phase 7 champion will use the official 100-engine test fleet.
2. The terminal-snapshot evaluation and the sequential test-trajectory evaluation are separate views of the same official test fleet and must be labelled as such.
3. Do not use predictions from the full-data-trained champion on the 20 Phase 2 validation engines as independent generalization evidence.
4. The validation trajectory may be included only as a clearly labelled descriptive/reference analysis if a model with independently verified training provenance—trained without those 20 validation engines—is available. Its model identity, training engine IDs, artifact hash, and inference provenance must be recorded.
5. If no such independently trained model is available, omit the validation trajectory comparison from confirmatory analysis. Do not retrain a model, refit the champion, or create a replacement model merely to fill this optional reference slot.
6. The frozen Phase 8.2 calibrator may be applied to official test predictions for the preregistered interval evaluation. Its calibration provenance and exact quantiles must remain unchanged. Do not claim that applying the calibrator to test trajectories creates independent validation evidence.

## 4. Statistical inference and bootstrap protocol

### 4.1 Governing iteration count

The Phase 8.0 Statistical Metrics Specification, Section 6, explicitly requires engine-clustered block bootstrap resampling of entire engine units with replacement over **B = 2,000 iterations**.

The Phase 8.5 pre-implementation scope audit's reference to 1,000 resamples conflicts with that parent specification.

**Resolution:** Use 2,000 bootstrap iterations for Phase 8.5 confidence intervals. The 1,000-resample statement in the Phase 8.5 audit is superseded for implementation by the explicit Phase 8.0 parent specification. This is a reconciliation of document precedence, not a change to the preregistered statistical method.

### 4.2 Resampling units

- **Terminal test snapshots:** Resample complete engine records within the relevant life-stage cohort. Report cohort sample size and the limitations of small cohorts, especially Stage 1 (N=7) and Stage 3 (N=8).
- **Sequential test trajectories:** Resample engines as clusters; retain all selected cycle observations from each sampled engine. Never resample individual cycles as if they were independent engines.
- **Repeated engine draws:** Preserve multiplicity in bootstrap replicates. Each sampled engine contributes its complete eligible record/trajectory for that replicate.
- **Confidence intervals:** Report 95% non-parametric bootstrap confidence intervals for the metrics required by the Phase 8.0 Statistical Metrics Specification and Phase 8.5 scope. Use the percentile or BCa construction allowed by the parent specification; record the selected method and any BCa fallback.
- **Reproducibility:** Record the master seed (42) and the preregistered stochastic seed schedule `[42001, ..., 42010]`. Use a deterministic, documented mapping from this schedule to bootstrap replicates. Do not introduce unrecorded random seeds.

### 4.3 Trend tests and interpretation

Report the preregistered Spearman rank association and Jonckheere–Terpstra ordered trend test. These are descriptive/inferential summaries and do not replace the explicit terminal-snapshot acceptance criteria.

Do not promise or assume a statistically significant monotonic trend before execution. Report the observed statistic, p-value, direction, sample support, and limitations. A result from sequential cycle observations cannot be used to retroactively satisfy a criterion defined on 100 terminal engine snapshots.

## 5. Population separation and label-access protocol

Phase 8.5 must preserve the two official test populations as distinct analysis units:

### 5.1 Official test terminal snapshots

- Exactly one final observed telemetry snapshot per official test engine.
- Exactly 100 engine-level predictions.
- The five life-stage cohorts are assigned from the official terminal RUL labels only after predictions have been generated and sealed.
- Cohort support must reconcile to `[7, 18, 8, 34, 33]`, totaling 100 engines.

### 5.2 Sequential official test trajectories

- Use all 13,096 observed test cycles.
- For engine `i` and cycle `t`, construct features only from observations at cycles `t' <= t`.
- Rolling windows must be causal, engine-local, and reset at engine boundaries.
- Generate and persist/seal all point predictions and interval bounds before loading or consulting `RUL_FD001.txt`.
- Only after prediction sealing may the official terminal RUL reference be used to reconstruct cycle-level RUL:
  `y_i(t) = T_i_test + RUL_i_ref - t`.
- The expected life-stage cycle support is `[17, 315, 554, 2308, 9902]`; reconcile these counts as a data-integrity check, not as an outcome-tuning mechanism.
- Sequential cycle metrics and terminal engine metrics must be separately named, tabulated, and interpreted.

### 5.3 Validation trajectory reference

The 20-engine/4,070-cycle Phase 2 validation cohort is not an independent evaluation set for the final full-data-trained champion. Any optional validation reference must meet Section 3. If that provenance cannot be verified, exclude it from confirmatory analysis.

## 6. Acceptance criteria and metric reconciliation

The original acceptance criteria remain unchanged:

- `CRIT-8.5.1`: Terminal test snapshot MedAE progression:
  `MedAE(11–30) <= MedAE(31–50) < MedAE(51–100) < MedAE(>100)`.
- `CRIT-8.5.2`: `MedAE(0–10) <= 3.50` cycles.
- `CRIT-8.5.3`: The five terminal test cohorts account for exactly 100 engines.
- `RQ5-H5`: Report and evaluate the preregistered MAE progression separately from the MedAE gate.
- `EXT-8.5.1`: Reconcile the Phase 7 late-life benchmark with its exact population and metric definition.
- `EXT-8.5.2`: Evaluate the preregistered 90% interval-width contraction comparison.
- `EXT-8.5.3`: Evaluate trajectory stability as exploratory analysis.

MAE and MedAE must both be reported. They are not interchangeable. No metric, threshold, cohort boundary, or population may be changed after seeing results to manufacture a pass.

The reconnaissance values already reported for the terminal test cohorts are preliminary evidence and must be independently reproduced by the Phase 8.5 implementation before they are treated as final outputs:

| Stage | RUL range | N | Preliminary MedAE |
|---|---:|---:|---:|
| 1 | 0–10 | 7 | 2.0110 |
| 2 | 11–30 | 18 | 5.4515 |
| 3 | 31–50 | 8 | 4.6615 |
| 4 | 51–100 | 34 | 29.5720 |
| 5 | >100 | 33 | 18.8930 |

The known preliminary result violates `CRIT-8.5.1` at Stage 2 versus Stage 3 and Stage 4 versus Stage 5. Phase 8.5 must report those outcomes without adjustment. The terminal precision criterion appears to meet its threshold, but must still be reproduced by the controlled execution.

## 7. Conformal interval governance

- Load the existing Phase 8.2 calibrator as a frozen inference artifact.
- Verify its SHA-256 before and after execution.
- Read its existing 90% and 95% quantiles and any required frozen parameters without modifying them.
- Do not call `.fit()`, recalibration routines, quantile estimation, tuning, or reserialization.
- Do not use test labels to select, scale, widen, narrow, or otherwise adapt intervals.
- Report coverage, width, and Winkler score by terminal cohort and, separately, by sequential trajectory cohort.
- Treat empirical test coverage as an observed evaluation result, not as a new formal distribution-free guarantee under arbitrary temporal dependence or distribution shift.

## 8. Protected artifacts and data isolation

The Phase 8.5 implementation must verify and preserve at minimum:

- `models/phase7/final_xgboost_pipeline.joblib`
  - Expected SHA-256: `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce`
- `models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib`
  - Expected SHA-256: `d9ed1aa5e07209da642cf1e626dc11a30cf51411f9c0d1dfc4c562b5b98b7709`
- Raw files:
  - `data/raw/CMAPSS/train_FD001.txt`
  - `data/raw/CMAPSS/test_FD001.txt`
  - `data/raw/CMAPSS/RUL_FD001.txt`

Record file size and SHA-256 before and after execution. Use read-only access for source data and frozen models. All derived predictions, labels, cohort masks, and metrics must be written to new Phase 8.5 outputs. Do not overwrite Phase 7 or Phase 8.1–8.4 artifacts.

Predictions must be sealed before test RUL labels are loaded. The implementation should make this ordering auditable in code and in the verification record.

## 9. Phase 8.5 implementation deliverables

Subject to project-owner approval, implement:

- `src/vanguard/phase8/phase8_5_lifestage_robustness.py`
- `tests/test_phase8_5_lifestage.py`
- `results/phase8/phase8_5_lifestage_metrics.csv`
- `results/phase8/phase8_5_trajectory_stability.csv`
- `results/phase8/phase8_5_verification.json`
- `reports/figures/phase8/phase8_5_lifestage_error_intervals.png`
- `reports/figures/phase8/phase8_5_sequential_trajectories.png`
- `reports/phase8/phase8_5_lifestage_robustness_report.md`

Use `results/phase8/phase8_5_lifestage_metrics.csv` as the canonical output name. If a downstream consumer requires the design-matrix legacy filename `results/phase8/lifestage_finegrained_metrics.csv`, create a byte-identical compatibility copy and record that relationship in the verification JSON. Do not use the roadmap's alternate `phase8_5_lifestage_robustness.csv` name without a documented reason.

## 10. Mandatory tests and execution gates

Before inference:

1. Confirm the Phase 2 validation IDs against both the split report and Phase 8.0 Dataset & Validation Strategy.
2. Confirm the Phase 7 champion and Phase 8.2 calibrator hashes.
3. Confirm raw dataset hashes against the repository manifest and record actual pre-run hashes.
4. Confirm feature column count/order and causal rolling-feature implementation.
5. Confirm no Phase 8.5 output path will overwrite a historical artifact.
6. Confirm the inference path does not invoke any training, fitting, calibration, or tuning method.
7. Confirm prediction artifacts are sealed before test RUL labels are accessed.

After inference:

1. Recheck protected model and raw-data hashes.
2. Verify exactly 100 terminal engine predictions and exactly 13,096 sequential predictions.
3. Verify terminal and sequential cohort support separately.
4. Verify all required metrics and confidence intervals are finite and correctly defined.
5. Verify acceptance criteria from raw metric outputs; preserve failures.
6. Run the full existing regression suite and the new Phase 8.5 tests.
7. Produce a machine-readable verification record and an audit-ready report.

## 11. Explicit exclusions

Phase 8.5 does not authorize:

- Model retraining, fine-tuning, or replacement.
- Champion or calibrator refitting, recalibration, or reserialization.
- Hyperparameter or threshold tuning.
- Test-label-guided feature selection or prediction adaptation.
- Repetition of Phase 8.4 synthetic noise, missingness, freeze, dropout, or drift grids.
- Rewriting or retroactively modifying sealed Phase 8.4 evidence.
- Treating sequential cycles as independent engines.
- Treating in-sample predictions on the Phase 2 validation engines as independent validation evidence.

## 12. Approval and status

This addendum records the repository-grounded methodological reconciliation and proposed execution controls. It does not itself certify Phase 8.4, change Phase 8.0 acceptance criteria, or claim that Phase 8.5 has been implemented or executed.

**Current status:** Methodological reconciliation drafted. Phase 8.5 implementation and experimental execution remain gated on explicit project-owner approval of this addendum.

**Required owner decision:** Approve this addendum as the governing Phase 8.5 implementation protocol, or request revisions before implementation.

---

## 13. Source records inspected

- `reports/phase8/phase8_0_experimental_protocol.md`
- `reports/phase8/phase8_0_experiment_design_matrix.md`
- `reports/phase8/phase8_0_acceptance_criteria.md`
- `reports/phase8/phase8_0_research_questions_and_hypotheses.md`
- `reports/phase8/phase8_0_dataset_and_validation_strategy.md`
- `reports/phase8/phase8_0_statistical_metrics_specification.md`
- `reports/phase8/phase8_0_execution_roadmap_and_dependencies.md`
- `reports/phase8/phase8_5_preimplementation_scope_audit.md`
- `reports/phase8/phase8_4_documentation_addendum_v1.md`
- `reports/phase8/phase8_4_addendum_verification_v1.txt`
- `reports/phase8_4/phase8_4_independent_forensic_audit.md`
- `data/processed/split_report.md`
- `data/processed/manifest.json`
- `src/vanguard/preprocessing/splitting.py`
- `src/vanguard/phase8/phase8_4_sensor_robustness.py`
- `reports/phase7/phase7_corrected_report.md`
