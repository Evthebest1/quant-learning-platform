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

### coding-016 [easy]

Write `rolling_mean_std(x, k)` returning two arrays (mean, std) of every full k-window, vectorized (no Python loop over windows).

Example: `rolling_mean_std([1, 2, 3, 4, 5, 6], 3)` gives means `[2, 3, 4, 5]` and stds `[0.8165, 0.8165, 0.8165, 0.8165]`.

#### Solution

**Approach:** cumulative sums of x and x-squared give windowed mean and variance in O(1) per window.

```python
import numpy as np

def rolling_mean_std(x, k):
    x = np.asarray(x, dtype=float)
    c = np.cumsum(np.insert(x, 0, 0.0))
    c2 = np.cumsum(np.insert(x**2, 0, 0.0))
    mean = (c[k:] - c[:-k]) / k
    var = (c2[k:] - c2[:-k]) / k - mean**2
    return mean, np.sqrt(np.maximum(var, 0))
```

**Complexity:** O(n). **Pitfall:** `mean**2` can exceed `E[x^2]` by a hair of floating-point error and make `var` slightly negative; clip with `np.maximum(var, 0)` before the square root.

### coding-017 [medium]

Write `ewma(prices, span)`, the exponentially weighted moving average using the standard `alpha = 2 / (span + 1)` smoothing.

Example: `ewma([10, 11, 12, 11, 13], 3)` returns `[10, 10.5, 11.25, 11.125, 12.0625]`.

#### Solution

**Approach:** each point blends the new price with the previous EWMA output; pandas' `.ewm(span=).mean()` does the same thing if you don't need a hand-rolled version.

```python
import numpy as np

def ewma(prices, span):
    p = np.asarray(prices, dtype=float)
    alpha = 2 / (span + 1)
    out = np.empty_like(p)
    out[0] = p[0]
    for i in range(1, len(p)):
        out[i] = alpha * p[i] + (1 - alpha) * out[i-1]
    return out
```

