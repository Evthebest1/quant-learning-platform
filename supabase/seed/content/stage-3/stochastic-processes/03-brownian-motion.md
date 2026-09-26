---
title: "Brownian Motion"
order: 3
est_minutes: 32
---

## Theory

A random walk moves in discrete jumps: one step per second, per day, per trade. Real prices during a trading day update so often that it's cleaner to model them as moving *continuously*. Brownian motion is what you get when you take the random walk from Lesson 1 and let the time between steps shrink to zero. It's the raw source of randomness inside Black–Scholes, and it will appear in every remaining lesson of this module under the name $W_t$.

### Step 1: Shrinking the steps of a random walk

Take the scaled walk from Lesson 1: each step lasts $\Delta t$ and moves $\pm\sqrt{\Delta t}$ (volatility 1 per unit time for now). After time $t$ there have been $n = t/\Delta t$ steps, so

$$\text{Var}(\text{position at } t) = n \cdot \Delta t = t.$$

Notice the variance doesn't depend on $\Delta t$ at all. Halve the step length, and you double the number of steps but shrink each step's variance by half — the total stays exactly $t$. So we can keep shrinking $\Delta t$ toward zero without the process blowing up or dying out. And by the Central Limit Theorem, the position at time $t$ becomes exactly normal with mean 0 and variance $t$. The limiting object is Brownian motion.

Why the step must be $\sqrt{\Delta t}$ and not $\Delta t$: if steps were size $\Delta t$, the variance after time $t$ would be $n(\Delta t)^2 = t\,\Delta t \to 0$ — the randomness would vanish. If steps were a fixed size, variance would be $n \to \infty$. The square root is the only scaling that keeps a finite, non-zero amount of randomness.

### Step 2: The definition

A **standard Brownian motion** (also called a **Wiener process**, hence the letter $W$) is a process $W_t$, for $t \ge 0$, with four properties:

1. **Starts at zero:** $W_0 = 0$.
2. **Independent increments:** the change over any time interval is independent of the changes over any non-overlapping interval. What happens between 2pm and 3pm tells you nothing about what happens between 3pm and 4pm.
3. **Normal increments:** for $s < t$, the change $W_t - W_s$ is normally distributed with mean 0 and variance $t - s$:
$$W_t - W_s \sim \mathcal{N}(0,\; t-s).$$
4. **Continuous paths:** $W_t$ has no jumps; you can draw each path without lifting your pen.

Every property is inherited from the random walk: independent coin flips give independent increments, the CLT gives normality, the square-root scaling gives variance $t - s$, and tiny steps give continuity.

![25 Brownian motion sample paths from t=0 to t=4 fanning out from zero, bounded by a ±√t envelope that curves the same way as the random-walk fan in Lesson 1](/diagrams/stage-3/stochastic-processes/03-brownian-motion-paths.svg)

Same fan shape as Lesson 1's random walk, just with the steps shrunk to zero — that continuity is the only thing that changed.

### Step 3: Reading off numbers

Property 3 with $s = 0$ says $W_t \sim \mathcal{N}(0, t)$. So:

- $W_1$ has standard deviation 1; $W_4$ has standard deviation 2; $W_{0.25}$ has standard deviation 0.5.
- $P(W_1 > 1) = P(Z > 1) \approx 0.1587$, where $Z$ is standard normal.
- $P(W_4 > 2) = P(2Z > 2) = P(Z > 1) \approx 0.1587$ too — a sign of the **scaling property**: stretching time by a factor $c$ stretches values by $\sqrt{c}$.

To get a process with volatility $\sigma$ instead of 1, just multiply: $\sigma W_t \sim \mathcal{N}(0, \sigma^2 t)$. With $\sigma = 0.20$ per year, the one-day standard deviation is $0.20\sqrt{1/252} \approx 0.0126$ (1.26%), and the three-month standard deviation is $0.20\sqrt{0.25} = 0.10$.

### Step 4: How two times are related — covariance

Values of $W$ at different times are not independent — the path at time 2 "remembers" where it was at time 1. For $s \le t$, split $W_t = W_s + (W_t - W_s)$. The second piece is independent of $W_s$ with mean 0, so

$$\text{Cov}(W_s, W_t) = \text{Var}(W_s) + 0 = s = \min(s, t).$$

For example, $\text{Var}(W_1 + W_2) = \text{Var}(W_1) + \text{Var}(W_2) + 2\,\text{Cov}(W_1, W_2) = 1 + 2 + 2(1) = 5$.

### Step 5: Brownian motion is a martingale and Markov

From Lesson 2's definitions: the best forecast of $W_t$ given the path up to time $s$ is $W_s + E[W_t - W_s] = W_s$. So $W$ is a martingale. And since future increments are independent of the past, only the current value matters: $W$ is Markov. It's the continuous-time version of the symmetric random walk, with both of its key properties intact.

