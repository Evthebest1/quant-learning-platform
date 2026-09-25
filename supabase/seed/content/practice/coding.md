### coding-001 [easy]

Write `returns(prices)` that returns two numpy arrays: the simple returns and the log returns of a price series.

Example: `returns([100, 110, 99])` gives simple `[0.10, -0.10]` and log `[0.09531, -0.10536]`.

#### Solution

**Approach:** divide each price by the previous one; log returns are the differences of log prices.

```python
import numpy as np

def returns(prices):
    p = np.asarray(prices, dtype=float)
    simple = p[1:] / p[:-1] - 1
    log = np.diff(np.log(p))
    return simple, log
```

**Complexity:** O(n). **Pitfall:** simple returns do not add across time (+10% then -10% is a 1% loss); log returns do: their sum here is log(99/100) = -0.01005.

### coding-002 [medium]

Write `ma_strategy_returns(prices, fast, slow)`: go long (position 1) when the `fast`-bar simple moving average is above the `slow`-bar one, otherwise flat (0). The position decided at the close of bar t earns the return from t to t+1. Return the array of strategy returns (length n-1), with 0 while the slow average is undefined.

Example: `ma_strategy_returns([10, 11, 12, 11, 13, 14], 2, 3)` gives `[0, 0, -0.0833, 0.1818, 0]`.

#### Solution

**Approach:** compute both SMAs with a cumulative sum, build positions, then multiply `pos[:-1]` by the next-bar returns.

```python
import numpy as np

def ma_strategy_returns(prices, fast, slow):
    p = np.asarray(prices, dtype=float)
    def sma(k):
        c = np.cumsum(np.insert(p, 0, 0.0))
        out = np.full(len(p), np.nan)
        out[k-1:] = (c[k:] - c[:-k]) / k
        return out
    pos = np.where(sma(fast) > sma(slow), 1.0, 0.0)  # NaN compares False -> flat
    r = p[1:] / p[:-1] - 1
    return pos[:-1] * r
```

**Complexity:** O(n). **Pitfall:** multiplying `pos[1:]` (or `pos`) by the same-bar return uses the close you are reacting to, which is lookahead and makes almost any crossover rule look brilliant.

### coding-003 [easy]

Write `max_drawdown(prices)` returning the largest peak-to-trough decline as a positive fraction.

Example: `max_drawdown([100, 120, 90, 130, 104])` returns `0.25` (from 120 down to 90).

#### Solution

**Approach:** track the running peak with `np.maximum.accumulate` and take the largest fall below it.

```python
import numpy as np

def max_drawdown(prices):
    p = np.asarray(prices, dtype=float)
    peak = np.maximum.accumulate(p)
    return float(np.max(1 - p / peak))
```

**Complexity:** O(n). **Pitfall:** using the global max and global min ignores order: the trough must come after the peak (130 then 90 would not count if 90 came first).

### coding-004 [medium]

A Donchian breakout uses the highest price of the last k bars. Write `rolling_max(x, k)` in O(n) total time (not O(nk)) returning the max of every full window.

Example: `rolling_max([3, 1, 4, 1, 5, 9, 2, 6], 3)` returns `[4, 4, 5, 9, 9, 9]`.

#### Solution

**Approach:** monotonic deque of indices whose values are decreasing; the front is always the window max.

```python
from collections import deque

def rolling_max(x, k):
    dq, out = deque(), []
    for i, v in enumerate(x):
        while dq and x[dq[-1]] <= v:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(x[dq[0]])
    return out
```

**Complexity:** O(n), each index is pushed and popped at most once. **Pitfall:** storing values instead of indices makes it impossible to tell when the front has left the window.

### coding-005 [hard]

Trade sizes arrive one at a time. Implement a class `StreamingMedian` with `add(x)` in O(log n) and `median()` in O(1) that returns the median of everything seen so far.

Example: adding 5, 15, 1, 3 and calling `median()` after each gives `5, 10.0, 5, 4.0`.

#### Solution

**Approach:** two heaps: a max-heap for the lower half (stored negated) and a min-heap for the upper half, with the lower half allowed one extra element.

```python
import heapq

class StreamingMedian:
    def __init__(self):
        self.lo, self.hi = [], []  # lo = max-heap via negation, hi = min-heap
    def add(self, x):
        heapq.heappush(self.lo, -x)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        if len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))
    def median(self):
        if len(self.lo) > len(self.hi):
            return -self.lo[0]
        return (-self.lo[0] + self.hi[0]) / 2
```

**Complexity:** O(log n) per add, O(1) per query, O(n) memory. **Pitfall:** pushing straight into one heap without routing through the other breaks the invariant that every element of `lo` is at most every element of `hi`.

### coding-006 [easy]

Write `sharpe(daily_returns, rf_annual=0.0)` returning the annualized Sharpe ratio, assuming 252 trading days and using the sample standard deviation.

Example: `sharpe([0.01, -0.005, 0.002, 0.007, -0.001])` is about `6.85`.

