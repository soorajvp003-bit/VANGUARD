# VANGUARD Phase 8.6 — Project Owner Decision Record
## Decision B2: Primary Diagnostic Evaluation Horizon Designation

**Decision Record ID:** `DEC-8.6-B2-v1`  
**Decision Reference:** Category B Methodological Decision B2  
**Target Horizon:** Horizon H3 ($y \le 50\text{ cycles}$)  
**Governing Document:** [`reports/phase8/phase8_6/phase8_6_research_protocol_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_research_protocol_v1.md)  
**Decision Register:** [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v5.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v5.md)  
**Date of Determination:** November 17, 2026 (2026-11-17)  
**Approval Source:** Project Owner approval conveyed in conversation session  
**Digital Signature:** Not claimed  
**Execution Authorization:** NOT GRANTED (Protocol design and governance review only)  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

---

## 1. Project Owner Determination

The Project Owner has formally reviewed the methodological specification for evaluation horizons in Phase 8.6 and has approved Decision B2:

```
========================================================================================
                          PROJECT OWNER OFFICIAL DETERMINATION
========================================================================================
Decision ID:             Decision B2
Decision Area:           Primary Diagnostic Evaluation Horizon Designation
Status:                  OWNER APPROVED
Approval Date:           November 17, 2026 (2026-11-17)
Primary Horizon:         Horizon H3 (RUL y <= 50 cycles)
Primary Cohort:          N = 33 official terminal test engines (Stages 1, 2, and 3)
Required Designation:    Primary Retrospective Diagnostic Evaluation Horizon
Secondary Horizon:       Horizon H2 (RUL y <= 30 cycles)
Secondary Cohort:        N = 25 official terminal test engines (Stages 1 and 2)
Execution Authorization: NOT GRANTED (Planning and protocol definition phase only)
========================================================================================
```

---

## 2. Mandatory Epistemic & Methodological Qualification

To ensure strict scientific integrity, transparency, and research governance compliance:

1. **Prior Exposure of Test Data:**  
   The true test labels of NASA C-MAPSS FD001 ($N = 100\text{ engines}$) were fully unblinded, exposed, and evaluated during Phase 8.5 life-stage robustness analyses ([`reports/phase8/phase8_5_post_execution_forensic_audit_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_5_post_execution_forensic_audit_v1.md)).
2. **Prohibition of "Confirmatory" Claims:**  
   Under formal scientific governance, an evaluation cannot be characterized as "independent confirmatory validation," "prospective validation," or "independent test-set validation" when hypotheses, metrics, or evaluation scripts are constructed after or concurrently with exposure to the test labels.
3. **Formal Epistemic Classification:**  
   Phase 8.6 is strictly classified as a **Retrospective Diagnostic / Failure-Risk Evaluation**.
4. **Cohort Characterization:**  
   Horizon H3 ($y \le 50\text{ cycles}$) **shall not** be described as an untouched, blind, or independent validation cohort. It functions as a defined retrospective diagnostic cohort against which historical benchmark performance targets preregistered in Phase 8.0 (such as $\text{DOR}_{15} \le 6.0\%$) are audited.

---

## 3. Horizon Definitions and Cohort Denominators

The approved evaluation horizons and their authoritative cohort structures are defined as follows:

```
========================================================================================================================
                         AUTHORITATIVE EVALUATION HORIZONS AND SUBCOHORT STRUCTURE
========================================================================================================================
Horizon ID │ Horizon Name / Role                    │ RUL Boundary        │ Life Stages Included │ Engine Denominator
───────────┼────────────────────────────────────────┼─────────────────────┼──────────────────────┼───────────────────
H3         │ Primary Retrospective Diagnostic       │ y <= 50 cycles      │ Stages 1, 2, and 3   │ N = 33 engines
           │ Evaluation Horizon                     │                     │ (7 + 18 + 8)         │ (33.0% of fleet)
───────────┼────────────────────────────────────────┼─────────────────────┼──────────────────────┼───────────────────
H2         │ Secondary Operational Near-Failure     │ y <= 30 cycles      │ Stages 1 and 2       │ N = 25 engines
           │ Evaluation Horizon                     │                     │ (7 + 18)             │ (25.0% of fleet)
───────────┼────────────────────────────────────────┼─────────────────────┼──────────────────────┼───────────────────
H1         │ Exploratory Emergency Red-Zone Horizon │ y <= 10 cycles      │ Stage 1              │ N = 7 engines
           │                                        │                     │ (7)                  │ (7.0% of fleet)
========================================================================================================================
```

### 3.1 Primary Horizon H3 ($y \le 50\text{ cycles}$, $N=33$)
- **Composition:** Combines Stage 1 ($0 \le y \le 10$, $N=7$), Stage 2 ($11 \le y \le 30$, $N=18$), and Stage 3 ($31 \le y \le 50$, $N=8$).
- **Role:** Serves as the primary evaluation cohort for Gate Criterion `CRIT-8.6.1` ($\text{DOR}_{15} \le 6.0000\%$, at most 1 engine, pursuant to `DEC-8.6-B1-v1`).
- **Sequential Breadth:** Contains $n = 886\text{ operational cycles}$ across the multi-cycle test run-out trajectories ($17 + 315 + 554 = 886$).

### 3.2 Secondary Horizon H2 ($y \le 30\text{ cycles}$, $N=25$)
- **Composition:** Combines Stage 1 ($N=7$) and Stage 2 ($N=18$).
- **Role:** Serves as the secondary operational turnaround cohort for Gate Criterion `CRIT-8.6.2` ($\text{UBBF}_{0.95} = 0.0\%$, exact Clopper-Pearson 95% upper bound of $13.72\%$).
- **Sequential Breadth:** Contains $n = 332\text{ operational cycles}$ ($17 + 315 = 332$).

---

## 4. Governance Constraints & Integrity Checklist

| Integrity Item | Status | Verification Note |
| :--- | :---: | :--- |
| `reports/phase8/phase8_0_acceptance_criteria.md` | **UNMODIFIED** | Preserved byte-for-byte (`f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c`) |
| Phase 8.0 Preregistration Records | **UNMODIFIED** | All Phase 8.0 files remain strictly frozen |
| Six Designated Protected Assets | **UNTOUCHED** | Zero hash deviations across models, calibrator, raw data, sealed predictions |
| Experimental Execution Authorization | **NOT GRANTED** | Implementation and inference remain blocked |
| Prior Decision B1 Status | **RETAINED** | Marked as OWNER APPROVED (OPTION 1) |
| Decisions B9 and B10 Status | **UNRESOLVED** | Formally logged as pending Project Owner determination |
| Milestone Status | **PRESERVED** | `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW` |
