# VANGUARD

**Intelligent Predictive Maintenance and Early Failure Detection**

VANGUARD is a research-grade machine learning system for turbofan degradation diagnostics and predictive maintenance (PdM), benchmarked on the NASA C-MAPSS FD001 simulated turbofan dataset. The system combines strictly causal temporal feature engineering (`150` F2 predictors), a frozen Phase 7 XGBoost Champion regression pipeline, and a frozen Phase 8.2 locally-adaptive conformal prediction calibrator, delivered through a six-page interactive Streamlit aerospace command-centre application with A4 PDF diagnostic dossier export.

---

## Six-Page Application Architecture

VANGUARD's interactive demonstration interface (`app.py` -> `src/vanguard/app/router.py`) is organized around centralized session state (`state.py`) and six specialized command modules:

```text
NASA C-MAPSS FD001 Telemetry (100 Test Engines, 13,096 Cycles) OR Custom CSV Upload
   │
   ▼
Causal Data & Slicing Layer (data_service.py / analytics_service.py)
   │  • Strict causal filtering: time_in_cycles <= selected_cycle (zero future leakage)
   ▼
Causal Temporal Feature Pipeline (150 F2 Predictors: 5, 10, 20-cycle trailing windows)
   │  • 3 operational settings + 21 raw sensors + 63 rolling means + 63 OLS slopes
   ▼
Frozen Phase 7 XGBoost Champion Pipeline (models/phase7/final_xgboost_pipeline.joblib)
   │  • Continuous predicted RUL (>= 0) & illustrative Health Category
   ▼
Frozen Phase 8.2 Locally-Adaptive Conformal Calibrator (90% & 95% Marginal Coverage CIs)
   │
   ▼
Six-Page Aerospace Command Centre (router.py)
   ├── 1. Fleet Overview        (page_1_fleet_overview.py)     — Fleet KPIs, active RUL & 90/95% CIs, causal sensor summary
   ├── 2. 3D Visualizer         (page_2_turbofan_visualizer.py)— Offline Three.js illustrative turbofan assembly
   ├── 3. Trajectory & Replay   (page_3_trajectory_replay.py)  — Transport controls, milestones, causal vs. future overlay
   ├── 4. Sensor Analytics      (page_4_sensor_analytics.py)   — Rolling ±2σ, velocity, correlation, phase space, drift
   ├── 5. Fleet Comparison      (page_5_engine_comparison.py)  — 2–4 engine side-by-side RUL, sensors & scorecard
   └── 6. Reports & Governance  (page_6_report_governance.py)  — 5-page ReportLab A4 PDF export & research governance
```

### Page-by-Page Capabilities & Scientific Boundaries

1. **Page 1 — Fleet Command Center (`page_1_fleet_overview.py`):** Displays fleet-level statistics (`100` engines, `13,096` cycles), curated operational scenarios (`Units 31, 35, 81, 100`), live active engine RUL hero metrics, both `90%` and `95%` conformal intervals, and a causal sensor summary table synchronized with sidebar controls.
2. **Page 2 — Illustrative 3D Turbofan Visualization (`page_2_turbofan_visualizer.py` + `threejs_viewer.py`):** Renders an offline-bundled Three.js + OrbitControls procedural turbofan assembly (`Fan -> LPC -> HPC -> Combustor -> HPT -> LPT -> Exhaust`) with orbit/pan/zoom, cutaway casing modes (`90°`, `180°`, `Full`, `Off`), section spotlighting, airflow particles, reduced-motion support, and WebGL fallback. *Limitation: strictly an illustrative engineering visualization for spatial orientation, not a validated physical digital twin or CAD thermal simulation.*
3. **Page 3 — Trajectory Analysis & Causal Historical Replay (`page_3_trajectory_replay.py` + `replay_service.py`):** Interactive playback (`First`, `Step -1`, `Play/Pause`, `Step +1`, `Last`, speed presets `0.5x`–`5x`), cycle scrubber, lifecycle milestone tracking, conformal coverage diagnostics, and strict visual separation between solid causal history ($\le t$) and dashed retrospective future model predictions ($> t$, not ground truth).
4. **Page 4 — Deep Sensor Analytics & Degradation Forensics (`page_4_sensor_analytics.py` + `analytics_service.py`):** Multi-channel explorer, 15-cycle trailing rolling mean & $\pm 2\sigma$ volatility bounds, 1st-difference rate of change & smoothed velocity, cross-sensor Pearson correlation heatmap, 2D state-space phase trajectories, and early/late-life (`25%`) empirical distributional drift—all computed strictly on `cycles <= selected_cycle`. *Limitation: statistical associations do not constitute isolated physical component fault diagnoses.*
5. **Page 5 — Multi-Engine Fleet Comparison (`page_5_engine_comparison.py`):** Benchmarks `2` to `4` engines side-by-side with terminal RUL cards, superimposed RUL trajectories, cross-engine common sensor overlays, and a comparative diagnostic scorecard. Includes dual alignment (`Absolute Operating Cycles` vs. `Normalized Lifecycle Elapsed (% of T_max)`). *Limitation: normalized lifecycle percentage is a retrospective descriptive comparison tool, because $T_{\max}$ is unknown in online operation.*
6. **Page 6 — Diagnostic PDF Reports & Research Governance (`page_6_report_governance.py` + `pdf_service.py`):** Compiles an in-memory, grayscale-readable 5-page A4 diagnostic PDF dossier (`Page 1: Executive Summary`, `Page 2: Engine Telemetry`, `Page 3: RUL Trajectory & Uncertainty`, `Page 4: Statistical Analytics`, `Page 5: Model & Research Governance`) with automatic cache invalidation when the selected engine, cycle, or sensors change, alongside full provenance and protocol status registers.

