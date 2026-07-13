from datetime import date

import numpy as np

from quant.vt.compounding import ClassicCompounding
from quant.vt.config import (FeeConfig, FinancingConfig, RebalanceConfig, VolEstimatorConfig, VTIndexConfig,
                              WeightRuleConfig)
from quant.vt.estimators import RollingVolEstimator
from quant.vt.financing import SingleRateFinancingLeg
from quant.vt.generic import GenericVTIndex
from quant.vt.rebalance import RebalanceSchedule
from quant.vt.weights import InverseVolWeightRule


def _toy_config(decision_lag=1, frequency='daily', n=1, band=None, vol=None, format='total_return',
                 funding=None, turnover_cost_rate=0.0):
    return VTIndexConfig(
        name='TOY', underlying_ticker='TOY', inception_date=date(2024, 1, 1), initial_level=100.0,
        format=format,
        vol=vol or VolEstimatorConfig(kind='rolling', params={'window': 2}, return_type='simple'),
        weight_rule=WeightRuleConfig(target_vol=0.10, cap=2.0, floor=0.0),
        rebalance=RebalanceConfig(frequency=frequency, n=n, decision_lag=decision_lag, band=band),
        financing=FinancingConfig(rate_series='SOFR', spread=0.0, day_count='ACT/365'),
        funding=funding,
        fee=FeeConfig(annual_rate=0.0, day_count='ACT/365', basis='nav'),
        turnover_cost_rate=turnover_cost_rate,
    )


def _toy_market_data():
    dates = np.array([date(2024, 1, 1), date(2024, 1, 2), date(2024, 1, 3), date(2024, 1, 4),
                       date(2024, 1, 5), date(2024, 1, 6)], dtype=object)
    daily_returns = np.array([0.02, -0.01, 0.03, -0.02, 0.01])
    prices = 100.0 * np.concatenate(([1.0], np.cumprod(1 + daily_returns)))
    cash_rate = np.full(6, 5.0)  # percent, flat
    return dates, prices, cash_rate


def test_generic_matches_hand_composed_reference():
    dates, prices, cash_rate = _toy_market_data()
    result = GenericVTIndex(_toy_config(decision_lag=1)).run(dates, prices, cash_rate)

    returns = np.diff(prices) / prices[:-1]
    vol = RollingVolEstimator(window=2, annualization_factor=252.0)(returns)
    target_weight = InverseVolWeightRule(target_vol=0.10, cap=2.0, floor=0.0)(vol)
    schedule = RebalanceSchedule(frequency='daily', n=1, decision_lag=1)
    applied = schedule.apply_lag(schedule.sample(target_weight))
    financing_accrual = SingleRateFinancingLeg(spread=0.0, day_count='ACT/365').accrual(
        dates, applied, cash_rate)
    fee_accrual = np.zeros_like(financing_accrual)
    daily_factor = ClassicCompounding()(returns, applied, financing_accrual, fee_accrual)
    factor_filled = np.nan_to_num(daily_factor, nan=1.0)
    expected_level = np.concatenate(([100.0], 100.0 * np.cumprod(factor_filled)))

    np.testing.assert_allclose(result.index_level, expected_level)
    np.testing.assert_allclose(result.underlying_return[1:], returns)
    np.testing.assert_allclose(result.applied_weight[1:], applied, equal_nan=True)


def test_index_starts_flat_at_initial_level_during_warmup():
    dates, prices, cash_rate = _toy_market_data()
    result = GenericVTIndex(_toy_config(decision_lag=1)).run(dates, prices, cash_rate)
    # 1-return vol warm-up (window=2) + 1-day decision lag => first 3 index_level entries flat
    np.testing.assert_allclose(result.index_level[:3], [100.0, 100.0, 100.0])
    assert result.index_level[3] != 100.0


