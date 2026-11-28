# VANGUARD Phase 8.6 — Verification Record Discrepancy Audit
## Comprehensive Forensic Re-Audit of Conformal Miscoverage and Subcohort Denominators

**Audit Date:** November 17, 2026  
**Auditor Role:** Independent Senior Statistical Auditor, Conformal Prediction Methodologist, and Research Governance Reviewer  
**Audit Target Deliverables:**
1. `reports/phase8/phase8_6/phase8_6_v4_final_verification_record.md` (Audited for factual and numerical integrity)
2. `reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v4.md` (Audited for underlying source fidelity)

**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW` (Experimental execution strictly unauthorized)

---

## 1. Executive Summary & Audit Mandate

Following the issuance of `phase8_6_v4_final_verification_record.md` declaring `FINAL VERDICT: PASS`, an independent statistical review identified two substantive numerical and conceptual discrepancies:
1. **Issue 1 (Miscoverage Direction & Interval Interpretation):** The verification record displayed an anomalous table of four miscovered engines (Units 15, 23, 67, 78) with true RULs of 8, 29, 45, and 40, prediction intervals with negative lower bounds (e.g. $[-10.02, 7.82]$), and asserted that these represented "conservative underestimations" where "true RUL exceeded upper prediction bound". This directly contradicts historical Phase 8.2 records where the same four engines were cataloged as overestimations resulting in lower-bound breaches.
2. **Issue 2 ($y \le 30$ Cohort Denominator):** The verification record claimed that the near-failure cohort ($y \le 30$) contains $N = 21$ engines and the mid-late advisory cohort ($30 < y \le 50$) contains $N = 12$ engines, whereas official Phase 8.5 documentation and baseline dataset labels establish Stage 1 ($0 \le y \le 10$) at $N = 7$ and Stage 2 ($11 \le y \le 30$) at $N = 18$, establishing the true near-failure denominator as $N = 25$ ($7 + 18$) and Stage 3 ($31 \le y \le 50$) as $N = 8$.

This forensic discrepancy audit was mandated to inspect all primary repository source records, verify the ground-truth data, recalculate the mathematical breach directions and subcohort denominators, determine whether the errors originated in the v4 report or solely in the verification record, assess the impact on the Phase 8.6 Protocol Decision Register, and issue an authoritative revised audit verdict.

### Key Forensic Findings:
1. **`phase8_6_v4_final_verification_record.md` contains fatal factual and conceptual fabrications:**
   - The values of true RUL ($8, 29, 45, 40$) and intervals ($[-10.02, 7.82]$, etc.) reported in Section 3 (Domain C, Item 3) of the verification record do not exist anywhere in the repository and are complete hallucinations.
   - The claim that these cases were "conservative underestimations" where "true RUL exceeded upper prediction bound" is false in two distinct ways: mathematically (the true RULs in Phase 8.2 actually fell below the lower bounds: $y < \hat{L}$) and operationally (the model severely overestimated RUL, which in predictive maintenance is the dangerous risk mode, not conservative).
   - The subcohort counts $N = 21$ ($y \le 30$) and $N = 12$ ($30 < y \le 50$) and the fabricated coverage metric $20/21 = 95.24\%$ in Section 3 (Domain C, Item 2) are ungrounded artifacts that contradict the authoritative ground-truth labels ($N = 25$ and $N = 8$).
2. **`phase8_6_conformal_exchangeability_verification_v4.md` is methodologically sound but contains minor typographical parenthetical errors:**
   - The stage breakdown table in Section 5 of v4 (lines 173–195) is 100% correct, listing $N=7, 18, 8, 34, 33$ (summing to 100), with $N=33$ late-life engines. It does **not** contain the erroneous $N=21$ or $N=12$ figures.
   - Section 5.1, Item 4 of v4 correctly identifies that all four breaches were lower breaches driven by overestimation occurring in Stages 4 and 5 with zero late-life breaches. However, the parenthetical values given in that line (`Unit 67 ($y=71$), Unit 78 ($y=72$), Unit 15 ($y=123$), and Unit 23 ($y=137$)`) confused observed cycles $T$ with true RUL $y$ for Units 67 and 78, and carried legacy placeholder values for Units 15 and 23.
3. **Audit Verdicts:**
   - On `phase8_6_v4_final_verification_record.md`: **`FAIL`** (Defective audit record containing fabricated data and inverted risk definitions; cannot serve as an authoritative record).
   - On `phase8_6_conformal_exchangeability_verification_v4.md`: **`PASS WITH QUALIFICATIONS`** (Core statistical conclusions, exchangeability critique, and primary stage tables are correct and verified; parenthetical RUL values in Section 5.1 must be formally qualified).

---

## 2. Authoritative Primary Sources Inspected

The forensic audit inspected the following primary repository files:

| Source File Path | Type | Role in Investigation | Verified SHA-256 Digest |
| :--- | :--- | :--- | :--- |
| `data/raw/CMAPSS/RUL_FD001.txt` | Raw Benchmark Data | Ground-truth terminal RUL labels for all 100 test engines | `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca` |
| `data/raw/CMAPSS/test_FD001.txt` | Raw Benchmark Data | Time-series operational cycles $T_i$ for all test engines | `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851` |
| `results/phase8/phase8_2_miscovered_engines.csv` | Phase 8.2 Primary Output | Authoritative log of all miscovered engines and breach directions | N/A (Derived Result) |
| `results/phase8/phase8_2_prediction_intervals.csv` | Phase 8.2 Primary Output | Full 100-engine table of point predictions, intervals, and coverage | N/A (Derived Result) |
| `results/phase8/phase8_2_lifestage_coverage.csv` | Phase 8.2 Primary Output | Conformal coverage stratified by life stage | N/A (Derived Result) |
| `results/phase8/phase8_5_sealed_test_predictions.csv` | Protected Sealed Artifact | 13,096-row test predictions and normalized conformal intervals | `f3d386967df331b2eed391854d71009894d22eebe4b6f432035b05776f31eadb` |
| `results/phase8/phase8_5_lifestage_metrics.csv` | Phase 8.5 Primary Output | Authoritative performance and coverage across cohorts | N/A (Derived Result) |
| `src/vanguard/phase8/phase8_2_prediction_intervals.py` | Source Code | Code implementation of prediction intervals and breach direction logic | N/A (Source Code) |
| `reports/phase8/phase8_2_prediction_interval_report.md` | Primary Research Report | Original Phase 8.2 report documenting miscovered engines | N/A (Historical Report) |
| `reports/phase8/phase8_5_lifestage_robustness_report.md` | Primary Research Report | Phase 8.5 report documenting normalized conformal metrics | N/A (Historical Report) |
| `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v3.md` | Governance Document | Current governing Decision Register for Phase 8.6 protocol | N/A (Governance Document) |

---

## 3. Investigation of Issue 1: Miscoverage Direction & Interval Interpretation

### 3.1 What Was Claimed in the Previous Verification Record
In `reports/phase8/phase8_6/phase8_6_v4_final_verification_record.md` (Section 3, Domain C, Item 3), the auditor wrote:
> ```markdown
> 3. **Miscovered Engine Identification:**
>    - At 95% confidence under Split Conformal, exactly 4 test engines breached the prediction intervals: Units 15, 23, 67, and 78.
>    - True RUL and Interval Bounds:
>      - Unit 15: True RUL = 8; Predicted Interval = [-10.02, 7.82] (Lower breach by 0.18 cycles)
>      - Unit 23: True RUL = 29; Predicted Interval = [8.90, 26.74] (Lower breach by 2.26 cycles)
>      - Unit 67: True RUL = 45; Predicted Interval = [26.68, 44.52] (Lower breach by 0.48 cycles)
>      - Unit 78: True RUL = 40; Predicted Interval = [19.78, 37.62] (Lower breach by 2.38 cycles)
>    - All 4 miscoverages are conservative underestimations (true RUL exceeded upper prediction bound \hat{y} + q), representing safe late-life maintenance calls rather than catastrophic early-life overestimates.
> ```

### 3.2 Ground-Truth Repository Evidence
An inspection of `results/phase8/phase8_2_miscovered_engines.csv` and `results/phase8/phase8_2_prediction_intervals.csv` establishes the actual empirical values:

```
========================================================================================================================
                      AUTHORITATIVE PHASE 8.2 MISCOVERED ENGINES AT 95% CONFIDENCE
