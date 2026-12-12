# VANGUARD Phase 8.6 — Methodological Addendum
## Horizon H2 Confidence Interval Convention Discrepancy Reconciliation

**Addendum Document ID:** `ADD-8.6-CI-H2-001`  
**Publication Date:** November 17, 2026  
**Auditor Role:** Research Governance Documentation Engineer & Statistical Methodologist  
**Governing Decision:** Project Owner Decision B3 ([`reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/owner_decisions/phase8_6_owner_decision_B3_v1.md))  
**Target Horizon:** Horizon H2 ($y \le 30\text{ cycles}$, $N = 25\text{ official terminal test engines}$)  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW` (Experimental execution strictly unauthorized)

---

## 1. Executive Summary & Purpose

This addendum resolves a documented technical ambiguity in earlier Phase 8.6 protocol and reconciliation reports regarding the statistical confidence bounds on Horizon H2 when zero breaches are observed ($k = 0$ on $N = 25$ engines).

Across several predecessor documents—including [`phase8_6_methodological_reconciliation_report.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report.md), [`phase8_6_methodological_reconciliation_report_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_methodological_reconciliation_report_v2.md), [`phase8_6_protocol_decision_register_v2.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_protocol_decision_register_v2.md) through `v5`, and [`phase8_6_v4_verification_discrepancy_audit.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_v4_verification_discrepancy_audit.md)—the upper bound for $k = 0, N = 25$ was cited as **$13.72\%$** without specifying whether this represented a one-sided upper confidence bound or a two-sided confidence interval limit.

Pursuant to Project Owner Decision B3 (`DEC-8.6-B3-v1`), this addendum provides the exact mathematical derivations distinguishing the one-sided ($11.29\%$) and two-sided ($13.72\%$) conventions, establishes the one-sided convention as the approved standard for Horizon H2, and defines mandatory dual-reporting standards.

---

## 2. Mathematical Derivations & Root Cause of Discrepancy

### 2.1 The Exact Clopper–Pearson Binomial Formulation
For $N$ independent Bernoulli trials with unknown event probability $p$, when exactly $k = 0$ events are observed, the likelihood function is $L(p) = (1 - p)^N$. The exact Clopper–Pearson confidence bound solves the tail probability of the binomial distribution.

### 2.2 Two-Sided 95% Confidence Interval ($13.72\%$)
In a standard two-sided $100(1 - \alpha)\%$ confidence interval with nominal coverage $95\%$ ($\alpha = 0.05$), the non-coverage probability is partitioned equally into both tails ($\alpha / 2 = 0.025$ in each tail). 
Because $k = 0$, the lower confidence limit is identically $0.00\%$. The upper limit $p_{U,\text{two-sided}}$ is obtained by setting the upper-tail probability to $\alpha / 2$:
$$(1 - p_{U,\text{two-sided}})^N = \frac{\alpha}{2}$$
$$p_{U,\text{two-sided}} = 1 - \left(\frac{\alpha}{2}\right)^{1/N}$$

Substituting $\alpha = 0.05$ and $N = 25$:
$$p_{U,\text{two-sided}} = 1 - (0.025)^{1/25} = 1 - (0.025)^{0.04} \approx 1 - 0.862815 = 0.137185 \approx 13.7185\% \approx 13.72\%$$
The exact two-sided 95% confidence interval is:
$$\text{CI}_{95\%,\text{two-sided}}(k=0, N=25) = [0.0000\%, \; 13.7185\%] \approx [0.00\%, \; 13.72\%]$$

### 2.3 One-Sided 95% Upper Confidence Bound ($11.29\%$)
In safety-critical reliability engineering and airworthiness assurance, hypotheses are often strictly directional: testing whether the true operational breach rate $p$ exceeds an allowable upper threshold. In a one-sided $100(1 - \alpha)\%$ upper confidence formulation, the entire non-coverage probability $\alpha = 0.05$ is placed in the upper tail:
$$(1 - U)^N = \alpha \implies U = 1 - \alpha^{1/N}$$

Substituting $\alpha = 0.05$ and $N = 25$:
$$U_{95\%,\text{one-sided}} = 1 - (0.05)^{1/25} = 1 - (0.05)^{0.04} \approx 1 - 0.887072 = 0.112928 \approx 11.2928\% \approx 11.29\%$$
The exact one-sided 95% confidence statement is:
$$P(p \le 11.2928\%) \ge 0.95$$

---

## 3. Discrepancy Reconciliation & Authoritative Determination

```
========================================================================================
                          RECONCILIATION OF CONVENTION DISCREPANCY
========================================================================================
Dimension             Two-Sided 95% Interval            One-Sided 95% Upper Bound
----------------------------------------------------------------------------------------
Tail Allocation       α/2 = 0.025 in upper tail         α = 0.05 entirely in upper tail
Mathematical Formula  1 - (0.025)^(1/25)                1 - (0.05)^(1/25)
Exact Value           13.7185% (13.72%)                 11.2928% (11.29%)
Citation in Reports   Cited in Reports v1-v5 as         Approved under Decision B3 as
                      "exact 95% CI is [0.00%, 13.72%]" official one-sided convention
Governance Status     VALID TWO-SIDED LIMIT             AUTHORITATIVE B3 STANDARD
========================================================================================
```

1. **Reconciliation Finding:**  
   Predecessor documents citing $13.72\%$ were mathematically correct with respect to the **two-sided** Clopper–Pearson interval limit. However, omitting the explicit qualifier "two-sided" created potential confusion with a one-sided 95% upper confidence bound.
2. **Project Owner Approved Standard (Decision B3):**  
   Under Project Owner Decision B3 (`DEC-8.6-B3-v1`), the **one-sided 95% Clopper–Pearson upper bound convention ($U \approx 11.29\%$)** is formally approved as the primary standard for Horizon H2.
3. **Mandatory Explicit Labeling:**  
   To prevent conflation, all future research reports, evaluation outputs, and documentation must explicitly specify whether cited bounds reflect the one-sided ($11.29\%$) or two-sided ($13.72\%$) convention.
4. **Zero-Risk Prohibition:**  
   Neither $11.29\%$ nor $13.72\%$ permits claiming zero operational risk. Observing $0/25$ events leaves a non-negligible tail probability of failure that must be transparently disclosed.

---

## 4. Preservation Policy & Archival Status

In accordance with research transparency:
1. Historical predecessor documents citing $13.72\%$ remain preserved unedited in the repository.
2. This addendum (`ADD-8.6-CI-H2-001`) serves as the permanent, authoritative companion explaining and harmonizing the convention across the entire VANGUARD Phase 8.6 documentation suite.
