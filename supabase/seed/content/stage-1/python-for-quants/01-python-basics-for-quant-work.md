---
title: "Python Basics for Quant Work"
order: 1
est_minutes: 25
---

## Theory

Every quant tool you'll build — a backtester, a risk model, a signal generator — is made of the same small set of Python building blocks: variables, numbers, strings, lists, dictionaries, and control flow. Before touching NumPy or pandas, these need to become reflexive, because you'll lean on them constantly, often three layers deep inside a function you wrote six months ago before a desk review. We'll go through each piece one at a time, building up from the plainest possible idea to the code you'll actually type.

**Numbers, one type at a time.** Python has two kinds of numbers you'll use constantly: `int` (a whole number, like `5` or `-3`, with no decimal point) and `float` (a number with a decimal component, like `5.0` or `101.50`). Prices and returns are always floats, because prices move in fractions of a dollar. The one trap worth knowing up front: in Python, dividing with `/` *always* produces a float, even if both numbers happen to be whole — so `100 / 100` gives you `1.0`, not `1`.

That matters because the single most common calculation on a trading desk is a *return*: how much a price changed, expressed as a fraction. In words, before any code: take today's price, divide by yesterday's price, and subtract 1. Dividing gives you "how many times bigger today's price is" (e.g. `1.015` means today is 1.5% bigger); subtracting 1 converts that into "how much bigger," which is the number you actually want to report.

```python
price_today = 101.50
price_yesterday = 100.00
simple_return = price_today / price_yesterday - 1
print(simple_return)  # 0.015 -> a 1.5% daily return
```

That's a 1.5% return. This exact line — `today / yesterday - 1` — is the single most-typed line of code on any trading desk. Get comfortable with it before moving on.

**Strings, built up piece by piece.** A string is just text — a ticker symbol, an exchange code, a date before you've parsed it into a real date object. Real market data arrives messy, so you'll clean strings constantly. Two methods you'll use on almost every string you touch: `.strip()` removes whitespace from the ends, and `.upper()` converts to uppercase. You can chain them, running one right after the other:

```python
ticker = "  aapl "
clean_ticker = ticker.strip().upper()  # "AAPL"
```

Once you have clean values, you'll usually want to combine them into a readable message. An f-string — written `f"..."` — lets you drop a variable directly into a string by wrapping it in curly braces:

```python
message = f"{clean_ticker} moved {simple_return:.2%} today"
print(message)  # "AAPL moved 1.50% today"
```

The `:.2%` part is a *format spec* — a mini-instruction telling Python "treat this number as a percentage, with 2 decimal places." It's what turns the raw number `0.015` into the readable string `"1.50%"`. You'll type `:.2%` and its cousins so often in P&L reports and log lines that it's worth memorizing now.

**Lists: an ordered sequence you can index into.** A list is Python's basic container for an ordered, mutable sequence of values — think of a column of daily closing prices, in order:

```python
closes = [100.00, 101.50, 99.80, 102.30, 103.10]
```

*Indexing* means picking out one element by its position. Python counts positions starting at 0, so `closes[0]` is the first price, `100.00`. Negative indices count from the end, so `closes[-1]` is the most recent price, `103.10` — extremely useful when you don't know or care how long the list is, only that you want "the latest one."

*Slicing* means pulling out a sub-sequence rather than a single value, using `start:stop`. `closes[1:3]` gives you `[101.50, 99.80]` — starting at index 1, stopping *before* index 3. This is the same slicing syntax you'll use later on NumPy arrays and pandas Series, so it's worth getting comfortable with the mechanics here, where there's nothing else going on to confuse you.

Now that you can index and slice, here's a genuinely common quant task: turning a list of prices into a list of day-over-day returns. Walking through it as explicit steps:

**Step 1:** You need, for every day except the first, that day's price and the previous day's price. There's no "previous day" for the very first price, so the loop starts at index 1, not index 0.

**Step 2:** For each index `i` from 1 onward, apply the same return formula from above: `closes[i] / closes[i - 1] - 1`.

**Step 3:** Collect each computed return into a new, empty list as you go, using `.append()`.

```python
returns = []
for i in range(1, len(closes)):
    r = closes[i] / closes[i - 1] - 1
    returns.append(r)
print(returns)
# [0.015, -0.01675..., 0.02505..., 0.00782...]
```

This loop-and-append pattern is correct and readable, and it's exactly what NumPy and pandas exist to replace with a single vectorized line later. But "vectorization" won't mean anything to you as a shortcut until you've felt, hands-on, what the loop version is actually doing — so sit with this version first.

**Dictionaries: looking things up by name instead of by position.** A list is great when order matters and you access things by position; a dictionary is for when you want to look things up by a meaningful key instead, like a ticker symbol:

```python
last_price = {"AAPL": 103.10, "MSFT": 415.20, "NVDA": 118.50}
print(last_price["MSFT"])  # 415.20
```

A dictionary can also represent a single structured record — one trade, one position — where each key names a different field:

```python
trade = {"ticker": "AAPL", "side": "BUY", "qty": 500, "price": 103.10}
notional = trade["qty"] * trade["price"]
print(notional)  # 51550.0
```

You'll use dictionaries constantly to represent one row of data — one trade, one order — before you graduate to representing *many* rows at once as a pandas DataFrame.

**Control flow: encoding a rule as a decision.** `if`, `elif` ("else if"), and `else` let your code make different choices depending on a condition. A simple risk check, built up step by step:

**Step 1:** Decide the strictest condition — the one that should block everything else — and check it first: is the position over the hard limit?

**Step 2:** If not, check a looser condition: is it getting close to the limit?

**Step 3:** If neither, everything's fine.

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

Why check the strictest condition first? If you reversed the order and checked the "near limit" warning before the hard "over limit" block, an over-limit position would technically satisfy both conditions — and Python stops at the *first* one that matches, so it would silently print a mere warning for something that should have been blocked. This "check the tightest bound first" pattern shows up everywhere in risk code; getting it right here saves you from that exact class of bug later.

**Booleans and comparisons.** Conditions like `current_notional > position_limit` evaluate to `True` or `False` — Python's boolean type. To combine multiple conditions, Python uses the words `and`, `or`, and `not`, not the `&&`/`||` symbols you may have seen in other languages:

```python
current_notional > 0 and current_notional < position_limit
```

Hold onto that detail: you'll meet `&` and `|` again once you reach NumPy and pandas, but there they mean something different (an elementwise operation applied across a whole array), not boolean logic on a single value — a distinction that trips people up if you don't flag it now.

That's most of what you need before we speed things up with arrays. The mental model to keep: a list of numbers plus a loop can compute anything a quant needs — it's just slow and verbose. Every lesson from here on is about doing the same computations more concisely and more efficiently, not about doing fundamentally new things.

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
# Net: $31,362.50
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
# 0.200
```
This is deliberately crude — real risk-adjusted return metrics use standard deviation, not range — but the shape of the calculation (a measure of typical return divided by a measure of dispersion) is the same idea you'll formalize properly once NumPy gives you `std()`.
