---
title: "Coding Drills"
order: 7
est_minutes: 30
---

## Theory

Most quant roles include a coding test: short problems, often timed, in Python or C++. The problems are rarely exotic. They reward clean loops, the right data structure, and correct handling of edge cases. This drill set uses plain Python (no pandas) so you practise the logic itself; see Python for Quants for the language basics.

### Step 1: Restate the problem and pin down edge cases

Before typing, say in one sentence what goes in and what comes out, then list edge cases: an empty list, a single element, all values equal, all decreasing, negative numbers. Many failed coding tests are correct algorithms that crash on an empty input.

### Step 2: Start with the simple correct solution

Write the obvious version first, even if it's slow. A correct $O(n^2)$ solution beats a broken $O(n)$ one. **Big-O notation** describes how running time grows with input size $n$: $O(n)$ means "proportional to $n$", $O(n^2)$ means "proportional to $n$ squared" — for a million prices, the difference between a millisecond and many minutes.

### Step 3: Improve with a running state

Most array problems in finance become $O(n)$ by carrying a small **running state** through one loop: a running maximum (for drawdowns), a running minimum (for best buy price), a running sum (for moving averages), a counter (for streaks). Ask: "What do I need to remember about the past to process the next element?"

### Step 4: Use the right built-in structure

- A **dict** maps keys to values with fast lookup: counting, grouping, order-book price levels.
- `collections.Counter` counts things in one line.
- A **set** answers "have I seen this?" quickly.
- `zip(xs, xs[1:])` pairs each element with the next — perfect for returns and changes.

### Step 5: Test with a tiny hand-checked input

Run your function on an input small enough to solve by hand, including one edge case. If you can, print intermediate state. In interviews, walking through a small example out loud is expected and often catches bugs before the interviewer does.

### Step 6: Finance-specific traps

- Returns compound: total return is the product of $(1 + r_t)$ minus 1, not the sum of returns.
- Off-by-one errors: $n$ prices give $n - 1$ returns.
- Division by zero: a zero price, a zero volume, or an empty window.
- Floating-point: compare floats with a tolerance, and round only for display.

### Step 7: Know what built-ins cost

A hidden quadratic is the most common reason a "correct" solution times out. Checking `x in some_list` scans the whole list, so it is $O(n)$; doing it inside a loop over $n$ items is $O(n^2)$. The same check on a **set** or dict key is $O(1)$ on average. Sorting costs $O(n \log n)$, which is fine once but wasteful inside a loop. Slicing like `xs[i:j]` copies the slice, so re-slicing a window every step is $O(nk)$ for windows of size $k$.

A quick worked number: for $n = 100{,}000$ items, an $O(n^2)$ loop does about $10^{10}$ steps — minutes to hours in Python — while $O(n)$ does $10^5$ steps, a fraction of a second. When you finish a solution, say its time and memory complexity out loud; interviewers expect it.

## Examples

### Example 1: Compounding versus summing

```python
returns = [0.02, -0.01, 0.03, -0.02]

growth = 1.0
for r in returns:
    growth *= 1 + r
print(f"total return: {growth - 1:.4%}")
print(f"sum of returns: {sum(returns):.4%}")
```

```
total return: 1.9292%
sum of returns: 2.0000%
```

The sum overstates the compounded return — the gap grows with volatility.

### Example 2: Counting with Counter

```python
from collections import Counter

trades = ["AAPL", "MSFT", "AAPL", "TSLA", "AAPL", "MSFT"]
counts = Counter(trades)
print(counts.most_common(2))
```

```
[('AAPL', 3), ('MSFT', 2)]
```

### Example 3: Pairing neighbours with zip

```python
prices = [100, 102, 101, 105, 107]
rets = [b / a - 1 for a, b in zip(prices, prices[1:])]
print([round(r, 4) for r in rets])
```

```
[0.02, -0.0098, 0.0396, 0.019]
```

Five prices give four returns — no index arithmetic needed.

## Problems

**Problem 1.** You receive a list of resting limit orders as `(side, price, quantity)` tuples, where side is `"B"` (bid) or `"S"` (ask). Write `top_of_book(orders)` returning the best bid and best ask, each with the total quantity resting at that price. Test it on `[("B", 99.9, 300), ("S", 100.1, 200), ("B", 100.0, 100), ("S", 100.2, 500), ("B", 100.0, 250), ("S", 100.1, 150)]`.

**Problem 2.** Write `longest_up_streak(prices)` returning the length of the longest run of consecutive strictly increasing price changes. For `[10, 11, 12, 11, 12, 13, 14, 13]` it should return 3.

**Problem 3.** Write `annualized_vol(prices)` that computes log returns from a list of daily prices, takes their sample standard deviation, and annualizes with $\sqrt{252}$. Test it on `[100, 101, 99.5, 100.5, 102, 101]`.

**Problem 4.** Given a list of fills as `(signed_quantity, price)` — positive for buys, negative for sells — and the last market price, write `pnl(fills, last_price)` returning the final position and the total P&L (realized plus unrealized). Test it on `[(100, 50.0), (-40, 51.0), (60, 49.5), (-20, 52.0)]` with last price 51.5.

