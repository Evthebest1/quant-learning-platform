---
title: "NumPy Arrays and Vectorized Computation"
order: 3
est_minutes: 30
---

## Theory

Go back to Lesson 1's return-loop:

```python
returns = []
for i in range(1, len(closes)):
    returns.append(closes[i] / closes[i - 1] - 1)
```

This works, but it's slow at scale and it's verbose for something conceptually simple: "divide each price by the one before it." NumPy exists to fix both problems. Its core object is the **array** (`ndarray`), a fixed-type, fixed-size grid of numbers that supports **vectorized** operations — meaning an operation you write once gets applied to every element at once, without an explicit Python loop.

```python
import numpy as np

closes = np.array([100.0, 101.5, 99.8, 102.3, 103.1])
returns = closes[1:] / closes[:-1] - 1
print(returns)
# [ 0.015      -0.01674877  0.0250501   0.00782014]
```

That one line replaces the entire loop. `closes[1:]` is "every price except the first," `closes[:-1]` is "every price except the last" — lining these up element-by-element and dividing gives you day-over-day returns in a single vectorized statement. This isn't just shorter to write; under the hood NumPy runs the division in compiled C code over contiguous memory, which is dramatically faster than a Python-level loop once you're working with thousands or millions of prices — the exact volumes you hit with tick data or multi-year daily histories across hundreds of tickers.

The mental shift you need to make: stop thinking "loop over each element and do X," start thinking "what operation, applied to the whole array at once, produces what I want?" A few core moves:

**Elementwise arithmetic.** `+`, `-`, `*`, `/`, `**` all apply elementwise between two same-shaped arrays, or between an array and a single number (this is called *broadcasting*):

```python
prices = np.array([100.0, 102.0, 98.0])
shares = np.array([10, -5, 20])
position_values = prices * shares          # elementwise
scaled_prices = prices * 1.02              # broadcasting a scalar
```

**Boolean masking.** Comparisons on an array produce a boolean array, which you can then use to filter:

```python
returns = np.array([0.02, -0.05, 0.01, -0.08, 0.03])
big_losses = returns[returns < -0.03]
print(big_losses)
# [-0.05 -0.08]
```

`returns < -0.03` evaluates to `[False, True, False, True, False]`, and indexing `returns` with that boolean array pulls out only the `True` positions. This masking pattern is how you'll filter for outlier days, breached risk limits, or any conditional subset — without writing a single `if` inside a loop.

**Aggregation functions.** NumPy ships built-in reductions that collapse an array to a single number (or to fewer dimensions): `np.mean`, `np.std`, `np.sum`, `np.min`, `np.max`, `np.median`, `np.cumsum`, `np.cumprod`.

```python
print(np.mean(returns))    # -0.014
print(np.std(returns))     # 0.0432...
print(np.cumsum(returns))  # [ 0.02 -0.03 -0.02 -0.1  -0.07]
```

`np.cumsum` is worth pausing on: it gives you a *running total* at each point, which is exactly the shape you need for a cumulative return curve or a running P&L line. `np.cumprod` does the same but multiplicatively — the right tool for compounding returns into an equity curve: `equity_curve = 100 * np.cumprod(1 + returns)`.

**2D arrays.** NumPy arrays aren't limited to one dimension. A 2D array is a grid — rows and columns — useful for representing, say, daily returns of several tickers at once, with each column a ticker:

```python
returns_matrix = np.array([
    [0.01, -0.02, 0.005],   # day 1: AAPL, MSFT, NVDA
    [0.02,  0.01, -0.010],  # day 2
    [-0.01, 0.03,  0.020],  # day 3
])
print(returns_matrix.shape)          # (3, 3) -> 3 days, 3 tickers
print(returns_matrix.mean(axis=0))   # mean return per ticker (down each column)
print(returns_matrix.mean(axis=1))   # mean return per day (across each row)
```

The `axis` argument is where most beginners get tripped up: `axis=0` collapses rows (giving you one value per column), `axis=1` collapses columns (one value per row). A trick that helps it stick: axis 0 is "the direction you'd walk down the rows," so aggregating along axis 0 gives you a per-column summary.

