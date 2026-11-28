# VANGUARD Phase 8.6 — Data Governance, Population Isolation & Artifact Protection Specification
## Methodological Holdout Analysis, Clustered Sampling Mandate, and Immutability Controls

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Phase:** Phase 8.6 — Failure Risk Analysis & Asymmetric Loss  
**Document ID:** `reports/phase8/phase8_6/phase8_6_data_governance_and_isolation_v1.md`  
**Date:** November 8, 2026 (2026-11-08)  
**Author / Governance Lead:** Senior Research Scientist, Predictive Maintenance Engineer, Statistical Methodologist, and Independent Research Governance Auditor  
**Status:** **PREREGISTERED SPECIFICATION / PENDING PROJECT OWNER APPROVAL**

---

## 1. Epistemic Status of Evaluation Populations

A core tenet of research integrity in predictive maintenance is the strict separation between confirmatory hypotheses evaluated on untouched blind data and exploratory evaluations conducted on exposed datasets.

### 1.1 The Official FD001 Test Fleet is an Exposed Population
* In Phase 8.5, the file `data/raw/CMAPSS/RUL_FD001.txt` was unsealed to compute residual errors, MedAE, MAE, and sequential stability metrics across all 100 test engines.
* The test set's residual distributions, outlier engines (e.g., Units 23, 78), and life-stage cohort errors are now known to researchers.
* **Governing Rule:** Reusing the official 100 test engines in Phase 8.6 constitutes **retrospective exploratory validation**.
* Under no circumstances may Phase 8.6 documentation describe the official test set as an "untouched," "virgin," or "blind" holdout.

