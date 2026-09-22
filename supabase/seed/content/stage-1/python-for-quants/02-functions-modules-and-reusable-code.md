---
title: "Functions, Modules, and Writing Reusable Code"
order: 2
est_minutes: 25
---

## Theory

Here's a pattern you'll see on every real desk: someone writes a one-off script to compute a Sharpe ratio for a report, and six months later that same block of code has been copy-pasted into four different notebooks, each with a slightly different bug because someone "fixed something" in only one copy. Functions exist to prevent exactly this. A function is a named, reusable piece of logic — write the calculation once, call it everywhere, fix it once when you find a bug.

The basic shape:

```python
def daily_return(price_today, price_yesterday):
    return price_today / price_yesterday - 1
```

`def` starts the definition, the parentheses hold the inputs (parameters), and `return` sends a value back to whoever called the function. Calling it is just `daily_return(101.5, 100.0)`, which evaluates to `0.015`.

Parameters can have default values, which is enormously useful for quant code where you often want a "usual" setting but occasionally need to override it:

```python
def annualize_return(period_return, periods_per_year=252):
    return (1 + period_return) ** periods_per_year - 1
```

Call `annualize_return(0.001)` and Python assumes 252 trading days. Call `annualize_return(0.02, periods_per_year=12)` when you're annualizing a monthly return instead. This is far safer than writing two separate functions or, worse, remembering to change a magic number by hand every time.

Functions can return more than one value, which Python handles via tuples:

```python
def return_stats(returns):
    avg = sum(returns) / len(returns)
    spread = max(returns) - min(returns)
    return avg, spread

mean_r, spread_r = return_stats([0.01, -0.02, 0.03])
```

This "unpacking" pattern — `a, b = some_function(...)` — is idiomatic Python and shows up constantly once you're returning multiple diagnostics from a single calculation (mean and volatility, best and worst trade, entry and exit signal).

Now, why does this matter for *organizing* a project, not just writing one function? Because as your codebase grows past a handful of functions, you don't want them all crammed into one script. Python lets you split code across files called **modules**. If you have a file `metrics.py` containing your `daily_return` and `annualize_return` functions, any other file in the same folder can do:

```python
import metrics

r = metrics.daily_return(101.5, 100.0)
```

or import specific names directly:

```python
from metrics import daily_return, annualize_return

r = daily_return(101.5, 100.0)
```

This is the mechanism behind essentially every library you'll use — `import numpy as np` and `import pandas as pd` are the exact same idea, just importing code someone else wrote instead of your own `metrics.py`. Understanding modules demystifies imports: a library is just someone else's well-organized functions, bundled up and installable.

A word on docstrings and naming, because "reusable" code has to be *readable* by future-you and by teammates, not just runnable. A docstring is a string literal right after the `def` line that documents what the function does:

```python
def sharpe_ratio(returns, risk_free_rate=0.0, periods_per_year=252):
    """
    Compute the annualized Sharpe ratio of a return series.

    returns: list of periodic returns (e.g. daily)
    risk_free_rate: annualized risk-free rate, default 0
    periods_per_year: trading periods per year, default 252
    """
    excess = [r - risk_free_rate / periods_per_year for r in returns]
    mean_excess = sum(excess) / len(excess)
    variance = sum((x - mean_excess) ** 2 for x in excess) / len(excess)
    std = variance ** 0.5
    return (mean_excess / std) * (periods_per_year ** 0.5)
```

Six months from now, when a teammate calls this function and gets a weird number, the docstring is what saves them from having to reverse-engineer your math. On a desk, undocumented "magic" functions are a liability — someone eventually trusts a number they shouldn't.

Finally, a practical convention worth adopting immediately: keep functions small and focused on **one job**. `sharpe_ratio` computes a Sharpe ratio — it shouldn't also fetch data from a file or print a report. This separation (sometimes called "single responsibility") is what makes functions testable and composable: you can call `sharpe_ratio` from a backtester, a live dashboard, or a unit test, because it doesn't assume anything about where its input came from or what happens to its output. We'll build on this composability heavily once we get to pandas and building actual analysis pipelines.