One more essential concept: **dtype**. Every NumPy array has a single, uniform data type for all its elements (`float64`, `int64`, `bool`, etc.), unlike a Python list which can mix types freely. This uniformity is exactly what makes vectorized math fast, but it also means you need to be deliberate — mixing `int` and `float` division works fine, but accidentally loading data as strings (common with messy CSVs) will silently break your math or throw confusing errors. We'll deal with that head-on in the data cleaning lesson.

The efficiency point is worth being concrete about, since it's the entire reason NumPy exists: computing returns and volatility for 500 tickers across 10 years of daily data (roughly 1.25 million data points) with a Python loop can take seconds; the vectorized NumPy equivalent takes milliseconds. That gap only grows as your universe and history grow, and it's the difference between a backtest that runs in a coffee break versus one you kick off before lunch.

## Examples

**Example 1 — vectorized returns and volatility for one ticker**

```python
import numpy as np

closes = np.array([50.0, 51.2, 50.8, 52.5, 53.1, 52.9, 54.0])
returns = closes[1:] / closes[:-1] - 1

print(f"Mean daily return: {returns.mean():.4%}")
print(f"Daily volatility: {returns.std():.4%}")
print(f"Annualized vol: {returns.std() * np.sqrt(252):.2%}")
# Mean daily return: 1.3018%
# Daily volatility: 1.4817%
# Annualized vol: 23.52%
```
*Why this matters on a desk:* this three-line block is the backbone of nearly every risk report — daily vol scaled to annualized vol by `sqrt(252)` is a number every PM asks for.

**Example 2 — masking for risk-limit breaches across a return series**

```python
import numpy as np

daily_pnl = np.array([2500, -1200, 800, -6100, 3200, -4800, 150])
limit = -5000

breaches = daily_pnl[daily_pnl < limit]
breach_days = np.where(daily_pnl < limit)[0]

print(f"Breach days (index): {breach_days}")
print(f"Breach amounts: {breaches}")
# Breach days (index): [3]
# Breach amounts: [-6100]
```
*Why this matters on a desk:* `np.where` gives you *positions*, not just values — critical when you need to go back to the original date/ticker that triggered a limit breach.

**Example 3 — a 2D returns matrix for a small portfolio**

```python
import numpy as np

# rows = days, columns = AAPL, MSFT, NVDA
returns_matrix = np.array([
    [0.010, -0.005, 0.020],
    [-0.008, 0.012, 0.015],
    [0.015, 0.002, -0.010],
    [0.003, -0.011, 0.025],
])
weights = np.array([0.4, 0.35, 0.25])

portfolio_returns = returns_matrix @ weights  # matrix-vector product
print(portfolio_returns)
print(f"Portfolio mean: {portfolio_returns.mean():.4%}")
# [0.00725 0.00475 0.0042  0.0036 ]
# Portfolio mean: 0.4950%
```
*Why this matters on a desk:* `@` (matrix multiplication) turning a returns matrix and a weight vector into a single portfolio return series in one line is exactly how backtesting engines compute portfolio-level P&L from position-level data.

## Problems

**Problem 1.** Given `closes = np.array([210.0, 213.5, 211.2, 215.8, 214.0, 217.3])`, compute the array of daily simple returns using vectorized slicing (no loop), then print the mean and standard deviation of those returns.

