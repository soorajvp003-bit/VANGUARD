# Research Notes

**Project:** Intelligent Predictive Maintenance and Early Failure Detection System  
**Research checked:** 2026-11-03

## Problem definition

Predictive maintenance estimates the time or usage remaining before a defined end-of-life condition. For this project, the benchmark target is Remaining Useful Life (RUL) measured in operational cycles. A second output will identify unusual sensor behavior, while an engine risk band will be derived from the RUL estimate and configurable cycle thresholds.

The benchmark's end-of-life is the simulated engine trajectory endpoint. It should not be interpreted as a validated maintenance limit for a real engine. NASA's foundational PHM08 paper also describes end-of-life as dependent on operational thresholds and user specifications, reinforcing that a risk threshold is a project assumption rather than a universal engineering limit.

## Dataset facts

The classic NASA C-MAPSS turbofan benchmark consists of four subsets, FD001–FD004. The NASA Open Data Portal describes each subset as multivariate time series, one engine per series, with three operating settings and 21 sensor measurements. Each row is a per-cycle snapshot with 26 columns total: engine ID, cycle, three operating settings, and 21 sensor channels. Sensor readings include noise, and the subsets vary by operating conditions and simulated fault modes.

| Subset | Training engines | Test engines | Operating conditions | Simulated fault modes |
| --- | ---: | ---: | --- | --- |
| FD001 | 100 | 100 | 1 | 1: HPC degradation |
| FD002 | 260 | 259 | 6 | 1: HPC degradation |
| FD003 | 100 | 100 | 1 | 2: HPC and fan degradation |
| FD004 | 248 | 249 | 6 | 2: HPC and fan degradation |

Training trajectories run to failure. Test trajectories stop before failure, and a separate RUL reference is provided for the final observed cycle of each test engine. This supports training labels from the terminal training cycle and final-cycle test evaluation. It does not support using test labels for feature selection or tuning.

NASA's PCoE repository currently lists a ZIP download for the classic turbofan dataset and cites Saxena and Goebel (2008). NASA's separate C-MAPSS simulator software notice concerns simulator software availability; it should not be confused with the benchmark dataset archive. The Open Data Portal marks the resource's license as unspecified and its datastore inactive, so the actual archive's accessibility, contents, and redistribution terms must be verified when data preparation begins. Do not commit the dataset until its terms are understood.

## Research and engineering implications

### RUL target

For a training engine ending at cycle `T`, the uncapped label for a row at cycle `t` is `T - t`. Common benchmark experiments also use capped or piecewise RUL targets. This project should treat that cap as an explicit, tunable modeling assumption and compare it in a controlled experiment rather than assume it is required.

The final test metric should compare one prediction per test engine, at the last observed cycle, with that engine's provided RUL reference. Report RMSE and MAE, plus the asymmetric NASA score used in the PHM08 benchmark. Every reported number must be computed by this project and tied to a recorded split and configuration.

### Engine-level validation

Rows from one engine are dependent observations. Random row splits can put almost identical neighboring cycles in train and validation and inflate validation scores. Assign whole training engines to train or validation first; generate windows only after that split. Any scaling, imputation, feature selection, regime clustering, or calibration must be fit on the training engines only.

### Anomaly detection

The dataset is designed for degradation and RUL research, but the standard benchmark files do not provide a verified per-row anomaly label in the documented schema. The NASA portal says engines begin in a normal state and faults develop during the run, but an exact labeled onset should not be assumed. Therefore:

- Treat anomaly detection as a separate research question from RUL regression.
- Inspect the chosen files and readme for labels before selecting a supervised method.
- If labels are absent, evaluate unsupervised or semi-supervised approaches cautiously and state that natural anomaly detection performance cannot be measured directly.
- If controlled sensor perturbations are used for evaluation, label them as synthetic injected anomalies and report their construction; do not present them as naturally observed faults.

### Failure risk

