# NASA C-MAPSS FD001 Dataset Documentation

## Source and provenance

- Dataset: Turbofan Engine Degradation Simulation Data Set (classic C-MAPSS benchmark).
- Publisher: NASA Ames Prognostics Center of Excellence.
- Official listing: [NASA PCoE Data Set Repository](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/).
- Archive URL: `https://phm-datasets.s3.amazonaws.com/NASA/6.+Turbofan+Engine+Degradation+Simulation+Data+Set.zip`.
- Selected subset: **FD001** only.
- Retrieved: 2026-11-03 (UTC).
- The NASA Open Data Portal lists the resource as public but does not specify a license. Keep the archive local and verify terms before redistribution.

## Files and integrity

The downloaded ZIP is retained unchanged at `data/raw/CMAPSS/CMAPSSData.zip`. The NASA package contains a wrapper ZIP with a nested `CMAPSSData.zip`; the acquisition script validates both layers and extracts only the requested FD001 files.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `train_FD001.txt` | 3,515,356 | `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8` |
| `test_FD001.txt` | 2,228,855 | `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851` |
| `RUL_FD001.txt` | 429 | `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca` |
| `CMAPSSData.zip` | 12,429,152 | `c9c5dec12a945a82e8bb4446589d7fb3cc057b5e5d81fa1a12e25ee9912ad3b2` |

The detailed machine-readable inventory is at `data/raw/CMAPSS/manifest.json` (local and Git-ignored).

## Schema

Each trajectory file is whitespace-delimited and has 26 numeric columns:

1. `unit_number`: engine identifier.
2. `time_in_cycles`: operating cycle index.
3. `op_setting_1` through `op_setting_3`: operational settings.
4. `sensor_1` through `sensor_21`: simulated sensor measurements.

`train_FD001.txt` contains run-to-failure trajectories. `test_FD001.txt` contains trajectories ending before failure. `RUL_FD001.txt` supplies one actual remaining-cycle value per test engine at its final observed cycle, in engine order.

## Measured FD001 inventory

| Split | Engines | Observations | Shortest trajectory | Median trajectory | Longest trajectory |
| --- | ---: | ---: | ---: | ---: | ---: |
| Train | 100 | 20,631 | 128 cycles | 199 cycles | 362 cycles |
| Test | 100 | 13,096 | 31 cycles | 133.5 cycles | 303 cycles |

The official reference file contains 100 integer RUL values. Training labels are generated as each engine's final training cycle minus the row's cycle. Test row labels are reconstructed as last observed cycle plus the official final-cycle RUL minus the row's cycle. The reconstructed label at each test engine's last cycle was checked against its official value.

## Data quality results

For both FD001 splits, inspection found zero missing cells, zero exact duplicate rows, and zero duplicate `(unit_number, time_in_cycles)` keys. Each file contains the expected 26 numeric columns with positive integer IDs/cycles and contiguous cycle indices within each trajectory.

The train split has six exactly constant sensor channels: `sensor_1`, `sensor_5`, `sensor_10`, `sensor_16`, `sensor_18`, and `sensor_19`. They remain in the source and in the processed representation; no automatic feature removal is performed.

`sensor_17` is parsed as integer-valued while other sensor/settings columns are floating point. Loader schema validation accepts numeric dtypes and does not coerce raw file contents in place.

## Subset context

FD001 represents one operating condition (sea-level condition in the source readme) and one simulated fault mode (HPC degradation). These are simulated run-to-failure trajectories rather than operational fleet records. The observed trajectory endpoint and RUL target are benchmark constructs, not aircraft maintenance thresholds.
