import duckdb

from quant.config import DATA_DIR, DB_PATH

SCHEMA = """
CREATE TABLE IF NOT EXISTS instruments (
    ticker      VARCHAR PRIMARY KEY,
    name        VARCHAR NOT NULL,
    region      VARCHAR,
    currency    VARCHAR
);

CREATE TABLE IF NOT EXISTS eod_prices (
    ticker      VARCHAR NOT NULL,
    date        DATE NOT NULL,
    open        DOUBLE,
    high        DOUBLE,
    low         DOUBLE,
    close       DOUBLE NOT NULL,
    volume      BIGINT,
    source      VARCHAR NOT NULL,
    loaded_at   TIMESTAMP NOT NULL DEFAULT current_timestamp,
    PRIMARY KEY (ticker, date)
);

CREATE TABLE IF NOT EXISTS rates (
    series      VARCHAR NOT NULL,
    date        DATE NOT NULL,
    value       DOUBLE NOT NULL,
    source      VARCHAR NOT NULL,
    loaded_at   TIMESTAMP NOT NULL DEFAULT current_timestamp,
    PRIMARY KEY (series, date)
);
"""


def connect(read_only=False):
    DATA_DIR.mkdir(exist_ok=True)
    con = duckdb.connect(DB_PATH, read_only=read_only)
    if not read_only:
        con.execute(SCHEMA)
    return con
