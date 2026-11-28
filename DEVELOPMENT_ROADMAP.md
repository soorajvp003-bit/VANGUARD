# Development Roadmap and Progress

## Working rules

- Work one phase at a time and wait for approval of the current phase before beginning the next.
- Do not train models until data preparation and the initial dataset choice are approved.
- Keep validation engines separate from training engines; reserve official test data for final evaluation.
- Log actual experiment configurations and measured results. Never fill gaps with estimated or invented scores.

## Phases

| Phase | Work | Exit evidence | Status |
| --- | --- | --- | --- |
| 1. Research and problem definition | Define project scope, C-MAPSS assumptions, evaluation, leakage controls, research risks, and initial system architecture. | Requirements, source-backed research notes, roadmap/progress record, architecture diagram. | **Complete; approved to proceed by Phase 2 prompt** |
| 2. Environment, data acquisition, EDA, and preparation | Configure Python/Jupyter; acquire FD001; inspect and explore the data; build modular validation, RUL, scaling, and engine-level split tools. | Validated source inventory, executed notebooks, generated figures/reports, preprocessing outputs, and passing tests. | **Complete; see `PHASE_2_REPORT.md`** |
| 2.1 Technical improvements and final verification | Add repeated grouped splits, optional train-fitted constant filtering, engine/stage correlation and outlier analyses, leakage-safe sequence utility, Windows Jupyter investigation, and independent audit. | New technical reports, processed-data audit, clean-environment notebook run, reproducibility comparison, and passing tests. | **Complete; see `PHASE_2_1_REPORT.md`** |
| 3. Comprehensive exploratory data analysis | Characterize FD001 data structure, engine lifecycles, training RUL, sensor distributions/correlations/trends, and candidate features using the preserved engine split. | Executed EDA notebook, figures, tables, report, split/test-RUL leakage checks. | **Complete; see `reports/phase3_eda_report.md`** |
| 4. Feature engineering and selection | Build causal per-engine temporal features; investigate sensor, settings, correlation, stability, and RUL-target configurations without model fitting. | Executed feature notebook, provenance, configuration/selection reports, leakage checks, figures, tables, and tests. | **Complete; see `reports/phase4_feature_engineering_report.md`** |
| 5. Baseline ML development | Compare uncapped/capped RUL and Phase 4 feature configurations using the fixed engine split. | Reproducible baseline experiments and measured engine-level validation metrics. | **Complete; see `reports/phase5_baseline_modeling_report.md` and `reports/phase5_verification.json`** |
| 6. Advanced ML optimization | Compare justified feature/model variants, including XGBoost; tune on validation data only. | Experiment table and selected candidate with configuration and artifact. | Not started |
| 7. Deep learning and anomaly detection | Evaluate selected PyTorch sequence models and anomaly approaches; define anomaly labels/proxies before scoring. | Comparative results with limitations and no unsupported anomaly claims. | Not started |
| 8. Explainability and experimentation | Add SHAP for supported candidates; analyze attribution behavior and run planned ablations. | Explanation examples, methodology, and complete experiment records. | Not started |
| 9. Backend and dashboard | Implement versioned inference pipeline, FastAPI contract, Streamlit views, and Docker packaging. | API/UI run against a fixed artifact and documented input/output schemas. | Not started |
| 10. Testing, deployment, and documentation | Extend automated tests; validate container workflows; write user/developer docs. | Test results, run instructions, limitations, and reproducible deployment instructions. | Not started |

## Phase 1 progress record

**Completed:** 2026-11-03

- Inspected `VANGUARD/`; the project workspace was empty and contained no `AGENTS.md` guidance.
- Defined the project scope, goals, data assumptions, leakage safeguards, evaluation criteria, explainability limits, and application requirements in `PROJECT_REQUIREMENTS.md`.
- Researched NASA's primary C-MAPSS dataset and benchmark sources and recorded their facts, access caveat, and limitations in `RESEARCH_NOTES.md`.
- Created this phased roadmap and status record.
- Added the initial component and data-flow design in `ARCHITECTURE.md`.
- No model code or training was started. No test suite exists yet; tests are planned with implementation in the relevant phases.

## Progress log template

For each future phase, append:

- Date and phase.
- Files or components changed.
- Data subset and provenance, if applicable.
- Validation/test split identifiers and random seed, if applicable.
- Experiment configuration and measured results, if applicable.
- Commands run and test outcomes, if applicable.
- Open issues and approval needed before the next phase.

## Approval gate