**Problem 2.** Given the same `closes` from Problem 1, build the cumulative equity curve starting from $10,000 (i.e., $10,000 grown by each day's return compounded) using `np.cumprod`. Print the final equity value.

**Problem 3.** Given `daily_returns = np.array([0.02, -0.045, 0.01, -0.032, 0.008, -0.051, 0.015])`, use boolean masking to compute what fraction of days had a loss worse than -3%.

**Problem 4.** Given a 2D array `prices` where each row is a day and each column is a ticker, `prices = np.array([[100, 50, 200], [102, 49, 205], [101, 51, 202], [104, 50, 210]])`, compute the return of each ticker from the first to the last row (total period return per column, not day-by-day), and identify which column (ticker index) had the best total return using `np.argmax`.

**Problem 5.** Write a vectorized function `zscore(values)` that returns `(values - mean) / std` for a NumPy array, with no explicit loop. Use it to flag which entries in `returns = np.array([0.01, 0.02, -0.08, 0.015, 0.005, -0.01, 0.09])` have an absolute z-score greater than 1.5, printing the flagged values.

**Problem 6.** Given a returns matrix `returns_matrix` (4 days x 3 tickers) and a weights vector, both from Example 3, write a function `portfolio_stats(returns_matrix, weights)` that returns a tuple `(mean_return, volatility)` of the resulting portfolio return series using matrix multiplication (`@`) and NumPy aggregations — no loops. Test it with the same data as Example 3.

## Solutions

**Solution 1.**
```python
import numpy as np

closes = np.array([210.0, 213.5, 211.2, 215.8, 214.0, 217.3])
returns = closes[1:] / closes[:-1] - 1
print(returns)
print(f"Mean: {returns.mean():.4%}, Std: {returns.std():.4%}")
# [ 0.01666667 -0.01077283  0.0217803  -0.00834106  0.01542056]
# Mean: 0.6951%, Std: 1.3668%
```
Slicing `closes[1:]` and `closes[:-1]` aligns "today" against "yesterday" for every position simultaneously, so the division produces the whole returns array in one vectorized step.

**Solution 2.**
```python
import numpy as np

closes = np.array([210.0, 213.5, 211.2, 215.8, 214.0, 217.3])
returns = closes[1:] / closes[:-1] - 1

equity_curve = 10000 * np.cumprod(1 + returns)
print(equity_curve)
print(f"Final equity: ${equity_curve[-1]:,.2f}")
# [10166.67       10057.14       10276.19       10190.48       10347.62     ]
# Final equity: $10,347.62
```
`1 + returns` converts each return into a growth factor (e.g. 1.5% return becomes 1.015), and `np.cumprod` multiplies those factors together running left to right — exactly how compounding works.

**Solution 3.**
```python
import numpy as np

daily_returns = np.array([0.02, -0.045, 0.01, -0.032, 0.008, -0.051, 0.015])
bad_days = daily_returns < -0.03
fraction_bad = bad_days.mean()  # True=1, False=0, so mean = fraction True
print(f"{fraction_bad:.1%}")
# 42.9%
```
A neat trick: since `True` behaves as `1` and `False` as `0` in NumPy, calling `.mean()` directly on a boolean array gives you the fraction of `True` values — no separate counting step needed.

**Solution 4.**
```python
import numpy as np

prices = np.array([[100, 50, 200], [102, 49, 205], [101, 51, 202], [104, 50, 210]])
total_returns = prices[-1] / prices[0] - 1
best_ticker = np.argmax(total_returns)
print(total_returns)
print(f"Best ticker index: {best_ticker}")
# [0.04 0.   0.05]
# Best ticker index: 2
```
`prices[-1]` is the last row (a 1D array of the 3 tickers' final prices) and `prices[0]` is the first row — dividing these two 1D arrays elementwise gives per-ticker total returns directly, and `np.argmax` returns the index of the largest value.

**Solution 5.**
```python
import numpy as np

def zscore(values):
    return (values - values.mean()) / values.std()

returns = np.array([0.01, 0.02, -0.08, 0.015, 0.005, -0.01, 0.09])
z = zscore(returns)
flagged = returns[np.abs(z) > 1.5]
print(z)
print(f"Flagged: {flagged}")
# [ 0.06173604  0.27781218 -1.88294924  0.16977411 -0.04630203 -0.37041624
#   1.79034518]
# Flagged: [-0.08  0.09]
```
`values.mean()` and `values.std()` are scalars, so subtracting and dividing broadcast automatically across the whole array; `np.abs(z) > 1.5` then gives the boolean mask used to pull out the extreme values.

**Solution 6.**
```python
import numpy as np

def portfolio_stats(returns_matrix, weights):
    portfolio_returns = returns_matrix @ weights
    return portfolio_returns.mean(), portfolio_returns.std()

returns_matrix = np.array([
    [0.010, -0.005, 0.020],
    [-0.008, 0.012, 0.015],
    [0.015, 0.002, -0.010],
    [0.003, -0.011, 0.025],
])
weights = np.array([0.4, 0.35, 0.25])

mean_r, vol_r = portfolio_stats(returns_matrix, weights)
print(f"Mean: {mean_r:.4%}, Vol: {vol_r:.4%}")
# Mean: 0.4950%, Vol: 0.1389%
```
Wrapping the `@` matrix multiplication and the two aggregations in one function means any backtest or risk script can call `portfolio_stats` on any returns matrix and weight vector without re-deriving the math each time — the same reusability principle from Lesson 2, now applied to array math.
