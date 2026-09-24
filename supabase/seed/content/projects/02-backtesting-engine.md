---
title: "Backtesting Engine"
slug: "backtesting-engine"
order: 2
description: "Build a bias-aware backtester from scratch, with transaction costs, performance metrics and walk-forward parameter selection."
tools_tags: ["numpy", "pandas", "matplotlib", "backtesting", "lookahead-bias", "walk-forward"]
milestones:
  - "Generate a synthetic multi-asset price panel with known properties"
  - "Write the core engine: signals to lagged weights to portfolio returns"
  - "Prove the engine is lookahead-free with a deliberate peeking test"
  - "Add proportional transaction costs driven by turnover"
  - "Compute a performance report (CAGR, volatility, Sharpe, max drawdown, turnover)"
  - "Implement and backtest a moving-average trend strategy"
  - "Add walk-forward parameter selection with strictly out-of-sample test windows"
  - "Compare in-sample vs walk-forward results and write up the gap"
---

## Goal

Write your own vectorised backtesting engine: a function that takes a price panel and a signal, and returns an honest daily P&L. "Honest" is the whole point. Most backtests that look spectacular are wrong because they use information that was not available at the time of the trade, ignore costs, or tune parameters on the same data they report results on. Your engine will be designed so those mistakes are hard to make, and you will prove it with tests.

You will then run a simple trend-following strategy through it and compare an in-sample, optimised result against a walk-forward result where every parameter choice is made only with past data.

Background lessons, all in the Backtesting and Strategy Evaluation module (Stage 4): "What a Backtest Is (and Isn't)", "Lookahead and Survivorship Bias", "Modelling Transaction Costs and Fills", "Evaluating a Strategy: The Metrics That Matter", "Overfitting and Multiple Testing", "Walk-Forward Testing and Cross-Validation for Time Series", and especially "Building a Vectorized Backtester in Python". Also "Sharpe Ratio and Performance Metrics" in Portfolio Theory and Risk (Stage 3).

## Requirements

Notation follows the backtester lesson: simple returns $r_{i,t} = P_{i,t}/P_{i,t-1} - 1$, weights $w_{i,t}$ decided at the close of day $t$, and portfolio return $R^{\text{port}}_t = \sum_i w_{i,t-1}\, r_{i,t}$.

1. `make_prices(n_days, n_assets, seed)` returns a pandas DataFrame of positive prices with a business-day index. It must be reproducible: the same seed gives identical output.
2. `run_backtest(prices, weights, cost_bps)` returns a DataFrame with gross return, cost, net return and equity curve. Weights on day $t$ are applied to returns on day $t+1$ inside the engine, so a caller cannot accidentally skip the lag.
3. **Arithmetic checks.**
   - A single asset rising exactly 0.1% per day, held at weight 1 for 252 days with zero costs, ends with a total return of about 28.64% ($1.001^{252} - 1$).
   - All-zero weights produce an equity curve that stays flat at 1.0.
4. **Lookahead test.** On pure noise (e.g. 2,520 days of normal returns with daily volatility 1%), a "cheating" signal $\text{sign}(r_t)$ applied to the same day's return has an annualised Sharpe of roughly 21. Theory: for normal returns this is $\sqrt{2/\pi}\,/\sqrt{1 - 2/\pi} \times \sqrt{252} \approx 21.0$. The same signal run through your engine (which lags it by one day) must show a Sharpe close to 0 (between -1 and 1). Write this as an assertion.
5. **Costs.** Cost on day $t$ equals $c \sum_i |w_{i,t} - w_{i,t-1}|$, where $c$ is `cost_bps` divided by 10,000. Check: moving from all-cash to weight 1 in one asset at 10 bps costs exactly 0.001 of equity on that day.
6. `performance(net_returns)` reports CAGR, annualised volatility, annualised Sharpe (mean over standard deviation of daily returns, times $\sqrt{252}$, risk-free rate assumed zero), maximum drawdown, and average daily turnover. Check: a series that goes 100, 120, 90, 130 has a maximum drawdown of 25%.
7. A moving-average crossover strategy (long when the fast average is above the slow average, flat otherwise) is expressed purely as a weights DataFrame and run through the same engine, with no strategy-specific code inside `run_backtest`.
8. **Walk-forward.** For each test window (e.g. 1 year), pick the best (fast, slow) pair on the preceding training window (e.g. 3 years) only, then trade that pair on the test window. Assert that no training window overlaps its test window.
9. The final report shows, side by side: best in-sample Sharpe over the full grid, and the stitched walk-forward out-of-sample Sharpe. On data with no real trend, the walk-forward number should be much closer to zero.