**Complexity:** O(n), sequential (each term depends on the last, so it doesn't vectorize like a plain rolling window). **Pitfall:** seeding `out[0]` with the first price (rather than a longer warm-up average) means early EWMA values are noisier than later ones — don't trust the first `span` or so points.

### coding-018 [easy]

Write `vwap(prices, volumes)`, the volume-weighted average price of a set of trades.

Example: `vwap([100, 101, 99], [200, 100, 300])` returns `99.6667`.

#### Solution

**Approach:** weight each price by its volume and normalize by total volume.

```python
import numpy as np

def vwap(prices, volumes):
    p = np.asarray(prices, dtype=float)
    v = np.asarray(volumes, dtype=float)
    return float(np.sum(p * v) / np.sum(v))
```

**Complexity:** O(n). **Pitfall:** `np.mean(prices)` (unweighted, 100.0 here) is a different, less meaningful number — it ignores that the 99 print carried 300 shares of the 600 total.

### coding-019 [medium]

Write `vwap_bands(prices, volumes, n_std=2)` returning `(vwap, lower, upper)`, where the band width is `n_std` volume-weighted standard deviations of price around VWAP.

Example: `vwap_bands([100, 101, 99, 103], [200, 100, 300, 50], n_std=1)` returns about `(99.923, 98.782, 101.064)`.

#### Solution

**Approach:** VWAP is the volume-weighted mean; the volume-weighted variance replaces `1/n` with `v/sum(v)` in the usual variance formula.

```python
import math
import numpy as np

def vwap_bands(prices, volumes, n_std=2):
    p = np.asarray(prices, dtype=float)
    v = np.asarray(volumes, dtype=float)
    vw = np.sum(p * v) / np.sum(v)
    var = np.sum(v * (p - vw) ** 2) / np.sum(v)
    sd = math.sqrt(var)
    return vw, vw - n_std * sd, vw + n_std * sd
```

**Complexity:** O(n). **Pitfall:** using the plain (unweighted) standard deviation of prices overweights small, illiquid prints and gives bands that don't reflect where most of the volume actually traded.

### coding-020 [hard]

Implement a minimal `LimitOrderBook` with `add(side, price, qty)` that matches against the resting opposite side at price-time priority (any unfilled remainder rests in the book), returning the list of `(fill_price, fill_qty)` fills. Also provide `best_bid()` / `best_ask()`.

Example: `lob.add("buy", 100.0, 50)` returns `[]` (book was empty, it rests); `lob.add("sell", 99.0, 30)` returns `[(100.0, 30)]` (crosses the resting bid); afterward `lob.best_bid()` is `100.0` and `lob.best_ask()` is `None`.

#### Solution

**Approach:** an incoming order eats resting opposite-side levels while they cross its price, then whatever qty is left (if any) joins its own side, kept sorted by price then arrival order.

```python
class LimitOrderBook:
    def __init__(self):
        self.bids, self.asks, self._id = [], [], 0

    def add(self, side, price, qty):
        self._id += 1
        fills = []
        book, opp = (self.bids, self.asks) if side == "buy" else (self.asks, self.bids)
        crosses = (lambda o: o[0] <= price) if side == "buy" else (lambda o: o[0] >= price)
        while qty > 0 and opp and crosses(opp[0]):
            take = min(opp[0][1], qty)
            fills.append((opp[0][0], take))
            opp[0][1] -= take
            qty -= take
            if opp[0][1] == 0:
                opp.pop(0)
        if qty > 0:
            book.append([price, qty, self._id])
            book.sort(key=lambda o: (-o[0], o[2]) if side == "buy" else (o[0], o[2]))
        return fills

    def best_bid(self):
        return self.bids[0][0] if self.bids else None

    def best_ask(self):
        return self.asks[0][0] if self.asks else None
```

**Complexity:** O(matched levels) per add, O(n) to keep a side sorted (a real book uses a price-indexed heap or tree for O(log n)). **Pitfall:** checking `price` against the *opposite* book, not your own — a buy only fills against asks; comparing it to your own resting bids would let an order trade with itself.

### coding-021 [medium]

Write `resample_ohlc(times, prices, bar_seconds)` turning irregular tick data into fixed-length OHLC bars.

Example: `resample_ohlc([0, 5, 12, 18, 25], [10, 11, 9, 12, 8], 10)` returns `[[10, 11, 10, 11], [9, 12, 9, 12], [8, 8, 8, 8]]` (open, high, low, close per 10-second bar).

#### Solution

**Approach:** bucket each tick by `time // bar_seconds` and fold it into that bucket's OHLC.

```python
def resample_ohlc(times, prices, bar_seconds):
    bars = {}
    for t, p in zip(times, prices):
        b = int(t // bar_seconds)
        if b not in bars:
            bars[b] = [p, p, p, p]
        else:
            o, h, l, c = bars[b]
            bars[b] = [o, max(h, p), min(l, p), p]
    return [bars[b] for b in sorted(bars)]
```

**Complexity:** O(n log n) (sorting bucket keys; O(n) if buckets are already contiguous). **Pitfall:** an empty bar (no ticks in that interval) is simply absent from a dict-based implementation — decide up front whether downstream code should forward-fill the previous close or skip the gap, since silently skipping shifts every later bar's timestamp if you assumed a fixed grid.

### coding-022 [easy]

Write `volume_bars(prices, volumes, threshold)`: instead of time bars, close a bar every time cumulative volume since the last bar reaches `threshold`, and return each closed bar's (open, high, low, close).

Example: `volume_bars([10, 11, 10.5, 12, 11.5], [40, 30, 40, 20, 50], 100)` returns `[(10, 11, 10, 10.5)]` (the first three trades total 110 volume; the remaining 70 never reaches another 100 and is dropped).

#### Solution

**Approach:** accumulate volume and prices tick by tick; whenever the running volume crosses the threshold, emit a bar and reset.

```python
def volume_bars(prices, volumes, threshold):
    bars, cur_vol, cur_prices = [], 0, []
    for p, v in zip(prices, volumes):
        cur_prices.append(p)
        cur_vol += v
        if cur_vol >= threshold:
            bars.append((cur_prices[0], max(cur_prices), min(cur_prices), cur_prices[-1]))
            cur_vol, cur_prices = 0, []
    return bars
```

**Complexity:** O(n). **Pitfall:** volume bars sample more often in busy markets and less often in quiet ones — that's the point (it puts roughly equal "information" in each bar), but it means bars don't line up with a wall clock, which breaks anything downstream expecting fixed time steps.

### coding-023 [hard]

Daily returns are autocorrelated, so resampling single days (as in a plain bootstrap) understates uncertainty. Write `block_bootstrap_ci(returns, block_size, n_boot, alpha, seed)` using a circular moving-block bootstrap, vectorized.

Example: `block_bootstrap_ci([0.01, -0.02, 0.015, 0.005, -0.01, 0.02, -0.005, 0.01], block_size=2, n_boot=5000, seed=0)` gives about `(-0.0025, 0.0081)`.

#### Solution

**Approach:** draw random block-start indices, expand each into `block_size` consecutive (wrapping) observations, and average each resample.

```python
import numpy as np

def block_bootstrap_ci(returns, block_size=5, n_boot=10_000, alpha=0.05, seed=0):
    r = np.asarray(returns, dtype=float)
    n = len(r)
    rng = np.random.default_rng(seed)
    n_blocks = -(-n // block_size)  # ceil
    starts = rng.integers(0, n, size=(n_boot, n_blocks))
    idx = ((starts[:, :, None] + np.arange(block_size)) % n).reshape(n_boot, -1)[:, :n]
    means = r[idx].mean(axis=1)
    return tuple(np.quantile(means, [alpha / 2, 1 - alpha / 2]))
```

**Complexity:** O(n_boot * n). **Pitfall:** wrapping indices with `% n` (circular blocks) keeps every block full length even near the end of the series; without it, blocks drawn near the tail get truncated and are systematically under-weighted.

### coding-024 [medium]

Verify put-call parity from Monte Carlo prices directly, instead of trusting a closed form. Write `mc_put_parity(S0, K, r, sigma, T, n, seed)` returning `(mc_put_price, call_minus_S0_plus_Kdisc)` — the MC put price and the right-hand side of parity computed from an MC call, which should roughly agree.

Example: `mc_put_parity(100, 100, 0.05, 0.2, 1)` gives about `(5.580, 5.587)`.

#### Solution

**Approach:** simulate one terminal-price sample, price both the call and the put payoff from it, and check `put ≈ call - S0 + K*exp(-rT)`.

```python
import math
import numpy as np

def mc_put_parity(S0, K, r, sigma, T, n=200_000, seed=0):
    z = np.random.default_rng(seed).standard_normal(n)
    ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * math.sqrt(T) * z)
    call = math.exp(-r * T) * np.maximum(ST - K, 0).mean()
    put = math.exp(-r * T) * np.maximum(K - ST, 0).mean()
    return put, call - S0 + K * math.exp(-r * T)
```

**Complexity:** O(n). **Pitfall:** simulating the call and the put from the *same* `ST` array is what makes the check tight — pricing them from two independent simulations adds two separate Monte Carlo errors and the two sides can disagree by more than either error alone suggests.

### coding-025 [hard]

Write `mc_barrier_call(S0, K, barrier, r, sigma, T, n, steps, seed)` pricing a down-and-out European call: it pays the usual call payoff at T unless the path ever touches or crosses `barrier`, in which case it pays zero. Return `(price, standard_error)`.

Example: `mc_barrier_call(100, 100, 90, 0.05, 0.2, 1, n=20000, steps=50, seed=0)` gives about `(9.24, 0.104)` — below the vanilla call's 10.45 because knock-out paths pay nothing.

#### Solution

**Approach:** simulate a full discretized path (not just the terminal price), check whether its running minimum ever breached the barrier, and zero out those paths' payoffs.

```python
import math
import numpy as np

def mc_barrier_call(S0, K, barrier, r, sigma, T, n=50_000, steps=100, seed=0):
    rng = np.random.default_rng(seed)
    dt = T / steps
    z = rng.standard_normal((n, steps))
    logS = math.log(S0) + np.cumsum((r - 0.5 * sigma**2) * dt + sigma * math.sqrt(dt) * z, axis=1)
    S = np.exp(logS)
    alive = S.min(axis=1) > barrier
    payoff = np.where(alive, np.maximum(S[:, -1] - K, 0), 0.0)
    disc = math.exp(-r * T) * payoff
    return disc.mean(), disc.std(ddof=1) / math.sqrt(n)
```

**Complexity:** O(n * steps). **Pitfall:** checking the barrier only against `S[:, -1]` (the terminal price) instead of the whole path's minimum misses paths that dipped below the barrier intraday and recovered by expiry — discrete monitoring also still underestimates true knock-out probability versus continuous monitoring, and gets worse as `steps` shrinks.

### coding-026 [easy]

Write `best_single_trade(prices)`: the maximum profit from one buy followed by one later sell (0 if no profitable trade exists), using two pointers in one O(n) pass.

Example: `best_single_trade([7, 1, 5, 3, 6, 4])` returns `5` (buy at 1, sell at 6).

#### Solution

**Approach:** walk forward tracking the lowest price seen so far and the best sell-minus-that-low seen so far.

```python
def best_single_trade(prices):
    lo, best = prices[0], 0.0
    for p in prices[1:]:
        best = max(best, p - lo)
        lo = min(lo, p)
    return best
```

**Complexity:** O(n). **Pitfall:** `max(prices) - min(prices)` is wrong whenever the minimum comes *after* the maximum (e.g. `[5, 1]`) — you cannot sell before you buy.

### coding-027 [medium]

You have a risk budget per stretch of consecutive trades. Write `longest_within_budget(notionals, budget)`: the length of the longest contiguous run of trades (all non-negative notionals) whose total does not exceed `budget`.

Example: `longest_within_budget([2000, 1500, 3000, 500, 1000, 4000, 200], 6000)` returns `4` (e.g. trades at indices 1-4 sum to 6000).

#### Solution

**Approach:** classic two-pointer sliding window — grow the right edge, shrink the left edge whenever the running sum busts the budget; this only works because every notional is non-negative, so the running sum is monotone in window size.

```python
def longest_within_budget(notionals, budget):
    left, total, best = 0, 0.0, 0
    for right, x in enumerate(notionals):
        total += x
        while total > budget:
            total -= notionals[left]
            left += 1
        best = max(best, right - left + 1)
    return best
```

**Complexity:** O(n) — each index enters and leaves the window at most once. **Pitfall:** this sliding-window trick relies on non-negative values; if notionals could be negative (e.g. signed buy/sell flow), a bigger window doesn't monotonically increase the sum and shrinking from the left on overflow is no longer correct.

### coding-028 [hard]

You're picking assets for a fixed-cost basket. Write `select_portfolio(costs, values, budget)`, a 0/1 knapsack returning the maximum total value achievable without exceeding `budget`.

Example: `select_portfolio([2, 3, 4, 5], [3, 4, 5, 8], 8)` returns `12` (assets 1 and 3, cost 3+5=8, value 4+8=12).

#### Solution

**Approach:** standard DP table `dp[i][b]` = best value using the first `i` assets within budget `b`; each asset is either skipped or taken.

```python
def select_portfolio(costs, values, budget):
    n = len(costs)
    dp = [[0] * (budget + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        c, v = costs[i - 1], values[i - 1]
        for b in range(budget + 1):
            dp[i][b] = dp[i - 1][b]
            if c <= b:
                dp[i][b] = max(dp[i][b], dp[i - 1][b - c] + v)
    return dp[n][budget]
```

**Complexity:** O(n * budget) time and memory (collapsible to O(budget) by iterating `b` downward in a 1-D array). **Pitfall:** a greedy "best value-per-cost first" heuristic is not optimal for 0/1 knapsack — it can leave budget stranded that a different combination would have used more productively; only fractional (divisible) knapsack allows greedy.

### coding-029 [medium]

Write `implied_vol(price, S0, K, r, T)` recovering the Black-Scholes volatility that reproduces an observed call `price`, by bisection on a Black-Scholes pricer (no external solver). Assume `bs_call_price(S0, K, r, sigma, T)` is already given.

Example: with `bs_call_price(100, 100, 0.05, 0.25, 1)` = `12.336`, `implied_vol(12.336, 100, 100, 0.05, 1)` returns about `0.25`.

#### Solution

**Approach:** call price is monotonically increasing in sigma, so bisect on sigma until the priced value matches the target.

```python
import math

def implied_vol(price, S0, K, r, T, lo=1e-6, hi=5.0, tol=1e-6, max_iter=100):
    for _ in range(max_iter):
        mid = (lo + hi) / 2
        p = bs_call_price(S0, K, r, mid, T)
        if abs(p - price) < tol:
            return mid
        if p < price:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2
```

**Complexity:** O(log(1/tol)) pricer evaluations. **Pitfall:** a `price` below intrinsic value or above `S0` has no valid implied vol (bisection will silently converge to `lo` or `hi` instead of erroring) — always sanity-check the quoted price against no-arbitrage bounds before trusting the output.

### coding-030 [easy]

Order book price levels must stay sorted as new levels arrive one at a time. Write `insert_level(levels, price)` that inserts `price` into an already-sorted list in O(log n) comparisons and returns its index.

Example: `insert_level([99.0, 99.5, 100.0, 100.5], 99.75)` returns `2` and leaves the list `[99.0, 99.5, 99.75, 100.0, 100.5]`.

#### Solution

**Approach:** binary search for the insertion point with `bisect`, then splice it in.

```python
from bisect import bisect_left

def insert_level(levels, price):
    i = bisect_left(levels, price)
    levels.insert(i, price)
    return i
```

**Complexity:** O(log n) to find the spot, O(n) to shift the underlying array on insert (a real book uses a tree or heap to avoid that shift). **Pitfall:** a plain Python `list.insert` is O(n) per call — fine for occasional level inserts, disastrous if you rebuild a whole book this way tick by tick on a busy symbol.

### coding-031 [medium]

Write `drawdown_duration(prices)` returning the longest number of consecutive periods spent below the running peak (the longest "underwater" streak).

Example: `drawdown_duration([100, 120, 90, 95, 130, 110, 115, 140])` returns `2`.

#### Solution

**Approach:** track the running peak, flag every bar below it, and find the longest run of consecutive flags.

```python
import numpy as np

def drawdown_duration(prices):
    p = np.asarray(prices, dtype=float)
    peak = np.maximum.accumulate(p)
    underwater = p < peak
    best = cur = 0
    for u in underwater:
        cur = cur + 1 if u else 0
        best = max(best, cur)
    return best
```

**Complexity:** O(n). **Pitfall:** this is a different (and often more painful) number than max drawdown's *magnitude* — a small but very long drawdown can matter more for an investor's patience than a large but brief one.

### coding-032 [easy]

Write `calmar_ratio(returns, periods=252)`: annualized return divided by max drawdown, over a periodic return series.

Example: `calmar_ratio([0.01, -0.02, 0.015, -0.03, 0.02, 0.01, -0.01, 0.02], periods=252)` gives about `15.33`.

#### Solution

**Approach:** compound to an annualized return, build the equity curve for max drawdown, and divide.

```python
import numpy as np

def calmar_ratio(returns, periods=252):
    r = np.asarray(returns, dtype=float)
    total = np.prod(1 + r)
    ann_return = total ** (periods / len(r)) - 1
    equity = np.cumprod(1 + r)
    mdd = np.max(1 - equity / np.maximum.accumulate(equity))
    return ann_return / mdd
```

**Complexity:** O(n). **Pitfall:** with only 8 data points, raising to the `periods/len(r)` power hugely amplifies both the numerator and the noise in it — Calmar needs a real multi-year track record to mean anything, same caveat as Sharpe on small samples.

### coding-033 [medium]

Write `sortino(daily_returns, rf_annual=0.0, periods=252)`: like Sharpe, but the denominator only penalizes downside deviation (returns below zero).

Example: `sortino([0.01, -0.005, 0.002, 0.007, -0.001])` is about `11.45` (higher than the Sharpe of the same series, since upside swings no longer count against it).

#### Solution

**Approach:** subtract the daily risk-free rate as usual, but compute the denominator only from the negative excess returns.

```python
import numpy as np

def sortino(daily_returns, rf_annual=0.0, periods=252):
    r = np.asarray(daily_returns, dtype=float) - rf_annual / periods
    downside = r[r < 0]
    dd = np.sqrt(np.mean(downside**2)) if len(downside) else 0.0
    return float(np.sqrt(periods) * r.mean() / dd)
```

**Complexity:** O(n). **Pitfall:** a return series with zero negative days makes `dd = 0` and the ratio blows up to infinity — guard the division rather than reporting a nonsense huge number.

### coding-034 [hard]

Write `rolling_sharpe(returns, window, periods=252)`, the annualized Sharpe ratio computed over every rolling window, vectorized (no Python loop over windows).

Example: `rolling_sharpe([0.01, -0.005, 0.02, 0.015, -0.01, 0.005], 3)` gives `[nan, nan, 12.876, 14.697, 10.080, 5.150]`.

#### Solution

**Approach:** reuse the cumulative-sum trick from `rolling_mean_std` to get windowed mean and std in one pass, then scale.

```python
import numpy as np

def rolling_sharpe(returns, window, periods=252):
    r = np.asarray(returns, dtype=float)
    n = len(r)
    c = np.cumsum(np.insert(r, 0, 0.0))
    c2 = np.cumsum(np.insert(r**2, 0, 0.0))
    mean = (c[window:] - c[:-window]) / window
    var = (c2[window:] - c2[:-window]) / window - mean**2
    out = np.full(n, np.nan)
    out[window-1:] = np.sqrt(periods) * mean / np.sqrt(np.maximum(var, 0))
    return out
```

**Complexity:** O(n). **Pitfall:** an O(n * window) loop that calls `np.mean`/`np.std` on a fresh slice for every window is a common way to write this that's 10-100x slower on real tick counts — the cumulative-sum form avoids ever re-scanning a window.

### coding-035 [medium]

Write `correlation_matrix(returns_matrix)` where `returns_matrix` has one row per asset, returning the pairwise correlation matrix.

Example: `correlation_matrix([[0.01, 0.02, -0.01, 0.03], [0.015, 0.018, -0.012, 0.028]])` returns `[[1, 0.979], [0.979, 1]]`.

#### Solution

**Approach:** `np.corrcoef` treats each row as a variable and each column as an observation — exactly the layout here.

```python
import numpy as np

def correlation_matrix(returns_matrix):
    return np.corrcoef(np.asarray(returns_matrix, dtype=float))
```

**Complexity:** O(assets^2 * observations). **Pitfall:** `np.corrcoef` expects rows = variables; feeding it a (observations x assets) DataFrame's `.values` directly (the more common shape) silently computes the wrong (observation-by-observation) correlation matrix — transpose first.

### coding-036 [easy]

Write `zscore(x)`, the standard score of every element relative to the sample.

Example: `zscore([1, 2, 3, 4, 5])` returns `[-1.414, -0.707, 0, 0.707, 1.414]`.

#### Solution

**Approach:** subtract the mean and divide by the standard deviation, vectorized.

```python
import numpy as np

def zscore(x):
    x = np.asarray(x, dtype=float)
    return (x - x.mean()) / x.std(ddof=0)
```

**Complexity:** O(n). **Pitfall:** this uses the *whole* series' mean and std, including future points — fine for a one-off descriptive stat, but plugging it straight into a trading signal is lookahead; a live signal needs a rolling, past-only z-score (coding-048).

### coding-037 [medium]

Write `mean_reversion_signal(prices, window, entry_z=1.0)`: at each bar t, compute the z-score of the close at t-1 against the trailing `window` closes ending at t-1, and go short (-1) if it's above `entry_z`, long (+1) if below `-entry_z`, else flat (0). No bar may use its own or a future close.

Example: `mean_reversion_signal([10, 10.2, 9.8, 10.1, 10.0, 12.0, 9.9, 10.05], window=4, entry_z=1.0)` returns `[0, 0, 0, 0, 0, 0, -1, 0]`.

#### Solution

**Approach:** at each t, use only `prices[t-window:t]` — a slice that ends the instant before t — for both the statistics and the z-scored point.

```python
import numpy as np

def mean_reversion_signal(prices, window, entry_z=1.0):
    p = np.asarray(prices, dtype=float)
    signal = np.zeros(len(p))
    for t in range(window, len(p)):
        past = p[t-window:t]
        mu, sd = past.mean(), past.std(ddof=0)
        if sd == 0:
            continue
        z = (p[t-1] - mu) / sd
        signal[t] = -1 if z > entry_z else (1 if z < -entry_z else 0)
    return signal
```

**Complexity:** O(n * window) (vectorizable to O(n) with the cumulative-sum trick if `window` is large). **Pitfall:** writing `p[t-window:t+1]` or comparing against `p[t]` instead of `p[t-1]` lets the signal for bar t see bar t's own close — exactly the lookahead bug that makes backtests lie.

### coding-038 [medium]

Write `kelly_fraction(p, b)`, the optimal bet fraction for a bet that wins probability `p` at net odds `b` (win `b` per unit staked, lose the unit), and `kelly_from_returns(returns)`, the small-bet approximation `mean / variance` estimated from a return series.

Example: `kelly_fraction(0.55, 1.0)` returns `0.10`; `kelly_from_returns([0.02, -0.01, 0.03, -0.02, 0.01])` returns about `17.4`.

#### Solution

**Approach:** the discrete Kelly formula is `p - (1-p)/b`; the continuous approximation for small per-period returns is the mean-variance ratio.

```python
import numpy as np

def kelly_fraction(p, b):
    return p - (1 - p) / b

def kelly_from_returns(returns):
    r = np.asarray(returns, dtype=float)
    var = r.var(ddof=0)
    return r.mean() / var if var > 0 else 0.0
```

**Complexity:** O(1) / O(n). **Pitfall:** `kelly_from_returns` on a short, low-variance sample (as in the example) can spit out an enormous "optimal" leverage that would blow up under any real fat-tailed drawdown — full Kelly is already aggressive, and estimation error on `mean` and `var` from a small sample makes it worse; most practitioners cap it at a fraction (e.g. half-Kelly) of the formula's output.

### coding-039 [medium]

For a pairs trade, write `pairs_spread_zscore(price_a, price_b, window)`: fit a hedge ratio from the first `window` prices, form the spread `a - hedge*b`, then return the rolling (past-only) z-score of that spread at every later bar.

Example: with `price_a=[10, 10.5, 11, 10.8, 11.2, 11.5, 11.1]`, `price_b=[5, 5.2, 5.4, 5.3, 5.5, 5.7, 5.5]`, `window=3`, index 3 of the result is about `1.249`.

#### Solution

**Approach:** hedge ratio = ratio of the two assets' average price over the fitting window; then it's the same rolling z-score as coding-037, applied to the spread instead of the raw price.

```python
import numpy as np

def pairs_spread_zscore(price_a, price_b, window):
    a, b = np.asarray(price_a, dtype=float), np.asarray(price_b, dtype=float)
    hedge = a[:window].mean() / b[:window].mean()
    spread = a - hedge * b
    z = np.full(len(spread), np.nan)
    for t in range(window, len(spread)):
        past = spread[t-window:t]
        mu, sd = past.mean(), past.std(ddof=0)
        z[t] = (spread[t] - mu) / sd if sd > 0 else 0.0
    return z
```

**Complexity:** O(n * window). **Pitfall:** when the spread is nearly flat within a window, `sd` is close to zero and the z-score explodes (index 5 in the full example hits about -67) even though the spread barely moved — floor `sd` at some minimum before dividing, or the "signal" is really just amplified noise.

### coding-040 [hard]

Write `max_profit_cooldown(prices)`: unlimited buy/sell transactions, one share at a time, but after selling you must wait one full day (cooldown) before buying again.

Example: `max_profit_cooldown([1, 2, 3, 0, 2])` returns `3`.

#### Solution

**Approach:** three DP states per day — holding a share, just sold (in cooldown), and resting (free to buy) — updated from each other in one pass.

```python
def max_profit_cooldown(prices):
    hold, sold, rest = -prices[0], 0, 0
    for p in prices[1:]:
        prev_sold = sold
        sold = hold + p
        hold = max(hold, rest - p)
        rest = max(rest, prev_sold)
    return max(sold, rest)
```

**Complexity:** O(n) time, O(1) memory. **Pitfall:** updating `hold` from the *new* `sold` value (computed earlier in the same iteration) instead of the previous day's `rest` would let you buy back in immediately after selling — that's exactly the cooldown the problem forbids; the state updates must all read pre-iteration values.

### coding-041 [easy]

Write `cagr(total_return, n_periods, periods_per_year=252)`, annualizing a cumulative return earned over `n_periods` periods.

Example: `cagr(0.25, 300)` returns about `0.2062`.

#### Solution

**Approach:** convert to a growth factor, raise it to the power of periods-per-year over periods-held, subtract 1.

```python
def cagr(total_return, n_periods, periods_per_year=252):
    return (1 + total_return) ** (periods_per_year / n_periods) - 1
```

**Complexity:** O(1). **Pitfall:** `total_return * periods_per_year / n_periods` (linear scaling) is a common shortcut but overstates a multi-year return and understates one held less than a year — compounding, not simple interest, is what annualizing means.

### coding-042 [easy]

Write `turnover(weights_history)`, total portfolio turnover: the sum of absolute weight changes across every rebalance.

Example: `turnover([[0.5, 0.5], [0.6, 0.4], [0.6, 0.4], [0.3, 0.7]])` returns `0.8`.

#### Solution

**Approach:** turnover per rebalance is the L1 distance between consecutive weight vectors; sum across all rebalances.

```python
import numpy as np

def turnover(weights_history):
    w = np.asarray(weights_history, dtype=float)
    return float(np.sum(np.abs(np.diff(w, axis=0))))
```

**Complexity:** O(n * assets). **Pitfall:** each rebalance's turnover is often reported as *half* the L1 distance (since one asset's buy is funded by another's sell of equal size) — know which convention your cost model expects before multiplying by a trading-cost rate.

### coding-043 [medium]

Write `vol_target_size(returns, target_vol, window, periods=252)`: at each bar, size the position as `target_vol / realized_vol`, where realized vol is annualized from the trailing `window` returns ending the bar *before* the current one (no lookahead).

Example: `vol_target_size([0.01, -0.02, 0.015, 0.01, -0.005, 0.02, -0.01], target_vol=0.15, window=3)` returns `[0, 0, 0, 0.611, 0.611, 1.112, 0.920]`.

#### Solution

**Approach:** at each t, annualize the std of `returns[t-window:t]` and scale the target vol by its inverse.

```python
import math
import numpy as np

def vol_target_size(returns, target_vol, window, periods=252):
    r = np.asarray(returns, dtype=float)
    size = np.zeros(len(r))
    for t in range(window, len(r)):
        realized = r[t-window:t].std(ddof=0) * math.sqrt(periods)
        size[t] = target_vol / realized if realized > 0 else 0.0
    return size
```

**Complexity:** O(n * window). **Pitfall:** sizing off realized vol measured *through* today's own return (instead of stopping at t-1) means today's move partly determines today's position, which is unusable in live trading and flatters a backtest — vol targeting is inherently reactive (it sizes up after volatility has already fallen, and down after it's already risen), which the pitfall shows up as chasing, not predicting, regime changes.

