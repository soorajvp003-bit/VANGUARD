# VANGUARD Phase 8.6 — Project Owner Decision Record
## Decision B9 (Revision v2): CRIT-8.6.3 NASA Penalty-Engine Ranking Standard

**Decision Record ID:** `DEC-8.6-B9-v2`  
**Supersedes:** `DEC-8.6-B9-v1` (Dated 2026-11-17; preserved unedited in repository)  
**Reconciliation Reference:** [`reports/phase8/phase8_6/phase8_6_b9_reconciliation_record_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_b9_reconciliation_record_v1.md) (`REC-8.6-B9-001`)  
**Decision Reference:** Category B Methodological Decision B9  
**Decision Area:** `CRIT-8.6.3 — NASA Penalty-Engine Ranking Standard`  
**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Approved Standard:** **Option B — Cumulative Sequential NASA Penalty Ranking**  
**Governing Document:** [`reports/phase8/phase8_6/phase8_6_research_protocol_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_research_protocol_v1.md)  
**Decision Register:** [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v13.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v13.md)  
**Decision Tracker:** [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v11.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v11.md)  
**Date of Original Determination:** November 17, 2026 (2026-11-17)  
**Date of Reconciled Record:** November 18, 2026 (2026-11-18)  
**Approval Source:** Project Owner explicit approval communicated in conversation session  
**Digital Signature:** Not claimed  
**Execution Authorization:** NOT GRANTED (Protocol design and governance review only)  
**Execution Embargo:** STRICTLY ACTIVE  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

---

## 1. Project Owner Official Determination

The Project Owner has formally reviewed the candidate ranking standards for preregistered forensic criterion `CRIT-8.6.3` and has approved Decision B9:

```
========================================================================================
                          PROJECT OWNER OFFICIAL DETERMINATION (B9)
========================================================================================
Decision ID:             Decision B9 (DEC-8.6-B9-v2)
Decision Area:           CRIT-8.6.3 NASA Penalty-Engine Ranking Standard
Status:                  OWNER APPROVED
Approval Date:           November 17, 2026 (2026-11-17)
Reconciliation Date:     November 18, 2026 (2026-11-18; via REC-8.6-B9-001)
Approved Standard:       Option B — Cumulative Sequential NASA Penalty Ranking
Primary Population:      Eligible sequential engine-cycle observations (N = 100 engines,
                         n = 13,096 sequential engine-cycle observations; zero exclusions)
Cumulative Score:        Sum of official NASA penalty scores across eligible observations
Audit Requirement:       Mandatory cycle-by-cycle trajectory audit for top-3 engines
Alternative Standards:   Option A (Terminal Snapshot) and Option C (Mean Sequential)
                         are relegated to secondary descriptive sensitivity comparisons
Tie-Breaking Status:     No tie-breaking rule established or approved by Owner;
                         boundary ties strictly escalated to Owner for determination
Gate Status:             NO new acceptance criteria or gates created
Preregistration Status:  Phase 8.0 preregistration remains strictly unchanged
Execution Authorization: NOT GRANTED (Planning and protocol definition phase only)
Milestone Status:        PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW
========================================================================================
```

---

## 2. Binding Methodological Determination

### 2.1 Primary Ranking Estimand Formulation
For engine $i$, the cumulative sequential NASA benchmark penalty $S_i^{\text{cum}}$ is formally defined as:

$$S_i^{\text{cum}} = \sum_{t \in T_i} s(e_{i,t})$$

Where:
- $T_i$ represents the set of eligible sequential observations for engine $i$, as defined by the approved Phase 8.6 protocol (encompassing the sequential engine operating trajectories up to the terminal censoring point; individual trajectory lengths range from $31$ to $303$ engine operating cycles, pooling to $n = 13,096\text{ sequential engine-cycle observations}$ across $N = 100\text{ engines}$).
- $e_{i,t} = \hat{y}_{i,t} - y_{i,t}$ is the prediction residual at observation $t$ (predicted RUL minus actual RUL).
- $s(\cdot)$ is the official exponential NASA C-MAPSS benchmark scoring function:
  $$s(e) = \begin{cases} 
  \exp\left(-\frac{e}{13}\right) - 1, & e < 0 \quad (\text{Underestimation}) \\ 
  \exp\left(\frac{e}{10}\right) - 1, & e \ge 0 \quad (\text{Overestimation}) 
  \end{cases}$$

The exact NASA scoring function, residual sign convention ($e = \hat{y} - y$), observation eligibility rules, and established clipping conventions are inherited directly from the established Phase 8.6 protocol and benchmark definition. They are not modified or redefined under Decision B9.

