---
title: "Coding Interviews for Quants"
order: 10
est_minutes: 40
---

## Theory

Almost every quant role now includes a coding round. For developers it's the main event; for researchers and traders it's a filter that checks you can turn an idea into correct, reasonably efficient code. Quant coding interviews differ from generic software interviews in two ways: the problems are often about data that looks like market data (prices, trades, order books), and you're frequently asked to **simulate** a probability question to check an answer. This lesson covers the core ideas: complexity, the handful of data structures that solve most problems, a problem-solving routine, and simulation. It builds on Stage 1's Python for Quants module, especially Vectorization vs Loops and Profiling.

### Step 1: Complexity, in plain words

**Time complexity** describes how the running time grows as the input size $n$ grows, ignoring constant factors. We write it in **big-O notation**:

- $O(1)$: constant time, independent of $n$ (looking up a key in a dictionary).
- $O(\log n)$: grows very slowly (binary search on sorted data, heap operations).
- $O(n)$: one pass through the data.
- $O(n \log n)$: sorting.
- $O(n^2)$: comparing every pair.

Number first. With $n = 1{,}000{,}000$ trades, an $O(n)$ pass does about a million basic steps, which takes a fraction of a second in Python. An $O(n^2)$ algorithm does about $10^{12}$, which would take hours. That gap is why interviewers ask for the complexity of every solution, and why "can you do better?" usually means "can you get from $O(n^2)$ to $O(n)$ or $O(n \log n)$?".

**Space complexity** is the same idea for memory: how much extra storage the algorithm needs.

### Step 2: Know the cost of Python's built-in operations

Many slow solutions are slow because of one hidden expensive operation:

| Operation | Cost |
|---|---|
| `x in some_list` | $O(n)$, scans the list |
| `x in some_set`, `d[key]` | $O(1)$ on average (hashing) |
| `list.append(x)` | $O(1)$ amortised |
| `list.pop(0)`, `list.insert(0, x)` | $O(n)$, shifts every element |
| `collections.deque` append or pop at either end | $O(1)$ |
| `sorted(xs)` | $O(n \log n)$ |
| `heapq.heappush`, `heapq.heappop` | $O(\log n)$ |

Replacing a list membership test inside a loop with a set membership test turns $O(n^2)$ into $O(n)$. This one swap solves a surprising number of interview questions.

### Step 3: The core data structures and when to reach for them

- **Hash map (dict) or set**: "have I seen this before?", counting, pairing values. Turns searches into $O(1)$ lookups.
- **Running state in a single pass**: keep the minimum so far, the maximum so far, or a running sum. Many "best time to trade" or "drawdown" problems are one pass with one or two variables.
- **Sliding window**: a fixed-size window over a sequence. Update a running sum by adding the new element and subtracting the one that left, instead of re-summing: $O(n)$ instead of $O(nk)$.
- **Heap (priority queue)**: repeatedly get the smallest or largest element, top $k$ items, running medians. Python's `heapq` is a min-heap; store negatives for a max-heap.
- **Sorting plus two pointers**: problems about pairs in sorted data.
- **Deque**: queues and windows where you add and remove at both ends.

### Step 4: A routine that works under pressure

1. **Clarify.** Input format, size, edge cases (empty input, ties, negative numbers). Ask what should happen on bad input.
2. **Give a brute-force solution first** and state its complexity. It proves you understand the problem.
3. **Improve.** Ask: what work is repeated? Can a dict remove a search? Can a running variable remove a nested loop?
4. **Code it cleanly.** Good names, small functions, no cleverness you can't explain.
5. **Test by hand** on a small example, including an edge case, walking through the variables out loud.
6. **State the final complexity** in time and space.

### Step 5: Correctness details interviewers watch for

- **Off-by-one errors** at window boundaries: say which indices a window covers.
- **Empty inputs**: what does your function return for `[]`?
- **Floating-point comparisons**: don't test floats with `==`; compare with a tolerance.
- **Integer division**: `7 // 2` is 3; `7 / 2` is 3.5.
- **Mutating a list while iterating over it**: avoid.

### Step 6: Simulation as a checking tool

Quant interviewers often say "now verify your probability answer by simulation". The pattern is always the same: repeat the random experiment many times with a seeded random number generator, count how often the event happens, and compare with your exact answer. The standard error of a simulated probability is about $\sqrt{p(1-p)/N}$ for $N$ trials; with $p = 0.1$ and $N = 100{,}000$ that's about $0.001$, so you should expect agreement to about two or three decimal places, not exactly. Stage 1's Simulation and Monte Carlo Basics covers this in depth.