**Problem 5.** Write `vwap(fills)` that takes a list of `(price, quantity)` fills and returns the volume-weighted average price. Test it on `[(100.0, 200), (100.5, 300), (99.8, 500)]`.

**Problem 6.** Compute the exact probability that 10 fair coin flips contain a run of at least 4 consecutive heads, by enumerating all $2^{10}$ sequences, and check it with a seeded simulation.

## Solutions

**Solution 1.** Aggregate quantity per price level in one dict per side, then take the highest bid and the lowest ask.

```python
def top_of_book(orders):
    bids, asks = {}, {}
    for side, price, qty in orders:
        book = bids if side == "B" else asks
        book[price] = book.get(price, 0) + qty
    best_bid = max(bids) if bids else None
    best_ask = min(asks) if asks else None
    return (best_bid, bids.get(best_bid)), (best_ask, asks.get(best_ask))

orders = [("B", 99.9, 300), ("S", 100.1, 200), ("B", 100.0, 100),
          ("S", 100.2, 500), ("B", 100.0, 250), ("S", 100.1, 150)]
print(top_of_book(orders))
```

```
((100.0, 350), (100.1, 350))
```

The best bid is 100.0 with $100 + 250 = 350$ resting; the best ask is 100.1 with $200 + 150 = 350$. The dict makes each order $O(1)$ to add. An empty side returns `None` instead of crashing.

**Solution 2.** Keep the current run length; reset it to 0 on any non-increase.

```python
def longest_up_streak(prices):
    best = run = 0
    for a, b in zip(prices, prices[1:]):
        run = run + 1 if b > a else 0
        best = max(best, run)
    return best

print(longest_up_streak([10, 11, 12, 11, 12, 13, 14, 13]))
```

```
3
```

The run 11 → 12 → 13 → 14 has three consecutive up-moves. An empty or single-element list correctly returns 0, because `zip` produces no pairs.

**Solution 3.** Log returns, sample variance with $n - 1$, then scale by $\sqrt{252}$.

```python
import math

def annualized_vol(prices, periods_per_year=252):
    rets = [math.log(b / a) for a, b in zip(prices, prices[1:])]
    n = len(rets)
    mean = sum(rets) / n
    var = sum((r - mean) ** 2 for r in rets) / (n - 1)
    return math.sqrt(var) * math.sqrt(periods_per_year)

print(round(annualized_vol([100, 101, 99.5, 100.5, 102, 101]), 4))
```

```
0.2129
```

Six prices give five returns (about +1.0%, −1.5%, +1.0%, +1.5%, −1.0%), with daily standard deviation about 1.34%, so annualized volatility is about 21.3%. A list with fewer than three prices should raise an error, since the sample variance needs at least two returns.

**Solution 4.** Track position and cash: a buy of $q$ at price $p$ adds $q$ to the position and subtracts $qp$ from cash. At the end, P&L is cash plus the position valued at the last price.

```python
def pnl(fills, last_price):
    position = 0
    cash = 0.0
    for qty, price in fills:
        position += qty
        cash -= qty * price
    return position, cash + position * last_price

fills = [(100, 50.0), (-40, 51.0), (60, 49.5), (-20, 52.0)]
print(pnl(fills, 51.5))
```

```
(100, 260.0)
```

Cash: $-5000 + 2040 - 2970 + 1040 = -4890$. Final position $100 - 40 + 60 - 20 = 100$ shares, worth $100 \times 51.5 = 5150$. P&L: $5150 - 4890 = 260$. This cash-plus-mark approach avoids tracking average cost for realized and unrealized parts separately.

**Solution 5.** VWAP is total traded value divided by total quantity.

```python
def vwap(fills):
    notional = sum(price * qty for price, qty in fills)
    volume = sum(qty for _, qty in fills)
    return notional / volume

print(round(vwap([(100.0, 200), (100.5, 300), (99.8, 500)]), 4))
```

```
100.05
```

Check: $(20000 + 30150 + 49900) / 1000 = 100050 / 1000 = 100.05$. An empty list would divide by zero; a real implementation should raise a clear error for that case.

**Solution 6.** One helper checks a sequence for a run of length 4 using a running counter; use it for both enumeration and simulation.

```python
import random
from itertools import product

def has_run(flips, k=4):
    run = 0
    for f in flips:
        run = run + 1 if f else 0
        if run >= k:
            return True
    return False

exact = sum(has_run(t) for t in product((0, 1), repeat=10)) / 2**10

random.seed(3)
n = 100_000
sim = sum(has_run([random.random() < 0.5 for _ in range(10)]) for _ in range(n)) / n
print(f"exact: {exact:.4f}   simulated: {sim:.4f}")
```

```
exact: 0.2451   simulated: 0.2457
```

Exactly 251 of the 1,024 sequences contain a run of four heads, so the probability is $251/1024 \approx 0.245$ — higher than many people guess. The simulation's standard error is about $\sqrt{0.245 \times 0.755 / 100000} \approx 0.0014$, so the 0.0006 gap is noise.
