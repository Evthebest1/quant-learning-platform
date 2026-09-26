---
title: "What a Backtest Is (and Isn't)"
order: 1
est_minutes: 30
---

## Theory

Every trading idea eventually meets the same question: "would this have made money?" A **backtest** is the tool quants use to answer it. It replays history, applies your trading rule day by day, and records the profit and loss you would have made. It is the single most used tool in systematic trading, and also the most abused one. This module is about building backtests that tell you the truth. This first lesson sets up what a backtest actually computes, the two ways to build one, and the limits of what it can ever tell you.

### Step 1: A backtest is a simulation of decisions, not of prices

Start with a concrete rule: "each evening, if the stock closed above its average price of the last 20 days, hold it tomorrow; otherwise hold cash." To backtest it you need three things:

1. **Data**: the price history of the stock.
2. **A rule** (the **strategy**): a function that takes everything known *up to a given moment* and outputs a **position**, meaning how much of each asset to hold. Here the position is 1 (fully invested) or 0 (cash).
3. **An accounting step**: multiply each position by the return the asset delivered while you held it, subtract costs, and add everything up.

The prices are historical and fixed. What the backtest simulates is *your decisions*: at each point in time, what would the rule have told you to do, given only what you could have known then? The output is a series of strategy returns, which you turn into an **equity curve** (the value of one unit of capital over time) and summary statistics like the Sharpe ratio from Portfolio Theory & Risk.

### Step 2: The core timing rule

One idea sits at the centre of every correct backtest: **a decision made with information available at time $t$ can only earn returns after time $t$.**