### coding-044 [medium]

Write `crossed_book_match(side, price, qty, resting)`: match an aggressive limit order against a list of resting opposite-side `[price, qty]` levels (best first, mutated in place as they fill), returning `(fills, unfilled_qty, remaining_book)`.

Example: `crossed_book_match("buy", 101.0, 250, [[100.0, 100], [100.5, 100], [101.0, 200]])` returns fills `[(100.0, 100), (100.5, 100), (101.0, 50)]`, unfilled `0`, remaining book `[[101.0, 150]]`.

#### Solution

**Approach:** same walk as coding-007, but stop consuming a level (and the whole book) as soon as its price no longer crosses, and hand back what's left of the book.

```python
def crossed_book_match(side, price, qty, resting):
    fills = []
    crosses = (lambda o: o[0] <= price) if side == "buy" else (lambda o: o[0] >= price)
    i = 0
    while qty > 0 and i < len(resting) and crosses(resting[i]):
        take = min(resting[i][1], qty)
        fills.append((resting[i][0], take))
        resting[i][1] -= take
        qty -= take
        if resting[i][1] == 0:
            i += 1
    return fills, qty, resting[i:]
```

**Complexity:** O(levels touched). **Pitfall:** an order whose price crosses the *whole* book (unfilled qty remains after exhausting `resting`) should rest the remainder as a new resting order on its own side — this function only reports `unfilled_qty`; forgetting to actually add it back to the book loses that quantity.