The user initiated Phase 2 and Phase 2.1, explicitly authorized Phase 3 EDA and Phase 4 feature engineering, and initiated Phase 5 baseline modeling on 2026-11-04. Phases 1–5 are complete. Phase 6 has not started and requires explicit user approval.

## Phase 2 progress record

**Started:** 2026-11-03 following the user's Phase 2 master prompt.  
**Completed:** 2026-11-03.

- Created an isolated Git repository inside `VANGUARD/`; the execution environment had resolved Git to the Desktop parent, which also contains unrelated files.
- Created `.venv` with Python 3.11.9; installed the pinned data, plotting, JupyterLab, ipykernel, and test dependencies and verified `pip check`.
- Downloaded the official NASA PCoE archive, retained the original ZIP, validated both nested ZIP layers, and extracted only FD001 train/test/reference files without overwriting raw data.
- Recorded local file sizes and SHA-256 hashes in the raw-data manifest.
- Implemented modular loading, schema/data-quality checks, target generation, configurable scaling, grouped splitting, and plotting.
- Created and executed three notebooks; generated six figures, sensor/correlation/outlier tables, an 80/20 engine split, RUL-labeled data, and StandardScaler/MinMaxScaler variants.
- Verified no missing cells or duplicate engine/cycle keys; test RUL reconstruction matches each official final-cycle reference.
- `pytest -v`: 22 passed. All three notebooks executed; source checksums, output artifact hashes, and zero train/validation engine overlap were verified.
- No model training was performed. Phase 3 remains pending user approval.

## Phase 2.1 progress record

**Started:** 2026-11-03 following the user's Phase 2.1 master prompt.  
**Completed:** 2026-11-03.

- Preserved the seed-42 baseline split and added reproducible repeated engine-group splits with complete engine-ID/overlap reports.
- Added an optional constant-feature filter, fitted only on the baseline's 80 training engines; retained every feature in the main processed data.
- Added per-engine and RUL-stage correlation analysis, pooled-IQR stage/engine summaries, figures, and review documentation; no feature or observation removal was made.
- Added partition-aware sequence generation with chronological/horizon metadata and tests for leakage boundaries.
- Reproduced and documented the non-fatal Windows pyzmq warning; kept the existing dependency versions.
- Audited scaler provenance, official test-RUL flow, processed CSVs, and raw checksums; installed a clean isolated verification environment and regenerated notebook outputs for comparison.
- Added tests for the new analyses, repeated splits, feature filtering, sequence generation, and processed artifact integrity. Results are recorded in `PHASE_2_1_REPORT.md`.
- No model training, anomaly model, SHAP, API, dashboard, or Docker work was started. At the Phase 2.1 checkpoint, Phase 3 authorization was pending; the later user prompt defined the Phase 3 EDA scope recorded below.

## Phase 3 progress record — comprehensive EDA

**Started:** 2026-11-03 following the user's Phase 3 EDA prompt.  
**Completed:** 2026-11-03.

- Created and executed `notebooks/03_exploratory_data_analysis.ipynb` using the existing seed-42 split. It verifies that the saved Phase 2 split is unchanged and that the 80/20 engine IDs remain disjoint.
- Restricted sensor, trend, correlation, candidate-feature, and RUL analyses to the 80 training engines. The validation partition is used for split/lifecycle checks only; the test-RUL reference is not loaded.
- Added reusable EDA summaries and Phase 3 plotting functions under `src/vanguard/analysis/eda.py` and `src/vanguard/visualization/phase3_eda.py`.
- Generated eight distinct Phase 3 figures and supporting tables under `reports/figures/` and `reports/tables/`; existing Phase 2 figures and processed data were preserved.
- Wrote `reports/phase3_eda_report.md` and `reports/eda_findings.md`. Findings and Phase 4 recommendations are descriptive; no sensor removal, model fitting, or performance claims were made.
- At the Phase 3 checkpoint, no Phase 4 feature engineering, model training, hyperparameter tuning, or evaluation had started.

## Phase 4 progress record — feature engineering and selection

**Started:** 2026-11-03 following the user's Phase 4 master prompt.  
**Completed:** 2026-11-03.

