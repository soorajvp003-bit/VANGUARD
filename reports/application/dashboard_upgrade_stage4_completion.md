# VANGUARD Dashboard Upgrade — Stage 4 Completion Report
## Advanced Sensor Analytics & Multi-Engine Fleet Comparison

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001 Turbofan Degradation  
**Stage:** Stage 4 (Advanced Sensor Analytics & Multi-Engine Fleet Comparison)  
**Date:** November 28, 2026  
**Status:** COMPLETE — PENDING PROJECT OWNER ACCEPTANCE  
**Research Execution Embargo:** REMAINS STRICTLY ACTIVE FOR PHASE 8.6  

---

## 1. Executive Summary & Authorization

Stage 4 of the VANGUARD Dashboard Upgrade was authorized by the Project Owner following formal acceptance of Stage 3 (`6977d36`). The objective of Stage 4 is to establish two professional, aerospace-grade analytical workspaces within the 6-page command-centre architecture:

1. **Page 4 — Deep Sensor Analytics & Degradation Forensics (`src/vanguard/app/pages/page_4_sensor_analytics.py`):**
   A diagnostic environment allowing flight engineers to inspect multi-channel sensor degradation, compute rolling volatility bounds ($\pm 2\sigma$), track 1st-difference rates of change and smoothed velocity, explore cross-sensor Pearson correlation matrices, analyze 2D state-space phase trajectories, and evaluate early-life vs. late-life empirical distribution drift.
2. **Page 5 — Multi-Engine Fleet Comparison (`src/vanguard/app/pages/page_5_engine_comparison.py`):**
   A comparative benchmarking console allowing simultaneous evaluation of 2 to 4 engine units (e.g. Units 31, 35, 81, 100), displaying side-by-side RUL cards with 90% and 95% conformal intervals, superimposed RUL trajectories with dual-mode alignment (Absolute Cycles vs. Normalized Lifecycle %), cross-engine common sensor overlays, and a fleet diagnostic scorecard.

All implementation tasks, preliminary legend corrections, algorithmic safeguards, unit and regression tests, cryptographic hash verifications, and live browser visual verifications are 100% complete.

---

## 2. Preliminary Legend Correction Verification

As mandated by the Project Owner prior to Stage 4 development, the future trajectory legend in `src/vanguard/app/charts.py` (`create_replay_trajectory_figure`) was corrected:

- **Previous string:** `"Future Reference (Retrospective Ground Truth)"`
- **Updated string:** `"Future Model Predictions (Retrospective Context)"`

This correction accurately conveys that the dashed future trajectory displays retrospective model predictions generated causally at each future cycle rather than true RUL labels or sealed ground truth. Inference logic was entirely unperturbed.

---

## 3. Architecture & Service Layer Implementation

To ensure modular separation between Streamlit UI presentation and analytical computation, an enterprise-grade analytics service was implemented:

### A. Analytics Service (`src/vanguard/app/analytics_service.py`)
- **`SENSOR_METADATA`**: Exhaustive catalog of all 21 C-MAPSS sensor channels with official engineering descriptions, physical measurement units (°R, psia, rpm, pps/psi, lbm/s), and operational categorization (constant vs. variable).
- **`get_informative_sensors()`**: Defensive filtering function that identifies channels with non-trivial standard deviation ($\sigma > 0.01$). In FD001, constant channels (`sensor_1`, `sensor_5`, `sensor_6`, `sensor_10`, `sensor_16`, `sensor_18`, `sensor_19`) are cleanly excluded, isolating the 14 true operational degradation channels (`sensor_2`, `sensor_3`, `sensor_4`, `sensor_7`, `sensor_8`, `sensor_9`, `sensor_11`, `sensor_12`, `sensor_13`, `sensor_14`, `sensor_15`, `sensor_17`, `sensor_20`, `sensor_21`).
- **`compute_sensor_summary()`**: Calculates baseline operating mean over the initial operating window ($k=10$ cycles), current observed amplitude, absolute delta ($\Delta = X_t - \mu_{\text{base}}$), percentage drift ($\Delta\%$), ordinary least-squares linear drift slope ($\beta$), and trajectory trend classification (Increasing, Decreasing, Stable).
- **`compute_correlation_matrix()`**: Computes the pairwise Pearson linear correlation matrix across informative channels, defensively filtering zero-variance sensors to prevent divide-by-zero or NaN entries.
- **`compute_rolling_statistics()`**: Causal trailing window calculation producing rolling mean $\mu_{t,w}$ and $\pm 2\sigma$ volatility bounds with `min_periods=1`, guaranteeing strict temporal validity without future window contamination.
- **`compute_first_difference()`**: Step-to-step 1st difference ($\Delta X_t = X_t - X_{t-1}$) and 5-cycle rolling smoothed velocity trend.
- **`compute_phase_space_data()`**: Formats 2D state-space coordinate arrays for paired cross-sensor dynamic trajectory exploration.
- **`get_engine_comparison_summary()`**: Computes multi-engine terminal predictions, extracting point RUL, 90% and 95% conformal intervals, interval width, and health category classifications.
- **`get_multi_engine_trajectories()` & `add_normalized_lifecycle_column()`**: Caches multi-engine trajectory histories and appends normalized lifecycle elapsed percentages ($\tau / T_{\max} \times 100\%$).