## Examples

**Example 1 — a reusable position-sizing function**

```python
def position_size(account_equity, risk_pct, entry_price, stop_price):
    """Shares to buy so a stop-out loses exactly risk_pct of equity."""
    risk_per_share = abs(entry_price - stop_price)
    dollar_risk = account_equity * risk_pct
    return int(dollar_risk / risk_per_share)

shares = position_size(100_000, 0.01, entry_price=52.30, stop_price=50.10)
print(shares)
# 454
```
*Why this matters on a desk:* every discretionary and systematic strategy needs a consistent, auditable way to size positions — hardcoding this per-trade invites sizing errors.

**Example 2 — multiple return values for a quick trade summary**

```python
def trade_summary(entry, exit_, shares):
    pnl = (exit_ - entry) * shares
    return_pct = exit_ / entry - 1
    return pnl, return_pct

pnl, ret = trade_summary(100, 109, 300)
print(f"P&L: ${pnl:,.2f}, Return: {ret:.2%}")
# P&L: $2,700.00, Return: 9.00%
```
*Why this matters on a desk:* tuple-unpacking lets one function feed both a dollar P&L column and a percentage-return column in a trade log without duplicating the calculation.

**Example 3 — a small module of reusable metrics called from another file**

```python
# metrics.py
def mean(values):
    return sum(values) / len(values)

def volatility(values):
    m = mean(values)
    variance = sum((v - m) ** 2 for v in values) / len(values)
    return variance ** 0.5
```
```python
# analysis.py
from metrics import mean, volatility

daily_returns = [0.01, -0.008, 0.015, -0.002, 0.006]
print(f"Mean: {mean(daily_returns):.4f}")
print(f"Vol: {volatility(daily_returns):.4f}")
# Mean: 0.0042
# Vol: 0.0083
```
*Why this matters on a desk:* separating pure calculations (`metrics.py`) from the analysis that uses them (`analysis.py`) is exactly how real quant codebases are organized — a shared `metrics` or `utils` module that many strategies import from.

## Problems

**Problem 1.** Write a function `simple_return(price_start, price_end)` that computes the simple percentage return between two prices, and a second function `log_return(price_start, price_end)` that computes the natural-log return (`math.log(price_end / price_start)`). Test both on `price_start=100`, `price_end=110`.

**Problem 2.** Write a function `max_drawdown(closes)` that takes a list of prices and returns the maximum peak-to-trough percentage decline seen so far at any point in the series. (Hint: track the running peak as you iterate, and the worst drawdown from that peak.) Test it on `closes = [100, 105, 102, 98, 101, 95, 99, 103]`.

**Problem 3.** Write a function `kelly_fraction(win_prob, win_loss_ratio)` implementing the Kelly criterion formula `f = win_prob - (1 - win_prob) / win_loss_ratio`, with a default `win_loss_ratio=1.0`. Test it with `win_prob=0.55` at the default ratio, and again with `win_prob=0.45, win_loss_ratio=2.0`.

**Problem 4.** Write a function `trade_stats(pnls)` that takes a list of individual trade P&Ls (positive or negative dollar amounts) and returns a tuple of `(win_rate, avg_win, avg_loss)`, where `avg_loss` is reported as a positive number representing the average magnitude of losing trades. Test it on `pnls = [150, -80, 220, -40, 300, -110, 90]`.

**Problem 5.** Create two functions in your answer: `annualize_return(period_return, periods_per_year=252)` and `annualize_vol(period_vol, periods_per_year=252)`, where return scales as `(1 + r) ** n - 1` and volatility scales as `vol * sqrt(n)`. Use them to annualize a daily return of `0.0008` and a daily volatility of `0.012`.

**Problem 6.** Write a function `describe_series(values)` with a proper docstring that returns a dictionary with keys `"mean"`, `"min"`, `"max"`, and `"range"` describing a list of numbers. Then write a second function `flag_outliers(values, threshold)` that calls `describe_series` internally and returns a list of the values whose absolute distance from the mean exceeds `threshold`. Test on `values = [0.01, 0.02, -0.15, 0.005, 0.03, -0.01]` with `threshold=0.1`.