#### Solution

**Approach:** subtract the daily risk-free rate, divide mean by standard deviation, scale by the square root of 252.

```python
import numpy as np

def sharpe(daily_returns, rf_annual=0.0, periods=252):
    r = np.asarray(daily_returns, dtype=float) - rf_annual / periods
    return float(np.sqrt(periods) * r.mean() / r.std(ddof=1))
```

**Complexity:** O(n). **Pitfall:** numpy's `std` defaults to `ddof=0`; also, five days of data gives a meaningless Sharpe, so never trust one without a sample size next to it.

### coding-007 [medium]

A market buy order walks the ask side of the book. Given `asks` as a list of `(price, size)` sorted from best to worst, write `walk_book(asks, qty)` returning `(filled_qty, avg_price)`; fill as much as the book allows.

Example: `walk_book([(100.0, 200), (100.5, 300), (101.0, 500)], 600)` returns `(600, 100.41667)`: 200 at 100, 300 at 100.5 and 100 at 101.

#### Solution

**Approach:** consume levels in order, taking the smaller of what the level has and what is still needed.

```python
def walk_book(asks, qty):
    filled = cost = 0
    for price, size in asks:
        take = min(size, qty - filled)
        filled += take
        cost += take * price
        if filled == qty:
            break
    return filled, (cost / filled if filled else None)
```

**Complexity:** O(levels touched). **Pitfall:** the average fill (100.417) is what you pay, not the best ask (100.0); the 0.417 difference per share is the price impact your backtest must charge.

### coding-008 [medium]

Write `bootstrap_ci(returns, n_boot=10000, alpha=0.05, seed=0)` that returns a percentile bootstrap confidence interval for the mean daily return. Vectorize it (no Python loop over resamples).

Example: for `[0.012, -0.004, 0.007, 0.001, -0.009, 0.015, 0.003, -0.002]` (mean 0.002875) with seed 0, the 95% interval is about `(-0.00238, 0.00813)`.

#### Solution

**Approach:** draw an `(n_boot, n)` matrix of indices with replacement, take row means, read off the quantiles.

```python
import numpy as np

def bootstrap_ci(returns, n_boot=10_000, alpha=0.05, seed=0):
    r = np.asarray(returns, dtype=float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(r), size=(n_boot, len(r)))
    means = r[idx].mean(axis=1)
    return tuple(np.quantile(means, [alpha / 2, 1 - alpha / 2]))
```

**Complexity:** O(n_boot * n) time and memory. **Pitfall:** resampling single days assumes returns are independent; with autocorrelation or volatility clustering you need a block bootstrap (see coding-041).

### coding-009 [easy]

Write `equity_curve(returns, start=10000)` that turns a list of periodic simple returns into the account value after each period.

Example: `equity_curve([0.10, -0.10, 0.05])` returns `[11000, 9900, 10395]`.

#### Solution

**Approach:** compound with a cumulative product of growth factors.

```python
import numpy as np

def equity_curve(returns, start=10_000):
    return start * np.cumprod(1 + np.asarray(returns, dtype=float))
```

**Complexity:** O(n). **Pitfall:** `start * (1 + np.cumsum(returns))` is simple interest and overstates the result here (10500 instead of 10395).

### coding-010 [hard]

Given daily prices, you may complete at most k round trips (buy then sell, never holding more than one unit). Write `max_profit_k(prices, k)` returning the maximum profit.

Example: `max_profit_k([3, 2, 6, 5, 0, 3], 2)` returns `7` (buy 2 sell 6, buy 0 sell 3); with `k=1` it returns `4`.

#### Solution

**Approach:** DP over states: `buy[j]` is the best cash after the j-th purchase, `sell[j]` after the j-th sale; update both for every price.

```python
def max_profit_k(prices, k):
    buy = [float("-inf")] * (k + 1)
    sell = [0.0] * (k + 1)
    for p in prices:
        for j in range(1, k + 1):
            buy[j] = max(buy[j], sell[j - 1] - p)
            sell[j] = max(sell[j], buy[j] + p)
    return sell[k]
```

**Complexity:** O(nk) time, O(k) memory. **Pitfall:** when k is at least n/2 the constraint never binds, so switch to summing all positive daily changes instead of running the O(nk) loop.

### coding-011 [medium]

For transaction-cost analysis you need the prevailing mid quote at each trade. Given sorted `quote_times`, matching `quote_mids`, and `trade_times`, write `asof_quotes(quote_times, quote_mids, trade_times)` returning the latest mid at or before each trade (None if there is none).

Example: quotes at times `[1, 4, 7]` with mids `[100.0, 100.5, 100.25]` and trades at `[0, 4, 5, 9]` give `[None, 100.5, 100.5, 100.25]`.

#### Solution

**Approach:** binary search each trade time with `bisect_right`; the quote just before the insertion point is the as-of quote.

