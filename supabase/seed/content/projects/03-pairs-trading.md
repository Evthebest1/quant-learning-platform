---
title: "Pairs Trading Strategy"
slug: "pairs-trading"
order: 3
description: "Find cointegrated pairs with an Engle-Granger test you write yourself, then trade the spread's z-score out of sample with costs."
tools_tags: ["numpy", "pandas", "scipy", "cointegration", "stat-arb", "mean-reversion"]
milestones:
  - "Simulate a cointegrated pair and a spurious (independent) pair with known parameters"
  - "Estimate the hedge ratio by OLS and build the spread"
  - "Implement the Engle-Granger test (Dickey-Fuller regression on the spread) from scratch"
  - "Show the test's false-positive rate on independent random walks is about 5%"
  - "Estimate the spread's half-life of mean reversion"
  - "Build z-score entry/exit rules and a position series"
  - "Backtest out of sample with a train/test split, lagged positions and costs"
  - "Screen a small universe for pairs and report how many survive out of sample"
---

## Goal

Build a complete cointegration-based pairs trading pipeline: test whether two price series share a long-run equilibrium, estimate how they are tied together, measure how quickly deviations close, and trade those deviations with realistic, lookahead-free rules.

You will do everything on synthetic data first, where you know the true hedge ratio and the true speed of mean reversion. That turns the project into a calibration exercise: if your estimates do not land near the truth, the bug is in your code, not in the market. Then you will face the problem that sinks real stat-arb desks: pairs that look cointegrated in-sample and stop behaving out of sample.

Background lessons: "Cointegration and Spread Trading", "Returns and Stationarity" and "AR, MA and ARMA Models" in Time Series Analysis (Stage 3); "Mean Reversion: The Ornstein–Uhlenbeck Process" in Stochastic Processes (Stage 3); "Pairs Trading" and "What Is Statistical Arbitrage?" in Statistical Arbitrage and Signals (Stage 4); "Lookahead and Survivorship Bias" in Backtesting and Strategy Evaluation (Stage 4).

## Requirements

Notation follows the Pairs Trading lesson: the spread is $s_t = Y_t - \beta X_t - \alpha$, with $\beta$ the hedge ratio.

1. `simulate_pair(n, beta, phi, seed)` returns two price series where $X_t$ is a random walk and $Y_t = \alpha + \beta X_t + e_t$, with $e_t = \phi\, e_{t-1} + \varepsilon_t$ a stationary AR(1) process ($|\phi| < 1$).
2. `hedge_ratio(y, x)` estimates $\alpha$ and $\beta$ by OLS of $Y$ on a constant and $X$ (numpy `lstsq`, no black-box package).
   - Check: with 1,000 days, true $\beta = 1.5$, $\phi = 0.9$ and unit-variance shocks, the estimate lands within about 0.1 of 1.5 (seed 42 in the starter code gives about 1.56).
3. `engle_granger(y, x)` runs the Dickey-Fuller regression $\Delta s_t = a + b\, s_{t-1} + u_t$ on the estimated spread and returns the t-statistic of $b$.
   - Compare against the 5% Engle-Granger critical value of about -3.34, not the standard Dickey-Fuller -2.86.
   - Check: the seed-42 cointegrated pair gives a t-statistic of about -7.6 (strong rejection of "no cointegration").
4. **False-positive test.** Over 1,000 pairs of independent random walks (1,000 days each), the share with a t-statistic below -3.34 is close to 5% (roughly 3% to 7%). Using -2.86 instead should give roughly 16%. Report both numbers: this is why the special critical values exist.
5. `half_life(b)` takes the Dickey-Fuller slope $\hat{b}$ from requirement 3 and returns $h = -\ln 2 / \ln(1 + \hat{b})$.
   - Check: for $\phi = 0.9$ the true half-life is $\ln 0.5 / \ln 0.9 \approx 6.6$ days; your estimate on 1,000 days should land roughly between 5 and 8.5 (seed 42 gives about 5.9).
6. `zscore_positions(spread, window, entry, exit)` computes a rolling z-score using only past and current data, goes short the spread when $z$ is above the entry threshold, long when $z$ is below minus the entry threshold, and flattens when $|z|$ falls below the exit threshold. Defaults: window 60, entry 2.0, exit 0.5.
7. **Out-of-sample discipline.** $\alpha$ and $\beta$ are estimated on a training window (e.g. the first 60% of the data) and frozen for the test window. The reported Sharpe ratio comes from the test window only.
8. P&L is computed with positions lagged by one day and a cost of at least 5 bps per unit of gross notional traded on each leg. Daily P&L is expressed per unit of gross exposure $(1 + |\beta|)$ so different pairs are comparable.
9. **Screening.** Generate a universe of 20 synthetic series in which only a few true cointegrated pairs are planted. Test all 190 pairs on the training window, then report how many of the flagged pairs are genuine and how many are false positives, and how both groups perform out of sample.

