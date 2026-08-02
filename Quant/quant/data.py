"""Convenient read access to the local database.

The main loaders return wide frames ready for research: a DatetimeIndex of
dates and one column per instrument. Examples:

    from quant import data

    px = data.load_index_levels()                          # all indices, close
    px = data.load_index_levels(['^GSPC', '^N225'], start='2020-01-01')
    spx = data.load_index_ohlcv('^GSPC')                   # full OHLCV, one ticker
    rt = data.load_rates(['DGS2', 'DGS10'])                # rate fixings
    meta = data.load_instruments()                         # universe metadata

Dates are naive timestamps; instruments come back in the order requested.
Pass `tidy=True` for long format instead of pivoting. Note rate series have
different publication lags, so the last rows of a wide rates frame may be
partially NaN — .ffill() at the call site if needed.
"""
import pandas

from quant.db import connect

PRICE_FIELDS = ('open', 'high', 'low', 'close', 'volume')


def _query(sql, params, con):
    if con is not None:
        return con.execute(sql, params).df()
    con = connect(read_only=True)
    try:
        return con.execute(sql, params).df()
    finally:
        con.close()


def _load(table, key, value_expr, keys, start, end, con):
    conds, params = [], []
    if keys:
        conds.append(f'{key} IN ({", ".join("?" * len(keys))})')
        params += list(keys)
    if start:
        conds.append('date >= ?')
        params.append(str(start))
    if end:
        conds.append('date <= ?')
        params.append(str(end))
    where = f' WHERE {" AND ".join(conds)}' if conds else ''
    sql = f'SELECT date, {key}, {value_expr} AS value FROM {table}{where} ORDER BY date, {key}'
    df = _query(sql, params, con)
    df['date'] = pandas.to_datetime(df['date'])
    if keys:
        missing = set(keys) - set(df[key])
        if missing:
            raise ValueError(f'no data in {table} for: {sorted(missing)}')
    return df


def _pivot(df, key, keys):
    wide = df.pivot(index='date', columns=key, values='value').sort_index()
    return wide[list(keys)] if keys else wide


def load_index_levels(tickers=None, start=None, end=None, field='close', tidy=False, con=None):
    """EOD index levels, wide (date x ticker) unless tidy=True."""
    if field not in PRICE_FIELDS:
        raise ValueError(f'field must be one of {PRICE_FIELDS}')
    df = _load('eod_prices', 'ticker', field, tickers, start, end, con)
    return df if tidy else _pivot(df, 'ticker', tickers)


def load_index_ohlcv(ticker, start=None, end=None, con=None):
    """Full OHLCV history for one index, indexed by date."""
    conds, params = ['ticker = ?'], [ticker]
    if start:
        conds.append('date >= ?')
        params.append(str(start))
    if end:
        conds.append('date <= ?')
        params.append(str(end))
    sql = (f'SELECT date, open, high, low, close, volume FROM eod_prices'
           f' WHERE {" AND ".join(conds)} ORDER BY date')
    df = _query(sql, params, con)
    if df.empty:
        raise ValueError(f'no data in eod_prices for: {ticker!r}')
    df['date'] = pandas.to_datetime(df['date'])
    return df.set_index('date')


def load_rates(series=None, start=None, end=None, tidy=False, con=None):
    """Daily rate fixings, wide (date x series) unless tidy=True."""
    df = _load('rates', 'series', 'value', series, start, end, con)
    return df if tidy else _pivot(df, 'series', series)


def load_instruments(con=None):
    """Universe metadata (indices and rate series), indexed by ticker."""
    return _query('SELECT ticker, name, region, currency FROM instruments ORDER BY ticker',
                  [], con).set_index('ticker')

if __name__ == '__main__':
    index = 'CSEANEFE'

    print(load_index_levels([index]))
