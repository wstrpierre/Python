"""Fetch end-of-day levels for the index universe and load them into DuckDB.

Incremental by default: only dates newer than what is already stored are
fetched. Loads are idempotent upserts on (ticker, date), so re-runs are safe.

Usage:
    python -m quant.pipelines.eod_indices            # incremental update
    python -m quant.pipelines.eod_indices --full     # backfill from START_DATE
    python -m quant.pipelines.eod_indices --tickers ^GSPC ^N225
"""
import argparse

import pandas
import yfinance

from quant.config import INDICES, START_DATE
from quant.db import connect

SOURCE = 'yfinance'


def extract(ticker, start):
    df = yfinance.Ticker(ticker).history(start=start, auto_adjust=False)
    return df


def transform(df, ticker):
    if df.empty:
        return df
    df = df.reset_index()
    df['date'] = pandas.to_datetime(df['Date']).dt.tz_localize(None).dt.date
    df = df.rename(columns={'Open': 'open', 'High': 'high', 'Low': 'low',
                            'Close': 'close', 'Volume': 'volume'})
    df['ticker'] = ticker
    df['source'] = SOURCE
    df = df[['ticker', 'date', 'open', 'high', 'low', 'close', 'volume', 'source']]
    return df.dropna(subset=['close'])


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
    rows = [(t, *meta) for t, meta in INDICES.items()]
    con.executemany(
        'INSERT OR REPLACE INTO instruments (ticker, name, region, currency) VALUES (?, ?, ?, ?)',
        rows)


def start_date_for(con, ticker, full):
    # Re-fetch from the last stored date (not the day after): avoids asking
    # yfinance for a start date in the future, and refreshes a provisional
    # close if the previous run happened before the market settled.
    if full:
        return START_DATE
    last = con.execute('SELECT max(date) FROM eod_prices WHERE ticker = ?', [ticker]).fetchone()[0]
    return str(last) if last else START_DATE


def run(tickers=None, full=False):
    con = connect()
    sync_instruments(con)
    total = 0
    for ticker in tickers or INDICES:
        start = start_date_for(con, ticker, full)
        try:
            df = transform(extract(ticker, start), ticker)
        except Exception as e:
            print(f'{ticker:12} FAILED: {e}')
            continue
        n = load(con, df)
        total += n
        print(f'{ticker:12} +{n} rows (from {start})')
    con.close()
    print(f'Done: {total} rows loaded.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true', help='backfill from START_DATE')
    parser.add_argument('--tickers', nargs='+', help='subset of tickers to update')
    args = parser.parse_args()
    run(tickers=args.tickers, full=args.full)
