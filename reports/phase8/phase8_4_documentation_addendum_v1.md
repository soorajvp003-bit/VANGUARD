# VANGUARD Phase 8.4 — Versioned Documentation Addendum v1.0

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 8.4 — Sensor Robustness and Perturbation Stress Testing  
**Document Type:** Formal Versioned Documentation Addendum and Closure Reconciliation  
**Addendum Version:** `v1.0`  
**Date:** 2026-11-06  
**Auditor / Author:** Senior Machine Learning Robustness Research Scientist, Statistical Validation Specialist, and Independent Research Auditor  
**Authorized Status:** **CONDITIONALLY CERTIFIED — DOCUMENTATION RECONCILIATION COMPLETE**  

---

## 1. Document Control & Scope

### 1.1 Document Metadata

| Control Field | Specification |
| :--- | :--- |
| **Project Identification** | VANGUARD: Intelligent Predictive Maintenance & Early Failure Detection |
| **Target Subphase** | Phase 8.4: Sensor Robustness and Perturbation Stress Testing |
| **Addendum Version** | `v1.0` (Authoritative Versioned Addendum) |
| **Effective Release Date** | 2026-11-06 |
| **Primary Reference Document** | [`reports/phase8_4/phase8_4_sensor_robustness_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8_4/phase8_4_sensor_robustness_report.md) |
| **Independent Audit Reference**| [`reports/phase8_4/phase8_4_independent_forensic_audit.md`](file:///c:/Users/soora/Desktop/VANGUARD/reports/phase8_4/phase8_4_independent_forensic_audit.md) |
| **Forensic Evidence JSON** | [`results/phase8/phase8_4_forensic_reconciliation.json`](file:///c:/Users/soora/Desktop/VANGUARD/results/phase8/phase8_4_forensic_reconciliation.json) |
| **Integrity Reconciliation Manifest** | [`results/phase8/phase8_4_integrity_reconciliation.csv`](file:///c:/Users/soora/Desktop/VANGUARD/results/phase8/phase8_4_integrity_reconciliation.csv) |
| **Document Authority** | Project Owner Accepted Conditional Certification Directive |

### 1.2 Supplementation Statement

> [!IMPORTANT]
> **Relationship to Existing Records:**  
> This versioned addendum **supplements, qualifies, and formally reconciles**, rather than replaces, the original Phase 8.4 Technical Report and the Independent Forensic Reconciliation Audit.  
> In accordance with strict VANGUARD research preservation governance, all previously submitted technical reports, test scripts, generated CSV outputs, figures, and audit manifests remain permanently frozen and immutable. This document serves as the binding, authoritative interpretation of the Phase 8.4 evidence package.

---

## 2. Final Forensic Verdict & Gate Summary

### 2.1 Overall Subphase Verdict

$$\mathbf{Phase\; 8.4\; Overall\; Verdict:\; CONDITIONALLY\; CERTIFIED}$$

The independent forensic audit verified that all computational pipelines, data immutability constraints, noise stress bounds, and missingness exception-handling thresholds were satisfied without error. The conditional status reflects a necessary methodological qualification regarding population-dependent sensor dropout behavior rather than an implementation failure or data corruption.

### 2.2 Gate Criteria Forensic Outcomes

| Criterion Identifier | Preregistered Gate Specification | Final Forensic Verdict | Rationale & Scope Qualification |
| :--- | :--- | :---: | :--- |
| **`CRIT-8.4.1`** | **Artifact and Model Immutability:** Zero bytes in raw CMAPSS files modified; 38 baseline historical artifacts intact | **Independently Certified** | 38/38 historical baseline artifacts, the Phase 7 champion model binary (`9a440c6c...`), and raw CMAPSS files verified bit-for-bit with 0 mismatches. All perturbations executed in memory. |
| **`CRIT-8.4.2`** | **Gaussian Noise Robustness:** Under $\kappa = 0.10\sigma$, $\% \Delta \text{RMSE} \le 10.0\%$ and $\text{RMSE} \le 32.00\text{ c}$ | **Independently Certified** | Across 10 stochastic seeds ($42001$–$42010$), mean test RMSE degradation is $+0.95\%$ ($29.3682\text{ cycles}$), well within both the $10.0\%$ degradation limit and $32.00\text{ c}$ absolute ceiling. |
| **`CRIT-8.4.3`** | **Missingness Robustness & Stability:** Zero runtime exceptions under $\rho \in \{5\%, 10\%, 20\%\}$ via median imputer | **Independently Certified** | Exactly 0 runtime exceptions occurred across 50 stochastic runs covering packet loss rates $\rho \in \{1\%, 5\%, 10\%, 20\%, 30\%\}$. Fleet RMSE degrades by only $+0.05\%$ at $\rho=5\%$ and $+3.19\%$ at $\rho=10\%$. |
| **`CRIT-8.4.4`** | **Sensor Importance Ranking:** Single-sensor dropout identifies `sensor_21` and `sensor_4` as top-2 degraders | **Conditionally Certified** | Single-sensor dropout conclusively confirms `sensor_21` ($+25.56\%$, Rank 1) and `sensor_4` ($+25.01\%$, Rank 2) on the validation trajectory cohort ($4,070$ cycles), aligning with SHAP and Phase 7.1.2 permutation importance. However, on test terminal snapshots ($100$ engines), `sensor_21` exhibits $-9.72\%$ degradation due to early-truncation outlier reduction. Certified conditionally upon explicit qualification of evaluation populations. |

---

## 3. Mandatory Correction 1 — Dual-Population Sensor Dropout Ranking

### 3.1 Side-by-Side Empirical Comparison

The Phase 8.4 investigation revealed that sensor dropout rankings depend fundamentally on the structural properties of the evaluation population. The two populations evaluated during Phase 8.4 are presented side by side:

| Evaluation Population | Evaluated Units | Total Observations | Baseline RMSE | Sensor 21 RMSE | Sensor 21 % $\Delta$RMSE | Sensor 4 RMSE | Sensor 4 % $\Delta$RMSE |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Validation Full Trajectories** | Units 81–100 | $4,070\text{ cycles}$ | $27.5312\text{ c}$ | $34.5669\text{ c}$ | **$+25.56\%$** (Rank 1) | $34.4156\text{ c}$ | **$+25.01\%$** (Rank 2) |
| **Official Test Terminal Snapshots** | Units 1–100 | $100\text{ engines}$ | $29.0913\text{ c}$ | $26.2633\text{ c}$ | **$-9.72\%$** (Rank 21) | $36.4143\text{ c}$ | **$+25.17\%$** (Rank 1) |

### 3.2 Methodological & Mathematical Analysis

1. **Validation Population Representation:**  
   The validation cohort consists of 20 engines monitored continuously across their entire operational lifespan from cycle 1 to failure ($4,070$ total time-series cycles). In this complete life-cycle setting, `sensor_21` (LPT coolant bleed) and `sensor_4` (LPT exit temperature) are the two dominant prognostic drivers. Ablating either channel via neutral median substitution deprives the gradient boosted trees of critical degradation tracking, resulting in severe and comparable performance degradation exceeding the preregistered $25.0\%$ threshold ($+25.56\%$ and $+25.01\%$, respectively). Constant channels (`sensor_1, 5, 10, 16, 18, 19`) exhibit exactly $0.00\%$ degradation.

2. **Test Terminal Population Sensitivity & Outlier Mechanics:**  
   The official test set consists solely of 100 single-point terminal cutoffs truncated at unannounced operational cycles. Several test engines were truncated at early-to-mid operational life (e.g., Engine 78: actual $\text{RUL} = 107.0$; Engine 15: $\text{RUL} = 83.0$; Engine 23: $\text{RUL} = 113.0$; Engine 65: $\text{RUL} = 128.0$; Engine 75: $\text{RUL} = 113.0$; Engine 1: $\text{RUL} = 112.0$).
   - In uncorrupted baseline inference, because `sensor_21` is at its healthy early-life plateau ($\approx 8.48\text{ pps}$), the model's unconstrained regression trees output high predictions ($\hat{y} \in [155, 197]\text{ cycles}$), resulting in large positive overestimation errors ($+50$ to $+84\text{ cycles}$).
   - Because `sensor_21` physically decreases with wear, substituting the training lifecycle median ($\approx 8.42\text{ pps}$) artificially introduces a degradation signal, **systematically pulling predictions downward by $20$ to $40\text{ cycles}$**.
   - On these severely overestimated early-life engines, pulling predictions down substantially shrinks squared errors:
     - **Engine 78:** Squared error decreases from $6,666.11$ to $2,400.20$ ($\Delta \text{SE} = \mathbf{-4,265.91\text{ c}^2}$).
     - **Engine 15:** Squared error decreases from $5,269.42$ to $1,045.97$ ($\Delta \text{SE} = \mathbf{-4,223.45\text{ c}^2}$).
     - **Engine 23:** Squared error decreases from $7,057.79$ to $3,433.34$ ($\Delta \text{SE} = \mathbf{-3,624.45\text{ c}^2}$).
     - **Engine 65:** Squared error decreases from $4,000.90$ to $1,115.65$ ($\Delta \text{SE} = \mathbf{-2,885.25\text{ c}^2}$).
     - **Top 6 Truncated Engines Combined:** **$-18,134.35\text{ c}^2$** error reduction.
   - Because Root Mean Squared Error sums squared differences across all 100 engines, the massive outlier reduction on just six truncated engines completely dominates the sum, causing fleet test RMSE to drop from $29.0913$ to $26.2633\text{ cycles}$ ($-9.72\%$).

3. **Non-Interchangeability & Generalization Boundaries:**  
   The validation trajectory population and the test terminal snapshot population are **not interchangeable**:
   - The validation ranking verifies `CRIT-8.4.4` within the full lifecycle context where Phase 7 SHAP and Phase 7.1.2 held-out permutation feature importance were evaluated.
   - The test terminal ranking demonstrates extreme sensitivity to sample-specific cutoff distributions and outlier overestimations.
   - **Binding Scientific Rule:** Neither result may be generalized into an unqualified, universal sensor-importance claim. Statements regarding sensor prognostic ranking must always explicitly state the target population and observational structure.

---

## 4. Mandatory Correction 2 — Feature-Dimension Reconciliation

### 4.1 Input Vector Reconciliation

The apparent discrepancy between the technical report's reference to "126 rolling features" and the Phase 7 champion model's "150 predictors" is resolved and documented as follows:

$$\mathbf{Total\; Model\; Input\; Dimension:\; 150\; Features}$$

$$\mathbf{126\; Engineered\; Rolling\; Features} + \mathbf{24\; Static\; Telemetry\; Features} = \mathbf{150\; Predictors}$$

### 4.2 Structural Feature Inventory

```
Total Model Predictor Space (150 Features)
├── Operating Settings (3 Features):
│   ├── setting_1
│   ├── setting_2
│   └── setting_3
├── Raw Sensor Measurements (21 Features):
│   └── sensor_1 through sensor_21
└── Engineered Rolling Temporal Cascade (126 Features):
    ├── Rolling Means (63 Features): 21 sensors × 3 temporal windows (w = 5, 10, 20)
    └── Rolling Slopes (63 Features): 21 sensors × 3 temporal windows (w = 5, 10, 20)
```

### 4.3 Pipeline Implementation Confirmation

- In all Phase 8.4 perturbation scripts (`phase8_4_sensor_robustness.py`), feature generation extracts exactly 150 columns in exact alignment with `pipe.feature_names_in_`.
- Under clean inputs, this pipeline reproduces the official Phase 7 test baseline ($\text{RMSE} = 29.091304\text{ c}$) to machine precision ($< 10^{-12}$).
- The figure 126 refers specifically to the **temporal rolling feature block** affected by dynamic time-series perturbations; 150 is the **total feature dimension** ingested by XGBoost. There is zero dimensional error in code.

---

## 5. Mandatory Correction 3 — Automated Test Terminology

### 5.1 Accurate Test Count Specification

The concluding section of the Phase 8.4 technical report colloquially claimed that the phase passed "117 automated test suites". This phrasing is officially corrected:

$$\mathbf{Accurate\; Testing\; Inventory:}$$
$$\mathbf{117\; Individual\; Automated\; Tests\; Passed\; Across\; 15\; Test\; Files/Suites}$$
$$\mathbf{Zero\; Failures,\; Zero\; Skipped\; Tests\; (Exit\; Status:\; 0)}$$

### 5.2 Breakdown of Test Hierarchy

- **Full Repository Regression Suite:** 15 distinct test files containing 117 individual test functions (`def test_*`).
- **Phase 8.4-Specific Regression Suite:** Exactly 12 tests contained in [`tests/test_phase8_4_sens.py`](file:///c:/Users/soora/Desktop/VANGUARD/tests/test_phase8_4_sens.py), covering artifact immutability, noise tolerance, missingness stability, ranking alignment, freeze monotonicity, drift asymmetry, and fast feature extractor equivalence.
- **Verification Command:** `.\.venv\Scripts\pytest.exe tests/` (117 passed in $49.83\text{ seconds}$).
- **Prohibition:** Future reports must not refer to individual test functions as "test suites".

---

## 6. Mandatory Correction 4 — Retraction of Unsupported Conformal Scaling Claim

### 6.1 Formal Retraction

> [!CAUTION]
> **Retraction of 1.15× Scaling Multiplier:**  
> The assertion in Section 7.4 of the Phase 8.4 Technical Report claiming that *"applying a conservative scaling multiplier ($\alpha_{\text{degraded}} = 1.15 \times \alpha$) to prediction intervals maintains zero late-life miscoverage under degraded telemetry"* is **OFFICIALLY RETRACTED**.

### 6.2 Evidential Classification & Scientific Grounds

- **Evidential Classification:** **CLASS C — Unsupported by Available FD001 Experimental Evidence.**
- **Theoretical Basis for Retraction:**
  1. **Voided Guarantees Under Distribution Shift:** Split conformal prediction guarantees marginal coverage $P(y \in [L, U]) \ge 1 - \alpha$ under the foundational assumption of **exchangeability** between calibration and test data. When sensor telemetry is corrupted (Gaussian noise, packet loss, freeze, drift), the test distribution undergoes covariate shift ($\tilde{P}_X \neq P_X$). Under arbitrary shift, standard conformal coverage guarantees are **mathematically void a priori**.
  2. **Absence of Validation Evidence:** The $1.15\times$ scaling heuristic was not simulated, calibrated, or empirically evaluated in any Phase 8.4 experiment.
  3. **Operational Hazard:** Propagating an arbitrary multiplier as a "safety guarantee" in an aerospace predictive maintenance context introduces hazardous operational complacency. No operational safety guarantee may be inferred without rigorous, out-of-distribution conformal validation.

---

## 7. Scientific Limitations & Interpretation Boundaries

In addition to the specific corrections above, all interpretations of the Phase 8.4 results must adhere to the following permanent research boundaries:

1. **Single Operational Regime (FD001):** NASA C-MAPSS FD001 represents a single sea-level operating condition with a single high-pressure compressor failure mode. Findings regarding sensor noise tolerance and missingness robustness cannot be assumed to transfer to multi-condition datasets (FD002, FD004) without separate stress testing.
2. **Observational Structure of Test vs. Validation:** Validation full trajectories capture continuous physical wear acceleration, whereas test terminal snapshots capture arbitrary cutoffs dominated by early-life overestimation outliers. Performance metrics on these two structures reflect different properties of the prognostic system.
3. **Simulated Telemetry Corruption:** Perturbations (Gaussian noise, Bernoulli packet drops, latch-up freeze) represent stylized mathematical abstractions of true industrial failure modes. Real-world physical degradation may involve non-stationary, correlated, or state-dependent sensor faults.
4. **Status of Operational Recommendations:** Proposed engineering mitigations—such as dual-channel hardware redundancy (`sensor_21`, `sensor_4`), sliding-window stiction detection via zero first differences, and $3\sigma$ clamping guardrails—are **Class B research hypotheses** derived from empirical failure patterns, not validated software implementations.
5. **No Direct Inference of Flight Safety:** Benchmark simulation resilience on C-MAPSS FD001 does not constitute operational flight safety certification. Deployment in airworthiness environments requires hardware-in-the-loop (HIL) testing and FAA/EASA compliant certification architectures.

---

## 8. Integrity and Cryptographic Preservation Record

### 8.1 Multi-Phase Asset Audit Summary

The independent forensic audit verified 76 critical repository assets across all project phases, recorded permanently in [`results/phase8/phase8_4_integrity_reconciliation.csv`](file:///c:/Users/soora/Desktop/VANGUARD/results/phase8/phase8_4_integrity_reconciliation.csv):

| Preservation Category | Audited Count | Checksum Verification Source | Status |
| :--- | :---: | :--- | :---: |
| **Phase 7 Champion Model** | 1 | Authoritative Hash (`9a440c6c...`) | **VERIFIED (0 Mismatches)** |
| **Raw CMAPSS Telemetry** | 3 | Historical Dataset Baseline | **VERIFIED (0 Mismatches)** |
| **Historical Baseline (Phase 1–7)** | 38 | `preservation_manifest_phase7_1_2.csv` | **VERIFIED (0 Mismatches)** |
| **Certified Phase 8.1 Deliverables** | 7 | Phase 8.1 Audit Manifest | **VERIFIED (0 Mismatches)** |
| **Certified Phase 8.2 Deliverables** | 8 | Phase 8.2 Audit Manifest | **VERIFIED (0 Mismatches)** |
| **Certified Phase 8.3 Deliverables** | 8 | Phase 8.3 Audit Manifest | **VERIFIED (0 Mismatches)** |
| **Phase 8.4 Deliverables** | 11 | Phase 8.4 Verification Output | **VERIFIED (0 Mismatches)** |
| **Total Project Assets** | **76** | Authoritative Multi-Phase Manifests | **100% VERIFIED** |

### 8.2 Authoritative Champion SHA-256 Checksum

```
Authoritative File Path: models/phase7/final_xgboost_pipeline.joblib
Authoritative SHA-256:  9a440c6c5c54cb1c9471368869166c0f037b8e121f54fc5551bb60eaa2a1a6ce
Cryptographic Status:   VERIFIED (Bit-for-bit immutable across all Phase 8 evaluations)
```

---

## 9. Addendum Document Control & Verification Outcome

### 9.1 Verification Checklist

- [x] Document control metadata and supplementation statement established.
- [x] Overall Phase 8.4 verdict recorded as **CONDITIONALLY CERTIFIED**.
- [x] Individual gate verdicts recorded (CRIT-8.4.1 to CRIT-8.4.4).
- [x] Dual-population sensor ranking side-by-side comparison presented and explained.
- [x] Early-truncation outlier mechanics (Engines 78, 15, 23, 65) detailed with squared error deltas.
- [x] Feature dimension reconciled: 126 rolling temporal + 24 static = 150 model predictors.
- [x] Test terminology corrected: 117 individual automated tests across 15 test files/suites, with zero failures and zero skipped tests.
- [x] 1.15× conformal multiplier explicitly retracted and classified as Class C unsupported.
- [x] Evidential classification of operational safeguards (Class B vs Class C) documented.
- [x] Scientific limitations and interpretation boundaries fully articulated.
- [x] Integrity record confirms 76/76 assets verified, zero mismatches, champion immutable.

### 9.2 Addendum Deliverable & Verification Record

```
Addendum File Path:    reports/phase8/phase8_4_documentation_addendum_v1.md
Verification Record:   reports/phase8/phase8_4_addendum_verification_v1.txt
Authoritative SHA-256: Certified in reports/phase8/phase8_4_addendum_verification_v1.txt
Cryptographic Status:  Addendum kept free of self-referential digest; verified via independent record
```

---

## 10. Final Closure Preparation Transmittal

**Phase 8.4 Documentation Addendum: VERIFIED**  
**Phase 8.4 Overall Status: CONDITIONALLY CERTIFIED — DOCUMENTATION RECONCILIATION COMPLETE; AWAITING PROJECT OWNER'S FINAL CLOSURE CONFIRMATION.**

*In strict accordance with experimental governance, Phase 8.4 is not declared formally closed on behalf of the project owner, and no execution of Phase 8.5 will occur until explicit authorization is received.*