Suppose the rule looks at Monday's close to decide. The earliest you can act is at Monday's close (if you're fast) or Tuesday's open. So Monday's signal earns Tuesday's return, never Monday's. Write the position decided at the close of day $t$ as $w_t$ and the asset's return from close $t$ to close $t+1$ as $r_{t+1}$. The strategy's return on day $t+1$ is:

$$R_{t+1} = w_t \, r_{t+1}$$

Almost every catastrophic backtest bug is a violation of this one line: the position and the return it earns come from the same day. Lesson 2 is devoted to it.

### Step 3: Way one — the event-driven loop

The most literal way to backtest is to walk forward through time exactly as a live trader would. An **event-driven** backtester is a loop:

- At each step, a new piece of data arrives (a closing price, a trade, a quote update). This is an **event**.
- The accounting updates: yesterday's position earns today's return.
- The strategy sees the new data and chooses the next position.
- (In a full system) an order is sent to a simulated broker that decides whether and at what price it fills.

The loop has a big advantage: it is *structurally hard to cheat*. At step $t$, the future simply hasn't been read yet. It also handles path-dependent logic naturally, such as stop-losses, limit orders that may or may not fill, or position sizes that depend on current account equity. Production trading firms usually run the same strategy code in their event-driven backtester and in live trading, which removes a whole class of "the backtest did something different from the live system" bugs.

Its downside is speed. A Python loop over 10 years of daily data for 3,000 stocks is millions of iterations; over tick data it is billions.

### Step 4: Way two — the vectorized backtest

A **vectorized** backtest computes whole columns at once using array operations (numpy/pandas). The 20-day rule becomes four lines:

1. Compute the 20-day moving average of the whole price series.
2. Compute the signal for every day: 1 where price exceeds the average, else 0.
3. **Shift the signal forward one day** so that the signal from day $t$ lines up with the return of day $t+1$. In pandas this is `signal.shift(1)`.
4. Multiply the shifted positions by the returns, element by element.

Step 3 is the vectorized version of the timing rule. Forget it and the backtest earns returns using information it couldn't have had. That's the trade-off: vectorized code is 100 to 1,000 times faster and short enough to read in one glance, which makes it ideal for research, where you test hundreds of variations. But nothing in the structure stops you from accidentally reading the future. Discipline replaces structure.

A good workflow uses both: explore ideas quickly with vectorized code, then confirm the promising ones in an event-driven engine closer to real execution. Example 1 shows that, done correctly, both give the *identical* answer.

### Step 5: What a backtest can tell you

A careful backtest answers a narrow but useful question: **"if this exact rule had been run on this exact history, with these cost and fill assumptions, what would the P&L have been?"** From that you can learn:

- Whether the idea has any signal at all. If it can't make money even before costs on historical data, it almost certainly won't live.
- The *shape* of the returns: how volatile, how deep the drawdowns, how often it trades, which periods it did well or badly in.
- How sensitive the result is to costs, parameters and time period (Lessons 3 and 7).
- Whether the implementation is correct. A backtest is also a test of your code.

### Step 6: What a backtest cannot tell you

It cannot tell you the future. Specifically:

- **One history only.** You observed one path of the market. A Sharpe ratio of 1.0 over 5 years has a standard error of roughly $1/\sqrt{5} \approx 0.45$ (Portfolio Theory & Risk, Sharpe lesson). The "true" skill could easily be half or double.
- **You are part of the search.** If you tried 50 variations and kept the best, the reported number is the maximum of 50 noisy estimates, which is biased upward. Lesson 5 quantifies this.
- **Your trades didn't happen.** In the backtest, your orders didn't move prices and nobody reacted to them. Real trading has impact, partial fills, and competitors (Lesson 3).
- **Markets change.** Regulations, market structure and the crowd of other traders using the same idea all shift over time. A rule that worked from 2000 to 2010 may have been arbitraged away since.

The honest mindset: a backtest is not evidence that a strategy works. It is a filter that rejects ideas that clearly don't. A desk head who sees a beautiful equity curve asks "how many things did you try?" before asking anything else.

### Step 7: The anatomy of a backtest report

Every lesson in this module adds a piece to one standard pipeline:

1. **Clean, point-in-time data** (Lesson 2).
2. **Signals shifted correctly** so they only use the past (Lessons 1 and 2).
3. **Realistic costs and fills** (Lesson 3).
4. **The right evaluation metrics** (Lesson 4).
5. **An adjustment for how much searching you did** (Lesson 5).
6. **Out-of-sample validation** by walk-forward or purged cross-validation (Lesson 6).
7. **Robustness checks** across parameters, periods and resampled paths (Lesson 7).

Lesson 8 then assembles the whole thing into a small, correct backtester you can reuse.

## Examples

### Example 1: The same strategy, event-driven and vectorized

We run the 20-day moving-average rule on 750 days of synthetic returns, once as a day-by-day loop and once as vectorized pandas code.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(0)
n = 750
rets = pd.Series(rng.normal(0.0003, 0.01, n))
prices = 100 * (1 + rets).cumprod()

# --- Event-driven: walk forward one day at a time ---
lookback = 20
position = 0.0
equity = 1.0
history = []
for t in range(n):
    equity *= 1 + position * rets[t]      # earn today's return on yesterday's position
    history.append(prices[t])             # today's close is now known
    if len(history) >= lookback:
        ma = np.mean(history[-lookback:])
        position = 1.0 if prices[t] > ma else 0.0   # decide for tomorrow
event_equity = equity

# --- Vectorized: whole columns at once ---
ma = prices.rolling(lookback).mean()
signal = (prices > ma).astype(float)
position_v = signal.shift(1).fillna(0.0)
vec_equity = (1 + position_v * rets).prod()

print(f"event-driven final equity: {event_equity:.6f}")
print(f"vectorized   final equity: {vec_equity:.6f}")
print("match:", np.isclose(event_equity, vec_equity))
```

```
event-driven final equity: 0.959711
vectorized   final equity: 0.959711
match: True
```

Both lose about 4%, to six decimal places the same. Look at the ordering inside the loop: the equity update uses the *old* position before the strategy sees today's price. That ordering is what `shift(1)` reproduces in the vectorized version. (In the first 19 days the moving average is undefined; comparing a price with NaN gives False, so both versions hold cash.)

*Why it matters:* reconciling a fast research backtest against a slower, more literal one is a standard check. If the two disagree, one of them has a timing bug.

### Example 2: Reading the timing rule on a tiny table

Four days of closes: 100, 102, 101, 104. A rule says: "hold the asset tomorrow if today's close is above yesterday's."

- Returns: day 2 is $102/100 - 1 = 0.02$, day 3 is $101/102 - 1 \approx -0.0098$, day 4 is $104/101 - 1 \approx 0.0297$.
- Signals (known at each close): day 2 up, so 1; day 3 down, so 0; day 4 up, so 1.
- Positions held (signals shifted one day): day 3 holds 1 (from day 2's signal), day 4 holds 0 (from day 3's signal).
- Strategy returns: day 3 is $1 \times (-0.0098) = -0.0098$, day 4 is $0 \times 0.0297 = 0$.

The strategy loses about 0.98%. The *wrong*, unshifted version would multiply day 2's signal by day 2's return (+2%), day 3's by day 3's (0), day 4's by day 4's (+2.97%), and report a gain of about 5%. Same rule, same data, opposite conclusion.

![Timeline of four closes: the correct version pairs each signal with the next day's return, the buggy version with the same day's return](/diagrams/stage-4/backtesting-and-strategy-evaluation/01-signal-timing.svg)

### Example 3: Which engine for which job?

A researcher wants to (a) test 200 lookback/threshold combinations of a daily futures trend rule, and (b) evaluate an intraday strategy that places limit orders and cancels them if unfilled after 30 seconds.

(a) is a job for a vectorized backtest: daily bars, simple positions, many variations; speed matters. (b) needs an event-driven engine: whether a limit order fills depends on the sequence of quotes and trades after it is placed, which is path-dependent and can't be expressed as a column multiplication.

## Problems

**Problem 1.** A stock's closes over five days are 50, 51, 49.98, 50.48, 51.49. A rule holds the stock the next day if today's return was negative (a "buy the dip" rule), and holds cash otherwise. Compute the correctly timed strategy return on each day it can trade, and the total compounded return.

**Problem 2.** In the same data, compute what an unshifted (buggy) backtest would report. Explain in one sentence why it is so different.

**Problem 3.** Give two situations where an event-driven backtester is necessary rather than just convenient, and explain why a vectorized version would struggle in each.

**Problem 4.** A colleague shows you a 3-year backtest with an annual Sharpe of 1.5 and says it "proves" the strategy works. Using the approximation that the standard error of an annual Sharpe ratio is about $1/\sqrt{T}$ with $T$ in years, give a rough 95% range for the true Sharpe. List two further questions you'd ask before believing it.

**Problem 5.** In the event-driven loop of Example 1, suppose someone moves the line `equity *= 1 + position * rets[t]` to the *end* of the loop body (after the position is updated). What bug does this introduce? What single-character-level change in the vectorized version would produce the same bug?

## Solutions

**Solution 1.** Returns: day 2 is $51/50 - 1 = 0.02$; day 3 is $49.98/51 - 1 = -0.02$; day 4 is $50.48/49.98 - 1 \approx 0.01$; day 5 is $51.49/50.48 - 1 \approx 0.02$. Signals at each close: day 2 return positive, so 0; day 3 negative, so 1; day 4 positive, so 0. Positions held: day 3 holds 0 (from day 2), day 4 holds 1 (from day 3), day 5 holds 0 (from day 4). Strategy returns: day 3 is 0, day 4 is about +0.01, day 5 is 0. Total compounded return about +1%.

**Solution 2.** Unshifted, each day's signal multiplies that day's return: day 2 signal 0 times +0.02 gives 0; day 3 signal 1 times −0.02 gives −0.02; day 4 signal 0 gives 0; day 5 signal 0 gives 0. Total about −2%. The buggy version pairs "today's return was negative" with that same negative return, so a dip-buying rule is charged for the very dip that triggered it. With a momentum rule, the same bug would instead award itself every up-move it "reacted" to. Either way the result is meaningless.

**Solution 3.** Examples: (i) limit orders, since whether and when an order fills depends on the sequence of later prices and your place in the queue; (ii) stop-losses or take-profits that trigger intraday, since the exit depends on the path within the day, not just the close; (iii) position sizing that depends on current account equity or margin, since each day's size depends on all previous P&L, which a single column multiplication can't express without a loop. Any two with reasons earn full marks.

**Solution 4.** Standard error about $1/\sqrt{3} \approx 0.58$, so a rough 95% range is $1.5 \pm 2 \times 0.58$, from about 0.35 to 2.65. The data are consistent with a mediocre strategy. Questions: how many variations (parameters, universes, signals) were tried before this one was chosen? Are costs and fills realistic, and what is the Sharpe after costs? Also: is the data point-in-time and survivorship-free? Does it hold up in subperiods and out-of-sample?

**Solution 5.** The equity would then be updated with the *new* position (chosen after seeing today's close) multiplied by today's return, which is lookahead: the rule earns the return of the day it used to decide. The vectorized equivalent is dropping the `.shift(1)`, i.e. using `signal` instead of `signal.shift(1)` as the position.
