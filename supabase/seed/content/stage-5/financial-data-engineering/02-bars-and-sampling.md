---
title: "Bars and Sampling: Time, Tick, Volume and Dollar Bars"
order: 2
est_minutes: 32
---

## Theory

Tick data arrives as an irregular stream of events. Almost every model you have learned — returns, volatility, autocorrelation, regressions — needs a regular series of observations. A **bar** is the bridge: you cut the stream into chunks and summarise each chunk (open, high, low, close, volume). The rule you use to decide where one chunk ends and the next starts is called the **sampling scheme**. This lesson shows that the choice is not cosmetic: it changes the statistics of the returns you compute.

### Step 1: Time bars — the default

A **time bar** closes every fixed interval of clock time: every minute, every 5 minutes, every day. Daily OHLCV bars from Lesson 1 are time bars with a one-day interval. They are intuitive, they line up across instruments (every stock has a 10:05 bar), and every data vendor provides them.

Their weakness is that markets do not process information at a constant rate per clock minute. In US equities, trading activity follows a **U-shape** through the day: very busy at the open (overnight news is being priced in), quiet at lunch, busy again into the close (index funds and closing auctions). A 5-minute bar at 09:30 might contain 1,000 trades; the same-length bar at 12:30 might contain 100.

### Step 2: Why unequal activity distorts return statistics

Think of each trade as moving the price by a small random amount. If a bar contains $n$ trades and each trade's price move has variance $s^2$, then with independent moves the bar's return variance is about $n s^2$ (variances of independent increments add — the random-walk result from Stochastic Processes).

So a time-bar return series is a mixture: some bars have large variance (many trades), some have small variance (few trades). A mixture of normals with different variances is **fat-tailed** — it has more extreme values than a single normal with the same overall variance. Concretely, **excess kurtosis** (the kurtosis minus 3, which is 0 for a normal) comes out positive, even if every individual trade's move is perfectly normal.

That matters for a quant because many tools — the normal VaR from Portfolio Theory and Risk, t-statistics, ordinary least squares — are best behaved when returns are close to normal and identically distributed. Some of the fat tails in time-bar data are real, but part of them is an artefact of sampling on the wrong clock.

![Trades per 5-minute bar across the day: about 9 times more at the open and close than at midday](/diagrams/stage-5/financial-data-engineering/02-trades-per-time-bar.svg)

### Step 3: Tick bars — sample by number of trades

A **tick bar** closes after a fixed number of trades, say every 240 trades. Now each bar contains the same number of price-moving events, so by the argument in Step 2 each bar's return has about the same variance. Busy periods produce many bars; quiet periods produce few.

The idea is sometimes described as sampling in **event time** or **business time** rather than clock time: the market's own activity sets the pace.

A weakness: one trade of 100 shares and one trade of 50,000 shares count the same. Large orders are often split into many small child orders by execution algorithms, so trade counts can be inflated by how people slice orders, not by how much information arrives.

### Step 4: Volume bars and dollar bars

A **volume bar** closes after a fixed number of shares trade, say every 50,000 shares. Big trades count more, which fixes the order-splitting problem: a 50,000-share parent order split into 500 child trades contributes the same volume as one block trade.

A **dollar bar** closes after a fixed traded notional, say every 5 million in currency. Notional of one trade is price times size, $p_i q_i$. You close bar $k$ at the first trade where the running total crosses $k$ times the threshold $V$:

$$\text{bar id of trade } j = \left\lfloor \frac{1}{V}\sum_{i \le j} p_i q_i \right\rfloor$$

Dollar bars have an advantage over volume bars across long histories. If a stock goes from 10 to 100, the same economic amount of trading involves ten times fewer shares, so a fixed-share volume bar would sample far less often at the end of the period. A dollar bar adjusts automatically. It also adjusts to share-count changes from splits (Lesson 3).

The same floor-of-cumulative-sum idea gives tick bars (cumulate 1 per trade) and volume bars (cumulate $q_i$).

### Step 5: Choosing thresholds

A common way to pick the threshold: decide how many bars per day you want on average, then divide an average day's activity by that number. If a stock trades 2 million shares a day and you want about 50 bars, use volume bars of 40,000 shares. This keeps the average bar count comparable to time bars, so you are comparing sampling schemes, not sample sizes.

Thresholds should be set from past data only — for example the trailing average daily volume — because using the full-sample average would leak future information into your bar definitions (Lesson 8 returns to this).

