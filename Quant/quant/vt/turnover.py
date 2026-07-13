"""Turnover cost: a single blended rate applied to the change in the VT
weight itself, independent of base-index composition.

This is the generic form of MerQube's Index Rebalancing Cost, valid when
fee-in == fee-out, equal across constituents, and the base index is fully
invested with all-positive effective weights (Sigma|EW_i| == 1) -- under
those assumptions MerQube's per-constituent cost collapses exactly to
`rate * |applied_weight_t - applied_weight_{t-1}|`.
"""
import numpy as np


class TurnoverCost:
    def __init__(self, rate):
        self.rate = rate

    def cost(self, applied_weight: np.ndarray) -> np.ndarray:
        # a weight becoming defined for the first time (prior value NaN, i.e. no prior
        # position) costs nothing to establish -- matches MerQube's RC_0 = 0 convention.
        prev = np.concatenate(([np.nan], applied_weight[:-1]))
        prev_or_current = np.where(np.isnan(prev), applied_weight, prev)
        delta = applied_weight - prev_or_current
        return self.rate * np.abs(delta)


def build_turnover_cost(rate) -> TurnoverCost:
    return TurnoverCost(rate=rate)
