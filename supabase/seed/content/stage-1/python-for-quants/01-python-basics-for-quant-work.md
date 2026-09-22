---
title: "Python Basics for Quant Work"
order: 1
est_minutes: 25
---

## Theory

Every quant tool you'll ever build — a backtester, a risk model, a signal generator — is made of the same handful of Python building blocks: variables, numbers, strings, lists, dictionaries, and control flow. Before we touch NumPy or pandas, you need these basics to be reflexive, because you'll be leaning on them constantly, often buried three layers deep inside a function you wrote six months ago at 2am before a desk review.

Let's start with numbers, because prices and returns are numbers, and Python has an easy trap here. Python has `int` (whole numbers) and `float` (decimals). Division with `/` always gives you a float:

```python
price_today = 101.50
price_yesterday = 100.00
simple_return = price_today / price_yesterday - 1
print(simple_return)  # 0.015 -> a 1.5% daily return
```

That's a 1.5% return. Trivial, but this exact line — `today / yesterday - 1` — is the single most-typed line of code on any trading desk. Get comfortable with it.

Strings matter because real market data is messy: ticker symbols, exchange codes, dates as text before you parse them. A few operations you'll use constantly:

```python
ticker = "  aapl "
clean_ticker = ticker.strip().upper()  # "AAPL"
message = f"{clean_ticker} moved {simple_return:.2%} today"
print(message)  # "AAPL moved 1.50% today"
```

The f-string (`f"..."`) is how you'll format almost every piece of output you produce — P&L reports, log lines, alerts. The `:.2%` format spec turns 0.015 into "1.50%" automatically; learn that one now, you'll type it forever.

Now, lists. A list is an ordered, mutable sequence — think of a column of daily closing prices:

```python
closes = [100.00, 101.50, 99.80, 102.30, 103.10]
```

You index from zero: `closes[0]` is 100.00, `closes[-1]` (negative indexing) is the most recent price, 103.10. Slicing gives you a sub-sequence: `closes[1:3]` gives `[101.50, 99.80]`. This is the same slicing syntax you'll later use on NumPy arrays and pandas Series, so internalize it here where the mechanics are simple.

A very common quant pattern is computing something from *pairs* of consecutive elements — like day-over-day returns from a list of closes:

```python
returns = []
for i in range(1, len(closes)):
    r = closes[i] / closes[i - 1] - 1
    returns.append(r)
print(returns)
# [0.015, -0.01675..., 0.02505..., 0.00782...]
```

This loop-and-append pattern is correct, and it's exactly what NumPy and pandas exist to replace with a single vectorized line later — but you need to understand *why* it's slow and clunky before "vectorization" means anything to you. For now, this is honest, readable code.

Dictionaries are your key-value lookup tool — perfect for things like a mapping from ticker to price, or a single trade record:

```python
last_price = {"AAPL": 103.10, "MSFT": 415.20, "NVDA": 118.50}
print(last_price["MSFT"])  # 415.20

trade = {"ticker": "AAPL", "side": "BUY", "qty": 500, "price": 103.10}
notional = trade["qty"] * trade["price"]
print(notional)  # 51550.0
```

You'll use dictionaries constantly to represent one row of data — one trade, one position, one order — before you graduate to representing many rows as a pandas DataFrame.

Control flow — `if`/`elif`/`else` and loops — is how you encode rules. A simple risk check:

```python
position_limit = 10000
current_notional = 9500

if current_notional > position_limit:
    print("BLOCKED: over limit")
elif current_notional > position_limit * 0.9:
    print("WARNING: near limit")
else:
    print("OK")
```

Notice the ordering: check the strictest condition first. This "check the tightest bound first" pattern shows up everywhere in risk code — get it right here and it'll save you from subtle bugs later where a loose check accidentally masks a tight one.

Last piece: booleans and comparisons combine with `and`, `or`, `not` — not `&&`/`||` like some other languages. `current_notional > 0 and current_notional < position_limit` is valid Python; the C-style operators simply don't exist here (you'll meet `&` and `|` again in NumPy/pandas, but they mean something different there — bitwise/elementwise operators, not boolean logic on scalars).

That's genuinely most of what you need before we speed things up with arrays. The mental model to keep: a list of numbers plus a loop can compute anything a quant needs — it's just slow and verbose. Every later lesson is about doing the same computations more concisely and more efficiently, not about doing fundamentally new things.

## Examples

**Example 1 — average return of a small basket**

```python
tickers = ["AAPL", "MSFT", "NVDA"]
daily_returns = [0.012, -0.004, 0.031]

total = 0
for r in daily_returns:
    total += r
average = total / len(daily_returns)
print(f"Basket average return: {average:.2%}")
# Basket average return: 1.30%
```
*Why this matters on a desk:* this is a naive equal-weight basket return — the first thing you compute before building anything fancier like a weighted index.

**Example 2 — flagging a big overnight gap**

```python
prev_close = 187.40
open_price = 195.10
gap = open_price / prev_close - 1
threshold = 0.03

if abs(gap) > threshold:
    print(f"GAP ALERT: {gap:.2%} overnight move")
else:
    print("No significant gap")
# GAP ALERT: 4.11% overnight move
```
*Why this matters on a desk:* gap detection like this feeds pre-market alerting systems that flag names needing attention before the open.

**Example 3 — building a price lookup and computing notional exposure**