### 2.2 Ranking, Selection, and Forensic Audit
Pursuant to `CRIT-8.6.3`:
1. **Descending Order Ranking:** All $N = 100$ engines in the FD001 test cohort shall be ranked in strictly descending order of their cumulative sequential NASA penalty $S_i^{\text{cum}}$.
2. **Top-3 Outlier Selection:** The three engines with the highest cumulative sequential NASA penalty ($S_{(1)}^{\text{cum}} \ge S_{(2)}^{\text{cum}} \ge S_{(3)}^{\text{cum}}$) shall be selected as the primary outlier cohort.
3. **Cycle-by-Cycle Forensic Audit:** The selected three engines shall undergo a comprehensive, cycle-by-cycle trajectory forensic audit across all available sensor channels and operational features.
4. **Provenance Preservation:** Per-engine cumulative scores $S_i^{\text{cum}}$, observation-level residuals $e_{i,t}$, individual penalties $s(e_{i,t})$, and trajectory lengths $|T_i|$ must be fully preserved in the evaluation audit artifact.
5. **No Substitution:** Terminal-snapshot ranking (Option A) and mean-sequential ranking (Option C) must **not** be substituted for the approved primary Option B ranking.

### 2.3 Role of Alternative Ranking Methods
The non-selected options:
- **Option A (Terminal-Snapshot Ranking):** $S_i^{\text{term}} = s(e_{i, \text{terminal}})$, evaluating only the final censored cycle.
- **Option C (Mean Sequential Ranking):** $\bar{S}_i^{\text{seq}} = \frac{1}{|T_i|} \sum_{t \in T_i} s(e_{i,t})$, normalizing by trajectory length.

These alternatives may be reported purely as secondary descriptive sensitivity comparisons if supported by the finalized protocol. They must not override the primary Option B selection, alter the outlier identification for `CRIT-8.6.3`, or introduce new acceptance gates.

### 2.4 Selection-Boundary Tie Handling Protocol & Explicit Owner Escalation Mandate
The Project Owner explicitly approved Option B (cumulative sequential NASA penalty ranking) without approving a separate tie-breaking rule. Under strict research governance standards, the evaluation team is prohibited from inventing, assuming, or adopting any unapproved tie-breaking rule.

The binding protocol interpretation is formally defined as:
1. **Descending Order Ranking:** All eligible engines in the FD001 test cohort ($N = 100$) shall be ranked by descending cumulative sequential NASA benchmark penalty: $S_i^{\text{cum}} = \sum_{t \in T_i} s(e_{i,t})$.
2. **Unambiguous Selection:** If the cumulative scores at ranks 3 and 4 are strictly unequal ($S_{(3)}^{\text{cum}} > S_{(4)}^{\text{cum}}$), the top three engines ($S_{(1)}^{\text{cum}}, S_{(2)}^{\text{cum}}, S_{(3)}^{\text{cum}}$) are unambiguously selected for the mandatory cycle-by-cycle multi-sensor forensic audit.
3. **No Invented Tie-Breakers:** If an exact numerical tie occurs at the third-place selection boundary ($S_{(3)}^{\text{cum}} == S_{(4)}^{\text{cum}}$, or a multi-way tie involving rank 3), the evaluation team must **not** invent or apply an ad-hoc tie-breaker.
4. **Comprehensive Documentation of Ties:** The evaluation team shall fully document all tied engine IDs, their identical cumulative scores, their constituent trajectory lengths $|T_i|$, and their individual observation-level residuals and penalty components.
5. **Mandatory Project Owner Escalation:** The boundary tie must be formally escalated to the Project Owner for explicit determination before finalizing the three-engine selection for the forensic audit.
6. **Strict Prohibition on Automatic Secondary Criteria:** The evaluation team must **not** automatically resolve selection-boundary ties using ascending or descending engine ID, higher absolute error ($|e|$), lower true RUL ($y$), trajectory length ($|T_i|$), or any other secondary criterion.

**Governance Disclosure:** It is formally recorded that the Project Owner has **not** approved an automatic tie-breaking rule. Any claim that an automatic tie-breaker was approved under Decision B9 is false and invalid.

---

## 3. Methodological Interpretation & Limitations

1. **Trajectory Length Property:**  
   Cumulative ranking measures the total aggregate penalty accumulated across all eligible sequential observations. Consequently, engines with longer observed test trajectories have more cycles during which penalties can accumulate. This is an inherent mathematical property of cumulative summation and must be explicitly disclosed in all audit reports and diagnostic interpretations.
2. **Evidential Scope:**  
   The cumulative ranking identifies the specific engines that generated the largest total benchmark penalty under the defined NASA C-MAPSS FD001 evaluation conditions. It does not establish prospective fleet-wide operational risk, real-world failure probability, or certified airworthiness readiness.

---

## 4. Preservation of Approved Preceding Decisions

Decision B9 operates in complete harmony with all previously approved Project Owner determinations:

1. **Decision B1 (`DEC-8.6-B1-v1`):** Strict interpretation of `CRIT-8.6.1` ($\text{DOR}_{15}(y \le 50) \le 6.0000\%$, permitting at most 1 engine of 33).
2. **Decision B2 (`DEC-8.6-B2-v1`):** Horizon H3 ($y \le 50$, $N=33$) as Primary Retrospective Diagnostic Horizon; Horizon H2 ($y \le 30$, $N=25$) as Secondary Horizon.
3. **Decision B3 (`DEC-8.6-B3-v1` & `ADD-8.6-CI-H2-001`):** Horizon H2 Secondary Retrospective Near-Failure Horizon with approved one-sided 95% Clopper–Pearson upper confidence bound convention ($U \approx 11.29\%$).
4. **Decision B4 (`DEC-8.6-B4-v1`):** Severe overestimation grid: Primary $\tau = 15\text{ cycles}$; Sensitivity $\tau \in \{30, 50\text{ cycles}\}$; strict inequality $\hat{y}_i - y_i > \tau$.
5. **Decision B5 (`DEC-8.6-B5-v1`):** Asymmetric loss framework: Primary $\kappa = 5:1$; Sensitivity $\kappa \in \{2:1, 10:1\}$; Linear Asymmetric Absolute Loss $L_\kappa(e) = \kappa|e|$ for $e > 0$ and $|e|$ for $e \le 0$; heuristic non-economic research penalty weights.
   * **Important Distinction:** The official exponential NASA benchmark scoring function $s(e)$ is preserved specifically for `CRIT-8.6.3` ranking and remains strictly distinct from the linear asymmetric loss framework $L_\kappa(e)$ approved under Decision B5. The B5 loss function must not replace the NASA scoring function in `CRIT-8.6.3`.
6. **Decision B6 (`DEC-8.6-B6-v1`):** Sequential estimand primacy: Primary Engine-Weighted ($\hat{\theta}_{\text{engine}}$); Secondary Cycle-Weighted ($\hat{\theta}_{\text{cycle}}$); engine-clustered bootstrapping.
7. **Decision B7 (`DEC-8.6-B7-v1`, `ADD-8.6-EPIST-001`, `CORR-8.6-EPIST-001`):** Mandatory epistemic classification: **Retrospective Diagnostic / Failure-Risk Evaluation**. Confirmatory claims and untouched cohort claims remain strictly prohibited.
8. **Decision B8 (`DEC-8.6-B8-v1`):** False-Safe Rate ($\text{FSR}_{10}$) retained as exploratory diagnostic metric only (no gate); Relative Asymmetric Inflation Ratio ($\text{RAIR}$) retained as descriptive sensitivity metric only (no gate, reported as `NA` if $\text{MAE} == 0$); zero new acceptance gates.

---

## 5. Governance Boundaries & Prohibitions

In accordance with strict VANGUARD research integrity guidelines:
- **Preregistration Immutability:** The frozen Phase 8.0 preregistration (`reports/phase8/phase8_0_acceptance_criteria.md`, SHA-256: `f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c`) remains byte-for-byte unmodified.
- **No New Acceptance Gates:** Decision B9 introduces zero new acceptance criteria or gating thresholds.
- **Decision B10 Unresolved:** Decision B10 (Sequential Bootstrap CI Method & Random Seed) remains formally **`UNRESOLVED / PENDING OWNER DETERMINATION`**.
- **Execution Embargo Active:** Zero experimental code implementation (`src/vanguard/phase8/phase8_6_failure_risk.py` does not exist), zero model inference, zero prediction generation, zero metric calculation, and zero model retraining or recalibration occurred.
- **Phase 9 Inactive:** Phase 9 remains completely inactive.
- **Execution Authorization Withheld:** Authorization for Phase 8.6 implementation and experimental execution is **NOT GRANTED**.

---

## 6. Official Decision Status

- **Decision ID:** `DEC-8.6-B9-v2` (Amended via `REC-8.6-B9-001`; `DEC-8.6-B9-v1` preserved unedited)
- **Status:** **`OWNER APPROVED — OPTION B`**
- **Approved Ranking Standard:** Cumulative Sequential NASA Penalty Ranking ($S_i^{\text{cum}} = \sum_{t \in T_i} s(e_{i,t})$)
- **Mandatory Audit Scope:** Comprehensive cycle-by-cycle multi-sensor examination of the three highest-ranked engines
- **Selection-Boundary Tie Rule:** Owner escalation mandatory; automatic tie-breakers strictly prohibited
- **Dataset Population:** $n = 13,096$ sequential engine-cycle observations across $N = 100$ engines; zero exclusions
- **Milestone Status:** **`PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`**
- **Execution Authorization:** **NOT GRANTED**
- **Execution Embargo:** **STRICTLY ACTIVE**