- Preserved the saved seed-42 80/20 engine split, verified it against the raw training file, and confirmed zero engine overlap. The notebook reads no official test trajectory or test RUL reference.
- Added reusable training-only configuration, per-engine trailing feature, provenance, setting/correlation/VIF, stability, and temporal quality utilities under `src/vanguard/`.
- Implemented raw, first-difference, trailing mean/std/min/max, and per-cycle trailing slope features using windows of 5, 10, and 20. Features remain aligned to the current engine/cycle/RUL row; first-cycle differences/slopes remain missing.
- Evaluated 16 sensor/operating-setting configurations, including all sensors, exact-constant removal, sensor-6 ablations, EDA candidates, symmetric correlated-pair sensitivities, and settings-inclusion ablations. No winning configuration was selected.
- Added separate uncapped and 125-cycle-capped training/validation target columns while preserving the uncapped target.
- Executed `notebooks/04_feature_engineering.ipynb`; generated six Phase 4 figures, 15 CSV tables, three phase reports/findings, and `reports/phase4_verification.json`.
- Added feature engineering tests for rolling calculations, boundaries, ordering, target alignment, future-data isolation, warm-up missingness, split separation, reproducibility, and configuration consistency. `pytest -q`: 40 passed; Python compile checks passed.
- No feature scaling/imputation fit, model training, tuning, predictive evaluation, or Phase 5 work was performed.

## Phase 5 progress record — baseline modeling and comparative evaluation

**Started:** 2026-11-04 following the user's Phase 5 master prompt.  
**Completed:** 2026-11-04.

- Audit before implementation: verified the local raw FD001 training file and saved seed-42 split metadata; independently recomputed the 80/20 engine split and confirmed exact IDs, 16,561/4,070 rows, and zero overlap. Rebuilt RUL targets from raw training rows and matched both saved labeled partitions after sorting by engine/cycle. The pre-change `python -m pytest -q` baseline was **40 passed**.
- Added model/pipeline, evaluation, and experiment modules under `src/vanguard/models/`; added Phase 5 visualizations and a report writer. Pipelines fit median imputation on training rows only; linear, Ridge, and SVR also scale using training rows only.
- Compared Linear Regression, Ridge (alpha 0.1/1/10 sensitivity), 200-tree Random Forest, and RBF SVR. The 46-run staged matrix covers full raw features, six training-constant sensor removal, EDA six with/without settings, correlated eight, full-sensor settings ablation, three temporal feature groups, uncapped/capped RUL, and expanded-feature imputation versus startup-row exclusion.
- Reused the Phase 4 trailing 5/10/20-cycle transforms. The temporal feature set has 360 predictors. Startup-row exclusion removed one row per engine: 80 training rows and 20 validation rows.
- Raw uncapped validation baselines (pooled RMSE / MAE / R²): SVR **35.243 / 25.372 / 0.712**; Random Forest **35.259 / 25.772 / 0.712**; Linear Regression **38.133 / 30.111 / 0.663**; Ridge **38.133 / 30.111 / 0.663**. The raw SVR/RF RMSE difference is only 0.015 cycles on this split.
- Best measured temporal results in the staged comparison were Random Forest with raw, rolling means, and slopes (**RMSE 32.570, MAE 22.498**) and Ridge with the full temporal expansion (**RMSE 34.691, MAE 28.002**). Removing the six constant sensors left raw baseline performance nearly unchanged. Setting ablations showed no large consistent effect. Startup-row exclusion and median imputation produced close results; the preferred strategy differed by model.
- Capped raw validation baselines (pooled RMSE / MAE / R²): Random Forest **17.106 / 12.451 / 0.832**; SVR **17.459 / 11.493 / 0.825**; Linear Regression **20.411 / 16.484 / 0.761**; Ridge **20.411 / 16.484 / 0.761**. The capped SVR stopped at its 20,000-iteration limit; its score is marked `completed_with_warning` and recorded in the report/results CSV.
- Generated `notebooks/05_baseline_modeling.ipynb`, `reports/phase5_baseline_modeling_report.md`, `reports/phase5_verification.json`, experiment/engine/model CSVs, row-level prediction and startup-exclusion CSVs, and eight `phase5_` figures. The notebook source audit confirms no official test trajectories or official test RUL reference were opened.
- Verification command: `python scripts/verify_phase5.py`. Notebook execution completed without stored errors; `python -m compileall -q src scripts tests` passed; final `python -m pytest -q` passed with **53 tests** (40 existing and 13 Phase 5 tests). Selected Ridge and Random Forest runs reproduced within floating-point tolerance. All 46 experiment records have finite metrics; 45 completed without warnings, 1 completed with the SVR warning, and 0 failed.
- Outstanding limitations: results are from 20 validation engines in one fixed simulated FD001 split; the capped SVR fit did not converge before its iteration cap; full temporal Random Forest fits are substantially slower than linear baselines. No result supports real aircraft maintenance decisions. Phase 6 remains pending explicit approval.
