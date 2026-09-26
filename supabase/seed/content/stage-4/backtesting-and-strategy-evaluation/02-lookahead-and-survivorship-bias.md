---
title: "Lookahead and Survivorship Bias"
order: 2
est_minutes: 32
---

## Theory

The two most common ways a backtest lies are not subtle statistics. They are data problems: using information that wasn't available yet (**lookahead bias**), and testing on a universe that quietly excludes the losers (**survivorship bias**). Both push results in the same direction, upward, and both can turn pure noise into a strategy that looks world-class. This lesson shows how each one sneaks in and how desks guard against them. Forecasting and Out-of-Sample Evaluation (Time Series Analysis) introduced lookahead for forecasts; here we look at it through the eyes of a trading simulation.

### Step 1: Define lookahead bias

**Lookahead bias** means that a decision in the backtest uses some piece of information that, in real life, would only have been known *later* than the moment the decision was made. The backtest trader is effectively reading tomorrow's newspaper.

The blunt version is Lesson 1's timing bug: trading today on a signal computed from today's close, and earning today's return. But it has many quieter forms, and the quieter ones do more damage, because they don't produce absurd numbers that alert you.

### Step 2: How big can the damage be? A simple number first

Take a series of pure random returns: no pattern, no edge, daily volatility 1%. A rule looks at the average return of the last 5 days, including today, and goes long if it's positive, short if negative. If you (wrongly) apply that position to today's return, today's return is one fifth of the average you are betting on. You've partly bet on something you already know. Example 1 runs it: the buggy version reports an annual Sharpe above 6. The correctly shifted version reports about 0. A Sharpe of 6 on daily data is so good that it should itself trigger an alarm. Real long-horizon strategies rarely sustain more than 1 to 2.

### Step 3: The quiet forms of lookahead

Here are the versions that survive code review:

- **Close-to-close with a close-based signal, executed at the close.** You compute a signal from the 4:00pm close and assume you traded *at* that same close. In practice the close is determined by a closing auction and you can't observe the final price and still participate. Safer: assume execution at the next open, or at the next close.
- **Full-sample normalisation.** You z-score a signal using the mean and standard deviation of the *whole* history, or you rank it against the full-sample distribution. Every early day now "knows" the future's average. Use rolling or expanding windows instead.
- **Fundamental data release lag.** A company's Q1 earnings (quarter ending 31 March) are typically published weeks later. A database that stamps the value on 31 March lets your backtest trade on it before anyone could. You must use the **announcement date** (or a conservative lag, such as 90 days), not the period-end date.
- **Restated data.** Companies revise past figures; economic agencies revise GDP and employment numbers, sometimes substantially. A database that stores only the latest version of each number shows you values that didn't exist at the time. The fix is **point-in-time data** (Step 5).
- **Index membership.** "Backtest on the S&P 500 constituents" usually means *today's* constituents. That list was chosen partly because those companies did well. Use the membership as it was on each historical date.
- **Model fitting on the full sample.** Fitting a regression, choosing a threshold or selecting features using all data, then "testing" on part of that same data. Lesson 6 covers the fix.

A useful habit is to ask of every input column: "at what exact timestamp would a real trader have had this number in hand?"

### Step 4: The fix in code — shift, and shift correctly

In a vectorized backtest, positions must be lagged relative to the returns they earn. If `signal` is computed from data up to and including the close of day $t$, then the position held over day $t+1$ is `signal.shift(1)`. Two further rules:

- **Lag by more when the data arrives later.** If a data series is published with a two-day delay, shift it by the publication lag first, then apply the trading `shift(1)`.
- **Never use negative shifts** (`shift(-1)`) in signal code. Negative shifts bring future values backwards. They have legitimate uses when building *labels* for a prediction model (what happens next), but they must never flow into a feature or a position.

A powerful test for lookahead is the **tamper test**: change the data after some date $T$ (multiply future prices by 1.5, say) and rerun the signal code. If any position *before* $T$ changes, your code reads the future. Lesson 8 builds this into the backtester.

### Step 5: Point-in-time data

A **point-in-time** database stores each value along with the date it became known, and keeps every revision. Instead of one number for "Company X, Q1 revenue", it stores: "reported 10 May as 5.0bn; restated 20 February next year as 4.7bn". A query "as of 1 June" returns 5.0bn; a query "as of 1 March next year" returns 4.7bn. Your backtest queries "as of" each simulation date.

