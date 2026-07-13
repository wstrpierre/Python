"""Rebalance scheduling: samples the target weight onto a decision grid, then
applies the decision lag. Both operate positionally on whatever trading-day
index the caller passes in (no calendar library) -- the single most
precision-critical piece for matching a reference backtest day-for-day.
"""
import numpy as np

FREQUENCIES = ('daily', 'every_n_bdays', 'band')


class RebalanceSchedule:
    def __init__(self, frequency, n, decision_lag, band=None):
        if frequency not in FREQUENCIES:
            raise ValueError(f'frequency must be one of {FREQUENCIES}, got {frequency!r}')
        if frequency == 'band' and band is None:
            raise ValueError("band must be set when frequency == 'band'")
        self.frequency = frequency
        self.n = n
        self.decision_lag = decision_lag
        self.band = band

    def sample(self, target_weight: np.ndarray) -> np.ndarray:
        """Decision grid: every day for 'daily', every nth day (ffilled), or a dead-band trigger."""
        if self.frequency == 'daily':
            return np.array(target_weight, dtype=float, copy=True)
        if self.frequency == 'band':
            return self._sample_band(target_weight)
        grid = np.arange(0, len(target_weight), self.n)
        scheduled = np.full(len(target_weight), np.nan)
        scheduled[grid] = target_weight[grid]
        return _forward_fill(scheduled)

    def _sample_band(self, target_weight: np.ndarray) -> np.ndarray:
        """Hold the previous weight unless the target has drifted by >= band; then jump to it."""
        scheduled = np.full(len(target_weight), np.nan)
        prev = np.nan
        for t, current in enumerate(target_weight):
            if np.isnan(prev) or (not np.isnan(current) and abs(current - prev) >= self.band):
                scheduled[t] = current
            else:
                scheduled[t] = prev
            if not np.isnan(scheduled[t]):
                prev = scheduled[t]
        return scheduled

    def apply_lag(self, scheduled_weight: np.ndarray) -> np.ndarray:
        """Shift the scheduled weight forward by decision_lag positions (T decided, T+lag applied)."""
        if self.decision_lag == 0:
            return np.array(scheduled_weight, dtype=float, copy=True)
        applied = np.full(len(scheduled_weight), np.nan)
        if self.decision_lag < len(scheduled_weight):
            applied[self.decision_lag:] = scheduled_weight[:-self.decision_lag]
        return applied


def _forward_fill(arr: np.ndarray) -> np.ndarray:
    mask = ~np.isnan(arr)
    idx = np.where(mask, np.arange(len(arr)), 0)
    np.maximum.accumulate(idx, out=idx)
    return arr[idx]


def build_rebalance_schedule(config) -> RebalanceSchedule:
    return RebalanceSchedule(frequency=config.frequency, n=config.n, decision_lag=config.decision_lag,
                              band=config.band)
