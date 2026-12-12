# VANGUARD Phase 8.6 — Project Owner Decision Record
## Decision B8: Exploratory Diagnostic Gates (FSR10 & RAIR Operational Disposition)

**Decision Record ID:** `DEC-8.6-B8-v1`  
**Decision Reference:** Category B Methodological Decision B8  
**Approved Classification:** **Exploratory Diagnostic (FSR10) & Descriptive Sensitivity (RAIR) Metrics**  
**Governing Document:** [`reports/phase8/phase8_6/phase8_6_research_protocol_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_research_protocol_v1.md)  
**Decision Register:** [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v11.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v11.md)  
**Decision Tracker:** [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v9.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v9.md)  
**Related Correction Notice:** [`reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md) (`CORR-8.6-EPIST-001`)  
**Date of Determination:** November 17, 2026 (2026-11-17)  
**Approval Source:** Project Owner explicit approval communicated in conversation session  
**Digital Signature:** Not claimed  
**Execution Authorization:** NOT GRANTED (Protocol design and governance review only)  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

---

## 1. Project Owner Determination

The Project Owner has formally reviewed the proposed exploratory diagnostic metrics and gating framework for Phase 8.6 and has approved Decision B8:

```
========================================================================================
                          PROJECT OWNER OFFICIAL DETERMINATION
========================================================================================
Decision ID:             Decision B8
Decision Area:           Exploratory Diagnostic Gates & Loss Sensitivity Metrics
Status:                  OWNER APPROVED
Approval Date:           November 17, 2026 (2026-11-17)
FSR10 Status:            Exploratory Diagnostic Metric Only (NO pass/fail gate)
RAIR Status:             Descriptive Sensitivity Metric Only (NO pass/fail gate)
New Acceptance Gates:    NONE (Zero new acceptance gates created)
Preregistration Status:  Phase 8.0 preregistration remains strictly unchanged
Historical Proposals:    Draft CRIT-8.6.4 (FSR10 gate) and CRIT-8.6.5 (RAIR gate) are
                         formally rejected and superseded
Execution Authorization: NOT GRANTED (Planning and protocol definition phase only)
Milestone Status:        PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW
========================================================================================
```

---

## 2. Binding Metric Determinations

### 2.1 False-Safe Rate at 10 Cycles ($\text{FSR}_{10}$) Determination

1. **Exploratory Diagnostic Status:**  
   $\text{FSR}_{10}$ is formally retained as an **exploratory diagnostic metric only**.
2. **Prohibition of Acceptance Gate:**  
   No new pass/fail acceptance gate or threshold is introduced for $\text{FSR}_{10}$. Early working draft proposals suggesting a strict zero-tolerance gate (such as draft `CRIT-8.6.4: FSR(h=10) = 0.0%`) are **formally rejected and superseded**.
3. **Prohibition of Confirmatory Descriptor:**  
   $\text{FSR}_{10}$ must **NOT** be described, cited, or reported as an approved confirmatory gate, confirmatory criterion, or formal airworthiness dispatch hurdle.
4. **Mandatory Reporting Requirements:**  
   Whenever $\text{FSR}_{10}$ is reported in Phase 8.6 diagnostic outputs, the following elements must be explicitly and transparently published:
   - **Observed Event Count ($k$):** The number of critical engines displaying false-safe dangerous overestimation.
   - **Applicable Denominator ($N$ or $n$):** The total number of observations in the evaluated critical cohort ($N = 7$ for the official test terminal snapshots in Stage 1 where $y_i \le 10\text{ cycles}$; $n = 17$ for sequential engine-cycles in Stage 1 where $y_{i,t} \le 10\text{ cycles}$ if evaluated).
   - **Observed Rate:** The observed proportion $k / N$ (or $k / n$).
   - **Finite-Sample Uncertainty:** Exact binomial (Clopper–Pearson) confidence intervals, transparently noting the wide confidence intervals inherent in small sample sizes (e.g., $N=7$).
