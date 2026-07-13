import numpy as np
import pytest

from quant.vt.config import RebalanceConfig
from quant.vt.rebalance import RebalanceSchedule, build_rebalance_schedule


def test_daily_sample_passes_through():
    schedule = RebalanceSchedule(frequency='daily', n=1, decision_lag=1)
    target = np.array([0.5, 0.6, 0.7])
    np.testing.assert_allclose(schedule.sample(target), target)


def test_every_n_bdays_sample_ffills_between_grid_dates():
    schedule = RebalanceSchedule(frequency='every_n_bdays', n=3, decision_lag=0)
    target = np.array([1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0])
    scheduled = schedule.sample(target)
    # grid at positions 0, 3, 6 -> values 1.0, 4.0, 7.0 held flat in between
    np.testing.assert_allclose(scheduled, [1.0, 1.0, 1.0, 4.0, 4.0, 4.0, 7.0])


def test_apply_lag_shifts_positionally():
    scheduled = np.array([1.0, 2.0, 3.0, 4.0])
    applied = RebalanceSchedule(frequency='daily', n=1, decision_lag=2).apply_lag(scheduled)
    assert np.isnan(applied[:2]).all()
    np.testing.assert_allclose(applied[2:], [1.0, 2.0])


def test_apply_lag_zero_is_passthrough():
    scheduled = np.array([1.0, 2.0, 3.0])
    applied = RebalanceSchedule(frequency='daily', n=1, decision_lag=0).apply_lag(scheduled)
    np.testing.assert_allclose(applied, scheduled)


def test_lag_one_vs_two_differ():
    scheduled = np.array([10.0, 20.0, 30.0, 40.0])
    lag1 = RebalanceSchedule(frequency='daily', n=1, decision_lag=1).apply_lag(scheduled)
    lag2 = RebalanceSchedule(frequency='daily', n=1, decision_lag=2).apply_lag(scheduled)
    assert not np.allclose(np.nan_to_num(lag1), np.nan_to_num(lag2))


def test_invalid_frequency_raises():
    with pytest.raises(ValueError, match='frequency'):
        RebalanceSchedule(frequency='monthly', n=1, decision_lag=1)


def test_band_requires_band_value():
    with pytest.raises(ValueError, match='band'):
        RebalanceSchedule(frequency='band', n=1, decision_lag=0)


def test_band_holds_until_drift_exceeds_threshold():
    schedule = RebalanceSchedule(frequency='band', n=1, decision_lag=0, band=0.10)
    target = np.array([1.0, 1.02, 1.05, 1.15, 1.16, 0.95])
    scheduled = schedule.sample(target)
    # starts at 1.0; 1.02/1.05 stay within 0.10 -> held at 1.0; 1.15 breaches -> jumps;
    # 1.16 within 0.10 of 1.15 -> held; 0.95 breaches (|0.95-1.15|=0.20) -> jumps
    np.testing.assert_allclose(scheduled, [1.0, 1.0, 1.0, 1.15, 1.15, 0.95])


def test_band_propagates_nan_during_warmup():
    schedule = RebalanceSchedule(frequency='band', n=1, decision_lag=0, band=0.10)
    target = np.array([np.nan, np.nan, 0.5, 0.51])
    scheduled = schedule.sample(target)
    assert np.isnan(scheduled[:2]).all()
    np.testing.assert_allclose(scheduled[2:], [0.5, 0.5])  # first real value, then held (drift < band)


def test_build_rebalance_schedule():
    schedule = build_rebalance_schedule(RebalanceConfig(frequency='every_n_bdays', n=5, decision_lag=2))
    assert schedule.frequency == 'every_n_bdays'
    assert schedule.n == 5
    assert schedule.decision_lag == 2


def test_build_rebalance_schedule_band():
    schedule = build_rebalance_schedule(RebalanceConfig(frequency='band', decision_lag=0, band=0.05))
    assert schedule.frequency == 'band'
    assert schedule.band == 0.05
