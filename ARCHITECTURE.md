# Initial System Architecture

## Design intent

Keep data preparation, feature construction, training, evaluation, explanations, and inference separate but versioned together. The trained model and the preprocessing it needs are one deployable artifact. A prediction response should identify its model version and express RUL in cycles.

## System flow

```mermaid
flowchart LR
    NASA[NASA C-MAPSS archive] --> ING[Ingestion and schema checks]
    ING --> RAW[(Immutable raw data)]
    RAW --> SPLIT[Engine-level split manifest]
    SPLIT --> PREP[Train-fitted preprocessing and features]
    PREP --> TRAIN[Model experiments]
    TRAIN --> EVAL[Validation evaluation]
    EVAL -->|selected candidate| PACKAGE[Versioned model package]
    PACKAGE -. final review only .-> FINAL[Final official test evaluation]
    PACKAGE --> API[FastAPI inference service]
    API --> UI[Streamlit dashboard]
    PACKAGE --> EXPLAIN[SHAP explanation component]
    EXPLAIN --> API
    EVAL --> LOG[Experiment configuration and results]
    TRAIN --> LOG
    PACKAGE --> LOG
    TEST[Official test set and RUL reference] -. final evaluation only .-> FINAL
    FINAL --> LOG
```

## Component responsibilities

| Component | Responsibility | Key boundary |
| --- | --- | --- |
| Data ingestion | Read source files, assign schema, validate IDs/cycles/columns, record provenance and checksums. | Raw source data remains unchanged; no model fitting. |
| Split manifest | Assign complete training engine trajectories to train or validation and store the seed and IDs. | Split engines before making row/window examples. Treat the official test file as a separate dataset; NASA restarts its unit numbering in each file. |
| Preprocessing and features | Build RUL labels for training, apply documented sensor handling and history features, and fit transforms. | Every learned transform fits on training engines only; time features use no future observations. |
| Model experiments | Provide interchangeable scikit-learn, XGBoost, and later PyTorch estimators. | Configuration and artifact metadata must identify data subset, target, features, and seed. |
| Evaluation | Calculate validation metrics and the final official test metrics when authorized by the project workflow. | Test references are excluded from selection, calibration, and tuning. |
| Anomaly module | Produce a sensor anomaly score or flag when a method is supported by available data. | Keep anomaly results separate from RUL; identify natural labels versus synthetic proxies. |
| Explanation module | Compute SHAP outputs for supported models and preserve feature mappings. | Explanations are model attributions, not causal diagnosis. Background data comes from training only. |
| Model package | Store estimator, preprocessing, input schema, risk thresholds, and version metadata together. | Inference must load a fixed artifact; it must not fit or silently modify preprocessing. |
| FastAPI | Validate requests, run versioned inference, and return RUL, threshold-based risk, supported anomaly output, and metadata. | Reject incompatible schemas; identify cycles, model version, and threshold configuration. |
| Streamlit | Display trajectory summaries, RUL estimate, risk band, sensor behavior, and supported explanations. | Clearly label sample/data context and the benchmark's research limitations. |
| Experiment record | Persist configuration and measured metrics, linked to split/data and artifact IDs. | Store only results that were actually run. |

## Proposed repository layout

The Phase 2 implementation now has this structure; model, API, UI, and deployment modules remain for later phases:

```text
VANGUARD/
├── PROJECT_REQUIREMENTS.md
├── RESEARCH_NOTES.md
├── DEVELOPMENT_ROADMAP.md
├── ARCHITECTURE.md
├── README.md
├── requirements.txt
├── pyproject.toml
├── data/
│   ├── raw/CMAPSS/          # NASA source files; excluded from version control
│   ├── interim/             # Split manifests and intermediate data; excluded
│   └── processed/           # RUL-labeled/scaled data; excluded
├── docs/                    # Dataset, EDA, and preprocessing reports
├── notebooks/              # Inspection, EDA, and data preprocessing
├── reports/figures/         # EDA figures
├── scripts/                 # Safe FD001 acquisition helper
├── src/vanguard/
│   ├── config.py
│   ├── data/                # Loading, validation, quality summaries
│   ├── preprocessing/       # RUL, engine splits, sensor reports, scaling
│   └── visualization/       # Reusable EDA plots
└── tests/                   # Loader, validation, RUL, and preprocessing tests
```

## Prediction contract (initial)

The final request/response schema depends on the chosen inference mode and will be specified before API implementation. The initial response concept is:

- `engine_id` or caller-provided request identifier.
- `predicted_rul_cycles`: non-negative estimate in cycles.
- `risk_band`: a named category derived from configured RUL thresholds, with thresholds included in model/service metadata.
- `anomaly_score` and/or `anomaly_flags`: present only when a validated anomaly method is included in the model package.
- `model_version` and `feature_schema_version`.
- Optional explanation payload for supported model/feature combinations.

The API must not describe a risk band as a calibrated failure probability. Missing or incompatible fields should produce a clear validation error rather than an undocumented fallback.

## Initial implementation boundaries

- Phase 1 produces design documents only.
- Phase 2 will establish the data contract and split manifest before any model training.
- The official test reference is used once for final evaluation after candidate selection.
- The anomaly track can remain exploratory if verified anomaly labels are unavailable.
- The repository has an isolated Git root under `VANGUARD/`; the Desktop parent contains unrelated user files.
- Data, `.venv`, and cache directories are excluded from the project repository.
