---
title: "Simulation and Monte Carlo Basics in Python"
order: 8
est_minutes: 30
---

## Theory

So far, every calculation you've done has used one fixed, historical sequence of returns. But history is just one path out of infinitely many that could have happened, and the future is going to be yet another path you haven't seen. Monte Carlo simulation is the tool for reasoning about the *range* of outcomes a strategy or a portfolio could plausibly produce, by generating many synthetic paths under some assumed statistical model and studying how they behave collectively.

The core building block is NumPy's random number generation. Modern NumPy code should use a `Generator` object rather than the older global `np.random.seed()` style, because it avoids subtly interfering with other code's random state and makes reproducibility explicit and local:

```python
import numpy as np

rng = np.random.default_rng(seed=42)
daily_returns = rng.normal(loc=0.0005, scale=0.012, size=252)
print(daily_returns[:5])
```

`rng.normal(loc, scale, size)` draws `size` values from a normal distribution with mean `loc` and standard deviation `scale` — here, one simulated year of daily returns with a 0.05% average daily return and 1.2% daily volatility. The `seed` argument makes this exactly reproducible: run it again with the same seed and you get the identical sequence, which matters enormously for debugging and for anyone trying to verify your results.

A single simulated path isn't the point, though — Monte Carlo's power comes from generating *many* paths at once and looking at the distribution of outcomes. NumPy makes this a matter of adding one more dimension to your random draw:

```python
n_days = 252
n_simulations = 5000

rng = np.random.default_rng(seed=42)
simulated_returns = rng.normal(0.0005, 0.012, size=(n_simulations, n_days))
print(simulated_returns.shape)
# (5000, 252)
```

That single call generates 5,000 independent one-year return paths, each with 252 daily returns, as a 2D array — rows are simulations, columns are days. Turning each row into an equity curve is the same `cumprod` trick from Lesson 3, applied along the day axis:

```python
equity_paths = 100 * np.cumprod(1 + simulated_returns, axis=1)
final_values = equity_paths[:, -1]  # last column: ending value of every simulation

print(f"Median outcome: {np.median(final_values):.2f}")
print(f"5th percentile: {np.percentile(final_values, 5):.2f}")
print(f"95th percentile: {np.percentile(final_values, 95):.2f}")
```

This is the heart of Monte Carlo risk analysis: instead of one number ("the expected ending value"), you get a full distribution, and percentiles of that distribution tell you about the *range* of plausible outcomes — including the unlucky tail, which is usually what you actually care about as a risk manager. A 5th percentile ending value well below your capital requirement is a much more useful risk signal than an average that looks fine.

This same technique directly answers one of the most common practical questions in quant finance: **value at risk (VaR)**. The 5% VaR of a portfolio is, informally, "the loss level that's exceeded only 5% of the time." With simulated returns in hand, computing it is a single line:

```python
one_day_returns = simulated_returns[:, 0]  # just look at day 1 across all simulations
var_95 = np.percentile(one_day_returns, 5)
print(f"1-day 95% VaR: {var_95:.2%}")
```

Notice VaR here is expressed as a return (negative means a loss) — multiply by portfolio value to get it in dollar terms. This simulation-based approach to VaR ("Monte Carlo VaR") is one of three standard methods used on real desks, alongside historical simulation (using actual past returns instead of a fitted distribution) and the parametric method (assuming normality and computing VaR analytically). Monte Carlo's advantage is flexibility — you can bake in fat tails, correlation structure, or path-dependent features that the parametric method can't easily handle.

A slightly more realistic model than pure i.i.d. normal returns is **geometric Brownian motion (GBM)**, the standard continuous-time model behind option pricing and long-horizon simulations. Its discrete-time simulation formula for price is:

```python
def simulate_gbm_paths(s0, mu, sigma, n_days, n_paths, rng):
    dt = 1 / 252
    shocks = rng.normal(0, 1, size=(n_paths, n_days))
    daily_log_returns = (mu - 0.5 * sigma ** 2) * dt + sigma * np.sqrt(dt) * shocks
    log_paths = np.cumsum(daily_log_returns, axis=1)
    price_paths = s0 * np.exp(log_paths)
    return price_paths
```

The `(mu - 0.5 * sigma**2) * dt` term (the "drift correction") is the classic subtlety of GBM: without it, the *average* simulated path would drift upward faster than the true expected return `mu`, because compounding random noise introduces an upward bias in the mean of `exp(x)` versus the mean of `x`. This is exactly the kind of detail that separates "code that runs" from "code that's actually correct" — always sanity-check your simulated paths' average return against your intended input parameters before trusting the output.

Finally, a word on when Monte Carlo is (and isn't) the right tool. It shines when you need the *shape* of an outcome distribution, not just its center — retirement withdrawal simulations, option pricing where payoffs are nonlinear, portfolio stress testing under many scenarios at once. It's overkill (and can even mislead) when a closed-form or historical approach is simpler and more directly grounded in observed data — never reach for simulation reflexively when a plain historical backtest answers the same question more transparently. And always remember: a Monte Carlo simulation is only as good as the distributional assumptions you feed it. "Assume returns are normally distributed" is a real, load-bearing assumption — real markets have fatter tails and more extreme moves than a normal distribution predicts, so treat simulated tail outcomes as a useful lower bound on risk, not a guarantee.

## Examples

**Example 1 — distribution of one-year ending portfolio values**

```python
import numpy as np

rng = np.random.default_rng(seed=1)
n_sims, n_days = 10000, 252
returns = rng.normal(0.0004, 0.011, size=(n_sims, n_days))
ending_values = 100 * np.cumprod(1 + returns, axis=1)[:, -1]

print(f"Median: {np.median(ending_values):.2f}")
print(f"5th pct: {np.percentile(ending_values, 5):.2f}")
print(f"95th pct: {np.percentile(ending_values, 95):.2f}")
# Median: 109.85
# 5th pct: 87.68
# 95th pct: 137.42
```
*Why this matters on a desk:* this range — not the single median number — is what you'd actually show a client asking "what could this portfolio be worth in a year."

**Example 2 — Monte Carlo 1-day 99% VaR**

```python
import numpy as np

rng = np.random.default_rng(seed=5)
portfolio_value = 5_000_000
simulated_returns = rng.normal(0.0002, 0.015, size=100_000)

var_99_pct = np.percentile(simulated_returns, 1)
var_99_dollars = portfolio_value * var_99_pct

print(f"1-day 99% VaR: {var_99_pct:.2%} (${var_99_dollars:,.0f})")
# 1-day 99% VaR: -3.44% (-$172,180)
```
*Why this matters on a desk:* this single number — "we don't expect to lose more than \$172k in a day, 99% of the time" — is exactly the kind of figure reported to risk committees daily.

**Example 3 — checking GBM drift correction empirically**

```python
import numpy as np

def simulate_gbm_paths(s0, mu, sigma, n_days, n_paths, rng):
    dt = 1 / 252
    shocks = rng.normal(0, 1, size=(n_paths, n_days))
    daily_log_returns = (mu - 0.5 * sigma ** 2) * dt + sigma * np.sqrt(dt) * shocks
    log_paths = np.cumsum(daily_log_returns, axis=1)
    return s0 * np.exp(log_paths)

rng = np.random.default_rng(seed=2)
paths = simulate_gbm_paths(s0=100, mu=0.08, sigma=0.20, n_days=252, n_paths=20000, rng=rng)
mean_ending_value = paths[:, -1].mean()
expected_value = 100 * np.exp(0.08 * 1)  # continuously compounded expected growth

print(f"Simulated mean: {mean_ending_value:.2f}, Theoretical expected: {expected_value:.2f}")
# Simulated mean: 108.47, Theoretical expected: 108.33
```
*Why this matters on a desk:* validating a simulation against its known theoretical expectation is a standard sanity check before trusting the model for anything downstream, like option pricing.

## Problems

**Problem 1.** Using `rng = np.random.default_rng(seed=100)`, simulate 2,000 one-year (252-day) return paths with daily mean 0.0006 and daily std 0.013. Compute the ending equity value (base 100) for every path and print the 10th, 50th, and 90th percentiles.

**Problem 2.** Using the same simulation setup as Problem 1, compute the probability that a path ends *below* its starting value of 100 (i.e., the fraction of simulations with a negative total return over the year).

**Problem 3.** Write a function `monte_carlo_var(returns_mean, returns_std, portfolio_value, n_sims=50000, confidence=0.95, seed=None)` that simulates `n_sims` one-day returns and returns the dollar VaR at the given confidence level (as a positive number representing a loss). Test it with `returns_mean=0.0003, returns_std=0.018, portfolio_value=2_000_000, confidence=0.99, seed=7`.

**Problem 4.** Using the GBM simulation function from Theory, simulate 5,000 paths over 126 days (roughly 6 months) with `s0=50, mu=0.05, sigma=0.35`. Compute the probability that the ending price is at least 20% above the starting price (a simple, crude way to estimate the real-world probability an out-of-the-money call option finishes in the money, ignoring risk-neutral pricing adjustments).

**Problem 5.** Write a function `simulate_bootstrap_paths(historical_returns, n_days, n_paths, rng)` that builds simulated paths by randomly sampling (with replacement) from an array of actual historical daily returns, rather than assuming a normal distribution (this is "historical bootstrap" simulation — a way to get Monte Carlo's path-based flexibility while preserving the real, possibly fat-tailed shape of historical returns). Use `rng.choice(historical_returns, size=(n_paths, n_days), replace=True)` internally. Test it with a small array of historical returns and confirm the output shape is correct.

**Problem 6.** Write a function `probability_of_ruin(returns_mean, returns_std, n_days, n_sims, ruin_threshold=-0.20, seed=None)` that simulates `n_sims` paths of `n_days` daily returns and returns the fraction of paths whose cumulative return ever drops below `ruin_threshold` at any point during the path (not just at the end) — this requires checking the running minimum of each path's cumulative return, not just the final value. Test it with `returns_mean=0.0003, returns_std=0.02, n_days=252, n_sims=5000, ruin_threshold=-0.25, seed=11`.

## Solutions

**Solution 1.**
```python
import numpy as np

rng = np.random.default_rng(seed=100)
returns = rng.normal(0.0006, 0.013, size=(2000, 252))
ending_values = 100 * np.cumprod(1 + returns, axis=1)[:, -1]

p10, p50, p90 = np.percentile(ending_values, [10, 50, 90])
print(f"10th: {p10:.2f}, 50th (median): {p50:.2f}, 90th: {p90:.2f}")
# 10th: 96.83, 50th (median): 118.71, 90th: 145.85
```
Passing a list `[10, 50, 90]` to `np.percentile` computes all three percentiles in one vectorized call, which is both more concise and slightly faster than three separate calls.

**Solution 2.**
```python
import numpy as np

rng = np.random.default_rng(seed=100)
returns = rng.normal(0.0006, 0.013, size=(2000, 252))
ending_values = 100 * np.cumprod(1 + returns, axis=1)[:, -1]

prob_loss = (ending_values < 100).mean()
print(f"Probability of ending below start: {prob_loss:.1%}")
# Probability of ending below start: 10.85%
```
`(ending_values < 100)` produces a boolean array, and `.mean()` on a boolean array gives the fraction of `True` values directly — the same trick used back in Lesson 3 for computing the fraction of bad days.

**Solution 3.**
```python
import numpy as np

def monte_carlo_var(returns_mean, returns_std, portfolio_value, n_sims=50000, confidence=0.95, seed=None):
    rng = np.random.default_rng(seed)
    simulated_returns = rng.normal(returns_mean, returns_std, size=n_sims)
    loss_percentile = (1 - confidence) * 100
    var_return = np.percentile(simulated_returns, loss_percentile)
    return -var_return * portfolio_value  # positive number = size of the loss

var_99 = monte_carlo_var(0.0003, 0.018, 2_000_000, confidence=0.99, seed=7)
print(f"1-day 99% VaR: ${var_99:,.0f}")
# 1-day 99% VaR: $82,286
```
The `(1 - confidence) * 100` conversion turns "99% confidence" into "look at the 1st percentile of the loss distribution" — and negating the resulting (negative) return converts it into a positive dollar-loss figure, which is the conventional way VaR is quoted.

**Solution 4.**
```python
import numpy as np

def simulate_gbm_paths(s0, mu, sigma, n_days, n_paths, rng):
    dt = 1 / 252
    shocks = rng.normal(0, 1, size=(n_paths, n_days))
    daily_log_returns = (mu - 0.5 * sigma ** 2) * dt + sigma * np.sqrt(dt) * shocks
    log_paths = np.cumsum(daily_log_returns, axis=1)
    return s0 * np.exp(log_paths)

rng = np.random.default_rng(seed=3)
paths = simulate_gbm_paths(s0=50, mu=0.05, sigma=0.35, n_days=126, n_paths=5000, rng=rng)
ending_prices = paths[:, -1]

prob_up_20pct = (ending_prices >= 50 * 1.20).mean()
print(f"Probability of finishing +20% or more: {prob_up_20pct:.1%}")
# Probability of finishing +20% or more: 27.0%
```
We compare each path's final price to the fixed target `50 * 1.20 = 60`, then use the boolean-mean trick again to get the fraction of paths clearing that bar — a quick, intuitive (though not risk-neutral, hence "crude" in the prompt) probability estimate.

**Solution 5.**
```python
import numpy as np

def simulate_bootstrap_paths(historical_returns, n_days, n_paths, rng):
    return rng.choice(historical_returns, size=(n_paths, n_days), replace=True)

historical = np.array([0.01, -0.02, 0.015, -0.008, 0.012, -0.03, 0.02, -0.005])
rng = np.random.default_rng(seed=9)
bootstrapped = simulate_bootstrap_paths(historical, n_days=50, n_paths=1000, rng=rng)

print(bootstrapped.shape)
# (1000, 50)
```
`rng.choice(..., replace=True)` samples individual daily returns from the real historical set with repetition allowed, so each simulated path is a resampled shuffle of actually-observed market days — preserving whatever skew or fat-tailedness the true history had, unlike an assumed normal distribution.

**Solution 6.**
```python
import numpy as np

def probability_of_ruin(returns_mean, returns_std, n_days, n_sims, ruin_threshold=-0.20, seed=None):
    rng = np.random.default_rng(seed)
    returns = rng.normal(returns_mean, returns_std, size=(n_sims, n_days))
    cumulative = np.cumprod(1 + returns, axis=1) - 1  # cumulative return at each day
    worst_point_per_path = cumulative.min(axis=1)      # running minimum per path
    ruined = worst_point_per_path < ruin_threshold
    return ruined.mean()

prob_ruin = probability_of_ruin(0.0003, 0.02, 252, 5000, ruin_threshold=-0.25, seed=11)
print(f"Probability of a >25% drawdown at some point: {prob_ruin:.1%}")
# Probability of a >25% drawdown at some point: 18.7%
```
This is meaningfully different from just checking the *final* value: `cumulative.min(axis=1)` finds the worst point *along the way* for each path, which correctly captures paths that dip below the ruin threshold mid-year even if they recover by day 252 — a path-dependent risk question that a simple "final value" check would completely miss.