### Step 7: Pandas and NumPy questions

Researcher interviews may also ask you to manipulate data with pandas or NumPy: compute returns from prices, group by ticker, merge two tables, resample to daily. The same rules apply: avoid Python loops over rows where a vectorised operation exists (`df["px"].pct_change()`, `groupby`, `rolling`), and be ready to explain what happens to missing values. Stage 1's Pandas for Time Series and Tabular Data is the reference.

## Examples

### Example 1: Best single trade

Question: "Given a list of daily prices, return the largest profit from one buy followed by one later sell (0 if no profit is possible)."

**Model thought process.** "Brute force: try every buy day and every later sell day, $O(n^2)$. Better: walk through the prices once, keeping the lowest price so far; at each day the best sale today is today's price minus that low. $O(n)$ time, $O(1)$ space."

```python
def max_profit(prices):
    best, low = 0.0, float("inf")
    for p in prices:
        low = min(low, p)
        best = max(best, p - low)
    return best

print(max_profit([100, 103, 98, 101, 107, 104]))
# 9  (buy at 98, sell at 107)
```

Edge cases to mention: an empty list returns 0.0; a strictly falling list returns 0.

### Example 2: Verifying a probability by simulation

Question: "Earlier you said the expected maximum of two dice is 161/36. Check it by simulation."

```python
import random

def sim_ev(n_trials=100_000, seed=0):
    rng = random.Random(seed)
    total = 0
    for _ in range(n_trials):
        a, b = rng.randint(1, 6), rng.randint(1, 6)
        total += max(a, b)
    return total / n_trials

print(round(sim_ev(), 3), round(161 / 36, 3))
# 4.462 4.472
```

The simulated value differs from the exact one in the second decimal. Say why that's fine: the standard deviation of the maximum is about 1.4, so the standard error with 100,000 trials is about $1.4 / \sqrt{100{,}000} \approx 0.0044$, and a gap of 0.01 is about two standard errors, plausible sampling noise. More trials would tighten it.

### Example 3: Top $k$ trades by size

Question: "Given a stream of trade sizes, return the $k$ largest, in descending order."

**Model thought process.** "Sorting everything is $O(n \log n)$. A min-heap of size $k$ is better: keep the $k$ largest seen so far, and the heap's root is the smallest of them. Each new trade either replaces the root or is discarded. $O(n \log k)$ time, $O(k)$ space, and it works on a stream that doesn't fit in memory."

```python
import heapq

def top_k(sizes, k):
    heap = []
    for s in sizes:
        if len(heap) < k:
            heapq.heappush(heap, s)
        elif s > heap[0]:
            heapq.heapreplace(heap, s)
    return sorted(heap, reverse=True)

print(top_k([500, 120, 900, 300, 750, 60, 810], 3))
# [900, 810, 750]
```

## Problems

**Problem 1.** Write an $O(n)$ function that returns the maximum drawdown of a price series: the largest percentage fall from a running peak to a later price. Test it on `[100, 120, 90, 110, 80, 130]`.

**Problem 2.** Given a list of trade P&Ls (integers), count the number of pairs $(i, j)$ with $i < j$ whose P&Ls sum to exactly zero. Give an $O(n)$ solution and test it on `[5, -5, 3, -3, 5, 0, 0]`.

**Problem 3.** Write an $O(n)$ function for the rolling mean with window $k$ (output starts once the first full window is available). What is the complexity of the naive approach that re-sums each window?

**Problem 4.** What's the time complexity of this function, and how would you make it $O(n)$?

```python
def common_tickers(a, b):
    out = []
    for t in a:
        if t in b and t not in out:
            out.append(t)
    return out
```

**Problem 5.** Write a seeded simulation estimating the probability that three dice sum to at least 15, and compare it with the exact value computed by enumeration.

**Problem 6.** Write a function that returns the running median of a stream of numbers after each new number, in $O(\log n)$ time per update. Test it on `[5, 2, 8, 1, 9]`.

## Solutions

**Solution 1.** Track the running peak and the largest fall from it.

