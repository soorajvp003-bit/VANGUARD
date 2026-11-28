# VANGUARD Phase 8.6 — Methodological Reconciliation & Governance Audit Report
## Final Independent Methodological Review, Preregistration Reconciliation, and Protocol Certification

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report.md`  
**Date:** November 16, 2026 (2026-11-16)  
**Governing Documents:**  
* [`phase8_6_protocol_decision_register_v3.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v3.md)  
* [`phase8_6_v2_to_v3_change_log.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_v2_to_v3_change_log.md)  
* [`phase8_6_remaining_owner_decisions.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions.md)  
**Lead Auditor & Methodologist:** Independent Research Methodologist, Statistical Auditor, and Governance Reviewer  
**Audit Mode:** STRICTLY READ-ONLY & PROTOCOL DESIGN  
**Milestone Status:** **PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW**  
**Execution Authorization:** **STRICTLY UNAUTHORIZED**

---

## 1. Executive Summary & Audit Mandate

This report delivers the comprehensive forensic review and methodological reconciliation of the **VANGUARD Phase 8.6 Research Protocol**. Acting as an independent research methodologist, statistical auditor, and research governance reviewer, the audit team reviewed `phase8_6_protocol_decision_register_v2.md` and established Revision v3 alongside dedicated change logs and decision matrices.

Phase 8.6 is designed to evaluate operational hazard quantification, tail-risk overestimation containment, and asymmetric loss performance on the frozen Phase 7 XGBoost champion pipeline ([`final_xgboost_pipeline.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase7/final_xgboost_pipeline.joblib)) and Phase 8.2 conformal calibrator ([`phase8_2_conformal_calibrator.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib)).

### Summary of Audit Reconciliations:
1. **Preregistration Discrepancy Reconciliation (`CRIT-8.6.1`):** Formally identified the internal mathematical contradiction in Phase 8.0 ($\text{DOR}_{15} \le 6.0\%$ vs. $\le 2\text{ engines of } 33$, where $2/33 = 6.0606\%$). Removed unsupported speculation regarding historical rounding intent, recorded the issue as an unresolved inconsistency in the original preregistration, and presented two unambiguous options for Project Owner determination without altering the frozen Phase 8.0 baseline.
2. **Epistemic Classification:** Formally reclassified Phase 8.6 from "confirmatory" validation to **"Retrospective Diagnostic / Failure-Risk Evaluation"** because NASA C-MAPSS FD001 test labels were unblinded during Phase 8.5. Renamed the primary target population to **"Primary Retrospective Diagnostic Evaluation Horizon"** while honoring Phase 8.0 criteria as historical benchmark standards.
3. **RAIR Metric Repositioning & Gate Removal:** Removed $\text{RAIR} \le 3.50$ as an acceptance/safety gate. Clarified that RAIR measures directional loss composition rather than absolute error magnitude or physical safety. Mandated reporting absolute asymmetric loss alongside MAE and RMSE, and defined $\text{RAIR} = \text{NA}$ when symmetric MSE is zero.
4. **FSR and Conformal Safety Disambiguation:** Disambiguated sample zero-breach observations from statistical confidence bounds on underlying event rates. Clarified that marginal conformal coverage guarantees do not imply uniform conditional subgroup guarantees, ensuring that a late-life residual exceedance is not misinterpreted as a failure of marginal calibration validity. Preserved calibrator immutability.
5. **Sequential Estimand Formulations:** Formulated exact mathematical definitions for both Cycle-Weighted and Engine-Weighted sequential estimands, designating Engine-Weighted as Primary for fleet maintenance decisions while mandating dual reporting and engine-clustered bootstrapping ($B=2,000$).
6. **Protocol Specification for `CRIT-8.6.3`:** Formalized the authoritative NASA scoring function, ranking population, deterministic tie-breaking rules, and forensic trajectory evidence requirements, while marking undefined ranking dimensions (terminal snapshot vs. cumulative sequential penalty) as unresolved in Phase 8.0 for owner determination.
7. **Elimination of Subjective Power Phrasing:** Removed qualitative labels (e.g., "moderate power") and established exact Clopper-Pearson binomial confidence bounds as the primary uncertainty method for terminal binary proportions.
8. **Cryptographic Immutability:** Certified 100% byte-for-byte SHA-256 integrity across all six protected assets with zero repository modifications.