### 1.2 Exhaustion of FD001 Dataset & Holdout Availability Analysis
A comprehensive audit of repository data partitions was performed to determine whether an independent holdout population exists:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   FD001 DATA PARTITION EXHAUSTION AUDIT                                │
├───────────────────────────┬───────────────┬────────────────────────────────────────────────────────────┤
│ Partition / Dataset       │ Size / Units  │ Historical Exposure & Usability in Phase 8.6               │
├───────────────────────────┼───────────────┼────────────────────────────────────────────────────────────┤
│ train_FD001.txt (Full)    │ 100 engines   │ EXHAUSTED (SEEN IN TRAINING). Phase 7 champion was trained │
│                           │ 20,631 cycles │ on all 100 engines (model_configuration.json).             │
├───────────────────────────┼───────────────┼────────────────────────────────────────────────────────────┤
│ Phase 2 Validation Split  │ 20 engines    │ CONTAMINATED FOR CONFIRMATION. While separated in Phase 2, │
│ (split_report.md)         │ 4,070 cycles  │ Phase 7 trained on all 100 train engines; Phase 8.2 fitted │
│                           │               │ conformal calibrator on this partition.                    │
├───────────────────────────┼───────────────┼────────────────────────────────────────────────────────────┤
│ test_FD001.txt (Official) │ 100 engines   │ EXPOSED IN PHASE 8.5. Ground truth opened, residuals       │
│                           │ 13,096 cycles │ evaluated, and error non-monotonicity discovered.          │
├───────────────────────────┼───────────────┼────────────────────────────────────────────────────────────┤
│ Virgin Unexposed Holdout  │ 0 engines     │ NON-EXISTENT IN FD001. NASA supplied exactly 100 train and │
│                           │               │ 100 test engines for sub-dataset FD001.                    │
└───────────────────────────┴───────────────┴────────────────────────────────────────────────────────────┘
```

#### Prohibition Against Pseudo-Holdout Creation:
The protocol strictly forbids carving out a "new" holdout from `train_FD001.txt` (such as re-splitting the 20 Phase 2 validation engines). Because the Phase 7 champion model weights were optimized over the full 20,631 rows of `train_FD001.txt`, any evaluation on those engines would evaluate training memorization rather than true out-of-sample generalization.

#### Proposed Future Independent Validation Strategy:
To achieve genuinely independent confirmatory validation in future project phases, the protocol registers two viable external transfer options:
1. **Cross-Subdataset Transfer Validation:** Evaluate the frozen champion on single-operating-condition engines from C-MAPSS FD003 (which shares Sea-Level static operating conditions but includes an additional high-pressure compressor failure mode).
2. **Physics-Based Simulation Synthesis:** Generate a new synthetic turbofan fleet run-to-failure using NASA's Numerical Propulsion System Simulation (NPSS) framework configured with identical FD001 operating parameters.

---

## 2. Statistical Unit of Analysis & Clustered Resampling Mandate

### 2.1 The Repeated-Measures Problem in Sequential Telemetry
The sequential dataset (`phase8_5_sealed_test_predictions.csv`) comprises $13,096$ observation rows across 100 engines. The average engine contributes $130.96$ flight cycles, with individual trajectory lengths ranging from $31$ to $303$ cycles.

Consecutive cycles within an engine trajectory exhibit extreme longitudinal autocorrelation:
* Sensor measurements reflect cumulative physical wear that evolves gradually cycle-to-cycle.
* Rolling feature windows ($w=20$) create high deterministic overlap between adjacent feature vectors.
* Residual errors $e_{i,t}$ and $e_{i,t+1}$ are strongly correlated ($\rho > 0.95$).

### 2.2 Strict Prohibition on Cycle-Level Resampling
* **Prohibited Practice:** Sampling individual cycle rows randomly with replacement (cycle-level naive bootstrap).
* **Statistical Risk:** Naive cycle resampling destroys the longitudinal dependence structure, dramatically understates standard errors (by a factor of $\approx \sqrt{T} \approx 10\times$), manufactures artificially narrow confidence intervals, and creates false statistical significance.

### 2.3 Mandatory Engine-Level Clustered Bootstrap Design
All statistical uncertainty intervals, standard errors, and hypothesis tests for Phase 8.6 must strictly adhere to the following **Engine-Clustered Bootstrap Protocol**:

1. **Clustering Unit:** The physical engine unit (`unit_number` $\in \{1, \dots, 100\}$) is the fundamental resampling unit.
2. **Resampling Mechanism:** 
   - Draw $U = 100$ engine IDs with replacement from the set of unique test engines $\{1, \dots, 100\}$.
   - For each sampled engine ID $u^*$, include its entire temporal trajectory $t \in \{1, \dots, T_{u^*}\}$ intact with original temporal ordering preserved.
   - If an engine ID is selected $k$ times in a bootstrap sample, its complete trajectory appears $k$ times in that sample.
3. **Replication Count:** $B = 2,000$ bootstrap iterations for all primary and secondary endpoints.
4. **Deterministic Seed:** All random generators initialized with seed `42`.
5. **Confidence Interval Estimation:** Percentile bootstrap interval $[q_{0.025}^*, q_{0.975}^*]$ and bias-corrected accelerated (BCa) bootstrap interval where computationally tractable.

---

## 3. Finite-Sample Discrete Granularity in Small Cohorts

When evaluating critical late-life horizons on terminal snapshots ($N=100$), the sample sizes within critical wear states are small:
* Horizon $H_1$ ($y \le 10\text{ c}$): $N = 7$ engines ($7.0\%$ of fleet).
* Horizon $H_2$ ($y \le 30\text{ c}$): $N = 25$ engines ($25.0\%$ of fleet).
* Horizon $H_3$ ($y \le 50\text{ c}$): $N = 33$ engines ($33.0\%$ of fleet).

### Governance Rule for Small Sample Reporting:
1. In Horizon $H_1$ ($N=7$), a single misclassified engine changes the observed False-Safe Rate by $\Delta = 1/7 = 14.29\%$. Standard normal approximations are invalid.
2. For all binomial rate metrics evaluated on cohorts with $N < 50$ (such as $\text{DOR}$, $\text{FSR}$, $\text{UBBF}$), the protocol requires reporting **exact Clopper-Pearson 95% confidence intervals** derived from the Beta distribution:
   $$\text{CI}_{\text{lower}} = B\left(\frac{\alpha}{2}; k, N - k + 1\right)$$
   $$\text{CI}_{\text{upper}} = B\left(1 - \frac{\alpha}{2}; k + 1, N - k\right)$$
   where $k$ is the observed event count and $N$ is the cohort sample size.
3. Clustered bootstrap intervals must be presented side-by-side with exact binomial intervals to highlight discrete finite-sample sensitivity.

---

## 4. Protected Artifact Registry & Immutability Rules

The protocol enforces absolute, byte-level immutability for the six protected baseline assets:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                DESIGNATED PROTECTED ASSET IMMUTABILITY REGISTRY                        │
├───────────────────────────────────────────────────────────┬───────────┬────────────────────────────────┤
│ File Path                                                 │ Size (B)  │ Required SHA-256 Digest        │
├───────────────────────────────────────────────────────────┼───────────┼────────────────────────────────┤
│ models/phase7/final_xgboost_pipeline.joblib               │ 2,163,564 │ 9a440c6c5c54cb1c9471368869166c0│
│                                                           │           │ f037b8e121f54fc5551bb60eaa2a1a6│
│                                                           │           │ ce                             │
├───────────────────────────────────────────────────────────┼───────────┼────────────────────────────────┤
│ models/phase8/auxiliary/phase8_2_conformal_calibrator.joblib│ 65,710  │ d9ed1aa5e07209da642cf1e626dc11a│
│                                                           │           │ 30cf51411f9c0d1dfc4c562b5b98b77│
│                                                           │           │ 09                             │
├───────────────────────────────────────────────────────────┼───────────┼────────────────────────────────┤
│ data/raw/CMAPSS/train_FD001.txt                           │ 3,515,356 │ 963b5e22825b34d8b21c69e1aeb4af3│
│                                                           │           │ e647050eb672ee8834ba4b5d91d2de0│
│                                                           │           │ f8                             │
├───────────────────────────────────────────────────────────┼───────────┼────────────────────────────────┤
│ data/raw/CMAPSS/test_FD001.txt                            │ 2,228,855 │ 3cda7109ce17bafb5443f2ac926cfcf│
│                                                           │           │ 88154b941b8c4cf95eb55d1ddd6f528│
│                                                           │           │ 51                             │
├───────────────────────────────────────────────────────────┼───────────┼────────────────────────────────┤
│ data/raw/CMAPSS/RUL_FD001.txt                             │ 429       │ a19c8ec94931949d0485bdc35118206│
│                                                           │           │ e9c81c4547b422efb9cf86f4ceddbce│
│                                                           │           │ ca                             │
├───────────────────────────────────────────────────────────┼───────────┼────────────────────────────────┤
│ results/phase8/phase8_5_sealed_test_predictions.csv       │ 990,307   │ f3d386967df331b2eed391854d71009│
│                                                           │           │ 894d22eebe4b6f432035b05776f31ea│
│                                                           │           │ db                             │
└───────────────────────────────────────────────────────────┴───────────┴────────────────────────────────┘
```

