# VANGUARD Phase 8.6 — Project Owner Decision Record
## Decision B1: CRIT-8.6.1 Discrete Integer Threshold Reconciliation

**Decision Record ID:** `DEC-8.6-B1-v1`  
**Decision Reference:** Category B Methodological Decision B1  
**Target Criterion:** `CRIT-8.6.1` (Late-Life Dangerous Overestimation Rate)  
**Governing Document:** [`reports/phase8/phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md) (Lines 93–94)  
**Decision Register:** [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v4.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v4.md)  
**Date of Determination:** November 17, 2026 (2026-11-17)  
**Approval Source:** Project Owner approval conveyed in conversation session  
**Digital Signature:** Not claimed  
**Execution Authorization:** NOT GRANTED (Protocol design and governance review only)  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

---

## 1. Project Owner Determination

The Project Owner has formally reviewed the mathematical inconsistency identified in the Phase 8.0 preregistration text for `CRIT-8.6.1` and has rendered the following binding determination:

```
========================================================================================
                          PROJECT OWNER OFFICIAL DETERMINATION
========================================================================================
Decision ID:          Decision B1
Decision Area:        CRIT-8.6.1 Discrete Count Reconciliation
Determination:        OPTION 1 APPROVED (Strict Percentage Interpretation)
Numerical Threshold:  DOR_15(y <= 50) <= 6.0000%
Evaluation Cohort:    N = 33 engines (Terminal test snapshots, y <= 50 cycles)
Maximum Events:       At most ONE (1) engine (k <= 1)
Threshold Status:     Strict mathematical standard (Zero tolerance for rounding up)
========================================================================================
```

---

## 2. Background and Nature of the Inconsistency

In the frozen Phase 8.0 Acceptance Criteria ([`phase8_0_acceptance_criteria.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_0_acceptance_criteria.md), lines 93–94), `CRIT-8.6.1` was preregistered as:
$$\text{DOR}_{15}(\text{Late Life}) \le 6.0\% \quad (\le 2 \text{ engines of } 33)$$

A rigorous mathematical evaluation of the discrete ratio on the fixed cohort of $N = 33$ late-life terminal test engines demonstrates an irreconcilable internal contradiction:
$$\frac{1}{33} \approx 3.0303\% \le 6.0000\% \quad (\text{Satisfies } \le 6.0\%)$$
$$\frac{2}{33} \approx 6.0606\% > 6.0000\% \quad (\text{Breaches } \le 6.0\%)$$

Because $2/33 = 6.0606\%$ strictly exceeds $6.0000\%$, an outcome of exactly two dangerous overestimation events cannot simultaneously satisfy both clauses.

---

## 3. Explicit Integer-Count Reconciliation Matrix

Under the Project Owner's approved determination (**Option 1**), the strict percentage threshold of $\le 6.0000\%$ governs unconditionally. The operational pass/fail mapping for the complete discrete event space on $N = 33$ engines is defined as:

```
========================================================================================
                      CRIT-8.6.1 DISCRETE EVENT DECISION MATRIX (N=33)
========================================================================================
Observed Events (k)   Discrete Fraction (k/33)   Exact Percentage   Decision Outcome
----------------------------------------------------------------------------------------
0 / 33                0.000000                   0.0000%            PASS [COMPLIANT]
1 / 33                0.030303                   3.0303%            PASS [COMPLIANT]
2 / 33                0.060606                   6.0606%            FAIL [NON-COMPLIANT]
3 / 33                0.090909                   9.0909%            FAIL [NON-COMPLIANT]
>= 4 / 33             >= 0.121212                >= 12.1212%        FAIL [NON-COMPLIANT]
========================================================================================
```

> [!CAUTION]
> **Prohibition of Informal Rounding:**  
> The protocol strictly prohibits rounding $6.0606\%$ down to $6.0\%$ (or rounding $2/33$ to one decimal place) to manufacture an artificial pass. Any experimental result yielding $k \ge 2$ dangerous overestimation events on the $N=33$ cohort constitutes an automatic failure of Gate Criterion `CRIT-8.6.1`.

---

## 4. Scientific & Governance Rationale

1. **Preservation of Methodological Rigor:**  
   Option 1 maintains absolute fidelity to the numerical upper bound of $6.0\%$ established in the preregistered research roadmap without introducing undocumented or informal rounding tolerances.
2. **Superseding of Parenthetical Count:**  
   The parenthetical phrasing `(<= 2 engines of 33)` is recognized as an unexamined drafting inconsistency in Phase 8.0. The Project Owner has resolved this ambiguity in favor of the stricter percentage standard. Consequently, the original parenthetical allowance of two engines is formally superseded and **shall not** be claimed as valid under this protocol.
3. **Distinction from Retrospective Modification:**  
   This determination does **not** alter the Phase 8.0 preregistered text. Rather, it constitutes an authoritative, prospective Project Owner governance resolution defining how the mathematical contradiction must be evaluated by downstream verification algorithms prior to execution.
4. **Pre-Execution Registration:**  
   This binding decision is recorded prior to the creation or execution of any Phase 8.6 experimental code, preventing post-hoc justification of empirical results.

---

## 5. Governance Constraints & Integrity Checklist

| Integrity Item | Status | Verification Note |
| :--- | :---: | :--- |
| `reports/phase8/phase8_0_acceptance_criteria.md` | **UNMODIFIED** | Preserved byte-for-byte (`f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c`) |
| Phase 8.0 Preregistration Records | **UNMODIFIED** | All Phase 8.0 files remain strictly frozen |
| Six Designated Protected Assets | **UNTOUCHED** | Zero hash deviations across models, calibrator, raw data, sealed predictions |
| Experimental Execution Authorization | **NOT GRANTED** | Implementation and inference remain blocked |
| Outstanding Category B Decisions | **PARTIAL** | Decision B1 is APPROVED; Decisions B2–B8, B9, and B10 remain under governance review |
