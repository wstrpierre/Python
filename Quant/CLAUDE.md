# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Local quant research project: data pipelines feeding a local DuckDB database.
Current pipelines: end-of-day levels of main global indices (yfinance) and
daily fixings of main rate series (FRED CSV endpoint, no API key).

Note: the enclosing git repository (`../`) is shared with a sibling `advent/` directory
(Advent of Code solutions), which is unrelated to this project.

## Commands

Uses the system Python (python.org framework install, 3.14) directly — no venv, per user preference. Setup:

```
pip3 install -e ".[dev]"
```

- Update index levels (incremental): `python3 -m quant.pipelines.eod_indices`
- Update rate fixings (incremental): `python3 -m quant.pipelines.eod_rates`
- Full backfill from START_DATE: add `--full` to either pipeline
- Subsets: `eod_indices --tickers ^GSPC ^N225` / `eod_rates --series DGS10 SOFR`
- Tests: `python3 -m pytest` (single test: `python3 -m pytest tests/test_eod_indices.py::test_name`)

## Architecture

- `quant/config.py` — universes (`INDICES`: yfinance ticker → name/region/currency;
  `RATES`: FRED series id → same), DB path, backfill start date. Add new instruments here.
  Euribor is absent because FRED no longer publishes its daily fixings.
- `quant/db.py` — DuckDB connection and schema (`connect()` creates tables if missing).
  Tables: `instruments` (universe metadata, holds both index tickers and FRED series ids),
  `eod_prices` (index OHLCV, PK `(ticker, date)`), `rates` (single daily fixing per
  series, PK `(series, date)` — rates have no OHLC/volume, hence the separate table).
  The DB file lives at `data/quant.duckdb` (gitignored — rebuild with `--full`).
- `quant/pipelines/` — one module per pipeline, each following an
  `extract → transform → load` flow with a `run()` entry point and `__main__` CLI.
- `quant/data.py` — read interface for research code. Loaders return wide frames
  (DatetimeIndex × instrument columns): `load_index_levels()`, `load_rates()`,
  `load_index_ohlcv(ticker)`, `load_instruments()`. All accept `start`/`end`,
  the wide ones accept `tidy=True`, and all accept `con=` (tests pass an
  in-memory DuckDB with the schema — see tests/test_data.py's fixture).

Pipeline conventions:
- Loads are idempotent upserts on `(ticker, date)`; re-running is always safe.
- Incremental runs re-fetch from the last stored date (not the day after) — this avoids
  asking the source for a future start date and refreshes provisional closes.
- Per-ticker failures are caught and reported; the run continues with remaining tickers.
- `transform()` returns a tidy frame with lowercase columns
  `[ticker, date, open, high, low, close, volume, source]` and drops rows with no close.
