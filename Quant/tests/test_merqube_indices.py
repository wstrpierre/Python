import pandas

from quant.pipelines.merqube_indices import transform


def make_raw():
    return pandas.DataFrame({
        'date': ['2024-01-03', '2024-01-02', '2024-01-01'],
        'MQFDDA35 - price return': ['1590.6302102055477', '1292.900978452576    7', '1589.4881143179100'],
    })


def test_transform_tidies_sorts_and_drops_unparseable_close():
    df = transform(make_raw(), 'MQFDDA35')
    assert list(df.columns) == ['ticker', 'date', 'open', 'high', 'low', 'close', 'volume', 'source']
    assert len(df) == 2  # malformed "1292.900978452576    7" row dropped
    assert list(df['date'].astype(str)) == ['2024-01-01', '2024-01-03']  # sorted ascending
    assert df['ticker'].unique().tolist() == ['MQFDDA35']
    assert df['source'].unique().tolist() == ['merqube']
    assert df.iloc[0]['close'] == 1589.4881143179100
    assert df[['open', 'high', 'low', 'volume']].isna().all().all()


def test_transform_empty_frame():
    assert transform(pandas.DataFrame(), 'MQFDDA35').empty
