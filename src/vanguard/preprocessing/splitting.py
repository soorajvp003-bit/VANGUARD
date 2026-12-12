"""Deterministic engine-level train/validation splits."""

from __future__ import annotations

from collections.abc import Sequence
from typing import NamedTuple

import numpy as np
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit, train_test_split

from vanguard.config import ID_COLUMN
from vanguard.data.validation import validate_engine_frame


class EngineSplit(NamedTuple):
    train: pd.DataFrame
    validation: pd.DataFrame
    report: dict[str, object]


def split_by_engine(
    frame: pd.DataFrame,
    *,
    validation_fraction: float = 0.2,
    random_seed: int = 42,
) -> EngineSplit:
    """Split complete engine trajectories before creating row/window examples."""
    validate_engine_frame(frame)
    if not 0.0 < validation_fraction < 1.0:
        raise ValueError("validation_fraction must be between 0 and 1")
    engines = sorted(frame[ID_COLUMN].unique().tolist())
    if len(engines) < 2:
        raise ValueError("At least two engines are required for a grouped split")
    train_ids, validation_ids = train_test_split(
        engines,
        test_size=validation_fraction,
        random_state=random_seed,
        shuffle=True,
    )
    train_ids, validation_ids = sorted(train_ids), sorted(validation_ids)
    train = frame.loc[frame[ID_COLUMN].isin(train_ids)].copy()
    validation = frame.loc[frame[ID_COLUMN].isin(validation_ids)].copy()

    train_engines = set(train[ID_COLUMN].unique())
    validation_engines = set(validation[ID_COLUMN].unique())
    overlap = train_engines.intersection(validation_engines)
    if overlap:
        raise RuntimeError(f"Engine leakage detected in split: {sorted(overlap)}")

    report: dict[str, object] = {
        "method": "train_test_split on sorted unique engine IDs; complete trajectories retained",
        "validation_fraction": validation_fraction,
        "random_seed": random_seed,
        "train_engine_ids": train_ids,
        "validation_engine_ids": validation_ids,
        "train_engine_count": len(train_ids),
        "validation_engine_count": len(validation_ids),
        "train_observation_count": len(train),
        "validation_observation_count": len(validation),
        "engine_overlap_count": len(overlap),
        "engine_overlap": sorted(overlap),
    }
    return EngineSplit(train=train, validation=validation, report=report)


def repeated_engine_splits(
    frame: pd.DataFrame,
    *,
    validation_fraction: float = 0.2,
    n_splits: int = 5,
    random_seed: int = 42,
    random_seeds: Sequence[int] | None = None,
) -> list[EngineSplit]:
    """Create repeated group-aware splits without replacing the fixed baseline.

    random_seed seeds a deterministic generator when random_seeds is omitted.
    Explicit seeds define one independent GroupShuffleSplit each. Complete
    engine trajectories stay together in every split.
    """
    validate_engine_frame(frame)
    if not 0.0 < validation_fraction < 1.0:
        raise ValueError("validation_fraction must be between 0 and 1")
    if frame[ID_COLUMN].nunique() < 2:
        raise ValueError("At least two engines are required for grouped splits")
    if n_splits < 1:
        raise ValueError("n_splits must be positive")

    if random_seeds is None:
        seeds = np.random.SeedSequence(random_seed).generate_state(n_splits).tolist()
    else:
        seeds = [int(seed) for seed in random_seeds]
        if not seeds:
            raise ValueError("random_seeds must contain at least one seed")

    groups = frame[ID_COLUMN].to_numpy()
    placeholder = np.zeros(len(frame), dtype=np.uint8)
    splits: list[EngineSplit] = []
    for split_index, seed in enumerate(seeds, start=1):
        splitter = GroupShuffleSplit(
            n_splits=1,
            test_size=validation_fraction,
            random_state=seed,
        )
        train_positions, validation_positions = next(
            splitter.split(placeholder, groups=groups)
        )
        train_ids = sorted(frame.iloc[train_positions][ID_COLUMN].unique().tolist())
        validation_ids = sorted(frame.iloc[validation_positions][ID_COLUMN].unique().tolist())
        train = frame.loc[frame[ID_COLUMN].isin(train_ids)].copy()
        validation = frame.loc[frame[ID_COLUMN].isin(validation_ids)].copy()
        overlap = sorted(set(train_ids).intersection(validation_ids))
        if overlap:
            raise RuntimeError(f"Engine leakage detected in split {split_index}: {overlap}")

        report: dict[str, object] = {
            "split_index": split_index,
            "method": "GroupShuffleSplit over complete engine IDs",
            "validation_fraction": validation_fraction,
            "random_seed": seed,
            "train_engine_ids": train_ids,
            "validation_engine_ids": validation_ids,
            "train_engine_count": len(train_ids),
            "validation_engine_count": len(validation_ids),
            "train_observation_count": len(train),
            "validation_observation_count": len(validation),
            "engine_overlap_count": len(overlap),
            "engine_overlap": overlap,
        }
        splits.append(EngineSplit(train=train, validation=validation, report=report))
    return splits