5. **Mathematical Definition & Population:**
   $$\text{FSR}_{10} = \frac{\sum_{i \in \mathcal{P}_{10}} \mathbb{I}(y_i \le 10 \;\land\; \hat{y}_i > 10)}{\sum_{i \in \mathcal{P}_{10}} \mathbb{I}(y_i \le 10)} = \frac{k_{10}}{N_{10}}$$
   Where:
   - $\mathcal{P}_{10}$ represents the evaluation population conditioned strictly on engines with actual remaining useful life $y_i \le 10\text{ cycles}$.
   - For terminal evaluation: $N_{10} = 7\text{ engines}$.
   - For sequential evaluation: $n_{10} = 17\text{ engine-cycles}$.

---

### 2.2 Relative Asymmetric Inflation Ratio ($\text{RAIR}$) Determination

1. **Descriptive Sensitivity Status:**  
   The Relative Asymmetric Inflation Ratio ($\text{RAIR}$) is formally retained as a **descriptive sensitivity metric only**, serving to assess the relative composition of asymmetric penalty inflation compared to a standard symmetric baseline.
2. **Removal of Unapproved Acceptance Gate:**  
   Any working draft proposal establishing an acceptance gate or numerical pass/fail ceiling on $\text{RAIR}$ (specifically draft `CRIT-8.6.5: RAIR_{2,5:1} \le 3.50`) is **formally removed and superseded**.
3. **Prohibition of New Thresholds:**  
   No new pass/fail threshold, tolerance ceiling, or gating criterion shall be created for $\text{RAIR}$.
4. **Preservation of Approved Loss Benchmark (Decision B5):**  
   Decision B8 preserves the approved Decision B5 linear asymmetric loss function $L_\kappa(e)$ and heuristic penalty ratios ($\kappa = 5:1$ primary; $\kappa \in \{2:1, 10:1\}$ sensitivity). Primary evaluations of asymmetric penalty must be reported directly via mean asymmetric loss $\overline{L}_\kappa(H)$ alongside mean absolute error ($\text{MAE}$).
5. **Descriptive Purpose & Subordination:**  
   $\text{RAIR}$ must **NOT** be used to override, replace, or supersede the primary asymmetric loss results. It remains purely an auxiliary, descriptive diagnostic measure of directional error distribution.
6. **Mathematical Definition & Edge-Case Zero Handling:**  
   To prevent undefined mathematical operations in edge cases where mean absolute error is zero, $\text{RAIR}$ is formally defined with mandatory `NA` reporting:
   $$\text{RAIR}_{p,\kappa}(\mathcal{P}) = \begin{cases} \frac{\overline{L}_{p,\kappa}(\mathcal{P})}{\overline{L}_{p,1.0}(\mathcal{P})}, & \text{if } \overline{L}_{p,1.0}(\mathcal{P}) > 0 \\ \text{NA}, & \text{if } \overline{L}_{p,1.0}(\mathcal{P}) = 0 \end{cases}$$
   Where $\overline{L}_{p,1.0}(\mathcal{P})$ is the symmetric baseline loss (identically $\text{MAE}$ under linear $L_1$).

---

### 2.3 Policy on New Acceptance Gates

```
========================================================================================
                          FORMAL GATE INVENTORY CONFIRMATION
========================================================================================
Preregistered Phase 8.0 Criteria:    PRESERVED UNCHANGED (Byte-for-byte)
CRIT-8.6.1 (DOR15 on H3):            GOVERNED BY DECISION B1 (Strict <= 6.0000%)
CRIT-8.6.2 (Coverage on H3):         PRESERVED AS PREREGISTERED
CRIT-8.6.3 (NASA Penalty Ranking):   UNRESOLVED (Pending Decision B9)
Draft CRIT-8.6.4 (FSR10 Gate):       FORMALLY REJECTED / NON-GATE EXPLORATORY ONLY
Draft CRIT-8.6.5 (RAIR Gate):        FORMALLY REJECTED / NON-GATE DESCRIPTIVE ONLY
New Acceptance Gates Created:        NONE (0)
========================================================================================
```

**Explicit Policy:** No new acceptance gates, hurdle rates, or go/no-go thresholds are introduced under Decision B8. Phase 8.6 protocol gating is strictly limited to preregistered Phase 8.0 criteria as reconciled by approved Project Owner decisions (Decisions B1 through B7).

