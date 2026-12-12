# VANGUARD Dashboard Upgrade — Stage 0: Pre-Implementation Architectural Audit

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001 Turbofan Engine Degradation Simulation  
**Document ID:** AUDIT-DASH-UPGRADE-S0-v1  
**Audit Date:** 2026-11-28  
**Author:** Lead Software Architect and Research Governance Lead  
**Operating Mode:** STRICTLY READ-ONLY AUDIT (Zero code modifications, zero package installations)  
**Git Rollback Checkpoint:** `2bc6c2b checkpoint: VANGUARD MVP before dashboard upgrade` (Clean working tree)  
**Embargo Status:** Phase 8.6 research execution embargo remains **STRICTLY ACTIVE**

---

## 1. Executive Summary & Audit Scope

The existing VANGUARD Minimum Viable Product (MVP) has been successfully verified, cryptographically audited, and committed to Git as a verified baseline checkpoint (`2bc6c2b`). To transition the system into a premier, industrial-grade **Aerospace Fleet Command Centre**, an architectural upgrade is planned comprising:
1. **Interactive 3D Turbofan Digital Twin:** High-fidelity, real-time WebGL component cutaway with thermal heatmaps driven by live telemetry.
2. **Six-Page Command Centre Navigation:** Mission-focused aerospace workflow spanning Fleet Overview, 3D Digital Twin, Trajectory & Replay, Deep Sensor Analytics, Engine Comparison, and Diagnostic Reporting.
3. **Causal Historical Engine Replay:** Cycle-by-cycle operational playback (Play/Pause/Step/Speed) with synchronized telemetry and uncertainty bands.
4. **Advanced Sensor & Fleet Analytics:** Cross-sensor correlation phase plots, rate-of-change degradation velocity, and fleet risk matrices.
5. **Multi-Engine Fleet Comparison:** Side-by-side degradation overlays and normalized lifetime degradation profiling across 2–4 engines.
6. **Diagnostic PDF Report Generation:** Production of standalone engineering inspection and dispatch advisory reports.
7. **Executive Presentation Mode:** High-impact, decluttered presentation view for stakeholder briefings and internship demonstrations.

This audit establishes the technical feasibility, architectural blueprint, component interfaces, state management schema, dependency footprint, and risk mitigation strategies required prior to implementation.

---

## 2. Current Architecture & Baseline Inventory

### 2.1 File System & Module Layout
The current application codebase is organized under `src/vanguard/app/` with a root launcher:

```text
├── app.py                             # Root launcher (18 lines, adds src/ to sys.path, calls dashboard.main())
├── requirements.txt                   # Core scientific stack (numpy, pandas, scikit-learn, xgboost, shap, pytest)
├── requirements-app.txt               # App-specific dependencies (streamlit, altair, pyarrow, watchdog)
├── src/vanguard/app/
│   ├── __init__.py                    # Module export markers (7 lines)
│   ├── dashboard.py                   # Single-page UI orchestrator & tab controller (350 lines)
│   ├── inference.py                   # Causal model adapter & conformal interval calculator (235 lines)
│   ├── data_service.py                # Telemetry loading, fleet summaries, and CSV validation (137 lines)
│   ├── charts.py                      # Dark industrial Matplotlib figure generators (180 lines)
│   └── components.py                  # HTML/CSS metric cards, hero banners, and notices (151 lines)
└── tests/
    └── test_dashboard_inference.py    # 18 automated unit and software consistency tests (298 lines)
```

### 2.2 Existing Navigation & State Management
- **Navigation Structure:** The current app is a single monolithic script running under `dashboard.py:main()`. It renders five tabs (`st.tabs`):
  1. *🎯 Engine Diagnostics* (RUL Hero card, operational metrics, trajectory plot).
  2. *📐 Conformal Uncertainty* (Horizontal coverage gauge, table, explanation card).
  3. *📈 Sensor Intelligence* (Latest telemetry table, multi-sensor trend lines).
  4. *🌐 Fleet Overview* (Fleet summary metrics, raw telemetry preview).
  5. *ℹ️ Model & Governance* (Model parameters, epistemic limitation disclosure).
- **State Management:** Currently stateless with respect to `st.session_state`. Navigation and selections rely on standard Streamlit widget keys:
  - Telemetry source radio: `data_source`
  - Engine selectbox: `engine_id`
  - Cycle slider: `selected_cycle`
  - Confidence radio: `conf_level` (0.90 or 0.95)
  - Sensor multiselect: `selected_sensors`
