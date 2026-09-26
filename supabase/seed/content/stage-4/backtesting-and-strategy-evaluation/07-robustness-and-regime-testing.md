---
title: "Robustness and Regime Testing"
order: 7
est_minutes: 34
---

## Theory

A strategy that passes walk-forward testing has cleared an important bar, but it still has only one history behind it. **Robustness testing** asks a different question: how *fragile* is the result? If you nudge a parameter, drop a year, reshuffle the path, or replay a crisis, does the edge survive? Real edges are usually boringly robust; overfitted ones are brittle. This lesson covers the four standard checks: parameter sensitivity, subperiod analysis, bootstrap resampling and stress periods.

### Step 1: The idea of fragility

Think of the backtest result as a point on a landscape: each possible parameter choice, time period and data path gives a different Sharpe. A backtest reports the height at one spot. If that spot is on a broad plateau, small changes leave it high, and you can trust it to stay high when reality shifts slightly (which it always does). If it's on a narrow spike, any small change sends it downhill. Overfitting (Lesson 5) finds spikes, because a search over many options will find the random high points. Robustness tests map the neighbourhood around the spot you found.

### Step 2: Parameter sensitivity

Take every parameter (lookbacks, thresholds, holding periods, rebalancing frequency) and vary it over a sensible range, recording the performance at each value. Plot Sharpe against the parameter, or for two parameters, draw a heatmap.

What you want to see:

- A **smooth plateau**: nearby values perform similarly. For a trend-following rule, lookbacks of 40, 60 and 80 days all giving Sharpe around 0.6 to 0.9 is a good sign.
- **Performance that makes sense**: e.g. very short lookbacks doing worse because they trade noise and pay more costs.

What should worry you:

- An **isolated peak**: lookback 37 gives Sharpe 1.4 while 30 and 45 give 0.2. There's no economic reason why 37 days should be special; it's almost certainly noise.
- **Sign flips** between neighbouring values.

A good practice is to choose parameters from the middle of a plateau rather than at its highest point, and to report the average performance across the plateau, not the maximum. Some teams go further and trade an *ensemble* of several parameter values at once, which is automatically robust to picking the "wrong" one.

### Step 3: Subperiod analysis

Split the backtest into pieces (by year, or by market regime) and compute the metrics for each. Ask:

- Is the result **spread across time**, or did it come from one lucky stretch? A 10-year Sharpe of 0.8 that is 3.0 in one year and 0.1 in the others is really a one-year event.
- Does performance **decay** over time? A steady downward trend in yearly Sharpe often means the edge has been discovered and arbitraged away by others, a common fate of published anomalies.
- How does it behave in different **regimes**: bull versus bear markets, high versus low volatility, rising versus falling rates? A strategy that only works in low-volatility bull markets is a leveraged bet on those conditions.

Remember that each single year's Sharpe has a standard error of about 1 (Lesson 4). A losing year for a strategy with a true Sharpe of 0.7 isn't alarming. The question is about the *pattern*, not any single number.

### Step 4: Bootstrap — a distribution instead of a point

The **bootstrap** estimates the uncertainty of a statistic by resampling your own data. The simple version: draw $n$ returns at random *with replacement* from the strategy's $n$ daily returns, compute the Sharpe of this new "alternative history", and repeat thousands of times. The spread of these resampled Sharpes approximates the sampling uncertainty of your estimate. You get a confidence interval without assuming normality.

One problem: drawing single days independently destroys any time structure: volatility clustering (Volatility Clustering and GARCH, Time Series Analysis), autocorrelation, and the streaks that create drawdowns. The **block bootstrap** fixes this by resampling *blocks* of consecutive days (say 20 at a time) and stitching them together. Within each block the original structure is preserved. The block length should be long enough to capture the dependence (a few weeks for daily data is typical).

The bootstrap is especially useful for path-dependent metrics. Maximum drawdown from a single history is one number; the bootstrap gives you a *distribution* of drawdowns you might plausibly have faced, which is much more useful for setting risk limits. A common finding: the drawdown you observed is not the worst you should plan for.

One important limit: the bootstrap only reshuffles what already happened. If your history contains no crash, no resampling will create one.

### Step 5: Stress periods

That's why you also test specific historical **stress periods**, when markets behaved very differently from normal. For equities and multi-asset strategies, the usual list includes:

- October 1987 (single-day crash of about 20% in US stocks),
- the 1998 Russian default and the LTCM hedge fund collapse (liquidity vanished, spreads blew out),
- the 2000 to 2002 dot-com bust,
- 2008 (the global financial crisis),
- the August 2007 "quant quake", when many similar statistical-arbitrage funds lost heavily in the same few days because they held the same positions and all sold at once,
- March 2020 (COVID crash, extreme volatility, correlations jumping toward 1),
- 2022 (fast rise in interest rates; stocks and bonds fell together).

