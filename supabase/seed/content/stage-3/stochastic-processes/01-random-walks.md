---
title: "Random Walks: The Simplest Model of a Price"
order: 1
est_minutes: 28
---

## Theory

In Stage 2 you treated a stock price as something that simply *is* at a given moment — \$100 today, some unknown $S_T$ at expiration. But between today and expiration, the price doesn't jump from one number to another in a single leap. It wanders, tick by tick, day by day. This module is about modelling that wandering. The mathematical name for "a quantity that evolves randomly over time" is a **stochastic process**, and the simplest one there is — the one every other model in this module is built from — is the random walk.

### Step 1: What a stochastic process is

A random variable (Stage 1) is a single uncertain number: tomorrow's return, the P&L at close. A **stochastic process** is a whole *sequence* of random variables indexed by time: $X_0, X_1, X_2, \dots$ — one for each moment you look. Think of it as a movie instead of a photograph. "The closing price of Apple on each trading day this year" is a stochastic process; so is "the number of orders that have arrived in the book since the open."

One run of the movie — one particular sequence of values that actually happens — is called a **path** (or sample path, or realization). The price chart you see on a screen is exactly one path. The process itself is the *set of all paths that could have happened*, together with their probabilities.

### Step 2: The coin-flip walk, built by hand

Start at zero. Every second, flip a fair coin. Heads: step up by 1. Tails: step down by 1. Write each step as a random variable $\varepsilon_i$ that equals $+1$ or $-1$ with probability $\tfrac12$ each, independent of every other step. Your position after $n$ steps is

$$S_n = S_0 + \varepsilon_1 + \varepsilon_2 + \cdots + \varepsilon_n.$$

That's the **simple symmetric random walk**. "Simple" because steps are $\pm 1$, "symmetric" because up and down are equally likely.

Try a concrete path. Suppose the first four flips are H, H, T, H. Then $S_1 = 1$, $S_2 = 2$, $S_3 = 1$, $S_4 = 2$. A different set of flips gives a different path — and the key question is not "where will *this* path go" (unknowable) but "what does the *collection* of all possible paths look like after $n$ steps?"

### Step 3: Where does the walk end up on average?

Each step has expected value $E[\varepsilon_i] = \tfrac12(+1) + \tfrac12(-1) = 0$. By linearity of expectation (Stage 1),

$$E[S_n] = S_0 + E[\varepsilon_1] + \cdots + E[\varepsilon_n] = S_0.$$

On average, the walk goes nowhere. It has no **drift** — no systematic tendency to go up or down. That doesn't mean it stays put; it means its ups and downs are balanced in expectation.

### Step 4: How far does it spread? The square-root law

Each step has variance $\text{Var}(\varepsilon_i) = E[\varepsilon_i^2] - 0^2 = 1$, since $\varepsilon_i^2 = 1$ always. Because the steps are independent, variances add:

$$\text{Var}(S_n) = n, \qquad \text{SD}(S_n) = \sqrt{n}.$$

This is the single most important fact in this lesson. After 100 steps, the typical distance from the start is not 100 — it is $\sqrt{100} = 10$. After 10,000 steps, it's 100. Uncertainty grows with the **square root of time**, not with time itself, because up-steps and down-steps partially cancel.

![40 symmetric random-walk paths fanning out from zero, bounded by ±√n and ±1.96√n envelope curves that widen with the square root of the step count](/diagrams/stage-3/stochastic-processes/01-random-walk-fan.svg)

The picture shows why: individual paths wander, but almost all of them stay inside the curved ±√n envelope, not a straight-line one. You have already been using this rule without its name. Converting a daily volatility to an annual one by multiplying by $\sqrt{252}$ (Stage 2) *is* the square-root law: it assumes daily returns behave like independent random-walk steps. A stock with 1% daily volatility has about $1 \times \sqrt{252} \approx 15.9$ percent annual volatility.

### Step 5: The shape of the spread — the walk becomes normal

$S_n$ is a sum of many independent, identical steps. The Central Limit Theorem (Stage 1) says such a sum is approximately normal for large $n$. So after many steps,

$$S_n \approx \mathcal{N}(S_0,\; n).$$

That means you can answer probability questions with the normal table: after 100 steps, about 68% of walks sit within $\pm 10$ of the start, and about 95% within $\pm 20$. For small $n$ you can still count exactly: $S_4 = 0$ requires exactly two ups and two downs, which happens in $\binom{4}{2} = 6$ of the $2^4 = 16$ equally likely sequences, so $P(S_4 = 0) = 6/16 = 0.375$.

### Step 6: Adding drift — the biased walk