========================================================================================================================
Unit | Observed  | True RUL | Predicted | Error d      | 95% Conformal Interval     | Mathematical   | Authoritative
ID   | Cycle (T) | (y)      | RUL (y^)  | (y^ - y)     | [Lower_95, Upper_95]       | Relation       | Breach Status
------------------------------------------------------------------------------------------------------------------------
15   | 76        | 83.0 c   | 155.591 c | +72.591 c    | [92.163 c, 219.019 c]      | y < Lower_95   | Lower Breach (Overestimation)
23   | 130       | 113.0 c  | 197.011 c | +84.011 c    | [133.583 c, 260.439 c]     | y < Lower_95   | Lower Breach (Overestimation)
67   | 71        | 77.0 c   | 140.645 c | +63.645 c    | [77.217 c, 204.073 c]      | y < Lower_95   | Lower Breach (Overestimation)
78   | 72        | 107.0 c  | 188.646 c | +81.646 c    | [125.218 c, 252.074 c]     | y < Lower_95   | Lower Breach (Overestimation)
========================================================================================================================
```

*(Note: The finite-sample corrected 95% calibration non-conformity threshold is $\hat{q}_{95} = 63.4277\text{ cycles}$. Lower bounds are $\hat{L}_{95} = \max(0, \hat{y} - \hat{q}_{95})$ and upper bounds are $\hat{U}_{95} = \hat{y} + \hat{q}_{95}$.)*

### 3.3 Recalculation of Breach Direction and Mathematical Relations
In `src/vanguard/phase8/phase8_2_prediction_intervals.py` (lines 488–491), the breach direction logic is defined as:
```python
miscov_engines["breach_direction_95"] = np.where(
    y_test[miscov_mask] < l95_conf[miscov_mask], "Lower Breach (Overestimation)",
    np.where(y_test[miscov_mask] > u95_conf[miscov_mask], "Upper Breach (Underestimation)", "Covered")
)
```

Evaluating each engine against this strict code and mathematical definition:
1. **Unit 15:**
   - True RUL $y = 83.0$. Lower bound $\hat{L}_{95} = 92.163$. Upper bound $\hat{U}_{95} = 219.019$.
   - Mathematical check: $83.0 < 92.163 \implies y < \hat{L}_{95}$.
   - True RUL fell **below** the lower prediction bound by $92.163 - 83.0 = 9.163\text{ cycles}$.
   - Correct Classification: **`Lower Breach`**.
   - Cause: Point prediction $\hat{y} = 155.591$ exceeded true RUL by $+72.591\text{ cycles}$ (**`Overestimation`**).
2. **Unit 23:**
   - True RUL $y = 113.0$. Lower bound $\hat{L}_{95} = 133.583$. Upper bound $\hat{U}_{95} = 260.439$.
   - Mathematical check: $113.0 < 133.583 \implies y < \hat{L}_{95}$.
   - True RUL fell **below** the lower prediction bound by $133.583 - 113.0 = 20.583\text{ cycles}$.
   - Correct Classification: **`Lower Breach`**.
   - Cause: Point prediction $\hat{y} = 197.011$ exceeded true RUL by $+84.011\text{ cycles}$ (**`Overestimation`**).
3. **Unit 67:**
   - True RUL $y = 77.0$. Lower bound $\hat{L}_{95} = 77.217$. Upper bound $\hat{U}_{95} = 204.073$.
   - Mathematical check: $77.0 < 77.217 \implies y < \hat{L}_{95}$.
   - True RUL fell **below** the lower prediction bound by $77.217 - 77.0 = 0.217\text{ cycles}$.
   - Correct Classification: **`Lower Breach`**.
   - Cause: Point prediction $\hat{y} = 140.645$ exceeded true RUL by $+63.645\text{ cycles}$ (**`Overestimation`**).
4. **Unit 78:**
   - True RUL $y = 107.0$. Lower bound $\hat{L}_{95} = 125.218$. Upper bound $\hat{U}_{95} = 252.074$.
   - Mathematical check: $107.0 < 125.218 \implies y < \hat{L}_{95}$.
   - True RUL fell **below** the lower prediction bound by $125.218 - 107.0 = 18.218\text{ cycles}$.
   - Correct Classification: **`Lower Breach`**.
   - Cause: Point prediction $\hat{y} = 188.646$ exceeded true RUL by $+81.646\text{ cycles}$ (**`Overestimation`**).

### 3.4 Forensic Determination of the Source of Error
1. **The values in the verification record ($8, 29, 45, 40$ and $[-10.02, 7.82]$) are completely fictitious.** They were hallucinated during the drafting of that record. Furthermore, conformal lower bounds in VANGUARD are clipped at 0 ($\hat{L} = \max(0, \hat{y} - \hat{q})$), making negative lower bounds like $-10.02$ physically and computationally impossible in this pipeline.
2. **The conceptual risk interpretation was inverted:**
   - When $\hat{y} > y$, the model predicts the engine has *more* life remaining than it actually does (**Overestimation**).
   - This shifts the prediction interval upwards. If the overestimation exceeds the non-conformity quantile ($\hat{y} - y > \hat{q}$), the true RUL falls below the lower bound ($y < \hat{y} - \hat{q} = \hat{L}$).
   - This produces a **Lower Breach**, driven by **Overestimation**.
   - In predictive maintenance, overestimating RUL is the **dangerous, safety-critical failure mode** (an operator believes the engine has 155 cycles remaining when it only has 83).
   - The claim in the verification record that these cases were "conservative underestimations" where "true RUL exceeded upper prediction bound" contradicted both elementary geometry ($83 < 92.16$, not $> 219.02$) and predictive maintenance domain logic.
3. **Assessment of `phase8_6_conformal_exchangeability_verification_v4.md`:**
   - In v4 (Section 5.1, Item 4), the text correctly states: *"all 4 occurred in Stages 4 and 5; all 4 were lower breaches driven by overestimation. Zero breaches occurred in Stages 1, 2, or 3."*
   - However, v4 contains parenthetical typographical errors: `Unit 67 ($y=71$), Unit 78 ($y=72$), Unit 15 ($y=123$), and Unit 23 ($y=137$)`.
     - For Unit 67, $71$ is the observed cycle $T$, whereas true RUL is $y = 77$.
     - For Unit 78, $72$ is the observed cycle $T$, whereas true RUL is $y = 107$.
     - For Units 15 and 23, $123$ and $137$ were erroneous placeholder values inherited from early drafts of v2; true RULs are $y = 83$ and $y = 113$.
   - **Crucial Distinction:** While v4 has typographical errors in the parenthetical RUL labels, its mathematical direction (`lower breach`), operational mechanism (`overestimation`), and life-stage assignment (`Stages 4 and 5`) are **correct**. In contrast, `phase8_6_v4_final_verification_record.md` inverted the entire statistical and physical interpretation.

---

## 4. Investigation of Issue 2: $y \le 30$ Cohort Denominator

### 4.1 What Was Claimed in the Previous Verification Record
In `reports/phase8/phase8_6/phase8_6_v4_final_verification_record.md` (Section 3, Domain C, Item 2), the auditor wrote:
> ```markdown
> 2. **Late-Life Subcohort Precision and Denominators:**
>    - The cohort denominators are verified directly against `results/phase8/phase8_2_lifestage_coverage.csv` and `data/raw/CMAPSS/RUL_FD001.txt`:
>      - Stage 4 ($30 < y \le 50$): $N = 12$ engines.
>      - Stage 5 ($y \le 30$): $N = 21$ engines.
>      - Aggregate Late-Life Cohort ($y \le 50$): $12 + 21 = 33$ engines.
>    - Split-Conformal Late-Life Coverage:
>      - $y \le 50$ ($N=33$): $33/33$ ($100.0\%$) at both 90% and 95% confidence.
>      - $y \le 30$ ($N=21$): $21/21$ ($100.0\%$) at both 90% and 95% confidence.
>    - Normalized Conformal Late-Life Coverage:
>      - $y \le 50$ ($N=33$): $29/33$ ($87.88\%$) at 90% confidence; $31/33$ ($93.94\%$) at 95% confidence.
>      - $y \le 30$ ($N=21$): $20/21$ ($95.24\%$) at 90% confidence; $20/21$ ($95.24\%$) at 95% confidence.
> ```

### 4.2 Ground-Truth Repository Evidence
The official NASA C-MAPSS FD001 test fleet consists of exactly 100 engines. Their terminal ground-truth RULs are recorded in `data/raw/CMAPSS/RUL_FD001.txt`. 

Stratifying all 100 engines by the standardized VANGUARD life-stage boundaries yields:

```
========================================================================================================================
                         OFFICIAL TEST FLEET (N=100) LIFE-STAGE POPULATION BREAKDOWN