- **Caching Mechanisms:**
  - `@st.cache_resource` on `get_cached_models()`: Caches `(champion_model, conformal_calibrator)`.
  - `@st.cache_data` on `get_cached_telemetry()`: Caches the full 13,096-row FD001 test dataset.
  - `@st.cache_data` on `get_cached_trajectory_predictions(engine_id: int)`: Caches trajectory predictions for built-in engines.

### 2.3 Model & Conformal Inference Pipeline
- **Champion Pipeline:** `models/phase7/final_xgboost_pipeline.joblib` (SHA-256: `9a440c6c...`).
  - Architecture: `SimpleImputer(strategy='median', keep_empty_features=True)` $\to$ `XGBRegressor(max_depth=6, n_estimators=515, ...)`.
  - Input Schema: Exactly **150 continuous features** (`imputer.feature_names_in_`).
- **Conformal Calibrator:** `models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib` (SHA-256: `d9ed1aa5...`).
  - Architecture: Heteroscedastic spread model $\sigma(\hat{y}) = \max(5.0, 0.19107 \cdot \hat{y} + 1.2648)$ calibrated on 4,070 held-out validation cycles.
  - Outputs: 90% and 95% marginal coverage bounds with physical non-negative lower clipping.
- **Inference Latency:** $\approx 12$ ms per single cycle evaluation; $\approx 95$ ms for full 196-cycle engine trajectory.

### 2.4 Installed Environment & Dependencies
An audit of the active `.venv` environment (Python 3.11.9 on Windows) reveals:
- **Installed & Operational:**
  - `streamlit`: 1.67.0 (supports modern `st.navigation`, `st.Page`, `st.components.v1.html`)
  - `altair`: 6.3.0 (Vega-Lite interactive charts, zero server rerun on tooltip/pan/zoom)
  - `matplotlib`: 3.11.2 (Agg backend used in `charts.py`)
  - `seaborn`: 0.13.2
  - `pydeck`: 0.9.3 (Geospatial 3D; not recommended for internal CAD mechanical cutaway)
  - `jinja2`: 3.1.6 (Available for HTML template compilation)
  - `scikit-learn`: 1.9.1, `xgboost`: 3.2.0, `shap`: 0.51.0, `joblib`: 1.6.0
  - `pandas`: 3.1.0, `numpy`: 2.4.6, `scipy`: 1.17.1, `pytest`: 9.2.0
- **Not Installed (Key Upgrade Gaps):**
  - `plotly`: NOT INSTALLED
  - `reportlab` / `fpdf2` / `weasyprint`: NOT INSTALLED (PDF compilation libraries)
  - `pythreejs` / `threejs`: NOT INSTALLED (Python wrapper packages)

---

## 3. Proposed Architecture: Aerospace Command Centre (Six Pages)

To elevate VANGUARD into an enterprise aerospace command centre, the monolithic tab layout will be reorganized into a structured, modular multi-page system with persistent cross-page state.

```mermaid
flowchart TD
    Launcher["app.py (Launcher)"] --> Router["Navigation & State Router\n(src/vanguard/app/router.py)"]
    
    subgraph Navigation ["Aerospace Command Centre (6 Modules)"]
        Router --> P1["1. Fleet Command Center\n(Executive Fleet Overview & Risk Matrix)"]
        Router --> P2["2. 3D Digital Twin & Live Telemetry\n(Interactive WebGL Turbofan & Sensor Readouts)"]
        Router --> P3["3. Trajectory & Replay Engine\n(Causal Historical Replay & Life-Stage Drift)"]
        Router --> P4["4. Deep Sensor Analytics\n(Correlation Phase Plots & Degradation Velocity)"]
        Router --> P5["5. Multi-Engine Fleet Comparison\n(Side-by-Side Superimposed Trajectories)"]
        Router --> P6["6. Diagnostic Report & Governance\n(One-Click PDF Export & Epistemic Registry)"]
    end

    subgraph CoreServices ["Shared Service & Inference Layer"]
        P1 & P2 & P3 & P4 & P5 & P6 --> State["Session State Manager\n(vanguard.app.state)"]
        P1 & P2 & P3 & P4 & P5 & P6 --> Inf["Inference Adapter\n(vanguard.app.inference)"]
        P1 & P2 & P3 & P4 & P5 & P6 --> Data["Data Service\n(vanguard.app.data_service)"]
        P1 & P2 & P3 & P4 & P5 & P6 --> Charts["Charting Engine\n(Altair + Matplotlib)"]
        P2 --> ThreeJS["3D Turbofan WebGL Engine\n(vanguard.app.threejs_viewer)"]
        P6 --> PDFGen["PDF Report Generator\n(vanguard.app.pdf_service)"]
    end

    subgraph FrozenAssets ["Frozen Research Benchmarks (READ-ONLY)"]
        Inf --> M1["models/phase7/final_xgboost_pipeline.joblib"]
        Inf --> M2["models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib"]
        Data --> D1["data/raw/CMAPSS/test_FD001.txt"]
    end
```