Point-in-time data costs more and is fiddlier, which is exactly why it separates serious research shops from hobbyists. For prices themselves the main issue is corporate actions: splits and dividends. **Adjusted prices** rescale history so returns are continuous across a split, which is right for computing returns. But their *levels* use information from the future (a future split changes past adjusted prices), so a rule like "buy stocks priced under 5" must use the raw, unadjusted price as it was then.

### Step 6: Define survivorship bias

**Survivorship bias** arises when your data only contains assets that still exist today. Stocks that went bankrupt, were delisted for falling below exchange requirements, or were absorbed after collapsing are missing. The ones left are, by construction, the ones that survived, and survival is correlated with good past returns.

A simple number first: suppose 100 stocks each have a 50/50 chance of doubling or losing 90% over a decade, and every stock that loses 90% is delisted. The true average outcome is $0.5 \times 2 + 0.5 \times 0.1 = 1.05$, a 5% total gain. A database of only survivors shows an average of 2.0, a 100% gain. Nothing about the strategy changed; the data did.

### Step 7: How survivorship distorts strategies, not just averages

Survivorship doesn't just inflate buy-and-hold returns. It particularly flatters strategies that buy stocks that have fallen a lot (value, mean-reversion, "buy distressed"). In the real past, many of those beaten-down stocks kept falling and disappeared. In a survivor-only dataset, every stock that fell a lot is one that later recovered, because the ones that didn't recover were removed. A reversal strategy tested on survivors is partly trading on knowledge of who lives.

The fixes:

- Use a **survivorship-free** database that includes delisted securities with their full history.
- Include the **delisting return**: the final loss when a stock is delisted (often large and negative), which many databases record separately and naive code ignores.
- Build the universe on each date from what was tradable *on that date*: listed, with sufficient price and liquidity, as known then.

### Step 8: How desks institutionalise this

In practice, teams enforce these rules structurally: data pipelines store an "available at" timestamp with every field; the backtest engine only exposes data with an availability time before the simulated clock; universes are rebuilt daily from point-in-time membership. The lesson for an individual researcher is simpler: be suspicious of any result that's much better than it should be, and look for the leak before you look for the explanation.

## Examples

### Example 1: Lookahead turns noise into a Sharpe of 6

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(1)
rets = pd.Series(rng.normal(0.0, 0.01, 2520))   # 10 years of pure noise

signal = np.sign(rets.rolling(5).mean())          # 5-day momentum sign

def sharpe(x):
    return np.sqrt(252) * x.mean() / x.std()

wrong = signal * rets              # uses today's return to trade today
right = signal.shift(1) * rets     # signal known at yesterday's close

print(f"with lookahead: Sharpe = {sharpe(wrong):.2f}")
print(f"with shift(1):  Sharpe = {sharpe(right):.2f}")
```

```
with lookahead: Sharpe = 6.25
with shift(1):  Sharpe = 0.05
```

The data has no predictability at all, and the correctly timed rule finds none (0.05 is just noise). The buggy version finds a Sharpe of 6.25, because today's return makes up one fifth of the 5-day average whose sign decides the position. The position and the return are positively correlated by construction.

![Two equity curves on the same noise: without the shift it compounds to a Sharpe of 6, with shift(1) it stays flat](/diagrams/stage-4/backtesting-and-strategy-evaluation/02-lookahead-equity-curves.svg)

### Example 2: Survivorship bias in a simulated universe

We simulate 2,000 stocks over 10 years with zero average log return and 35% annual volatility. Any stock whose value falls below 30% of its starting value is "delisted", so it disappears from a survivors-only database.

```python
import numpy as np

rng = np.random.default_rng(7)
n_stocks, n_years = 2000, 10
# annual log returns: mean 0, vol 35%
log_r = rng.normal(0.0, 0.35, size=(n_stocks, n_years))
wealth = np.exp(log_r.cumsum(axis=1))

# a stock is delisted the first year its value falls below 0.3 of start
dead = (wealth < 0.3).any(axis=1)
total = np.exp(log_r.sum(axis=1))           # 10-year growth of 1 unit