### Protection Directives:
1. **Read-Only Ingestion:** All execution scripts must open protected assets with mode `'rb'` or `'r'`. In-place edits, overwrites, or modifications are prohibited.
2. **Pre- and Post-Execution Digest Audit:** Every future execution run of Phase 8.6 must recalculate and assert these exact SHA-256 digests before ingesting data and immediately before writing final reports.
3. **Sealed Result Immutability:** Preceding phase results (`phase8_5_lifestage_metrics.csv`, `phase8_5_trajectory_stability.csv`, `phase8_5_verification.json`) must remain permanently unmodified.

---

## 5. File System Layout & Output Path Separation

To prevent accidental namespace collisions or unintended overwrites of historical records, Phase 8.6 is strictly isolated in dedicated directory structures:

```text
VANGUARD/
├── reports/
│   └── phase8/
│       ├── phase8_5_... (historical frozen records)
│       └── phase8_6/                               <-- DEDICATED PHASE 8.6 REPORTS DIRECTORY
│           ├── phase8_6_research_protocol_v1.md
│           ├── phase8_6_metric_definitions_v1.md
│           ├── phase8_6_data_governance_and_isolation_v1.md
│           ├── phase8_6_acceptance_criteria_v1.md
│           ├── phase8_6_protocol_decision_register_v1.md
│           └── phase8_6_reconnaissance_report_v1.md
├── results/
│   └── phase8/
│       ├── phase8_5_... (historical frozen results)
│       └── phase8_6/                               <-- DEDICATED PHASE 8.6 RESULTS DIRECTORY
│           ├── phase8_6_failure_risk_metrics.csv    (future execution)
│           ├── phase8_6_asymmetric_loss_analysis.csv(future execution)
│           ├── phase8_6_hazard_contingency.csv      (future execution)
│           └── phase8_6_verification.json           (future execution)
├── src/
│   └── vanguard/
│       └── phase8/
│           └── phase8_6_failure_risk.py            <-- DEDICATED IMPLEMENTATION MODULE (future)
└── tests/
    └── phase8/
        └── test_phase8_6_failure_risk.py           <-- DEDICATED UNIT & INTEGRATION SUITE (future)
```

---

## 6. Reproducibility & Traceability Mandate

Future execution of the Phase 8.6 protocol must adhere to the following reproducibility standards:
1. **Seed Management:** Fixed pseudorandom seed `seed = 42` for all bootstrap resamples, data shuffles, and permutation tests.
2. **Environment Logging:** Full capture of execution environment metadata, including operating system, Python version, scikit-learn version, XGBoost version, NumPy version, and CPU hardware details.
3. **Independent Recalculation Verification:** An automated verification script must independently recalculate all summary metrics from raw residual arrays, verifying $0.000000$ numerical discrepancy before any research report is accepted for closure review.
4. **Transparent Code Provenance:** Implementation code must be fully causal, strictly organized into modular functions, accompanied by unit tests with $\ge 90\%$ branch coverage, and accompanied by an automated AST syntax and feature causality check.