### 3.1 Page Breakdown & User Experience

#### Page 1 — 🌐 Fleet Command Center (Executive Fleet Overview)
- **Primary Function:** High-level operational readiness and asset risk monitoring.
- **Components:**
  - Executive KPI Ribbon: Total Active Fleet ($N=100$), At-Risk Assets ($\text{RUL} \le 15$), Maintenance Advisory Count ($15 < \text{RUL} \le 45$), Average Fleet Health.
  - Interactive Fleet Risk Matrix (Altair): 2D bubble scatter plot mapping Operating Cycle vs Predicted RUL, sized by Uncertainty Bandwidth and colored by RAG Health Status.
  - Priority Attention Queue: Sortable, interactive table of engines ordered by ascending RUL with direct "Inspect Engine" quick-switch buttons.

#### Page 2 — 🚀 3D Digital Twin & Live Telemetry (The Flagship View)
- **Primary Function:** Spatial physical mapping of degradation signatures onto turbofan components.
- **Components:**
  - Full-featured 3D WebGL Turbofan Model with OrbitControls (Rotate, Pan, Zoom).
  - Component Cutaway Toggle (Exterior Casing vs 90° Cutaway vs 180° Half-Casing).
  - Dynamic Heatmap Shading: Colors High-Pressure Turbine (HPT), Combustor, Compressors, and Exhaust based on current sensor temperatures (`sensor_2`, `sensor_4`) and pressures (`sensor_11`).
  - Animated Fan & Spool Rotation: Rotational angular velocity dynamically scaled by operational regime.
  - Telemetry Teleprompter: Live telemetry sensor dials and digital gauges flanking the 3D viewport.

#### Page 3 — ⏱️ Trajectory Analysis & Causal Replay Engine
- **Primary Function:** Interactive temporal degradation exploration with simulated historical replay.
- **Components:**
  - Trajectory Chart: Full-lifecycle RUL prediction path with 90% and 95% conformal uncertainty envelopes.
  - Causal Replay Controller:
    - Transport Controls: `[⏮️ First]` `[◀️ Step -1]` `[▶️ Play / ⏸️ Pause]` `[▶️ Step +1]` `[⏭️ Terminal]`.
    - Speed Selector: `0.5x`, `1.0x`, `2.0x`, `5.0x` playback speeds.
    - Cycle Scrubber Slider with real-time reactive updating.
  - Life-Stage Milestone Tracker: Timeline bar highlighting exact cycles where the engine crossed from *Nominal* $\to$ *Caution* $\to$ *Warning* $\to$ *Critical*.

#### Page 4 — 🔬 Deep Sensor Analytics & Degradation Forensics
- **Primary Function:** Diagnostic root-cause analysis across the 21 physical sensor channels.
- **Components:**
  - Multi-Sensor Time-Series Grid: Grouped by engine subsystem (Temperatures, Pressures, Speeds, Coolant Bleeds).
  - Cross-Sensor Phase-Space Plots: 2D trajectory phase portraits (e.g., $T_{48}$ LPT outlet temp vs $P_{30}$ HPC outlet pressure) showing divergence from nominal operating loops.
  - Degradation Velocity Indicator: 1st-derivative rolling drift rate ($\Delta s / \Delta t$) identifying accelerating failure regimes.
  - Baseline Deviation Analysis: Percent deviation from healthy fleet baseline ($t \le 10$).

#### Page 5 — ⚖️ Multi-Engine Fleet Comparison
- **Primary Function:** Comparative degradation benchmarking across multiple engines.
- **Components:**
  - Multi-Engine Selector: Select 2 to 4 engine units (e.g., compare Unit 31, 35, and 100).
  - Dual-Axis Overlay Plot: Superimpose RUL degradation trajectories aligned either by **Absolute Operating Cycles** or **Normalized Lifetime Percentage** ($t / T_{\max}$).
  - Multi-Engine Sensor Comparison: Superimposed degradation curves across shared sensor channels.
  - Comparative Health Scorecard: Tabular comparison of current cycle, predicted RUL, uncertainty margin, and wear rate.