The first version's risk output should be a transparent band derived from predicted RUL, for example thresholds configured in cycles and named for the project's demonstration. This is a thresholded estimate, not a calibrated probability. Thresholds should be selected and documented using validation data and a stated decision rationale; do not tune them on the official test set.

### Explainability

SHAP can describe how model inputs contribute to a prediction for supported estimators. Sensor channels may be correlated, and window-based features can be redundant. An attribution is model-specific and does not establish a physical cause. Use a training-only background sample, retain feature names, and record the explainer and model artifact version.

### Benchmark limitations

- C-MAPSS trajectories are simulated, not telemetry from an operational airline fleet.
- Each subset represents limited combinations of simulated conditions and faults; results may not generalize beyond them.
- Fleet size is modest, so engine-level validation uncertainty matters.
- Per-cycle snapshots and aggregate sensor channels may not represent all real-world sampling or maintenance practices.
- The RUL endpoint is tied to simulated run-to-failure trajectories, not an independently validated service-removal threshold.
- The classic benchmark's documented license is unspecified in the NASA Open Data Portal; verify conditions before redistribution.

## Initial research decisions

1. Treat FD001–FD004 as candidate benchmark subsets; select the first subset only after inspecting the available files and agreeing on compute and scope.
2. Use an engine-grouped validation split drawn from the official training trajectories. Preserve official test data for one final evaluation.
3. Keep uncapped RUL as a transparent reference target; evaluate capped targets only as named experiments.
4. Define risk as RUL-threshold bands first. Consider probabilistic risk only if calibration data and a defensible probability target are established.
5. Do not claim anomaly-detection accuracy without ground truth or clearly identified proxy labels.
6. Do not record or publish model scores until models have actually been trained and evaluated.

## Phase 2 dataset verification (2026-11-03)

- Selected FD001 as the first and only Phase 2 subset.
- The official NASA PCoE S3 archive was reachable and downloaded. It contains a wrapper ZIP with an inner `CMAPSSData.zip`; both ZIP integrity checks passed.
- The retained outer archive is 12,429,152 bytes (SHA-256 `c9c5dec12a945a82e8bb4446589d7fb3cc057b5e5d81fa1a12e25ee9912ad3b2`). Extracted FD001 file hashes are recorded in `docs/dataset_documentation.md` and the local raw-data manifest.
- The archive access was successful, but the license remains unspecified in the NASA Open Data Portal metadata. Local research use is documented; redistribution remains unassumed.
- FD001 measured dimensions and quality results are recorded in `docs/dataset_documentation.md` and `reports/dataset_inspection.md` after the inspection notebook is run.

## Sources

- Saxena, A. and Goebel, K. (2008), [Turbofan Engine Degradation Simulation Data Set](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/), NASA Prognostics Data Repository, NASA Ames Research Center. The NASA repository provides the classic archive link and dataset citation.
- Saxena, A., Goebel, K., Simon, D., and Eklund, N. (2008), [Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation](https://ntrs.nasa.gov/citations/20090029214), PHM08. Foundational C-MAPSS degradation modeling and prognostics context.
- NASA, [CMAPSS Jet Engine Simulated Data](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data). Benchmark structure, schema, subset counts, operating conditions, fault modes, and test-set objective. Portal metadata lists the resource as public; its license is unspecified.
- NASA, [C-MAPSS Aircraft Engine Simulator Data](https://data.nasa.gov/dataset/c-mapss-aircraft-engine-simulator-data). Separate simulator software page; its availability notice is about C-MAPSS/C-MAPSS40K software.

## Open questions for dataset preparation

- Can the classic archive be downloaded from the NASA PCoE link in the current environment, and do the included readme and files match the expected 26-column schema?
- Which subset should be the initial development target, and should later work cover all four?
- What cycle thresholds are useful for demonstration risk bands? These require a project decision and must remain configurable.
- Does the archive contain any anomaly or degradation-onset labels beyond the standard RUL evaluation files?
- Which Python and library versions are supported by the development machine and container environment?
