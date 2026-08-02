from dataclasses import dataclass, fields
from abc import ABC, abstractmethod
from enum import Enum

import numpy as np
import numpy.typing as npt
import pandas as pd
from bottleneck import move_mean

'''
Project description:
    Make a generic unified framework for vol targets:
    Use cases:
        For quants  :   Implementation from Rulebook provided by structuration team or third party.
                        Reconcile calculations with structuration or external calculation agent.
                        Possible AI agent to translate rulebook into config and automate backtest.
                        
        For structu:    Backtest different variations
        
        For trading:    Pricing payoffs (call, put or more complex structures) on Vol Target
                        Risk breakdown
                        Anticipate rebalancing/weights
                        Run scenarios
    
    Requirements:
        If the index is simple, the definition/creation/config/code should be simple as well.
            => Smart default behaviour: Wherever possible, either constant default either dynamic default infered from
            the rest of the config.
            => Avoid handling config with if switches in the code and prefer composition design.
            E.g. if vol estimate is a simple std on returns the debugging should not lead to ewma vol implementation 
            even if it skips it.
        Implementation optimized enough to run MC for adhoc analysis.
        Configs should be serializable

Design:
    - Core Engine: very efficient, runs the calculation of the VT
    - Strategy Class: Orchestrate the engine, market data queries
    - Base VT Strategy class: abstract class with attributes and methods expected by any Vol Target
    - Strategies must have a State concept allowing to start the index at a different date.

Possible Extensions:
    The framework must be compatible with the below extensions
    - Base Strategy class (optional): abstract class with attributes and methods expected by any Strategy
    - Intraday Strategies: Input/output/state must be compatible with both date and date+time.
    
Ideas/Questions:
    - Create vol target generic seed object (Or should it be exploded in the state/config)?
    - Have state object for initial state in the config (Or should it be exploded in the config)?
        Pros:   Refactored/clean code, avoid logic duplication.
        Cons:   State will potentially hold timeseries to avoid duplicate calculations when passing over the state.
                I feel like the config should be frozen/immutable, while state could be mutable.
    - Should config and state be frozen or not?
    - Should state be mutable, modified in place through the engine? or immutable/frozen and output state returned?
    - If state modified in place, how to get the end state if not start state provided.
    - How to handle state within monte carlo run?
    - Should deterministic calculation (calendars/daycount/%fees) be separated from market data related calculations?
        This may speed up MC and avoid duplicate calculations. But it may also be marginal and add unnecessary 
        complexity
    - Should the config have sub config for engine?
        Pros:   Engine doesn't fetch data it just runs the calculation receiving data as an input.
                If we have a flat config and give it to the engine constructor it forces the user to provide an 
                underlying in order to instantiate the engine even though it won't be used.
        Cons:   It makes the config more complex to define, but with properties I can probably make something user 
                friendly.
    - Should the engine hold the config or resolve it in __init__ or have multiple args resolvable with the config?
        Pros hold the config:   Config would be a structured single arg of the engine
                                No redundant code assigning config attribute to engine attribute.
        Pros having args:       Engine easy to instantiate independently from the config.
        => Probably best option is to have a frozen engine specific config that is help as is in the engine
    - If the engine is tied to the, config shouldn't the engine and the config be the same?
        Engine could be a frozen dataclass with a __call__ method, basically a parametrizable function.
    - How to make the config system hierarchical, composite, serializable and easy to setup?
        Best way would maybe to have a dict interface with an API.
        In this case maybe we can even drop the config objects?
    - Generic composite framework imposes a workflow but the function in the workflow will be flexible.
        Everything that fits the workflow should be generic, if a function is new it will be implemented.
        However if the workflow is different, we will do a custom class.
    - Should the initial level or any data of the state/input/config be in the engine output?
        Probably not, we can have a layer aggregating state/input/config and output to make detailed report if needed.
    - How to reconcile detailed output with Monte Carlo run.
    - For Monte Carlo, logic needs to be vectorizable meaning logic can be applied to input as 1 vector per date instead
        of 1 scalar per date.
    - Monte Carlo runs can use around 100K paths, if we simulate over 10Y at 250 day per year, we will have a 250M 
        output size. Conclusion, MC runs will be split in chunks, it will increase speed if we can parallelize and 
        optimize memory.
    - How to handle rate/funding component in Monte Carlo? It will be deterministic most of the time.
        Unless we want to make analysis with stochastic rates.
    - Should VT Generic using rates be a different class as it would use different input data?
        Pros: Keep case without rate simple and without unused placeholder
        Cons: Complexifies the framework
ToDo:
    - Handle calendars
    - Validate data
    - Validate config (especially Cash component vs perf type)
    - Handle different calendar for rates and spots
    - Optimize data alignement
    - Implement Cash vs Funding dynamics
'''


@dataclass(slots=True)
class TimeSeries:
    dates: npt.NDArray[np.datetime64]
    values: npt.NDArray[np.float64]

    def __bool__(self) -> bool:
        return len(self.dates) > 0

    @property
    def series(self) -> pd.Series:
        return pd.Series(data=self.values, index=self.dates)

    def __str__(self) -> str:
        return str(self.series)


@dataclass(frozen=True)
class VolTargetData:
    spots: TimeSeries
    schedule: npt.NDArray[np.datetime64] | None = None


@dataclass(frozen=True)
class VTGenericData(VolTargetData):
    rates: TimeSeries | None = None