---

## 3. Governance Boundaries & Methodological Alignment

Decision B8 operates in complete alignment with all previously approved Project Owner determinations and research governance mandates:

1. **Preservation of Phase 8.0 Preregistration:**  
   The frozen Phase 8.0 acceptance criteria document ([`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md)) remains byte-for-byte unmodified (SHA-256: `f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c`).
2. **Alignment with Decision B1 (`DEC-8.6-B1-v1`):**  
   Strict interpretation of `CRIT-8.6.1`: $\text{DOR}_{15}(y \le 50) \le 6.0000\%$, permitting at most 1 engine of 33 ($3.0303\%$). Exactly 2 engines ($6.0606\%$) fails.
3. **Alignment with Decision B2 (`DEC-8.6-B2-v1`):**  
   Horizon H3 ($y \le 50$, $N=33$) is the Primary Retrospective Diagnostic Horizon; Horizon H2 ($y \le 30$, $N=25$) is Secondary.
4. **Alignment with Decision B3 (`DEC-8.6-B3-v1` & `ADD-8.6-CI-H2-001`):**  
   Horizon H2 is the Secondary Retrospective Near-Failure Horizon with an approved one-sided 95% Clopper–Pearson upper confidence bound convention ($U \approx 11.29\%$).
5. **Alignment with Decision B4 (`DEC-8.6-B4-v1`):**  
   Severe overestimation grid: Primary $\tau = 15\text{ cycles}$; Sensitivity $\tau \in \{30, 50\text{ cycles}\}$; strict inequality $\hat{y}_i - y_i > \tau$.
6. **Alignment with Decision B5 (`DEC-8.6-B5-v1`):**  
   Asymmetric loss framework: Primary $\kappa = 5:1$; Sensitivity $\kappa \in \{2:1, 10:1\}$; Linear Asymmetric Absolute Loss $L_\kappa(e) = \kappa|e|$ for $e > 0$ and $|e|$ for $e \le 0$; heuristic non-economic research penalty weights.
7. **Alignment with Decision B6 (`DEC-8.6-B6-v1`):**  
   Sequential estimand primacy: Primary Engine-Weighted ($\hat{\theta}_{\text{engine}}$); Secondary Cycle-Weighted ($\hat{\theta}_{\text{cycle}}$); engine-clustered bootstrapping; Decision B10 CI method and random seed reserved.
8. **Alignment with Decision B7 (`DEC-8.6-B7-v1` & `ADD-8.6-EPIST-001`):**  
   Mandatory epistemic classification: **Retrospective Diagnostic / Failure-Risk Evaluation**. Confirmatory claims and untouched cohort claims remain strictly prohibited.
9. **Traceable Correction of Addendum Inconsistency (`CORR-8.6-EPIST-001`):**  
   The version-history and register tracking inconsistency in Addendum `ADD-8.6-EPIST-001` is formally documented and resolved via [`reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_epistemic_addendum_correction_notice.md), preserving `ADD-8.6-EPIST-001` unedited byte-for-byte.

---

## 4. Preservation of Protected Assets & Execution Embargo

1. **Designated Protected Assets:**  
   Byte-for-byte cryptographic integrity confirmed across all six designated protected assets (`final_xgboost_pipeline.joblib`, `phase8_2_conformal_calibrator.joblib`, `train_FD001.txt`, `test_FD001.txt`, `RUL_FD001.txt`, and `phase8_5_sealed_test_predictions.csv`).
2. **Execution Embargo Active:**  
   Zero experimental code implementation, zero model inference, zero prediction generation, zero model retraining, and zero recalibration occurred during this governance operation.
3. **Inactive Status of Phase 9:**  
   Phase 9 remains strictly inactive. Out-of-distribution transfer evaluations on C-MAPSS FD003 are reserved for future work and require independent authorization.
4. **Milestone Status:**  
   `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`. Implementation and experimental execution remain strictly unauthorized pending Project Owner determination on the remaining unresolved Category B decisions (Decisions B9 and B10) and full protocol sign-off.
