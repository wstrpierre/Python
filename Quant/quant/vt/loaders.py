"""Adapter between quant.data (pandas/DuckDB) and the numpy-only VT core.

This is the only module in quant.vt that touches quant.data or pandas as
input to the calculation. Porting the VT framework to a different bank's
data platform means rewriting this module only -- the rest of quant.vt is
untouched.
"""
from dataclasses import dataclass

import numpy as np

from quant import data


@dataclass
class MarketData:
    dates: np.ndarray
    underlying_prices: np.ndarray
    cash_rate: np.ndarray
    funding_rate: np.ndarray


def load_market_data(config, start=None, end=None, con=None) -> MarketData:
    px = data.load_index_levels([config.underlying_ticker], field=config.underlying_field,
                                 start=start, end=end, con=con)[config.underlying_ticker]

    def load_rate(rate_config):
        series = data.load_rates([rate_config.rate_series], start=start, end=end, con=con)[rate_config.rate_series]
        return series.reindex(px.index).ffill().values.astype(float)

    cash_rate = load_rate(config.financing)
    funding_rate = load_rate(config.funding) if config.funding is not None else cash_rate

    return MarketData(
        dates=px.index.date,
        underlying_prices=px.values.astype(float),
        cash_rate=cash_rate,
        funding_rate=funding_rate,
    )
