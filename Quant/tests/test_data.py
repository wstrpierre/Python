import duckdb
import pandas
import pytest

from quant import data
from quant.db import SCHEMA


@pytest.fixture
def con():
    con = duckdb.connect(':memory:')
    con.execute(SCHEMA)
    con.executemany('INSERT INTO instruments VALUES (?, ?, ?, ?)', [
        ('^GSPC', 'S&P 500', 'US', 'USD'),
        ('^N225', 'Nikkei 225', 'JP', 'JPY'),
        ('DGS10', 'US Treasury 10Y', 'US', 'USD'),
    ])
    con.executemany(
        'INSERT INTO eod_prices (ticker, date, open, high, low, close, volume, source) '
        'VALUES (?, ?, ?, ?, ?, ?, ?, ?)', [
            ('^GSPC', '2024-01-02', 4700, 4750, 4690, 4740, 1000, 'test'),
            ('^GSPC', '2024-01-03', 4740, 4760, 4700, 4710, 1100, 'test'),
            ('^N225', '2024-01-04', 33000, 33500, 32900, 33400, 2000, 'test'),
        ])
    con.executemany('INSERT INTO rates (series, date, value, source) VALUES (?, ?, ?, ?)', [
        ('DGS10', '2024-01-02', 4.05, 'test'),
        ('DGS10', '2024-01-03', 4.10, 'test'),
    ])
    return con


def test_load_index_levels_wide(con):
    px = data.load_index_levels(con=con)
    assert list(px.columns) == ['^GSPC', '^N225']
    assert isinstance(px.index, pandas.DatetimeIndex)
    assert px.loc['2024-01-03', '^GSPC'] == 4710
    assert pandas.isna(px.loc['2024-01-02', '^N225'])  # not traded that day


def test_load_index_levels_ordered_and_filtered(con):
    px = data.load_index_levels(['^N225', '^GSPC'], start='2024-01-03', con=con)
    assert list(px.columns) == ['^N225', '^GSPC']  # requested order kept
    assert px.index.min() == pandas.Timestamp('2024-01-03')


def test_load_index_levels_unknown_ticker_raises(con):
    with pytest.raises(ValueError, match='NOPE'):
        data.load_index_levels(['^GSPC', 'NOPE'], con=con)


def test_load_index_levels_bad_field_raises(con):
    with pytest.raises(ValueError, match='field'):
        data.load_index_levels(field='closee', con=con)


def test_load_index_levels_tidy(con):
    df = data.load_index_levels(tidy=True, con=con)
    assert list(df.columns) == ['date', 'ticker', 'value']
    assert len(df) == 3


def test_load_index_ohlcv(con):
    df = data.load_index_ohlcv('^GSPC', con=con)
    assert list(df.columns) == ['open', 'high', 'low', 'close', 'volume']
    assert len(df) == 2
    with pytest.raises(ValueError, match='NOPE'):
        data.load_index_ohlcv('NOPE', con=con)


def test_load_rates_wide(con):
    rt = data.load_rates(con=con)
    assert list(rt.columns) == ['DGS10']
    assert rt.loc['2024-01-03', 'DGS10'] == 4.10


def test_load_instruments(con):
    meta = data.load_instruments(con=con)
    assert meta.loc['^GSPC', 'name'] == 'S&P 500'
    assert set(meta.columns) == {'name', 'region', 'currency'}