### B. High-Fidelity Plotting Functions (`src/vanguard/app/charts.py`)
Seven specialized dark-industrial Matplotlib plotting functions were added, styled with VANGUARD's `#0e1726` slate background, grid lines, and high-contrast aerospace palettes:
1. `create_correlation_heatmap_figure()`: Diverging `coolwarm` heatmap with numeric annotations and colorbar.
2. `create_rolling_sensor_figure()`: Semi-transparent raw telemetry scatter, cyan rolling mean, blue $\pm 2\sigma$ volatility envelope, and rose current-cycle callout marker.
3. `create_rate_of_change_figure()`: Step-to-step discrete difference bar chart with amber smoothed velocity trend line.
4. `create_phase_space_figure()`: 2D state-space phase trajectory with `viridis` cycle progression colormap, start-point indicator, and current-cycle highlight.
5. `create_sensor_distribution_figure()`: Dual-histogram empirical density comparison contrasting early-life baseline (first 25% of cycles) against late-life degradation (final 25% of cycles).
6. `create_multi_engine_rul_figure()`: Superimposed multi-engine RUL degradation curves with shaded 95% conformal uncertainty envelopes and active cycle markers.
7. `create_multi_engine_sensor_figure()`: Cross-engine common sensor channel overlay comparing degradation trajectories across benchmarked units.

---

## 4. Page 4 — Deep Sensor Analytics & Forensics

Page 4 (`src/vanguard/app/pages/page_4_sensor_analytics.py`) provides an exhaustive degradation forensics workspace:

- **Strict Causal Horizon Banner:** Prominently alerts the operator that all statistical metrics, rolling averages, correlation matrices, and distribution profiles are strictly computed using historical telemetry up to the selected cycle $t$ ($\le t$).
- **Telemetry Channel Explorer:** Interactive multiselect and primary channel selector. 4 primary KPI cards display Current Observed Value, Baseline Operating Mean, Net Drift ($\Delta$ and $\Delta\%$), and Linear Drift Rate ($\Delta/\text{cycle}$).
- **Multi-Channel Degradation Trend Figure:** Superimposes selected sensor channels with normalized or native scaling.
- **Four Forensic Diagnostic Tabs:**
  - *Tab 1: Rolling Volatility & Velocity:* Renders the causal trailing rolling mean with $\pm 2\sigma$ volatility envelope and step-to-step discrete 1st difference rate-of-change with smoothed degradation velocity.
  - *Tab 2: Cross-Sensor Correlation Matrix:* Renders the complete Pearson correlation heatmap alongside a ranked tabular breakdown of the top 6 most coupled sensor pairs (e.g. $T_{24}$ vs $T_{30}$, $r = 0.981$).
  - *Tab 3: State-Space Phase Trajectory:* Renders a 2D dynamic phase portrait (defaulting to LPC Outlet Temperature $T_{24}$ vs HPC Outlet Pressure $P_{30}$) colored along cycle progression to reveal attractor drift as the engine approaches terminal failure.
  - *Tab 4: Distributional Drift Profiles:* Compares empirical probability density histograms of the first 25% of operating cycles against the final 25% of cycles, quantifying statistical distribution shifts.
- **Fleet Sensor Degradation Forensics Summary Table:** Comprehensive scorecard across all 14 variable sensors summarizing baseline, current, net delta, drift slope, and trend classification.
- **Epistemic Safeguards & Disclaimers:** Explicitly states that empirical correlations do not establish physical causation and that sensor channels reflect system-level thermodynamic measurements rather than isolated component faults.

---

## 5. Page 5 — Multi-Engine Fleet Comparison

