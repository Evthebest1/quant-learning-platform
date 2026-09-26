---
title: "Returns and Stationarity"
order: 1
est_minutes: 28
---

## Theory

A **time series** is simply a sequence of numbers recorded in time order: a stock's closing price every day, the EUR/USD rate every minute, a bond yield every week. Stage 1 statistics mostly treated data as a bag of independent draws, where the order didn't matter. In a time series the order is the whole point — today's value sits right next to yesterday's, and the question "does yesterday tell me anything about today?" is exactly what traders care about. This module builds the toolkit for answering that question. It starts with the most basic decision of all: *which* series should you actually model?

### Step 1: Why we don't model prices directly

Suppose you want to estimate "the average level" of a stock. You take its daily closing prices over four years and compute a mean. Then you split the sample in half and compute the mean of each half.

![Two stacked panels: the top shows a simulated price path with clearly different first-half and second-half means marked by dashed lines; the bottom shows the same period's log returns hovering around one flat mean line in both halves](/diagrams/stage-3/time-series-analysis/01-prices-vs-returns-stationarity.svg)

For a typical stock, those two numbers will be very different — the stock drifted from one region to another, exactly like the top panel. Neither number is "the" average in any useful sense, and next year's prices will probably wander somewhere else entirely. This is the core problem with price levels: they don't settle around a fixed value. Their statistical properties depend on *when* you look. Anything you estimate from the past — a mean, a spread, a correlation — may simply not apply in the future. A model fitted to such a series is fitting a moving target.

### Step 2: Returns — measuring change instead of level

The fix is to model how much the price *changes* rather than where it sits. The **simple return** from day $t-1$ to day $t$ is

$$R_t = \frac{P_t - P_{t-1}}{P_{t-1}} = \frac{P_t}{P_{t-1}} - 1$$

where $P_t$ is the price on day $t$. Concrete numbers: a stock goes from 100 to 105, then from 105 to 99.75. The first simple return is $105/100 - 1 = 0.05$ (5%), the second is $99.75/105 - 1 = -0.05$ (−5%). Notice something annoying: +5% then −5% does *not* bring you back to 100; you end at 99.75. Simple returns don't add up across time.

### Step 3: Log returns — the version quants actually use

The **log return** is defined as

$$r_t = \ln\left(\frac{P_t}{P_{t-1}}\right) = \ln P_t - \ln P_{t-1}$$

For the same path: $\ln(105/100) = 0.04879$ and $\ln(99.75/105) = -0.05129$. Add them: $-0.00250$, which is exactly $\ln(99.75/100)$. That's the key property — **log returns add across time**. The log return over a week is the sum of the five daily log returns, because all the intermediate prices cancel:

$$\ln\frac{P_t}{P_{t-5}} = r_{t-4} + r_{t-3} + r_{t-2} + r_{t-1} + r_t$$

Two more reasons they're the default:

- For small moves, log and simple returns are nearly identical ($0.04879$ versus $0.05$), so intuition carries over.
- Sums of random variables are what the Central Limit Theorem and most time-series models are built for. A model of log returns is a model of *additive* shocks, which is mathematically much easier than a model of multiplicative ones.

To go back from a log return to a simple return, use $R = e^{r} - 1$.

### Step 4: What "stationary" means

Now we can name the property prices lack. A time series $x_t$ is **(weakly) stationary** if three things stay the same no matter which stretch of time you look at:

1. **Constant mean:** $E[x_t] = \mu$ for every $t$.
2. **Constant variance:** $\text{Var}(x_t) = \sigma^2$ for every $t$.
3. **Covariance depends only on the gap:** $\text{Cov}(x_t, x_{t-k})$ depends only on the **lag** $k$ (how many steps apart the two values are), not on $t$ itself.

In words: the series has a stable "personality." The relationship between Monday and Tuesday is the same as between Thursday and Friday, this year and ten years ago. That stability is what makes estimation meaningful — if the mean is the same everywhere, then averaging over the past genuinely tells you about the future.

Daily log returns are *approximately* stationary: they hover around a mean near zero, with a spread that (as we'll see in Lesson 5) changes over time but doesn't trend off to infinity. Prices are not stationary. That's why nearly every model in this module takes returns, not prices, as input.

### Step 5: The random walk — the classic non-stationary series

Why exactly do prices fail the test? A simple model makes it precise. Let the log price follow

$$p_t = p_{t-1} + \varepsilon_t$$

where each $\varepsilon_t$ is an independent shock with mean $0$ and variance $\sigma^2$. This is a **random walk**: each step starts from wherever the last step ended. Starting from $p_0 = 0$, after $t$ steps $p_t = \varepsilon_1 + \dots + \varepsilon_t$, so

$$\text{Var}(p_t) = t\sigma^2$$

The variance *grows with time*. After 100 steps with $\sigma = 1$ the variance is 100 (standard deviation 10); after 400 steps it's 400 (standard deviation 20). Condition 2 fails, so the random walk is not stationary. A shock never fades — it permanently shifts every future value. Such a series is said to have a **unit root** (the coefficient on $p_{t-1}$ is exactly 1; Lesson 3 explains why that number matters).

But look at the *change*: $p_t - p_{t-1} = \varepsilon_t$. The first difference of a random walk is pure, stationary noise. Taking the difference of a series is called **differencing**, and a series that becomes stationary after one difference is called **integrated of order one**, written I(1). Log prices are (roughly) I(1); log returns — their first difference — are I(0), meaning already stationary.

### Step 6: Testing for stationarity

Eyeballing a chart is a start: a stationary series keeps crossing back through its mean; a non-stationary one wanders off for long stretches. The formal tool is the **Augmented Dickey–Fuller (ADF) test**. Its null hypothesis is "the series has a unit root" (non-stationary). A strongly negative test statistic lets you reject that and conclude the series is stationary. For a stock price you'll almost always *fail* to reject; for its returns you'll almost always reject decisively. We'll use a hand-built version of this test in Lesson 6, where it becomes the key tool for pairs trading.

### Step 7: Why this matters on a desk

Two classic mistakes come from ignoring stationarity:

- **Spurious regression.** Regress one trending price series on another unrelated one and you'll often get a high $R^2$ and a "significant" slope — purely because both happen to wander. The relationship is an illusion and falls apart out of sample. Returns-on-returns regressions don't have this problem.
- **Unstable parameters.** A mean-reversion strategy that assumes a price "returns to its average" will get destroyed if the price is actually a random walk: there is no average to return to.

The exception is the interesting part. Sometimes a *combination* of non-stationary prices is stationary — the spread between two closely linked stocks, say. That's cointegration (Lesson 6), and it's the statistical backbone of pairs trading. For now, the rule is: before you model anything, ask whether it is stationary, and if not, transform it until it is.

## Examples

**Example 1: Simple versus log returns over a round trip.**
A stock goes from 50 to 55 and back to 50. Simple returns: $55/50 - 1 = 0.10$, then $50/55 - 1 = -0.0909$. Averaging them gives $+0.0045$, suggesting a small gain — but you made nothing. Log returns: $\ln(1.1) = 0.09531$, then $\ln(50/55) = -0.09531$. They sum to exactly $0$, correctly reporting no net change.

*Why this matters on a desk:* averaging simple returns overstates performance whenever returns are volatile. Quants compute and aggregate in log returns, then convert back to a simple return with $e^r - 1$ only when reporting a P&L number to a human.

**Example 2: Prices drift, returns don't.**
We simulate 1000 days of log returns (mean 0.0005, standard deviation 0.01), build a price path from them, and compare the first 500 days with the last 500.

```python
import numpy as np

rng = np.random.default_rng(7)
log_ret = rng.normal(0.0005, 0.01, size=1000)   # 1000 days of log returns
prices = 100 * np.exp(np.cumsum(log_ret))       # price path built from them

first, second = slice(0, 500), slice(500, 1000)
print("price  mean, 1st half vs 2nd half:",
      round(prices[first].mean(), 2), round(prices[second].mean(), 2))
print("return mean, 1st half vs 2nd half:",
      round(log_ret[first].mean(), 5), round(log_ret[second].mean(), 5))
print("return std,  1st half vs 2nd half:",
      round(log_ret[first].std(), 5), round(log_ret[second].std(), 5))
```

Output:

```
price  mean, 1st half vs 2nd half: 82.42 66.01
return mean, 1st half vs 2nd half: -0.00078 0.00034
return std,  1st half vs 2nd half: 0.00937 0.00942
```

The two price means differ by 16 points — the "average price" depends on which window you picked. The return standard deviations are almost identical across halves, and both return means are tiny numbers near zero (their difference is well within sampling noise for 500 days at 1% daily volatility).

*Why this matters on a desk:* any statistic you plan to use for trading must be stable across sub-samples. Splitting the sample and comparing is the quickest sanity check you can run.

**Example 3: Variance growth in a random walk.**
A log price follows a random walk with daily shock standard deviation $\sigma = 0.01$. After $t$ days, $\text{Var}(p_t - p_0) = t \times 0.0001$. Over 252 trading days the standard deviation is $\sqrt{252} \times 0.01 = 0.1587$ — about 15.9%. The uncertainty keeps widening the further ahead you look; it never levels off.

*Why this matters on a desk:* this $\sqrt{t}$ scaling is exactly why daily volatility is annualised by multiplying by $\sqrt{252}$. It is a direct consequence of prices behaving like a random walk.

## Problems

**Problem 1.** A stock closes at 50, then 55, then 49.50. Compute both simple returns and both log returns. Then compute the total two-day return both ways and check that the log returns add up to the total log return.

**Problem 2.** For each series, say whether you would expect it to be stationary, and why in one sentence: (a) the level of the S&P 500 index; (b) daily log returns of the S&P 500; (c) the daily change in a company's share count; (d) the cumulative number of trades executed on an exchange since it opened.

**Problem 3.** A log price follows $p_t = p_{t-1} + \varepsilon_t$ with $p_0 = 0$ and shock variance $\sigma^2 = 1$. What are the mean and variance of $p_{100}$? Of $p_{400}$? Use your answer to explain which stationarity condition fails.

**Problem 4.** Over one week a stock has daily log returns $0.012$, $-0.004$, $0.007$, $-0.010$, $0.003$. It started the week at 80. Find the weekly log return, the weekly simple return, and the closing price at the end of the week.

**Problem 5.** A junior analyst regresses the price of gold on the price of a tech stock over 10 years and finds $R^2 = 0.85$ with a very small p-value. They propose hedging one with the other. What is the most likely problem, and what should they regress instead?

## Solutions

**Solution 1.** Simple returns: $55/50 - 1 = 0.10$ and $49.50/55 - 1 = -0.10$. Log returns: $\ln(1.1) = 0.09531$ and $\ln(0.9) = -0.10536$. Total simple return: $49.50/50 - 1 = -0.01$. Total log return: $\ln(49.50/50) = \ln(0.99) = -0.01005$. Sum of the daily log returns: $0.09531 - 0.10536 = -0.01005$, matching exactly. Note that the simple returns +10% and −10% "look" like they cancel but actually produce a 1% loss.

**Solution 2.** (a) Not stationary — the index level trends and wanders with no fixed mean; it behaves like a random walk with drift. (b) Approximately stationary — returns fluctuate around a stable mean near zero with no trend (volatility does change over time, a nuance handled in Lesson 5). (c) Likely stationary — changes are mostly zero with occasional issuance or buybacks, without a trend in the change itself. (d) Not stationary — a cumulative count only goes up, so its mean grows over time; its daily difference (trades per day) would be much closer to stationary.

**Solution 3.** $p_t = \varepsilon_1 + \dots + \varepsilon_t$, so $E[p_t] = 0$ for all $t$, but $\text{Var}(p_t) = t\sigma^2$. Thus $\text{Var}(p_{100}) = 100$ and $\text{Var}(p_{400}) = 400$ (standard deviations 10 and 20). The mean is constant, but the variance depends on $t$, so condition 2 (constant variance) fails — the series is not stationary.

**Solution 4.** Weekly log return $= 0.012 - 0.004 + 0.007 - 0.010 + 0.003 = 0.008$. Weekly simple return $= e^{0.008} - 1 = 0.008032$, about 0.80%. Closing price $= 80 \times e^{0.008} = 80.64$.

**Solution 5.** Both price series are non-stationary (roughly random walks). Regressing one wandering series on another routinely produces a high $R^2$ and tiny p-values even when the two are unrelated — a spurious regression. The fit reflects that both drifted over the decade, not a stable link, and a hedge built on it can fail badly. They should regress returns on returns (both stationary), which measures whether day-to-day moves actually co-move. If they believe the *levels* are genuinely linked, the right tool is a cointegration test (Lesson 6), not a raw levels regression.
