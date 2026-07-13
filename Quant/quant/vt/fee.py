"""Fee/decrement schedule: an annualized fee deducted daily, on NAV or on exposure."""
import numpy as np

from quant.vt.calendar import day_count_fractions


class FeeSchedule:
    def __init__(self, annual_rate, day_count, basis):
        if basis not in ('nav', 'exposure'):
            raise ValueError(f"basis must be 'nav' or 'exposure', got {basis!r}")
        self.annual_rate = annual_rate
        self.day_count = day_count
        self.basis = basis

    def accrual(self, dates: np.ndarray, applied_weight: np.ndarray) -> np.ndarray:
        dcf = day_count_fractions(dates, self.day_count)
        if self.basis == 'nav':
            return np.full(len(dcf), self.annual_rate) * dcf
        return applied_weight * self.annual_rate * dcf


def build_fee_schedule(config) -> FeeSchedule:
    return FeeSchedule(annual_rate=config.annual_rate, day_count=config.day_count, basis=config.basis)
