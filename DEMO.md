# VANGUARD — Technical & Internship Demonstration Guide

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001 Simulated Turbofan Benchmark  
**Application Architecture:** Six-Page Streamlit Aerospace Command Centre + ReportLab A4 PDF Dossier  

---

## 1. System Architecture Overview

```text
NASA C-MAPSS FD001 Telemetry (Built-in 100 Test Units / Custom CSV Upload)
   │
   ▼
Causal Data Slicing (time_in_cycles <= selected_cycle)
   │
   ▼
150 F2 Causal Temporal Features (3 Op Settings + 21 Raw + 63 Rolling Means + 63 Slopes)
   │
   ▼
Frozen Phase 7 XGBoost Champion  ──►  Continuous Predicted RUL (>= 0) & Health Category
   │
   ▼
Frozen Phase 8.2 Conformal Calibrator  ──►  90% & 95% Locally-Adaptive Intervals
   │
   ▼
Six-Page Command Centre (`router.py` + `state.py`)
   1. Fleet Overview       | 2. 3D Visualizer      | 3. Trajectory & Replay
   4. Sensor Analytics     | 5. Fleet Comparison   | 6. Reports & Governance (PDF)
```

---

## 2. Quickstart Installation & Launch (Windows PowerShell)

```powershell
# 1. Activate project virtual environment (or create fresh .venv)
.\.venv\Scripts\Activate.ps1

# 2. Ensure core & application dependencies (including reportlab) are installed
python -m pip install -r requirements.txt
python -m pip install -r requirements-app.txt

# 3. Launch the Streamlit application
streamlit run app.py
```

Open **`http://localhost:8501`** in any modern web browser.  
*(Optional: Toggle **`Presentation Mode`** in the left sidebar to declutter chrome for executive briefings.)*

---

## 3. Nine-Step Demonstration Walkthrough

Follow this structured sequence during an internship interview or technical review:

### Step 1 — Launch the Application
1. Run `streamlit run app.py` and open `http://localhost:8501`.
2. Note the dark industrial **AEROSPACE COMMAND CENTRE** sidebar with six navigation modules and built-in **NASA C-MAPSS FD001** telemetry (`100` engines, `13,096` operating cycles).
3. Optionally demonstrate **Upload Custom Telemetry (CSV)** error handling or valid CSV ingestion.

### Step 2 — Select an Engine
1. Remain on **Page 1 (`🌐 Fleet Overview`)**.
2. Point out the fleet-wide KPI ribbon (`100 engines`, `13,096 cycles`, `max 303 cycles`, `median 133 cycles`).
3. Under **Curated Fleet Scenarios**, select **`Unit 100 — Early-Life Healthy Operation`** (nominal baseline), then contrast with **`Unit 31 — Critical Terminal Imminent (Late Life)`**.

### Step 3 — Explore RUL & Conformal Uncertainty Estimates
1. On Page 1, review the **Active Engine Command Snapshot** card:
   - Point Predicted RUL (clipped $\ge 0$), illustrative Health Category (`Nominal`, `Caution`, `Warning`, `Critical`), and both `90%` and `95%` conformal interval cards.
2. Adjust the **Operating Cycle** slider and toggle **Conformal Confidence Level (`95%` vs `90%`)** to show predictions, intervals, and the causal sensor summary table updating in real time.
3. Explain why conformal intervals are wide in early life (high uncertainty before wear manifests) and tighten near terminal failure.

### Step 4 — Inspect the 3D Turbofan Visualization
1. Navigate to **Page 2 (`✈️ 3D Visualizer`)**.
2. Demonstrate mouse **orbit** (left-drag), **pan** (right-drag), and **zoom** (scroll), plus toolbar controls:
   - Casing cutaway modes (`90°`, `180°`, `Full`, `Off`).
   - Component spotlighting (`Fan`, `LPC`, `HPC`, `Combustor`, `HPT`, `LPT`, `Exhaust`).
   - Pause/Play rotor animation, Airflow toggle, and **Reset View** (plus `Reduced Motion` accessibility support).
3. Explicitly state the scientific safeguard: *this is an illustrative engineering visualization for spatial orientation, not a validated physical digital twin or CAD thermal map.*