---

## Installation & Launch (Windows PowerShell)

### 1. Create and Activate Virtual Environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install Research & Application Dependencies
```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -r requirements-app.txt
```
> Core research packages (`numpy`, `pandas`, `scikit-learn`, `xgboost`, `matplotlib`, `pytest`, etc.) are pinned in `requirements.txt`. Application layer dependencies (`streamlit`, `altair`, `pyarrow`, `watchdog`, `reportlab`) are specified in `requirements-app.txt`.

### 3. Launch the Dashboard
```powershell
streamlit run app.py
```
Open **`http://localhost:8501`** in a web browser. For a step-by-step live walkthrough suitable for technical interviews or demonstrations, see [DEMO.md](DEMO.md).

*(Linux/macOS equivalent: `source .venv/bin/activate && streamlit run app.py`)*

---

## Research Objectives & Frozen ML Methodology

1. **NASA C-MAPSS FD001 Benchmark:** `100` training run-to-failure trajectories and `100` test trajectories (`13,096` test cycles) under sea-level static single-condition simulation. Ground-truth `RUL_FD001.txt` labels and sealed Phase 8.5 outputs are never accessed during dashboard execution.
2. **Causal Temporal Feature Engineering (F2 Configuration — 150 Predictors):**
   - `3` operational setting channels (`op_setting_1..3`).
   - `21` raw sensor channels (`sensor_1..21`).
   - `63` causal trailing rolling means ($21 \times 3$ windows: `5`, `10`, `20` cycles, `center=False`).
   - `63` causal trailing OLS rolling slopes ($21 \times 3$ windows: `5`, `10`, `20` cycles).
3. **Frozen Phase 7 Champion Model (`models/phase7/final_xgboost_pipeline.joblib`):**
   - Median imputer fitted on training partitions + `XGBRegressor` (`max_depth=6`, `learning_rate=0.0119`, `colsample_bytree=0.751`, `min_child_weight=9`, `n_estimators=1120`, `subsample=0.784`).
4. **Frozen Phase 8.2 Conformal Calibrator (`models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib`):**
   - Locally-adaptive split-conformal prediction fitted strictly on `4,070` independent validation cycles across `20` held-out Phase 2 engines.
   - Heteroscedastic spread function $\sigma(\hat{y}) = \max(5.0, 0.19107 \cdot \hat{y} + 1.2648)$ targeting nominal `90%` and `95%` marginal coverage without Gaussian error assumptions.

---

## Repository Layout

