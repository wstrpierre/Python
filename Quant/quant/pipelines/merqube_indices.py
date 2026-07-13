"""Load MerQube VT index and base index historical levels into DuckDB.

MerQube data currently comes from manually downloaded CSV exports -- no API
key configured yet (see data/merqube/levels/), one file per ticker named
`{ticker}_index_levels.csv`, with a `date, "{ticker} - price return"` header.

Unlike the API-backed pipelines, there's no incremental fetch: each run
re-reads the full local CSV and upserts. This is cheap (small local files)
and correctly picks up any MerQube restatements to historical values, since
loads are idempotent upserts on (ticker, date).

Usage:
    python -m quant.pipelines.merqube_indices                    # load all configured tickers
    python -m quant.pipelines.merqube_indices --tickers MQFDDA35  # subset
"""
import argparse

import pandas

from quant.config import DATA_DIR, MERQUBE_INDICES
from quant.db import connect

SOURCE = 'merqube'
LEVELS_DIR = DATA_DIR / 'merqube' / 'levels'


def extract(ticker):
    path = LEVELS_DIR / f'{ticker}_index_levels.csv'
    return pandas.read_csv(path)


def transform(df, ticker):
    if df.empty:
        return df
    value_col = [c for c in df.columns if c != 'date'][0]
    df = df.rename(columns={value_col: 'close'})
    df['date'] = pandas.to_datetime(df['date']).dt.date
    df['close'] = pandas.to_numeric(df['close'].astype(str).str.strip(), errors='coerce')
    df['open'] = None
    df['high'] = None
    df['low'] = None
    df['volume'] = None
    df['ticker'] = ticker
    df['source'] = SOURCE
    df = df[['ticker', 'date', 'open', 'high', 'low', 'close', 'volume', 'source']]
    n_before = len(df)
    df = df.dropna(subset=['close']).sort_values('date')
    if len(df) < n_before:
        print(f'{ticker:12} dropped {n_before - len(df)} row(s) with an unparseable close')
    return df


def load(con, df):
    if df.empty:
        return 0
    con.register('batch', df)
    con.execute("""
        INSERT INTO eod_prices (ticker, date, open, high, low, close, volume, source)
        SELECT ticker, date, open, high, low, close, volume, source FROM batch
        ON CONFLICT (ticker, date) DO UPDATE SET
            open = excluded.open, high = excluded.high, low = excluded.low,
            close = excluded.close, volume = excluded.volume,
            source = excluded.source, loaded_at = now()
    """)
    con.unregister('batch')
    return len(df)


def sync_instruments(con):
    rows = [(t, name, region, currency) for t, (name, region, currency, kind, base) in MERQUBE_INDICES.items()]
    con.executemany(
        'INSERT OR REPLACE INTO instruments (ticker, name, region, currency) VALUES (?, ?, ?, ?)',
        rows)


def run(tickers=None):
    con = connect()
    sync_instruments(con)
    total = 0
    for ticker in tickers or MERQUBE_INDICES:
        try:
            df = transform(extract(ticker), ticker)
        except Exception as e:
            print(f'{ticker:12} FAILED: {e}')
            continue
        n = load(con, df)
        total += n
        print(f'{ticker:12} +{n} rows')
    con.close()
    print(f'Done: {total} rows loaded.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tickers', nargs='+', help='subset of MerQube tickers to update')
    args = parser.parse_args()
    run(tickers=args.tickers)
