"""Fetch daily fixings for the main rate series from FRED and load into DuckDB.

Same conventions as eod_indices: incremental by default (re-fetches from the
last stored date), idempotent upserts on (series, date), per-series failures
don't stop the run. FRED's CSV endpoint needs no API key.

Usage:
    python -m quant.pipelines.eod_rates              # incremental update
    python -m quant.pipelines.eod_rates --full       # backfill from START_DATE
    python -m quant.pipelines.eod_rates --series DGS10 SOFR
"""
import argparse

import pandas

from quant.config import RATES, START_DATE
from quant.db import connect

SOURCE = 'fred'
FRED_URL = 'https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}&cosd={start}'


def extract(series, start):
    return pandas.read_csv(FRED_URL.format(series=series, start=start), na_values='.')


def transform(df, series):
    if df.empty:
        return df
    df = df.rename(columns={'observation_date': 'date', series: 'value'})
    df['date'] = pandas.to_datetime(df['date']).dt.date
    df['series'] = series
    df['source'] = SOURCE
    return df[['series', 'date', 'value', 'source']].dropna(subset=['value'])


def load(con, df):
    if df.empty:
        return 0
    con.register('batch', df)
    con.execute("""
        INSERT INTO rates (series, date, value, source)
        SELECT series, date, value, source FROM batch
        ON CONFLICT (series, date) DO UPDATE SET
            value = excluded.value, source = excluded.source, loaded_at = now()
    """)
    con.unregister('batch')
    return len(df)


def sync_instruments(con):
    rows = [(s, *meta) for s, meta in RATES.items()]
    con.executemany(
        'INSERT OR REPLACE INTO instruments (ticker, name, region, currency) VALUES (?, ?, ?, ?)',
        rows)


def start_date_for(con, series, full):
    if full:
        return START_DATE
    last = con.execute('SELECT max(date) FROM rates WHERE series = ?', [series]).fetchone()[0]
    return str(last) if last else START_DATE


def run(series_ids=None, full=False):
    con = connect()
    sync_instruments(con)
    total = 0
    for series in series_ids or RATES:
        start = start_date_for(con, series, full)
        try:
            df = transform(extract(series, start), series)
        except Exception as e:
            print(f'{series:24} FAILED: {e}')
            continue
        n = load(con, df)
        total += n
        print(f'{series:24} +{n} rows (from {start})')
    con.close()
    print(f'Done: {total} rows loaded.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true', help='backfill from START_DATE')
    parser.add_argument('--series', nargs='+', help='subset of FRED series to update')
    args = parser.parse_args()
    run(series_ids=args.series, full=args.full)
