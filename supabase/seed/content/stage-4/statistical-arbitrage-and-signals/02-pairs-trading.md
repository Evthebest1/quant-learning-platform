---
title: "Pairs Trading"
order: 2
est_minutes: 34
---

## Theory

Pairs trading is the oldest and most intuitive stat-arb strategy: find two assets whose prices are tied together, wait for the gap between them to become unusually wide, and bet on it closing. The Cointegration lesson in Time Series Analysis gave you the statistics — the Engle–Granger test, the spread, the z-score. This lesson turns that into an actual trading procedure: choosing pairs, sizing both legs, computing P&L, and avoiding the ways a backtest lies to you.

### Step 1: The economic link comes first

A pair is worth testing only if there is a reason the two prices should stay together. Good candidates:

- **Same business, same drivers**: two oil refiners, two regional banks, two payment networks.
- **Same company, two listings**: a dual-listed stock, or two share classes (voting and non-voting).
- **A fund and its holdings**: an ETF versus the basket of stocks it owns.
- **Supply-chain or merger links**: an acquirer and a target in an announced stock deal.

Why insist on a story? Because if you test every pair among 500 stocks, you run $500 \times 499/2 = 124{,}750$ tests. At a 5% significance level, about 6,000 pairs will look cointegrated by pure chance. Economics is your filter against that flood of false positives.

### Step 2: The spread and the hedge ratio

Let $Y_t$ and $X_t$ be the two prices (often log prices). The **spread** is

$$s_t = Y_t - \beta X_t - \alpha$$

where $\beta$ is the **hedge ratio** and $\alpha$ an intercept. As in Engle–Granger, you estimate $\beta$ and $\alpha$ by regressing $Y$ on $X$ with ordinary least squares. If the spread is stationary (mean-reverting), the pair is cointegrated and tradeable.

What $\beta$ means in practice depends on whether you used price levels or log prices:

- **Levels**: to hold one unit of spread, own 1 share of Y and short $\beta$ shares of X. Then the spread's change equals your P&L per unit: $\Delta s = \Delta Y - \beta\,\Delta X$.
- **Log prices**: a change in the spread is approximately $r_Y - \beta r_X$ (the return on Y minus $\beta$ times the return on X). So for every dollar of Y you buy, you short $\beta$ dollars of X. Here $\beta$ is a *dollar* ratio, not a share ratio.

### Step 3: Hedge-ratio pitfalls

Three things to know before you trust $\hat{\beta}$:

1. **Direction matters.** Regressing Y on X does not give the reciprocal of regressing X on Y (unless the fit is perfect). OLS minimizes errors in the dependent variable only. Desks either pick the direction with the stronger economic logic, test both, or use a symmetric method (like total least squares).
2. **Estimation error leaks non-stationarity.** Suppose the true ratio is 1.5 and you estimate 1.45. Your spread is then $s_t + 0.05 X_t$: the true stationary spread *plus* 0.05 times a random walk. Over a short window this is small; over a long one it drifts. That's one reason pairs "stop working".
3. **The ratio moves.** Businesses change. Desks re-estimate $\beta$ on a rolling window, or let it evolve over time with a Kalman filter (the State-Space lesson in Time Series Analysis).

### Step 4: From spread to signal

The spread is in price units, which are hard to compare across pairs. Standardize it into a **z-score** using a mean $\hat{\mu}$ and standard deviation $\hat{\sigma}_s$ estimated on past data:

$$z_t = \frac{s_t - \hat{\mu}}{\hat{\sigma}_s}$$

A standard rule set, now written as a **position** $p_t$ (+1 = long the spread, −1 = short, 0 = flat):

- Flat and $z_t > 2$: go short the spread (sell Y, buy $\beta$ of X). Flat and $z_t < -2$: go long.
- Short and $z_t$ falls below $0.5$: close. Long and $z_t$ rises above $-0.5$: close.
- Stop out if $|z_t|$ exceeds about 4, or the trade outlives several half-lives.

The gap between the entry level (2) and the exit level (0.5) is deliberate. It stops the position flipping on and off every time the z-score wiggles around a single threshold, which would generate trading costs for nothing.

### Step 5: Holding time from the half-life

How long will a trade last? Model the spread as an AR(1) process, $s_t = \phi s_{t-1} + \varepsilon_t$ — the discrete version of the OU process from Stochastic Processes. The **half-life**, the time for a gap to shrink by half on average, is

$$h = \frac{\ln 0.5}{\ln \phi}$$

With daily data and $\phi = 0.95$, $h = -0.6931/-0.0513 \approx 13.5$ days. A trade entered at $z = 2$ takes about 13.5 days to get back to $z = 1$ on average, and roughly two half-lives (about 27 trading days) to reach the 0.5 exit. This number feeds everything: expected profit per day, how much capital each pair ties up, and whether the edge beats financing and trading costs.