### Step 6: The strange part — paths are continuous but nowhere smooth

Over a short interval $\Delta t$, the change $\Delta W$ is typically of size $\sqrt{\Delta t}$. So the "slope" $\Delta W / \Delta t$ is typically of size $\sqrt{\Delta t}/\Delta t = 1/\sqrt{\Delta t}$, which explodes as $\Delta t \to 0$. For $\Delta t = 0.0001$, the typical slope is 100; for $\Delta t = 0.000001$, it's 1,000. The path has no well-defined slope anywhere: Brownian motion is continuous but **nowhere differentiable**. Zoom into any piece of a Brownian path and it looks just as jagged as the whole — the same way an intraday price chart looks like a daily one.

This is not a curiosity. It's why ordinary calculus fails for stock prices and why Lesson 5 needs a new rule (Itô's lemma).

### Step 7: Quadratic variation — the key identity

Chop $[0, T]$ into $n$ small pieces and add up the **squared** increments:

$$\sum_{i=1}^{n} (\Delta W_i)^2.$$

Each $(\Delta W_i)^2$ has mean $\Delta t$, so the sum has mean $n \Delta t = T$. Its variance is $n \cdot 2(\Delta t)^2 = 2T\Delta t$, which goes to 0. So as the grid gets finer the sum stops being random at all: it converges to exactly $T$. This limit is called the **quadratic variation**, and the shorthand rule you'll use in Lesson 5 is

$$(dW_t)^2 = dt.$$

For a smooth function, the same sum of squared changes goes to zero (changes are of size $\Delta t$, squares of size $(\Delta t)^2$). Brownian motion is different: its squared changes accumulate to something finite and *deterministic*. That's the fingerprint of the "square-root of time" behaviour.

In trading terms: the sum of squared returns over a day is **realized variance**. The fact that it converges to $\sigma^2 T$ as you sample more finely is exactly why high-frequency data lets you measure volatility accurately even over a single day — while measuring the *drift* over a day is hopeless.

### Step 8: A useful tool — the reflection principle

What's the probability Brownian motion reaches a level $a > 0$ *at some point* before time $t$? A clever symmetry argument (any path that touches $a$ and ends below it can be reflected at the first touch into a path that ends above it, with equal probability) gives

$$P\Big(\max_{0 \le s \le t} W_s \ge a\Big) = 2\,P(W_t \ge a).$$

So the chance of touching level 1 by time 1 is $2 \times 0.1587 \approx 0.3173$ — double the chance of *ending* above 1. This is the core calculation behind barrier options (knock-ins and knock-outs), which pay depending on whether a level is touched.

## Examples

**Example 1: Probabilities for scaled Brownian motion.**
A trader models the change in a stock index's log price over the next month as $\sigma W_t$ with $\sigma = 0.18$ per year and $t = 1/12$. What's the probability the log price falls by more than 0.10 (roughly a 10% drop)?

Standard deviation: $0.18\sqrt{1/12} \approx 0.18 \times 0.2887 = 0.0520$. So

$$P(\sigma W_t < -0.10) = P\Big(Z < \frac{-0.10}{0.0520}\Big) = P(Z < -1.92) \approx 0.027.$$

About a 2.7% chance under this model. (Real markets have fatter tails than the normal distribution, so a risk manager would treat this as a lower bound — one motivation for the jump models in Lesson 8.)

**Example 2: Covariance and conditional forecasts.**
Given $W_1 = 0.5$, what are the mean and variance of $W_3$?

$W_3 = W_1 + (W_3 - W_1)$. The increment is independent of $W_1$ and is $\mathcal{N}(0, 2)$. So given $W_1 = 0.5$, $W_3 \sim \mathcal{N}(0.5, 2)$: mean 0.5 (martingale — the forecast is today's value) and variance 2 (only the future interval's randomness remains). The standard deviation of the forecast error is $\sqrt{2} \approx 1.414$.

**Example 3: Watching quadratic variation converge.**
Simulate one Brownian path on $[0, 1]$ at three resolutions and compute the sum of squared increments and the sum of absolute increments.

```python
import numpy as np

rng = np.random.default_rng(7)
T = 1.0
for n in [100, 10_000, 1_000_000]:
    dt = T / n
    dW = rng.normal(0.0, np.sqrt(dt), size=n)   # Brownian increments
    qv = np.sum(dW**2)                           # quadratic variation
    tv = np.sum(np.abs(dW))                      # total (absolute) variation
    print(n, round(qv, 4), round(tv, 1))
```

Output:

```
100 0.796 6.9
10000 0.9891 79.3
1000000 0.9998 797.7
```

