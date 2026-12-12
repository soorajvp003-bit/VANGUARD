# VANGUARD Phase 8.0 — Dataset & Validation Strategy Specification

**Project:** VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset:** NASA C-MAPSS FD001  
**Phase:** Phase 8.0 (Experimental Protocol Design & Preregistration)  
**Date:** November 5, 2026  
**Auditor / Lead Scientist:** Senior Machine Learning Research Scientist, Predictive Maintenance Specialist & Statistical Validation Engineer  

---

## 1. Dataset Provenance & Environmental Architecture

Phase 8 executes strictly on the standardized NASA Commercial Modular Aero-Propulsion System Simulation (C-MAPSS) **FD001** sub-dataset. The data architecture and cryptographic baseline references are established below:

```
┌────────────────────────────────────────────────────────────────────────┐
│                     NASA C-MAPSS FD001 DATA FLEET                      │
├───────────────────────────────────┬────────────────────────────────────┤
│     DEVELOPMENT & CALIBRATION     │        OFFICIAL EVALUATION         │
│          (100 Engines)            │           (100 Engines)            │
├───────────────────────────────────┼────────────────────────────────────┤
│ • File: data/raw/CMAPSS/          │ • Trajectories: data/raw/CMAPSS/   │
│   train_FD001.txt                 │   test_FD001.txt                   │
│ • Observations: 20,631 rows       │ • Observations: 13,096 rows        │
│ • Operating condition: Sea Level  │ • Operating condition: Sea Level   │
│ • Fault mode: HPC Degradation     │ • Fault mode: HPC Degradation      │
│ • Target: Run-to-failure (y=0)    │ • Terminal Ground Truth:           │
│ • Partitions (Phase 2 Split):     │   data/raw/CMAPSS/RUL_FD001.txt    │
│   - 80 Dev Engines (16,561 rows)  │ • Terminal Instances: N = 100      │
│   - 20 Val Engines (4,070 rows)   │ • Terminal Target Range: [7, 145]  │
└───────────────────────────────────┴────────────────────────────────────┘
```

---

## 2. Target Variable Definitions & Reconstruction

### 2.1 Training Target Construction
For development trajectories in `train_FD001.txt`, remaining useful life is calculated as uncapped linear run-to-failure cycles:
$$y_i(t) = T_i - t, \quad \forall t \in [1, T_i]$$
where $T_i = \max_t(\text{cycle})$ for engine $i$. In the Phase 7 champion model, target capping was disabled, yielding a training target distribution spanning $y \in [0, 361\text{ cycles}]$ with sample mean $\mu_y = 107.81\text{ cycles}$.

### 2.2 Test Target Reconstruction
For test trajectories in `test_FD001.txt`, observations are censored at cycle $T_i^{\text{test}}$ prior to failure. The official benchmark ground truth $RUL_i^{\text{ref}}$ from `RUL_FD001.txt` provides the exact remaining useful life at the terminal cycle:
$$y_i(T_i^{\text{test}}) = RUL_i^{\text{ref}}, \quad \forall i \in \{1, \dots, 100\}$$
Verified properties of `RUL_FD001.txt`:
- Sample count: Exactly $N = 100\text{ values}$ (1-to-1 matching `unit_number` $1 \dots 100$).
- Target mean: Exactly **$75.520\text{ cycles}$** ($\sum_{i=1}^{100} y_i = 7,552$).
- Target range: Minimum = $7\text{ cycles}$ (Engine 31), Maximum = $145\text{ cycles}$ (Engine 57).
- Target variance: Population (`ddof=0`) = $1,726.870$; Sample (`ddof=1`) = $1,744.313$.

For intra-trajectory test evaluations (evaluating cycles prior to terminal censorship), test RUL is reconstructed via:
$$y_i(t) = T_i^{\text{test}} + RUL_i^{\text{ref}} - t, \quad \forall t \in [1, T_i^{\text{test}}]$$
spanning all $13,096$ test observations (range: $7$ to $340\text{ cycles}$).

---

## 3. Engine-Level Partitioning & Leakage Prevention Rules

In predictive maintenance of mechanical systems, observations from the same unit across cycles exhibit profound physical autocorrelation. Random row-level splitting causes massive data leakage and optimistically biased generalization claims. Phase 8 enforces the following structural boundaries:

1. **Strict Engine Disjointness**:
   Every training, calibration, and test partition must satisfy:
   $$\text{EngineIDs}(A) \cap \text{EngineIDs}(B) = \emptyset, \quad \forall A \neq B$$
2. **Absolute Test Set Insulation**:
   - The official test dataset (`test_FD001.txt` and `RUL_FD001.txt`) is strictly reserved for final out-of-sample evaluation.
   - **Zero test labels or test trajectory statistics may be consulted** for calibration non-conformity fitting, quantile scaling, hyperparameter tuning, or threshold selection.
