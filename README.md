# VANGUARD

**Intelligent Predictive Maintenance and Early Failure Detection**

VANGUARD is a research-grade machine learning system for turbofan degradation diagnostics and predictive maintenance (PdM), benchmarked on the NASA C-MAPSS FD001 dataset. The system combines causal temporal feature engineering, an optimized gradient-boosted decision tree pipeline (Phase 7 Champion XGBoost), and finite-sample distribution-free conformal prediction intervals (Phase 8 Uncertainty Quantification), delivered through an interactive Streamlit industrial demonstration dashboard.

---

## Interactive Application Layer (Demonstration MVP)

VANGUARD features a standalone, interactive predictive maintenance dashboard designed for engineering evaluation, flight telemetry scrubbing, and health monitoring demonstration:

```text
NASA C-MAPSS FD001 Telemetry (100 Engines, 13,096 Cycles)
   │
   ▼
Causal Temporal Feature Engineering (150 F2 Predictors: 5, 10, 20-cycle rolling windows)
   │
   ▼
Frozen Phase 7 XGBoost Champion Pipeline Checkpoint (Median Imputer + XGBRegressor)
   │
   ▼
Continuous Predicted RUL (cycles) & Health Severity Category (Critical, Warning, Caution, Nominal)
   │
   ▼
Frozen Phase 8.2 Locally-Adaptive Conformal Calibrator (90% & 95% Marginal Coverage Intervals)
   │
   ▼
Streamlit Dashboard (Live Cycle Scrubber, Degradation Trends, Sensor Intelligence)
```

### Quickstart Launch
```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
streamlit run app.py
```

```bash
# Linux / macOS
source .venv/bin/activate
streamlit run app.py
```
Open **`http://localhost:8501`** in any modern web browser. For detailed walkthrough steps and curated fleet scenarios (Unit 31, 35, 81, 100), see [DEMO.md](DEMO.md).

---

## Research Objectives

- Construct trustworthy, causal per-cycle Remaining Useful Life (RUL) labels and engine-level validation splits without future-cycle data leakage.
- Extract robust physical degradation signatures from multi-sensor telemetry using multi-scale rolling windows (5, 10, and 20 operating cycles).
- Quantify prediction uncertainty using distribution-free conformal calibration, targeting finite-sample nominal statistical coverage rather than uncalibrated point estimates.
- Enforce strict research governance, immutable pre-registered evaluation gates, and audit trails across all development milestones.

---

## Machine Learning & Statistical Methodology

1. **Causal Temporal Feature Engineering (F2 Configuration):**
   - 3 operational setting channels.
   - 21 raw sensor telemetry channels.
   - 63 rolling mean features across 5, 10, and 20-cycle causal windows ($21 \times 3$).
   - 63 rolling slope features across 5, 10, and 20-cycle causal windows ($21 \times 3$).
   - Total feature matrix: exactly **150 continuous predictors**.
2. **Phase 7 Champion Model:**
   - Full 100-engine training fit with median imputation.
   - Tree-based gradient boosting via XGBoost (`max_depth=6`, `learning_rate=0.0119`, `colsample_bytree=0.751`, `min_child_weight=9`, `n_estimators=1120`, `subsample=0.784`).
   - Checkpoint: `models/phase7/final_xgboost_pipeline.joblib` (SHA-256 verified).
3. **Phase 8 Conformal Uncertainty Quantification:**
   - Split-conformal and locally-adaptive normalized conformal prediction fitted on 4,070 independent validation cycles across 20 held-out engines.
   - Heteroscedastic spread model $\sigma(\hat{y}) = \max(5.0, 0.19107 \cdot \hat{y} + 1.2648)$.
   - Calibrator: `models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib` (SHA-256 verified).
   - Targets nominal 90% and 95% marginal coverage on the calibration distribution without parametric normality assumptions (with empirical coverage across sequential trajectories evaluated in the research audit).

---

## Technology Stack

- **Runtime & Base:** Python 3.11, NumPy 2.4.6, Pandas 3.1.0, Scipy 1.17.1.
- **Machine Learning & Modeling:** Scikit-Learn 1.9.1, XGBoost 3.2.0, LightGBM 4.7.0, SHAP 0.51.0, Joblib 1.6.0.
- **Application & Dashboard:** Streamlit, Altair, Matplotlib 3.11.2, Seaborn 0.13.2.
- **Testing & Verification:** Pytest 9.2.0, SHA-256 cryptographic manifests.

---

## Repository Layout

```text
├── app.py                             # Root application launcher (streamlit run app.py)
├── DEMO.md                            # Comprehensive demonstration and walkthrough guide
├── requirements.txt                   # Research environment package manifest
├── requirements-app.txt               # Application layer dependencies
├── data/
│   ├── raw/CMAPSS/                    # NASA C-MAPSS raw benchmark files (train, test, RUL)
│   ├── interim/                       # Intermediate split and labeled artifacts
│   └── processed/                     # Scaler metadata and processed partitions
├── models/
│   ├── phase7/                        # Frozen Phase 7 XGBoost Champion pipeline & config
│   └── phase8/auxiliary/              # Frozen Phase 8.2 Conformal Calibrator checkpoint
├── notebooks/                         # Historical research notebooks (01 to 07)
├── reports/                           # Audit reports, figures, and governance registers
│   ├── phase8/phase8_6/               # Authoritative Phase 8.6 protocol registers
│   └── application/                   # Application completion reports
├── results/
│   ├── phase7/                        # Phase 7 test evaluation metrics and SHAP artifacts
│   └── phase8/                        # Phase 8 sealed test predictions & UQ outputs
├── src/
│   └── vanguard/
│       ├── app/                       # Application layer (dashboard, inference, data service)
│       ├── config.py                  # Shared schema paths and constants
│       ├── data/                      # Raw C-MAPSS data loaders and validators
│       ├── models/                    # Research modeling, pipeline builders, and evaluations
│       ├── phase8/                    # Conformal prediction and life-stage robustness modules
│       ├── preprocessing/             # Causal feature engineering and RUL transformations
│       └── visualization/             # Plotting utilities and figure generators
└── tests/                             # Unit, integration, and dashboard consistency test suite
```

---

## Automated Testing & Integrity Audit

Run the complete test suite including data loaders, feature engineering, research pipelines, and dashboard inference consistency:

```powershell
python -m pytest -v
```

All 7 core project research artifacts are cryptographically protected via SHA-256 hashing. Modifying frozen model checkpoints, calibration artifacts, or sealed predictions is strictly barred by research governance protocol.

---

## Epistemic Status & Governance Limitations

- **Benchmark Scope:** VANGUARD is a retrospective research demonstration developed on simulated turbofan degradation data (NASA C-MAPSS FD001). Results characterize algorithm performance under benchmark simulation conditions and must not be generalized into claims of certified operational airworthiness or flight-critical safety compliance.
- **Phase 8.6 Status:** The retrospective failure-risk evaluation and asymmetric loss analysis (Phase 8.6) remains under formal protocol review. Experimental execution of Phase 8.6 has not been authorized and remains embargoed.
- **Display Categories:** RUL health categories shown in the dashboard (Critical, Warning, Caution, Nominal) are visual demonstration aids, not validated maintenance action thresholds.
