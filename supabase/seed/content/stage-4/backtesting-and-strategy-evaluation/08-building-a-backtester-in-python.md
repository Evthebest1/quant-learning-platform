---
title: "Building a Vectorized Backtester in Python"
order: 8
est_minutes: 40
---

## Theory

This lesson puts the whole module into code: a small vectorized backtester in pandas, about 40 lines, that is *correct*: no lookahead, costs charged on turnover, honest metrics, and built-in sanity checks. It isn't a production system, but its structure is the same one research teams use for daily strategies, and every design choice maps to a lesson you've already done. We build it step by step, then run it in Example 1.

### Step 1: Choose the data layout

Everything is a pandas **DataFrame** indexed by date, with one column per asset. Prices, returns, signals and weights all share this shape, so the same row always means the same date and the same column always means the same asset. This one convention removes a whole class of bugs: pandas aligns on index and columns automatically, so multiplying weights by returns can't pair the wrong asset with the wrong date.

For daily strategies, use a business-day index (`pd.bdate_range`) and closing prices. We work with **simple returns** $r_t = P_t/P_{t-1} - 1$, not log returns, because a portfolio's simple return is exactly the weighted sum of its assets' simple returns:

$$R^{\text{port}}_t = \sum_i w_{i,t-1}\, r_{i,t}$$

Log returns don't add across assets this way, so summing weighted log returns gives a slightly wrong portfolio return (the error grows with volatility).

### Step 2: Separate the strategy from the engine

The key design idea: the **strategy** is a function that takes prices and returns target weights; the **engine** takes prices and weights and does the accounting. They never mix. This lets you swap strategies without touching the accounting, and test the engine once.

The strategy's contract is strict: **the weight in row $t$ may only use information available at the close of day $t$.** Our example strategy is a simple multi-asset trend rule: for each asset, go long if its price is above its level 60 days ago and short if below, then scale so the absolute weights sum to 1 (**gross exposure** of 1, meaning the capital is split across positions with no leverage):

$$s_{i,t} = \text{sign}\left(\frac{P_{i,t}}{P_{i,t-60}} - 1\right), \qquad w_{i,t} = \frac{s_{i,t}}{\sum_j |s_{j,t}|}$$

With 3 assets that are all trending up, each gets weight $1/3$. If one is trending down, the weights are $1/3$, $1/3$ and $-1/3$.

![Flow from prices through the strategy to target weights, then the engine: shift, gross returns, turnover, costs, and metrics](/diagrams/stage-4/backtesting-and-strategy-evaluation/08-strategy-engine-flow.svg)

### Step 3: Shift once, in the engine

The weights decided at the close of day $t$ are held over day $t+1$. The engine applies this in exactly one place:

```python
held = weights.shift(1).fillna(0.0)
```

Putting the shift inside the engine, rather than in each strategy, means no strategy author can forget it. It encodes Lesson 1's timing rule and Lesson 2's defence against lookahead. The `fillna(0.0)` says: before the first decision, hold nothing.

### Step 4: Gross returns

Multiply the held weights by the asset returns, element by element, and sum across assets for each day:

```python
gross = (held * asset_rets).sum(axis=1)
```

An assumption hides here: by using the target weights every day, we assume the portfolio is **rebalanced to its targets daily**. In reality, weights drift between rebalances as prices move. For daily-rebalanced strategies this is exact; for slower rebalancing it's a close approximation, which is standard in research backtests.

### Step 5: Turnover and costs

From Lesson 3: turnover is the sum of absolute weight changes, and cost is turnover times a cost per unit. The first day's turnover is the full initial position (trading from flat):

```python
turnover = held.diff().fillna(held).abs().sum(axis=1)
net = gross - turnover * cost_bps / 1e4
```

The cost parameter is in basis points per unit traded. For a first pass, use half the typical spread plus fees; then rerun at double the cost (Lesson 7).

### Step 6: Metrics

From Lesson 4 and Sharpe Ratio and Performance Metrics: compound the net returns into an equity curve, and report CAGR, Sharpe and maximum drawdown, gross and net side by side, plus annual turnover. The gap between gross and net shows the cost drag at a glance: roughly annual turnover times cost per unit.

### Step 7: Build in sanity checks

A backtester should test itself. Two cheap, powerful checks:

- **Zero test**: zero weights must produce exactly zero P&L, including zero costs. This catches accounting bugs (for example, a cost charged when nothing trades).
- **Tamper test** (Lesson 2): multiply all prices after some date $T$ by 1.5 and recompute the weights. Every weight before $T$ must be identical. If any changes, the strategy reads the future.

Other checks worth adding in a larger system: a buy-and-hold weight of 1 in a single asset should reproduce that asset's compounded return; doubling all weights should exactly double gross returns and turnover; an event-driven replay of a few days should match (Lesson 1).