#### Page 6 — 📋 Diagnostic Report Generator & Research Governance
- **Primary Function:** Formal technical documentation, PDF generation, and research compliance.
- **Components:**
  - PDF Report Generator: One-click generation of a multi-page, publication-quality PDF engineering report for the selected engine and cycle.
  - Report Contents: Executive metadata, RAG status badge, RUL estimate, conformal bounds, telemetry snapshot table, embedded trajectory chart, and timestamped audit seal.
  - Full Technical Specifications Table: Model hyperparameters, 150 F2 feature list, conformal calibration provenance.
  - Formal Epistemic Disclaimers: Prominent research governance and operational airworthiness limitations notice.
  - Presentation Mode Switch: Full-screen decluttered display toggle for technical demos.

---

## 4. 3D Turbofan Integration Strategy

### 4.1 Technology Evaluation: Three.js vs Alternatives
Three approaches for 3D visualization in Streamlit were evaluated:

| Criterion | Native Three.js in `st.components.v1.html` | `pydeck` (Installed) | Python Three.js Wrapper (`pythreejs`) | External Web App Iframe |
|---|:---:|:---:|:---:|:---:|
| **Suitability for CAD Turbofan** | **EXCELLENT** (PBR materials, custom geometry) | **POOR** (Designed for geospatial GIS maps) | **MODERATE** (Jupyter widget bridge, fragile in Streamlit) | **MODERATE** (Requires external web server) |
| **New Package Dependencies** | **ZERO** (Pure JS/HTML/WebGL) | **ZERO** (Already installed) | **HIGH** (`pythreejs`, `ipywidgets`, node) | **HIGH** (Node.js or separate backend) |
| **Offline / Airgapped Reliability** | **100% RELIABLE** (Bundled JS or base64) | **RELIABLE** | **FRAGILE** (Widget comms fail headless) | **POOR** (Network dependencies) |
| **Dynamic Telemetry Color Binding** | **NATIVE & FAST** (Direct WebGL uniforms) | **COMPLEX** | **SLOW** (Python $\leftrightarrow$ JS bridge latency) | **COMPLEX** (PostMessage API) |
| **Streamlit Rerun Impact** | **ZERO RERUN LAG** (Client-side 60 FPS loop) | Reruns on state change | Reruns on state change | Zero rerun lag |

**Architectural Decision:** Implement a **dedicated, self-contained Three.js WebGL component** rendered through `st.components.v1.html`. This requires **zero new Python package installations**, runs with client-side GPU hardware acceleration, and completely eliminates Streamlit server rerun latency for 3D camera controls and animations.

### 4.2 Procedural Digital Twin vs External CAD Files
Loading large external `.gltf` or `.glb` files over HTTP in Streamlit frequently causes:
- Path resolution and CORS errors across different operating systems.
- Texture loading race conditions and slow initial render times (>5–10 seconds).
- Inability to dynamically re-color individual component sub-meshes based on sensor telemetry.

**Recommended Approach: Procedural Three.js Turbofan Assembly**  
Construct the turbofan directly in Three.js using aerodynamic geometry primitives:
1. **Intake & Fan:** Front spinner cone, 24 wide-chord titanium fan blades (extruded aerodynamic profiles with pitch angle), and fan containment casing.
2. **Low-Pressure Compressor (LPC / Booster):** 3 disk stages with inter-stage stator vanes on the inner LP shaft.
3. **High-Pressure Compressor (HPC):** 9 bladed disk stages with decreasing radial diameter mounted on the outer HP shaft drum.
4. **Combustion Chamber:** Annular combustor liner with 16 circumferential fuel nozzle injectors.
5. **High-Pressure Turbine (HPT):** Single-stage high-temperature single-crystal turbine stage directly driving the HPC shaft.
6. **Low-Pressure Turbine (LPT):** 4-stage low-pressure turbine driving the main fan and booster.
7. **Exhaust & Core Cowl:** Center exhaust mixer cone, convergent propelling nozzle, and core bypass duct.
8. **Nacelle & Bypass Duct:** Outer aerodynamic nacelle with toggleable cutaway transparency (100% full, 90° cutaway, 180° half-engine view).

```
[Fan & Spinner] === [LPC Booster] === [HPC Drum] === [Combustor] === [HPT] === [LPT Stages] === [Exhaust Nozzle]
      │                   │                 │              │           │            │                   │
  sensor_1            sensor_2          sensor_3       Fuel Flow   sensor_4     sensor_11          sensor_21
(Fan Inlet T)      (LPC Outlet T)    (HPC Outlet T)    (Wf/Ratio)  (HPT Cool)   (Static P)        (LPT Coolant)
```