```python
def max_drawdown(prices):
    peak = prices[0]
    mdd = 0.0
    for p in prices:
        peak = max(peak, p)
        mdd = max(mdd, (peak - p) / peak)
    return mdd

print(max_drawdown([100, 120, 90, 110, 80, 130]))
# 0.3333333333333333  (from 120 down to 80)
```

$O(n)$ time, $O(1)$ space. Note that the drop from 100 to 90 is not the answer: drawdown is measured from the running peak (120), and the later 80 is lower still. The same function appears in Stage 4's Evaluating a Strategy lesson.

**Solution 2.** For each value, the number of earlier values equal to its negative is the number of new pairs it completes. Keep a counter of values seen.

```python
from collections import Counter

def zero_sum_pairs(pnls):
    seen = Counter()
    count = 0
    for x in pnls:
        count += seen[-x]
        seen[x] += 1
    return count

print(zero_sum_pairs([5, -5, 3, -3, 5, 0, 0]))
# 4
```

The pairs are: the first 5 with $-5$, the second 5 with $-5$, 3 with $-3$, and the two zeros. Counting before adding the current value is what handles zeros correctly (a zero doesn't pair with itself). $O(n)$ time and space. The brute-force double loop is $O(n^2)$.

**Solution 3.** Add the new element, subtract the one leaving the window.

```python
def rolling_mean(xs, k):
    out = []
    window_sum = 0.0
    for i, x in enumerate(xs):
        window_sum += x
        if i >= k:
            window_sum -= xs[i - k]
        if i >= k - 1:
            out.append(window_sum / k)
    return out

print(rolling_mean([1, 2, 3, 4, 5, 6], 3))
# [2.0, 3.0, 4.0, 5.0]
```

$O(n)$. The naive version sums $k$ elements for each of about $n$ windows: $O(nk)$. With very long series, running sums can accumulate floating-point error; recomputing the sum from scratch occasionally fixes that.

**Solution 4.** `t in b` scans list `b`: $O(m)$ where $m$ is the length of `b`. `t not in out` scans `out`. For each of the $n$ elements of `a` that's $O(n \cdot m)$ overall, $O(n^2)$ when the lists are similar in size. Fix with sets:

```python
def common_tickers(a, b):
    b_set = set(b)
    seen = set()
    out = []
    for t in a:
        if t in b_set and t not in seen:
            seen.add(t)
            out.append(t)
    return out
```

$O(n + m)$ time, and it keeps the order of first appearance in `a`. If order doesn't matter, `list(set(a) & set(b))` is shorter.

**Solution 5.**

```python
import random
from itertools import product

def p_sum_at_least(threshold=15, n_trials=200_000, seed=42):
    rng = random.Random(seed)
    hits = sum(
        rng.randint(1, 6) + rng.randint(1, 6) + rng.randint(1, 6) >= threshold
        for _ in range(n_trials)
    )
    return hits / n_trials

exact = sum(sum(r) >= 15 for r in product(range(1, 7), repeat=3)) / 216
print(round(p_sum_at_least(), 4), round(exact, 4))
# 0.0921 0.0926
```

Exact: sums 15, 16, 17, 18 occur in $10 + 6 + 3 + 1 = 20$ of 216 outcomes, so $20/216 = 5/54 \approx 0.0926$. The simulation's standard error is $\sqrt{0.0926 \times 0.9074 / 200{,}000} \approx 0.00065$, and the gap of 0.0005 is within one standard error.

**Solution 6.** Keep two heaps: a max-heap `low` for the smaller half (stored as negatives) and a min-heap `high` for the larger half, balanced so `low` has the same number of elements or one more.

```python
import heapq

def running_median(stream):
    low, high = [], []   # low: max-heap (negated), high: min-heap
    out = []
    for x in stream:
        if not low or x <= -low[0]:
            heapq.heappush(low, -x)
        else:
            heapq.heappush(high, x)
        if len(low) > len(high) + 1:
            heapq.heappush(high, -heapq.heappop(low))
        elif len(high) > len(low):
            heapq.heappush(low, -heapq.heappop(high))
        if len(low) > len(high):
            out.append(-low[0])
        else:
            out.append((-low[0] + high[0]) / 2)
    return out

print(running_median([5, 2, 8, 1, 9]))
# [5, 3.5, 5, 3.5, 5]
```

Each update does a constant number of heap operations, so $O(\log n)$ per element. Re-sorting after every element would be $O(n \log n)$ per element.