---

## 2. In-Depth Methodological Reconciliations

### 2.1 Reconciling the Discrete Threshold of `CRIT-8.6.1`
In [`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md), `CRIT-8.6.1` was preregistered as:
$$\text{DOR}_{15}(\text{Late Life}) \le 6.0\% \quad (\le 2 \text{ engines of } 33)$$

A rigorous mathematical evaluation demonstrates that these two statements are mutually incompatible:
$$\frac{0}{33} = 0.0000\% \le 6.0000\% \quad (\text{PASSES})$$
$$\frac{1}{33} = 3.0303\% \le 6.0000\% \quad (\text{PASSES})$$
$$\frac{2}{33} = 6.0606\% > 6.0000\% \quad (\text{FAILS strictly under percentage threshold})$$
$$\frac{3}{33} = 9.0909\% > 6.0000\% \quad (\text{FAILS})$$

* **Audit Finding:** Revision v2 conjectured that the parenthetical expression assumed "loose visual rounding ($6.06\% \approx 6.0\%$)". Because the historical text contains no corroborating commentary, this explanation constitutes unverified conjecture and has been retracted.
* **Governance Standard:** The discrepancy is formally classified as an **unresolved inconsistency in the original Phase 8.0 preregistration**. The auditor does not mutate the historical text.
* **Audit Trail & Actionable Determination:** Decision B1 is submitted to the Project Owner with two clean paths:
  1. *Strict Percentage Interpretation:* Require $\text{DOR}_{15} \le 6.0000\%$, permitting **at most 1 engine** ($1/33 = 3.03\%$). Two engines fail.
  2. *Explicitly Amended Cohort Count:* Formally amend the threshold for this fixed cohort to $\le 6.0606\%$, permitting **at most 2 engines** ($2/33 = 6.06\%$).

---

### 2.2 Epistemic Horizon Classification & Terminology
In clinical and aerospace machine learning validation, confirmatory validation requires testing frozen hypotheses on completely untouched datasets where labels were strictly shielded from observation.
* **Test Data Exposure History:** In Phase 8.5 (`reports/phase8/phase8_5_post_execution_forensic_audit_v1.md`), the ground-truth test labels of all 100 FD001 engines were unblinded to evaluate life-stage MedAE and trajectory jump volatility.
* **Methodological Mandate:** To claim that Phase 8.6 performs a "primary confirmatory evaluation" on the same test data would represent methodological overclaiming.
* **Reconciliation:**
  * Phase 8.6 is designated a **Retrospective Diagnostic / Failure-Risk Evaluation**.
  * The evaluation horizon $y \le 50\text{ cycles}$ ($N=33$) is renamed the **"Primary Retrospective Diagnostic Evaluation Horizon"**.
  * Phase 8.0 criteria are maintained as **historical benchmark performance targets**, ensuring full accountability without compromising epistemic rigor.

---

### 2.3 RAIR Metric Repositioning & Gate Removal
Revision v2 introduced `CRIT-8.6.5` proposing $\text{RAIR}_{2,5:1} \le 3.50$ as an exploratory gate. The audit team determined that this proposal was methodologically flawed:
1. **Relative vs. Absolute Risk:** The Relative Asymmetric Inflation Ratio:
   $$\text{RAIR}_{p, \kappa} = \frac{\bar{L}_{\text{asym}}(p, \kappa)}{\bar{L}_{\text{sym}}(p)}$$
   is a dimensionless ratio measuring directional loss composition. It reflects whether errors skew positive or negative under penalty weighting $\kappa$. It does **not** measure absolute prediction error or physical flight safety.
   * *Example:* A highly accurate model with $\text{MAE} = 0.5\text{ cycles}$ whose small errors happen to be predominantly positive could produce a $\text{RAIR}$ of $4.5$, failing an arbitrary threshold despite exceptional real-world accuracy. Conversely, an inaccurate model with $\text{MAE} = 45\text{ cycles}$ with perfectly symmetric errors would produce a $\text{RAIR}$ of $2.5$, passing the threshold despite severe airworthiness risk.
2. **Absence from Phase 8.0:** No RAIR threshold was preregistered in Phase 8.0. Introducing an unpreregistered pass/fail gate violates governance rules.
3. **Audit Actions:**
   * Formally **removed $\text{RAIR} \le 3.50$ as an acceptance or safety gate**. No alternative gate was invented.
   * Preserved RAIR strictly as a **descriptive sensitivity metric**.
   * Defined $\text{RAIR} = \text{NA}$ when the symmetric MSE denominator is zero.
   * Mandated that all evaluation scripts report **absolute asymmetric loss ($\bar{L}_{\text{asym}}$)** alongside conventional symmetric MAE and RMSE.
   * Preserved the $\kappa \in \{2:1, 5:1, 10:1\}$ sensitivity framework under Decision B5.

---

### 2.4 FSR and Conformal Safety Disambiguation
Evaluating `CRIT-8.6.2` ($\text{UBBF}_{0.95} = 0.0\%$, $N=25$) and exploratory `FSR_10` ($0.0\%$, $N=7$) requires strict statistical precision:
1. **Sample Observations vs. True Event Rates:**  
   Observing zero breaches in an empirical sample ($0/25$ or $0/7$) confirms that the sample met the empirical target. However, under exact Clopper-Pearson binomial statistics:
   * For $N=25$ at $k=0$, the exact 95% CI is $[0.00\%, 13.72\%]$.
   * For $N=7$ at $k=0$, the exact 95% CI is $[0.00\%, 40.96\%]$.  
   The protocol explicitly prohibits claiming that zero sample breaches prove "zero real-world operational risk" or "absolute failure prevention".
2. **Marginal Coverage Guarantees vs. Conditional Subgroup Performance:**  
   The conformal calibrator ([`phase8_2_conformal_calibrator.joblib`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib)) guarantees marginal coverage over the entire population $(\mathbb{P} \ge 95\%)$. Conformal prediction does not provide uniform conditional coverage guarantees across arbitrary post-hoc subgroups (e.g., $y \le 30$). Observing residual exceedances in a late-life subgroup provides valuable operational diagnostics, but does **not** indicate that the calibrator's mathematical marginal guarantee has failed.
3. **Calibrator Immutability:**  
   The calibrator remains strictly frozen and immutable; no recalibration is authorized.

---

### 2.5 Sequential Metric Estimands: Cycle-Weighted vs. Engine-Weighted
In sequential evaluation across $N=100\text{ engines}$ and $13,096\text{ cycles}$, trajectory lengths vary between $31$ and $303\text{ cycles}$. To eliminate aggregation ambiguity:
1. **Cycle-Weighted Estimand ($\hat{\theta}_{\text{cycle}}$):**  
   $$\hat{\theta}_{\text{cycle}} = \frac{1}{13,096} \sum_{i=1}^{100} \sum_{t=1}^{T_i} \mathbb{I}(e_{i,t} \in \mathcal{E})$$
   Weights all flight cycles equally; represents cumulative airborne flight-hour risk, but is heavily weighted by long-running engines.
2. **Engine-Weighted Estimand ($\hat{\theta}_{\text{engine}}$):**  
   $$\hat{\theta}_{\text{engine}} = \frac{1}{100} \sum_{i=1}^{100} \left( \frac{1}{T_i} \sum_{t=1}^{T_i} \mathbb{I}(e_{i,t} \in \mathcal{E}) \right)$$
   Weights each physical engine equally; represents the expected per-power-plant risk, preventing long-running healthy engines from masking degraded engines.
3. **Designation & Protocol:**  
   * **Primary Estimand:** Engine-Weighted Estimand ($\hat{\theta}_{\text{engine}}$) is designated as Primary for fleet maintenance reliability.
   * **Dual Reporting:** Both cycle-weighted and engine-weighted values must be reported in all sequential tables.
   * **Clustered Uncertainty:** Treating 13,096 cycles as independent observations is strictly prohibited. All sequential confidence intervals must use **Engine-Clustered Bootstrapping** ($B=2,000$).

---

### 2.6 Protocol Specification for `CRIT-8.6.3` (Top-3 NASA Penalty Forensics)
`CRIT-8.6.3` requires complete multi-sensor trajectory analysis for the top-3 worst NASA penalty contributor engines. The protocol formalizes all operational parameters:
1. **Scoring Function:** Official NASA asymmetric scoring function per Phase 8.0 Section 2.7:
   $$h(d_i) = e^{-d_i / 13} - 1 \quad (d_i < 0), \quad h(d_i) = e^{d_i / 10} - 1 \quad (d_i \ge 0)$$
2. **Ranking Population:** The 100 test engines of C-MAPSS FD001.
3. **Preregistration Gap (Terminal vs. Sequential Ranking):** Phase 8.0 did not specify whether engines are ranked by final test snapshot penalty $h(\hat{y}_{T} - y_{T})$ or cumulative trajectory penalty $\sum_t h(\hat{y}_t - y_t)$. This gap is formally identified as **unresolved in Phase 8.0** and submitted under Decision B9. Option A (terminal snapshot) is recommended as primary to maintain alignment with Gate 8.6 terminal criteria, with Option B reported as secondary.
4. **Deterministic Tie-Breaking:** Ties are broken deterministically: (1) higher $|d_i|$, (2) lower true RUL $y_i$, (3) ascending engine ID.
5. **Reporting Requirements:** Trajectory prediction traces, 7-sensor degradation profiles (`T24`, `T50`, `P30`, `Nf`, `Ps30`, `phi`, `BPR`), volatility analysis, and root-cause classification dossiers.

---

### 2.7 Statistical Precision & Power Analysis
Subjective terms such as "moderate power" were removed from all documentation. The finite-sample constraints of terminal cohorts are formally recorded:
* **$N=7$ ($y \le 10$):** Granularity is $14.29\%$ per unit. Exact 95% CI at $k=0$ is $[0.00\%, 40.96\%]$. High uncertainty.
* **$N=25$ ($y \le 30$):** Granularity is $4.00\%$ per unit. Exact 95% CI at $k=0$ is $[0.00\%, 13.72\%]$. Finite sample limits precision.
* **$N=33$ ($y \le 50$):** Granularity is $3.03\%$ per unit. Exact 95% CI at $k=0$ is $[0.00\%, 10.58\%]$. Even with zero observed errors, the upper confidence bound exceeds $6.0000\%$.
* **Methodological Rule:** Small-sample terminal metrics evaluate **empirical sample compliance**, not inferential hypothesis rejection. Primary uncertainty estimation must use exact Clopper-Pearson binomial intervals.

---

## 3. Cryptographic Verification & Asset Immutability

Dynamic SHA-256 cryptographic verification was executed across all six designated protected repository assets. Every asset matches its reference hash with 100% byte-for-byte fidelity:

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                               CRYPTOGRAPHIC ASSET INTEGRITY CERTIFICATION                                │
├────────────────────────────────────────────────────────────┬──────────────────────────────────┬──────────┤
│ Artifact Path                                              │ SHA-256 Digest (Verified Live)   │ Status   │
├────────────────────────────────────────────────────────────┼──────────────────────────────────┼──────────┤
│ models/phase7/final_xgboost_pipeline.joblib                │ 9a440c6c5c54cb1c9471368869166c0f │ VERIFIED │
│                                                            │ 037b8e121f54fc5551bb60eaa2a1a6ce │ MATCH    │
├────────────────────────────────────────────────────────────┼──────────────────────────────────┼──────────┤
│ models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib│ d9ed1aa5e07209da642cf1e626dc11a3 │ VERIFIED │
│                                                            │ 0cf51411f9c0d1dfc4c562b5b98b7709 │ MATCH    │
├────────────────────────────────────────────────────────────┼──────────────────────────────────┼──────────┤
│ data/raw/CMAPSS/train_FD001.txt                            │ 963b5e22825b34d8b21c69e1aeb4af3e │ VERIFIED │
│                                                            │ 647050eb672ee8834ba4b5d91d2de0f8 │ MATCH    │
├────────────────────────────────────────────────────────────┼──────────────────────────────────┼──────────┤
│ data/raw/CMAPSS/test_FD001.txt                             │ 3cda7109ce17bafb5443f2ac926cfcf8 │ VERIFIED │
│                                                            │ 8154b941b8c4cf95eb55d1ddd6f52851 │ MATCH    │
├────────────────────────────────────────────────────────────┼──────────────────────────────────┼──────────┤
│ data/raw/CMAPSS/RUL_FD001.txt                              │ a19c8ec94931949d0485bdc35118206e │ VERIFIED │
│                                                            │ 9c81c4547b422efb9cf86f4ceddbceca │ MATCH    │
├────────────────────────────────────────────────────────────┼──────────────────────────────────┼──────────┤
│ results/phase8/phase8_5_sealed_test_predictions.csv        │ f3d386967df331b2eed391854d710098 │ VERIFIED │
│                                                            │ 94d22eebe4b6f432035b05776f31eadb │ MATCH    │
└────────────────────────────────────────────────────────────┴──────────────────────────────────┴──────────┘
```

---

## 4. Mandatory Research Governance Confirmations

The audit team formally certifies the following governance compliance statements:

1. **Zero Experiments Executed:** No Python evaluation scripts have been implemented, executed, or scheduled.
2. **Zero Model Inference Performed:** No model scoring, feature extraction, or prediction calculations have occurred during this protocol phase.
3. **Zero Protected Artifacts Modified:** All models, calibrators, raw datasets, sealed test predictions, and prior audit reports remain untouched.
4. **Zero Phase 8.0 Preregistrations Modified:** The Phase 8.0 preregistration documents remain sealed; discrepancies have been logged in the decision register without editing source files.
5. **Zero Phase 9 Activity Started:** The prospective C-MAPSS FD003 transfer study is recorded strictly as a future research proposal; no Phase 9 protocol, code, or data processing has commenced.

---

## 5. Deliverable Inventory & File Registry

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   PHASE 8.6 PROTOCOL DELIVERABLES REGISTRY                              │
├────────────────────────────────────────────────────────────┬─────────┬──────────────────────────────────┤
│ File Path                                                  │ Size    │ Purpose / Governance Role        │
├────────────────────────────────────────────────────────────┼─────────┼──────────────────────────────────┤
│ reports/phase8/phase8_6/                                   │         │                                  │
│   ├── phase8_6_protocol_decision_register_v3.md            │ 28 KB   │ Authoritative v3 Decision Reg.   │
│   ├── phase8_6_v2_to_v3_change_log.md                      │ 12 KB   │ Comprehensive v2 to v3 Change Log│
│   ├── phase8_6_remaining_owner_decisions.md                │ 14 KB   │ Actionable Decision Matrix       │
│   ├── phase8_6_methodological_reconciliation_report.md     │ Present │ Comprehensive Audit Report (This)│
│   ├── phase8_6_protocol_decision_register_v1.md            │ 18 KB   │ Preserved v1 Historical Record   │
│   ├── phase8_6_protocol_decision_register_v2.md            │ 40 KB   │ Preserved v2 Historical Record   │
│   ├── phase8_6_reconnaissance_report_v1.md                 │ 24 KB   │ Technical Reconnaissance Record  │
│   ├── phase8_6_metric_definitions_v1.md                    │ 30 KB   │ Metric Specification Document    │
│   ├── phase8_6_data_governance_and_isolation_v1.md         │ 19 KB   │ Data Governance & Isolation Doc. │
│   ├── phase8_6_acceptance_criteria_v1.md                   │ 16 KB   │ Acceptance Criteria Specification│
│   └── phase8_6_research_protocol_v1.md                     │ 23 KB   │ Comprehensive Protocol Document  │
└────────────────────────────────────────────────────────────┴─────────┴──────────────────────────────────┘
```

---

## 6. Milestone Conclusion & Gating Status

The Phase 8.6 protocol definition and methodological reconciliation are complete, scientifically defensible, and fully aligned with independent research governance standards.

* **Current Gating Status:** **`PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`**
* **Execution Boundary:** Implementation and experimental execution remain **strictly unauthorized**.
* **Next Action:** Await explicit Project Owner determination on the Category B decisions in [`phase8_6_remaining_owner_decisions.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions.md) (specifically Decisions B1 and B9) and formal sign-off before proceeding to the implementation phase.