```python
positions = {"AAPL": 500, "MSFT": -200, "NVDA": 150}
prices = {"AAPL": 190.20, "MSFT": 410.00, "NVDA": 121.75}

gross_exposure = 0
net_exposure = 0
for ticker, shares in positions.items():
    value = shares * prices[ticker]
    gross_exposure += abs(value)
    net_exposure += value

print(f"Gross: ${gross_exposure:,.2f}")
print(f"Net: ${net_exposure:,.2f}")
# Gross: $195,362.50
# Net: $-1,187.50
```
*Why this matters on a desk:* gross vs. net exposure is a book-level risk number a PM checks multiple times a day.

## Problems

**Problem 1.** Write code that takes a list of daily closing prices `closes = [50.0, 51.2, 50.8, 52.5, 53.1, 52.9]` and prints the single-day return between the first and last price in the list (total period return, not day-by-day).

**Problem 2.** Given `closes` from Problem 1, use a loop to build a list `daily_returns` containing each day-over-day simple return, then print the maximum and minimum daily return.

**Problem 3.** Write a function `pnl(entry_price, exit_price, shares)` that returns the dollar profit or loss of a trade. A positive `shares` value means long, negative means short (so a short position profits when price falls). Test it with a long trade (entry 100, exit 108, shares 200) and a short trade (entry 100, exit 92, shares -150).

**Problem 4.** You have a dictionary of position sizes in dollars: `positions = {"AAPL": 25000, "TSLA": -18000, "GOOG": 12000, "META": -9000}`. Write code that computes gross exposure, net exposure, and the ratio of net to gross (as a percentage), and prints all three.

**Problem 5.** Write a function `classify_move(pct_return)` that takes a return like `0.045` and returns the string `"big up"` if it's above 3%, `"big down"` if it's below -3%, and `"flat"` otherwise. Then use a loop to classify every return in `returns = [0.041, -0.012, -0.038, 0.002, 0.06]` and print each classification.

**Problem 6.** Write a function `sharpe_like_ratio(returns)` that takes a list of daily returns and returns the mean divided by the "spread" of the returns, where spread is defined simply as `max(returns) - min(returns)` (this is a simplified stand-in — you'll compute a real Sharpe ratio once we have NumPy's standard deviation). Test it on `returns = [0.01, -0.005, 0.02, 0.015, -0.01]`.

## Solutions

**Solution 1.**
```python
closes = [50.0, 51.2, 50.8, 52.5, 53.1, 52.9]
period_return = closes[-1] / closes[0] - 1
print(f"Period return: {period_return:.2%}")
# Period return: 5.80%
```
We just need the first element (`closes[0]`) and the last (`closes[-1]`), then apply the standard return formula.

**Solution 2.**
```python
closes = [50.0, 51.2, 50.8, 52.5, 53.1, 52.9]
daily_returns = []
for i in range(1, len(closes)):
    daily_returns.append(closes[i] / closes[i - 1] - 1)

print(daily_returns)
print(f"Max: {max(daily_returns):.2%}, Min: {min(daily_returns):.2%}")
# Max: 3.35%, Min: -0.78%
```
We loop from index 1 onward (there's no "previous day" for index 0), compare each price to the one before it, and use Python's built-in `max`/`min` on the resulting list.

**Solution 3.**
```python
def pnl(entry_price, exit_price, shares):
    return (exit_price - entry_price) * shares

long_pnl = pnl(100, 108, 200)
short_pnl = pnl(100, 92, -150)
print(f"Long P&L: ${long_pnl:,.2f}")
print(f"Short P&L: ${short_pnl:,.2f}")
# Long P&L: $1,600.00
# Short P&L: $1,200.00
```
The formula `(exit - entry) * shares` handles both directions automatically: for a short (`shares` negative), a falling price makes `(exit - entry)` negative, and multiplying two negatives gives a positive P&L — exactly what we want, no separate `if` branch needed.

**Solution 4.**
```python
positions = {"AAPL": 25000, "TSLA": -18000, "GOOG": 12000, "META": -9000}

gross = sum(abs(v) for v in positions.values())
net = sum(positions.values())
ratio = net / gross

print(f"Gross: ${gross:,.0f}")
print(f"Net: ${net:,.0f}")
print(f"Net/Gross: {ratio:.1%}")
# Gross: $64,000
# Net: $10,000
# Net/Gross: 15.6%
```
`sum(...)` with a generator expression is a compact, readable way to total values without writing an explicit loop with an accumulator — worth getting comfortable with early.

**Solution 5.**
```python
def classify_move(pct_return):
    if pct_return > 0.03:
        return "big up"
    elif pct_return < -0.03:
        return "big down"
    else:
        return "flat"

returns = [0.041, -0.012, -0.038, 0.002, 0.06]
for r in returns:
    print(f"{r:.1%} -> {classify_move(r)}")
# 4.1% -> big up
# -1.2% -> flat
# -3.8% -> big down
# 0.2% -> flat
# 6.0% -> big up
```
Checking `> 0.03` before `< -0.03` doesn't actually matter here since the conditions are mutually exclusive, but writing the "up" case first keeps the logic reading top-to-bottom in a natural order.

**Solution 6.**
```python
def sharpe_like_ratio(returns):
    mean_return = sum(returns) / len(returns)
    spread = max(returns) - min(returns)
    return mean_return / spread

returns = [0.01, -0.005, 0.02, 0.015, -0.01]
print(f"{sharpe_like_ratio(returns):.3f}")
# 0.233
```
This is deliberately crude — real risk-adjusted return metrics use standard deviation, not range — but the shape of the calculation (a measure of typical return divided by a measure of dispersion) is the same idea you'll formalize properly once NumPy gives you `std()`.