For each, record the strategy's drawdown, how long it took to recover, and whether your cost assumptions still hold (spreads and impact typically widen severalfold in a crisis, Lesson 3). If your data doesn't cover these periods, construct **hypothetical scenarios** instead: shock the relevant risk factors by crisis-sized moves, as in Expected Shortfall and Stress Testing (Portfolio Theory & Risk).

### Step 6: Other robustness checks

- **Universe and market**: does a US equity signal also work in European or Japanese equities? A real behavioural or structural effect often appears in many markets; an artefact usually doesn't.
- **Implementation details**: rebalance on Tuesdays instead of Mondays, or at the open instead of the close. A strategy that only works on one weekday is suspicious.
- **Cost stress**: double the costs (Lesson 3). A strategy that dies at 2 times costs has no margin for error.
- **Drop the best**: remove the best 5 days, or the best asset, and recompute. If the result collapses, it depends on a few lucky events.

### Step 7: How to read the evidence

No single test is decisive. The aim is a consistent picture: a plateau in parameter space, positive (not necessarily great) performance in most subperiods, a bootstrap interval that excludes zero or nearly does, survivable losses in stress periods, and an economic story that explains all of this. A strategy that fails one test isn't automatically dead; a strategy that passes all of them isn't guaranteed. But a strategy whose result depends on one parameter, one year and one market will almost always disappoint live.

## Examples

### Example 1: A parameter plateau

We simulate a market with a slowly wandering drift (the drift follows an AR(1) with coefficient 0.99, as in the AR models of Time Series Analysis), so trend-following has a real but modest edge. Then we scan lookbacks.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(8)
n = 2520
# slowly wandering drift (an AR(1) with coefficient 0.99) plus daily noise
d = np.zeros(n)
for t in range(1, n):
    d[t] = 0.99 * d[t - 1] + rng.normal(0, 0.00015)
rets = pd.Series(d + rng.normal(0.0, 0.01, n))
prices = (1 + rets).cumprod()

def sharpe(x):
    return np.sqrt(252) * x.mean() / x.std()

def trend(lb):
    pos = np.sign(prices - prices.rolling(lb).mean()).shift(1).fillna(0.0)
    return pos * rets

for lb in [10, 20, 30, 40, 60, 80, 120]:
    print(f"lookback {lb:>3}: Sharpe {sharpe(trend(lb)):+.2f}")
```

```
lookback  10: Sharpe +0.14
lookback  20: Sharpe +0.29
lookback  30: Sharpe +0.54
lookback  40: Sharpe +0.65
lookback  60: Sharpe +0.63
lookback  80: Sharpe +0.88
lookback 120: Sharpe +0.89
```

The pattern is smooth and makes sense: short lookbacks react to daily noise more than to the slow drift, and performance rises and then stays in a broad 0.6 to 0.9 band from about 40 days onward. No single value is special. A sensible choice is something in the middle of the plateau, like 60, or an ensemble of 40, 60, 80 and 120, rather than the top value 120.

![Sharpe vs moving-average lookback: rising from short lookbacks to a smooth plateau between 0.6 and 0.9](/diagrams/stage-4/backtesting-and-strategy-evaluation/07-parameter-plateau.svg)

### Example 2: Subperiods and a block bootstrap

Same market, lookback 60. We compute the Sharpe year by year, then a 90% block-bootstrap interval.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(8)
n = 2520
d = np.zeros(n)
for t in range(1, n):
    d[t] = 0.99 * d[t - 1] + rng.normal(0, 0.00015)
rets = pd.Series(d + rng.normal(0.0, 0.01, n))
prices = (1 + rets).cumprod()
pos = np.sign(prices - prices.rolling(60).mean()).shift(1).fillna(0.0)
strat = pos * rets

def sharpe(x):
    return np.sqrt(252) * np.mean(x) / np.std(x, ddof=1)

# 1) subperiods: one Sharpe per 252-day "year"
years = np.arange(n) // 252
print("yearly Sharpe:", " ".join(f"{sharpe(g):+.1f}" for _, g in strat.groupby(years)))

# 2) moving-block bootstrap of the strategy's daily returns
x = strat.to_numpy()
boot_rng = np.random.default_rng(0)
block, B = 20, 2000
sims = np.empty(B)
for b in range(B):
    starts = boot_rng.integers(0, n - block, size=n // block)
    sample = np.concatenate([x[s:s + block] for s in starts])
    sims[b] = sharpe(sample)
lo, hi = np.percentile(sims, [5, 95])
print(f"full-sample Sharpe {sharpe(x):.2f}, bootstrap 90% interval [{lo:.2f}, {hi:.2f}]")
print(f"share of bootstrap Sharpes below 0: {(sims < 0).mean():.3f}")
```