The sum of squares closes in on $T = 1$ as the grid refines. The sum of absolute moves grows without bound (roughly like $0.8\sqrt{n}$) — the path is so jagged that its total "length" is infinite. Both facts come from the same $\sqrt{\Delta t}$ step size.

## Problems

**Problem 1.** Find $P(W_9 > 3)$ and $P(-1 < W_{0.25} < 1)$. (Use $P(Z > 1) \approx 0.1587$ and $P(-2 < Z < 2) \approx 0.9545$.)

**Problem 2.** Compute $\text{Var}(W_2 - W_1)$, $\text{Cov}(W_2, W_5)$, and $\text{Var}(W_2 + W_5)$.

**Problem 3.** A currency pair has annual volatility $\sigma = 0.08$. Modelling its log price change as $\sigma W_t$, what is the standard deviation of the change over one trading day ($t = 1/252$) and over one week ($t = 5/252$)?

**Problem 4.** Using the reflection principle, find the probability that a standard Brownian motion reaches level 2 at some point during $[0, 4]$.

**Problem 5.** Simulate 20,000 Brownian paths on $[0,1]$ with 1,000 steps each (seed 1). Estimate $P(W_1 \ge 1)$ and $P(\max_{s \le 1} W_s \ge 1)$ and compare them with the exact values. Explain why the simulated maximum probability comes out slightly *low*.

**Problem 6.** Explain in your own words why the sum of squared daily returns is a good estimate of variance over a month, but the sum of daily returns is a poor estimate of the drift. Use the scaling of each quantity with $\Delta t$.

## Solutions

**Solution 1.** $W_9 \sim \mathcal{N}(0, 9)$, SD 3. $P(W_9 > 3) = P(Z > 1) \approx 0.1587$. $W_{0.25}$ has SD 0.5, so $P(-1 < W_{0.25} < 1) = P(-2 < Z < 2) \approx 0.9545$.

**Solution 2.** $W_2 - W_1 \sim \mathcal{N}(0, 1)$, so variance 1. $\text{Cov}(W_2, W_5) = \min(2,5) = 2$. $\text{Var}(W_2 + W_5) = 2 + 5 + 2(2) = 11$.

**Solution 3.** Daily: $0.08\sqrt{1/252} \approx 0.08 \times 0.0630 = 0.00504$, about 0.50%. Weekly: $0.08\sqrt{5/252} \approx 0.08 \times 0.1409 = 0.01127$, about 1.13%.

**Solution 4.** $P(\max_{s \le 4} W_s \ge 2) = 2P(W_4 \ge 2) = 2P(Z \ge 1) \approx 2 \times 0.1587 = 0.3173$.

**Solution 5.**

```python
import numpy as np

rng = np.random.default_rng(1)
n_paths, n_steps = 20_000, 1_000
dt = 1.0 / n_steps
W = np.cumsum(rng.normal(0.0, np.sqrt(dt), size=(n_paths, n_steps)), axis=1)

print(round(W[:, -1].mean(), 4), round(W[:, -1].var(), 4))  # W_1: mean 0, var 1
print(round(np.mean(W[:, -1] >= 1), 4))                    # P(W_1 >= 1)
print(round(np.mean(W.max(axis=1) >= 1), 4))               # P(max W >= 1)
```

Output:

```
0.0048 1.0168
0.1646
0.3142
```

Exact values: $P(W_1 \ge 1) \approx 0.1587$ and $P(\max \ge 1) \approx 0.3173$. The first estimate is off only by sampling noise (its standard error is about $\sqrt{0.1587 \times 0.8413 / 20000} \approx 0.0026$, so 0.1646 is about two standard errors high — unremarkable). The maximum estimate is systematically low because the simulation only checks the path at 1,000 grid points: a real continuous path can poke above 1 *between* grid points and come back down, and the simulation misses those touches. This **discrete monitoring bias** matters for pricing barrier options by simulation — practitioners correct for it (e.g. by shifting the barrier slightly or using a "Brownian bridge" check between steps).

**Solution 6.** With a grid of step $\Delta t$ over a period $T$, each squared increment has mean $\sigma^2 \Delta t$ and the sum's variance shrinks like $2\sigma^4 T \Delta t$; more frequent sampling (smaller $\Delta t$) makes the variance estimate more precise, converging to the exact $\sigma^2 T$. The drift, by contrast, is estimated by the total change, which is $\mu T + \sigma W_T$ no matter how finely you sample — the noise term has SD $\sigma\sqrt{T}$ that you cannot reduce by sampling more often, only by waiting longer. With $\mu = 0.08$ and $\sigma = 0.20$ over one month, the drift contribution is about 0.0067 while the noise SD is about 0.058 — almost nine times bigger. Volatility is measurable from high-frequency data; expected return essentially isn't.
