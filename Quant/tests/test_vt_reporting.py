from datetime import date

import numpy as np

from quant.vt.base import VTIndexResultBase
from quant.vt.generic import VTIndexResult
from quant.vt.reporting import to_frame


def test_to_frame_basic_shape():
    dates = [date(2024, 1, 1), date(2024, 1, 2)]
    result = VTIndexResultBase(dates=dates, index_level=np.array([100.0, 101.0]))
    frame = to_frame(result)
    assert list(frame.columns) == ['index_level']
    assert frame.index.name == 'date'
    assert frame.loc['2024-01-02', 'index_level'] == 101.0


def test_to_frame_full_generic_result():
    dates = [date(2024, 1, 1), date(2024, 1, 2)]
    nan_pair = np.full(2, np.nan)
    result = VTIndexResult(
        dates=dates, index_level=np.array([100.0, 101.0]), underlying_level=np.array([100.0, 102.0]),
        underlying_return=nan_pair, realized_vol=nan_pair, raw_weight=nan_pair, target_weight=nan_pair,
        scheduled_weight=nan_pair, applied_weight=nan_pair, cash_rate=np.array([5.0, 5.0]),
        funding_rate=np.array([5.0, 5.0]), financing_accrual=nan_pair, fee_accrual=nan_pair,
        turnover_cost=nan_pair, daily_factor=nan_pair,
    )
    frame = to_frame(result)
    assert 'realized_vol' in frame.columns
    assert len(frame) == 2