print(f"delisted: {dead.sum()} of {n_stocks}")
print(f"mean annual log return, all stocks:     {log_r.mean():+.4f}")
print(f"mean annual log return, survivors only: {log_r[~dead].mean():+.4f}")
print(f"median 10y growth, all:       {np.median(total):.3f}")
print(f"median 10y growth, survivors: {np.median(total[~dead]):.3f}")
```

```
delisted: 436 of 2000
mean annual log return, all stocks:     -0.0023
mean annual log return, survivors only: +0.0360
median 10y growth, all:       0.967
median 10y growth, survivors: 1.303
```

About 22% of stocks are delisted. Across all stocks the average log return is essentially zero, as designed. The survivors show about +3.6% a year and a median 10-year gain of 30%, purely from the filter. (For simplicity the "all stocks" figures keep simulating delisted stocks' paths; in reality an investor would have been stuck with the loss at delisting, which makes the true picture slightly worse still.)

*Desk takeaway:* an equity backtest on a survivor-only universe can easily gain several percent a year of fake return, larger than the edge of most real strategies.

![Fan of simulated stock paths: those that hit the 0.3 delisting line vanish, leaving only the survivors in the database](/diagrams/stage-4/backtesting-and-strategy-evaluation/02-survivorship-paths.svg)

### Example 3: The earnings-date trap

A backtest uses quarterly earnings per share (EPS) to rank stocks. The quarter ends 31 March; the company reports on 28 April. The database stamps the EPS on 31 March.

A monthly-rebalanced strategy that forms portfolios on 31 March would use this EPS four weeks before it was public. Earnings announcements are among the biggest single-day price movers, so the backtest effectively knows the announcement surprise in advance. The fix: key each value on its announcement date (28 April), or apply a conservative lag, such as assuming each quarter's numbers are only usable 45 to 90 days after period end.

## Problems

**Problem 1.** Classify each as lookahead bias, survivorship bias, or neither: (a) standardising a signal by its full-sample mean and standard deviation; (b) backtesting on today's Nasdaq-100 members over 2005 to 2024; (c) using 60-day rolling volatility computed through yesterday's close to size today's position; (d) using GDP figures from the latest release to trade on each quarter's GDP surprise.

**Problem 2.** Ten stocks start at 100. After five years, four are worth 150, three are worth 110, and three went bankrupt (worth 0) and were delisted. Compute the equal-weighted average ending value using all ten stocks, and using only survivors. What annualised return does each imply (compounded over 5 years)?

**Problem 3.** A rule computes a signal from Friday's close and the backtest applies it to Friday's close-to-close return. The strategy trades once a week. Write the correct pandas line for the position, assuming `signal` is a daily series that is only nonzero on Fridays and should be held for the following week.

**Problem 4.** Describe the tamper test in your own words and explain why it catches full-sample normalisation, even though that bug doesn't involve any `shift`.

**Problem 5.** A mean-reversion strategy buys the 10% of stocks with the worst 12-month return. Explain why survivorship bias is especially damaging for this strategy compared with one that buys the 10% with the best 12-month return.

## Solutions

**Solution 1.** (a) Lookahead: every early observation is scaled by statistics that include future data. (b) Survivorship (and lookahead through index membership): today's members were selected partly because they succeeded, and many 2005 members that later fell out are missing. (c) Neither: it uses only information up to yesterday. (d) Lookahead: the latest release includes revisions that weren't known when the original number came out; you need the first-release (vintage) figure.

**Solution 2.** All ten: $(4 \times 150 + 3 \times 110 + 3 \times 0)/10 = 930/10 = 93$, a 7% loss; annualised $(0.93)^{1/5} - 1 \approx -1.44\%$ a year. Survivors only: $(600 + 330)/7 = 930/7 \approx 132.86$; annualised $(1.3286)^{1/5} - 1 \approx 5.85\%$ a year. The survivor-only view turns a losing universe into a solidly profitable one.

**Solution 3.** Forward-fill the Friday signal across the week, then shift so it starts earning from Monday. One way, treating zeros on non-Fridays as "no new information":

```python
position = signal.where(signal.index.dayofweek == 4).ffill().shift(1).fillna(0.0)
```

The `where` keeps only Friday values (others become NaN), `ffill` carries each Friday's decision forward through the next week, and `shift(1)` makes sure the Friday decision first earns Monday's return rather than Friday's.

**Solution 4.** Change the data after some date $T$ (for instance scale all prices after $T$ by 1.5) and recompute positions. A correct strategy's positions before $T$ can only depend on data before $T$, so they must be unchanged. With full-sample normalisation, the mean and standard deviation of the whole series change when you tamper with the post-$T$ data, so every normalised value, including the early ones, changes, and the test flags it.

**Solution 5.** Stocks with the worst 12-month returns are exactly the ones most likely to be heading toward bankruptcy or delisting. In a survivor-only dataset, only those that later recovered remain in the losers' bucket, so the strategy appears to buy future rebounders. The real strategy would also have bought the ones that went to zero. Winners are less likely to be delisted, so the best-performers strategy's universe is much less distorted.
