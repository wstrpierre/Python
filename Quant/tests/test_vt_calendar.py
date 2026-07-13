from datetime import date

import numpy as np
import pytest

from quant.vt.calendar import day_count_fractions


def test_day_count_fractions_act360_with_weekend_gap():
    dates = [date(2024, 1, 4), date(2024, 1, 5), date(2024, 1, 8)]  # Thu, Fri, Mon
    fractions = day_count_fractions(dates, 'ACT/360')
    np.testing.assert_allclose(fractions, [1 / 360, 3 / 360])


def test_day_count_fractions_act365():
    dates = [date(2024, 1, 4), date(2024, 1, 5)]
    fractions = day_count_fractions(dates, 'ACT/365')
    np.testing.assert_allclose(fractions, [1 / 365])


def test_invalid_convention_raises():
    dates = [date(2024, 1, 4), date(2024, 1, 5)]
    with pytest.raises(ValueError, match='convention'):
        day_count_fractions(dates, 'ACT/ACT')
