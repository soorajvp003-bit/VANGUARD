# FD001 Dataset Inspection

Loaded from `data/raw/CMAPSS/` and validated before analysis.

| Split | Rows | Engines | Min trajectory | Median trajectory | Max trajectory | Missing cells | Duplicate rows |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Train | 20,631 | 100 | 128 | 199 | 362 | 0 | 0 |
| Test | 13,096 | 100 | 31 | 133.5 | 303 | 0 | 0 |

Constant train sensors: sensor_1, sensor_5, sensor_10, sensor_16, sensor_18, sensor_19.

Sensor variability table: `reports/tables/fd001_train_sensor_variability.csv`.
Machine-readable summary: `reports/dataset_inspection.json`.
