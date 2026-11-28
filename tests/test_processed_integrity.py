import hashlib
import json

import numpy as np
import pandas as pd
import pytest

from vanguard.config import (
    FEATURE_COLUMNS, INTERIM_DIR, PROCESSED_DIR, RAW_CMAPSS_DIR,
)
from vanguard.data.loader import load_fd001
from vanguard.preprocessing.rul import add_capped_rul, add_test_rul, add_training_rul
from vanguard.preprocessing.scaling import FrameScaler
from vanguard.preprocessing.splitting import split_by_engine


@pytest.mark.skipif(not (INTERIM_DIR / "train_labeled.csv").exists(), reason="processed artifacts are absent")
def test_processed_csv_integrity_scaler_provenance_and_test_rul_isolation():
    raw_train, raw_test, official_test_rul = load_fd001()
    split = split_by_engine(raw_train)
    expected = {
        "train": add_capped_rul(add_training_rul(split.train), cap=125),
        "validation": add_capped_rul(add_training_rul(split.validation), cap=125),
        "test_FD001": add_capped_rul(add_test_rul(raw_test, official_test_rul), cap=125),
    }
    metadata = json.loads((PROCESSED_DIR / "scaler_metadata.json").read_text(encoding="utf-8"))
    assert metadata["feature_columns"] == FEATURE_COLUMNS
    assert metadata["standard"]["columns"] == FEATURE_COLUMNS
    assert metadata["minmax"]["columns"] == FEATURE_COLUMNS
    assert metadata["standard"]["fit_engine_ids"] == sorted(split.train.unit_number.unique().tolist())
    assert metadata["minmax"]["fit_engine_ids"] == sorted(split.train.unit_number.unique().tolist())
    assert len(metadata["standard"]["fit_engine_ids"]) == 80

    standard = FrameScaler("standard", FEATURE_COLUMNS).fit(expected["train"])
    minmax = FrameScaler("minmax", FEATURE_COLUMNS).fit(expected["train"])
    for partition, expected_frame in expected.items():
        interim = pd.read_csv(INTERIM_DIR / f"{partition}_labeled.csv")
        pd.testing.assert_frame_equal(
            interim, expected_frame.reset_index(drop=True), check_dtype=False,
            check_exact=False, rtol=1e-12, atol=1e-12,
        )
        for method, scaler in (("standard", standard), ("minmax", minmax)):
            processed = pd.read_csv(PROCESSED_DIR / f"{partition}_{method}_scaled.csv")
            assert processed.columns.tolist() == expected_frame.columns.tolist()
            assert processed.notna().all().all()
            for column in ("unit_number", "time_in_cycles", "RUL", "RUL_capped"):
                assert processed[column].equals(interim[column])
            np.testing.assert_allclose(
                processed[FEATURE_COLUMNS].to_numpy(),
                scaler.transform(expected_frame)[FEATURE_COLUMNS].to_numpy(),
                rtol=1e-12, atol=1e-12,
            )

    final_test_rows = expected["test_FD001"].loc[
        expected["test_FD001"].groupby("unit_number").time_in_cycles.idxmax()
    ].sort_values("unit_number")
    assert final_test_rows.RUL.tolist() == official_test_rul.tolist()
    assert len(expected["train"]) == len(raw_train) - len(expected["validation"])

    raw_manifest = json.loads((RAW_CMAPSS_DIR / "manifest.json").read_text(encoding="utf-8"))
    for filename, details in raw_manifest["files"].items():
        digest = hashlib.sha256((RAW_CMAPSS_DIR / filename).read_bytes()).hexdigest()
        assert digest == details["sha256"]

