"""Phase 6 partition, target, and Phase 4 feature preparation."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pandas as pd

from vanguard.config import (
    CYCLE_COLUMN,
    ID_COLUMN,
    INTERIM_DIR,
    OPERATING_SETTING_COLUMNS,
    RAW_CMAPSS_DIR,
    REPORTS_DIR,
    RUL_COLUMN,
    SENSOR_COLUMNS,
    SPLIT_RANDOM_SEED,
    VALIDATION_FRACTION,
)
from vanguard.data.loader import load_cmapss_file
from vanguard.models.experiment import load_phase4_feature_configurations
from vanguard.preprocessing.feature_engineering import (
    DEFAULT_TEMPORAL_WINDOWS,
    engineer_temporal_features,
    select_feature_configuration,
    temporal_feature_names,
    temporal_feature_provenance,
)
from vanguard.preprocessing.rul import add_capped_rul, add_training_rul
from vanguard.preprocessing.splitting import EngineSplit, split_by_engine

PHASE4_CONFIGURATION_PATH = REPORTS_DIR / "tables" / "phase4_feature_configurations.csv"
PHASE4_VERIFICATION_PATH = REPORTS_DIR / "phase4_verification.json"
PHASE5_VERIFICATION_PATH = REPORTS_DIR / "phase5_verification.json"
PHASE2_SPLIT_PATH = INTERIM_DIR / "split_report.json"


@dataclass
class Phase6Data:
    raw_training: pd.DataFrame
    training: pd.DataFrame
    validation: pd.DataFrame
    split: EngineSplit
    split_audit: dict[str, Any]
    feature_frames: dict[str, tuple[pd.DataFrame, pd.DataFrame]]
    predictor_columns: dict[str, list[str]]
    feature_provenance: pd.DataFrame
    phase4_configurations: pd.DataFrame


def load_phase6_data() -> Phase6Data:
    """Load only official training trajectories and verify the fixed split."""
    raw_training = load_cmapss_file(RAW_CMAPSS_DIR / "train_FD001.txt")
    split = split_by_engine(
        raw_training,
        validation_fraction=VALIDATION_FRACTION,
        random_seed=SPLIT_RANDOM_SEED,
    )
    training = add_capped_rul(add_training_rul(split.train), cap=125)
    validation = add_capped_rul(add_training_rul(split.validation), cap=125)
    split_audit = _verify_saved_split(split)
    feature_frames, predictor_columns, provenance, configurations = _build_feature_frames(
        training,
        validation,
    )
    return Phase6Data(
        raw_training=raw_training,
        training=training,
        validation=validation,
        split=split,
        split_audit=split_audit,
        feature_frames=feature_frames,
        predictor_columns=predictor_columns,
        feature_provenance=provenance,
        phase4_configurations=configurations,
    )


def _verify_saved_split(split: EngineSplit) -> dict[str, Any]:
    train_ids = sorted(int(value) for value in split.train[ID_COLUMN].unique())
    validation_ids = sorted(int(value) for value in split.validation[ID_COLUMN].unique())
    expected_counts = (80, 20, 16_561, 4_070)
    actual_counts = (
        len(train_ids),
        len(validation_ids),
        len(split.train),
        len(split.validation),
    )
    if actual_counts != expected_counts:
        raise RuntimeError(f"Seed-42 Phase 6 split differs from the approved partition: {actual_counts}")
    overlap = sorted(set(train_ids).intersection(validation_ids))
    if overlap:
        raise RuntimeError(f"Phase 6 train/validation engines overlap: {overlap}")

    source_reports = {
        "phase2": json.loads(PHASE2_SPLIT_PATH.read_text(encoding="utf-8")),
        "phase4": json.loads(PHASE4_VERIFICATION_PATH.read_text(encoding="utf-8")),
        "phase5": json.loads(PHASE5_VERIFICATION_PATH.read_text(encoding="utf-8")),
    }
    phase2 = source_reports["phase2"]
    phase5 = source_reports["phase5"]
    phase4 = source_reports["phase4"]
    phase2_match = (
        sorted(int(value) for value in phase2["train_engine_ids"]) == train_ids
        and sorted(int(value) for value in phase2["validation_engine_ids"]) == validation_ids
        and int(phase2["train_observation_count"]) == len(split.train)
        and int(phase2["validation_observation_count"]) == len(split.validation)
    )
    phase5_match = (
        sorted(int(value) for value in phase5["train_engine_ids"]) == train_ids
        and sorted(int(value) for value in phase5["validation_engine_ids"]) == validation_ids
        and phase5["random_seed"] == SPLIT_RANDOM_SEED
        and phase5["engine_overlap_count"] == 0
    )
    phase4_match = (
        phase4["training_rows"] == len(split.train)
        and phase4["training_engines"] == len(train_ids)
        and phase4["validation_rows"] == len(split.validation)
        and phase4["validation_engines"] == len(validation_ids)
        and phase4["random_seed"] == SPLIT_RANDOM_SEED
        and phase4["engine_overlap_count"] == 0
    )
    if not (phase2_match and phase4_match and phase5_match):
        raise RuntimeError(
            "Phase 6 split does not match all saved Phase 2/4/5 records: "
            f"phase2={phase2_match}, phase4={phase4_match}, phase5={phase5_match}"
        )
    return {
        "random_seed": SPLIT_RANDOM_SEED,
        "validation_fraction": VALIDATION_FRACTION,
        "training_engine_ids": train_ids,
        "validation_engine_ids": validation_ids,
        "training_engine_count": len(train_ids),
        "validation_engine_count": len(validation_ids),
        "training_row_count": len(split.train),
        "validation_row_count": len(split.validation),
        "engine_overlap_count": 0,
        "matches_phase2": phase2_match,
        "matches_phase4": phase4_match,
        "matches_phase5": phase5_match,
        "official_test_trajectory_loaded": False,
        "official_test_rul_loaded": False,
    }


def _build_feature_frames(
    training: pd.DataFrame,
    validation: pd.DataFrame,
) -> tuple[dict[str, tuple[pd.DataFrame, pd.DataFrame]], dict[str, list[str]], pd.DataFrame, pd.DataFrame]:
    configurations, source_table = load_phase4_feature_configurations(PHASE4_CONFIGURATION_PATH)
    raw_specs = {
        "F1_raw": "full_sensors_21",
        "F1_constants_removed": "constants_removed",
        "F1_without_settings": "full_sensors_without_settings",
    }
    frames: dict[str, tuple[pd.DataFrame, pd.DataFrame]] = {}
    predictors: dict[str, list[str]] = {}
    provenance_frames: list[pd.DataFrame] = []
    temporal_train = engineer_temporal_features(training)
    temporal_validation = engineer_temporal_features(validation)
    all_temporal_names = temporal_feature_names(SENSOR_COLUMNS)
    provenance_all = temporal_feature_provenance(SENSOR_COLUMNS)
    provenance_all = provenance_all.set_index("feature")

    for phase6_name, phase4_name in raw_specs.items():
        config = configurations[phase4_name]
        train_frame = select_feature_configuration(training, config)
        validation_frame = select_feature_configuration(validation, config)
        selected = [
            column
            for column in train_frame.columns
            if column not in {ID_COLUMN, CYCLE_COLUMN, "RUL", "RUL_capped"}
        ]
        frames[phase6_name] = (train_frame, validation_frame)
        predictors[phase6_name] = selected
        provenance_frames.append(_provenance_subset(provenance_all, phase6_name, selected))

    f1_name = "F1_raw"
    f1_sensors = list(SENSOR_COLUMNS)
    f2_predictors = list(OPERATING_SETTING_COLUMNS)
    for sensor in f1_sensors:
        f2_predictors.append(sensor)
        f2_predictors.extend(
            f"{sensor}__rolling_mean__w{window}" for window in DEFAULT_TEMPORAL_WINDOWS
        )
        f2_predictors.extend(
            f"{sensor}__rolling_slope__w{window}" for window in DEFAULT_TEMPORAL_WINDOWS
        )
    f3_predictors = list(all_temporal_names)
    for name, selected in (("F2_temporal_means_slopes", f2_predictors), ("F3_full_temporal", f3_predictors)):
        train_frame = temporal_train.loc[:, [ID_COLUMN, CYCLE_COLUMN, *selected, "RUL", "RUL_capped"]].copy()
        validation_frame = temporal_validation.loc[:, [ID_COLUMN, CYCLE_COLUMN, *selected, "RUL", "RUL_capped"]].copy()
        frames[name] = (train_frame, validation_frame)
        predictors[name] = selected
        provenance_frames.append(_provenance_subset(provenance_all, name, selected))

    expected_counts = {
        "F1_raw": 24,
        "F2_temporal_means_slopes": 150,
        "F3_full_temporal": 360,
        "F1_constants_removed": 18,
        "F1_without_settings": 21,
    }
    observed_counts = {name: len(columns) for name, columns in predictors.items()}
    if observed_counts != expected_counts:
        raise RuntimeError(f"Phase 6 feature dimensions differ from the design: {observed_counts}")
    for name, columns in predictors.items():
        forbidden = {ID_COLUMN, CYCLE_COLUMN, "RUL", "RUL_capped"}.intersection(columns)
        if forbidden:
            raise RuntimeError(f"Forbidden predictor columns in {name}: {sorted(forbidden)}")
    for source, generated in ((training, temporal_train), (validation, temporal_validation)):
        aligned = generated[[ID_COLUMN, CYCLE_COLUMN, "RUL", "RUL_capped"]].reset_index(drop=True)
        reference = source[[ID_COLUMN, CYCLE_COLUMN, "RUL", "RUL_capped"]].reset_index(drop=True)
        if not aligned.equals(reference):
            raise RuntimeError("Temporal features changed engine/cycle/target alignment")

    return frames, predictors, pd.concat(provenance_frames, ignore_index=True), source_table


def _provenance_subset(
    provenance: pd.DataFrame,
    configuration_name: str,
    selected_features: list[str],
) -> pd.DataFrame:
    missing = sorted(set(selected_features).difference(provenance.index))
    if missing:
        raise RuntimeError(f"Missing Phase 4 feature provenance for {configuration_name}: {missing[:5]}")
    result = provenance.loc[selected_features].reset_index()
    result.insert(0, "phase6_configuration", configuration_name)
    return result
