from datetime import date

import duckdb
import numpy as np
import pytest

from quant.db import SCHEMA
from quant.vt.config import FinancingConfig, VolEstimatorConfig, VTIndexConfig
from quant.vt.loaders import MarketData, load_market_data


@pytest.fixture
def con():
    con = duckdb.connect(':memory:')
    con.execute(SCHEMA)
    con.executemany('INSERT INTO instruments VALUES (?, ?, ?, ?)', [
        ('^GSPC', 'S&P 500', 'US', 'USD'),
        ('SOFR', 'SOFR', 'US', 'USD'),
        ('FUNDING', 'Funding rate', 'US', 'USD'),
    ])
    con.executemany(
        'INSERT INTO eod_prices (ticker, date, open, high, low, close, volume, source) '
        'VALUES (?, ?, ?, ?, ?, ?, ?, ?)', [
            ('^GSPC', '2024-01-02', 4700, 4750, 4690, 4740, 1000, 'test'),
            ('^GSPC', '2024-01-03', 4740, 4760, 4700, 4710, 1100, 'test'),
            ('^GSPC', '2024-01-04', 4710, 4730, 4700, 4720, 1200, 'test'),
        ])
    con.executemany('INSERT INTO rates (series, date, value, source) VALUES (?, ?, ?, ?)', [
        ('SOFR', '2024-01-02', 5.30, 'test'),
        ('SOFR', '2024-01-03', 5.32, 'test'),
        # deliberately missing 2024-01-04 to exercise the ffill
        ('FUNDING', '2024-01-02', 7.00, 'test'),
        ('FUNDING', '2024-01-03', 7.10, 'test'),
        ('FUNDING', '2024-01-04', 7.20, 'test'),
    ])
    return con


def _config(funding=None):
    return VTIndexConfig(
        name='TEST', underlying_ticker='^GSPC', inception_date=date(2024, 1, 2),
        vol=VolEstimatorConfig(kind='ewma', params={'halflife': 5}),
        financing=FinancingConfig(rate_series='SOFR'),
        funding=funding,
    )


def test_load_market_data_shapes_and_alignment(con):
    market_data = load_market_data(_config(), con=con)
    assert isinstance(market_data, MarketData)
    assert all(isinstance(d, date) for d in market_data.dates)
    assert market_data.dates[0] == date(2024, 1, 2)
    np.testing.assert_allclose(market_data.underlying_prices, [4740, 4710, 4720])
    np.testing.assert_allclose(market_data.cash_rate, [5.30, 5.32, 5.32])  # ffilled


def test_load_market_data_reuses_cash_rate_when_no_funding_config(con):
    market_data = load_market_data(_config(), con=con)
    np.testing.assert_allclose(market_data.funding_rate, market_data.cash_rate)


def test_load_market_data_loads_distinct_funding_series(con):
    market_data = load_market_data(_config(funding=FinancingConfig(rate_series='FUNDING')), con=con)
    np.testing.assert_allclose(market_data.funding_rate, [7.00, 7.10, 7.20])
    np.testing.assert_allclose(market_data.cash_rate, [5.30, 5.32, 5.32])


def test_load_market_data_respects_start(con):
    market_data = load_market_data(_config(), start='2024-01-03', con=con)
    assert len(market_data.dates) == 2
    np.testing.assert_allclose(market_data.underlying_prices, [4710, 4720])
