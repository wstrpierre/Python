"""GenericVTIndex: the one engine class covering classic/parametrized VT
rulebooks. `__init__` resolves a VTIndexConfig into ready-to-call strategy
objects; `run()` is pure orchestration over those objects, entirely in np.

Arrays returned one element shorter than `dates` (returns, vol, weights,
financing/fee accrual, daily_factor) are padded with a leading NaN so every
field in VTIndexResult lines up positionally with `dates` -- pandas did this
alignment implicitly via the index, numpy requires it explicit.
"""
from dataclasses import dataclass

import numpy as np

from quant.vt.base import VTIndexBase, VTIndexResultBase
from quant.vt.compounding import build_compounding_rule
from quant.vt.config import VTIndexConfig
from quant.vt.estimators import build_estimator
from quant.vt.fee import build_fee_schedule
from quant.vt.financing import build_financing_leg
from quant.vt.rebalance import build_rebalance_schedule
from quant.vt.turnover import build_turnover_cost
from quant.vt.weights import build_weight_rule


@dataclass
class VTIndexResult(VTIndexResultBase):
    underlying_level: np.ndarray
    underlying_return: np.ndarray
    realized_vol: np.ndarray
    raw_weight: np.ndarray
    target_weight: np.ndarray
    scheduled_weight: np.ndarray
    applied_weight: np.ndarray
    cash_rate: np.ndarray
    funding_rate: np.ndarray
    financing_accrual: np.ndarray
    fee_accrual: np.ndarray
    turnover_cost: np.ndarray
    daily_factor: np.ndarray


class GenericVTIndex(VTIndexBase):
    def __init__(self, config: VTIndexConfig):
        super().__init__(config)
        self.underlying_field = config.underlying_field
        self.return_type = config.vol.return_type
        self.vol_estimator = build_estimator(config.vol)
        self.weight_rule = build_weight_rule(config.weight_rule)
        self.rebalance_schedule = build_rebalance_schedule(config.rebalance)
        self.financing_leg = build_financing_leg(config.format, config.financing, config.funding)
        self.fee_schedule = build_fee_schedule(config.fee)
        self.turnover_cost = build_turnover_cost(config.turnover_cost_rate)
        self.compounding_rule = build_compounding_rule()

    def run(self, dates: np.ndarray, underlying_prices: np.ndarray, cash_rate: np.ndarray,
            funding_rate: np.ndarray = None) -> VTIndexResult:
        prices = np.asarray(underlying_prices, dtype=float)
        returns = np.diff(prices) / prices[:-1]
        returns_for_vol = np.diff(np.log(prices)) if self.return_type == 'log' else returns

        vol = self.vol_estimator(returns_for_vol)
        raw_weight = self.weight_rule.raw(vol)
        target_weight = self.weight_rule(vol)
        scheduled_weight = self.rebalance_schedule.sample(target_weight)
        applied_weight = self.rebalance_schedule.apply_lag(scheduled_weight)
        financing_accrual = self.financing_leg.accrual(dates, applied_weight, cash_rate, funding_rate)
        fee_accrual = self.fee_schedule.accrual(dates, applied_weight)
        turnover_cost = self.turnover_cost.cost(applied_weight)
        daily_factor = self.compounding_rule(returns, applied_weight, financing_accrual, fee_accrual,
                                              turnover_cost)

        # warm-up (vol window / decision lag) days have no defined factor; treat as "no change"
        # so the index sits flat at initial_level until the first live rebalancing.
        factor_filled = np.nan_to_num(daily_factor, nan=1.0)
        index_level = np.concatenate(([self.initial_level], self.initial_level * np.cumprod(factor_filled)))

        return VTIndexResult(
            dates=dates,
            index_level=index_level,
            underlying_level=prices,
            underlying_return=_lead_nan(returns),
            realized_vol=_lead_nan(vol),
            raw_weight=_lead_nan(raw_weight),
            target_weight=_lead_nan(target_weight),
            scheduled_weight=_lead_nan(scheduled_weight),
            applied_weight=_lead_nan(applied_weight),
            cash_rate=cash_rate,
            funding_rate=funding_rate if funding_rate is not None else cash_rate,
            financing_accrual=_lead_nan(financing_accrual),
            fee_accrual=_lead_nan(fee_accrual),
            turnover_cost=_lead_nan(turnover_cost),
            daily_factor=_lead_nan(daily_factor),
        )


def _lead_nan(arr: np.ndarray) -> np.ndarray:
    return np.concatenate(([np.nan], arr))