### Step 8: What this backtester deliberately leaves out

Knowing the limits is part of using it correctly:

- **No market impact or capacity** (Lesson 3): costs are linear in turnover. Add a square-root impact term if you run meaningful size.
- **No point-in-time universe** (Lesson 2): the columns are fixed. For real equities you'd mask weights to assets that were listed and liquid on each date, and include delisting returns.
- **No financing**: short positions typically pay a borrow fee, and cash earns (or leverage costs) interest.
- **Only one path**: combine it with walk-forward (Lesson 6), multiple-testing adjustments (Lesson 5) and robustness checks (Lesson 7). The engine computes P&L; it can't tell you whether to believe it.

## Examples

### Example 1: The complete backtester on synthetic data

Three synthetic assets, 10 years of daily returns with a small positive drift (0.02% a day) and 1% daily volatility, no real trends.

```python
import numpy as np
import pandas as pd

# ---- Step 1: synthetic prices for 3 assets on business days ----
rng = np.random.default_rng(42)
dates = pd.bdate_range("2015-01-01", periods=2520)
rets = pd.DataFrame(rng.normal(0.0002, 0.01, size=(2520, 3)),
                    index=dates, columns=["A", "B", "C"])
prices = 100 * (1 + rets).cumprod()

# ---- Step 2: signal -> target weights (information up to close of day t) ----
def trend_weights(prices, lookback=60):
    signal = np.sign(prices / prices.shift(lookback) - 1)   # +1 up-trend, -1 down
    return signal.div(signal.abs().sum(axis=1), axis=0).fillna(0.0)  # gross = 1

# ---- Step 3: the backtest engine ----
def backtest(prices, weights, cost_bps=5.0):
    asset_rets = prices.pct_change().fillna(0.0)
    held = weights.shift(1).fillna(0.0)            # trade at close t, earn t+1
    gross = (held * asset_rets).sum(axis=1)
    turnover = held.diff().fillna(held).abs().sum(axis=1)   # first day: from flat
    net = gross - turnover * cost_bps / 1e4
    return pd.DataFrame({"gross": gross, "net": net, "turnover": turnover})

# ---- Step 4: summary statistics ----
def summary(r, periods=252):
    equity = (1 + r).cumprod()
    years = len(r) / periods
    mdd = -(equity / equity.cummax() - 1).min()
    return pd.Series({
        "CAGR": equity.iloc[-1] ** (1 / years) - 1,
        "Sharpe": np.sqrt(periods) * r.mean() / r.std(),
        "maxDD": mdd,
    })

w = trend_weights(prices)
res = backtest(prices, w)
table = pd.DataFrame({"gross": summary(res["gross"]), "net": summary(res["net"])})
print(table.round(3))
print(f"average annual turnover: {res['turnover'].mean() * 252:.1f}")

# ---- Step 5: sanity checks ----
zero = backtest(prices, w * 0.0)
assert (zero["net"] == 0).all()                    # no position, no P&L

future = prices.copy()
future.iloc[1500:] *= 1.5                          # tamper with the future
w_future = trend_weights(future)
assert w_future.iloc[:1500].equals(w.iloc[:1500])  # past weights unaffected
print("sanity checks passed")
```

```
        gross    net
CAGR    0.003 -0.012
Sharpe  0.075 -0.089
maxDD   0.268  0.325
average annual turnover: 30.0
sanity checks passed
```

The result is exactly what it should be on data with no trends: gross performance near zero (Sharpe 0.075, pure noise), and net performance negative. The cost drag is about $30 \times 0.0005 = 0.015$ a year, matching the gap between gross CAGR (0.3%) and net CAGR (−1.2%). A backtester that reported a healthy Sharpe here would be a backtester with a bug. Both sanity checks pass.

A few details worth noticing. In `trend_weights`, the first 60 rows have no signal (NaN), and `fillna(0.0)` makes them flat. Dividing by the sum of absolute signals keeps gross exposure at 1 whatever the number of assets. In `summary`, `equity.cummax()` is the running peak used for drawdowns.

### Example 2: Checking the engine by hand

Two assets over three days, 10 bp per unit of turnover.

- Prices: X is 100, 102, 99; Y is 50, 50, 51.
- Target weights (decided at each close): day 0 is $(0.5, 0.5)$; day 1 is $(-0.5, 0.5)$; day 2 is $(0, 0)$.

Day 1: held weights are day 0's, $(0.5, 0.5)$. Returns: X is $102/100 - 1 = 0.02$, Y is 0. Gross $= 0.5 \times 0.02 + 0.5 \times 0 = 0.01$. Turnover from flat: $0.5 + 0.5 = 1$, costing $1 \times 0.001 = 0.001$. Net $= 0.009$.