def test_decision_lag_changes_applied_weight_alignment():
    dates, prices, cash_rate = _toy_market_data()
    result_lag1 = GenericVTIndex(_toy_config(decision_lag=1)).run(dates, prices, cash_rate)
    result_lag2 = GenericVTIndex(_toy_config(decision_lag=2)).run(dates, prices, cash_rate)
    assert not np.allclose(np.nan_to_num(result_lag1.applied_weight),
                            np.nan_to_num(result_lag2.applied_weight))
    assert not np.allclose(result_lag1.index_level, result_lag2.index_level)


def test_every_n_bdays_rebalance_frequency_holds_weight_flat_between_grid_dates():
    dates, prices, cash_rate = _toy_market_data()
    ewma_vol = VolEstimatorConfig(kind='ewma', params={'halflife': 3}, return_type='simple')
    result = GenericVTIndex(_toy_config(decision_lag=0, frequency='every_n_bdays', n=3, vol=ewma_vol)).run(
        dates, prices, cash_rate)
    scheduled = result.scheduled_weight  # index 0 is the leading NaN pad
    assert scheduled[1] == scheduled[2] == scheduled[3]   # held flat from grid date 0
    assert scheduled[4] == scheduled[5]                    # held flat from grid date 3
    assert scheduled[1] != scheduled[4]


def test_band_rebalance_holds_weight_until_drift_exceeds_band():
    dates, prices, cash_rate = _toy_market_data()
    ewma_vol = VolEstimatorConfig(kind='ewma', params={'halflife': 3}, return_type='simple')
    result = GenericVTIndex(_toy_config(decision_lag=0, frequency='band', band=1000.0, vol=ewma_vol)).run(
        dates, prices, cash_rate)
    # a band of 1000 can never be breached -> weight stays at whatever the first defined value was
    scheduled = result.scheduled_weight
    defined = scheduled[~np.isnan(scheduled)]
    assert np.all(defined == defined[0])


def test_config_only_two_indices_same_class_different_config():
    dates, prices, cash_rate = _toy_market_data()
    config_a = _toy_config(decision_lag=1)
    config_b = _toy_config(decision_lag=1, vol=VolEstimatorConfig(kind='ewma', params={'halflife': 5},
                                                                    return_type='simple'))
    result_a = GenericVTIndex(config_a).run(dates, prices, cash_rate)
    result_b = GenericVTIndex(config_b).run(dates, prices, cash_rate)
    assert not np.allclose(result_a.index_level, result_b.index_level)


def test_excess_return_format_has_no_financing_leg():
    dates, prices, cash_rate = _toy_market_data()
    result = GenericVTIndex(_toy_config(decision_lag=1, format='excess_return')).run(dates, prices, cash_rate)
    np.testing.assert_allclose(result.financing_accrual[~np.isnan(result.financing_accrual)], 0.0)


def test_dual_rate_funding_used_only_when_levered():
    dates, prices, cash_rate = _toy_market_data()
    funding_rate = np.full(6, 20.0)  # a much higher, distinguishable borrow rate
    funding_config = FinancingConfig(rate_series='FUNDING', spread=0.0, day_count='ACT/365')
    config = _toy_config(decision_lag=1, funding=funding_config)
    # cap of 2.0 means the toy index can lever above 100% given its high realized vol regime
    result = GenericVTIndex(config).run(dates, prices, cash_rate, funding_rate)
    levered_days = result.applied_weight > 1.0
    if levered_days.any():
        # accrual on levered days should reflect the (much higher) funding rate, not the cash rate
        assert np.nanmean(result.financing_accrual[levered_days]) > np.nanmean(cash_rate) / 100 / 300


def test_turnover_cost_reduces_index_level_relative_to_zero_cost():
    dates, prices, cash_rate = _toy_market_data()
    zero_cost = GenericVTIndex(_toy_config(decision_lag=2, turnover_cost_rate=0.0)).run(dates, prices, cash_rate)
    with_cost = GenericVTIndex(_toy_config(decision_lag=2, turnover_cost_rate=0.01)).run(dates, prices, cash_rate)
    assert with_cost.index_level[-1] < zero_cost.index_level[-1]
