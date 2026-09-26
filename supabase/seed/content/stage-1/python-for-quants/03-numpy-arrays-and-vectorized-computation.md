---
title: "NumPy Arrays and Vectorized Computation"
order: 3
est_minutes: 30
---

## Theory

**Where we left off, and the problem to solve.** Go back to Lesson 1's return-loop:

```python
returns = []
for i in range(1, len(closes)):
    returns.append(closes[i] / closes[i - 1] - 1)
```

This works, but it's slow at real scale and it's more code than the underlying idea deserves — the idea is just "divide each price by the one before it." NumPy exists to fix both problems at once.

**The core idea, in words before code.** NumPy's central object is the **array** (formally an `ndarray`) — a grid of numbers, all of the same type, stored so that math can run over the whole grid at once instead of one element at a time. The key word is **vectorized**: instead of writing a loop that repeats an operation once per element, you write the operation *once*, and NumPy applies it to every element for you, internally, without you writing the loop yourself.

```python
import numpy as np

closes = np.array([100.0, 101.5, 99.8, 102.3, 103.1])
returns = closes[1:] / closes[:-1] - 1
print(returns)
# [ 0.015      -0.01674877  0.0250501   0.00782014]
```

That one line replaces the entire loop. It's worth pausing on *why* it works, rather than just trusting it: `closes[1:]` means "every price except the first" (start at index 1, go to the end), and `closes[:-1]` means "every price except the last" (start at the beginning, stop before the last one). Lined up side by side, position by position, `closes[1:]`'s first entry is "today" and `closes[:-1]`'s first entry is "yesterday" for that same today — so dividing the two arrays elementwise gives you every day-over-day return, all at once, in the same order as the loop version.

This isn't just shorter to type. Under the hood, NumPy runs that division in compiled C code over a contiguous block of memory, which is dramatically faster than a Python-level loop once you're working with thousands or millions of prices — exactly the volumes you hit with tick data or multi-year daily histories across hundreds of tickers. We'll make that speed difference concrete with real numbers at the end of this lesson.

**The mental shift.** Stop thinking "loop over each element and do X." Start thinking "what single operation, applied to the whole array at once, produces what I want?" The rest of this lesson is a tour of the core moves that make that shift possible.

**Elementwise arithmetic and broadcasting.** "Elementwise" means an operation applies position-by-position between two arrays of the same shape: `+`, `-`, `*`, `/`, `**` all work this way.

```python
prices = np.array([100.0, 102.0, 98.0])
shares = np.array([10, -5, 20])
position_values = prices * shares          # elementwise: each price times its own share count
```

But what if one side is just a single number, not a whole array? NumPy handles that too, via **broadcasting** — stretching the single number across every position automatically, as if it had been repeated to match:

```python
scaled_prices = prices * 1.02              # every price scaled by the same 2%
```

**Boolean masking, built up step by step.** This is the vectorized replacement for an `if` check inside a loop, and it's worth seeing in two stages rather than one.

**Step 1:** A comparison on an array doesn't give you one `True`/`False` — it gives you a whole new array of `True`/`False` values, one per element:

```python
returns = np.array([0.02, -0.05, 0.01, -0.08, 0.03])
returns < -0.03
# array([False,  True, False,  True, False])
```

**Step 2:** You can use that boolean array to *index* the original array, which pulls out only the positions where the mask is `True`:

```python
big_losses = returns[returns < -0.03]
print(big_losses)
# [-0.05 -0.08]
```

This masking pattern — comparison, then index with the result — is how you'll filter for outlier days, breached risk limits, or any conditional subset, without ever writing an `if` inside a loop.

**Aggregation: collapsing an array to a summary number.** An **aggregation** function takes a whole array and reduces it to fewer numbers — often just one. NumPy ships the common ones built in: `np.mean`, `np.std`, `np.sum`, `np.min`, `np.max`, `np.median`.

```python
print(np.mean(returns))    # -0.014
print(np.std(returns))     # 0.0432...
```

Two aggregations are worth learning separately because they *don't* collapse to a single number — they keep a running record instead. `np.cumsum` gives you a running total at each position: the value at position 3 is the sum of everything up through position 3. That shape is exactly what you need for a cumulative P&L line. `np.cumprod` does the same but multiplicatively, which is exactly what compounding is:

```python
print(np.cumsum(returns))  # [ 0.02 -0.03 -0.02 -0.1  -0.07]
equity_curve = 100 * np.cumprod(1 + returns)
```

**2D arrays: a grid of rows and columns.** So far every array has been a single row. NumPy arrays can also be two-dimensional — a genuine grid, useful for holding, say, several tickers' daily returns at once, with each column one ticker:

```python
returns_matrix = np.array([
    [0.01, -0.02, 0.005],   # day 1: AAPL, MSFT, NVDA
    [0.02,  0.01, -0.010],  # day 2
    [-0.01, 0.03,  0.020],  # day 3
])
print(returns_matrix.shape)          # (3, 3) -> 3 days, 3 tickers
```

Aggregating a 2D array raises a new question that trips up almost everyone the first time: mean *across what*? The `axis` argument answers it. NumPy calls "collapse straight down each column" `axis=0`, and "collapse straight across each row" `axis=1`:

```python
print(returns_matrix.mean(axis=0))   # mean return per ticker (down each column)
print(returns_matrix.mean(axis=1))   # mean return per day (across each row)
```

![Grid of the returns matrix with a blue arrow collapsing down each column for axis=0 and an orange arrow collapsing across each row for axis=1](/diagrams/stage-1/python-for-quants/03-axis-aggregation.svg)

Match the arrows to the code above: `axis=0` collapses in the direction of the blue arrow (down a column, one result per ticker); `axis=1` collapses in the direction of the orange arrow (across a row, one result per day). A trick that helps it stick: axis 0 is "the direction you'd walk down the rows," so aggregating along axis 0 gives you one summary value per column.

**Dtype: why the grid has to be uniform.** Every NumPy array has a single **dtype** — one data type shared by every element (`float64`, `int64`, `bool`, and so on) — unlike a Python list, which can freely mix an `int`, a `float`, and a string in the same list. This uniformity is exactly what makes vectorized math fast: NumPy doesn't need to check each element's type separately. But it also means you need to be deliberate. Mixing `int` and `float` in arithmetic works fine and produces a `float` result. Accidentally loading a column as text (extremely common with messy CSVs) will silently break your math or throw a confusing error, because NumPy will treat the whole column as one uniform text dtype rather than numbers. We'll deal with that head-on in the data cleaning lesson.

**The speed difference, made concrete.** Computing returns and volatility for 500 tickers across 10 years of daily data — roughly 1.25 million data points — with a Python loop can take several seconds; the vectorized NumPy equivalent takes milliseconds. That gap only grows as your universe and history grow, and it's the practical difference between a backtest that runs in a coffee break versus one you kick off before lunch.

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