### coding-045 [easy]

Write `realized_vol(returns, periods=252)`, the annualized realized volatility of a return series using the sample standard deviation.

Example: `realized_vol([0.01, -0.02, 0.015, 0.01, -0.005])` returns about `0.2287`.

#### Solution

**Approach:** scale the sample std of periodic returns by the square root of periods per year.

```python
import math
import numpy as np

def realized_vol(returns, periods=252):
    r = np.asarray(returns, dtype=float)
    return float(r.std(ddof=1) * math.sqrt(periods))
```

**Complexity:** O(n). **Pitfall:** `sqrt(time)` scaling assumes returns are i.i.d. with no autocorrelation — under volatility clustering or mean reversion the true multi-period vol departs from this scaling, usually understating tail risk over longer horizons.

### coding-046 [hard]

Write `bootstrap_var_cvar(returns, confidence=0.95, n_boot=10000, seed=0)`: bootstrap-resample the mean portfolio return and report `(VaR, CVaR)` at the given confidence level, both as positive loss numbers.

Example: `bootstrap_var_cvar([0.01, -0.03, 0.02, -0.015, 0.005, -0.025, 0.01, -0.02], seed=0)` gives about `(0.0156, 0.0178)`.

#### Solution

**Approach:** resample the return series with replacement many times, take each resample's mean, then VaR is the loss at the `(1-confidence)` quantile and CVaR is the average loss beyond it.

