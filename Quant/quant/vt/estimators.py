"""Volatility estimator strategy objects, resolved from VolEstimatorConfig at
construction time (see quant.vt.generic.GenericVTIndex.__init__).

Each estimator is callable: `estimator(returns) -> annualized_vol`, same
length as `returns`, NaN where there isn't enough history yet.
"""
import abc

import numpy as np


class VolEstimator(abc.ABC):
    @abc.abstractmethod
    def __call__(self, returns: np.ndarray) -> np.ndarray:
        """Annualized realized vol, same length as `returns`."""


class RollingVolEstimator(VolEstimator):
    def __init__(self, window, annualization_factor=252.0, demean=True, ddof=1, seed_vol=None, lag=0):
        self.window = window
        self.annualization_factor = annualization_factor
        self.demean = demean            # True: sample stdev (deviation from window mean)
        self.ddof = ddof                # only used when demean=True
        self.seed_vol = seed_vol        # backfills (window-1) synthetic returns so day 0 isn't NaN
        self.lag = lag                  # shifts the estimate forward by `lag` positions

    def __call__(self, returns):
        n = len(returns)
        if self.seed_vol is not None:
            synthetic = np.full(self.window - 1, self.seed_vol / np.sqrt(self.annualization_factor))
            source = np.concatenate([synthetic, returns])
        else:
            source = returns

        if len(source) < self.window:
            vol = np.full(n, np.nan)
        else:
            windows = np.lib.stride_tricks.sliding_window_view(source, self.window)
            if self.demean:
                raw = windows.std(axis=-1, ddof=self.ddof) * np.sqrt(self.annualization_factor)
            else:
                raw = np.sqrt(np.mean(windows ** 2, axis=-1) * self.annualization_factor)
            if self.seed_vol is not None:
                vol = raw                                   # already length n, live from position 0
            else:
                vol = np.full(n, np.nan)
                vol[self.window - 1:] = raw

        return _shift(vol, self.lag)


class EWMAVolEstimator(VolEstimator):
    def __init__(self, halflife, annualization_factor=252.0, seed_vol=None, lag=0):
        self.halflife = halflife
        self.annualization_factor = annualization_factor
        self.seed_vol = seed_vol        # sets the day-0 variance directly instead of bootstrapping from returns[0]
        self.lag = lag

    def __call__(self, returns):
        n = len(returns)
        variance = np.full(n, np.nan)
        if n == 0:
            return variance
        decay = 0.5 ** (1.0 / self.halflife)
        variance[0] = (self.seed_vol ** 2 / self.annualization_factor if self.seed_vol is not None
                       else returns[0] ** 2)
        for t in range(1, n):
            variance[t] = decay * variance[t - 1] + (1.0 - decay) * returns[t] ** 2
        vol = np.sqrt(variance * self.annualization_factor)
        return _shift(vol, self.lag)


class BlendVolEstimator(VolEstimator):
    def __init__(self, components, combine='max', weights=None):
        self.components = list(components)
        self.combine = combine
        self.weights = weights

    def __call__(self, returns):
        stacked = np.stack([component(returns) for component in self.components])
        if self.combine == 'max':
            return np.max(stacked, axis=0)
        if self.combine == 'min':
            return np.min(stacked, axis=0)
        if self.combine == 'mean':
            return np.mean(stacked, axis=0)
        if self.combine == 'weighted':
            return np.average(stacked, axis=0, weights=np.array(self.weights, dtype=float))
        raise ValueError(f"combine must be one of 'max', 'min', 'mean', 'weighted', got {self.combine!r}")


def _shift(arr, lag):
    if lag == 0:
        return arr
    n = len(arr)
    shifted = np.full(n, np.nan)
    if lag < n:
        shifted[lag:] = arr[:-lag]
    return shifted


ESTIMATORS = {'rolling': RollingVolEstimator, 'ewma': EWMAVolEstimator, 'blend': BlendVolEstimator}


def build_estimator(config) -> VolEstimator:
    if config.kind not in ESTIMATORS:
        raise ValueError(f'unknown vol estimator kind {config.kind!r}, must be one of {sorted(ESTIMATORS)}')
    if config.kind == 'blend':
        components = [build_estimator(c) for c in config.components]
        return BlendVolEstimator(components, combine=config.combine, weights=config.weights)
    return ESTIMATORS[config.kind](annualization_factor=config.annualization_factor, **config.params)