### 4.3 Telemetry-Driven Dynamic State Binding
When the user scrubs cycles or plays historical replay, Python passes a compact JSON payload into the component:
```javascript
const engineState = {
    selectedCycle: 196,
    predictedRul: 12.9,
    healthStatus: "Critical", // "Nominal" | "Caution" | "Warning" | "Critical"
    healthColor: "#d9534f",
    spoolSpeedRatio: 0.95,    // controls blade rotation speed
    hptThermalRatio: 0.92,    // drives HPT material emission from slate -> orange-red
    combustorFlameRatio: 0.88,// drives flame glow intensity
    cutawayMode: "cutaway_90" // "full" | "cutaway_90" | "cutaway_180"
};
```
- **Thermal Heatmap Shader:** The HPT and combustor materials dynamically interpolate their emissive shader color:
  - Nominal ($\text{RUL} > 90$): Cool titanium gray (`#475569`, emission: `#000000`).
  - Caution ($45 < \text{RUL} \le 90$): Warm bronze hue (`#d97706`, low emission).
  - Warning ($15 < \text{RUL} \le 45$): Hot amber glow (`#f59e0b`, moderate emission).
  - Critical ($\text{RUL} \le 15$): Incandescent red-orange thermal glow (`#ef4444`, high emission with pulsing effect).
- **Spool Animation:** Fan blades and compressor stages rotate smoothly in the WebGL `requestAnimationFrame` render loop at 60 FPS, with rotation speed proportional to engine power setting (`setting_1`).

---

## 5. State Management & Performance Optimization Strategy

### 5.1 Centralized Session State Schema
To support seamless transitions across all six command-centre pages, `st.session_state` must be initialized on first load with a typed, centralized schema:

```python
DEFAULT_SESSION_STATE = {
    # Navigation
    "current_page": "fleet_overview",  # Active page identifier
    "presentation_mode": False,        # Clean full-screen presentation flag
    
    # Active Fleet & Engine Selection
    "telemetry_source": "builtin",     # "builtin" | "custom_csv"
    "custom_telemetry_df": None,       # Parsed custom DataFrame if uploaded
    "selected_engine_id": 1,           # Currently active engine unit (1-100)
    "selected_cycle": 31,              # Currently active operating cycle
    "confidence_level": 0.95,          # Conformal confidence level (0.90 | 0.95)
    
    # Comparison Engine Multi-Selection
    "compare_engine_ids": [31, 35, 100],# Engines selected for comparative analysis
    
    # Historical Replay Controller
    "replay_is_playing": False,        # Playback running flag
    "replay_speed": 1.0,               # Playback multiplier (0.5, 1.0, 2.0, 5.0)
    "replay_step_delay": 0.3,          # Delay between frames in seconds
    
    # Display & Visual Settings
    "selected_sensors": ["sensor_2", "sensor_4", "sensor_11", "sensor_12"],
    "threejs_cutaway_mode": "cutaway_90", # "full" | "cutaway_90" | "cutaway_180"
}
```

### 5.2 Preventing Streamlit Rerun Thrashing
A common pitfall in advanced Streamlit dashboards is execution lag caused by full script reruns on every widget interaction. The upgrade will implement four strict anti-thrashing patterns:

1. **Granular Caching Hierarchy:**
   - `@st.cache_resource`: Models and calibrator loaded strictly once per session.
   - `@st.cache_data`: Fleet telemetry loaded once. Trajectory predictions cached per engine ID.
   - `@st.cache_data`: Sensor correlation matrices and fleet summary statistics cached across all engines.
2. **Client-Side Visual Interactions (Altair & WebGL):**
   - Tooltips, panning, zooming, and crosshair highlighting are handled client-side via Altair and Three.js without pinging the Python server.
3. **Session-State Scrubber Callbacks:**
   - Slider updates mutate `st.session_state.selected_cycle` via `on_change` callbacks rather than re-evaluating widget default bindings.
4. **Conditional Page Execution:**
   - The main router executes *only* the Python logic corresponding to the active page (`if st.session_state.current_page == "..."`), preventing unused pages from executing calculations in the background.

---

## 6. Proposed File Structure & Implementation Inventory

### 6.1 Proposed Repository File Tree
The upgrade introduces clean modularization while keeping the root `app.py` launcher compact and backward-compatible:

```text
src/vanguard/app/
├── __init__.py                        # Existing module exports
├── app.py                             # Upgraded root launcher with router dispatch
├── config.py                          # Application-level UI constants, themes, and palettes
├── state.py                           # [NEW] Centralized session state initializer & accessors
├── router.py                          # [NEW] Aerospace command-centre navigation & page controller
├── data_service.py                    # Enhanced with multi-engine comparison & correlation helpers
├── inference.py                       # Existing frozen causal inference adapter (150 F2 features)
├── charts.py                          # Upgraded with Altair interactive specs & Matplotlib dark theme
├── components.py                      # Upgraded with aerospace command banner & KPI cards
├── threejs_viewer.py                  # [NEW] Procedural 3D WebGL turbofan HTML generator
├── replay_service.py                  # [NEW] Causal playback controller & timeline stepper
├── pdf_service.py                     # [NEW] Automated PDF diagnostic report compiler
├── static/
│   ├── css/
│   │   └── aerospace_theme.css        # [NEW] Dark aerospace command-centre styles
│   └── js/
│       ├── three.min.js               # [NEW] Bundled local Three.js r128 (offline fallback)
│       └── OrbitControls.js           # [NEW] Bundled Three.js camera controller
└── pages/                             # [NEW] Six dedicated page renderers
    ├── __init__.py
    ├── page_1_fleet_overview.py       # Fleet Command Center & Risk Matrix
    ├── page_2_digital_twin.py         # 3D Digital Twin & Live Telemetry
    ├── page_3_trajectory_replay.py    # Trajectory & Causal Replay Engine
    ├── page_4_sensor_analytics.py     # Deep Sensor Analytics & Forensics
    ├── page_5_engine_comparison.py    # Multi-Engine Fleet Comparison
    └── page_6_report_governance.py    # Diagnostic Report Generator & Governance
```

### 6.2 Files to Modify

| File Path | Nature of Modification | Preservation & Safety Constraints |
|---|---|---|
| `app.py` | Update launcher to initialize `state.py` and call `router.main()` | Maintain existing CLI launch command: `streamlit run app.py` |
| `src/vanguard/app/dashboard.py` | Refactor into modular router or preserve as fallback entry point | Ensure zero breaking changes for existing test imports |
| `src/vanguard/app/components.py` | Add aerospace command ribbon, presentation mode toggles, and report preview cards | Preserve existing `render_rul_hero_card`, `render_epistemic_disclaimer` |
| `src/vanguard/app/charts.py` | Add Altair interactive fleet risk matrix, phase portraits, and radar comparisons | Maintain existing Matplotlib dark-theme figures without syntax regression |
| `src/vanguard/app/data_service.py` | Add multi-engine batch retrieval, normalized trajectory scaling, and sensor correlation helpers | Strictly read-only operations on CMAPSS data; zero file mutation |
| `requirements-app.txt` | Add recommended PDF generation dependency (`reportlab>=4.0.0` or `fpdf2>=2.7.0`) | Do not touch core `requirements.txt` (research stack frozen) |
| `README.md` & `DEMO.md` | Document new 6-page aerospace navigation, 3D digital twin, and presentation mode walkthrough | Keep existing technical specifications and governance notices intact |

### 6.3 Files to Create

| New File Path | Module Responsibility | Key Exports / Functions |
|---|---|---|
| `src/vanguard/app/state.py` | Session state initialization and defensive type-safe getters/setters | `init_session_state()`, `get_state()`, `set_active_engine()` |
| `src/vanguard/app/router.py` | Aerospace sidebar navigation, page routing, and presentation mode toggle | `render_navigation()`, `route_page()` |
| `src/vanguard/app/threejs_viewer.py` | Procedural 3D WebGL turbofan HTML/JS generator with dynamic thermal binding | `render_turbofan_3d(engine_state, height=520)` |
| `src/vanguard/app/replay_service.py` | Causal playback transport state management and cycle transition animator | `render_replay_controls()`, `step_replay()` |
| `src/vanguard/app/pdf_service.py` | PDF diagnostic report compilation with embedded charts and audit disclosures | `generate_diagnostic_pdf(engine_id, cycle, pred_res)` |
| `src/vanguard/app/pages/page_1_fleet_overview.py` | Fleet command center, KPI ribbon, fleet risk matrix, priority queue | `render_page_1()` |
| `src/vanguard/app/pages/page_2_digital_twin.py` | 3D WebGL viewport, cutaway controls, live sensor gauges | `render_page_2()` |
| `src/vanguard/app/pages/page_3_trajectory_replay.py` | Conformal trajectory envelope, causal transport playback, milestone timeline | `render_page_3()` |
| `src/vanguard/app/pages/page_4_sensor_analytics.py` | Multi-sensor grid, cross-sensor phase portraits, degradation velocity | `render_page_4()` |
| `src/vanguard/app/pages/page_5_engine_comparison.py` | Multi-engine selector, normalized lifecycle overlay, comparative radar | `render_page_5()` |
| `src/vanguard/app/pages/page_6_report_governance.py` | PDF preview & download, model registry specs, epistemic disclosure | `render_page_6()` |
| `tests/test_dashboard_upgrade.py` | Comprehensive test suite for state management, replay, comparison, and PDF | Full test coverage for new modules |

