# VANGUARD
### Intelligent Predictive Maintenance and Early Failure Detection

VANGUARD is a Python-based predictive maintenance and machine learning application for analyzing turbofan engine degradation and estimating Remaining Useful Life (RUL). It is benchmarked on NASA's C-MAPSS FD001 simulated turbofan dataset.

The project combines causal temporal feature engineering, a frozen XGBoost regression pipeline, locally adaptive conformal prediction, and a six-page Streamlit dashboard. It also generates A4 PDF diagnostic dossiers with model provenance and research-governance information.

> **Research prototype:** VANGUARD is intended for research and educational demonstration. It is not certified for operational maintenance or aircraft airworthiness decisions.

---

## Dashboard Preview

The application provides six connected views for fleet monitoring, engine visualization, trajectory analysis, sensor analytics, fleet comparison, and reporting.

![VANGUARD Fleet Overview](reports/figures/screenshots/stage6_01_page1_unit100_nominal.png)

## Application Features

| Dashboard page | What it provides |
|---|---|
| **1. Fleet Overview** | Fleet-level KPIs, active-engine RUL estimate, conformal intervals, and causal sensor summary. |
| **2. 3D Turbofan Visualizer** | Offline-bundled Three.js turbofan assembly with orbit, pan, zoom, and illustrative cutaway views. |
| **3. Trajectory & Replay** | Cycle-by-cycle historical replay, transport controls, lifecycle milestones, and causal-versus-retrospective visualization. |
| **4. Sensor Analytics** | Trailing rolling statistics, rate of change, sensor correlation, phase-space views, and distributional drift. |
| **5. Fleet Comparison** | Side-by-side comparison of 2–4 engines, RUL trajectories, common sensor channels, and diagnostic scorecards. |
| **6. Reports & Governance** | Five-page A4 PDF diagnostic dossier, provenance information, and research-governance status. |

## Application Screenshots

### 3D Turbofan Visualization

![3D Turbofan](reports/figures/screenshots/stage6_03_page2_3d_turbofan.png)

### Trajectory Analysis & Replay

![Trajectory Replay](reports/figures/screenshots/stage6_04_page3_trajectory_replay.png)

### Sensor Analytics

![Sensor Analytics](reports/figures/screenshots/stage6_05_page4_sensor_analytics.png)

### Fleet Comparison

![Fleet Comparison](reports/figures/screenshots/stage6_06_page5_fleet_comparison.png)

### Diagnostic Reports & Governance

![Reports and Governance](reports/figures/screenshots/stage6_07_page6_pdf_ready.png)

---

## Technology Stack

- **Language:** Python
- **Data processing:** Pandas, NumPy
- **Machine learning:** XGBoost, Scikit-learn
- **Application:** Streamlit
- **Visualization:** Matplotlib, Altair, Three.js
- **PDF reporting:** ReportLab
- **Testing:** Pytest

---

## Machine Learning Methodology

### Dataset

VANGUARD uses the NASA C-MAPSS FD001 simulated turbofan benchmark:

- 100 training run-to-failure trajectories.
- 100 test trajectories.
- 13,096 test cycles.
- A single simulated operating condition.

### Causal Feature Engineering

The frozen F2 feature configuration contains **150 predictors**:

- 3 operational setting channels.
- 21 raw sensor channels.
- 63 trailing rolling means across 5-, 10-, and 20-cycle windows.
- 63 trailing ordinary least-squares slopes across the same windows.

The dashboard applies strict cycle-based filtering: data after the selected operating cycle is excluded from causal views and inference.

### Frozen Prediction Pipeline

The deployed Phase 7 champion pipeline is:

`models/phase7/final_xgboost_pipeline.joblib`

It contains median imputation followed by an XGBoost regressor. The dashboard uses this frozen pipeline for continuous RUL estimates.

### Prediction Uncertainty

The application uses the frozen Phase 8.2 locally adaptive conformal calibrator:

`models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib`

It provides nominal 90% and 95% marginal prediction intervals based on independent validation data. These intervals describe calibration on the FD001 benchmark; they are not real-world safety bounds.

---

## Installation & Launch

The following instructions use Windows PowerShell.

### 1. Clone the repository

```powershell
git clone https://github.com/soorajvp003-bit/VANGUARD.git
cd VANGUARD
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -r requirements-app.txt
```

### 4. Launch the dashboard

```powershell
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

For a guided walkthrough, see [DEMO.md](DEMO.md).

---

## Testing

Run the complete regression suite:

```powershell
python -m pytest -v
```

Focused dashboard test suites:

```powershell
python -m pytest tests/test_dashboard_upgrade.py -v
python -m pytest tests/test_dashboard_inference.py -v
```

The tests cover data loading, feature engineering, model pipelines, uncertainty quantification, causal isolation, visualization, replay, analytics, PDF generation, and dashboard integration.

---

## Repository Structure

```text
VANGUARD/
├── app.py
├── DEMO.md
├── requirements.txt
├── requirements-app.txt
├── data/
├── models/
│   ├── phase7/
│   └── phase8/auxiliary/
├── reports/
│   ├── application/
│   ├── figures/screenshots/
│   └── phase8/
├── results/
│   ├── phase7/
│   └── phase8/
├── src/
│   └── vanguard/
│       ├── app/
│       │   ├── pages/
│       │   └── ...
│       ├── data/
│       ├── models/
│       ├── phase8/
│       └── preprocessing/
└── tests/
```

---

## Research Status & Limitations

- **Phase 8.5:** `CLOSED_WITH_QUALIFICATIONS`. Execution/numerical integrity (Track A) was certified; the preregistered error-monotonicity hypothesis (Track B) failed.
- **Phase 8.6:** Protocol design is under review. Implementation and experimental execution remain strictly unauthorized.
- **Phase 9:** Not started.
- **3D visualization:** An illustrative engineering visualization for spatial orientation; it is not a validated physical digital twin or CAD thermal simulation.
- **Health categories:** Display thresholds are illustrative aids, not certified maintenance dispatch thresholds.
- **Sensor analytics:** Statistical associations do not establish isolated physical component faults.
- **Conformal intervals:** Reflect calibration on FD001 validation data and must not be interpreted as real-world safety guarantees.

Six protected research assets and the Phase 8.0 acceptance specification are subject to SHA-256 integrity verification and must not be modified by the application layer.

---

## Demo & Further Documentation

- [Guided application walkthrough](DEMO.md)
- [System architecture](ARCHITECTURE.md)

For implementation details, research protocols, evaluation artifacts, and audit records, see the relevant folders in `docs/`, `reports/`, and `results/`.