## Suggested approach

1. **Data.** Simulate daily log returns for, say, 5 assets over 10 years. Give one or two of them a regime with genuine momentum (e.g. a slowly varying drift) so the trend strategy has something to find, and keep the rest as noise. Knowing the ground truth lets you judge whether the backtester finds real edges and rejects fake ones.
2. **Engine skeleton.** Compute returns with `pct_change()`, shift weights by one day with `.shift(1)`, multiply, sum across assets. Fill the first row with zeros instead of dropping it so indexes stay aligned.
3. **Lookahead test first.** Before writing any strategy, write requirement 4 as a test. If a future change ever breaks the lag, this test will catch it.
4. **Costs.** Compute turnover from the weight differences, multiply by cost, subtract from the gross return.
5. **Metrics.** Write `performance()` and test the drawdown example by hand.
6. **Strategy.** Build the moving-average signal with `rolling().mean()`. Note that a rolling mean at day $t$ includes day $t$'s close, which is fine because the engine trades on day $t+1$.
7. **Parameter grid.** Run every (fast, slow) pair on the full sample and plot a Sharpe heatmap. The best cell is your in-sample, overfit number.
8. **Walk-forward loop.** Slide a train/test window through time, choose parameters on train, record test returns, stitch the test segments together.
9. **Compare and explain.** Plot the in-sample-optimal equity curve against the walk-forward curve. In a markdown cell, explain the gap using the multiple-testing ideas from "Overfitting and Multiple Testing".

## Stretch goals

- Add a volatility-targeting overlay (scale weights so ex-ante volatility is 10% a year) using only trailing data.
- Model slippage that grows with trade size, e.g. a square-root impact term (see "Market Impact Models: Temporary, Permanent, and the Square-Root Law" in Execution Algorithms, Stage 4).
- Compute the deflated Sharpe ratio, or simply count how many grid cells beat a Sharpe of 1 on pure noise.
- Add a survivorship-bias demonstration: delete assets that "died" (fell 80%) from the universe and show how much the backtest improves falsely.
- Run the engine on a small public CSV of real daily prices and compare with the synthetic results.

## Tools & libraries

- `pandas` for aligned time series, `shift`, `rolling` and `pct_change`
- `numpy` for simulation and metrics
- `matplotlib` for equity curves, drawdown plots and the parameter heatmap

## Resources & data

Start with synthetic data from the starter code: it is reproducible and you know the truth. Optionally, paste a small public CSV of daily closing prices (a few hundred rows of an index or ETF, downloaded manually beforehand) into the notebook as a string and load it with `pd.read_csv(io.StringIO(...))`. Keep the engine's interface identical for both.

## Starter code

```python
import numpy as np
import pandas as pd

def make_prices(n_days=2520, n_assets=5, seed=0):
    rng = np.random.default_rng(seed)
    idx = pd.bdate_range("2015-01-01", periods=n_days)
    drift = 0.0002 * np.sin(np.linspace(0, 6, n_days))[:, None]  # slow-moving trend
    rets = drift + rng.normal(0, 0.01, (n_days, n_assets))
    rets[:, 2:] -= drift  # only assets 0 and 1 carry the trend
    prices = 100 * np.exp(np.cumsum(rets, axis=0))
    return pd.DataFrame(prices, index=idx, columns=[f"A{i}" for i in range(n_assets)])

def run_backtest(prices, weights, cost_bps=5.0):
    rets = prices.pct_change().fillna(0.0)
    held = weights.shift(1).fillna(0.0)          # decided at close t, earns return t+1
    gross = (held * rets).sum(axis=1)
    # TODO: turnover-based cost, net return, equity curve
    return pd.DataFrame({"gross": gross})

def performance(net):
    # TODO: CAGR, ann. vol, Sharpe, max drawdown
    return {"sharpe": net.mean() / net.std() * np.sqrt(252)}

prices = make_prices()
w = pd.DataFrame(0.2, index=prices.index, columns=prices.columns)  # equal weight
print(performance(run_backtest(prices, w)["gross"]))
```
