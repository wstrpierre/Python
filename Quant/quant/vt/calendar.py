"""Day-count fraction helper -- plain datetime.date arithmetic, wrapped in np.

No calendar library dependency: day counts use actual calendar days between
consecutive *observed* dates (whatever dates the underlying/rate series
actually have), so weekend/holiday gaps are correctly stretched.
"""
import numpy as np

DAY_COUNT_DENOMINATORS = {'ACT/360': 360.0, 'ACT/365': 365.0}


def day_count_fractions(dates: np.ndarray, convention: str) -> np.ndarray:
    """Fraction of a year between each consecutive pair of dates.

    `dates` holds datetime.date objects. Returns an array one shorter than
    `dates`: element i is the day-count fraction between dates[i] and dates[i+1].
    """
    if convention not in DAY_COUNT_DENOMINATORS:
        raise ValueError(f'convention must be one of {sorted(DAY_COUNT_DENOMINATORS)}')
    denominator = DAY_COUNT_DENOMINATORS[convention]
    days = np.array([(dates[i + 1] - dates[i]).days for i in range(len(dates) - 1)], dtype=float)
    return days / denominator
