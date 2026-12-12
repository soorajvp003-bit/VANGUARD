# VANGUARD Phase 8.6 — Project Owner Decision Record
## Decision B6: Sequential Estimand Primacy, Dual-Reporting Standard, & Clustered Uncertainty Methodology

**Decision Record ID:** `DEC-8.6-B6-v1`  
**Decision Reference:** Category B Methodological Decision B6  
**Target Evaluation:** Sequential Trajectory Evaluation ($N_{\text{total}} = 13,096\text{ flight cycles}$ across $N = 100\text{ engines}$)  
**Primary Sequential Estimand:** Engine-Weighted Estimand ($\hat{\theta}_{\text{engine}}$)  
**Secondary Sequential Estimand:** Cycle-Weighted Estimand ($\hat{\theta}_{\text{cycle}}$)  
**Reporting Requirement:** Mandatory Dual Reporting; estimands reported separately and never conflated  
**Uncertainty Methodology:** Engine-Clustered Bootstrapping (Resampling physical engine clusters with replacement)  
**Unresolved Delegation:** Bootstrap CI construction (Percentile vs. BCa) and random seed remain governed by Decision B10  
**Governing Document:** [`reports/phase8/phase8_6/phase8_6_research_protocol_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_research_protocol_v1.md)  
**Decision Register:** [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v9.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v9.md)  
**Date of Determination:** November 17, 2026 (2026-11-17)  
**Approval Source:** Project Owner approval conveyed in conversation session  
**Digital Signature:** Not claimed  
**Execution Authorization:** NOT GRANTED (Protocol design and governance review only)  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

---

## 1. Project Owner Determination

The Project Owner has formally reviewed the methodological specification for sequential trajectory evaluation and has approved Decision B6:

```
========================================================================================
                          PROJECT OWNER OFFICIAL DETERMINATION
========================================================================================
Decision ID:             Decision B6
Decision Area:           Sequential Estimand Primacy & Clustered Uncertainty Methodology
Status:                  OWNER APPROVED
Approval Date:           November 17, 2026 (2026-11-17)
Primary Estimand:        Engine-Weighted Estimand (θ̂_engine)
Secondary Estimand:      Cycle-Weighted Estimand (θ̂_cycle)
Reporting Standard:      Both estimands must be reported separately; never conflated
Uncertainty Method:      Engine-Clustered Bootstrapping (Resampling engine IDs as units)
Autocorrelation Rule:    Individual cycles must NOT be treated as independent units
Delegation Notice:       Bootstrap CI method (Percentile vs BCa) and seed belong strictly
                         to Decision B10 (UNRESOLVED / PENDING OWNER DETERMINATION)
Terminal Horizons:       H3 (y <= 50, N = 33) remains primary terminal diagnostic horizon;
                         H2 (y <= 30, N = 25) remains secondary terminal diagnostic horizon
Population Separation:   Sequential trajectory evaluation is separate from terminal snapshot
Epistemic Status:        Phase 8.6 remains a Retrospective Diagnostic Evaluation
Execution Authorization: NOT GRANTED (Planning and protocol definition phase only)
========================================================================================
```

---

## 2. Estimand Definitions & Mathematical Formulations

In sequential trajectory evaluation, flight-record lengths vary substantially across the test fleet, ranging from $T_{\min} = 31\text{ cycles}$ to $T_{\max} = 303\text{ cycles}$ (mean $\bar{T} = 130.96\text{ cycles}$, total $N_{\text{total}} = 13,096\text{ cycles}$ across $N = 100\text{ engines}$). To prevent aggregation ambiguity, two distinct estimands are formally defined:

### 2.1 Primary Estimand: Engine-Weighted Estimand ($\hat{\theta}_{\text{engine}}$)
The engine-weighted estimand evaluates the expected performance per engine asset:
1. **Per-Engine Calculation:** Calculate the relevant sequential metric (e.g., error rate, mean error, or asymmetric loss) separately for each eligible engine $i$:
   $$\hat{\theta}_i = \frac{1}{T_i} \sum_{t=1}^{T_i} m(e_{i,t})$$
   where $m(e_{i,t})$ is the metric loss or indicator function evaluated at cycle $t$ of engine $i$.
2. **Fleet Aggregation:** Aggregate engine-level results by taking the unweighted arithmetic mean across all eligible engines:
   $$\hat{\theta}_{\text{engine}} = \frac{1}{N} \sum_{i=1}^N \hat{\theta}_i = \frac{1}{N} \sum_{i=1}^N \left( \frac{1}{T_i} \sum_{t=1}^{T_i} m(e_{i,t}) \right)$$
3. **Weighting Mechanism:** Every physical engine receives identical weight ($1/N = 1/100 = 1.0\%$), regardless of its trajectory length.

### 2.2 Secondary Estimand: Cycle-Weighted Estimand ($\hat{\theta}_{\text{cycle}}$)
The cycle-weighted estimand evaluates the aggregate performance across all airborne flight hours:
1. **Observation Pooling:** Pool all eligible engine-cycle observations across the fleet into a single aggregate dataset $\mathcal{D}_{\text{pool}} = \{(i, t) \mid i \in \{1,\dots,N\}, t \in \{1,\dots,T_i\}\}$.
2. **Pooled Calculation:** Calculate the corresponding metric over the pooled observations:
   $$\hat{\theta}_{\text{cycle}} = \frac{1}{\sum_{i=1}^N T_i} \sum_{i=1}^N \sum_{t=1}^{T_i} m(e_{i,t}) = \frac{1}{N_{\text{total}}} \sum_{i=1}^N \sum_{t=1}^{T_i} m(e_{i,t})$$
3. **Weighting Mechanism:** Every individual flight cycle receives identical weight ($1/13,096$). Consequently, engines with longer operating trajectories contribute proportionally more weight ($T_i / N_{\text{total}}$) to the fleet summary.

> [!CAUTION]
> **Prohibition Against Conflation:**  
> The engine-weighted and cycle-weighted estimands represent fundamentally different operational questions. They **shall never** be conflated, combined into an ad-hoc hybrid, or substituted for one another. All Phase 8.6 sequential evaluation tables must report both estimands in dedicated columns.

---

## 3. Statistical Rationale & Clustered Uncertainty Principle

### 3.1 Methodological Primacy of the Engine-Weighted Estimand
* **Fleet Asset Decision Primacy:** In commercial aviation predictive maintenance, dispatch, line maintenance, and overhaul decisions are made on discrete engine assets, not detached individual flight cycles.
* **Skew Resistance:** If a model performs poorly on short, rapidly failing trajectories ($T_i \approx 31$) but performs well on long, slow-degrading trajectories ($T_i \approx 303$), a cycle-weighted summary will heavily dilute the critical failure tracking signal. Engine-weighting ensures that every powerplant contributes equally to safety verification.
* **Role of the Cycle-Weighted Estimand:** The cycle-weighted estimand remains valuable as a secondary observation-level performance summary reflecting cumulative flight-hour exposure.

### 3.2 Engine-Clustered Uncertainty Methodology
* **Severe Autocorrelation Prohibition:** Flight cycles belonging to the same engine trajectory exhibit high temporal dependence, shared manufacturing variations, and autocorrelated sensor drift. **Treating individual engine-cycle observations as independent experimental units is strictly prohibited.**
* **Clustering Mechanism:** For uncertainty estimation (confidence intervals and standard errors), resampling must be performed at the **engine unit level** ($\text{Engine ID} \in \{1, \dots, N\}$):
  1. Draw a bootstrap sample of $N$ engine IDs with replacement: $\{i_1^*, i_2^*, \dots, i_N^*\}$.
  2. For each sampled engine ID, include its complete trajectory intact: $\{(i_k^*, t) \mid t \in \{1, \dots, T_{i_k^*}\}\}$.
  3. Recompute both $\hat{\theta}_{\text{engine}}^*$ and $\hat{\theta}_{\text{cycle}}^*$ on the resampled cluster dataset.
* **Reservation for Decision B10:** Decision B6 approves the engine-clustering structure. The specific bootstrap confidence interval construction (Empirical Percentile vs. Bias-Corrected and Accelerated / BCa) and the fixed pseudorandom seed are **NOT** finalized under Decision B6; they remain strictly governed by **Decision B10 (UNRESOLVED / PENDING OWNER DETERMINATION)**.

---

## 4. Evaluation Scope & Population Separation

1. **Population Separation:** Sequential trajectory evaluation ($N=100\text{ engines}$, $13,096\text{ cycles}$) evaluates dynamic temporal tracking across full operational profiles. It is strictly segregated from terminal snapshot evaluations.
2. **Terminal Snapshot Evaluation Horizons:**
   - **Horizon H3 ($y \le 50\text{ cycles}$, $N = 33\text{ engines}$):** Primary terminal retrospective diagnostic horizon (governs `CRIT-8.6.1` $\text{DOR}_{15}(H3) \le 6.0000\%$, permitting $\le 1$ engine).
   - **Horizon H2 ($y \le 30\text{ cycles}$, $N = 25\text{ engines}$):** Secondary terminal retrospective near-failure diagnostic horizon (governs `CRIT-8.6.2` $\text{UBBF}_{0.95}$, one-sided 95% CP bound $11.29\%$).
3. **Epistemic Qualification:** Because NASA C-MAPSS FD001 test labels were unblinded during Phase 8.5, Phase 8.6 is strictly classified as a **Retrospective Diagnostic Evaluation**, not independent confirmatory or test-set validation.

---

## 5. Governance Constraints & Integrity Checklist

| Integrity Item | Status | Verification Note |
| :--- | :---: | :--- |
| Primary Estimand Standard | **APPROVED** | Engine-weighted ($\hat{\theta}_{\text{engine}}$) is primary |
| Secondary Estimand Standard | **APPROVED** | Cycle-weighted ($\hat{\theta}_{\text{cycle}}$) is secondary |
| Mandatory Dual Reporting | **ENFORCED** | Both estimands reported separately; no substitution |
| Clustered Bootstrap Principle | **APPROVED** | Engine ID clustering; cycles not independent |
| B10 Unresolved Reservation | **RESERVED** | CI method and random seed remain under Decision B10 |
| Terminal Horizons Preserved | **VERIFIED** | H3 ($N=33$) primary terminal; H2 ($N=25$) secondary terminal |
| Epistemic Classification | **VERIFIED** | Retrospective Diagnostic Evaluation |
| Phase 8.0 Baseline Unmodified | **VERIFIED** | `f9b5bc0e...` preserved byte-for-byte |
| Execution Embargo Active | **VERIFIED** | Protocol definition only; zero execution |
