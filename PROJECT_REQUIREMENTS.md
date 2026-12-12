# Project Requirements

## Project

**Intelligent Predictive Maintenance and Early Failure Detection System**

This project will build a research and engineering prototype that uses the NASA C-MAPSS turbofan degradation benchmark to estimate Remaining Useful Life (RUL), flag unusual sensor behavior, and present engine-level risk indicators. The prototype is intended for model development and demonstration. C-MAPSS is simulated data, so results do not establish fitness for real aircraft maintenance or safety decisions.

## Goals

1. Estimate RUL in operational cycles from multivariate engine histories.
2. Identify unusual sensor behavior and communicate the limits of anomaly labels in this benchmark.
3. Convert an RUL estimate into a configurable, interpretable risk band.
4. Explain selected predictions with SHAP where the model and feature representation support it.
5. Serve predictions through a FastAPI backend and a Streamlit dashboard.
6. Make experiments reproducible, compare methods fairly, and record configurations and measured results.

## Scope

### Included

- The four classic C-MAPSS subsets, FD001–FD004, subject to verifying the selected files and their schema before use.
- Data ingestion and validation, exploratory analysis, RUL target construction, and engine-level train/validation splitting.
- Reusable feature and preprocessing pipelines with all learned transforms fitted on training engines only.
- Baseline scikit-learn models, followed by XGBoost and selected PyTorch sequence models if justified by baseline results.
- Anomaly-detection experiments with explicit labeling assumptions and separate evaluation from RUL regression.
- RUL-derived risk categories with configurable cycle thresholds; the categories are decision-support proxies, not calibrated failure probabilities.
- Model explanation, experiment records, an API, a dashboard, Docker packaging, documentation, and tests for implemented code.

### Excluded from the initial project

- Training or fine-tuning the NASA C-MAPSS simulator itself.
- Claims that benchmark performance transfers to real aircraft, other engine fleets, or live operations.
- Automated maintenance decisions, flight-control integration, or safety certification.
- Treating an RUL-derived risk band as a statistically calibrated probability of failure.

## Data and target requirements

- Preserve source files and document their provenance, checksum, subset, and license/access metadata when they are obtained.
- Validate the expected per-cycle schema: engine identifier, cycle, three operating settings, and 21 sensor channels. Retain the raw files unchanged.
- Construct training RUL from each training engine's last observed cycle. For a row at cycle `t` in an engine whose final training cycle is `T`, the uncapped target is `T - t`.
- Use the provided test RUL reference only for the final evaluation of each test engine's last observed cycle. Do not use it for feature design, model selection, or threshold tuning.
- If a piecewise or capped RUL target is evaluated, record its cap as an experiment parameter and compare it against uncapped targets; do not silently make it the default.
- Treat anomaly ground truth as unavailable unless verified in the chosen files. Do not label a sensor deviation as a confirmed fault without evidence.

## Validation and leakage controls

- Split by engine identifier before generating overlapping windows or row-level training examples. A single engine must not appear in both training and validation.
- Keep the official test sets outside model selection and use them only for a documented final evaluation.
- Fit imputation, scaling, sensor selection, operating-regime clustering, feature selection, and calibration on training engines only, then apply the fitted transforms to validation/test data.
- Compute rolling or window features from each engine's past and current observations only. Do not allow future-cycle values into a prediction at cycle `t`.
- Record the split seed, engine IDs, dataset subset, target definition, features, and transform parameters for every experiment.

## Evaluation requirements

- Report RUL metrics at the engine's final observed test cycle, aligned with the provided test RUL reference. Include RMSE and the benchmark's asymmetric NASA scoring function; report MAE as a complementary, interpretable metric.
- Report validation results separately from final test results. Never publish an unmeasured score or compare scores with incompatible subsets, target caps, or evaluation protocols.
- For threshold-derived risk bands, document cycle thresholds and report classification metrics only against labels constructed from a stated RUL rule. Describe these as derived labels, not independently observed failures.
- For anomaly detection, use labeled data if available. Otherwise, report the lack of natural anomaly ground truth and limit quantitative claims to clearly identified proxy or controlled-injection experiments.
- Include per-subset results and, where useful, per-engine error distributions; do not rely on a single aggregate score to hide subset differences.

## Explainability requirements

- Explain predictions using the model's declared input representation and preserve feature names through preprocessing where practical.
- Record the SHAP explainer, background sample source, model version, and feature aggregation method.
- Use only training data to select SHAP background samples. Explain that correlated sensors and temporal/window features can make attributions unstable or non-causal.
- Present SHAP as an explanation of model behavior, not a physical diagnosis or causal fault finding.

## Application requirements

- The FastAPI service accepts a validated engine history or supported feature payload, runs the same versioned preprocessing/model pipeline used in development, and returns RUL, risk band, anomaly indicators when supported, and model metadata.
- The Streamlit dashboard allows a user to inspect an engine trajectory, summary prediction, sensor behavior, and available explanation outputs.
- API and dashboard must clearly identify cycle units, model version, risk thresholds, and whether a result comes from validation/test or a user-supplied sample.
- Keep training code separate from inference code. Load a versioned artifact rather than fitting a model at service startup.
- Docker packaging must make the API and dashboard reproducible without bundling the NASA data or exposing secrets.

## Engineering and reproducibility requirements

- Use modular Python packages for data, features, models, evaluation, explainability, API, and UI as the implementation phase begins.
- Store experiment configuration separately from code and persist measured metrics with dataset subset, split, target, model, seed, and artifact identifiers.
- Version model artifacts and their preprocessing metadata together. Validate input columns, ordering, ranges, and missing-value policy at the application boundary.
- Add automated tests for data parsing, target generation, grouped splitting, leakage-sensitive transforms, API schemas, and inference behavior as those components are implemented.
- Do not start training until data availability, project environment, and the approved dataset subset are established in the dataset-preparation phase.

## Phase 1 acceptance criteria

- This document defines scope, data assumptions, leakage controls, evaluation, explainability, and deployment expectations.
- `RESEARCH_NOTES.md` records source-backed benchmark facts and research risks.
- `DEVELOPMENT_ROADMAP.md` records phases and current progress.
- `ARCHITECTURE.md` provides an initial system design.
- No model training is performed in Phase 1.