Day 2: held $(-0.5, 0.5)$. Returns: X is $99/102 - 1 \approx -0.029412$, Y is $51/50 - 1 = 0.02$. Gross $\approx 0.014706 + 0.01 = 0.024706$. Turnover $= |-0.5 - 0.5| + |0.5 - 0.5| = 1$. Net $\approx 0.023706$.

Running `backtest` on these inputs with `cost_bps=10` prints exactly these values:

```
      gross       net  turnover
0  0.000000  0.000000       0.0
1  0.010000  0.009000       1.0
2  0.024706  0.023706       1.0
```

(The day-2 decision to go flat would be paid for on day 3's turnover, which is outside this short sample.) Hand-checking a tiny case like this is the fastest way to trust an engine.

### Example 3: The tamper test catches a real bug

A researcher "improves" the signal by comparing *tomorrow's* price with the price 60 days ago, via `prices.shift(-1)`, a one-character slip. With the same data as Example 1, the buggy strategy reports a net CAGR of 27.5%, a Sharpe of 2.72 and a maximum drawdown of only 6.1%, on data we know has no edge. Running the tamper test on it: the weights before day 1,500 change when prices after day 1,500 are altered (the weight on day 1,499 uses day 1,500's price), so the check fails. That's why the check lives in the backtester and runs every time, rather than relying on anyone noticing that a Sharpe of 2.7 is too good.

## Problems

**Problem 1.** Using the engine's logic, compute gross return, turnover and net return (5 bp per unit) on day 1 for a portfolio that held weights $(0.6, -0.4)$ the previous day and whose assets returned $+1\%$ and $+2\%$. Before that day the portfolio was flat.

**Problem 2.** Explain why the backtester uses simple returns rather than log returns to compute portfolio returns. Give a two-asset numerical example where summing weighted log returns differs from the true portfolio return.

**Problem 3.** Modify the weights so the strategy only rebalances on Fridays (and holds the Friday weights through the next week). Write the pandas line, and predict the effect on turnover and cost drag.

**Problem 4.** A colleague moves the `shift(1)` out of the engine and into each strategy function "for flexibility". What risk does this create, and which sanity check would still catch a forgotten shift? Which wouldn't?

**Problem 5.** List three features you'd add to turn this into a backtester you'd trust for a real long/short US equity strategy, and the lesson in this module each comes from.

## Solutions

**Solution 1.** Gross $= 0.6 \times 0.01 + (-0.4) \times 0.02 = 0.006 - 0.008 = -0.002$. Turnover from flat $= 0.6 + 0.4 = 1.0$. Cost $= 1.0 \times 0.0005 = 0.0005$. Net $= -0.002 - 0.0005 = -0.0025$, a 0.25% loss.

**Solution 2.** The value of a portfolio is the sum of its holdings, so its simple return is exactly $\sum_i w_i r_i$. Log returns are $\ln(1 + r)$, and the log of a weighted sum isn't the weighted sum of logs. Example: 50/50 in two assets returning +10% and −10%. True portfolio return: $0.5 \times 0.1 + 0.5 \times (-0.1) = 0$. Weighted log returns: $0.5\ln(1.1) + 0.5\ln(0.9) \approx 0.5 \times 0.09531 + 0.5 \times (-0.10536) \approx -0.005$, which would convert to a simple return of about $-0.5\%$: wrong by half a percent in one day.

**Solution 3.** Keep only Friday rows, then carry them forward:

```python
w_weekly = w[w.index.dayofweek == 4].reindex(w.index).ffill().fillna(0.0)
```

Then pass `w_weekly` to `backtest`; the engine's `shift(1)` makes each Friday decision earn from Monday. Weights can now only change once a week, so short-lived signal flips between Fridays no longer trigger trades: turnover and cost drag fall. On Example 1's data, annual turnover falls from 30.0 to 13.0, cutting the cost drag from about 1.5% to about 0.65% a year (the signal itself also reacts up to a week later).

**Solution 4.** Every strategy author must now remember the shift; one who forgets gets a lookahead backtest, and nothing in the engine prevents it. The tamper test would *not* catch a forgotten shift in the engine sense, because the weights themselves are still computed only from past data; the error is in pairing weights with same-day returns. What catches it is a timing check on the engine: for example, a strategy whose weight is +1 exactly when the same day's return is positive must *not* make money in a correct engine. Better: keep the shift in the engine, where it's written and tested once.

**Solution 5.** Any three, for example: (i) a point-in-time universe with delisted stocks and delisting returns, from Lesson 2; (ii) spread and square-root impact costs based on each stock's volume and volatility, plus borrow fees for shorts, from Lesson 3; (iii) a walk-forward loop that refits any parameters on past data only, from Lesson 6; (iv) a log of all variations tested and a deflated Sharpe, from Lesson 5; (v) automated robustness reports (parameter scans, yearly Sharpe, block bootstrap), from Lesson 7.
