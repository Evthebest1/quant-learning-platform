---
title: "Writing Clean, Testable Quant Code"
order: 7
est_minutes: 25
---

## Theory

**What's actually at stake in this lesson.** Six lessons in, you can compute returns, clean messy data, and chart the results. This lesson is about a different skill: making sure the code that does all that is actually *trustworthy*. In quant work, a silent bug in a Sharpe ratio calculation doesn't crash your program — it just quietly produces a wrong number that looks entirely plausible, gets reported to a PM, and possibly drives real capital allocation. Clean, testable code is how you catch that before it ships; it's not about making your code prettier for its own sake.

**Habit 1: pure functions — starting from what can go wrong.** Consider a function that updates a running portfolio value:

```python
# Impure: depends on and mutates external state
portfolio_value = 100000

def apply_return(r):
    global portfolio_value
    portfolio_value *= (1 + r)
```

What makes this dangerous isn't that it's wrong today — it's that its behavior depends on something outside the function itself (the current value of `portfolio_value`), and calling it silently changes that external state. Call it twice by accident from two different places in a large notebook — an easy mistake to make — and your portfolio value is now corrupted, with no error message telling you so.

Compare it to a **pure function**: one whose output depends *only* on the values you pass in, with no hidden dependence on anything external and no side effects (it doesn't modify anything outside itself, print to the screen, or read a file).

```python
# Pure: same inputs always give the same output, no hidden state
def apply_return(value, r):
    return value * (1 + r)
```

Why does purity matter so much? Because a pure function is trivially testable — you call it with known inputs and check the output, and you can predict in advance exactly what should come back. The impure version requires you to mentally track the entire program's state just to reason about what one call does. The practical rule: push as much of your quant logic as possible into pure functions, and keep the impure, stateful parts — writing files, printing reports, mutating a running P&L — as a thin, obvious layer wrapped around them.

**Habit 2: checking inputs before trusting them.** A function that computes something meaningful should first check that its inputs actually make sense, before doing expensive or misleading work with them.

```python
def sharpe_ratio(returns, periods_per_year=252):
    assert len(returns) > 1, "Need at least 2 return observations"
    assert periods_per_year > 0, "periods_per_year must be positive"
    mean_r = sum(returns) / len(returns)
    std_r = (sum((r - mean_r) ** 2 for r in returns) / len(returns)) ** 0.5
    if std_r == 0:
        raise ValueError("Zero volatility: Sharpe ratio is undefined")
    return (mean_r / std_r) * (periods_per_year ** 0.5)
```

Notice there are two different tools here doing two different jobs, and mixing them up matters. `assert` is for catching **programmer errors** — conditions that should never be false if the rest of your code is written correctly, typically checked during development. `raise ValueError(...)` is for catching **legitimate runtime conditions** that a caller might genuinely hit with valid-looking but problematic data — like a real, flat return series that would otherwise produce a division by zero. Why does the distinction matter in practice? Because `assert` statements can be stripped out entirely when Python runs in an optimized mode — so if a check must always run, no matter how the code is deployed, it needs to be an explicit `if`/`raise`, not an `assert`.

**Habit 3: writing tests — the core idea before the code.** A **test** is code whose entire job is to check that your other code is correct. Before looking at how to write one, understand the mental move that makes a test useful: you don't just "run the function and see what happens." You deliberately construct an input where you *already know*, independently of the code, what the right answer should look like — and then you check that the function agrees with that known answer.

For example: feed a Sharpe ratio calculation a series of *near-constant, positive* returns. You don't need to run any code to know the answer should be a very large positive number — that's a property of the Sharpe ratio formula itself, predictable in advance. Here's that idea as an actual, dependency-free test function:

```python
def test_sharpe_ratio():
    # Known case: constant positive returns should give a very high Sharpe
    noisy_returns = [0.001, 0.0011, 0.0009, 0.001, 0.0012, 0.0009, 0.001, 0.001, 0.0011, 0.0009]
    result = sharpe_ratio(noisy_returns)
    assert result > 5, f"Expected a large Sharpe for near-constant positive returns, got {result}"

    # Mixed returns should give a moderate, finite result
    mixed = [0.02, -0.01, 0.015, -0.008, 0.01]
    result2 = sharpe_ratio(mixed)
    assert -10 < result2 < 10, f"Sharpe out of sane range: {result2}"

    print("All sharpe_ratio tests passed.")

test_sharpe_ratio()
```

**Habit 4: edge cases — where bugs like to hide.** An **edge case** is an input sitting right at the boundary of what's valid: an empty list, a single element, all-zero returns, all-identical values, a negative price. A function that handles "normal" data perfectly but crashes — or worse, silently misbehaves — on an empty list is a landmine sitting in your codebase. What would go wrong if you skipped testing these? You'd discover the bug for the first time during an actual market event, which is precisely when data tends to get weird and precisely when you can least afford a broken calculation.

**Habit 5: descriptive naming and small functions, revisited from Lesson 2.** A variable or function named `sr` tells a reader nothing; `sharpe_ratio` tells them everything without needing a comment. This connects directly to testability: a 60-line function doing five different things is nearly impossible to test in isolation, because any test of it is really testing five things tangled together at once. Break it into five small, named functions instead, and each one becomes independently checkable — the combination then becomes trivial to verify piece by piece. A useful tell: if you find yourself writing a comment like `# now compute the drawdown` in the middle of a long function, that's usually a signal the code under the comment wants to be its own named function.

**A practical workflow habit to take with you.** Whenever you fix a real bug, write a test that would have caught it *before* you touch the underlying fix, and confirm that test actually fails first (if it doesn't fail, it isn't testing the bug). This is called a **regression test**, and it permanently protects against that exact bug silently reappearing after some future refactor. Over a career, the accumulated pile of these tests becomes one of the most valuable assets in a quant codebase — quietly catching mistakes before they reach a live report or a live trading system.

## Examples

**Example 1 — a pure, validated function with tests**

```python
def annualized_return(period_return, periods_per_year=252):
    assert periods_per_year > 0, "periods_per_year must be positive"
    if period_return <= -1:
        raise ValueError("period_return of -100% or worse makes annualization undefined")
    return (1 + period_return) ** periods_per_year - 1

def test_annualized_return():
    assert abs(annualized_return(0.0, 252) - 0.0) < 1e-9
    assert annualized_return(0.001) > 0.20  # small daily gain compounds a lot
    print("annualized_return tests passed.")

test_annualized_return()
# annualized_return tests passed.
```
*Why this matters on a desk:* a zero-return input should always annualize to exactly zero — a trivially checkable property that catches sign errors or off-by-one exponent mistakes immediately.

**Example 2 — validating a position-sizing function against a known edge case**

```python
def position_size(equity, risk_pct, entry, stop):
    if entry == stop:
        raise ValueError("Entry and stop price cannot be equal (undefined risk per share)")
    risk_per_share = abs(entry - stop)
    return int(equity * risk_pct / risk_per_share)

def test_position_size():
    assert position_size(100_000, 0.01, 50, 48) == 500
    try:
        position_size(100_000, 0.01, 50, 50)
        assert False, "Expected ValueError for equal entry/stop"
    except ValueError:
        pass
    print("position_size tests passed.")

test_position_size()
# position_size tests passed.
```
*Why this matters on a desk:* testing that a bad input correctly *raises* an error, not just that good inputs give the right answer, is what stops a division-by-zero from silently becoming an infinite position size in production.

**Example 3 — breaking a monolithic function into small, testable pieces**

```python
def mean(values):
    return sum(values) / len(values)

def variance(values):
    m = mean(values)
    return sum((v - m) ** 2 for v in values) / len(values)

def volatility(values):
    return variance(values) ** 0.5

def test_stats_functions():
    data = [2, 4, 4, 4, 5, 5, 7, 9]
    assert mean(data) == 5.0
    assert abs(variance(data) - 4.0) < 1e-9
    assert abs(volatility(data) - 2.0) < 1e-9
    print("stats function tests passed.")

test_stats_functions()
# stats function tests passed.
```
*Why this matters on a desk:* each small function can be checked against a textbook example independently, so if a bug appears later you know immediately which single step to inspect rather than debugging one large tangled calculation.

## Problems

**Problem 1.** Write a pure function `compound_returns(returns)` that takes a list of period returns and returns the single total compounded return over the whole period (e.g. `[0.1, -0.05, 0.02]` compounds to `(1.1)(0.95)(1.02) - 1`). Then write a test function that checks it against a hand-computed example.

**Problem 2.** Write a function `win_rate(pnls)` that computes the fraction of positive values in a list, but raises a `ValueError` with a clear message if the input list is empty (division by zero would otherwise occur). Write tests covering both a normal case and the empty-list edge case (checking that the `ValueError` is actually raised).

**Problem 3.** Take this poorly-named, monolithic function and refactor it into two or three small, clearly-named functions, each doing one job: `def f(x): m = sum(x)/len(x); s = (sum((i-m)**2 for i in x)/len(x))**0.5; return (x[-1]-m)/s if s != 0 else 0`. (It computes the z-score of the last element relative to the whole series.) Write a test for your refactored version using a series where you can predict the answer.

**Problem 4.** Write a function `rolling_max_drawdown(values)` that computes the maximum drawdown for a list of prices (reuse or rewrite the logic from Lesson 2). Then write at least three tests: a monotonically increasing series (drawdown should be exactly 0), a monotonically decreasing series (drawdown should equal the total decline), and a single-element list (decide and document what a sensible answer is — should it raise, or return 0?).

**Problem 5.** Write a function `validate_returns(returns)` that checks a list of returns is non-empty, contains only numeric values, and that no single return is less than -1 (a -100%+ return is impossible for a long-only position and signals a data error). It should raise `ValueError` with a specific, descriptive message for each distinct failure case. Write three tests, one for each failure mode, verifying the correct message-triggering condition is caught.

**Problem 6.** Write a function `safe_sharpe(returns, periods_per_year=252)` that wraps your own Sharpe ratio calculation, returning `None` (rather than raising or crashing) if the input has fewer than 2 observations or zero volatility — appropriate behavior for a batch job processing hundreds of tickers where you don't want one bad ticker to crash the whole run. Write tests for: a normal case, a single-element input, and a constant (zero-volatility) input.

## Solutions

**Solution 1.**
```python
def compound_returns(returns):
    total = 1.0
    for r in returns:
        total *= (1 + r)
    return total - 1

def test_compound_returns():
    result = compound_returns([0.1, -0.05, 0.02])
    expected = (1.1) * (0.95) * (1.02) - 1
    assert abs(result - expected) < 1e-9, f"Got {result}, expected {expected}"
    print("compound_returns test passed.")

test_compound_returns()
# compound_returns test passed.
```
The test hand-computes the expected value using the same formula written out explicitly, then checks the function's output matches within a small floating-point tolerance — comparing floats with `==` directly is unreliable, so `abs(a - b) < 1e-9` is the standard pattern.

**Solution 2.**
```python
def win_rate(pnls):
    if len(pnls) == 0:
        raise ValueError("Cannot compute win rate of an empty list of trades")
    wins = sum(1 for p in pnls if p > 0)
    return wins / len(pnls)

def test_win_rate():
    assert win_rate([100, -50, 200, -10]) == 0.5
    try:
        win_rate([])
        assert False, "Expected ValueError on empty list"
    except ValueError:
        pass
    print("win_rate tests passed.")

test_win_rate()
# win_rate tests passed.
```
The `try`/`except`/`assert False` pattern is the standard way to test "this call should raise an error" without a testing framework — if the call doesn't raise, execution reaches the `assert False` and the test correctly fails.

**Solution 3.**
```python
def mean(values):
    return sum(values) / len(values)

def std(values):
    m = mean(values)
    return (sum((v - m) ** 2 for v in values) / len(values)) ** 0.5

def last_value_zscore(values):
    s = std(values)
    if s == 0:
        return 0
    return (values[-1] - mean(values)) / s

def test_last_value_zscore():
    data = [1, 2, 3, 4, 5]
    # mean=3, std=sqrt(2), last value 5 -> (5-3)/sqrt(2) = 1.4142...
    result = last_value_zscore(data)
    assert abs(result - 1.41421356) < 1e-6, f"Got {result}"
    print("last_value_zscore test passed.")

test_last_value_zscore()
# last_value_zscore test passed.
```
Splitting `f` into `mean`, `std`, and `last_value_zscore` makes each piece independently checkable against known statistics formulas, and the final function's name now actually describes what it computes instead of hiding behind a single letter.

**Solution 4.**
```python
def rolling_max_drawdown(values):
    if len(values) == 1:
        return 0.0  # documented: a single price has no drawdown by definition
    peak = values[0]
    worst = 0.0
    for v in values:
        peak = max(peak, v)
        dd = v / peak - 1
        worst = min(worst, dd)
    return worst

def test_rolling_max_drawdown():
    assert rolling_max_drawdown([100, 105, 110, 120]) == 0.0
    result_down = rolling_max_drawdown([100, 90, 80, 70])
    assert abs(result_down - (-0.30)) < 1e-9
    assert rolling_max_drawdown([100]) == 0.0
    print("rolling_max_drawdown tests passed.")

test_rolling_max_drawdown()
# rolling_max_drawdown tests passed.
```
We explicitly decided (and documented in a comment) that a single-element input returns `0.0` rather than raising, since "no drawdown observed yet" is a reasonable, unambiguous interpretation — the key lesson is that this decision was made deliberately and is now locked in by a test, rather than left as undefined behavior someone discovers by accident later.

**Solution 5.**
```python
def validate_returns(returns):
    if len(returns) == 0:
        raise ValueError("Returns list is empty")
    for r in returns:
        if not isinstance(r, (int, float)):
            raise ValueError(f"Non-numeric return found: {r!r}")
    if any(r < -1 for r in returns):
        raise ValueError("Found a return below -100%, which is impossible for a long position")
    return True

def test_validate_returns():
    assert validate_returns([0.01, -0.02, 0.03]) is True

    try:
        validate_returns([])
        assert False
    except ValueError as e:
        assert "empty" in str(e)

    try:
        validate_returns([0.01, "bad", 0.02])
        assert False
    except ValueError as e:
        assert "Non-numeric" in str(e)

    try:
        validate_returns([0.01, -1.5, 0.02])
        assert False
    except ValueError as e:
        assert "-100%" in str(e)

    print("validate_returns tests passed.")

test_validate_returns()
# validate_returns tests passed.
```
Each test doesn't just check that an error was raised — it checks the *content* of the error message matches the specific failure mode being tested, which protects against a bug where the wrong `ValueError` message accidentally gets triggered by the wrong condition.

**Solution 6.**
```python
def sharpe_ratio(returns, periods_per_year=252):
    mean_r = sum(returns) / len(returns)
    std_r = (sum((r - mean_r) ** 2 for r in returns) / len(returns)) ** 0.5
    return (mean_r / std_r) * (periods_per_year ** 0.5)

def safe_sharpe(returns, periods_per_year=252):
    if len(returns) < 2:
        return None
    mean_r = sum(returns) / len(returns)
    std_r = (sum((r - mean_r) ** 2 for r in returns) / len(returns)) ** 0.5
    if std_r == 0:
        return None
    return sharpe_ratio(returns, periods_per_year)

def test_safe_sharpe():
    normal = [0.01, -0.005, 0.015, -0.008, 0.02]
    assert safe_sharpe(normal) is not None

    assert safe_sharpe([0.01]) is None
    assert safe_sharpe([0.01, 0.01, 0.01, 0.01]) is None
    print("safe_sharpe tests passed.")

test_safe_sharpe()
# safe_sharpe tests passed.
```
`safe_sharpe` turns two failure modes (too little data, zero variance) into a plain `None` instead of an exception — the right tradeoff for a batch pipeline scanning many tickers, where you'd rather skip and log a ticker than crash the entire run; the original `sharpe_ratio` is left intact for contexts where you *do* want a hard failure to be visible immediately.
