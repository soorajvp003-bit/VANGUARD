# VANGUARD Phase 8.6 — Project Owner Decision Record
## Decision B5: Asymmetric Loss Function Definition, Penalty Ratios, & Methodological Qualifications

**Decision Record ID:** `DEC-8.6-B5-v1`  
**Decision Reference:** Category B Methodological Decision B5  
**Target Metric:** Asymmetric Absolute Loss Function $L_\kappa(e)$ & Cohort Mean Loss $\bar{L}_\kappa(H)$  
**Primary Penalty Ratio:** $\kappa = 5:1$  
**Sensitivity Ratios:** $\kappa_1 = 2:1$, $\kappa_2 = 10:1$  
**Target Horizons:** Primary Horizon H3 ($y \le 50\text{ cycles}$, $N = 33$), Secondary Horizon H2 ($y \le 30\text{ cycles}$, $N = 25$)  
**Governing Document:** [`reports/phase8/phase8_6/phase8_6_research_protocol_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_research_protocol_v1.md)  
**Decision Register:** [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v8.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v8.md)  
**Date of Determination:** November 17, 2026 (2026-11-17)  
**Approval Source:** Project Owner approval conveyed in conversation session  
**Digital Signature:** Not claimed  
**Execution Authorization:** NOT GRANTED (Protocol design and governance review only)  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

---

## 1. Project Owner Determination

The Project Owner has formally reviewed the methodological specification for asymmetric loss evaluation and has approved Decision B5:

```
========================================================================================
                          PROJECT OWNER OFFICIAL DETERMINATION
========================================================================================
Decision ID:             Decision B5
Decision Area:           Asymmetric Loss Penalty Ratios, Function Form, & Qualifications
Status:                  OWNER APPROVED
Approval Date:           November 17, 2026 (2026-11-17)
Primary Penalty Ratio:   κ = 5:1 (5.0x penalty for overestimation vs underestimation)
Sensitivity Ratio 1:     κ = 2:1 (Moderate asymmetry)
Sensitivity Ratio 2:     κ = 10:1 (Severe risk-averse asymmetry)
Approved Loss Form:      Linear Asymmetric Absolute Loss: L_κ(e)
Sign Convention:         e = predicted_RUL - actual_RUL = ŷ - y
                         e > 0: Overestimation (Dangerous late call; penalized by κ)
                         e <= 0: Underestimation (Conservative early call; weight 1.0)
Primary Horizon:         Horizon H3 (RUL y <= 50 cycles, N = 33 engines)
Secondary Horizon:       Horizon H2 (RUL y <= 30 cycles, N = 25 engines)
Reporting Mandate:       Primary κ = 5:1 reported separately from sensitivity ratios;
                         sensitivity shall NOT replace or override primary benchmark.
Epistemic Qualification: Heuristic research weights; NOT empirical airline costs,
                         NOT validated safety-risk ratios, NOT an industry standard.
Execution Authorization: NOT GRANTED (Planning and protocol definition phase only)
========================================================================================
```

---

## 2. Approved Loss Function & Mathematical Sign Convention

### 2.1 Prediction Error Sign Convention
The prediction error is consistently defined across all VANGUARD Phase 8.6 protocol and audit documents as:

$$e = \hat{y} - y = \text{predicted\_RUL} - \text{actual\_RUL}$$

Where:
* $\hat{y}$ is the predicted remaining useful life.
* $y$ is the ground-truth remaining useful life.
* **Positive Error ($e > 0$):** Represents **overestimation**. The system predicts the engine has more operational life remaining than it actually possesses. This constitutes dangerous late maintenance deferral, exposing the asset to unscheduled in-flight failure.
* **Non-Positive Error ($e \le 0$):** Represents **underestimation** (or exact prediction). The system predicts the engine is closer to failure than it genuinely is. This constitutes conservative early removal for depot inspection.

### 2.2 Approved Linear Asymmetric Absolute Loss Function
The Project Owner has approved the **Linear Asymmetric Absolute Loss Function** $L_\kappa(e)$:

$$L_\kappa(e) = \begin{cases} 
\kappa \times |e|, & \text{when } e > 0 \quad (\text{Overestimation}) \\ 
|e|, & \text{when } e \le 0 \quad (\text{Underestimation / Exact}) 
\end{cases}$$

Equivalently, in terms of positive and negative error decompositions $e^+ = \max(0, \hat{y} - y)$ and $e^- = \max(0, y - \hat{y})$:

$$L_\kappa(e) = \kappa \cdot e^+ + 1.0 \cdot e^-$$

### 2.3 Cohort Mean Asymmetric Loss
For any defined evaluation cohort or horizon $H$ (with denominator $|H|$):

$$\bar{L}_\kappa(H) = \frac{1}{|H|} \sum_{i \in H} L_\kappa(e_i) = \frac{1}{|H|} \sum_{i \in H} \left[ \kappa \cdot \max(0, \hat{y}_i - y_i) + 1.0 \cdot \max(0, y_i - \hat{y}_i) \right]$$

* **Direct Cycle Units:** Because $L_\kappa(e)$ uses $p=1$ (linear absolute error), $\bar{L}_\kappa(H)$ is expressed directly in **effective penalty cycle units**, preventing extreme squared outliers from artificially dominating the loss profile while preserving direct operational interpretability.
* **Uncertainty Method:** Engine-level clustered bootstrapping ($B=2,000$ resamples) for sequential trajectory evaluations; exact/bootstrap bounds for discrete terminal cohorts.

---

## 3. Mandatory Methodological & Epistemic Qualifications

To maintain scientific integrity and prevent unjustified commercial or airworthiness claims, the protocol mandates the following qualifications:

> [!WARNING]
> **Heuristic Research Weights — Non-Economic Qualification:**  
> The penalty ratios ($\kappa = 5:1$, $\kappa = 2:1$, and $\kappa = 10:1$) are **heuristic research weights** selected to model directional loss asymmetry in predictive maintenance research.
> 1. They are **NOT** empirically estimated aviation maintenance costs.
> 2. They are **NOT** validated safety-risk ratios derived from formal aviation hazard logs or FAA/EASA airworthiness directives.
> 3. They do **NOT** represent evidence of actual operational economic loss or airline fleet expenditure.
> 4. No claim shall be made that the selected ratios represent an established or certified industry standard.

### 3.1 Reporting Hierarchy & Sensitivity Isolation
* **Primary Benchmark ($\kappa = 5:1$):**  
  $\kappa = 5:1$ serves as the authoritative primary asymmetric loss benchmark for Phase 8.6 diagnostic reporting.
* **Sensitivity Evaluations ($\kappa = 2:1$ and $\kappa = 10:1$):**  
  - $\kappa = 2:1$ models moderate asymmetry (twice the penalty for late calls).
  - $\kappa = 10:1$ models highly conservative, risk-averse operation (tenfold penalty for late calls).
  - Results for $\kappa = 2:1$ and $\kappa = 10:1$ must be reported in dedicated sensitivity tables.
  - Sensitivity results **shall NOT** replace, supersede, or override the primary $\kappa = 5:1$ benchmark in any summary or concluding diagnostic determination.
* **No New Acceptance Thresholds or Gates:**  
  Decision B5 authorizes the calculation and reporting of asymmetric loss. It does **NOT** introduce any numerical acceptance gate or passing threshold on $\bar{L}_\kappa$. (The Relative Asymmetric Inflation Ratio $\text{RAIR}$ remains a descriptive metric only, per Decision B8).

---

## 4. Evaluation Scope & Horizon Hierarchy

1. **Horizon H3 ($y \le 50\text{ cycles}$, $N = 33\text{ engines}$):**  
   Primary Retrospective Diagnostic Evaluation Horizon. Evaluates asymmetric loss across all late-life engines (Stages 1–3).
2. **Horizon H2 ($y \le 30\text{ cycles}$, $N = 25\text{ engines}$):**  
   Secondary Retrospective Near-Failure Diagnostic Horizon. Evaluates near-failure asymmetric loss (Stages 1–2).
3. **Full Fleet Population ($N = 100\text{ engines}$, $N_{\text{total}} = 13,096\text{ flight cycles}$):**  
   Evaluates full-life fleet-wide asymmetric loss under both cycle-weighted and engine-weighted estimands.
4. **Epistemic Classification:**  
   Because NASA C-MAPSS FD001 test labels were unblinded during Phase 8.5 fine-grained life-stage evaluations, Phase 8.6 is strictly classified as a retrospective diagnostic evaluation.

---

## 5. Governance Constraints & Integrity Checklist

| Integrity Item | Status | Verification Note |
| :--- | :---: | :--- |
| Sign Convention Consistency | **VERIFIED** | $e = \hat{y} - y$; positive $e$ is dangerous overestimation |
| Linear Absolute Formulation | **APPROVED** | $L_\kappa(e) = \kappa \cdot |e|$ for $e > 0$; $|e|$ for $e \le 0$ |
| Primary Ratio Standard | **APPROVED** | $\kappa = 5:1$ |
| Sensitivity Ratio Grid | **APPROVED** | $\kappa \in \{2:1, 10:1\}$ reported separately |
| Non-Replacement Mandate | **ENFORCED** | Sensitivity does not replace primary benchmark |
| Non-Economic Qualification | **ENFORCED** | Explicitly flagged as heuristic research weights |
| No New Gates Introduced | **ENFORCED** | Descriptive metric only; no unapproved gating |
| Phase 8.0 Baseline Unmodified | **VERIFIED** | `f9b5bc0e...` preserved byte-for-byte |
| Execution Embargo Active | **VERIFIED** | Protocol definition only; zero execution |
