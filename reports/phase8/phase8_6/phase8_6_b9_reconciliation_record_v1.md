# VANGUARD Phase 8.6 — Methodological Reconciliation Record
## Reconciliation Record ID: REC-8.6-B9-001
### Decision B9 Final Clarification: Selection-Boundary Tie Handling and Dataset Terminology Harmonization

**Document ID:** `reports/phase8/phase8_6/phase8_6_b9_reconciliation_record_v1.md`  
**Record ID:** `REC-8.6-B9-001`  
**Governing Decision:** Project Owner Decision B9 (`DEC-8.6-B9-v1` / `DEC-8.6-B9-v2`)  
**Decision Area:** `CRIT-8.6.3 — NASA Penalty-Engine Ranking Standard`  
**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Lead Auditor & Documentation Engineer:** Research Governance Auditor and Statistical Documentation Engineer  
**Date of Record:** November 18, 2026 (2026-11-18)  
**Governing Registers:**
- Predecessor Register: [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v12.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v12.md) (Preserved unedited)
- Reconciled Register: [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v13.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v13.md)
**Governing Trackers:**
- Predecessor Tracker: [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v10.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v10.md) (Preserved unedited)
- Reconciled Tracker: [`reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v11.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_remaining_owner_decisions_v11.md)
**Execution Authorization:** NOT GRANTED (Documentation reconciliation only)  
**Execution Embargo:** STRICTLY ACTIVE  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

---

## 1. Executive Summary & Administrative Mandate

During formal governance review of the Decision B9 integration report, two specific documentation matters were identified that require formal methodological reconciliation:

1. **Issue 1 — Selection-Boundary Tie Handling Protocol Clarification:**  
   The Project Owner explicitly approved **Option B: Cumulative Sequential NASA Penalty Ranking** on November 17, 2026. However, no separate tie-breaking rule was explicitly approved by the Project Owner. It is necessary to articulate the precise, binding 6-step interpretation to guarantee that the evaluation team does not invent an ad-hoc tie-breaker (such as engine ID, absolute error, or true RUL) if an exact score tie occurs at the third-place boundary, but instead strictly escalates the condition to the Project Owner.
2. **Issue 2 — Dataset Terminology Harmonization:**  
   Governance documents referenced terminology such as "flight cycles," "flight hours," and "flight-cycle exposure." Because the NASA C-MAPSS dataset represents simulated run-to-failure turbofan engine degradation operating cycles under stationary ground/sea-level test bench conditions, strict technical terminology mandates the use of **"engine operating cycles,"** **"sequential engine-cycle observations,"** and **"cumulative operating-cycle exposure."** The underlying population ($n = 13,096$ sequential engine-cycle observations across $N = 100$ FD001 test engines, zero exclusions) remains completely unaltered.

This reconciliation record (`REC-8.6-B9-001`) traceably formalizes both clarifications, amends Decision B9 via version increment [`DEC-8.6-B9-v2`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B9_v2.md), advances the Decision Register to `v13` and the Decision Tracker to `v11`, while preserving all predecessor records byte-for-byte unedited.

---

## 2. Issue 1: Selection-Boundary Tie Handling Standard

### 2.1 Governance Context & Prohibition of Unapproved Rules
In early exploratory drafts of the Phase 8.6 protocol register (e.g., Revisions v3 through v9), informal suggestions were raised proposing deterministic tie-breaking hierarchies (e.g., higher absolute error $|d_i|$, lower true RUL $y_i$, or ascending engine ID). 

On November 17, 2026, the Project Owner formally approved Option B (Cumulative Sequential NASA Penalty Ranking). **No tie-breaking rule was proposed or approved by the Project Owner.**

Under VANGUARD research integrity principles, research staff and documentation engineers are strictly prohibited from inventing, assuming, or applying secondary tie-breaking criteria without explicit Project Owner ratification. Furthermore, documentation must **never** claim that the Project Owner approved a tie-breaking rule when no such approval was granted.

### 2.2 Binding Protocol Interpretation
The binding protocol interpretation governing engine ranking and outlier selection under `CRIT-8.6.3` is established as follows:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                      BINDING SELECTION-BOUNDARY TIE HANDLING PROTOCOL (CRIT-8.6.3)                      │
├────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. Descending Order Ranking:                                                                           │
│    All N = 100 engines in the FD001 test cohort shall be ranked in strictly descending order           │
│    of their cumulative sequential NASA benchmark penalty:                                              │
│                                      S_i^cum = ∑_{t ∈ T_i} s(e_{i,t})                                  │
│                                                                                                        │
│ 2. Unambiguous Top-3 Selection:                                                                        │
│    When the ranking at the third-place boundary is strictly unambiguous (i.e., S_(3)^cum > S_(4)^cum),│
│    the three engines with the largest cumulative scores (S_(1)^cum, S_(2)^cum, S_(3)^cum) are          │
│    selected as the outlier cohort for the mandatory cycle-by-cycle multi-sensor forensic audit.        │
│                                                                                                        │
│ 3. Strict Prohibition on Invented Tie-Breakers:                                                        │
│    If an exact numerical tie occurs at the third-place selection boundary                              │
│    (i.e., S_(3)^cum == S_(4)^cum, or multi-way tie S_(3)^cum == S_(4)^cum == ...), the evaluation      │
│    team shall NOT invent, adopt, or apply any ad-hoc tie-breaker.                                      │
│                                                                                                        │
│ 4. Full Documentation of Tied Engines:                                                                 │
│    The evaluation team shall fully document all tied engine IDs, their identical cumulative            │
│    scores, their constituent trajectory lengths |T_i|, and their observation-level residuals.          │
│                                                                                                        │
│ 5. Mandatory Escalation to Project Owner:                                                              │
│    The evaluation team shall immediately escalate the boundary tie to the Project Owner for explicit  │
│    binding determination before finalizing the three-engine selection or commencing forensic audits.  │
│                                                                                                        │
│ 6. Strict Prohibition on Automatic Secondary Criteria:                                                 │
│    The evaluation team shall NOT automatically resolve selection-boundary ties using ascending or      │
│    descending engine ID, higher absolute error (|e|), lower true RUL (y), trajectory length (|T_i|),    │
│    or any other secondary criterion.                                                                   │
└────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### 2.3 Explicit Governance Clarification
- The Project Owner approved Option B (Cumulative Sequential NASA Penalty Ranking).
- The Project Owner did **NOT** approve any tie-breaking rule.
- If a tie occurs at the boundary between rank 3 and rank 4 ($S_{(3)}^{\text{cum}} == S_{(4)}^{\text{cum}}$), the condition represents an unadjudicated boundary condition that must be escalated to the Project Owner.
- All historical draft proposals in predecessor registers suggesting automatic tie-breaking (e.g., ascending engine ID, absolute error, true RUL) are formally declared non-binding and void.

---

## 3. Issue 2: Dataset Terminology Harmonization

### 3.1 Motivation & Technical Justification
The NASA Commercial Modular Aero-Propulsion System Simulation (C-MAPSS) FD001 dataset consists of simulated run-to-failure degradation trajectories for large commercial turbofan engines. Each record corresponds to an operating cycle consisting of simulated operations from startup, steady-state operation, to shutdown under Sea Level Take-Off (SLTO) and ambient sea-level conditions.

Describing these operating cycles as "flight cycles" or "flight hours" is technically imprecise and risks confusing simulated bench test cycles with certified airborne flight-hour logging. Furthermore, in accordance with the epistemic determination of Decision B7 (`DEC-8.6-B7-v1` / `ADD-8.6-EPIST-001`), diagnostic evaluations on C-MAPSS must never be conflated with certified flight-readiness or airworthiness assertions.

### 3.2 Harmonized Terminology Mapping
Across all active Phase 8.6 governance documents, the following terminology substitutions are enacted:

| Legacy / Unsupported Phrase | Reconciled Standard Terminology | Governance Context & Application |
|:---|:---|:---|
| `flight cycles` | `engine operating cycles` / `sequential engine-cycle observations` | Describes individual sequential observation cycles in FD001 ($n = 13,096$). |
| `flight hours` / `airborne flight-hour exposure` | `cumulative operating-cycle exposure` | Describes the pooled aggregation weighting across the 100 test engines under Decision B6. |
| `flight-cycle exposure` | `cumulative operating-cycle exposure` | Describes the total sequential duration of engine operations. |
| `sequential flight trajectories` | `sequential engine operating trajectories` | Describes the time-series profile of sensor readings across operational life. |

### 3.3 Preservation of Technical Meaning & Population Integrity
- **Zero Change to Population Definition:** The evaluation population remains strictly defined as the **$n = 13,096$ sequential engine-cycle observations across all $N = 100$ engines in the FD001 test split (`test_FD001.txt`)**, with **zero exclusions**.
- **Zero Change to Trajectory Bounds:** Individual engine trajectory lengths range from $31$ to $303$ engine operating cycles (mean $130.96$ cycles per engine).
- **Zero Numerical Modification:** All metric definitions, mathematical summations, residual signs, and scoring equations are preserved byte-for-byte and symbol-for-symbol.

---

## 4. Documentation Traceability & Versioning Plan

To maintain perfect auditable continuity without overwriting historical records:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                              DOCUMENTATION TRACEABILITY & REVISION MATRIX                              │
├──────────────────────────────┬──────────────────────────────┬──────────────────────────────────────────┤
│ Document Type                │ Predecessor Record (Locked)  │ Reconciled Version (Active)              │
├──────────────────────────────┼──────────────────────────────┼──────────────────────────────────────────┤
│ Decision Record B9           │ DEC-8.6-B9-v1 (Preserved)    │ DEC-8.6-B9-v2                            │
│                              │ phase8_6_owner_decision_B9_  │ phase8_6_owner_decision_B9_v2.md         │
│                              │ v1.md                        │                                          │
├──────────────────────────────┼──────────────────────────────┼──────────────────────────────────────────┤
│ Master Decision Register     │ Register v12 (Preserved)     │ Register v13                             │
│                              │ phase8_6_protocol_decision_  │ phase8_6_protocol_decision_register_v13. │
│                              │ register_v12.md              │ md                                       │
├──────────────────────────────┼──────────────────────────────┼──────────────────────────────────────────┤
│ Decision Tracker             │ Tracker v10 (Preserved)      │ Tracker v11                              │
│                              │ phase8_6_remaining_owner_    │ phase8_6_remaining_owner_decisions_v11.  │
│                              │ decisions_v10.md             │ md                                       │
├──────────────────────────────┼──────────────────────────────┼──────────────────────────────────────────┤
│ Verification Report          │ Verification v1 (Preserved)  │ Reconciliation Verification Report       │
│                              │ phase8_6_owner_decision_B9_  │ phase8_6_owner_decision_B9_reconcilia-   │
│                              │ verification.md              │ tion_verification.md                     │
└──────────────────────────────┴──────────────────────────────┴──────────────────────────────────────────┘
```

---

## 5. Summary of Preserved Invariants

This reconciliation strictly enforces and preserves all established governance constraints:

1. **B9 Option B Approval Preserved:** Cumulative Sequential NASA Penalty Ranking ($S_i^{\text{cum}} = \sum_{t \in T_i} s(e_{i,t})$) remains the sole primary ranking standard.
2. **Official NASA Scoring Function Preserved:** $s(e) = \exp(e/10) - 1$ ($e \ge 0$), $\exp(-e/13) - 1$ ($e < 0$).
3. **Residual Sign Convention Preserved:** $e = \hat{y} - y$ (positive $e$ denotes dangerous overestimation).
4. **Separation from Decision B5 Preserved:** Linear asymmetric loss ($L_\kappa(e)$) is not substituted for NASA exponential scoring in `CRIT-8.6.3`.
5. **Decisions B1 through B9 Approved:** All nine decisions maintain `OWNER APPROVED` status.
6. **Decision B10 Unresolved:** Decision B10 (Sequential Bootstrap CI Method & Random Seed) remains `UNRESOLVED / PENDING OWNER DETERMINATION`.
7. **Preregistration & Protected Assets Immutable:** Phase 8.0 preregistration (`f9b5bc0e...`) and all 6 protected assets verified byte-for-byte.
8. **Execution Embargo Active:** Zero script implementation (`src/vanguard/phase8/phase8_6_failure_risk.py` does not exist), zero inference, zero prediction generation, zero penalty scoring, and zero top-3 outlier selection.
9. **Phase 9 Inactive:** Phase 9 remains completely inactive.
10. **Milestone Status:** Strictly maintained as **`PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`**.

---

## 6. Sign-Off & Attestation

```
========================================================================================
                      METHODOLOGICAL RECONCILIATION ATTESTATION
========================================================================================
Reconciliation Record ID: REC-8.6-B9-001
Auditor / Engineer:       Research Governance Auditor & Statistical Documentation Engineer
Attestation Date:         November 18, 2026 (2026-11-18)
Finding:                  Selection-boundary tie handling formally articulated (Owner
                          escalation mandated; automatic tie-breakers strictly prohibited).
                          Dataset terminology fully harmonized to "engine operating cycles,"
                          "sequential engine-cycle observations," and "cumulative
                          operating-cycle exposure." Zero population changes.
Predecessor Preservation: DEC-8.6-B9-v1, Register v12, Tracker v10, and B9 Verification v1
                          are preserved unedited in the repository.
Milestone Status:         PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW
Execution Authorization:  NOT GRANTED (Embargo strictly active)
========================================================================================
```