```python
import numpy as np

def bootstrap_var_cvar(returns, confidence=0.95, n_boot=10_000, seed=0):
    r = np.asarray(returns, dtype=float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(r), size=(n_boot, len(r)))
    means = r[idx].mean(axis=1)
    cutoff = np.quantile(means, 1 - confidence)
    var = -cutoff
    cvar = -means[means <= cutoff].mean()
    return var, cvar
```

**Complexity:** O(n_boot * n). **Pitfall:** CVaR must be at least as large as VaR (it averages the tail *beyond* the VaR cutoff) — if your implementation ever returns `cvar < var`, the quantile and the tail-average are being computed on mismatched slices.

### coding-047 [medium]

Write `parkinson_vol(highs, lows, periods=252)`, the Parkinson high-low range volatility estimator (more efficient than close-to-close vol since it uses intraday range).

Example: `parkinson_vol([101, 102, 100.5, 103], [99, 100, 99, 101])` returns about `0.1785`.

#### Solution

**Approach:** each day's variance contribution is `(1/(4 ln 2)) * ln(high/low)^2`; average and annualize.

```python
import math
import numpy as np

def parkinson_vol(highs, lows, periods=252):
    h, l = np.asarray(highs, dtype=float), np.asarray(lows, dtype=float)
    factor = 1 / (4 * math.log(2))
    daily_var = factor * np.log(h / l) ** 2
    return float(math.sqrt(daily_var.mean() * periods))
```

