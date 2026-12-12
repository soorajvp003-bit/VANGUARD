# FD001 Engine Split Report

Method: train_test_split on sorted unique engine IDs; complete trajectories retained.
Validation fraction: 0.2; seed: 42.

| Partition | Engines | Observations |
| --- | ---: | ---: |
| Train | 80 | 16561 |
| Validation | 20 | 4070 |
| Official test (separate) | 100 | 13096 |

Engine overlap between train and validation: 0.
Train engine IDs: [2, 3, 4, 6, 7, 8, 9, 10, 12, 14, 15, 16, 17, 18, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30, 33, 35, 36, 37, 38, 39, 41, 42, 43, 44, 47, 48, 49, 50, 51, 52, 53, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 72, 73, 75, 76, 79, 80, 82, 83, 85, 86, 87, 88, 89, 90, 92, 93, 94, 95, 96, 97, 98, 99, 100].
Validation engine IDs: [1, 5, 11, 13, 19, 23, 31, 32, 34, 40, 45, 46, 54, 71, 74, 77, 78, 81, 84, 91].
The official test RUL reference is used only to reconstruct test labels; it is not passed to scaler fitting.
