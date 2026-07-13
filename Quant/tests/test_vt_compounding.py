import numpy as np

from quant.vt.compounding import ClassicCompounding, build_compounding_rule


def test_classic_compounding_matches_manual_formula():
    returns = np.array([0.01, -0.02])
    weight = np.array([1.2, 0.8])
    financing = np.array([0.0005, 0.0005])
    fee = np.array([0.0001, 0.0001])
    factor = ClassicCompounding()(returns, weight, financing, fee)
    expected = 1.0 + weight * returns + (1.0 - weight) * financing - fee
    np.testing.assert_allclose(factor, expected)


def test_build_compounding_rule():
    assert isinstance(build_compounding_rule(), ClassicCompounding)
