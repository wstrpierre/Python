"""Common contract shared by every VT index, classic or bespoke.

`VTIndexBase` is deliberately thin: it resolves the identity attributes common
to any VT index (name, underlying, inception, initial level, currency) onto
`self` in `__init__`, and requires a `run()` implementation. It does not impose
a shared computation skeleton — bespoke indices fully reimplement `run()`.
"""
import abc
from dataclasses import dataclass
from datetime import date

import numpy as np


@dataclass(frozen=True)
class VTIndexConfigBase:
    name: str
    underlying_ticker: str
    inception_date: date
    initial_level: float = 100.0
    currency: str = 'USD'


@dataclass
class VTIndexResultBase:
    dates: np.ndarray
    index_level: np.ndarray


class VTIndexBase(abc.ABC):
    def __init__(self, config: VTIndexConfigBase):
        self.name = config.name
        self.underlying_ticker = config.underlying_ticker
        self.inception_date = config.inception_date
        self.initial_level = config.initial_level
        self.currency = config.currency

    @abc.abstractmethod
    def run(self, dates: np.ndarray, underlying_prices: np.ndarray, cash_rate: np.ndarray,
            funding_rate: np.ndarray = None) -> VTIndexResultBase:
        """Compute the index over the given market data; returns dates + index_level at minimum.

        `funding_rate` is optional: pass it only when the levered leg accrues at a
        different rate than the un-invested cash leg (see quant.vt.financing).
        """
