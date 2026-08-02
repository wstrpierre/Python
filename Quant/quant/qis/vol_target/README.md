# Generic Vol Target Framework

A single, unified framework for implementing and running volatility-target indices.

The goal is one generic engine that covers the whole family of "classic" vol target
indices through configuration and composition, rather than a bespoke class per index.
An index that is simple to describe should be simple to configure and simple to debug.

Implementation: [`generic.py`](generic.py).

---

## 1. Use cases

**Quants**
- Implement an index from a rulebook provided by the structuring team or a third party.
- Reconcile calculations against structuring or an external calculation agent.
- Longer term: an AI agent translates a rulebook into a config and automates the backtest.

**Structuring**
- Backtest variations of an index definition.

**Trading**
- Price payoffs on a vol target underlying (calls, puts, more complex structures).
- Produce a risk breakdown.
- Anticipate rebalancings and weights.
- Run scenarios.

---

## 2. Requirements

**Simplicity scales with the index.**
If the index is simple, its definition, creation, config and code should all be simple.
Two rules follow:

- *Smart defaults.* Wherever possible a parameter has either a constant default or a
  dynamic default inferred from the rest of the config.
- *Composition over switches.* Configuration must not be handled with `if` branches in
  the calculation code. If the vol estimate is a plain standard deviation of returns,
  debugging it must not step through an EWMA implementation, even one that is skipped.

**Performance.** Fast enough to run Monte Carlo for ad-hoc analysis.

**Serializable configs.**

---

## 3. Design

| Layer | Responsibility |
|---|---|
| **Core engine** | Runs the vol target calculation. Very efficient. Receives data, returns results. |
| **Strategy class** | Orchestrates the engine and the market data queries. |
| **Base VT strategy** | Abstract class holding the attributes and methods any vol target must expose. |

Strategies must have a **state** concept, so an index can be started from a date other
than its inception.

---

## 4. Current implementation

### Object model

```
TimeSeries(dates, values)                       # the single data primitive

VolTargetData(spots, schedule)                  # engine input
└── VTGenericData(+ rates)

Results(levels)                                 # engine output
└── VolTargetResults(+ weights, vols)
    └── VTGenericResults(+ target_weights)      # .dataframe joins them on date

VolEstimator                                    # abstract, callable
└── VolEstimatorStd(basis, window, ddof, mean_adj, use_log_rets, seed)

Engine(initial_level)                           # abstract, callable
└── VolTargetEngine(+ target_vol)
    └── VTGenericEngine(+ lag, min_weight, max_weight, fee, fee_basis,
                          vol_estimator, cash, funding, perf_type)

Cash(initial_level, spread, basis)              # rate accrual leg
PerfType = PRICE | EXCESS | TOTAL
```

Engines and estimators are frozen dataclasses with a `__call__` — parametrisable
functions. Composition happens by passing one into another (`vol_estimator=`, `cash=`),
which is what keeps the calculation path free of configuration branches.

### Calculation flow

`VTGenericEngine.__call__(data)`:

1. Spot returns from `data.spots`.
2. Volatility estimate, delegated to `vol_estimator`.
3. Target weight `= target_vol / vol`.
4. Clip to `[min_weight, max_weight]`.
5. Shift by `lag + 1` days to get the applied weight.
6. Performance `= applied_weight × spot_return`.
7. Cash / funding leg, according to `perf_type`.
8. Fee accrual on an ACT/`fee_basis` day count.
9. Compound from `initial_level`.

Day counts use `np.diff(dates) / np.timedelta64(basis, 'D')`, which is independent of
the `datetime64` unit of the input dates.

> **Status.** The price-return path works. The `Cash` leg and the `perf_type` dispatch
> are written but not yet functional, and the warm-up weight and financing behaviour are
> still open. See the defect list from the last code review before extending.

---

## 5. Planned extensions

The framework must stay compatible with:

- **Base strategy class** (optional) — an abstract class for the attributes and methods
  expected of any strategy, not just vol targets.
- **Intraday strategies** — input, output and state must work with both dates and
  date+times.

---

## 6. Open design questions

### Config and state

- Should there be a vol target generic **seed object**, or should it be exploded into
  the state and the config?
- Should the **initial state live in the config** as a state object, or be exploded into
  config fields?
  - *For:* cleaner code, no duplicated logic.
  - *Against:* state may carry timeseries to avoid recomputation when passed forward, and
    config feels like it should be frozen while state may need to be mutable.
- Should config and state be **frozen**?
- Should state be **mutated in place** by the engine, or immutable with a new state
  returned?
  - If mutated in place, how do you obtain the end state when no start state was supplied?
- How is state handled **within a Monte Carlo run**?

### Engine and config

- Should the config carry a **sub-config for the engine**?
  - *For:* the engine should not fetch data, only receive it. With a flat config, the
    engine's constructor would force the user to supply an underlying it never uses.
  - *Against:* a more complex config to define — though properties could keep it friendly.
- Should the engine **hold the config**, resolve it in `__init__`, or take multiple
  arguments that the config can resolve?
  - *Holding it:* one structured argument, no redundant attribute copying.
  - *Arguments:* the engine is easy to instantiate independently of the config.
  - *Current view:* a frozen, engine-specific config held as-is by the engine.
- If the engine is tied to its config, should the **engine and the config be the same
  object**? An engine is already a frozen dataclass with a `__call__` — a parametrisable
  function.
- How can the config system be **hierarchical, composite, serializable and easy to set
  up** at once? A dict interface with an API might do it — possibly removing the need for
  config objects entirely.

### Scope and structure

- A generic composite framework imposes a workflow, but the functions within it stay
  flexible. Anything that **fits** the workflow should be generic; a new function is
  simply implemented. Anything with a **different** workflow becomes a custom class.
- Should the **initial level**, or any state / input / config data, appear in the engine
  output? Probably not — a separate layer can aggregate config, state, input and output
  into a detailed report.
- Should deterministic calculations (**calendars, day counts, percentage fees**) be
  separated from market-data-dependent ones? It would avoid duplicate work and speed up
  Monte Carlo, but the gain may be marginal against the added complexity.
- Should a **VT generic that uses rates** be a separate class, since it takes different
  input data?
  - *For:* keeps the rate-free case simple, with no unused placeholder.
  - *Against:* complicates the framework.

### Monte Carlo

- Logic must be **vectorizable**: applied to one vector per date rather than one scalar
  per date.
- Runs use around **100k paths**. Over 10 years at 250 days a year that is a 250M-element
  output, so runs must be **chunked**, with parallelisation and memory optimisation where
  possible.
- How is the **rate / funding component** handled? Deterministic most of the time, unless
  the analysis calls for stochastic rates.
- How is **detailed output** reconciled with a Monte Carlo run?

---

## 7. To do

- [ ] Handle calendars
- [ ] Validate data
- [ ] Validate config — especially the cash component against the performance type
- [ ] Handle different calendars for rates and spots
- [ ] Optimise data alignment
- [ ] Implement cash vs funding dynamics
