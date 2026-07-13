"""Config for the classic/parametrized VT index (see quant.vt.generic.GenericVTIndex).

Plain, flat dataclasses grouped by concern (vol, weight rule, rebalance,
financing, fee). Defining a new classic index is one new VTIndexConfig
instance in quant.vt.definitions -- no new code.
"""
from dataclasses import dataclass, field

from quant.vt.base import VTIndexConfigBase


@dataclass(frozen=True)
class VolEstimatorConfig:
    kind: str                                    # 'rolling' | 'ewma' | 'blend'
    params: dict = field(default_factory=dict)
    components: tuple = ()                        # tuple[VolEstimatorConfig, ...], blend only
    combine: str = 'max'                          # blend only: 'max' | 'min' | 'mean' | 'weighted'
    weights: tuple = ()                           # blend + combine='weighted' only
    return_type: str = 'log'                      # 'log' | 'simple' -- vol estimator input only
    annualization_factor: float = 252.0


@dataclass(frozen=True)
class WeightRuleConfig:
    kind: str = 'inverse_vol'
    target_vol: float = 0.10
    cap: float = 1.5
    floor: float = 0.0


@dataclass(frozen=True)
class RebalanceConfig:
    frequency: str = 'daily'       # 'daily' | 'every_n_bdays' | 'band'
    n: int = 1                     # used when frequency == 'every_n_bdays'
    decision_lag: int = 1          # business days: decision at T applied at T+lag
    band: float = None             # used when frequency == 'band': min drift before re-weighting


@dataclass(frozen=True)
class FinancingConfig:
    rate_series: str = 'SOFR'      # key into quant.data.load_rates
    spread: float = 0.0            # decimal, e.g. 0.0010 = 10bps
    day_count: str = 'ACT/360'


@dataclass(frozen=True)
class FeeConfig:
    annual_rate: float = 0.0       # decimal, e.g. 0.005 = 50bps p.a.
    day_count: str = 'ACT/365'
    basis: str = 'nav'             # 'nav' | 'exposure'


@dataclass(frozen=True)
class VTIndexConfig(VTIndexConfigBase):
    underlying_field: str = 'close'
    format: str = 'total_return'   # 'total_return' | 'excess_return' -- excess_return has no cash/funding leg
    vol: VolEstimatorConfig = None
    weight_rule: WeightRuleConfig = field(default_factory=WeightRuleConfig)
    rebalance: RebalanceConfig = field(default_factory=RebalanceConfig)
    financing: FinancingConfig = field(default_factory=FinancingConfig)   # the cash leg (applied_weight <= 1)
    funding: FinancingConfig = None    # the levered leg (applied_weight > 1); None -> reuse `financing`
    fee: FeeConfig = field(default_factory=FeeConfig)
    turnover_cost_rate: float = 0.0    # single blended rate on |applied_weight change|; see quant.vt.turnover