```text
├── app.py                               # Root Streamlit entry point (streamlit run app.py)
├── DEMO.md                              # 9-step demonstration & interview walkthrough
├── requirements.txt                     # Frozen research environment dependencies
├── requirements-app.txt                 # Application layer dependencies (incl. reportlab)
├── data/
│   ├── raw/CMAPSS/                      # Protected C-MAPSS FD001 raw files
│   ├── interim/                         # Intermediate split & labeled artifacts
│   └── processed/                       # Processed feature partitions
├── models/
│   ├── phase7/                          # Frozen Phase 7 XGBoost champion pipeline
│   └── phase8/auxiliary/                # Frozen Phase 8.2 conformal calibrator
├── reports/
│   ├── application/                     # Stage 0–6 application audits & completion reports
│   ├── figures/screenshots/             # Genuine UI & PDF verification screenshots
│   └── phase8/                          # Phase 8.0–8.6 preregistration & closure records
├── results/
│   ├── phase7/                          # Phase 7 evaluation metrics & SHAP artifacts
│   └── phase8/                          # Sealed Phase 8.5 predictions & UQ outputs
├── src/vanguard/
│   ├── app/
│   │   ├── pages/                       # Six modular command-centre page renderers
│   │   ├── static/js/                   # Local Three.js & OrbitControls bundles (offline-ready)
│   │   ├── analytics_service.py         # Causal slicing, rolling, correlation, drift & comparison logic
│   │   ├── charts.py                    # Dark-industrial Matplotlib visualization builders
│   │   ├── components.py                # Reusable UI hero cards & governance disclosures
│   │   ├── data_service.py              # Safe C-MAPSS loading & custom CSV validation
│   │   ├── inference.py                 # Frozen 150-feature causal inference & conformal adapter
│   │   ├── pdf_service.py               # 5-page ReportLab A4 PDF diagnostic dossier generator
│   │   ├── replay_service.py            # Trajectory replay transport state & milestone logic
│   │   ├── router.py                    # Six-page sidebar navigation & orchestrator
│   │   ├── state.py                     # Centralized session-state management
│   │   └── threejs_viewer.py            # Procedural WebGL turbofan viewer generator
│   ├── config.py                        # Shared dataset paths and schema constants
│   ├── data/                            # Raw C-MAPSS loaders & schema validators
│   ├── models/                          # Phase 5–7 model training & evaluation modules
│   ├── phase8/                          # Phase 8 UQ, calibration & robustness modules
│   └── preprocessing/                   # Causal temporal feature engineering
└── tests/                               # Complete research & dashboard verification suite
```

---

## Automated Testing & Integrity Audit

Execute the complete repository test suite (data loaders, feature engineering, model pipelines, Phase 8 UQ, causal isolation, 3D viewer, replay, analytics, PDF generation, and Page 1–6 integration):

```powershell
# Complete repository regression suite
python -m pytest -v

# Dashboard upgrade & causal hardening suite only
python -m pytest tests/test_dashboard_upgrade.py -v

# Dashboard inference & sealed consistency suite
python -m pytest tests/test_dashboard_inference.py -v
```

Six protected research assets plus the separately frozen Phase 8.0 specification (`reports/phase8/phase8_0_acceptance_criteria.md`) are protected via SHA-256 verification and must never be modified or overwritten by the application layer.

---

## Scientific Limitations & Research Governance

- **Prototype Non-Airworthiness Notice:** *VANGUARD is a research and educational predictive-maintenance prototype evaluated using NASA C-MAPSS FD001 simulated turbofan degradation data. Its outputs are not certified maintenance recommendations and must not be used for operational airworthiness decisions.*
- **Phase 8.5 Qualification Status:** `CLOSED_WITH_QUALIFICATIONS` — numerical/execution integrity certified (Track A), critical late-life precision (`CRIT-8.5.2`) passed, while preregistered error-monotonicity (`CRIT-8.5.1` / `RQ5-H5`) failed (Track B).
- **Phase 8.6 Execution Embargo:** Protocol design is under review; experimental execution remains **unauthorized** (`STRICTLY ACTIVE EMBARGO`).
- **Phase 9 Status:** Not started.
- **Illustrative Display Thresholds:** Health bands (`Critical`, `Warning`, `Caution`, `Nominal`) are visual demonstration aids rather than certified maintenance dispatch thresholds, and conformal intervals reflect exchangeable FD001 validation calibration rather than real-world safety bounds.
