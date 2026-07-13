import numpy as np
import pytest

from quant.vt.config import VolEstimatorConfig
from quant.vt.estimators import BlendVolEstimator, EWMAVolEstimator, RollingVolEstimator, build_estimator


def test_rolling_vol_matches_manual_std():
    returns = np.array([0.01, -0.02, 0.015, 0.005, -0.01, 0.02])
    window = 3
    estimator = RollingVolEstimator(window=window, annualization_factor=252.0)
    vol = estimator(returns)
    assert np.isnan(vol[:window - 1]).all()
    for i in range(window - 1, len(returns)):
        expected = np.std(returns[i - window + 1:i + 1], ddof=1) * np.sqrt(252.0)
        assert vol[i] == pytest.approx(expected)


def test_rolling_vol_insufficient_history_is_all_nan():
    returns = np.array([0.01, -0.02])
    vol = RollingVolEstimator(window=5)(returns)
    assert np.isnan(vol).all()


def test_rolling_vol_demean_false_matches_zero_mean_rms():
    returns = np.array([0.01, -0.02, 0.015, 0.005, -0.01, 0.02])
    window = 3
    vol = RollingVolEstimator(window=window, annualization_factor=252.0, demean=False)(returns)
    for i in range(window - 1, len(returns)):
        w = returns[i - window + 1:i + 1]
        expected = np.sqrt(np.mean(w ** 2) * 252.0)
        assert vol[i] == pytest.approx(expected)


def test_rolling_vol_ddof_zero_vs_one_differ():
    returns = np.array([0.01, -0.02, 0.015, 0.005, -0.01, 0.02])
    vol_ddof1 = RollingVolEstimator(window=3, ddof=1)(returns)
    vol_ddof0 = RollingVolEstimator(window=3, ddof=0)(returns)
    assert not np.allclose(vol_ddof1[2:], vol_ddof0[2:])


def test_rolling_vol_seed_backfills_warmup():
    returns = np.array([0.01, -0.02, 0.015])
    seed_vol = 0.20
    vol = RollingVolEstimator(window=3, annualization_factor=252.0, seed_vol=seed_vol)(returns)
    assert not np.isnan(vol).any()  # no NaN warm-up at all, unlike the unseeded case
    synthetic = np.full(2, seed_vol / np.sqrt(252.0))
    expected0 = np.std(np.concatenate([synthetic, returns[:1]]), ddof=1) * np.sqrt(252.0)
    assert vol[0] == pytest.approx(expected0)


def test_rolling_vol_lag_shifts_output_forward():
    returns = np.array([0.01, -0.02, 0.015, 0.005, -0.01, 0.02])
    unlagged = RollingVolEstimator(window=3)(returns)
    lagged = RollingVolEstimator(window=3, lag=2)(returns)
    assert np.isnan(lagged[:2]).all()
    np.testing.assert_allclose(lagged[2:], unlagged[:-2], equal_nan=True)


def test_ewma_vol_matches_manual_recursion():
    returns = np.array([0.01, -0.02, 0.015, 0.005])
    halflife = 10.0
    vol = EWMAVolEstimator(halflife=halflife, annualization_factor=252.0)(returns)

    decay = 0.5 ** (1.0 / halflife)
    variance = returns[0] ** 2
    expected = [np.sqrt(variance * 252.0)]
    for r in returns[1:]:
        variance = decay * variance + (1 - decay) * r ** 2
        expected.append(np.sqrt(variance * 252.0))

    np.testing.assert_allclose(vol, expected)


def test_ewma_vol_seed_sets_day_zero_directly():
    returns = np.array([0.01, -0.02, 0.015])
    seed_vol = 0.20
    vol = EWMAVolEstimator(halflife=10.0, annualization_factor=252.0, seed_vol=seed_vol)(returns)
    assert vol[0] == pytest.approx(seed_vol)


def test_ewma_vol_lag_shifts_output_forward():
    returns = np.array([0.01, -0.02, 0.015, 0.005])
    unlagged = EWMAVolEstimator(halflife=10.0)(returns)
    lagged = EWMAVolEstimator(halflife=10.0, lag=1)(returns)
    assert np.isnan(lagged[:1]).all()
    np.testing.assert_allclose(lagged[1:], unlagged[:-1])


def test_blend_max_combine():
    returns = np.array([0.01, -0.02, 0.015, 0.005, -0.01, 0.02])
    short, long_ = RollingVolEstimator(window=2), RollingVolEstimator(window=3)
    vol = BlendVolEstimator([short, long_], combine='max')(returns)
    expected = np.max(np.stack([short(returns), long_(returns)]), axis=0)
    np.testing.assert_allclose(vol, expected, equal_nan=True)


def test_blend_weighted_combine():
    returns = np.array([0.01, -0.02, 0.015, 0.005, -0.01, 0.02])
    short, other = RollingVolEstimator(window=2), RollingVolEstimator(window=2)
    vol = BlendVolEstimator([short, other], combine='weighted', weights=[0.25, 0.75])(returns)
    expected = 0.25 * short(returns) + 0.75 * other(returns)
    np.testing.assert_allclose(vol, expected)


def test_blend_unknown_combine_raises():
    returns = np.array([0.01, -0.02])
    blend = BlendVolEstimator([RollingVolEstimator(window=2)], combine='nope')
    with pytest.raises(ValueError, match='combine'):
        blend(returns)


def test_build_estimator_dispatches_and_recurses_blend():
    config = VolEstimatorConfig(
        kind='blend', combine='mean',
        components=(
            VolEstimatorConfig(kind='rolling', params={'window': 2}),
            VolEstimatorConfig(kind='ewma', params={'halflife': 5}),
        ),
    )
    estimator = build_estimator(config)
    assert isinstance(estimator, BlendVolEstimator)
    assert isinstance(estimator.components[0], RollingVolEstimator)
    assert isinstance(estimator.components[1], EWMAVolEstimator)


def test_build_estimator_unknown_kind_raises():
    with pytest.raises(ValueError, match='unknown vol estimator kind'):
        build_estimator(VolEstimatorConfig(kind='nope'))
