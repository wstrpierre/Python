import pandas

from quant.pipelines.eod_rates import transform


def test_transform_tidies_and_drops_missing_values():
    raw = pandas.DataFrame({
        'observation_date': ['2024-01-02', '2024-01-03', '2024-01-04'],
        'DGS10': [4.05, None, 4.10],  # FRED holidays arrive as NaN
    })
    df = transform(raw, 'DGS10')
    assert list(df.columns) == ['series', 'date', 'value', 'source']
    assert len(df) == 2
    assert df['series'].unique().tolist() == ['DGS10']
    assert str(df.iloc[0]['date']) == '2024-01-02'
    assert df.iloc[1]['value'] == 4.10


def test_transform_empty_frame():
    assert transform(pandas.DataFrame(), 'DGS10').empty
