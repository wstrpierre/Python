from datetime import date

import numpy as np

from quant.vt.config import FinancingConfig
from quant.vt.financing import (DualRateFinancingLeg, NoFinancingLeg, SingleRateFinancingLeg,
                                 build_financing_leg)


def test_single_rate_accrual_matches_manual_calc():
    dates = [date(2024, 1, 5), date(2024, 1, 8), date(2024, 1, 9)]  # Fri, Mon, Tue
    cash_rate = np.array([5.0, 5.2, 5.1])  # percent
    leg = SingleRateFinancingLeg(spread=0.001, day_count='ACT/360')
    accrual = leg.accrual(dates, applied_weight=np.array([0.5, 0.5]), cash_rate=cash_rate)
    expected = np.array([
        (0.05 + 0.001) * (3 / 360),   # Fri -> Mon: 3 calendar days, rate observed on Fri (5.0%)
        (0.052 + 0.001) * (1 / 360),  # Mon -> Tue: 1 day, rate observed on Mon (5.2%)
    ])
    np.testing.assert_allclose(accrual, expected)


def test_no_financing_leg_is_always_zero():
    dates = [date(2024, 1, 1), date(2024, 1, 2), date(2024, 1, 3)]
    leg = NoFinancingLeg()
    accrual = leg.accrual(dates, applied_weight=np.array([1.5, 0.2]), cash_rate=np.array([5.0, 5.0, 5.0]))
    np.testing.assert_allclose(accrual, [0.0, 0.0])


def test_dual_rate_leg_switches_on_applied_weight():
    dates = [date(2024, 1, 1), date(2024, 1, 2), date(2024, 1, 3)]
    cash_rate = np.array([4.0, 4.0, 4.0])      # percent
    funding_rate = np.array([6.0, 6.0, 6.0])   # percent, higher borrow cost
    leg = DualRateFinancingLeg(cash_spread=0.0, cash_day_count='ACT/360',
                                funding_spread=0.0, funding_day_count='ACT/360')
    applied_weight = np.array([0.5, 1.5])  # under-invested then levered
    accrual = leg.accrual(dates, applied_weight, cash_rate, funding_rate)
    expected = np.array([0.04 * (1 / 360), 0.06 * (1 / 360)])
    np.testing.assert_allclose(accrual, expected)


def test_build_financing_leg_excess_return_gives_no_leg():
    leg = build_financing_leg('excess_return', FinancingConfig())
    assert isinstance(leg, NoFinancingLeg)


def test_build_financing_leg_single_rate_when_no_funding_config():
    leg = build_financing_leg('total_return', FinancingConfig(rate_series='SOFR', spread=0.002,
                                                                day_count='ACT/365'))
    assert isinstance(leg, SingleRateFinancingLeg)
    assert leg.day_count == 'ACT/365'


def test_build_financing_leg_dual_rate_when_funding_config_given():
    leg = build_financing_leg('total_return', FinancingConfig(rate_series='SOFR'),
                               FinancingConfig(rate_series='SOFR_FUNDING', spread=0.01))
    assert isinstance(leg, DualRateFinancingLeg)
    assert leg.funding_spread == 0.01


def test_build_financing_leg_invalid_format_raises():
    import pytest
    with pytest.raises(ValueError, match='format'):
        build_financing_leg('nope', FinancingConfig())