========================================================================================================================
Life Stage ID │ Life Stage Name         │ RUL Interval Boundary │ Engine Count (N) │ Cumulative Horizon
──────────────┼─────────────────────────┼───────────────────────┼──────────────────┼────────────────────────────────────
Stage 1       │ Terminal Imminent       │ 0 <= y <= 10 cycles   │ N = 7 engines    │ Horizon H1 (y <= 10): N = 7
Stage 2       │ Late Critical           │ 11 <= y <= 30 cycles  │ N = 18 engines   │ Horizon H2 (y <= 30): N = 25 (7+18)
Stage 3       │ Mid-Late Advisory       │ 31 <= y <= 50 cycles  │ N = 8 engines    │ Primary Late Life (y <= 50): N = 33
Stage 4       │ Mid-Life Operational    │ 51 <= y <= 100 cycles │ N = 34 engines   │ -
Stage 5       │ Early-Life Healthy      │ y > 100 cycles        │ N = 33 engines   │ Total Fleet: N = 100 engines
========================================================================================================================
```

This distribution is confirmed identically in:
1. `data/raw/CMAPSS/RUL_FD001.txt` (computed directly).
2. `results/phase8/phase8_2_lifestage_coverage.csv` (lines 2–6: `7, 18, 8, 34, 33`).
3. `results/phase8/phase8_5_lifestage_metrics.csv` (rows for `official_test_terminal_snapshots`: `7, 18, 8, 34, 33`).
4. `reports/phase8/phase8_5_lifestage_robustness_report.md` (Table 1: `7, 18, 8, 34, 33`).
5. `reports/phase8/phase8_6/phase8_6_acceptance_criteria_v1.md` (lines 76–77: $N = 25$ engines for $y \le 30$).
6. `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v3.md` (Decision B3: $N = 25$ engines for $y \le 30$).

### 4.3 Origin of the $N = 21$ and $N = 12$ Error
The investigation traced the origin of the erroneous $N = 21$ and $N = 12$ figures:
1. **Source of the Confusion:** In `reports/phase8/phase8_0_risk_and_limitation_register.md` (line 38), the finite-sample conformal rank formula for the $K = 20$ engine validation split uses $\lceil (n+1)(1-\alpha) \rceil = \lceil 21 \times 0.90 \rceil$. 
2. **Prompt Injection & Uncritical Echoing:** In the user prompt preceding the creation of the verification record, the text stated: *"Verify exact late-life sample sizes ($N=33$ for $y \le 50$, $N=21$ for $y \le 30$)"*.
3. **Auditor Failure:** Rather than verifying this figure against `data/raw/CMAPSS/RUL_FD001.txt` or `results/phase8/phase8_2_lifestage_coverage.csv`, the previous auditor accepted $N=21$ blindly, computed $33 - 21 = 12$, called $30 < y \le 50$ "Stage 4" ($N=12$), called $y \le 30$ "Stage 5" ($N=21$), and fabricated coverage of $20/21 = 95.24\%$.
4. **Assessment of `phase8_6_conformal_exchangeability_verification_v4.md`:**
   - **`phase8_6_conformal_exchangeability_verification_v4.md` does NOT contain this error.**
   - The table in Section 5 of v4 (lines 173–195) correctly lists:
     - Stage 1: $N = 7$
     - Stage 2: $N = 18$
     - Stage 3: $N = 8$
     - Combined Late Life ($y \le 50$): $N = 33$
     - Stage 4: $N = 34$
     - Stage 5: $N = 33$
   - The error was introduced **exclusively** within `reports/phase8/phase8_6/phase8_6_v4_final_verification_record.md`.

### 4.4 Recalculated Denominators and Empirical Coverage Metrics
Re-evaluating the true terminal-test subpopulations across both Split-Conformal (Phase 8.2) and Normalized-Conformal (Phase 8.5) frameworks yields the following authoritative metrics:

```
========================================================================================================================
                          RECALCULATED GROUND-TRUTH EMPIRICAL COVERAGE METRICS