Real assets tend to drift upward over long horizons (investors demand a return). To model this, let the up-step have probability $p$ and the down-step $1-p$. Now

$$E[\varepsilon_i] = p - (1-p) = 2p - 1, \qquad \text{Var}(\varepsilon_i) = 1 - (2p-1)^2 = 4p(1-p).$$

After $n$ steps: $E[S_n] = S_0 + n(2p-1)$ and $\text{Var}(S_n) = 4np(1-p)$. With $p = 0.55$ and $n = 100$, the expected drift is $+10$ while the standard deviation is about $9.95$. Notice the two grow at different rates: drift grows like $n$, spread grows like $\sqrt{n}$. Over short horizons noise dominates; over long horizons drift eventually wins. That is exactly why a strategy (or a stock) with a small positive edge looks like pure noise over a week but shows up clearly over years.

### Step 7: From coin flips to prices

Two adjustments turn this toy into a price model.

**Scale the step size.** Real price moves aren't $\pm 1$. If each step lasts $\Delta t$ years and you want an annual volatility of $\sigma$, make each step $\pm \sigma\sqrt{\Delta t}$. After one year ($n = 1/\Delta t$ steps) the variance is $n \cdot \sigma^2 \Delta t = \sigma^2$ — exactly as intended. This scaling is the bridge to Brownian motion in Lesson 3: shrink $\Delta t$ toward zero and the walk becomes a continuous path.

**Walk in log-price, not price.** An additive walk on the price itself can go negative, and a one-dollar move means something very different for a five-dollar stock than for a 500-dollar one. The standard fix is to let the *log* price do the random walk, so each step is a percentage move. Then $S_n = S_0 e^{(\text{sum of steps})}$ stays positive forever. This is the idea behind Geometric Brownian Motion in Lesson 4.

### Step 8: Why quants care

The random walk is the null hypothesis of markets. The weak form of the efficient-market hypothesis says past prices shouldn't help predict future ones — which is roughly the claim that prices follow a random walk. Much of quant research is testing whether some signal beats this baseline. If your "pattern" appears just as often in simulated random walks as in real prices, you've found noise, not alpha. Random walks also look deceptively trendy: long runs above or below the start are *normal* for a walk, which is why humans see trends and chart patterns that aren't there.

## Examples

**Example 1: Exact probabilities for a short walk.**
A symmetric walk starts at $S_0 = 0$. Find $P(S_6 = 2)$ and $E[S_6]$, $\text{SD}(S_6)$.

To end at $+2$ after 6 steps, you need $u$ ups and $6-u$ downs with $u - (6-u) = 2$, so $u = 4$. The number of sequences with 4 ups out of 6 is $\binom{6}{4} = 15$, and there are $2^6 = 64$ sequences in total:

$$P(S_6 = 2) = \frac{15}{64} \approx 0.2344.$$

Mean and spread: $E[S_6] = 0$, $\text{SD}(S_6) = \sqrt{6} \approx 2.449$.

*Why this matters on a desk:* binomial counting on a walk is exactly how the binomial option-pricing tree works — each node is a count of ups and downs.

**Example 2: Drift vs noise for a trading edge.**
A strategy wins or loses one unit per trade, winning with probability $p = 0.55$. After 100 trades, what is the expected P&L and its standard deviation?

Per trade: mean $2(0.55) - 1 = 0.10$, variance $4(0.55)(0.45) = 0.99$. After 100 trades:

$$E[S_{100}] = 100 \times 0.10 = 10, \qquad \text{SD}(S_{100}) = \sqrt{100 \times 0.99} \approx 9.95.$$

The expected profit is only about one standard deviation above zero, so roughly one run in six of 100 trades would still show a loss (using the normal approximation, $P(Z < -1) \approx 0.16$). After 10,000 trades the mean is 1,000 while the SD is only about 99.5 — the edge is now unmistakable.

*Why this matters on a desk:* this is why a portfolio manager with a real edge can have a losing quarter, and why you need a large sample of trades before judging a strategy.

**Example 3: Simulating the square-root law.**
Simulate 10,000 symmetric walks of 100 steps and check the mean, standard deviation, and the fraction within one standard deviation of the start.

```python
import numpy as np

rng = np.random.default_rng(0)
steps = rng.choice([-1, 1], size=(10_000, 100))  # 10,000 walks, 100 steps each
final = steps.sum(axis=1)                         # S_100 for each walk

print(round(final.mean(), 3))   # should be near 0
print(round(final.std(), 3))    # should be near sqrt(100) = 10
print(np.mean(np.abs(final) <= 10))  # fraction within one std
```