### Step 6: What each choice is good for

- **Time bars**: required when you need synchronised observations across instruments at the same clock time — computing a cross-asset covariance matrix, marking a portfolio at 16:00, or matching an execution schedule. They remain the standard for daily research.
- **Tick/volume/dollar bars**: better-behaved return statistics for single-instrument intraday modelling, and naturally more samples during information-rich periods. Popular in machine-learning pipelines that assume roughly identically distributed observations.

The catch with activity bars is alignment: AAA's 37th dollar bar and BBB's 37th dollar bar end at different times, so you cannot directly correlate them. And bars end at irregular clock times, so a backtest must track the actual timestamp of each bar close to avoid trading on it before it existed.

On a desk the practical lesson is: know what clock your data is sampled on, and remember that "the volatility" and "the kurtosis" of a return series are properties of the sampling scheme as well as of the asset.

## Examples

### Example 1: Four bar types on one synthetic day

We simulate one trading day with U-shaped activity: trade arrival rate is high at the open and close and low at midday. Each trade moves the log price by an independent normal amount, so any fat tails come purely from sampling. We then build about 78 bars of each type (the number of 5-minute bars in a 390-minute session).

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
# One trading day of synthetic trades: busy open and close, quiet midday
minutes = np.arange(390)
intensity = 20 + 180 * np.exp(-minutes / 30) + 180 * np.exp(-(389 - minutes) / 30)
counts = rng.poisson(intensity)
times = np.concatenate([m * 60 + np.sort(rng.uniform(0, 60, c)) for m, c in zip(minutes, counts)])
n = len(times)
price = 100 * np.exp(np.cumsum(rng.normal(0, 0.0002, n)))
size = rng.integers(1, 10, n) * 100
trades = pd.DataFrame({
    "time": pd.Timestamp("2024-03-01 09:30") + pd.to_timedelta(times, unit="s"),
    "price": price, "size": size,
})
print("trades:", n)

# Time bars: last price in each 5-minute window
time_close = trades.set_index("time")["price"].resample("5min").last()