```python
from bisect import bisect_right

def asof_quotes(quote_times, quote_mids, trade_times):
    out = []
    for t in trade_times:
        i = bisect_right(quote_times, t) - 1
        out.append(quote_mids[i] if i >= 0 else None)
    return out
```

**Complexity:** O(m log n); a merge-style two-pointer is O(m + n) if trades are sorted too. **Pitfall:** with equal timestamps you cannot always tell if the quote came before the trade; use `bisect_left` (strictly earlier) when in doubt, otherwise you may use a quote that reacted to the trade.

### coding-012 [easy]

Prices must sit on a tick grid. Write `to_tick(price, tick, side)` that rounds a bid down and an ask up to the nearest tick, safely under floating point.

Example: `to_tick(100.037, 0.05, "bid")` returns `100.0`, `to_tick(100.037, 0.05, "ask")` returns `100.05`, and `to_tick(100.10, 0.05, "bid")` returns `100.1`.

#### Solution

**Approach:** count ticks, floor or ceil with a tiny tolerance, then round away float noise.

```python
import math

def to_tick(price, tick, side):
    n = price / tick
    n = math.floor(n + 1e-9) if side == "bid" else math.ceil(n - 1e-9)
    return round(n * tick, 10)
```

**Complexity:** O(1). **Pitfall:** `100.10 / 0.05` evaluates to 2001.9999..., so a plain `floor` moves a price that is already on the grid down one tick; production systems store prices as integer ticks to avoid this entirely.

### coding-013 [medium]

Write `mc_call(S0, K, r, sigma, T, n=200000, seed=0)` that prices a European call by Monte Carlo under geometric Brownian motion and returns `(price, standard_error)`.

Example: `mc_call(100, 100, 0.05, 0.2, 1)` gives about `(10.464, 0.033)`; the Black-Scholes value is 10.4506, well inside two standard errors.

#### Solution

**Approach:** sample terminal prices exactly from the lognormal, discount the average payoff, and report std/sqrt(n).

```python
import math
import numpy as np

def mc_call(S0, K, r, sigma, T, n=200_000, seed=0):
    z = np.random.default_rng(seed).standard_normal(n)
    ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * math.sqrt(T) * z)
    pay = math.exp(-r * T) * np.maximum(ST - K, 0)
    return pay.mean(), pay.std(ddof=1) / math.sqrt(n)
```

**Complexity:** O(n); error shrinks like 1/sqrt(n), so 4x the paths only halves it. **Pitfall:** forgetting the `-0.5 * sigma**2` drift term makes the forward price wrong and biases the call upward.

### coding-014 [hard]

Write a daily backtest loop with no lookahead. At each close, the signal is 1 if that close is above the mean of the last `lookback` closes (including it), else 0. The new position is traded at the next open, paying `cost_bps` on the traded fraction of equity. Return the equity curve (start 1.0), marked at each close.

Example: `backtest(opens=[10, 10.5, 11.5, 12, 11.5], closes=[10, 11, 12, 11, 13], lookback=2, cost_bps=0)` returns `[1.0, 1.0, 1.043478, 0.956522, 1.0]`; with `cost_bps=10` the final value is `0.998001`.

#### Solution

**Approach:** for each day t, first apply the overnight move to the old position, then trade at the open using only closes up to t-1, then apply the open-to-close move.

```python
import numpy as np

def backtest(opens, closes, lookback=2, cost_bps=10.0):
    pos, equity, curve = 0.0, 1.0, [1.0]
    for t in range(1, len(closes)):
        equity *= 1 + pos * (opens[t] / closes[t-1] - 1)       # overnight, old position
        target = 0.0
        if t >= lookback:
            target = float(closes[t-1] > np.mean(closes[t-lookback:t]))
        equity *= 1 - abs(target - pos) * cost_bps / 1e4        # trade at the open
        pos = target
        equity *= 1 + pos * (closes[t] / opens[t] - 1)          # intraday, new position
        curve.append(round(equity, 6))
    return curve
```

**Complexity:** O(n * lookback). **Pitfall:** slicing `closes[t-lookback+1:t+1]` looks harmless but lets today's close decide a trade executed at today's open, which is impossible in live trading.

### coding-015 [medium]

For each day, the price span is the number of consecutive days ending today (including today) on which the price was less than or equal to today's. Write `span(prices)` in O(n).

Example: `span([100, 80, 60, 70, 60, 75, 85])` returns `[1, 1, 1, 2, 1, 4, 6]`.

#### Solution

**Approach:** keep a stack of indices with strictly decreasing prices; pop everything at or below today, and the span reaches back to the new stack top.

```python
def span(prices):
    stack, out = [], []
    for i, p in enumerate(prices):
        while stack and prices[stack[-1]] <= p:
            stack.pop()
        out.append(i - stack[-1] if stack else i + 1)
        stack.append(i)
    return out
```

**Complexity:** O(n) amortized. **Pitfall:** the naive backward scan from each day is O(n²) and times out on a year of tick data.