Page 5 (`src/vanguard/app/pages/page_5_engine_comparison.py`) establishes a comparative fleet intelligence dashboard:

- **Multi-Engine Selector (2 to 4 Units):** Supports simultaneous benchmarking across fleet units with quick-select guidance for curated cohorts:
  - *Benchmark Cohort:* Units 31, 35, 100
  - *Extended Fleet Sample:* Units 31, 35, 81, 100
  - *Early vs Severe Degradation:* Units 31, 81
- **Comparative Terminal Health Cards:** Side-by-side cards displaying for each engine: unit identifier, total cycles observed, predicted RUL, health category badge (Critical, Warning, Monitor, Healthy), 95% conformal interval bounds, and interval span.
- **Superimposed Trajectory Overlays (Dual-Mode Alignment):**
  - *Absolute Operating Cycles:* Direct comparison along raw operating cycles ($t$).
  - *Normalized Lifecycle Elapsed (% of $T_{\max}$):* Retrospective alignment scaling lifespans from $1\%$ to $100\%$ ($t / T_{\max} \times 100\%$). Includes a prominent warning banner clarifying that normalized lifecycle comparison is strictly a retrospective descriptive tool for research analysis, since $T_{\max}$ is unknown in online operational deployment.
- **Cross-Engine Common Sensor Channel Comparison:** Superimposes raw telemetry for any selected sensor across all benchmarked engines, accompanied by a quantitative drift metrics table (baseline mean, terminal value, delta abs, delta %, drift rate).
- **Fleet Comparative Diagnostic Scorecard Table:** Exhaustive tabular summary containing Engine ID, Cycles Observed, Point RUL, 90% CI, 95% CI, Interval Width, Health Category, and Critical/Monitor flags.
- **Fleet Benchmarking Safeguards:** Highlights differences in baseline sensor calibration, operating severity, and maintenance thresholds across individual engines.

---

## 6. Verification and Causal Isolation Testing

### A. Stage 4 Unit & Anti-Leakage Tests
Ten dedicated Stage 4 tests were authored in `tests/test_dashboard_upgrade.py`:
1. `test_informative_sensors_filtering`: Confirms constant channels (`sensor_1`, `sensor_5`, etc.) are filtered out and informative channels are accurately detected.
2. `test_compute_sensor_summary`: Validates baseline mean, current value, absolute delta, percentage delta, linear drift slope, and trend direction.
3. `test_compute_correlation_matrix`: Validates matrix symmetry, diagonal of 1.0, value bounds in $[-1, 1]$, and zero NaNs.
4. `test_compute_rolling_statistics_and_first_difference`: Validates causal rolling window statistics, $\pm 2\sigma$ volatility bounds, and 1st difference velocity.
5. `test_compute_phase_space_data`: Confirms coordinate arrays ($x, y, \text{cycles}$) have matching lengths.
6. `test_sensor_analytics_causal_isolation`: **RIGOROUS ANTI-LEAKAGE CHECK** — confirms that deliberately corrupting telemetry at cycles $t' > t$ produces bit-for-bit identical sensor summaries, correlation matrices, and rolling statistics at cycle $t$.
7. `test_get_engine_comparison_summary`: Validates multi-engine scorecard structure, predicted RUL, 95% conformal interval coverage, and health category assignment.
8. `test_engine_comparison_invalid_engine_handling`: Confirms graceful handling when nonexistent engine IDs are passed.
9. `test_add_normalized_lifecycle_column`: Confirms normalized lifecycle percentages strictly span $[1.0, 100.0]\%$.
10. `test_charts_page4_and_page5_callable`: Confirms that all 7 new Matplotlib chart functions generate valid `matplotlib.figure.Figure` instances without runtime errors.

### B. Full Test Suite Execution Results
- `tests/test_dashboard_upgrade.py`: **38 passed** (100%)
- Complete repository regression suite (`tests/test_dashboard_upgrade.py`, `tests/test_dashboard_inference.py`, `tests/test_feature_engineering.py`, `tests/test_loader.py`, `tests/test_phase7_evaluation.py`):
  - **Total Collected:** 80 tests
  - **Passed:** 80 passed
  - **Failed:** 0 failed
  - **Execution Time:** 9.41 seconds

---

## 7. Cryptographic Hash Audit of Protected Research Assets

As required by project governance, SHA-256 hashes of the six protected research assets plus the separately frozen Phase 8.0 specification were verified:

| File Path | Expected SHA-256 Hash | Status |
|---|---|---|
| `models/phase7/final_xgboost_pipeline.joblib` | `9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce` | **PASS (Match)** |
| `models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib` | `d9ed1aa5e07209da642cf1e626dc11a30cf51411f9c0d1dfc4c562b5b98b7709` | **PASS (Match)** |
| `results/phase8/phase8_5_sealed_test_predictions.csv` | `f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb` | **PASS (Match)** |
| `data/raw/CMAPSS/train_FD001.txt` | `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8` | **PASS (Match)** |
| `data/raw/CMAPSS/test_FD001.txt` | `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851` | **PASS (Match)** |
| `data/raw/CMAPSS/RUL_FD001.txt` | `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca` | **PASS (Match)** |
| `reports/phase8/phase8_0_acceptance_criteria.md` | `f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c` | **PASS (Match)** |

**Result:** Zero modifications detected across all 7 frozen research assets.

---

## 8. Visual Evidence & Screenshot Inventory

The browser verification subagent (`5c1ebaeb-cb86-4702-a4e7-3ea733593e90`) completed visual inspection on live Streamlit runtime (`http://localhost:8501/`) and captured 12 genuine, high-resolution screenshots, stored in `reports/figures/screenshots/`:

| Screenshot Filename | View Description | Captured Details |
|---|---|---|
| `stage4_01_page4_overview.png` | Page 4 Top Overview | Causal isolation banner, active telemetry metadata, 4 primary KPI cards (`SENSOR_2: 642.54 °R`, Baseline `642.18 °R`, Delta `+0.36 °R`, Slope `+3.253e-03/cycle`). |
| `stage4_02_sensor_explorer.png` | Telemetry Channel Explorer | Multi-channel trend figure (`sensor_2`, `sensor_4`, `sensor_11`, `sensor_12`) and multiselect channel picker. |
| `stage4_03_rolling_volatility.png` | Forensic Tab 1: Volatility & Velocity | Causal trailing rolling mean with $\pm 2\sigma$ envelope, current cycle callout marker ($t=126$), discrete 1st difference bars, and smoothed degradation velocity trend. |
| `stage4_04_correlation_heatmap.png` | Forensic Tab 2: Correlation Matrix | Pairwise Pearson correlation heatmap and ranked top-correlated sensor pairs table ($T_{24}$ vs $T_{30}$, $r=0.981$). |
| `stage4_05_phase_space.png` | Forensic Tab 3: Phase Trajectory | 2D state-space trajectory ($T_{24}$ vs $P_{30}$) colored by cycle progression (`viridis`), start cycle marker, and current cycle callout. |
| `stage4_06_distributional_drift.png` | Forensic Tab 4: Distributional Drift | Empirical density comparison contrasting early-life baseline (first 25% cycles) vs. late-life degradation (final 25% cycles). |
| `stage4_07_page5_overview.png` | Page 5 Top Overview | Multi-engine selector (Units 31, 35, 100, 81), cohort definition, and quick-select buttons. |
| `stage4_08_comparative_rul_cards.png` | Comparative RUL & Health Cards | 4-column cards with terminal RUL, 95% conformal bounds, and health category badges (Critical, Warning, Monitor). |
| `stage4_09_trajectory_overlay_absolute.png` | Trajectory Overlay: Absolute Cycles | Superimposed RUL trajectories aligned along raw operating cycles ($t$). |
| `stage4_10_trajectory_overlay_normalized.png` | Trajectory Overlay: Normalized Lifecycle | Superimposed RUL trajectories aligned by normalized lifecycle elapsed ($% \text{ of } T_{\max}$), with prominent retrospective disclaimer box. |
| `stage4_11_common_sensor_comparison.png` | Cross-Engine Sensor Comparison | Superimposed telemetry for $T_{24}$ across benchmarked engines and quantitative cross-engine drift metrics table. |
| `stage4_12_fleet_scorecard.png` | Fleet Diagnostic Scorecard | Full fleet comparison table (Units 31, 35, 100, 81) with Point RUL, 90% CI, 95% CI, Interval Width, and Fleet Benchmarking Safeguards banner. |

---

## 9. Mandatory Stop Declaration

In strict compliance with Project Owner instructions:
- **Stage 4 is 100% complete and fully verified.**
- **Stage 5 (PDF Diagnostic Report Generation & Export) has NOT been started.**
- Execution is formally halted pending Project Owner review and explicit Stage 5 authorization.
