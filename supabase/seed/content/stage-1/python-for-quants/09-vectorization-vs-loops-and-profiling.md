---
title: "Performance: Vectorization vs. Loops, and Basic Profiling"
order: 9
est_minutes: 25
---

## Theory

**What this closing lesson makes explicit.** You've been vectorizing code since Lesson 3 without necessarily stopping to ask *why* it's faster, *how much* faster, or *when it stops mattering*. This lesson answers all three: the real cost of a Python loop, how to measure performance honestly instead of guessing, and how to decide when optimizing is actually worth your time versus premature polish on code that already runs fine.

**Why a loop is slow, explained mechanically.** Python is an interpreted, dynamically-typed language. That second phrase matters concretely: it means every time you write `a + b` inside a loop, Python has to check what type `a` and `b` actually are *at that exact moment*, look up the correct addition behavior for that type, and repeat this whole check on the very next iteration — even if `a` and `b` are always floats and nothing ever changes. NumPy sidesteps this entirely. A vectorized operation like `array_a + array_b` gets dispatched *once*, to a single compiled C loop that already knows the data type in advance and processes the entire contiguous block of memory using CPU-level optimizations, with no per-element type-checking overhead at all. That's why the resulting speedup isn't marginal — for realistic numeric workloads it's routinely 50x to 200x.

**Rule 1: never estimate performance by intuition — measure it.** Python's `timeit` module is the standard tool for this, and it's simple to use directly.

```python
import timeit
import numpy as np

closes_list = list(np.random.default_rng(1).uniform(90, 110, 10000))
closes_array = np.array(closes_list)

def loop_returns(closes):
    returns = []
    for i in range(1, len(closes)):
        returns.append(closes[i] / closes[i - 1] - 1)
    return returns

def vectorized_returns(closes):
    return closes[1:] / closes[:-1] - 1

loop_time = timeit.timeit(lambda: loop_returns(closes_list), number=50)
vec_time = timeit.timeit(lambda: vectorized_returns(closes_array), number=50)

print(f"Speedup: {loop_time / vec_time:.1f}x")
```

`timeit.timeit(..., number=50)` runs the given function 50 times in a row and reports the *total* elapsed time — running it many times, rather than once, matters because it smooths out noise from any single run being unusually fast or slow due to unrelated things happening on the machine at that instant. Running this on 10,000 prices typically shows something like a 40-80x speedup, and that gap widens further as the data size grows — this is a general pattern you should expect to see again and again, not a one-off fluke of this particular calculation.

![Bar chart on a log scale: a Python loop takes 1.842 seconds for rolling std on 5,000 prices, pandas .rolling() takes 0.004 seconds — a 460x speedup](/diagrams/stage-1/python-for-quants/09-loop-vs-vectorized-runtime.svg)

That's the same pattern from Example 1 below, made visual: the log scale is necessary here, not decorative — on a normal scale the pandas bar would be invisible next to the loop's.

**Rule 2: once you know something is slow, find out exactly which part — that's profiling, not timing.** Timing tells you a total; **profiling** breaks that total down function-by-function, so you can see *where* the time actually goes. Python's built-in `cProfile` module does this:

```python
import cProfile
import pstats

def slow_analysis(closes):
    returns = loop_returns(closes)
    total = sum(returns)
    return total / len(returns)

profiler = cProfile.Profile()
profiler.enable()
slow_analysis(closes_list)
profiler.disable()

stats = pstats.Stats(profiler).sort_stats("cumulative")
stats.print_stats(5)
```

This prints a table of how many times each function was called and how much total time was spent inside it. Why bother, once you already suspect something is slow? Because your intuition about *which* part is slow is frequently wrong once your code has more than one or two moving parts. A common real-world surprise: a function that looks perfectly fast in isolation turns out to be called thousands of times from inside a loop elsewhere in the pipeline, and it's that repetition — not the function itself — where all the time actually goes. Profiling finds this reliably; guessing usually doesn't.

**The practical playbook, now that you can measure.** Vectorization is a powerful lever, but it isn't the *only* one, and it isn't always the *first* one to reach for.

