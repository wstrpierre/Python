import pandas

from quant.pipelines.eod_indices import transform


def make_raw():
    idx = pandas.DatetimeIndex(['2024-01-02', '2024-01-03'], name='Date').tz_localize('America/New_York')
    return pandas.DataFrame({
        'Open': [4700.0, 4710.0],
        'High': [4750.0, 4760.0],
        'Low': [4690.0, 4700.0],
        'Close': [4740.0, None],
        'Volume': [1000, 2000],
    }, index=idx)


def test_transform_tidies_and_drops_missing_close():
    df = transform(make_raw(), '^GSPC')
    assert list(df.columns) == ['ticker', 'date', 'open', 'high', 'low', 'close', 'volume', 'source']
    assert len(df) == 1  # row with missing close dropped
    row = df.iloc[0]
    assert row['ticker'] == '^GSPC'
    assert str(row['date']) == '2024-01-02'
    assert row['close'] == 4740.0


def test_transform_empty_frame():
    assert transform(pandas.DataFrame(), '^GSPC').empty
