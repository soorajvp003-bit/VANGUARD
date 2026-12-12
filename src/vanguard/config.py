"""Shared paths and C-MAPSS FD001 schema constants."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_ROOT = PROJECT_ROOT / "data"
RAW_CMAPSS_DIR = DATA_ROOT / "raw" / "CMAPSS"
INTERIM_DIR = DATA_ROOT / "interim"
PROCESSED_DIR = DATA_ROOT / "processed"
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

ID_COLUMN = "unit_number"
CYCLE_COLUMN = "time_in_cycles"
OPERATING_SETTING_COLUMNS = [f"op_setting_{i}" for i in range(1, 4)]
SENSOR_COLUMNS = [f"sensor_{i}" for i in range(1, 22)]
FEATURE_COLUMNS = OPERATING_SETTING_COLUMNS + SENSOR_COLUMNS
BASE_COLUMNS = [ID_COLUMN, CYCLE_COLUMN, *FEATURE_COLUMNS]
RUL_COLUMN = "RUL"

DATASET_SUBSET = "FD001"
VALIDATION_FRACTION = 0.2
SPLIT_RANDOM_SEED = 42
RUL_CAP_DEFAULT = 125