### Step 6: P&L of a pair

With price levels and a position of $q$ units of spread (long $q$ shares of Y, short $q\beta$ shares of X), the daily P&L is

$$\text{P\&L}_t = q\,(s_t - s_{t-1})$$

so a trade entered at spread $s_{\text{in}}$ and closed at $s_{\text{out}}$ earns $q(s_{\text{out}} - s_{\text{in}})$ if long, and $q(s_{\text{in}} - s_{\text{out}})$ if short. Subtract trading costs on *both* legs, and the cost of borrowing the stock you short.

### Step 7: Backtest honesty — train, then test

The easiest way to fool yourself is to estimate $\beta$, $\hat{\mu}$ and $\hat{\sigma}_s$ on the full history and then "trade" that same history. The z-score then uses information from the future: you know where the spread's mean ends up. Always split time: estimate on a **training** window, trade on a later **test** window that the estimates never saw (the Forecasting and Out-of-Sample Evaluation lesson). In production this becomes a rolling or expanding window, re-estimated as each day's data arrives.

### Step 8: How pairs break

The spread's mean reversion is a *statistical* property, not a law. It breaks when fundamentals diverge: one company is acquired, loses a key contract, or restructures. When that happens the spread doesn't revert — it trends — and a trader following the z-score keeps adding to a losing position. That's why every pairs system has stops (in z-score and in time), and why desks run many pairs at small size rather than a few at large size (breadth, from Lesson 1).

## Examples

### Example 1: A full walk-forward pair backtest

We simulate a cointegrated pair: X is a random walk, and Y equals 1.5 X plus a mean-reverting spread with $\phi = 0.95$. We estimate the hedge ratio and z-score parameters on the first 500 days only, then trade the next 500 days with the Step 4 rules.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
n = 1000
x = 50 + np.cumsum(rng.normal(0, 1, n))           # stock X: random walk
s = np.zeros(n)                                   # true spread: AR(1), phi = 0.95
for t in range(1, n):
    s[t] = 0.95 * s[t-1] + rng.normal(0, 1)
y = 10 + 1.5 * x + s                              # stock Y cointegrated with X

train, test = slice(0, 500), slice(500, n)
beta, alpha = np.polyfit(x[train], y[train], 1)   # hedge ratio from training data only
spread = y - beta * x - alpha
mu, sd = spread[train].mean(), spread[train].std()
z = (spread - mu) / sd
print(f"hedge ratio beta = {beta:.3f}")

pos = np.zeros(n)                                 # +1 = long spread, -1 = short spread
for t in range(500, n):
    prev = pos[t-1]
    if prev == 0:
        pos[t] = -1 if z[t] > 2 else (1 if z[t] < -2 else 0)
    elif prev == 1:
        pos[t] = 0 if z[t] > -0.5 else 1
    else:
        pos[t] = 0 if z[t] < 0.5 else -1