**Complexity:** O(n). **Pitfall:** Parkinson assumes no overnight jumps and continuous trading within the day — a large gap between yesterday's close and today's open isn't captured at all, so it systematically understates vol in gappy markets (earnings, weekends on crypto aside).

### coding-048 [easy]

Write `rolling_zscore(x, window)`: at each index, the z-score against the trailing `window` values *not including* the current one (past-only, no lookahead).

Example: `rolling_zscore([10, 11, 9, 10, 12, 15, 11], window=3)` gives `[nan, nan, nan, 0, 2.449, 3.742, -0.649]`.

#### Solution

**Approach:** for each t past the warm-up, compute mean/std of the preceding window and score the current point against it.

```python
import numpy as np

def rolling_zscore(x, window):
    x = np.asarray(x, dtype=float)
    out = np.full(len(x), np.nan)
    for t in range(window, len(x)):
        past = x[t-window:t]
        mu, sd = past.mean(), past.std(ddof=0)
        out[t] = (x[t] - mu) / sd if sd > 0 else 0.0
    return out
```

**Complexity:** O(n * window). **Pitfall:** this is deliberately different from a pandas `.rolling(window).apply(zscore)` on the *inclusive* window ending at t — including the current point in its own mean/std is fine for description but is lookahead if the result feeds a same-bar trading decision.

### coding-049 [medium]

Given two time-stamped price series (each sorted by time, not necessarily aligned), write `first_divergence(times_a, prices_a, times_b, prices_b, threshold)`: the first common timestamp where the two prices differ by more than `threshold`, or `None`.

Example: `first_divergence([1,2,3,4], [100,100.2,100.1,101.5], [1,2,3,4], [100.1,100.15,100.05,100.1], 1.0)` returns `4`.

#### Solution

**Approach:** merge-style two-pointer walk over both sorted time arrays, only comparing prices when the timestamps actually match.

```python
def first_divergence(times_a, prices_a, times_b, prices_b, threshold):
    i = j = 0
    while i < len(times_a) and j < len(times_b):
        if times_a[i] == times_b[j]:
            if abs(prices_a[i] - prices_b[j]) > threshold:
                return times_a[i]
            i += 1
            j += 1
        elif times_a[i] < times_b[j]:
            i += 1
        else:
            j += 1
    return None
```

