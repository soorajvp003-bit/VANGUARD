"""Small in-memory frames for isolated unit tests, not benchmark data."""

import pandas as pd
import pytest

from vanguard.config import BASE_COLUMNS


@pytest.fixture
def engine_frame() -> pd.DataFrame:
    rows = []
    for unit, length in ((1, 3), (2, 4), (3, 2), (4, 5), (5, 3)):
        for cycle in range(1, length + 1):
            rows.append(
                [unit, cycle, 0.1 * unit, 0.01 * cycle, -0.02 * unit]
                + [float(sensor * 10 + cycle + unit) for sensor in range(1, 22)]
            )
    return pd.DataFrame(rows, columns=BASE_COLUMNS)