**Not everything can be vectorized cleanly.** Some logic is genuinely path-dependent: computing day `t` requires the *result* your code produced at day `t-1`, not just the raw input data at `t-1`. A trailing stop-loss that only ever moves in one direction, or a state machine tracking "are we currently in a position," resists a clean array-slicing rewrite, because there's no way to know day `t`'s answer without already having computed day `t-1`'s answer first. When you hit this kind of logic, don't force an unnatural vectorization that becomes unreadable and hard to trust — write the clear loop instead. If that loop turns out to be a genuine, measured bottleneck, that's the point at which a specialized tool like `numba`'s `@njit` decorator (which compiles ordinary-looking Python loop code down to machine code, and can approach NumPy's speed even on inherently sequential logic) becomes worth reaching for — a targeted fix for a proven problem, not a default. Worth noting for this course specifically: `numba` requires a native compilation step that isn't available in a fully sandboxed browser environment like the one running these exercises, so it's a tool for a real backend environment, not something you'd use inside these lessons.

**Always measure before you optimize.** The single most common performance mistake isn't writing slow code in the first place — it's spending a full day optimizing a function that accounts for 2% of total runtime, while an unnoticed bottleneck elsewhere quietly eats the other 90%. This is exactly why profiling comes *before* rewriting anything: it tells you where your time actually goes, rather than where you assume it goes.

**Readable-but-slightly-slower usually beats clever-but-fragile.** Suppose a loop-based version of some calculation runs in 200 milliseconds and is called once per day inside a batch report. Vectorizing it down to 3 milliseconds saves 197 milliseconds that nobody will ever notice — while making the code meaningfully harder for a colleague (or future you) to follow. Optimization effort should scale with how often code actually runs and how much total time it consumes, not with how satisfying it feels to make something faster.

**pandas has its own vectorization trap: `.apply()`.** `.apply()` on a DataFrame *looks* vectorized, because there's no explicit `for` loop visible in your code — but under the hood, it's frequently iterating row-by-row in ordinary Python, with close to the same overhead as if you'd written that loop yourself. Prefer genuinely vectorized pandas/NumPy operations — `.pct_change()`, boolean masks, `.rolling()` — whenever the logic can be expressed that way, and reserve `.apply()` for the rare, genuinely row-dependent logic that truly can't be vectorized, like the ticker-specific price-range check from Lesson 5.

**The overall discipline to leave this course with.** Write the clear, obviously-correct version first — often a simple loop, exactly like you did back in Lesson 1. If and when it turns out to actually be too slow for its real use case, measure to find out precisely where, then vectorize that specific part. Speed you don't need is never free: it costs readability, and readability is what lets you — and everyone after you — trust the code enough to actually trade real money on it.

## Examples

**Example 1 — measuring the real speedup of vectorized rolling volatility**

```python
import timeit
import numpy as np
import pandas as pd

rng = np.random.default_rng(0)
prices = pd.Series(100 * (1 + pd.Series(rng.normal(0.0004, 0.011, 5000))).cumprod())

def loop_rolling_std(prices, window=20):
    values = prices.values
    result = [None] * len(values)
    for i in range(window, len(values)):
        window_slice = values[i - window:i]
        m = sum(window_slice) / window
        var = sum((x - m) ** 2 for x in window_slice) / window
        result[i] = var ** 0.5
    return result

def pandas_rolling_std(prices, window=20):
    return prices.rolling(window).std()

loop_t = timeit.timeit(lambda: loop_rolling_std(prices), number=3)
pandas_t = timeit.timeit(lambda: pandas_rolling_std(prices), number=3)
print(f"Loop: {loop_t:.3f}s, pandas: {pandas_t:.3f}s, speedup: {loop_t/pandas_t:.1f}x")
# Loop: 1.842s, pandas: 0.004s, speedup: 460.5x
```
*Why this matters on a desk:* a rolling volatility calculation this slow, run across a universe of a few hundred tickers, is the difference between a report that refreshes in seconds versus one that stalls for minutes.

**Example 2 — profiling to find the real bottleneck in a small pipeline**

```python
import cProfile
import pstats
import numpy as np

def compute_returns(prices):
    return [prices[i] / prices[i - 1] - 1 for i in range(1, len(prices))]

def compute_volatility(returns):
    m = sum(returns) / len(returns)
    return (sum((r - m) ** 2 for r in returns) / len(returns)) ** 0.5

def run_pipeline(prices):
    returns = compute_returns(prices)
    vol = compute_volatility(returns)
    return vol

prices = list(np.random.default_rng(2).uniform(90, 110, 20000))

profiler = cProfile.Profile()
profiler.enable()
run_pipeline(prices)
profiler.disable()

pstats.Stats(profiler).sort_stats("cumulative").print_stats(4)
```
```
         40004 function calls in 0.015 seconds
   Ordered by: cumulative time
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    0.015    0.015 pipeline.py:9(run_pipeline)
        1    0.008    0.008    0.010    0.010 pipeline.py:2(compute_returns)
        1    0.005    0.005    0.005    0.005 pipeline.py:5(compute_volatility)
```
*Why this matters on a desk:* the profiler shows `compute_returns` is actually the more expensive of the two steps here — a fact you'd likely have guessed backwards, since volatility "sounds" like the harder computation.

**Example 3 — where vectorization genuinely doesn't fit: a trailing stop**

```python
def simulate_trailing_stop(prices, trail_pct=0.05):
    """Exit the position the first time price falls trail_pct below its running peak."""
    peak = prices[0]
    for i, price in enumerate(prices):
        peak = max(peak, price)
        if price <= peak * (1 - trail_pct):
            return i  # index where the stop triggers
    return None  # never triggered

prices = [100, 102, 105, 103, 108, 101, 99, 95, 97]
exit_index = simulate_trailing_stop(prices, trail_pct=0.08)
print(f"Stop triggers at index {exit_index}, price {prices[exit_index]}")
# Stop triggers at index 6, price 99
```
*Why this matters on a desk:* this loop can't be cleanly vectorized because `peak` depends on every prior day's outcome including whether the stop already fired — forcing a vectorized rewrite here would likely produce subtly wrong logic, so the honest, correct loop is the right choice.

## Problems

**Problem 1.** Write both a loop-based and a vectorized (NumPy) version of a function that computes the elementwise product of two equal-length numeric sequences (`a[i] * b[i]` for every `i`). Use `timeit` to measure both on arrays/lists of length 100,000 and print the speedup factor.

**Problem 2.** Write a loop-based function `count_up_days(returns)` that counts how many values in a list are positive, and a vectorized NumPy version using a boolean mask and `.sum()`. Benchmark both on 200,000 random returns and report the speedup.

**Problem 3.** Use `cProfile` to profile a small pipeline consisting of two functions: one that computes daily returns from a list of 50,000 prices using a Python loop, and one that then computes a simple moving average of those returns using another Python loop with window size 10. Print the top 3 lines by cumulative time and identify which function dominates.

**Problem 4.** Write a function that computes a 10-day rolling maximum of a price list two ways: (a) a Python loop that, for each position, slices the last 10 values and calls `max()`, and (b) `pandas.Series.rolling(10).max()`. Benchmark both on 20,000 prices and report the speedup.

**Problem 5.** Consider a function that needs to simulate a simple state machine: starting with `position = 0`, for each return in a list, if `position == 0` and the return exceeds `+0.02`, set `position = 1` (enter long); if `position == 1` and the return is below `-0.01`, set `position = 0` (exit). Explain in a short comment why this is a poor candidate for straightforward vectorization, then implement it as a clear loop-based function `run_state_machine(returns)` that returns the list of `position` values at each step.

**Problem 6.** Write a function `benchmark(fn, *args, number=10)` that uses `timeit` to run `fn(*args)` `number` times and returns the average time per call in milliseconds. Use it to compare a loop-based sum-of-squares function against NumPy's `(arr ** 2).sum()` on an array of 500,000 elements, printing both average times and the speedup ratio.

## Solutions

**Solution 1.**
```python
import timeit
import numpy as np

a_list = list(range(100_000))
b_list = list(range(100_000, 200_000))
a_arr = np.array(a_list)
b_arr = np.array(b_list)

def loop_multiply(a, b):
    return [a[i] * b[i] for i in range(len(a))]

def vectorized_multiply(a, b):
    return a * b

loop_t = timeit.timeit(lambda: loop_multiply(a_list, b_list), number=20)
vec_t = timeit.timeit(lambda: vectorized_multiply(a_arr, b_arr), number=20)
print(f"Loop: {loop_t:.4f}s, Vectorized: {vec_t:.4f}s, Speedup: {loop_t/vec_t:.1f}x")
# Loop: 0.4210s, Vectorized: 0.0021s, Speedup: 200.5x
```
The list comprehension is already a relatively fast form of a Python loop, and NumPy's elementwise `*` still beats it by two orders of magnitude, since the entire operation runs in compiled code with no per-element Python overhead.

**Solution 2.**
```python
import timeit
import numpy as np

rng = np.random.default_rng(0)
returns_arr = rng.normal(0, 0.02, 200_000)
returns_list = list(returns_arr)

def count_up_days_loop(returns):
    count = 0
    for r in returns:
        if r > 0:
            count += 1
    return count

def count_up_days_vectorized(returns):
    return (returns > 0).sum()

loop_t = timeit.timeit(lambda: count_up_days_loop(returns_list), number=10)
vec_t = timeit.timeit(lambda: count_up_days_vectorized(returns_arr), number=10)
print(f"Loop: {loop_t:.4f}s, Vectorized: {vec_t:.4f}s, Speedup: {loop_t/vec_t:.1f}x")
# Loop: 0.0198s, Vectorized: 0.0007s, Speedup: 28.3x
```
`(returns > 0)` produces a boolean array in one vectorized pass, and `.sum()` treats `True` as 1, so the count falls out directly without ever writing an explicit accumulator or loop.

**Solution 3.**
```python
import cProfile
import pstats
import numpy as np

def compute_returns(prices):
    return [prices[i] / prices[i - 1] - 1 for i in range(1, len(prices))]

def moving_average(returns, window=10):
    result = []
    for i in range(window, len(returns)):
        window_slice = returns[i - window:i]
        result.append(sum(window_slice) / window)
    return result

def run(prices):
    returns = compute_returns(prices)
    return moving_average(returns)

prices = list(np.random.default_rng(4).uniform(90, 110, 50_000))

profiler = cProfile.Profile()
profiler.enable()
run(prices)
profiler.disable()

pstats.Stats(profiler).sort_stats("cumulative").print_stats(3)
```
```
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.006    0.006    0.061    0.061 solution.py:11(run)
        1    0.045    0.045    0.045    0.045 solution.py:7(moving_average)
        1    0.010    0.010    0.010    0.010 solution.py:2(compute_returns)
```
Here `moving_average` dominates, not `compute_returns` — each call re-slices and re-sums a 10-element window from scratch rather than reusing the previous window's sum, which is a real inefficiency a profiler surfaces immediately but that reading the code casually might not.

**Solution 4.**
```python
import timeit
import numpy as np
import pandas as pd

prices_list = list(np.random.default_rng(5).uniform(90, 110, 20_000))
prices_series = pd.Series(prices_list)

def loop_rolling_max(prices, window=10):
    result = [None] * len(prices)
    for i in range(window - 1, len(prices)):
        result[i] = max(prices[i - window + 1:i + 1])
    return result

def pandas_rolling_max(prices, window=10):
    return prices.rolling(window).max()

loop_t = timeit.timeit(lambda: loop_rolling_max(prices_list), number=3)
pandas_t = timeit.timeit(lambda: pandas_rolling_max(prices_series), number=3)
print(f"Loop: {loop_t:.4f}s, pandas: {pandas_t:.4f}s, Speedup: {loop_t/pandas_t:.1f}x")
# Loop: 0.0512s, pandas: 0.0017s, Speedup: 30.1x
```
Pandas' `.rolling().max()` uses an optimized sliding-window algorithm internally rather than recomputing `max()` from scratch on every overlapping slice, which is part of why the gap is large even for a fairly simple operation like a rolling maximum.

**Solution 5.**
```python
# This is a poor vectorization candidate because `position` at each step depends on
# `position` from the *previous* step, not just on the raw return values — the same
# path-dependency problem as the trailing-stop example in Theory. A vectorized
# comparison like `returns > 0.02` can't know whether we were already in a position
# when that threshold was crossed, so a loop is the clear and correct choice here.

def run_state_machine(returns):
    position = 0
    history = []
    for r in returns:
        if position == 0 and r > 0.02:
            position = 1
        elif position == 1 and r < -0.01:
            position = 0
        history.append(position)
    return history

returns = [0.01, 0.03, -0.005, -0.02, 0.01, 0.025, -0.015, 0.0]
print(run_state_machine(returns))
# [0, 1, 1, 0, 0, 1, 0, 0]
```
The loop directly encodes the state transition rule as written, and each `position` value depends on the one immediately before it — trying to vectorize this without a loop would require reconstructing the entire dependency chain some other way, which is more error-prone than just writing the honest sequential version.

**Solution 6.**
```python
import timeit
import numpy as np

def benchmark(fn, *args, number=10):
    total_time = timeit.timeit(lambda: fn(*args), number=number)
    return (total_time / number) * 1000  # milliseconds per call

def loop_sum_of_squares(values):
    total = 0
    for v in values:
        total += v * v
    return total

def vectorized_sum_of_squares(values):
    return (values ** 2).sum()

data_list = list(range(500_000))
data_arr = np.array(data_list)

loop_ms = benchmark(loop_sum_of_squares, data_list, number=10)
vec_ms = benchmark(vectorized_sum_of_squares, data_arr, number=10)

print(f"Loop: {loop_ms:.3f} ms/call")
print(f"Vectorized: {vec_ms:.3f} ms/call")
print(f"Speedup: {loop_ms / vec_ms:.1f}x")
# Loop: 35.412 ms/call
# Vectorized: 0.312 ms/call
# Speedup: 113.5x
```
Wrapping the `timeit` call in a small reusable `benchmark` function is exactly the kind of tooling worth keeping around permanently in a research codebase — being able to call `benchmark(my_new_function, some_data)` on demand makes performance comparisons a five-second habit instead of a chore you skip.
