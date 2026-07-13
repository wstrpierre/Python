"""Validate a GenericVTIndex result against a reference series (e.g. a
provider's published backtest).

`rebase` restarts compounding at a chosen date with a fresh anchor level,
reusing the already-computed `daily_factor` path (vol/weight state is
unaffected -- it still reflects the full history feeding `run()`). This is
useful when an earlier segment carries a known, deliberately unmodeled
discrepancy (e.g. a fee tied to base-index composition this framework
doesn't own) but the mechanics are exact once that discrepancy stops
accruing: rebasing onto the provider's own published level at that date
isolates a window where a match should be exact.
"""
import numpy as np


def rebase(result, from_date, anchor_level=None):
    """Recompute index_level from `result.daily_factor`, restarting at `from_date`.

    Returns (dates, index_level) sliced from `from_date` onward. `anchor_level`
    defaults to the result's own level at `from_date`; pass a reference value
    (e.g. the provider's published level on that date) to rebase onto ground
    truth instead of carrying forward this calculation's own starting point.
    """
    dates = np.asarray(result.dates)
    idx = int(np.argmax(dates >= from_date))
    if dates[idx] != from_date:
        raise ValueError(f'{from_date} not found in result.dates (first available on/after: {dates[idx]})')
    level0 = result.index_level[idx] if anchor_level is None else anchor_level
    factor_filled = np.nan_to_num(result.daily_factor[idx + 1:], nan=1.0)
    levels = np.concatenate(([level0], level0 * np.cumprod(factor_filled)))
    return dates[idx:], levels
