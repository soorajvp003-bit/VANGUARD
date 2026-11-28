# VANGUARD Phase 8.6 — Project Owner Decision Record
## Decision B3: Secondary Near-Failure Diagnostic Horizon Designation & Confidence Interval Convention

**Decision Record ID:** `DEC-8.6-B3-v1`  
**Decision Reference:** Category B Methodological Decision B3  
**Target Horizon:** Horizon H2 ($y \le 30\text{ cycles}$)  
**Target Cohort:** $N = 25$ official terminal test engines (Stages 1 and 2: $7 + 18$)  
**Governing Document:** [`reports/phase8/phase8_6/phase8_6_research_protocol_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_research_protocol_v1.md)  
**Decision Register:** [`reports/phase8/phase8_6/phase8_6_protocol_decision_register_v6.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v6.md)  
**Date of Determination:** November 17, 2026 (2026-11-17)  
**Approval Source:** Project Owner approval conveyed in conversation session  
**Digital Signature:** Not claimed  
**Execution Authorization:** NOT GRANTED (Protocol design and governance review only)  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

---

## 1. Project Owner Determination

The Project Owner has formally reviewed the methodological specification for Horizon H2 and has approved Decision B3:

```
========================================================================================
                          PROJECT OWNER OFFICIAL DETERMINATION
========================================================================================
Decision ID:             Decision B3
Decision Area:           Secondary Operational Near-Failure Horizon & CI Convention
Status:                  OWNER APPROVED
Approval Date:           November 17, 2026 (2026-11-17)
Secondary Horizon:       Horizon H2 (RUL y <= 30 cycles)
Secondary Cohort:        N = 25 official terminal test engines (Stages 1 and 2: 7 + 18)
Required Designation:    Secondary Retrospective Near-Failure Diagnostic Horizon
Primary Horizon Status:  Horizon H3 (RUL y <= 50, N = 33) remains Primary Diagnostic Horizon;
                         Horizon H2 supplements Horizon H3 and does not replace it.
Epistemic Status:        Phase 8.6 remains a Retrospective Diagnostic Evaluation,
                         not an independent confirmatory or test-set validation.
Approved CI Convention:  One-sided 95% Clopper-Pearson upper confidence bound (U ≈ 11.29%)
Execution Authorization: NOT GRANTED (Planning and protocol definition phase only)
========================================================================================
```

---

## 2. Confidence Interval Convention for Zero Observed Events ($k=0$)

When evaluating binary failure metrics (such as `CRIT-8.6.2` $\text{UBBF}_{0.95}$ or dangerous overestimation events) on finite cohorts where zero breaches are observed ($k = 0$), the protocol enforces strict binomial statistical precision.

### 2.1 Approved One-Sided 95% Clopper–Pearson Upper Bound Convention
Under exact binomial sampling, the probability of observing zero breaches in $N = 25$ independent Bernoulli trials with failure rate $p$ is $(1 - p)^{25}$. The exact one-sided $100(1 - \alpha)\%$ upper confidence bound $U$ solves:
$$(1 - U)^N = \alpha \implies U = 1 - \alpha^{1/N}$$

For nominal confidence $95\%$ ($\alpha = 0.05$) on $N = 25$ engines:
$$U_{95\%,\text{one-sided}} = 1 - (0.05)^{1/25} = 1 - (0.05)^{0.04} \approx 0.112928 \approx 11.29\%$$

The Project Owner explicitly approves **$U \approx 11.29\%$** as the authoritative one-sided 95% confidence convention for Horizon H2 under $k = 0$.

### 2.2 Critical Distinction Between One-Sided and Two-Sided Conventions
The protocol strictly differentiates between one-sided and two-sided confidence formulations:

```
========================================================================================
                   CLOPPER-PEARSON 95% CONFIDENCE CONVENTIONS FOR k = 0, N = 25
========================================================================================
Convention Type           Tail Probability Alpha   Formula                   Upper Bound
----------------------------------------------------------------------------------------
One-Sided 95% Upper Bound α = 0.05 (Upper Tail)    1 - (0.05)^(1/25)         11.29% [APPROVED B3]
Two-Sided 95% Limit       α/2 = 0.025 (Each Tail)  1 - (0.025)^(1/25)        13.72% [Historical]
========================================================================================
```