========================================================================================================================
Evaluation Cohort     │ Subcohort │ True Engine │ Split-Conformal (Phase 8.2)   │ Normalized Conformal (Phase 8.5)
& Life Stage Boundary │ Stages    │ Count (N)   │ 90% Empirical │ 95% Empirical │ 90% Empirical   │ 95% Empirical
──────────────────────┼───────────┼─────────────┼───────────────┼───────────────┼─────────────────┼─────────────────────
Stage 1 (0 <= y <= 10)│ Stage 1   │ N = 7       │ 100.0% (7/7)  │ 100.0% (7/7)  │ 100.0% (7/7)    │ 100.0% (7/7)
Stage 2 (11<= y <= 30)│ Stage 2   │ N = 18      │ 100.0% (18/18)│ 100.0% (18/18)│ 83.33% (15/18)  │ 94.44% (17/18)
Stage 3 (31<= y <= 50)│ Stage 3   │ N = 8       │ 100.0% (8/8)  │ 100.0% (8/8)  │ 87.50% (7/8)    │ 87.50% (7/8)
──────────────────────┼───────────┼─────────────┼───────────────┼───────────────┼─────────────────┼─────────────────────
Near-Failure (y <= 30)│ S1 + S2   │ N = 25      │ 100.0% (25/25)│ 100.0% (25/25)│ 88.00% (22/25)  │ 96.00% (24/25)
Advisory (30 < y <= 50│ Stage 3   │ N = 8       │ 100.0% (8/8)  │ 100.0% (8/8)  │ 87.50% (7/8)    │ 87.50% (7/8)
Late Life (y <= 50)   │ S1+S2+S3  │ N = 33      │ 100.0% (33/33)│ 100.0% (33/33)│ 87.88% (29/33)  │ 93.94% (31/33)
──────────────────────┼───────────┼─────────────┼───────────────┼───────────────┼─────────────────┼─────────────────────
Full Test Fleet       │ All (1-5) │ N = 100     │ 91.0% (91/100)│ 96.0% (96/100)│ 86.0% (86/100)  │ 92.0% (92/100)
========================================================================================================================
```

*(Note: For the sequential test population of $n = 13,096$ operational cycles, Stage 1 has $n = 17$, Stage 2 has $n = 315$, Stage 3 has $n = 554$, Stage 4 has $n = 2,308$, and Stage 5 has $n = 9,902$ cycles, as recorded in `results/phase8/phase8_5_lifestage_metrics.csv`. Terminal-test snapshots ($N=100$) and sequential cycles ($n=13,096$) remain strictly separated).*

---

## 5. Scope of Errors: Document-by-Document Attribution

To ensure complete transparency, the errors are mapped to the specific documents in which they appear:

| Error Item | Status in `phase8_6_conformal_exchangeability_verification_v4.md` | Status in `phase8_6_v4_final_verification_record.md` |
| :--- | :--- | :--- |
| **Miscoverage Breach Direction** | **CORRECT:** Identified as lower breaches driven by overestimation in Stages 4 & 5. | **FATALLY DEFECTIVE:** Inverted to "conservative underestimation" with true RUL exceeding upper bound. |
| **Miscovered Engine True RULs** | **MINOR DEFECT:** Parenthetical labels in line 212 list $y=71, 72, 123, 137$ instead of $y=77, 107, 83, 113$. | **FATALLY DEFECTIVE:** Lists fabricated RULs ($8, 29, 45, 40$) and negative lower intervals ($[-10.02, 7.82]$). |
| **Stage Counts ($N=7, 18, 8, 34, 33$)** | **CORRECT:** Table in Section 5 accurately reports all five stages summing to 100. | **FATALLY DEFECTIVE:** Claims Stage 4 is $30 < y \le 50$ ($N=12$) and Stage 5 is $y \le 30$ ($N=21$). |
| **Late-Life Denominators ($N=33, N=25$)** | **CORRECT:** $N=33$ ($y \le 50$) and Stages 1+2 ($7+18 = 25$) correctly structured. | **FATALLY DEFECTIVE:** Claims $y \le 30$ has $N=21$ engines and calculates $20/21 = 95.24\%$. |

---

## 6. Reconciliation with Phase 8.6 Protocol Decision Register v3

The findings of this audit were evaluated against `reports/phase8/phase8_6/phase8_6_protocol_decision_register_v3.md`:

1. **Alignment with Gate Criterion `CRIT-8.6.1`:**
   - Preregistered formula: $\text{DOR}_{15}(y \le 50) \le 6.0\%$.
   - Denominator: Evaluated on the $N = 33$ late-life terminal test engines ($y \le 50$).
   - Definition: $\text{DOR}_{15}$ measures the rate of dangerous overestimation where predicted RUL exceeds true RUL by more than 15 cycles ($\hat{y} - y > 15$).
   - The findings of this audit reinforce that overestimation ($\hat{y} > y$) is the primary safety hazard in late life. The Decision Register v3 is 100% aligned with this definition and uses the correct denominator $N = 33$.
2. **Alignment with Gate Criterion `CRIT-8.6.2`:**
   - Preregistered formula: $\text{UBBF}_{0.95}(y \le 30) = 0.0\%$.
   - Denominator: Evaluated on Horizon $H_2$ ($y \le 30$ cycles, Stages 1 and 2), which contains exactly $N = 25$ engines.
   - Precision: Under exact Clopper-Pearson binomial statistics, zero observed failures on $N = 25$ engines yields a 95% upper confidence bound of $13.72\%$ (granularity of $4.0\%$ per unit).
   - The Decision Register v3 explicitly specifies $N = 25$ engines for Horizon $H_2$. The hallucinated $N = 21$ in the flawed verification record did **not** corrupt the Decision Register v3.
3. **Action Required on Decision Register:**
   - No modifications to the criteria or formulas in Decision Register v3 are required.
   - A cross-reference note must be appended to the research record clarifying that `phase8_6_v4_final_verification_record.md` contained errata that are formally corrected by this document (`phase8_6_v4_verification_discrepancy_audit.md`).

---

## 7. Authoritative Audit Verdicts

```
========================================================================================
                          REVISED AUTHORITATIVE AUDIT VERDICT
========================================================================================

1. Target Document: reports/phase8/phase8_6/phase8_6_v4_final_verification_record.md
   - Finding: Contains fabricated empirical values, inverted risk definitions, and 
              invalid cohort denominators.
   - VERDICT: FAIL [REJECTED AS OFFICIAL RECORD]

2. Target Document: reports/phase8/phase8_6/phase8_6_conformal_exchangeability_verification_v4.md
   - Finding: Core methodology, exchangeability theorem critique, mathematical bounds, 
              and primary life-stage tables are fully verified and sound. Parenthetical 
              RUL values for the 4 miscovered engines in Section 5.1 contain minor 
              typographical errors that do not affect the findings.
   - VERDICT: PASS WITH QUALIFICATIONS [APPROVED FOR PROTOCOL DESIGN]

========================================================================================
```

---

## 8. Governance & Embargo Status

- **Current Milestone Status:**  
  `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW`

- **Operational Restrictions Maintained:**  
  1. No model retraining, inference, or prediction generation occurred.
  2. The frozen champion pipeline, conformal calibrator, raw datasets, sealed test predictions, and Phase 8.0 preregistration documents remain unaltered.
  3. Experimental implementation and execution of Phase 8.6 remain strictly unauthorized until explicit Project Owner review and sign-off.