@dataclass(frozen=True)
class Results:
    levels: TimeSeries


@dataclass(frozen=True)
class VolTargetResults(Results):
    weights: TimeSeries
    vols: TimeSeries


@dataclass(frozen=True)
class VTGenericResults(VolTargetResults):
    target_weights: TimeSeries

    @property
    def dataframe(self):
        cols = [fld.name for fld in fields(self)]
        return pd.DataFrame({col: getattr(self, col).series for col in cols})

    def __str__(self):
        return str(self.dataframe)


@dataclass(frozen=True)
class VolEstimator(ABC):
    @abstractmethod
    def __call__(self, ts: TimeSeries) -> TimeSeries:
        ''''''


@dataclass(frozen=True)
class VolEstimatorStd(VolEstimator):
    basis: int = 252
    window: int = 20
    ddof: int = 0
    mean_adj: bool = False
    use_log_rets: bool = True
    seed: float = 0.0

    def __call__(self, ts: TimeSeries) -> TimeSeries:
        rets = ts.values[1:] / ts.values[:-1]
        rets = np.log(rets) if self.use_log_rets else rets - 1.
        seed_ret = self.seed / (self.basis ** 0.5)
        seed_rets = np.full(self.window - 1, seed_ret, np.float64)
        rets = np.concatenate((seed_rets, rets))
        var = move_mean(rets ** 2, self.window)
        if self.mean_adj:
            var -= move_mean(rets, self.window) ** 2
        vols = (var[self.window - 1:] * self.basis) ** 0.5
        return TimeSeries(ts.dates[1:], vols)


@dataclass(frozen=True)
class Engine(ABC):
    initial_level: float = 100

    def __call__(self, data) -> VTGenericResults:
        ''''''


@dataclass(frozen=True)
class VolTargetEngine(Engine, ABC):
    target_vol: float = 0.05


class PerfType(Enum):
    PRICE = 'Price'
    EXCESS = 'Excess'
    TOTAL = 'Total'


@dataclass(frozen=True)
class Cash:
    initial_level: float = 1000.0
    spread: float = 0.0
    basis: int = 360

    def __call__(self, rates: TimeSeries) -> TimeSeries:
        yfs = np.diff(rates.dates) / np.timedelta64(self.basis, 'D')
        perfs = (np.concatenate([0], rates.values[:-1] + self.spread)) * yfs
        levels = self.initial_level * np.cumprod(perfs)
        return TimeSeries(dates=rates.dates, values=levels)


@dataclass(frozen=True)
class VTGenericEngine(VolTargetEngine):
    lag: int = 0
    min_weight: float = 0.0
    max_weight: float = 1.0
    fee: float = 0.0
    fee_basis: int = 360
    vol_estimator: VolEstimator = VolEstimatorStd()
    cash: Cash = Cash()
    funding: Cash | None = None

    perf_type: PerfType = PerfType.PRICE

    def __call__(self, data: VTGenericData) -> VTGenericResults:
        dates = data.spots.dates
        spots = data.spots.values
        rets = spots[1:] / spots[:-1] - 1
        vols = self.vol_estimator(data.spots)

        target_weights = self.target_vol / vols.values
        weights = np.clip(target_weights, self.min_weight, self.max_weight)
        weights = np.concatenate((np.full(self.lag + 1, 1., np.float64), weights[:-(self.lag + 1)]))

        perfs = weights * rets

        if self.perf_type != PerfType.PRICE and data.rates:
            cash_index = self.cash(data.rates)
            cash_rets = cash_index.values[1:] / cash_index.values[:-1] - 1
            if PerfType.PRICE == PerfType.EXCESS:
                perfs += (1 - weights) * cash_rets
            elif PerfType.PRICE == PerfType.TOTAL:
                perfs -= weights * cash_rets
            else:
                raise ValueError('Unknown perf type')

        day_count = np.diff(dates) / np.timedelta64(self.fee_basis, 'D')
        perfs -= day_count * self.fee

        perfs = np.concatenate(([0], perfs))
        levels = self.initial_level * np.cumprod(1 + perfs)

        out = levels, weights, vols.values, target_weights

        return VTGenericResults(*(TimeSeries(dates[-len(arr):], arr) for arr in out))


def main():
    from datetime import datetime
    import csv

    def get_levels(index: str):
        root = __file__.split('/quant/')[0]
        levels_dir = f'{root}/data/merqube/levels'
        levels_path = f'{levels_dir}/{index}_index_levels.csv'
        raw_levels = csv.reader(open(levels_path))
        rows = sorted([*raw_levels][1:])
        raw_dates, raw_spots = zip(*((datetime.strptime(sdt, '%Y-%m-%d').date(), float(slvl)) for sdt, slvl in rows))
        dates, spots = np.array(raw_dates, np.datetime64), np.array(raw_spots, np.float64)
        return TimeSeries(np.array(raw_dates, np.datetime64), spots)

    base_index = 'CSEANEFB'
    vt_index = 'CSEANEFE'

    data = VTGenericData(get_levels(base_index))

    vt = VTGenericEngine(
        initial_level=1000.0,
        target_vol=0.18,
        max_weight=1.5,
        fee=0.02,
        lag=2,
        vol_estimator=VolEstimatorStd(seed=0.18)
    )

    out = vt(data)

    ref = get_levels(vt_index)

    print(out.dataframe[:])
    print(ref.series[:])

    print(__name__)
    pass


if __name__ == '__main__':
    main()