pnl = pos[:-1] * np.diff(spread)                  # hold yesterday's position over today's move
pnl = pnl[500:]
entries = int(((pos[501:] != 0) & (pos[500:-1] == 0)).sum())
print(f"trades opened = {entries}")
print(f"total P&L (spread units) = {pnl.sum():.1f}")
print(f"days in a position = {(pos[500:] != 0).mean():.0%}")
```

```
hedge ratio beta = 1.450
trades opened = 7
total P&L (spread units) = 40.0
days in a position = 31%
```

Three things to notice. First, the estimated hedge ratio is 1.450, not the true 1.5 — Step 3's estimation error in action, and the traded spread therefore contains a small random-walk component. Second, the strategy still made money (40 spread units, i.e. \$40 per share of Y traded, before costs) from just 7 trades in two years, and was flat 69% of the time. Pairs trading is patient. Third, the P&L line multiplies *yesterday's* position by today's spread change: using today's position would mean trading on a price before you could have seen it — a subtle look-ahead bug.

![Spread z-score over a 500-day test window with shaded trades: enter beyond Â±2, exit inside Â±0.5](/diagrams/stage-4/statistical-arbitrage-and-signals/02-pairs-zscore-entries-exits.svg)

### Example 2: One trade, by hand

A pair has $\beta = 1.5$, $\alpha = 2.0$ (price levels), and from the training window $\hat{\mu} = -0.50$, $\hat{\sigma}_s = 0.35$. Today Y trades at 62.40 and X at 40.10.

Spread: $s = 62.40 - 1.5 \times 40.10 - 2.0 = 62.40 - 60.15 - 2.0 = 0.25$.

z-score: $z = (0.25 - (-0.50))/0.35 = 0.75/0.35 \approx 2.14$. Above 2, so **short the spread**: for 1,000 units, sell 1,000 shares of Y (\$62,400) and buy 1,500 shares of X (\$60,150).

Two weeks later the spread is at $-0.40$, so $z = (-0.40 + 0.50)/0.35 \approx 0.29 < 0.5$: close. P&L $= 1000 \times (0.25 - (-0.40)) = 650$, i.e. \$650 before costs.

Sanity check via the legs. Suppose at the exit Y trades at 61.60 and X at 40.00; the spread is $61.60 - 1.5 \times 40.00 - 2.0 = -0.40$, as stated. Short Y earns $1000 \times (62.40 - 61.60) = 800$; long X earns $1500 \times (40.00 - 40.10) = -150$. Total \$650, matching the spread formula.

### Example 3: Half-life from a regression

You regress the daily change in a spread on its previous level, $\Delta s_t = a + b\,s_{t-1} + \varepsilon_t$, and get $\hat{b} = -0.05$. Then $\phi = 1 + b = 0.95$ and the half-life is $\ln 0.5/\ln 0.95 \approx 13.5$ days. If the same pair on weekly data gave $\hat{b} = -0.05$, the half-life would be 13.5 *weeks* — over three months per trade, which ties up capital far longer and exposes each trade to far more news risk.

## Problems

**Problem 1.** A pair (price levels) has $\beta = 2.0$, $\alpha = 1.5$, $\hat{\mu} = 0.90$, $\hat{\sigma}_s = 0.35$. Y trades at 85.20 and X at 41.00. Compute the spread and z-score. Using the Step 4 rules, what do you do, and what are the share quantities for 500 units of spread?

**Problem 2.** Continuing Problem 1, the spread later falls to 1.05. Should you close the trade? What is the P&L before costs?

**Problem 3.** Regressing $\Delta s_t$ on $s_{t-1}$ gives a slope of $-0.08$ on daily data. What is the half-life? About how long should a trade entered at $z = 2$ take to reach an exit at $z = 0.5$?

**Problem 4.** A pair is fitted on log prices and the hedge ratio is 0.8. You want to buy \$100,000 of Y. What position do you take in X?

**Problem 5.** Two stocks have a daily-return correlation of 0.9 over five years. Explain why this alone does not make them a good pair, and describe a price path where high return correlation coexists with a spread that never reverts.

**Problem 6.** A backtest estimates $\beta$, $\hat{\mu}$ and $\hat{\sigma}_s$ on 2015–2024 data and then trades the same 2015–2024 period, reporting a Sharpe of 2.5. What is wrong, and how would you fix it?

## Solutions

**Solution 1.** Spread: $85.20 - 2.0 \times 41.00 - 1.5 = 85.20 - 82.00 - 1.5 = 1.70$. z-score: $(1.70 - 0.90)/0.35 = 0.80/0.35 \approx 2.29$. Since $z > 2$, short the spread: sell 500 shares of Y and buy $500 \times 2.0 = 1000$ shares of X.

**Solution 2.** New z-score: $(1.05 - 0.90)/0.35 \approx 0.43$, below the 0.5 exit level, so close. The short spread earns $500 \times (1.70 - 1.05) = 500 \times 0.65 = 325$, i.e. \$325 before costs.

**Solution 3.** $\phi = 1 - 0.08 = 0.92$. Half-life $= \ln 0.5/\ln 0.92 = -0.6931/-0.0834 \approx 8.3$ days. Going from $z = 2$ to $z = 0.5$ is a shrink by a factor of 4, which is two halvings, so about $2 \times 8.3 \approx 17$ trading days on average (individual trades will vary a lot around this).

**Solution 4.** With log prices, the spread's change is approximately $r_Y - 0.8\,r_X$, so the hedge is in dollars: short \$80,000 of X (0.8 times \$100,000).

**Solution 5.** Correlation measures whether daily *returns* move together; it says nothing about whether *price levels* stay together. Example: stock A has an expected return of 15% a year and stock B of 0% a year, and their daily returns are driven 90% by the same shocks. Day to day they move in lockstep (correlation 0.9), but A's steady extra drift makes the price gap grow year after year. The spread trends instead of reverting, and a pairs trader shorting A against B would lose steadily. Cointegration — stationarity of the spread — is the property that matters.

**Solution 6.** The parameters were estimated using the same data the strategy trades, so the z-score at every date uses knowledge of the spread's future mean and volatility (look-ahead bias), and the hedge ratio is tuned to fit that exact period. The reported Sharpe is in-sample and will overstate live performance. Fix: estimate on a training window and trade only later data; better, use a rolling window so that each day's z-score is computed only from data available before that day, and report performance only on the out-of-sample periods.
