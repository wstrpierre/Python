"""Financing leg: accrual on the un-invested/levered portion of NAV.

Three variants, selected by VTIndexConfig.format and whether a funding
config is supplied:
  - NoFinancingLeg: 'excess_return' format -- no cash/funding leg at all,
    matching MerQube's Excess Return Perf formula (no cash-return add-on).
  - SingleRateFinancingLeg: 'total_return' with one rate for both the
    un-invested and levered case (the classic case).
  - DualRateFinancingLeg: 'total_return' with a distinct funding config --
    the un-invested portion (applied_weight <= 1) earns the cash rate, the
    levered portion (applied_weight > 1) pays the (typically higher) funding rate.
"""
import abc

import numpy as np

from quant.vt.calendar import day_count_fractions


class FinancingLeg(abc.ABC):
    @abc.abstractmethod
    def accrual(self, dates: np.ndarray, applied_weight: np.ndarray,
                cash_rate: np.ndarray, funding_rate: np.ndarray = None) -> np.ndarray:
        """Per-period accrual rate (already day-count-scaled), applied to (1 - applied_weight)."""


class NoFinancingLeg(FinancingLeg):
    def accrual(self, dates, applied_weight, cash_rate, funding_rate=None):
        return np.zeros(len(dates) - 1)


class SingleRateFinancingLeg(FinancingLeg):
    def __init__(self, spread, day_count):
        self.spread = spread
        self.day_count = day_count

    def accrual(self, dates, applied_weight, cash_rate, funding_rate=None):
        dcf = day_count_fractions(dates, self.day_count)
        rate = cash_rate[:-1] / 100.0 + self.spread
        return rate * dcf


class DualRateFinancingLeg(FinancingLeg):
    def __init__(self, cash_spread, cash_day_count, funding_spread, funding_day_count):
        self.cash_spread = cash_spread
        self.cash_day_count = cash_day_count
        self.funding_spread = funding_spread
        self.funding_day_count = funding_day_count

    def accrual(self, dates, applied_weight, cash_rate, funding_rate):
        cash_leg = (cash_rate[:-1] / 100.0 + self.cash_spread) * day_count_fractions(dates, self.cash_day_count)
        funding_leg = (funding_rate[:-1] / 100.0 + self.funding_spread) * day_count_fractions(
            dates, self.funding_day_count)
        return np.where(applied_weight <= 1.0, cash_leg, funding_leg)


def build_financing_leg(return_format, financing_config, funding_config=None) -> FinancingLeg:
    if return_format == 'excess_return':
        return NoFinancingLeg()
    if return_format != 'total_return':
        raise ValueError(f"format must be 'total_return' or 'excess_return', got {return_format!r}")
    if funding_config is None:
        return SingleRateFinancingLeg(spread=financing_config.spread, day_count=financing_config.day_count)
    return DualRateFinancingLeg(
        cash_spread=financing_config.spread, cash_day_count=financing_config.day_count,
        funding_spread=funding_config.spread, funding_day_count=funding_config.day_count,
    )