---

## 7. Dependency Recommendations & Environment Compatibility

### 7.1 PDF Diagnostic Report Generation
Currently, no PDF generation library is installed in the virtual environment. Two options exist:

- **Option A — ReportLab (`reportlab>=4.0.0`):**
  - *Pros:* Industrial standard for enterprise PDF generation in Python. Precise canvas layout, vector graphics, table auto-wrapping, custom palettes, and embedded PNG charts.
  - *Cons:* Requires installing `reportlab` into `.venv` and adding to `requirements-app.txt`.
- **Option B — FPDF2 (`fpdf2>=2.7.0`):**
  - *Pros:* Ultra-lightweight, pure Python (no C-extensions), clean API, excellent table support.
  - *Cons:* Slightly less styling flexibility than ReportLab.
- **Option C — Zero-Dependency Printable HTML/CSS (`window.print()`):**
  - *Pros:* Requires **zero package installation**. Renders an aerospace diagnostic report in a dedicated modal or tab with print-optimized CSS (`@media print`), allowing users to click "Print / Save to PDF" natively in their browser.
  - *Cons:* Relies on browser print dialogue rather than generating an immediate `.pdf` byte stream download.

**Recommendation:** Implement **Option A (`reportlab`)** as the primary high-fidelity downloadable PDF generator (added strictly to `requirements-app.txt` upon Project Owner approval), with **Option C (Printable HTML)** as a resilient instant fallback if PDF packages cannot be installed.

### 7.2 3D Turbofan Visualization
- **Recommendation:** Pure Three.js WebGL embedded via `st.components.v1.html`.
- **Zero Package Dependencies:** Requires **no Python package installation** (`threejs` or `pythreejs` are NOT required).
- **Offline Resilience:** Bundle minified `three.min.js` and `OrbitControls.js` directly in `src/vanguard/app/static/js/` (or embed as inline script) with automatic CDN fallback. This guarantees 100% offline functionality in airgapped demonstration environments.

### 7.3 Charting & Visualization
- **Altair (6.3.0) & Matplotlib (3.11.2):** Already installed and verified in `.venv`.
- Altair will be used for interactive charts (Fleet Risk Matrix, multi-engine comparison hover, sensor cross-plots).
- Matplotlib will continue generating publication-quality static figures for PDF report embedding.
- **Plotly:** Not required. Altair and Matplotlib fully cover all visualization needs without adding Plotly.

---

## 8. Comprehensive Testing & Quality Assurance Strategy

To ensure the upgrade introduces zero regressions, a dedicated test module `tests/test_dashboard_upgrade.py` will be created to augment the existing 18 dashboard tests:

```text
tests/
├── test_dashboard_inference.py    # 18 existing tests (100% PASSING, frozen)
└── test_dashboard_upgrade.py      # [NEW] Target 20+ upgrade verification tests
```

### 8.1 Test Matrix for Upgraded Capabilities

| Test Category | Target Test Functions | Expected Behavior / Verification Standard |
|---|---|---|
| **State Management** | `test_session_state_initialization()`<br/>`test_session_state_cycle_bounds()` | Verifies all state keys initialize with valid types; cycle bounds strictly clamp within $[1, T_{\max}]$. |
| **Multi-Page Routing** | `test_page_routing_valid_pages()`<br/>`test_presentation_mode_toggle()` | Confirms router handles all 6 page IDs without exceptions; presentation mode toggles UI flags cleanly. |
| **Causal Replay** | `test_replay_step_monotonicity()`<br/>`test_replay_zero_future_leakage()` | Verifies step-forward increments cycle by 1; confirms historical replay strictly uses observations $\le t$. |
| **Multi-Engine Comparison** | `test_comparison_data_alignment()`<br/>`test_comparison_normalized_cycles()` | Verifies multi-engine trajectory join; checks that normalized lifetime percentage is strictly in $[0.0, 1.0]$. |
| **PDF Generation** | `test_pdf_report_compilation()`<br/>`test_pdf_byte_stream_validity()` | Verifies `generate_diagnostic_pdf()` produces non-empty bytes starting with `%PDF-` header; verifies metadata inclusion. |
| **3D HTML Generation** | `test_threejs_html_generation()`<br/>`test_threejs_payload_structure()` | Verifies `render_turbofan_3d()` outputs valid HTML containing Three.js initialization and valid JSON telemetry payload. |
| **Research Integrity** | `test_protected_assets_unmodified()` | Re-computes SHA-256 on all 7 research assets to guarantee zero tampering during app upgrades. |

