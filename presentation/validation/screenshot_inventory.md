# VANGUARD Visual Asset & Screenshot Inventory

All image assets below are genuinely captured from the live running VANGUARD Streamlit application (`http://localhost:8501`), rendered from the live-exported 5-page ReportLab PDF dossier, generated directly from validated project metrics/architecture (`diagrams/`), or copied unmodified from validated offline Phase 3–8.5 results (`graphs/`).

---

## 1. Live Application Screenshots (`presentation/assets/screenshots/` — 22 files, 1024x829 PNG)

| File Name | App Module & State Captured | Slide Usage |
| :--- | :--- | :--- |
| `p0_01_presentation_mode_on.png` | Sidebar `Presentation Mode: ON` with Page 1 header | Slide 13 |
| `p0_02_csv_invalid_error.png` | Custom CSV Upload rejection banner (`invalid_test.csv`) | Slide 13 |
| `p0_03_csv_valid_loaded.png` | Custom CSV Upload success (`valid_engine31.csv`, `1 engine, 196 cycles`) | Slide 13 |
| `p1_01_fleet_overview_unit100.png` | Page 1 Fleet Overview — Unit #100 (`95%` Conformal coverage) | Slide 14 |
| `p1_02_confidence_90_unit100.png` | Page 1 Fleet Overview — Unit #100 (`90%` Conformal coverage narrowing) | Slide 14 |
| `p1_03_fleet_overview_unit31_critical.png` | Page 1 Fleet Overview — Unit #31 Critical (`12.9 c`, `[1.4, 24.5]`) | Annotated (`annot_p1_fleet.png`) -> Slide 14 |
| `p2_01_3d_cutaway90.png` | Page 2 Three.js 3D Visualizer — `90° Cutaway` | Slide 15 |
| `p2_02_3d_combustor_180half.png` | Page 2 Three.js 3D Visualizer — `180° Half` Combustor focus (`41 FPS`) | Slide 1, Annotated (`annot_p2_3d.png`) -> Slide 15 |
| `p2_03_3d_paused_reset.png` | Page 2 Three.js 3D Visualizer — Paused rotor & Reset camera | Slide 15 |
| `p3_01_replay_overview_c125.png` | Page 3 Historical Replay — Cycle `125 of 196`, transport controls | Annotated (`annot_p3_replay.png`) -> Slide 16 |
| `p3_02_replay_milestones_gauge.png` | Page 3 Milestones (`c1->c94->c152->c183`) & Conformal comparison | Slide 16 |
| `p4_01_sensor_explorer_trends.png` | Page 4 Tab 1 — Causal Horizon (`Cycle 128`) & Sensor Explorer | Annotated (`annot_p4_analytics.png`) -> Slide 18 |
| `p4_02_rolling_volatility_velocity.png` | Page 4 Tab 1 — Rolling Mean/Volatility & First-Difference Velocity | Slide 18 |
| `p4_03_correlation_heatmap.png` | Page 4 Tab 2 — Variable-Channel Pearson Correlation Matrix | Slide 19 |
| `p4_04_phase_space.png` | Page 4 Tab 3 — 2D Phase-Space Degradation Trajectory (`T24` vs `P30`) | Slide 19 |
| `p4_05_distributional_drift.png` | Page 4 Tab 4 — Early (`25%`) vs Recent (`25%`) Causal Drift | Slide 19 |
| `p5_01_comparison_absolute.png` | Page 5 Multi-Engine Comparison — Absolute Operating Cycles | Slide 20 |
| `p5_02_normalized_banner_plot.png` | Page 5 Multi-Engine Comparison — Normalized `% T_max` notice | Annotated (`annot_p5_compare.png`) -> Slide 20 |
| `p5_03_comparison_normalized_scorecard.png` | Page 5 Multi-Engine Comparison — Sensor drift & comparative scorecard | Slide 20 |
| `p6_01_pdf_generated_preview.png` | Page 6 Diagnostic PDF compiled (`880.6 KB`, Engine #31 Cycle 125) | Annotated (`annot_p6_governance.png`) -> Slide 21 |
| `p6_02_research_governance.png` | Page 6 Governance Register & Prototype Boundary Notice | Slide 24 |
| `p6_03_research_governance_bottom.png` | Page 6 Phase 8.5 Qualifications & Phase 8.6 Embargo Statement | Slide 24 |

---

## 2. Rendered PDF Dossier Pages (`presentation/assets/report_pages/` — 5 files)
Generated directly from `vanguard_engine_31_cycle_125_diagnostic_dossier_2.pdf` (`901,766` bytes) via `Windows.Data.Pdf`:
- `pdf_page1_executive_summary.png` -> Slide 22
- `pdf_page2_engine_telemetry.png` -> Slide 22
- `pdf_page3_rul_trajectory.png` -> Slide 22
- `pdf_page4_statistical_analytics.png` -> Slide 22
- `pdf_page5_model_governance.png` -> Slide 22

---

## 3. Technical Diagrams & Annotated Screenshots (`presentation/assets/diagrams/` — 11 files)
- Technical diagrams (`220 DPI` dark aerospace Matplotlib): `diag_01_system_architecture.png` (Slide 5), `diag_02_data_science_workflow.png` (Slide 4), `diag_03_xgboost_conformal_pipeline.png` (Slide 6), `diag_04_causal_inference_slicing.png` (Slide 17), `diag_05_pdf_generation_workflow.png` (Slide 21).
- Callout-annotated live UIs: `annot_p1_fleet.png` (Slide 14), `annot_p2_3d.png` (Slide 15), `annot_p3_replay.png` (Slide 16), `annot_p4_analytics.png` (Slide 18), `annot_p5_compare.png` (Slide 20), `annot_p6_governance.png` (Slide 21).

---

## 4. Validated Research Plots (`presentation/assets/graphs/` — 14 files)
`accuracy_by_rul_range.png`, `actual_vs_predicted_test.png`, `error_vs_actual_rul.png`, `fd001_representative_sensor_trajectories.png`, `fd001_sensor_correlation.png`, `feature_importance_gain_weight.png`, `permutation_importance.png`, `phase6_model_comparison.png`, `phase8_1_residual_diagnostics.png`, `phase8_2_prediction_intervals.png`, `phase8_5_lifestage_error_intervals.png`, `residual_distribution.png`, `shap_bar.png`, `shap_summary.png`.