- **One-Sided Upper Bound ($11.29\%$):** Represents the maximum true breach probability consistent with observing zero breaches at $95\%$ confidence when testing specifically against an upper safety limit.
- **Two-Sided Confidence Limit ($13.72\%$):** Represents the upper limit of a two-sided confidence interval $[0.00\%, \; 13.72\%]$ where $2.5\%$ probability is placed in each tail.
- **Strict Prohibition Against Conflation:** These two statistical values must never be conflated or used interchangeably without specifying the tail convention.

### 2.3 Mandatory Reporting Requirements
In all Phase 8.6 experimental reports, any presentation of binary proportions on Horizon H2 (and other discrete horizons) must explicitly report:
1. Observed event count ($k$).
2. Cohort denominator ($N$).
3. Observed sample rate ($k/N$).
4. Confidence interval convention (explicitly labeling whether one-sided upper bound or two-sided interval).
5. Numerical confidence bound ($11.29\%$ for one-sided $95\%$; $13.72\%$ for two-sided $95\%$).

> [!CAUTION]
> **Zero Risk Fallacy Prohibition:**  
> A sample observation of zero events ($k = 0$) on $N = 25$ engines **shall never** be interpreted, reported, or claimed as empirical proof of zero underlying risk ($p = 0$). Under the approved one-sided convention, observing $0/25$ breaches is statistically compatible with an underlying operational breach rate of up to $11.29\%$ at 95% confidence (or up to $13.72\%$ under a two-sided convention).

---

## 3. Horizon Relationship & Epistemic Boundaries

1. **Horizon H2 Supplements Horizon H3:**  
   Horizon H3 ($y \le 50\text{ cycles}$, $N = 33\text{ engines}$, Stages 1–3) remains the **Primary Retrospective Diagnostic Evaluation Horizon** (governing `CRIT-8.6.1`). Horizon H2 ($y \le 30\text{ cycles}$, $N = 25\text{ engines}$, Stages 1–2) serves as the **Secondary Retrospective Near-Failure Diagnostic Horizon** (governing `CRIT-8.6.2`). Horizon H2 supplements Horizon H3 by providing near-failure resolution; it does **not** replace Horizon H3.
2. **Retrospective Diagnostic Evaluation:**  
   Because NASA C-MAPSS FD001 test labels were unblinded during Phase 8.5, Phase 8.6 is strictly classified as a retrospective diagnostic evaluation. Horizon H2 **shall not** be described as an untouched, blind, or independent validation cohort.

---

## 4. Governance Constraints & Integrity Checklist

| Integrity Item | Status | Verification Note |
| :--- | :---: | :--- |
| `reports/phase8/phase8_0_acceptance_criteria.md` | **UNMODIFIED** | Preserved byte-for-byte (`f9b5bc0e361283d4c365a632477045ea8a900ca17c6d44f23ee03d472b209e6c`) |
| Phase 8.0 Preregistration Records | **UNMODIFIED** | All Phase 8.0 files remain strictly frozen |
| Six Designated Protected Assets | **UNTOUCHED** | Zero hash deviations across models, calibrator, raw data, sealed predictions |
| Experimental Execution Authorization | **NOT GRANTED** | Implementation and inference remain blocked |
| Prior Decision B1 Status | **RETAINED** | Marked as OWNER APPROVED (OPTION 1: Strict $\le 6.0000\%$, at most 1 engine) |
| Prior Decision B2 Status | **RETAINED** | Marked as OWNER APPROVED (Horizon H3 Primary Retro. Diag., $N=33$) |
| Decisions B4 through B8 | **PENDING** | Methodological recommendations submitted in Decision Register v6 |
| Decisions B9 and B10 Status | **UNRESOLVED** | Formally logged as pending Project Owner determination |
| Milestone Status | **PRESERVED** | `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW` |