---

## 9. Risk Matrix & Mitigation Protocol

| Risk Event | Severity | Probability | Impact Description | Mitigation Strategy |
|---|:---:|:---:|---|---|
| **Streamlit Rerun Thrashing** | High | Medium | Rapid scrubbing on the cycle slider or replay loop triggers repeated full reruns, causing UI stutter. | Use `@st.cache_data` for all engine predictions; isolate 3D animations and Altair tooltips to client-side JS; throttle replay tick interval to $\ge 0.25$s. |
| **WebGL Context Loss on Low-End GPUs** | Medium | Low | Rapid tab switching might exhaust WebGL contexts on low-end hardware. | Implement defensive WebGL context loss listener in Three.js; cleanly dispose geometries and materials on component unmount. |
| **PDF Library Compatibility** | Medium | Medium | Installing `reportlab` might introduce wheel compilation issues on specific Python environments. | Provide pure Python `fpdf2` or zero-dependency printable HTML report template as automatic fallback. |
| **Accidental Mutation of Research Assets** | Critical | Low | Accidental write to `models/` or `data/` breaks frozen benchmark. | Re-run SHA-256 verification after every upgrade stage; keep research assets strictly read-only. |
| **Phase 8.6 Embargo Breach** | Critical | Low | App logic attempts to calculate unapproved Phase 8.6 risk metrics or load non-existent scripts. | Restrict app entirely to frozen Phase 7 (RUL) and Phase 8.2 (Conformal intervals); maintain clear epistemic disclaimers on Page 6. |

---

## 10. Recommended Implementation Order (Phased Staging)

To maintain continuous git commitability, automated test passing, and rollback safety, implementation should proceed in six structured, sequential stages:

```
[Stage 0: Pre-Implementation Audit] (COMPLETE - Awaiting Approval)
       │
       ▼
[Stage 1: State Management & Aerospace Command Router]
       │ • Create state.py & router.py
       │ • Implement 6-page navigation shell & presentation mode toggle
       │ • Re-verify existing 18 dashboard tests
       │
       ▼
[Stage 2: 3D Turbofan WebGL Digital Twin Component]
       │ • Create threejs_viewer.py with procedural CAD assembly
       │ • Implement cutaway views (90°/180°) and telemetry thermal binding
       │ • Embed inside Page 2 (Digital Twin)
       │
       ▼
[Stage 3: Causal Replay Engine & Trajectory Upgrades]
       │ • Create replay_service.py with transport controls (Play/Pause/Step)
       │ • Integrate into Page 3 with life-stage milestone timeline
       │ • Verify zero future-cycle leakage during replay
       │
       ▼
[Stage 4: Advanced Sensor Forensics & Multi-Engine Comparison]
       │ • Implement Page 4 (Deep Sensor Analytics & Phase Portraits)
       │ • Implement Page 5 (Multi-Engine Comparison with Normalized Lifecycle)
       │ • Add Altair interactive crosshair and correlation specs
       │
       ▼
[Stage 5: Diagnostic PDF Report Generator & Governance]
       │ • Implement pdf_service.py with structured engineering template
       │ • Implement Page 6 (Diagnostic Reports & Governance Disclosures)
       │ • Add printable HTML fallback if PDF packages not installed
       │
       ▼
[Stage 6: Comprehensive Verification, Documentation & Screenshots]
       │ • Execute full test suite (18 baseline + 20+ upgrade tests)
       │ • Capture high-resolution screenshots of all 6 pages + 3D Twin
       │ • Update README.md and DEMO.md walkthroughs
       │ • Final git commit checkpoint
```

---

## 11. Audit Determination & Next Step

- **Feasibility:** **CONFIRMED 100% FEASIBLE**. All proposed capabilities can be implemented cleanly on the existing Python 3.11 / Streamlit 1.67 stack without compromising the underlying research benchmark.
- **Rollback Safety:** Verified rollback commit `2bc6c2b` is clean and uncorrupted.
- **Action Required:** In accordance with the mandatory instructions, **implementation is paused**. Antigravity will await explicit Project Owner approval before beginning Stage 1.