# Volume bars and dollar bars: start a new bar each time a threshold is crossed
def bar_ids(amount, threshold):
    return (amount.cumsum() // threshold).astype(int)

vol_id = bar_ids(trades["size"], trades["size"].sum() / 78)
dol_id = bar_ids(trades["price"] * trades["size"], (trades["price"] * trades["size"]).sum() / 78)
vol_close = trades.groupby(vol_id)["price"].last()
dol_close = trades.groupby(dol_id)["price"].last()
tick_close = trades.groupby(np.arange(n) // (n // 78))["price"].last()

for name, close in [("time", time_close), ("tick", tick_close),
                    ("volume", vol_close), ("dollar", dol_close)]:
    r = np.log(close).diff().dropna()
    print(f"{name:>6}: bars={len(close):>3}  std={r.std():.5f}  kurtosis={r.kurt():.2f}")

per_bar = trades.set_index("time")["price"].resample("5min").count()
print("trades per 5-min bar: first", per_bar.iloc[0], " middle", per_bar.iloc[39], " last", per_bar.iloc[-1])
```

Output:

```
trades: 18808
  time: bars= 78  std=0.00309  kurtosis=3.86
  tick: bars= 79  std=0.00297  kurtosis=0.78
volume: bars= 78  std=0.00276  kurtosis=0.57
dollar: bars= 79  std=0.00308  kurtosis=-0.16
trades per 5-min bar: first 957  middle 104  last 911
```

(`kurt()` in pandas reports excess kurtosis, so 0 means normal-like tails.) The time bars have excess kurtosis of about 3.9, while the activity-based bars are much closer to zero (between about $-0.2$ and $0.8$). Nothing about the price process changed; only the sampling. The first 5-minute bar holds 957 trades and a midday bar holds 104, a ratio above 9 — exactly the variance mixing from Step 2. Some counts show 79 because the final, partial bar is kept. With a single day of 78 returns these kurtosis estimates are noisy, but the gap between time bars and the rest is typical.

### Example 2: Dollar bar thresholds by hand

A stock trades 3 million shares a day at an average price of 40. Daily notional is $3{,}000{,}000 \times 40 = 1.2 \times 10^8$. For about 60 dollar bars a day, set the threshold $V = 1.2 \times 10^8 / 60 = 2 \times 10^6$, i.e. 2 million in notional per bar.

Five years later the stock trades at 80 with 1.5 million shares a day. Notional is unchanged at $1.2 \times 10^8$, so the same dollar threshold still gives about 60 bars a day. A volume bar of 50,000 shares (60 bars at the original volume) would now give only 30 bars a day — the sampling rate halved purely because the price doubled.

![Cumulative notional of five trades stacked against multiples of 2 million, each crossing starting a new dollar bar](/diagrams/stage-5/financial-data-engineering/02-dollar-bar-ids.svg)

### Example 3: Assigning bar ids to a short tape

Five trades with notionals 1.2, 0.5, 2.0, 0.9, 1.6 (in millions), threshold $V = 2$. Running totals: 1.2, 1.7, 3.7, 4.6, 6.2. Dividing by 2 and flooring: 0, 0, 1, 2, 3. So trades 1–2 form bar 0, trade 3 alone forms bar 1, trade 4 bar 2, trade 5 bar 3. Notice that a single large trade (the 2.0) can fill a whole bar by itself, and that the remainder carries over: bar ids are set by the cumulative total, not reset at each bar.

## Problems

**Problem 1.** In a 5-minute bar at the open, 900 trades occur; at midday, 100 trades occur. Each trade moves the log price by an independent amount with standard deviation 0.0002. Compute the standard deviation of the bar return in each case, and their ratio.

**Problem 2.** A stock trades on average 4 million shares a day at an average price of 25. You want about 80 bars per day. Give the threshold for tick bars (the stock averages 20,000 trades a day), volume bars, and dollar bars.

**Problem 3.** Trades have sizes 300, 200, 600, 100, 400, 500 shares and the volume threshold is 500 shares. Using the floor-of-cumulative-sum rule, assign a bar id to each trade.

**Problem 4.** Explain why a covariance matrix between two stocks is usually estimated from time bars rather than dollar bars.

**Problem 5.** A researcher says: "My intraday returns have excess kurtosis of 6, so I must use a fat-tailed distribution in my model." Give one reason, based on this lesson, why that conclusion may be premature, and what she should check.

**Problem 6.** A colleague builds dollar bars using a threshold equal to the average daily notional over the full 2015–2024 sample divided by 50. What is wrong with this for backtesting, and how would you fix it?

## Solutions

**Solution 1.** Variances add for independent moves, so the standard deviation is $\sqrt{n} \times 0.0002$. Open: $\sqrt{900} \times 0.0002 = 30 \times 0.0002 = 0.006$. Midday: $\sqrt{100} \times 0.0002 = 0.002$. Ratio 3. A time-bar series mixes returns whose standard deviations differ by a factor of 3, which produces fat tails.

**Solution 2.** Tick bars: $20{,}000/80 = 250$ trades per bar. Volume bars: $4{,}000{,}000/80 = 50{,}000$ shares per bar. Dollar bars: daily notional $4{,}000{,}000 \times 25 = 10^8$, so $10^8/80 = 1.25 \times 10^6$ per bar.

**Solution 3.** Cumulative volume: 300, 500, 1100, 1200, 1600, 2100. Divide by 500 and floor: 0, 1, 2, 2, 3, 4. So bar ids are 0, 1, 2, 2, 3, 4. Note that the second trade takes the running total exactly to 500, so it opens bar 1: with this rule a bar ends just before the trade that reaches the threshold. Either convention works if applied consistently.

**Solution 4.** Covariance requires returns measured over the same time interval for both assets. Dollar bars for different stocks end at different clock times, so the $k$-th return of one stock and the $k$-th return of the other cover different periods and cannot be paired meaningfully. Time bars are synchronised by construction.

**Solution 5.** Part of the kurtosis may come from sampling on clock time: bars at the open and close contain many more trades than midday bars, so the return series is a mixture of different variances, which is fat-tailed even if each trade's move is normal. She should rebuild the series with volume or dollar bars (or scale each time-bar return by its expected intraday volatility) and see how much excess kurtosis remains before choosing a heavy-tailed model.

**Solution 6.** The threshold uses the whole sample's average notional, including years that were in the future at each point of the backtest. That is lookahead: bar construction in 2015 depends on 2024 trading activity. Fix: set the threshold for each day from trailing data only, for example the average daily notional over the previous 60 trading days divided by 50.
