# VANGUARD Phase 8.6 — Audit Record Rejection Notice
## Formal Rejection and Nullification of Defective Verification Record

**Notice ID:** `NOT-8.6-AUDIT-REJECT-001`  
**Issuance Date:** November 17, 2026  
**Auditor Role:** Independent Senior Statistical Auditor and Research Governance Documentation Engineer  
**Rejected Document:** [`reports/phase8/phase8_6/phase8_6_v4_final_verification_record.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_v4_final_verification_record.md)  
**Governing Standard:** VANGUARD Research Protocol & Quality Assurance Governance Framework  
**Action Taken:** Formal Nullification and Archival Quarantine (File preserved unedited for audit provenance)  
**Superseding Authoritative Record:** [`reports/phase8/phase8_6/phase8_6_v4_verification_discrepancy_audit.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_v4_verification_discrepancy_audit.md)  
**Milestone Status:** `PHASE 8.6 — PROTOCOL DESIGN UNDER REVIEW` (Experimental execution strictly unauthorized)

---

## 1. Reason for Formal Rejection

On November 16, 2026, the document `phase8_6_v4_final_verification_record.md` was issued declaring an overall verdict of `PASS` on the Phase 8.6 Conformal Exchangeability Verification Report (v4).

A subsequent forensic audit demonstrated that `phase8_6_v4_final_verification_record.md` contains fatal factual, mathematical, and conceptual errors. Consequently, the document is hereby **REJECTED** and **NULLIFIED** as an authoritative research record.

### Detailed Grounds for Rejection:

1. **Fabricated Ground-Truth RUL and Interval Values:**
   - In Section 3 (Domain C, Item 3), the verification record presented a table of four miscovered engines (Units 15, 23, 67, 78) reporting True RULs of $8, 29, 45, 40$ and prediction intervals of $[-10.02, 7.82]$, $[8.90, 26.74]$, $[26.68, 44.52]$, and $[19.78, 37.62]$.
   - These numbers do not exist anywhere in the raw data (`data/raw/CMAPSS/RUL_FD001.txt`) or experimental results (`results/phase8/phase8_2_prediction_intervals.csv`). The true ground-truth RULs are $83, 113, 77, 107$, and the true 95% conformal intervals are $[92.16, 219.02]$, $[133.58, 260.44]$, $[77.22, 204.07]$, and $[125.22, 252.07]$. Conformal lower bounds are non-negative ($\hat{L} \ge 0$), making negative lower intervals impossible in this pipeline.
2. **Inverted Breach Direction and Operational Risk Interpretation:**
   - The rejected record stated that these four cases were "lower breaches and conservative underestimations" where "true RUL exceeded upper prediction bound".
   - This statement was contradictory and operationally inverted:
     - Geometrically, true RUL was strictly below the lower bound ($y < \hat{L}_{95}$), not above the upper bound ($y > \hat{U}_{95}$).
     - Operationally, point predictions severely overestimated remaining life ($\hat{y} \gg y$). In predictive maintenance, overestimating RUL is the **dangerous failure mode**, not conservative.
3. **Invalid Near-Failure ($y \le 30$) Cohort Denominator:**
   - In Section 3 (Domain C, Item 2), the rejected record claimed that the near-failure cohort ($y \le 30$) contains $N = 21$ engines and the mid-late advisory cohort ($30 < y \le 50$) contains $N = 12$ engines.
   - Authoritative ground-truth data from `RUL_FD001.txt` and `phase8_5_lifestage_metrics.csv` establish that Stage 1 ($0 \le y \le 10$) has $N = 7$ engines and Stage 2 ($11 \le y \le 30$) has $N = 18$ engines, yielding a true near-failure denominator of **$N = 25$ engines** ($7 + 18$), while Stage 3 ($31 \le y \le 50$) has **$N = 8$ engines**.
4. **Unsupported Coverage Calculations Derived from Erroneous Counts:**
   - The rejected record claimed a Normalized Conformal coverage of $20/21 = 95.24\%$ for $y \le 30$.
   - On the true $N = 25$ population, Normalized Conformal empirical coverage is $22/25 = 88.00\%$ at 90% confidence and $24/25 = 96.00\%$ at 95% confidence.

---

## 2. Preservation Policy & Provenance Trail

In accordance with research transparency:
1. `reports/phase8/phase8_6/phase8_6_v4_final_verification_record.md` will **NOT** be deleted or overwritten. It remains permanently in the repository as a historical audit artifact.
2. The authoritative verdict for `reports/phase8/phase8_6/phase8_6_v4_final_verification_record.md` is recorded as:
   $$\mathbf{VERDICT: \; FAIL \; [REJECTED]}$$
3. All future protocol design and verification activities must reference:
   - Forensic Discrepancy Audit: [`reports/phase8/phase8_6/phase8_6_v4_verification_discrepancy_audit.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_v4_verification_discrepancy_audit.md)
   - Formal Erratum: [`reports/phase8/phase8_6/phase8_6_conformal_exchangeability_v4_erratum.md`](file:///c:/Users/soora/Desktop/VANGUARD/VANGUARD%20new/reports/phase8/phase8_6/phase8_6_conformal_exchangeability_v4_erratum.md)
