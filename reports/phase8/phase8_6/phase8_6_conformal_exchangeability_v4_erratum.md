# VANGUARD Phase 8.6 — Formal Erratum
## Conformal Exchangeability Verification Report (v4) — Miscovered Engine Discrepancy Correction

**Erratum Document ID:** `ERR-8.6-CONF-001`  
**Publication Date:** November 17, 2026  
**Auditor Role:** Independent Senior Statistical Auditor and Research Governance Documentation Engineer  
**Target Document Corrected:** [`reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v4.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v4.md)  
**Target Section Corrected:** Section 5.1, Item 4 (Line 212)  
**Governing Authority:** VANGUARD Research Governance Protocol and Phase 8.6 Protocol Specification  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW` (Experimental execution strictly unauthorized)

---

## 1. Statement of Erratum & Purpose

In accordance with scientific integrity and research audit standards, this document serves as the formal binding erratum to `phase8_6_conformal_exchangeability_verification_v4.md`.

In Section 5.1, Item 4 (Line 212) of `phase8_6_conformal_exchangeability_verification_v4.md`, the text reads:
> *"Exactly 4 engines breached the 95% Split-Conformal interval: Unit 67 ($y=71$), Unit 78 ($y=72$), Unit 15 ($y=123$), and Unit 23 ($y=137$). All 4 occurred in Stages 4 and 5; all 4 were lower breaches driven by overestimation. Zero breaches occurred in Stages 1, 2, or 3."*

While the statement's conceptual determinations—specifically that all four cases are **lower breaches driven by overestimation**, that they reside in **Stages 4 and 5**, and that **zero breaches occurred in Stages 1, 2, or 3**—are fully verified and correct, the parenthetical values for the true Remaining Useful Life ($y$) contain typographical and index-confounding errors:
1. For **Unit 67** and **Unit 78**, the values $71$ and $72$ represent the last observed operational cycle ($T$), not the ground-truth terminal RUL ($y$).
2. For **Unit 15** and **Unit 23**, the values $123$ and $137$ represent legacy draft placeholder figures that do not match the ground-truth benchmark labels.

This formal erratum provides the authoritative, verified values directly reconciled against `data/raw/CMAPSS/RUL_FD001.txt`, `results/phase8/phase8_2_miscovered_engines.csv`, and `results/phase8/phase8_2_prediction_intervals.csv`.

---

## 2. Authoritative Corrected Values

The table below provides the definitive, verified values for the four test engines that breached the 95% Split-Conformal prediction interval:

| Unit ID | True RUL ($y$) | Observed Cycle ($T$) | Predicted RUL ($\hat{y}$) | 95% Conformal Non-Conformity Threshold ($\hat{q}_{95}$) | Lower Bound $\hat{L}_{95} = \max(0, \hat{y} - \hat{q}_{95})$ | Upper Bound $\hat{U}_{95} = \hat{y} + \hat{q}_{95}$ | True Error $d = \hat{y} - y$ | Mathematical Relation | Authoritative Breach Classification | Assigned Life Stage |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Unit 15** | **83** | 76 | 155.591 c | 63.4277 c | 92.163 c | 219.019 c | $+72.591\text{ c}$ | $y < \hat{L}_{95}$ ($83 < 92.163$) | **Lower Breach (Overestimation)** | Stage 4 (51–100 c) |
| **Unit 23** | **113** | 130 | 197.011 c | 63.4277 c | 133.583 c | 260.439 c | $+84.011\text{ c}$ | $y < \hat{L}_{95}$ ($113 < 133.583$) | **Lower Breach (Overestimation)** | Stage 5 (>100 c) |
| **Unit 67** | **77** | 71 | 140.645 c | 63.4277 c | 77.217 c | 204.073 c | $+63.645\text{ c}$ | $y < \hat{L}_{95}$ ($77 < 77.217$) | **Lower Breach (Overestimation)** | Stage 4 (51–100 c) |
| **Unit 78** | **107** | 72 | 188.646 c | 63.4277 c | 125.218 c | 252.074 c | $+81.646\text{ c}$ | $y < \hat{L}_{95}$ ($107 < 125.218$) | **Lower Breach (Overestimation)** | Stage 5 (>100 c) |

---

## 3. Detailed Engineering and Statistical Analysis

### 3.1 Observed Cycle ($T$) vs. True Remaining Useful Life ($y$)
In the NASA C-MAPSS FD001 benchmark test set, each engine $i$ is observed for a truncated operating duration $T_i$ (the last observed cycle). The true remaining operating life before failure is $y_i$, provided separately in `RUL_FD001.txt`. 
- For Unit 67: $T = 71$ operational cycles; $y = 77$ remaining cycles.
- For Unit 78: $T = 72$ operational cycles; $y = 107$ remaining cycles.
Confounding $T_i$ with $y_i$ was a typographical error in early drafts that is formally resolved by this erratum.

### 3.2 Exact Mathematical Breach Condition
In Split-Conformal prediction, given nominal confidence $1 - \alpha = 0.95$, calibration on the $n_{\text{cal}} = 4,070$ cycle residuals yields a non-conformity quantile:
$$\hat{q}_{95} = 63.4277\text{ cycles}$$
Because remaining life is physically non-negative, the two-sided conformal prediction interval $[\hat{L}_{95, i}, \; \hat{U}_{95, i}]$ is constructed as:
$$\hat{L}_{95, i} = \max(0, \; \hat{y}_i - \hat{q}_{95})$$
$$\hat{U}_{95, i} = \hat{y}_i + \hat{q}_{95}$$

For an engine to be covered, the true RUL must satisfy both bounds: $\hat{L}_{95, i} \le y_i \le \hat{U}_{95, i}$.
A **Lower Breach** occurs when:
$$y_i < \hat{L}_{95, i} = \max(0, \; \hat{y}_i - \hat{q}_{95})$$
Evaluating the four units:
- **Unit 15:** $83 < 92.163$ (Breach below lower bound by $9.163\text{ cycles}$)
- **Unit 23:** $113 < 133.583$ (Breach below lower bound by $20.583\text{ cycles}$)
- **Unit 67:** $77 < 77.217$ (Breach below lower bound by $0.217\text{ cycles}$)
- **Unit 78:** $107 < 125.218$ (Breach below lower bound by $18.218\text{ cycles}$)

In all four cases, the mathematical relation $y_i < \hat{L}_{95, i}$ holds unconditionally.

### 3.3 Physical Driver: Severe RUL Overestimation
A lower-bound breach occurs when the point prediction $\hat{y}_i$ substantially exceeds the true RUL $y_i$:
$$\hat{y}_i - y_i > \hat{q}_{95} = 63.4277\text{ cycles}$$
The model error $d_i = \hat{y}_i - y_i$ is positive and large ($+63.65\text{ c}$ to $+84.01\text{ c}$), indicating that the champion model substantially **overestimated** the remaining useful life of these four engines. 

In predictive maintenance engineering:
- **Overestimation ($\hat{y} > y$)** is the safety-critical hazard: the system predicts substantial remaining life, potentially causing operators to defer necessary overhaul or inspection.
- When an overestimation is extreme, the prediction interval is shifted upward, leaving the actual failure time below the interval.

### 3.4 Life-Stage Stratification & Containment in Healthy Regimes
- **Stage 4 (Mid-Life Operational, $51 \le y \le 100\text{ c}$):** Contains Unit 15 ($y=83$) and Unit 67 ($y=77$).
- **Stage 5 (Early-Life Healthy, $y > 100\text{ c}$):** Contains Unit 23 ($y=113$) and Unit 78 ($y=107$).
- **Late-Life Cohort ($y \le 50\text{ c}$, $N=33$ engines):** **Zero breaches.** Both 90% and 95% Split-Conformal intervals achieved $100.0\%$ ($33/33$) empirical containment across Stages 1, 2, and 3.
- Because all four breaches occurred on healthy engines with at least $77$ cycles of remaining life, the overestimations occurred on the early-to-mid life sensor plateau where degradation is not yet physically pronounced. None compromised near-failure airworthiness.

---

## 4. Preservation Policy & Archival Authority

1. **Immutability of Historical Report:**  
   The underlying report [`phase8_6_conformal_exchangeability_verification_v4.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v4.md) is preserved unchanged. It is not modified, rewritten, or deleted.
2. **Authoritative Status:**  
   This erratum document (`ERR-8.6-CONF-001`) is formally registered in the research governance audit trail as the permanent, authoritative companion to report v4.
