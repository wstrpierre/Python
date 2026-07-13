"""Compounding rule: combines underlying return, financing, and fee into the
daily index step factor. Behind a registry so a rulebook needing a different
formula (e.g. cash leg not remunerated, fee on exposure only) is additive.
"""
import abc

import numpy as np


class CompoundingRule(abc.ABC):
    @abc.abstractmethod
    def __call__(self, returns: np.ndarray, applied_weight: np.ndarray,
                 financing_accrual: np.ndarray, fee_accrual: np.ndarray,
                 turnover_cost: np.ndarray = None) -> np.ndarray:
        """Daily multiplicative step factor."""


class ClassicCompounding(CompoundingRule):
    def __call__(self, returns, applied_weight, financing_accrual, fee_accrual, turnover_cost=None):
        factor = 1.0 + applied_weight * returns + (1.0 - applied_weight) * financing_accrual - fee_accrual
        if turnover_cost is not None:
            factor = factor - turnover_cost
        return factor


def build_compounding_rule() -> CompoundingRule:
    return ClassicCompounding()
