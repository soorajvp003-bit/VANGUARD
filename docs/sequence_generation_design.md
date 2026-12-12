# Leakage-Safe Sequence Generation Design

## Partition first, window second

Split complete training engines into train and validation partitions before constructing any windows. Generate windows independently within each partition. Never combine rows from both partitions before grouping, and never create a window using engine ID as a feature. The convenience function `generate_train_validation_sequences` checks that train and validation engine-ID sets are disjoint before it calls the per-partition generator.

The official test file remains its own partition. Create its windows separately with the same feature/window configuration when an inference path is introduced; do not include the test set in split selection or scaler/filter fitting.

## Window and target alignment

`vanguard.data.sequences.generate_sequences` returns a numeric array with shape `(examples, window_size, feature_count)`, aligned targets, and row metadata. For a window starting at row `s`, the input covers `s` through `s + window_size - 1`. `prediction_horizon=0` selects the RUL label at the last input cycle. A positive horizon selects the label at that many subsequent rows; no observations after the input endpoint enter the input tensor. `stride` controls how many rows the window start advances.

Each engine is sorted by cycle, checked for contiguous cycle numbers, and processed independently. The metadata records engine ID, input start/end cycle, target cycle, and target RUL. Engine IDs, cycles, and target columns are rejected as input features. Engines too short for the configured window plus horizon produce no examples.

Example use after partitioning and target construction:

```python
split = split_by_engine(raw_training_frame, validation_fraction=0.2, random_seed=42)
train_labeled = add_training_rul(split.train)
validation_labeled = add_training_rul(split.validation)
batches = generate_train_validation_sequences(
    train_labeled,
    validation_labeled,
    feature_columns=FEATURE_COLUMNS,
    window_size=30,
    prediction_horizon=0,
    stride=1,
)
```

The generator is a data utility only. It does not train or select a model. Features must already use transforms fitted exclusively on the training partition.

## Verification

`tests/test_sequences.py` checks chronological ordering, horizon target alignment, target exclusion from inputs, gap rejection, no cross-engine windows, and train/validation disjointness. The utility remains unused by the Phase 2 preprocessing notebook; sequence-based modeling is not started.