## Solutions

**Solution 1.**
```python
import math

def simple_return(price_start, price_end):
    return price_end / price_start - 1

def log_return(price_start, price_end):
    return math.log(price_end / price_start)

print(f"{simple_return(100, 110):.4f}")  # 0.1000
print(f"{log_return(100, 110):.4f}")     # 0.0953
```
Simple return and log return are close for small moves but diverge for larger ones — log returns are additive across time, which is why quants often prefer them for multi-period compounding math.

**Solution 2.**
```python
def max_drawdown(closes):
    peak = closes[0]
    worst_dd = 0.0
    for price in closes:
        if price > peak:
            peak = price
        drawdown = price / peak - 1
        if drawdown < worst_dd:
            worst_dd = drawdown
    return worst_dd

closes = [100, 105, 102, 98, 101, 95, 99, 103]
print(f"{max_drawdown(closes):.2%}")
# -9.52%
```
We track the running peak as we scan left-to-right, compute the drawdown from that peak at each point, and keep the most negative one seen — this single-pass approach is the standard way to compute drawdown without needing to look backward repeatedly.

**Solution 3.**
```python
def kelly_fraction(win_prob, win_loss_ratio=1.0):
    return win_prob - (1 - win_prob) / win_loss_ratio

print(f"{kelly_fraction(0.55):.3f}")               # 0.100
print(f"{kelly_fraction(0.45, 2.0):.3f}")          # 0.175
```
Directly translating the formula into code — the default parameter means most callers with an even-money bet can omit `win_loss_ratio` entirely.

**Solution 4.**
```python
def trade_stats(pnls):
    wins = [p for p in pnls if p > 0]
    losses = [p for p in pnls if p < 0]
    win_rate = len(wins) / len(pnls)
    avg_win = sum(wins) / len(wins) if wins else 0.0
    avg_loss = abs(sum(losses) / len(losses)) if losses else 0.0
    return win_rate, avg_win, avg_loss

pnls = [150, -80, 220, -40, 300, -110, 90]
win_rate, avg_win, avg_loss = trade_stats(pnls)
print(f"Win rate: {win_rate:.1%}, Avg win: ${avg_win:.2f}, Avg loss: ${avg_loss:.2f}")
# Win rate: 57.1%, Avg win: $190.00, Avg loss: $76.67
```
List comprehensions (`[p for p in pnls if p > 0]`) split the trades into wins and losses cleanly; the `if wins else 0.0` guards protect against dividing by zero when there are no wins or no losses.

**Solution 5.**
```python
def annualize_return(period_return, periods_per_year=252):
    return (1 + period_return) ** periods_per_year - 1

def annualize_vol(period_vol, periods_per_year=252):
    return period_vol * (periods_per_year ** 0.5)

print(f"{annualize_return(0.0008):.2%}")  # 22.33%
print(f"{annualize_vol(0.012):.2%}")      # 19.05%
```
Return compounds geometrically (hence the exponent), while volatility scales with the square root of time under the standard assumption of independent, identically distributed returns — two different scaling rules that are easy to mix up if you don't keep them in separate, clearly named functions.

**Solution 6.**
```python
def describe_series(values):
    """Return basic descriptive stats for a list of numbers as a dict."""
    mean_val = sum(values) / len(values)
    min_val = min(values)
    max_val = max(values)
    return {
        "mean": mean_val,
        "min": min_val,
        "max": max_val,
        "range": max_val - min_val,
    }

def flag_outliers(values, threshold):
    stats = describe_series(values)
    return [v for v in values if abs(v - stats["mean"]) > threshold]

values = [0.01, 0.02, -0.15, 0.005, 0.03, -0.01]
print(describe_series(values))
print(flag_outliers(values, 0.1))
# {'mean': -0.015833333333333335, 'min': -0.15, 'max': 0.03, 'range': 0.18}
# [-0.15]
```
`flag_outliers` deliberately reuses `describe_series` rather than recomputing the mean itself — this is the composability payoff from Theory: once a calculation lives in one well-named function, other functions can build on it instead of duplicating the logic.