Output:

```
0.084
9.959
0.7289
```

The mean is near 0 and the SD near 10, as the theory says. The fraction within $\pm 10$ is 0.73 rather than 0.68 because $S_{100}$ only takes even values, so the boundary points $\pm 10$ carry a noticeable lump of probability — a reminder that the normal approximation is an approximation.

## Problems

**Problem 1.** A symmetric random walk starts at $S_0 = 5$. What are $E[S_{25}]$ and $\text{SD}(S_{25})$? Using the normal approximation, give an interval that contains roughly 95% of the possible values of $S_{25}$.

**Problem 2.** For a symmetric walk starting at 0, compute $P(S_4 = 4)$ and $P(S_4 = 2)$ exactly. Check that $P(S_4=-4) + P(S_4=-2) + P(S_4=0) + P(S_4=2) + P(S_4=4) = 1$.

**Problem 3.** A stock's daily log returns behave like independent random-walk steps with standard deviation 1.5%. What is its approximate annual volatility (252 trading days)? What is its approximate volatility over a 4-week (20 trading day) horizon?

**Problem 4.** A biased walk has up-probability $p = 0.6$. After $n$ steps, the expected drift is $n(2p-1)$ and the standard deviation is $\sqrt{4np(1-p)}$. Find the smallest $n$ for which the expected drift is at least twice the standard deviation.

**Problem 5.** You want a random walk on a daily grid ($\Delta t = 1/252$ years) whose annual volatility is 25%. What step size should each day use? Verify that after 252 steps the variance is $0.25^2$.

**Problem 6.** A colleague shows you a chart of a price that stayed above its starting level for 80 of the last 100 days and says "that's clearly a trend." Explain, using what you know about random walks, why this alone is weak evidence.

## Solutions

**Solution 1.** Steps have mean 0, so $E[S_{25}] = S_0 = 5$. Variance is $25$, so $\text{SD}(S_{25}) = 5$. A 95% interval is roughly mean $\pm 2$ SD: $5 \pm 10$, i.e. from $-5$ to $15$.

**Solution 2.** $S_4 = 4$ needs all four steps up: 1 sequence out of 16, so $P(S_4=4) = 1/16 = 0.0625$. $S_4 = 2$ needs 3 ups and 1 down: $\binom{4}{3} = 4$ sequences, so $P(S_4 = 2) = 4/16 = 0.25$. By symmetry $P(S_4=-4) = 1/16$ and $P(S_4=-2) = 4/16$, and $P(S_4=0) = 6/16$. Sum: $(1+4+6+4+1)/16 = 16/16 = 1$. (These are the binomial coefficients $\binom{4}{k}$ — row 4 of Pascal's triangle.)

**Solution 3.** Variances add over independent days, so SD scales with $\sqrt{\text{days}}$. Annual: $1.5 \times \sqrt{252} \approx 1.5 \times 15.87 \approx 23.8$ percent. Four weeks: $1.5 \times \sqrt{20} \approx 1.5 \times 4.472 \approx 6.7$ percent.

**Solution 4.** Drift: $n(2 \times 0.6 - 1) = 0.2n$. SD: $\sqrt{4n(0.6)(0.4)} = \sqrt{0.96n}$. We need $0.2n \ge 2\sqrt{0.96n}$. Divide both sides by $\sqrt{n}$: $0.2\sqrt{n} \ge 2\sqrt{0.96} \approx 1.9596$, so $\sqrt{n} \ge 9.798$ and $n \ge 96$. Check: at $n = 96$, drift $= 19.2$ and $2 \times \text{SD} = 2\sqrt{92.16} = 2 \times 9.6 = 19.2$ — exactly equal, so $n = 96$ is the smallest.

**Solution 5.** Step size $= \sigma\sqrt{\Delta t} = 0.25 \times \sqrt{1/252} \approx 0.25 \times 0.063 = 0.01575$, i.e. about 1.575% per day. After 252 steps, variance $= 252 \times (0.25^2 / 252) = 0.25^2 = 0.0625$, exactly the target annual variance.

**Solution 6.** A symmetric random walk has no trend at all, yet it spends long stretches on one side of its starting point — the walk has no "restoring force" pulling it back, so once it drifts above zero by chance it can stay there for a long time. In fact, the most likely outcomes for "fraction of time spent above the start" are the extremes (near 0% or near 100%), not 50%. So 80 days out of 100 above the start is entirely ordinary for pure noise. To claim a trend you'd need to show the pattern is unlikely under a random-walk null — for example, by simulating many random walks and checking how often they produce something as extreme.