## Suggested approach

1. **Simulate.** Use the starter code to build one cointegrated pair and one independent pair. Plot both: they can look equally "related" to the eye, which is the point.
2. **OLS by hand.** Stack a column of ones with $X$, call `np.linalg.lstsq`, and get $\hat{\alpha}$ and $\hat{\beta}$. Compute the residual spread.
3. **Dickey-Fuller regression.** Regress $\Delta s_t$ on a constant and $s_{t-1}$. Compute the standard error of $\hat{b}$ from the residual variance and $(X^T X)^{-1}$, then the t-statistic.
4. **Calibrate the test.** Run the Monte Carlo in requirement 4. If your false-positive rate is far from 5%, check the degrees of freedom and whether you used $s_{t-1}$ (not $s_t$) as the regressor.
5. **Half-life.** Reuse $\hat{b}$ from step 3. Compare with the true value from $\phi$.
6. **Signal.** Build the rolling z-score with `pandas.rolling`, then turn it into a position series with a small state machine (a loop over days is fine here; clarity beats speed).
7. **Backtest.** Split train/test, freeze $\hat{\beta}$, compute the spread's daily P&L as $\text{pos}_{t-1} \times \Delta s_t$, subtract costs, normalise by gross exposure.
8. **Screen a universe.** Loop over all pairs, keep those passing the test on the training window, and backtest each on the test window. Tabulate true vs false discoveries.
9. **Write up.** In a markdown cell, discuss the multiple-testing problem (190 tests at 5% gives about 9 or 10 false positives even with zero real pairs) and what you would do about it.

## Stretch goals

- Replace the static $\beta$ with a Kalman filter hedge ratio that updates daily (see "State-Space Models and the Kalman Filter" in Time Series Analysis, Stage 3) and compare out-of-sample results.
- Simulate a structural break: halfway through the test window, change $\beta$ or make $e_t$ a random walk. Add a stop-loss or a rolling re-test and measure how much it saves.
- Fit an Ornstein-Uhlenbeck process to the spread and derive entry thresholds from its parameters instead of a fixed 2.0.
- Test cointegration in both directions ($Y$ on $X$ and $X$ on $Y$) and explain why the t-statistics differ.
- Apply a Bonferroni or false discovery rate correction to the screen and compare the surviving pairs.

## Tools & libraries

- `numpy` for simulation and OLS (`np.linalg.lstsq`)
- `pandas` for rolling z-scores and aligned series
- `scipy.stats` if you want p-values or distribution helpers
- `matplotlib` for price overlays, spread and z-score plots, equity curves

You are writing the cointegration test yourself; `statsmodels` is not required.

## Resources & data

Synthetic data is the main dataset: it is the only way to know whether your test and estimates are correct. For a realistic extension, paste a small public CSV of daily closes for two economically linked instruments (for example two share classes of one company, or two ETFs on the same index) into the notebook as a string. Expect real pairs to be much less clean than the simulated ones.

## Starter code

```python
import numpy as np
import pandas as pd

def simulate_pair(n=1000, alpha=10.0, beta=1.5, phi=0.9, seed=42):
    rng = np.random.default_rng(seed)
    x = 100 + np.cumsum(rng.normal(0, 1, n))
    e = np.zeros(n)
    for t in range(1, n):
        e[t] = phi * e[t - 1] + rng.normal(0, 1)
    return pd.Series(alpha + beta * x + e), pd.Series(x)

def hedge_ratio(y, x):
    A = np.column_stack([np.ones(len(x)), x])
    alpha, beta = np.linalg.lstsq(A, y, rcond=None)[0]
    return alpha, beta

def engle_granger(y, x):
    alpha, beta = hedge_ratio(y, x)
    s = np.asarray(y - alpha - beta * x)
    # TODO: regress diff(s) on [1, s[:-1]], return t-stat of the slope
    raise NotImplementedError

def half_life(b):
    return -np.log(2) / np.log(1 + b)

y, x = simulate_pair()
print("beta estimate:", round(hedge_ratio(y, x)[1], 3))   # about 1.563
print("true half-life:", round(half_life(0.9 - 1), 2))    # about 6.58
```