**Complexity:** O(len(a) + len(b)) — each pointer only moves forward. **Pitfall:** a nested-loop join (`for t in times_a: for t2 in times_b: ...`) is the O(n*m) version of this same idea; it's easy to reach for by habit and quietly quadratic on a day of tick data from two symbols.

### coding-050 [easy]

Write `max_profit_fee(prices, fee)`: unlimited buy/sell transactions, but each round trip costs a flat `fee`, charged on the sell.

Example: `max_profit_fee([1, 3, 2, 8, 4, 9], 2)` returns `8`.

#### Solution

**Approach:** two running states — best cash if flat, best cash if holding a share — updated from each other at every price.

```python
def max_profit_fee(prices, fee):
    cash, hold = 0, -prices[0]
    for p in prices[1:]:
        cash = max(cash, hold + p - fee)
        hold = max(hold, cash - p)
    return cash
```

**Complexity:** O(n) time, O(1) memory. **Pitfall:** it's tempting to only trade when a move exceeds the fee, but this greedy "skip small moves" heuristic can miss combinations of small moves that net out to a big one — the DP naturally handles that by letting `hold` stay put across many bars for free.

### coding-051 [easy]

Write `hit_rate(returns)`: the fraction of periods with a strictly positive return.

Example: `hit_rate([0.01, -0.02, 0.03, 0.0, -0.01, 0.02])` returns `0.5`.

#### Solution

**Approach:** a boolean mask of positive returns, averaged, is exactly the fraction of wins.

```python
import numpy as np

def hit_rate(returns):
    r = np.asarray(returns, dtype=float)
    return float(np.mean(r > 0))
```

**Complexity:** O(n). **Pitfall:** a high hit rate says nothing about profitability on its own — a strategy that wins 90% of the time with tiny gains and loses big the other 10% can still have negative expectancy; always pair hit rate with average win/loss size.

### coding-052 [medium]

Write `rolling_correlation(x, y, window)`: the Pearson correlation between two series over every trailing window (inclusive of the current point).

Example: `rolling_correlation([1,2,3,4,5,6], [2,4,5,4,5,7], window=3)` gives `[nan, nan, 0.982, 0, 0, 0.982]`.

#### Solution

**Approach:** slide a window over both series and correlate each pair of slices.

```python
import numpy as np

def rolling_correlation(x, y, window):
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    out = np.full(len(x), np.nan)
    for t in range(window, len(x) + 1):
        out[t-1] = np.corrcoef(x[t-window:t], y[t-window:t])[0, 1]
    return out
```

