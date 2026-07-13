from datetime import date

import numpy as np
import pytest

from quant.vt.config import FeeConfig
from quant.vt.fee import FeeSchedule, build_fee_schedule


def test_nav_basis_ignores_weight():
    dates = [date(2024, 1, 1), date(2024, 1, 2), date(2024, 1, 3)]
    weight = np.array([0.5, 1.5])
    accrual = FeeSchedule(annual_rate=0.01, day_count='ACT/365', basis='nav').accrual(dates, weight)
    np.testing.assert_allclose(accrual, [0.01 * (1 / 365), 0.01 * (1 / 365)])


def test_exposure_basis_scales_with_weight():
    dates = [date(2024, 1, 1), date(2024, 1, 2), date(2024, 1, 3)]
    weight = np.array([0.5, 1.5])
    accrual = FeeSchedule(annual_rate=0.01, day_count='ACT/365', basis='exposure').accrual(dates, weight)
    np.testing.assert_allclose(accrual, weight * 0.01 * (1 / 365))


def test_invalid_basis_raises():
    with pytest.raises(ValueError, match='basis'):
        FeeSchedule(annual_rate=0.01, day_count='ACT/365', basis='nope')


def test_build_fee_schedule():
    schedule = build_fee_schedule(FeeConfig(annual_rate=0.005, day_count='ACT/360', basis='nav'))
    assert isinstance(schedule, FeeSchedule)
