"""Weight-rule strategy objects, resolved from WeightRuleConfig at construction
time. Cap/floor are bundled into the rule itself (self-contained object);
`.raw()` keeps the uncapped value available for diagnostics.
"""
import abc

import numpy as np


class WeightRule(abc.ABC):
    @abc.abstractmethod
    def raw(self, vol: np.ndarray) -> np.ndarray:
        """Uncapped/unfloored target exposure, for diagnostics."""

    @abc.abstractmethod
    def __call__(self, vol: np.ndarray) -> np.ndarray:
        """Capped/floored exposure -- the value actually used downstream."""


class InverseVolWeightRule(WeightRule):
    def __init__(self, target_vol, cap, floor):
        self.target_vol = target_vol
        self.cap = cap
        self.floor = floor

    def raw(self, vol):
        with np.errstate(divide='ignore', invalid='ignore'):
            return self.target_vol / vol

    def __call__(self, vol):
        return np.clip(self.raw(vol), self.floor, self.cap)


WEIGHT_RULES = {'inverse_vol': InverseVolWeightRule}


def build_weight_rule(config) -> WeightRule:
    if config.kind not in WEIGHT_RULES:
        raise ValueError(f'unknown weight rule kind {config.kind!r}, must be one of {sorted(WEIGHT_RULES)}')
    return WEIGHT_RULES[config.kind](target_vol=config.target_vol, cap=config.cap, floor=config.floor)
