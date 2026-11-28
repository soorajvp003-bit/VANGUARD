# VANGUARD — Turbofan Predictive Maintenance MVP Demonstration Guide

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Target Milestone:** Accelerated Internship-Ready Demonstration (November 29, 2026)  
**Dataset:** NASA C-MAPSS Turbofan Degradation Benchmark (FD001)  
**Application Type:** Streamlit Industrial Health Intelligence Dashboard  

---

## 1. System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   VANGUARD SYSTEM ARCHITECTURE                                  │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
                                                  │
                                                  ▼
                                 ┌───────────────────────────────────┐
                                 │   NASA C-MAPSS FD001 Telemetry    │
                                 │     (data/raw/CMAPSS/test_FD001)  │
                                 └───────────────────────────────────┘
                                                  │
                                                  ▼
                                 ┌───────────────────────────────────┐
                                 │    Existing Data Loader Layer     │
                                 │   (vanguard.data.loader.load_*)   │
                                 └───────────────────────────────────┘
                                                  │
                                                  ▼
                                 ┌───────────────────────────────────┐
                                 │ Causal Temporal Feature Pipeline  │
                                 │  • Leakage-safe history slicing   │
                                 │  • 5, 10, 20-cycle rolling windows│
                                 └───────────────────────────────────┘
                                                  │
                                                  ▼
                                 ┌───────────────────────────────────┐
                                 │      150 F2 Predictor Matrix      │
                                 │ • 3 Settings + 21 Raw Sensors     │
                                 │ • 63 Rolling Means + 63 Slopes    │
                                 └───────────────────────────────────┘
                                                  │
                                                  ▼
                                 ┌───────────────────────────────────┐
                                 │   Frozen Phase 7 XGBoost Champion │
                                 │    (Median Imputer + Regressor)   │
                                 └───────────────────────────────────┘
                                                  │
                                                  ▼
                                 ┌───────────────────────────────────┐
                                 │    Continuous Predicted RUL (ŷ)   │
                                 │     (Physical lower clipping >=0) │
                                 └───────────────────────────────────┘
                                                  │
                                                  ▼
                                 ┌───────────────────────────────────┐
                                 │ Frozen Phase 8.2 Conformal Calibr.│
                                 │ • Locally-Adaptive Heteroscedastic│
                                 │ • 90% & 95% Marginal Coverage CIs │
                                 └───────────────────────────────────┘
                                                  │
                                                  ▼
                                 ┌───────────────────────────────────┐
                                 │  Interactive Streamlit Dashboard  │
                                 │ • Fleet Browser & Cycle Scrubber  │
                                 │ • Real-Time RUL & Conformal Gauge │
                                 │ • Sensor Time Series Trends       │
                                 └───────────────────────────────────┘
```

---

## 2. Environment Setup & Launch Instructions

### 2.1 Prerequisites
* Python 3.11+
* Active project virtual environment (`.venv`)

### 2.2 Quickstart Launch (One Command)
From the repository root:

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

The application will launch locally at:
**`http://localhost:8501`**

---

## 3. Recommended Demonstration Walkthrough

For an impactful, highly professional technical demonstration, follow this 4-step workflow:

### Step 1: Fleet Inventory & Nominal State
1. Launch the dashboard. The application loads the built-in **NASA C-MAPSS FD001** fleet ($N=100$ engines, $13,096$ operating cycles).
2. Under **Curated Fleet Scenarios**, select **`Unit 100 — Early-Life Healthy Operation`**.
3. Point out the **Nominal (Green)** status badge and RUL estimate (>120 cycles).
4. Note the wide conformal uncertainty band: early in an engine's life, physical degradation has barely manifested, so statistical uncertainty is naturally higher—a key advantage of VANGUARD's locally-adaptive conformal model.

### Step 2: Time-Scrubbing Degradation Progression
1. With Unit 100 or Unit 35 selected, use the **Operating Cycle Slider** to scrub from cycle 20 forward to cycle 120.
2. Observe the predicted RUL smoothly decline in real time.
3. Switch to the **`Sensor Intelligence`** tab to show accelerated drift in critical channels:
   - **`sensor_2`** (Low-Pressure Compressor outlet temperature) rising steadily.
   - **`sensor_4`** (Low-Pressure Turbine outlet temperature) increasing.
   - **`sensor_11`** (High-Pressure Compressor outlet static pressure) drifting upward.

### Step 3: Imminent Terminal Failure Diagnostics
1. Under **Curated Fleet Scenarios**, select **`Unit 31 — Critical Terminal Imminent (Late Life)`**.
2. Notice the automatic alert status: **`CRITICAL (Red)`** ($\hat{y} \le 15$ cycles).
3. Switch to the **`Conformal Uncertainty`** tab:
   - The conformal prediction interval tightens dramatically near failure ($[L, U]$ width shrinks).
   - Illustrates finite-sample conformal uncertainty bounds: under the nominal 95% marginal coverage level, the interval $[L, U]$ reflects calibrated prediction bounds on the benchmark test set. Note: Conformal intervals provide statistical coverage under exchangeability/calibration assumptions, rather than validated real-world maintenance dispatch thresholds or operational safety guarantees.

### Step 4: Model Transparency & Research Governance
1. Navigate to the **`Model & Governance`** tab.
2. Review the technical architecture: XGBoost champion, 150 continuous features, median imputer, and calibration on 4,070 validation cycles.
3. Highlight the research governance disclaimers: explains that VANGUARD adheres to strict preregistration boundaries, that Phase 8.6 is under review, and that simulation results are not certified for flight-critical avionics.

---

## 4. Key Scientific & Technical Concepts

### 4.1 150 Causal F2 Features
All rolling means and rolling slopes over windows of 5, 10, and 20 operating cycles are calculated strictly from past and current cycles ($t' \le t$). No future sensor readings leak into inference.

### 4.2 Locally-Adaptive Conformal Prediction
Standard neural networks and regression models output single-point estimates that can be dangerously misleading near mechanical failure. VANGUARD applies **finite-sample distribution-free conformal calibration**:
$$\sigma(\hat{y}) = \max(5.0, 0.19107 \cdot \hat{y} + 1.2648)$$
$$\hat{C}_{0.95}(\hat{y}) = [\max(0, \hat{y} - 2.3074 \cdot \sigma(\hat{y})), \; \hat{y} + 2.3074 \cdot \sigma(\hat{y})]$$
This targets nominal 95% marginal coverage without assuming Gaussian errors; empirical coverage across sequential trajectories exhibits life-stage variation as analyzed in Phase 8.2 (with empirical coverage on test set trajectories documented in the research audit).

---

## 5. Automated Verification & Testing

Verify that all application inference components and existing regression tests pass:

```powershell
python -m pytest tests/test_dashboard_inference.py -v
```

This test suite explicitly verifies:
- Champion model and calibrator loading.
- Exact 150 F2 feature count and column ordering.
- Zero future-cycle leakage.
- Prediction determinism and physical lower-bound clipping.
- Exact numerical match with the frozen Phase 8.5 sealed predictions.
