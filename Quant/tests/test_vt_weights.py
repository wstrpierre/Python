import numpy as np
import pytest

from quant.vt.config import WeightRuleConfig
from quant.vt.weights import InverseVolWeightRule, build_weight_rule


def test_inverse_vol_raw_and_capped():
    rule = InverseVolWeightRule(target_vol=0.10, cap=1.5, floor=0.0)
    vol = np.array([0.05, 0.10, 0.20])
    np.testing.assert_allclose(rule.raw(vol), [2.0, 1.0, 0.5])
    np.testing.assert_allclose(rule(vol), [1.5, 1.0, 0.5])  # 2.0 capped to 1.5


def test_inverse_vol_floor():
    rule = InverseVolWeightRule(target_vol=0.10, cap=1.5, floor=0.2)
    np.testing.assert_allclose(rule(np.array([1.0])), [0.2])  # raw = 0.10, floored to 0.2


def test_inverse_vol_zero_vol_clips_to_cap():
    rule = InverseVolWeightRule(target_vol=0.10, cap=1.5, floor=0.0)
    vol = np.array([0.0])
    assert np.isinf(rule.raw(vol)[0])
    assert rule(vol)[0] == 1.5


def test_inverse_vol_nan_vol_propagates_nan():
    rule = InverseVolWeightRule(target_vol=0.10, cap=1.5, floor=0.0)
    vol = np.array([np.nan])
    assert np.isnan(rule.raw(vol)[0])
    assert np.isnan(rule(vol)[0])


def test_build_weight_rule():
    rule = build_weight_rule(WeightRuleConfig(target_vol=0.12, cap=2.0, floor=0.1))
    assert isinstance(rule, InverseVolWeightRule)
    assert rule.target_vol == 0.12


def test_build_weight_rule_unknown_kind_raises():
    with pytest.raises(ValueError, match='unknown weight rule kind'):
        build_weight_rule(WeightRuleConfig(kind='nope'))
