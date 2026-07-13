"""Catalog of concrete VTIndexConfig instances -- adding a new classic VT
index is one new entry here; quant.vt.generic.GenericVTIndex covers it as
long as it uses classic vol-target mechanics. No new code required.
"""
from datetime import date

from quant.vt.config import (FeeConfig, FinancingConfig, RebalanceConfig, VolEstimatorConfig, VTIndexConfig,
                              WeightRuleConfig)

VT_INDICES = {
    'DEMO_SPX_VT10': VTIndexConfig(
        name='DEMO_SPX_VT10',
        underlying_ticker='^GSPC',
        inception_date=date(2010, 1, 4),
        vol=VolEstimatorConfig(kind='ewma', params={'halflife': 20}),
        weight_rule=WeightRuleConfig(target_vol=0.10, cap=1.5, floor=0.0),
        rebalance=RebalanceConfig(decision_lag=1),
        financing=FinancingConfig(rate_series='SOFR', spread=0.0020),
        fee=FeeConfig(annual_rate=0.005, basis='nav'),
    ),
    # MerQube Diversified Alternative Funds 3.50% ER Index (USD) -- Vol Target layer only,
    # built on the published MQFDDABB Base Index (see data/merqube/rulebooks/). Matches the
    # published MQFDDA35 to within a small, stable ~0.66% offset attributable to the AHF
    # per-constituent holding fee, which is intentionally not modeled (see the 2-layer
    # base-index/vol-target discussion -- AHF depends on Base Index composition we don't own).
    'MQFDDA35': VTIndexConfig(
        name='MQFDDA35',
        underlying_ticker='MQFDDABB',
        inception_date=date(2019, 10, 8),
        initial_level=1000.0,
        format='excess_return',
        vol=VolEstimatorConfig(kind='rolling', params={'window': 20, 'demean': False, 'lag': 3}),
        weight_rule=WeightRuleConfig(target_vol=0.035, cap=1.25, floor=0.0),
        rebalance=RebalanceConfig(frequency='band', decision_lag=0, band=0.10),
        fee=FeeConfig(annual_rate=0.01, day_count='ACT/360', basis='nav'),
        turnover_cost_rate=0.0,
    ),
}