**Complexity:** O(n * window). **Pitfall:** an exact-zero covariance in a short window (as at indices 3-4 here — the two series' small-sample deviations happen to cancel) isn't evidence of "no relationship," it's a small-sample coincidence; correlation estimates from `window`-sized samples are noisy and a rolling correlation chart on a short window is mostly noise, not signal.

### coding-053 [hard]

Write `max_qty_within_slippage(levels, mid, max_slippage_bps)`: given ask levels `(price, qty)` sorted best-first, the maximum quantity fillable without paying more than `max_slippage_bps` above `mid` on any filled unit.

Example: `max_qty_within_slippage([(100.0,200),(100.2,150),(100.5,300),(101.0,100)], mid=100.0, max_slippage_bps=40)` returns `350`.

#### Solution

**Approach:** convert the slippage cap to a price ceiling once, then take every level at or below it — the levels are already sorted, so this is a single scan (equivalently, a binary search on price since the levels are monotone).

```python
def max_qty_within_slippage(levels, mid, max_slippage_bps):
    max_price = mid * (1 + max_slippage_bps / 1e4)
    filled = 0
    for price, qty in levels:
        if price > max_price:
            break
        filled += qty
    return filled
```

**Complexity:** O(levels), or O(log(levels)) if you binary-search the price cutoff instead of scanning. **Pitfall:** slippage in basis points is relative to `mid`, not relative to the best ask — using the best ask as the base systematically understates how far price has actually moved against you.

### coding-054 [easy]

Write `triangular_arbitrage(rate_ab, rate_bc, rate_ca)`: the product of three currency conversion rates around a loop (A→B→C→A). A value different from 1 signals an arbitrage.

Example: `triangular_arbitrage(1.1, 0.9, 1.02)` returns `1.0098` (a 0.98% arbitrage, before costs).

#### Solution

**Approach:** converting one unit of A around the loop multiplies its value by each rate in turn.

```python
def triangular_arbitrage(rate_ab, rate_bc, rate_ca):
    return rate_ab * rate_bc * rate_ca
```

**Complexity:** O(1). **Pitfall:** real quotes have a bid and an ask; plugging in mid rates finds an arbitrage that vanishes (or reverses) once you use the correct side of each spread — a real check needs the ask rate on every leg you buy and the bid on every leg you sell.

### coding-055 [hard]

Write `antithetic_mc_call(S0, K, r, sigma, T, n, seed)`: price a European call with antithetic-variate variance reduction, pairing each standard normal draw `z` with `-z`. Return `(price, standard_error)`.

Example: `antithetic_mc_call(100, 100, 0.05, 0.2, 1, n=100000, seed=0)` gives about `(10.472, 0.0329)`, versus plain MC's `(10.436, 0.0465)` for the same `n` — a noticeably smaller standard error.

#### Solution

**Approach:** simulate half as many independent draws, price both `+z` and `-z` for each, and treat each *pair's average* as one observation — the standard error must be computed over those pair-averages, not over all `n` raw payoffs (which ignores the negative correlation the antithetic trick creates).

```python
import math
import numpy as np

def antithetic_mc_call(S0, K, r, sigma, T, n=100_000, seed=0):
    half = n // 2
    z = np.random.default_rng(seed).standard_normal(half)
    up = S0 * np.exp((r - 0.5*sigma**2)*T + sigma*math.sqrt(T)*z)
    dn = S0 * np.exp((r - 0.5*sigma**2)*T - sigma*math.sqrt(T)*z)
    pair_means = 0.5 * (np.maximum(up-K, 0) + np.maximum(dn-K, 0))
    disc = math.exp(-r*T) * pair_means
    return disc.mean(), disc.std(ddof=1) / math.sqrt(half)
```

**Complexity:** O(n). **Pitfall:** computing `std(all 2*half payoffs) / sqrt(2*half)` instead of `std(pair_means) / sqrt(half)` throws away exactly the variance cancellation antithetic pairing is for, and can make the technique look like it did nothing (or even hurt) when it didn't.

### coding-056 [hard]

Write `participation_schedule(forecast_volumes, total_qty, max_participation=0.1)`: schedule `total_qty` shares across bars, never trading more than `max_participation` of each bar's forecast volume, filling earlier bars first. Return `(schedule, unfilled_qty)`.

Example: `participation_schedule([1000, 2000, 1500, 3000], 500, max_participation=0.1)` returns `([100, 200, 150, 50], 0)`.

#### Solution

**Approach:** walk the bars in order, taking the smaller of that bar's cap and whatever quantity is still left to place.

```python
def participation_schedule(forecast_volumes, total_qty, max_participation=0.1):
    schedule = [0] * len(forecast_volumes)
    remaining = total_qty
    for i, v in enumerate(forecast_volumes):
        if remaining <= 0:
            break
        alloc = min(v * max_participation, remaining)
        schedule[i] = alloc
        remaining -= alloc
    return schedule, remaining
```

**Complexity:** O(bars). **Pitfall:** this schedules against a *forecast*; real volume can come in lighter than forecast, so a live execution algo must re-check participation against realized volume as each bar actually prints, not just follow the pre-computed schedule blindly.

### coding-057 [medium]

Write `half_life(spread)`: estimate the mean-reversion half-life of a spread series by regressing its daily change on its lagged level (an AR(1)-style fit), returning `-ln(2) / beta`.

Example: for a simulated AR(1) spread with true persistence 0.7 (half-life ln(0.5)/ln(0.7) ≈ 1.94), the fitted half-life comes out close (about 1.5, given finite-sample noise).

#### Solution

**Approach:** OLS-fit `spread[t] - spread[t-1] = beta * spread[t-1] + const`; a negative `beta` means reversion, and `-ln(2)/beta` is the number of periods for half the deviation to decay.

```python
import math
import numpy as np

def half_life(spread):
    s = np.asarray(spread, dtype=float)
    ds, s_lag = np.diff(s), s[:-1]
    beta = np.polyfit(s_lag, ds, 1)[0]
    return math.inf if beta >= 0 else -math.log(2) / beta
```

**Complexity:** O(n). **Pitfall:** a `beta >= 0` means the regression found no mean reversion (the series looks like a random walk or is trending) — returning `math.inf` rather than a negative or undefined half-life keeps callers from misreading "not mean-reverting" as "extremely fast mean reversion."

### coding-058 [easy]

Write a class `StreamingDrawdown` with `update(price)` that takes one new price at a time and returns the maximum drawdown seen so far, in O(1) per update (no rescanning history).

Example: updating with `100, 120, 90, 95, 130, 110` in order returns `[0, 0, 0.25, 0.25, 0.25, 0.25]`.

#### Solution

**Approach:** keep the running peak and the running max drawdown as two numbers, updated incrementally.

```python
class StreamingDrawdown:
    def __init__(self):
        self.peak = None
        self.max_dd = 0.0

    def update(self, price):
        self.peak = price if self.peak is None else max(self.peak, price)
        self.max_dd = max(self.max_dd, 1 - price / self.peak)
        return self.max_dd
```

**Complexity:** O(1) per update, O(1) memory — versus O(n) to rescan the whole history after every new tick. **Pitfall:** re-running the batch `max_drawdown` (coding-003) on the full price history after every single new tick is O(n) per tick and O(n^2) over a session — fine offline, unusable in anything that has to react live.

### coding-059 [hard]

You have a list of candidate trades, each `(start, end, profit)`, and may take any set of non-overlapping ones (a trade ending at `end` may be followed by one starting at `end` or later). Write `max_profit_intervals(trades)` returning the maximum total profit, using DP with binary search (not brute force over subsets).

Example: `max_profit_intervals([(0,3,5), (2,5,6), (4,6,5), (6,8,4), (5,9,7)])` returns `14` (trades `(0,3,5)`, `(4,6,5)`, `(6,8,4)`).

#### Solution

**Approach:** sort by end time; `dp[i]` = best profit using only the first `i` sorted trades, either skipping trade i or taking it plus the best DP value among trades that end by its start (found by binary search on the sorted end times).

```python
from bisect import bisect_right

def max_profit_intervals(trades):
    trades = sorted(trades, key=lambda t: t[1])
    ends = [t[1] for t in trades]
    dp = [0] * (len(trades) + 1)
    for i in range(1, len(trades) + 1):
        start, end, profit = trades[i-1]
        j = bisect_right(ends, start, 0, i - 1)
        dp[i] = max(dp[i-1], dp[j] + profit)
    return dp[len(trades)]
```

**Complexity:** O(n log n). **Pitfall:** this is weighted interval scheduling, not the unweighted "max non-overlapping count" version — a greedy "always take the trade with the earliest end time" (correct for maximizing *count*) is not optimal here, since a bigger-profit trade may be worth skipping several smaller ones for.

### coding-060 [hard]

Write `max_profit_two(prices)`: the maximum profit from at most two non-overlapping buy/sell round trips (one share at a time).

Example: `max_profit_two([3, 3, 5, 0, 0, 3, 1, 4])` returns `6` (buy 0 sell 3, buy 1 sell 4).

#### Solution

**Approach:** compute `left[i]` = best one-transaction profit using only `prices[0..i]`, and `right[i]` = best one-transaction profit using only `prices[i..end]`; the answer is the best split `left[i] + right[i]` (the two transactions may share day i as one's sell and the other's buy with zero cost, so this covers the true "at most two" case).

```python
def max_profit_two(prices):
    n = len(prices)
    left, lo = [0] * n, prices[0]
    for i in range(1, n):
        lo = min(lo, prices[i])
        left[i] = max(left[i-1], prices[i] - lo)
    right, hi = [0] * n, prices[-1]
    for i in range(n - 2, -1, -1):
        hi = max(hi, prices[i])
        right[i] = max(right[i+1], hi - prices[i])
    return max(left[i] + right[i] for i in range(n))
```

**Complexity:** O(n) time, O(n) memory (the `left` array can be folded into a single running variable, but `right` genuinely needs the backward pass first). **Pitfall:** the naive extension of the single-transaction two-pointer (coding-026) to "two transactions" by just running it twice on disjoint halves of the array is wrong — it forces a fixed split point instead of searching over all of them, and misses the optimal split most of the time.