3. **Causal Feature Engineering Isolation**:
   - Trailing feature windows ($w \in \{5, 10, 20\}$) must never consult future cycles ($t' > t$).
   - Rolling statistics must be computed strictly within each engine trajectory and must reset at engine boundaries.
4. **Fold-Safe Preprocessing**:
   - The median imputer (`SimpleImputer(strategy='median')`) must be fitted exclusively on the designated training partition and applied statelessly to calibration or test matrices.

---

## 4. Conformal Calibration Partitioning Strategy

Conformal prediction interval estimation requires non-conformity scores $s_i = |y_i - \hat{y}_i|$ evaluated on calibration instances that were **not** used to train the point predictor. To guarantee statistical validity without retraining the frozen Phase 7 champion, Phase 8 evaluates two complementary, leak-free calibration strategies:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   PHASE 8 CONFORMAL CALIBRATION REGIMES                │
├───────────────────────────────────┬────────────────────────────────────┤
│   STRATEGY A: INDUCTIVE SPLIT     │     STRATEGY B: GROUPED CV+        │
│   (Held-Out Validation Engines)   │   (Development Fold Orchestration) │
├───────────────────────────────────┼────────────────────────────────────┤
│ • Calibration Cohort: 20 held-out │ • Calibration Cohort: 80 dev units │
│   validation engines (4,070 rows) │ • Folds: 5 GroupKFold folds        │
│ • Model: Frozen Model A           │ • Models: 5 Auxiliary fold models  │
│   (fitted on 80 dev engines)      │   fitted with frozen Phase 7 params│
│ • Terminal Points: N = 20         │ • Terminal Points: N = 80          │
│ • Trajectory Points: N = 4,070    │ • Trajectory Points: N = 16,561    │
│ • Advantage: Zero training overlap│ • Advantage: Larger sample size;   │
│ • Disadvantage: Small terminal N  │   higher quantile stability        │
└───────────────────────────────────┴────────────────────────────────────┘
```

### Strategy A: Inductive Split-Conformal (Primary Conservative Baseline)
- **Calibration Set**: The 20 validation engines from the Phase 2 split (Units 1, 5, 11, 13, 19, 23, 31, 32, 34, 40, 45, 46, 54, 71, 74, 77, 78, 81, 84, 91).
- **Model**: Auxiliary Model A (trained strictly on the 80 development engines with frozen Phase 6/7 hyperparameters).
- **Non-Conformity Formulation**:
  $$s_i^{\text{val}} = |y_i - \hat{y}_i^A|$$
- **Conformal Quantile**:
  $$\hat{q}_{1-\alpha} = \text{Quantile}\left(\{s_i^{\text{val}}\}_{i=1}^n, \frac{\lceil (n+1)(1-\alpha) \rceil}{n}\right)$$
- **Test Bound Projection**:
  $$\hat{C}_{1-\alpha}(x_j^{\text{test}}) = \left[ \max\left(0, \hat{y}_j^{\text{champ}} - \hat{q}_{1-\alpha}\right), \; \hat{y}_j^{\text{champ}} + \hat{q}_{1-\alpha} \right]$$

### Strategy B: Grouped Cross-Validation+ (CV+) (High-Resolution Alternative)
- **Calibration Set**: 5-fold out-of-fold predictions generated across the 80 development engines using the frozen `GroupKFold` fold manifest (`reports/tables/phase6_cv_fold_manifest.csv`).
- **Auxiliary Models**: Five fold-specific models $\hat{f}_{-k}$ fitted on 64 engines and evaluated on the 16 held-out engines per fold.
- **Conformal Quantile**: Evaluated across $N = 80$ terminal engine non-conformity scores or $N = 16,561$ pooled trajectory scores.
- **Storage Governance**: Auxiliary models $\hat{f}_{-k}$ are temporary calibration instruments, stored in `models/phase8/auxiliary/` and never confused with the champion model.

---

## 5. Perturbation Isolation & In-Memory Execution Protocol

Experiment 8.4 requires extensive stress testing against noise, missingness, drift, and dropout. To preserve cryptographic integrity:

1. **Absolute Immutability of Disk Datasets**:
   - `data/raw/CMAPSS/test_FD001.txt` and `data/raw/CMAPSS/RUL_FD001.txt` must **NEVER** be opened in write mode or overwritten.
   - All input corruption is applied **strictly in memory** on cloned pandas DataFrames or numpy arrays during the execution of evaluation pipelines.
2. **Standardization Reference**:
   - Noise amplitudes ($\kappa \cdot \sigma$) and drift shifts ($\delta \cdot \sigma$) are scaled relative to the **training set standard deviation** of each raw sensor, computed once from `train_FD001.txt` and preserved as fixed metadata:
     $$\sigma_s = \sqrt{\frac{1}{N_{\text{train}}-1} \sum_{i=1}^{N_{\text{train}}} (x_{i,s} - \bar{x}_s)^2}$$
3. **Compound Feature Transformation**:
   - Perturbations are applied to raw sensor columns **before** executing `engineer_temporal_features`.
   - This ensures that rolling means and rolling slopes naturally capture the compound degradation induced by raw signal corruption, faithfully modeling true telemetry failure modes.