```
yearly Sharpe: -0.1 +0.4 +0.5 +1.5 +1.9 +0.5 +1.8 -0.6 -0.2 +0.4
full-sample Sharpe 0.63, bootstrap 90% interval [0.09, 1.17]
share of bootstrap Sharpes below 0: 0.030
```

Seven of ten years are positive, and no single year carries everything, though three strong years (1.5, 1.9, 1.8) do much of the work, and years 8 and 9 are negative. On a desk, those two losing years back to back would prompt a look at whether the regime changed. The bootstrap interval runs from about 0.1 to 1.2: the edge is probably positive, but its size is very uncertain, which matches the $1/\sqrt{10} \approx 0.32$ standard error from Lesson 4 (0.63 plus or minus 1.645 times 0.32 gives roughly 0.11 to 1.15).

![Yearly Sharpe bars (seven of ten positive) and a block-bootstrap histogram of Sharpe with a 90% interval of 0.09 to 1.17](/diagrams/stage-4/backtesting-and-strategy-evaluation/07-subperiods-and-bootstrap.svg)

### Example 3: Drop-the-best and a stress check

A strategy has 10 years of daily returns with a total (summed) return of 60%. Its five best days sum to 25%. Removing them leaves 35% over 10 years: still positive, but the strategy's average return drops by more than 40% from five days out of about 2,520. That is a warning that the edge may be event-driven (for example, dependent on a few crash days when it happened to be short). The next step is to check whether those days share a cause, such as all falling in March 2020, and whether that cause is repeatable or an accident of positioning.

## Problems

**Problem 1.** A mean-reversion strategy's Sharpe for entry thresholds of 1.0, 1.5, 2.0, 2.5, 3.0 standard deviations is 0.3, 0.2, 1.6, 0.25, 0.1. The researcher wants to use 2.0. What do you advise?

**Problem 2.** A strategy with 12 years of history has an overall Sharpe of 0.9. Its yearly Sharpes are, in order: 2.1, 1.8, 1.9, 1.5, 1.2, 0.9, 0.7, 0.5, 0.2, 0.0, −0.1, 0.1. What pattern do you see, and what are two possible explanations?

**Problem 3.** Explain why a bootstrap that resamples individual days independently would tend to *understate* the risk of large drawdowns for a strategy whose returns show volatility clustering.

**Problem 4.** A strategy's backtest runs from 2010 to 2019. List two things you'd do to assess how it might behave in a crisis.

**Problem 5.** A statistical-arbitrage backtest shows a maximum drawdown of 8%. A block bootstrap with 5,000 resamples gives a median maximum drawdown of 9% and a 95th percentile of 17%. What drawdown limit would you plan around, and why?

## Solutions

**Solution 1.** The 2.0 result is an isolated spike: neighbours at 1.5 and 2.5 are near 0.2, and there's no economic reason for 2.0 to be special. The honest estimate of the strategy's Sharpe is closer to the neighbourhood average, roughly 0.2 to 0.5. Advise treating the edge as weak, looking for a reason the spike could be real (and testing that reason on other data), or trading an average of thresholds, which would report a far more modest Sharpe.

**Solution 2.** A steady decline from about 2 to about 0 over 12 years. Explanations: (i) the edge has been arbitraged away as other traders discovered it (crowding), which is common for published or well-known signals; (ii) the market's structure changed (for example, lower costs and faster participants eliminated a slow inefficiency, or a regime that favoured the strategy ended). Either way, the full-sample Sharpe of 0.9 badly overstates what to expect now; the recent years are the best guide.

**Solution 3.** With volatility clustering, bad days tend to come together in turbulent periods, and it's these streaks of losses that produce deep drawdowns. Resampling single days independently scatters the bad days randomly through the sample, breaking up the streaks, so the resampled paths have shallower drawdowns than reality. A block bootstrap preserves the clusters within each block and gives more realistic drawdown distributions.

**Solution 4.** Any two of: (i) extend the backtest to include earlier stress periods (2008, the 2007 quant quake, 2000 to 2002) if data exists; (ii) run hypothetical scenarios that shock its risk factors by crisis-sized moves (for example, a 30% equity drop with correlations jumping to 0.8); (iii) rerun the backtest with costs multiplied (spreads and impact widen severalfold in crises); (iv) check its sensitivity to crowding by comparing its positions with common factor exposures that many funds share.

**Solution 5.** Plan around something near the 95th percentile, about 17% or more, not the observed 8%. The observed drawdown is one draw from a distribution of plausible histories, and it happens to be a fairly mild one (below the bootstrap median). Setting a risk limit at 8% would likely trigger a forced cut during an ordinary bad stretch. Also remember the bootstrap only recombines the observed history; a genuinely new crisis could be worse still.
