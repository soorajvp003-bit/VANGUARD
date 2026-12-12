# VANGUARD System Architecture

**Entry Point:** `app.py`  
**Core Package:** `src/vanguard/`  
**Application Layer:** `src/vanguard/app/`  
**Configuration:** `src/vanguard/config.py`

---

## 1. Layered Modular Architecture

```text
+-------------------------------------------------------------------------+
|                       PRESENTATION & ROUTING LAYER                      |
|   app.py -> router.py (Sidebar Context, Navigation, CSS, Upload Guard)  |
|   state.py (Unified session_state, set_active_cycle, Presentation Mode) |
|   components.py (Aerospace Metric Cards, Risk Badges, Status Headers)   |
+------------------------------------+------------------------------------+
                                     |
         +---------------------------+---------------------------+
         v                           v                           v
+------------------+      +--------------------+      +-------------------+
|  PAGES 1, 2, 3   |      |    PAGES 4 & 5     |      |      PAGE 6       |
| - Fleet Overview |      | - Deep Sensor Lab  |      | - PDF Generator   |
| - 3D Turbofan JS |      | - 4 Forensic Tabs  |      | - Governance Lock |
| - Causal Replay  |      | - Multi-Engine Comp|      | - Phase 8.6 Gate  |
+--------+---------+      +---------+----------+      +---------+---------+
         |                          |                           |
         +--------------------------+---------------------------+
                                    |
                                    v
+-------------------------------------------------------------------------+
|                        DOMAIN & SERVICE LAYER                           |
| - data_service.py     : FD001 loader + strict 26-column CSV validation  |
| - inference.py        : Feature builder (150 cols), XGBoost + Conformal |
| - replay_service.py   : Transport state, step/jump, milestone extractor |
| - analytics_service.py: Causal <=t slicing, rolling/diff/corr/drift/2D  |
| - threejs_viewer.py   : Procedural WebGL cutaway turbofan + telemetry   |
| - charts.py           : 11 Plotly figure builders (dark aerospace theme)|
| - pdf_service.py      : 5-page ReportLab + 300-DPI Matplotlib dossier   |
+------------------------------------+------------------------------------+
                                     |
                                     v
+-------------------------------------------------------------------------+
|                    FROZEN RESEARCH & MODEL ARTIFACTS                    |
| - models/phase7/final_xgboost_pipeline.joblib (SimpleImputer + XGB)     |
| - models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib          |
| - data/raw/CMAPSS/{train_FD001.txt, test_FD001.txt, RUL_FD001.txt}      |
| - results/phase8/phase8_5_sealed_test_predictions.csv (SHA-protected)   |
+-------------------------------------------------------------------------+
```

---

## 2. Strict Causal Inference & Anti-Leakage Architecture

A foundational engineering invariant across all VANGUARD runtime modules is **strict causal horizon isolation** (`cycle <= selected_cycle`, denoted `t`):

1. **Feature Extraction (`inference.py`):** Rolling statistics, exponential weighted moving averages (EWMA), lags, and cycle trends (`150` engineered predictors matching `final_xgboost_pipeline.joblib` `n_features_in_=150`) are computed strictly on `[1..t]`. No future telemetry (`> t`) enters the feature matrix.
2. **Uncertainty Quantification (`inference.py` + `phase8_2_conformal_calibrator.joblib`):**
   - Point estimate $\hat{y}_t$ produced by frozen `XGBRegressor(n_estimators=515, max_depth=6, lr=0.01193, tree_method='approx')`.
   - Heteroscedastic spread function $\sigma(\hat{y}_t) = \max(5.0, 0.19107 \cdot \hat{y}_t + 1.2648)$ calibrated on `4,070` validation cycles (`val_rmse = 30.311`).
   - Normalized Conformal bounds: $\hat{y}_t \pm q_\alpha \cdot \sigma(\hat{y}_t)$ with `q_0.90 = 1.92836`, `q_0.95 = 2.30737`, lower bound clipped at `0`.
3. **Forensic Analytics (`analytics_service.py`):** Correlation matrices, rolling mean/std, first-difference velocities, 2D phase-space manifolds, and early (`25%`) vs. late (`25%`) distributional drift histograms all slice `df[df["cycle"] <= t]` **before** computing statistics — verified by `tests/test_dashboard_upgrade.py` under post-`t` sensor corruption.
4. **Retrospective Visual Context Separation (Page 3):** Dashed future trajectories (`cycles > t`) in `create_replay_trajectory_figure` plot pre-computed causal model predictions for visual context only and cannot feed back into cycle `t` metrics, intervals, or milestone logs.

---

## 3. Data Schema & Ingestion Contract (`data_service.py`)

Custom user telemetry uploaded via the sidebar must satisfy:
- **Exact 26 required columns:** `unit_id`, `cycle`, `op_setting_1`, `op_setting_2`, `op_setting_3`, `sensor_1` through `sensor_21`.
- **Integrity checks:** Non-empty dataframe, strictly numeric finite values (no NaNs/Inf), positive monotonic integer cycles per unit.
- **Graceful rejection:** Any malformed file surfaces an inline validation banner without crashing Streamlit session state or corrupting cached built-in FD001 state.
