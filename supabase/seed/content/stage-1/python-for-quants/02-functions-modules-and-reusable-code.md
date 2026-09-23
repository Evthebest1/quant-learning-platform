---
title: "Functions, Modules, and Writing Reusable Code"
order: 2
est_minutes: 25
---

## Theory

**Why functions exist, told through a scenario.** Picture this: someone on the desk writes a quick script to compute a Sharpe ratio for a report. Six months later, that same block of code has been copy-pasted into four different notebooks — and along the way, someone "fixed a bug" in only one of the four copies. Now four versions of "the same" calculation quietly disagree with each other, and nobody notices until numbers stop matching. A **function** is Python's tool for preventing exactly this: a named, reusable piece of logic that you write once and call everywhere, so that fixing a bug means fixing it in exactly one place.

**Step 1: define it.** Here's the smallest possible function — turning the return formula from Lesson 1 into something reusable:

```python
def daily_return(price_today, price_yesterday):
    return price_today / price_yesterday - 1
```

Three parts to notice individually. `def` starts the definition and names the function (`daily_return`). The parentheses list its **parameters** — the inputs it needs, here `price_today` and `price_yesterday`. `return` is the keyword that sends a value back out to whoever called the function; without it, the function would run but hand nothing back.

**Step 2: call it.** Defining a function does nothing by itself — it just teaches Python the recipe. To actually run it, you *call* it by name with real values in place of the parameters:

```python
daily_return(101.5, 100.0)  # evaluates to 0.015
```

**Default parameter values — one "usual" setting, overridable.** Often a function has a value that's almost always the same but occasionally needs to change. Python lets you give a parameter a **default value** — a value it uses automatically if the caller doesn't supply one:

```python
def annualize_return(period_return, periods_per_year=252):
    return (1 + period_return) ** periods_per_year - 1
```

Call `annualize_return(0.001)` and Python assumes 252 trading days, since you didn't say otherwise. Call `annualize_return(0.02, periods_per_year=12)` when you're annualizing a monthly return instead. Why does this matter beyond convenience? Because the alternative — writing two separate functions, or remembering to hand-edit a hardcoded `252` every time you need something different — is exactly the kind of manual step a busy desk eventually forgets, producing a silently wrong annualized number.

**Returning more than one value.** Sometimes a single calculation naturally produces several results at once — say, a return series' average *and* its spread. Python lets a function return multiple values by separating them with commas, which bundles them into a **tuple** (an ordered, fixed group of values):

```python
def return_stats(returns):
    avg = sum(returns) / len(returns)
    spread = max(returns) - min(returns)
    return avg, spread
```

To use both values, you *unpack* the tuple into two named variables in one line:

```python
mean_r, spread_r = return_stats([0.01, -0.02, 0.03])
```

This `a, b = some_function(...)` pattern is idiomatic Python, and you'll reach for it constantly once you're returning multiple diagnostics from one calculation — mean and volatility, best and worst trade, entry and exit signal.

**Modules: splitting code across files, one step at a time.** As your codebase grows past a handful of functions, cramming them all into one script becomes unmanageable. Python's answer is the **module** — any `.py` file is automatically a module, and its functions become available to other files. Concretely:

**Step 1:** Put your reusable functions in their own file — say, `metrics.py` — containing `daily_return` and `annualize_return`.

**Step 2:** From a different file in the same folder, bring that file's functions into scope with `import`:

```python
import metrics

r = metrics.daily_return(101.5, 100.0)
```

**Step 3 (an alternative to Step 2):** If you'd rather not prefix every call with `metrics.`, import specific names directly:

```python
from metrics import daily_return, annualize_return

r = daily_return(101.5, 100.0)
```

Why does this matter beyond your own files? Because this is the *exact* mechanism behind every library you'll ever use — `import numpy as np` and `import pandas as pd` are doing precisely what `import metrics` does above, just importing code someone else wrote instead of your own. Once you understand modules, "a library" stops being a mysterious black box and becomes simply someone else's well-organized functions, bundled up and made installable.

**Docstrings: writing for future-you.** "Reusable" only helps if the code is also *readable* — by a teammate, or by you in six months with no memory of why you wrote it this way. A **docstring** is a string placed immediately after the `def` line, describing what the function does, its inputs, and what it returns:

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

What would go wrong without it? Six months from now, a teammate calls this function, gets a weird number, and has no way to check whether they misunderstood an input — so they either guess or reverse-engineer your math line by line. On a desk, an undocumented "magic" function is a liability: someone eventually trusts a number they shouldn't have.

**One job per function.** A last, practical convention: keep each function focused on doing exactly **one job**. `sharpe_ratio` computes a Sharpe ratio — it shouldn't also fetch data from a file or print a report. This is sometimes called the "single responsibility" principle, and the payoff is concrete: a function that does only one thing can be called from a backtester, a live dashboard, or a test, because it never assumes anything about where its input came from or what happens to its output afterward. We'll lean on this composability heavily once we reach pandas and start building real analysis pipelines.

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
