from datetime import date
from types import SimpleNamespace

import numpy as np
import pytest

from quant.vt.validation import rebase


def _toy_result():
    dates = np.array([date(2024, 1, 1), date(2024, 1, 2), date(2024, 1, 3), date(2024, 1, 4),
                       date(2024, 1, 5)], dtype=object)
    daily_factor = np.array([np.nan, 1.01, 1.02, 0.99, 1.03])
    index_level = np.array([100.0])
    for f in daily_factor[1:]:
        index_level = np.append(index_level, index_level[-1] * f)
    return SimpleNamespace(dates=dates, daily_factor=daily_factor, index_level=index_level)


def test_rebase_with_default_anchor_reproduces_original_tail():
    result = _toy_result()
    dates, levels = rebase(result, date(2024, 1, 3))
    assert list(dates) == list(result.dates[2:])
    np.testing.assert_allclose(levels, result.index_level[2:])


def test_rebase_with_explicit_anchor_restarts_compounding():
    result = _toy_result()
    dates, levels = rebase(result, date(2024, 1, 3), anchor_level=1000.0)
    np.testing.assert_allclose(levels, [1000.0, 1000.0 * 0.99, 1000.0 * 0.99 * 1.03])


def test_rebase_unknown_date_raises():
    result = _toy_result()
    with pytest.raises(ValueError, match='not found'):
        rebase(result, date(2024, 6, 1))