### Step 5 — Replay Historical Degradation
1. Navigate to **Page 3 (`⏱️ Trajectory & Replay`)** with **Unit 31** active.
2. Use the transport controls (**`First`**, **`Step -1`**, **`Play Replay`**, **`Step +1`**, **`Last`**, and playback speeds `0.5x`–`5x`) or scrub the cycle slider to `Cycle 125` and `Cycle 196`.
3. Highlight:
   - Lifecycle degradation milestones (`Nominal -> Caution -> Warning -> Critical`).
   - Visual distinction between the solid cyan **Causal History ($\le t$)** and the dashed gray **Future Model Predictions (Retrospective Context)** ($> t$, not ground truth).
   - **Strict causal isolation**: observations after cycle $t$ never enter the 150-feature vector at cycle $t$.

### Step 6 — Explore Deep Sensor Analytics
1. Navigate to **Page 4 (`🔬 Sensor Analytics`)**.
2. Select multiple variable channels (e.g., `sensor_2` [T24], `sensor_4` [T50], `sensor_11` [Ps30], `sensor_12` [phi]) and inspect baseline drift KPIs.
3. Walk through the four forensic tabs (all restricted to `cycles <= t`):
   - **Rolling Volatility & Velocity:** trailing 15-cycle rolling mean $\pm 2\sigma$ bounds and discrete 1st-difference velocity.
   - **Cross-Sensor Correlation Matrix:** Pearson correlation heatmap & top coupled pairs table.
   - **State-Space Phase Trajectory:** 2D dynamic trajectory (`T24` vs `P30`) colored along cycle progression.
   - **Distributional Drift Profiles:** early-life (`first 25%`) vs. late-life (`final 25% up to t`) empirical histograms.
4. Emphasize that statistical correlation does not establish physical causation or isolated mechanical failure diagnosis.

### Step 7 — Compare Multiple Engines
1. Navigate to **Page 5 (`⚖️ Fleet Comparison`)**.
2. Select units **`31, 35, 81, 100`** to compare terminal RUL cards, 95% conformal bounds, and health categories side by side.
3. Toggle **Trajectory Alignment Coordinate** between:
   - **Absolute Operating Cycles (`time_in_cycles`)**, and
   - **Normalized Lifecycle Elapsed (`% of T_max`)**, pointing out the explicit disclaimer that normalized lifecycle comparison is strictly a retrospective descriptive research tool ($T_{\max}$ is unknown online).
4. Inspect the common sensor channel overlay and the **Fleet Comparative Diagnostic Scorecard** table.

### Step 8 — Generate and Download a Diagnostic PDF
1. Navigate to **Page 6 (`📋 Reports & Governance`)** for **Engine 31** at **Cycle 125** (or current selection).
2. Review the Pre-Export Summary and the 5-Page A4 Layout preview table.
3. Click **`📥 Generate Diagnostic PDF`**, wait for the green readiness confirmation (`~880 KB`), and click **`⬇️ Download Diagnostic PDF`**.
4. Open the downloaded `vanguard_engine_31_cycle_125_diagnostic_dossier.pdf` and walk through all 5 pages:
   - Page 1: Executive Diagnostic Summary & prototype disclaimer.
   - Page 2: Causal Engine Telemetry table & trend curves.
   - Page 3: RUL Trajectory, 90%/95% conformal gauge & checkpoints.
   - Page 4: Rolling volatility, correlation heatmap & coupled pairs.
   - Page 5: Model provenance, 150-feature schema & airworthiness notice.
5. Change the cycle or engine in the sidebar to demonstrate automatic stale-PDF invalidation and regeneration safety.

### Step 9 — Explain Research Provenance & Governance Boundaries
1. Stay on the lower half of **Page 6 (`Research Governance, Artifact Provenance & Protocol Status`)**.
2. Summarize:
   - **Frozen Artifacts:** Phase 7 XGBoost champion + Phase 8.2 conformal calibrator (calibrated on 20 held-out Phase 2 validation engines / 4,070 cycles; zero test label leakage or retraining).
   - **Phase 8.5 Status:** `CLOSED_WITH_QUALIFICATIONS` (Track A execution integrity certified; Track B monotonicity criteria failed while terminal precision `CRIT-8.5.2` passed).
   - **Phase 8.6 & Phase 9:** Phase 8.6 experimental execution remains **unauthorized (embargo active)**; Phase 9 has **not started**.
   - **Non-Airworthiness Boundary:** VANGUARD is a research and educational prototype evaluated on simulated FD001 data, not a certified operational maintenance system.

---

## 4. Verification Commands

Run the full automated verification suite prior to any demonstration:

```powershell
# Complete repository test suite (loaders, features, models, UQ, and all 6 dashboard stages)
python -m pytest -v

# Dashboard upgrade & causal isolation tests
python -m pytest tests/test_dashboard_upgrade.py -v
```
