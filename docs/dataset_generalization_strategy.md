# C-MAPSS Dataset Generalization Strategy

## Benchmark scope

FD001 is a useful first benchmark because it contains one operating condition and one modeled degradation mode, high-pressure-compressor (HPC) degradation. It does not test robustness to changing operating regimes or multiple degradation modes. Its simulated trajectories also do not establish performance on real engines. Results from FD001 must not be described as generalization to the other subsets or to deployed equipment.

NASA's dataset catalog describes the four subsets as follows ([NASA Open Data catalog entry](https://catalog.data.gov/dataset/cmapss-jet-engine-simulated-data); [NASA DASHlink dataset record](https://c3.ndc.nasa.gov/dashlink/resources/139/)):

| Subset | Train engines | Test engines | Operating conditions | Modeled degradation modes | Relative challenge |
| --- | ---: | ---: | ---: | --- | --- |
| FD001 | 100 | 100 | 1 | 1: HPC | Single regime and mode; starting benchmark |
| FD002 | 260 | 259 | 6 | 1: HPC | Regime variation with one mode |
| FD003 | 100 | 100 | 1 | 2: HPC and fan | Multiple modes without regime diversity |
| FD004 | 248 | 249 | 6 | 2: HPC and fan | Combined regime and mode complexity |

## Recommended future sequence

1. After the current Phase 2.1 work is formally approved and Phase 3 is authorized, add **FD002** as the first generalization extension. It isolates the additional challenge of multiple operating conditions while retaining one stated degradation mode. Keep engine-level validation and fit regime handling, feature filtering, and scaling on each training partition only.
2. Add **FD003** as a separate experiment to examine the effect of two modeled degradation modes under one operating condition.
3. Use **FD004** to evaluate combined regime and mode complexity after the preceding comparisons are stable.

For each subset, preserve its official train/test boundary, derive validation groups from its training engines, and report results separately. Avoid pooling subsets before establishing a dataset-specific split and preprocessing protocol. Do not use FD001 test data to make choices for later subsets. Record subset, engine IDs, seed, feature configuration, RUL target/cap, and metrics for every experiment.

No additional subset was downloaded or processed for this Phase 2.1 review. The subset comparison above is sourced from NASA's published metadata, not from local measurements or model results.
