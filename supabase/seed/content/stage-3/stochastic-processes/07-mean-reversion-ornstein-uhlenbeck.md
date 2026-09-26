---
title: "Mean Reversion: The Ornstein–Uhlenbeck Process"
order: 7
est_minutes: 32
---

## Theory

Random walks and GBM have no memory of where they "should" be: push them away from a level and they happily stay there. Some financial quantities behave very differently. The spread between two closely related stocks, the gap between a futures price and its fair value, short-term interest rates, and volatility itself all tend to get *pulled back* toward a typical level. That behaviour is called **mean reversion**, and the standard continuous-time model for it is the **Ornstein–Uhlenbeck (OU) process**. It's the mathematical engine behind pairs trading and statistical arbitrage.

### Step 1: The idea — a spring plus noise

Picture a ball attached to a spring, being randomly kicked. The spring always pulls the ball toward its resting point; the kicks knock it away. The farther the ball is from rest, the harder the spring pulls. Where the ball ends up at any moment is a tug-of-war between the two forces.

Translate to a spread. Let $X_t$ be the spread between two stocks, which you believe hovers around a level $m$. When the spread is far above $m$, you expect it to fall; when it's far below, you expect it to rise; and it gets shocked randomly all the time.

### Step 2: Writing the drift

The simplest drift with that property is proportional to the distance from $m$:

$$\text{drift} = \theta\,(m - X_t).$$

If $X_t > m$, the drift is negative (pulled down); if $X_t < m$, it's positive (pulled up); at $X_t = m$ it's zero. The constant $\theta > 0$ is the **speed of mean reversion** — the spring's stiffness. Concretely, with $m = 0$, $\theta = 5$ per year, and the spread currently at $X = 2$, the drift is $5(0 - 2) = -10$ per year: over one trading day the spread is expected to fall by about $10/252 \approx 0.04$.

Adding constant-size Brownian noise gives the OU SDE:

$$dX_t = \theta\,(m - X_t)\,dt + \sigma\,dW_t.$$

It has three parameters: the **long-run mean** $m$, the **speed** $\theta$, and the **volatility** $\sigma$.

### Step 3: Switch off the noise — exponential decay

Set $\sigma = 0$ first, to see what the spring alone does. The equation becomes $dX/dt = -\theta(X - m)$: the gap from $m$ shrinks at a rate proportional to itself. That's exponential decay:

$$X_t = m + (X_0 - m)\,e^{-\theta t}.$$

With $m = 0$, $X_0 = 2$, and $\theta = 5$: after 0.1 years the gap is $2e^{-0.5} \approx 1.21$; after 0.2 years, $2e^{-1} \approx 0.74$. The gap never quite reaches zero but shrinks by the same *fraction* every equal time interval.

### Step 4: The half-life — the one number traders quote

The **half-life** is the time for the expected gap to halve: $e^{-\theta t} = \tfrac12$, so

$$t_{1/2} = \frac{\ln 2}{\theta}.$$

With $\theta = 5$ per year, $t_{1/2} = 0.693/5 \approx 0.139$ years, or about $0.139 \times 252 \approx 35$ trading days. That number is immediately useful: it tells you roughly how long a pairs trade needs to be held, how much financing it will cost, and how often you can recycle capital. A spread with a half-life of 3 days and one with a half-life of 3 years are completely different trades, even if both mean-revert.

![Two OU sample paths starting on opposite sides of the mean, each hugging a dashed exponential-decay curve pulling it back to zero, with a vertical line marking the half-life where the gap has halved](/diagrams/stage-3/stochastic-processes/07-ou-mean-reversion-paths.svg)

### Step 5: Put the noise back — the distribution at a future time

With noise, $X_t$ is random, but it remains **normally distributed** (the OU SDE is linear in $X$, and linear operations on Gaussian noise give Gaussians). Its mean is exactly the no-noise path from Step 3, because noise has mean zero:

$$E[X_t] = m + (X_0 - m)\,e^{-\theta t}.$$

Its variance is

$$\text{Var}(X_t) = \frac{\sigma^2}{2\theta}\big(1 - e^{-2\theta t}\big).$$

Read this formula piece by piece. For small $t$, $1 - e^{-2\theta t} \approx 2\theta t$, so $\text{Var}(X_t) \approx \sigma^2 t$ — at first the spring hasn't had time to act, and the process spreads like Brownian motion. For large $t$, $e^{-2\theta t} \to 0$ and the variance levels off at $\sigma^2/(2\theta)$. The spring stops the spread from growing forever.

### Step 6: The long-run (stationary) distribution

As $t \to \infty$, the starting point is forgotten and

$$X_\infty \sim \mathcal{N}\Big(m,\; \frac{\sigma^2}{2\theta}\Big).$$

This is the **stationary distribution** — the continuous analogue of the long-run regime probabilities in Lesson 2. Its standard deviation, $\sigma/\sqrt{2\theta}$, is the natural yardstick for "how far is the spread from normal?" Noise ($\sigma$) widens it; a stronger spring ($\theta$) narrows it.

![A bell-shaped stationary distribution for an OU process, with ±1 and ±2 stationary-SD bands marked around the mean](/diagrams/stage-3/stochastic-processes/07-ou-stationary-distribution.svg)

Contrast with Brownian motion, whose variance $\sigma^2 t$ grows forever with no such cap. That single difference is why mean-reverting quantities are *tradable* in a way random walks are not: when a stationary process is two standard deviations from its mean, the odds genuinely favour a move back.

### Step 7: The discrete-time version — AR(1)

Real data comes on a grid (daily closes, say, with step $\Delta t$). Sampled on that grid, an OU process is exactly an **AR(1)** (autoregressive of order 1) process:

$$X_{k+1} = m + \phi\,(X_k - m) + \varepsilon_k, \qquad \phi = e^{-\theta\,\Delta t},$$

where $\varepsilon_k$ is normal with mean 0 and variance $\sigma^2(1 - e^{-2\theta\Delta t})/(2\theta)$. The number $\phi$ between 0 and 1 is the fraction of today's gap that survives to tomorrow.

This gives a practical way to **estimate** OU parameters: regress $X_{k+1}$ on $X_k$. The slope estimates $\phi$, and then $\theta = -\ln(\phi)/\Delta t$. A slope near 1 means weak mean reversion (close to a random walk); a slope near 0 means very fast reversion. It's also an **exact simulation scheme**: no Euler error, however large the step.

### Step 8: Where OU shows up in trading

- **Pairs trading / stat arb:** model the spread between two cointegrated stocks as OU; enter when it's, say, 2 stationary standard deviations from $m$, exit near $m$. The half-life sets holding periods and stop-loss timing.
- **Interest rates:** the **Vasicek model** is OU for the short rate. (It allows negative rates — once a flaw, later a feature.)
- **Volatility:** volatility spikes and then decays back toward a long-run level; volatility models (like Heston's variance process) build in mean reversion.

The main risk is **model risk**: a relationship that mean-reverted for years can break (a merger, a regulatory change), and then the "spring" disappears. Estimating $\theta$ and checking it stays stable is a core part of running such strategies.

## Examples

**Example 1: Forecasting a spread.**
A spread follows OU with $m = 0$, $\theta = 5$, $\sigma = 0.5$ (per year). Today $X_0 = 0.3$. Find the stationary SD, and the mean and SD of $X$ in 0.1 years.

Stationary SD: $\sigma/\sqrt{2\theta} = 0.5/\sqrt{10} \approx 0.158$. So today's spread sits about $0.3/0.158 \approx 1.9$ stationary SDs above the mean.

In 0.1 years: mean $0.3\,e^{-0.5} \approx 0.182$. Variance $\frac{0.25}{10}(1 - e^{-1}) \approx 0.025 \times 0.632 = 0.0158$, so SD $\approx 0.126$.

The expected spread falls about 39% of the way back toward zero, but the SD (0.126) is not small compared with that expected move — reversion is a tendency, not a guarantee.

**Example 2: Estimating speed and half-life from a regression.**
A quant regresses tomorrow's daily spread on today's and gets slope $\phi = 0.95$ and residual standard deviation 0.02. With $\Delta t = 1/252$:

$$\theta = -\frac{\ln 0.95}{1/252} \approx 0.0513 \times 252 \approx 12.93 \text{ per year}.$$

Half-life: $\ln 2/\theta \approx 0.0536$ years, or in days directly, $\ln 2 / (-\ln 0.95) \approx 13.5$ trading days. Solving the residual-variance formula for $\sigma$: $\sigma = 0.02\sqrt{2\theta/(1 - \phi^2)} \approx 0.326$ per year.

*Why this matters on a desk:* a 13.5-day half-life says a typical trade takes a few weeks to play out — which determines how much capital is tied up, and whether transaction costs eat the edge.

**Example 3: Simulating OU paths exactly.**
Simulate 10,000 paths with $\theta = 2$, $m = 0$, $\sigma = 0.3$, starting at $X_0 = 1$, with daily steps for one year, using the exact AR(1) update.

```python
import numpy as np

rng = np.random.default_rng(5)
theta, m, sigma = 2.0, 0.0, 0.3        # speed, long-run mean, volatility
X0, dt, n_steps, n_paths = 1.0, 1 / 252, 252, 10_000

phi = np.exp(-theta * dt)                                   # one-step pull factor
sd = sigma * np.sqrt((1 - np.exp(-2 * theta * dt)) / (2 * theta))  # exact step noise

X = np.full(n_paths, X0)
path_mean = []
for k in range(n_steps):
    X = m + phi * (X - m) + sd * rng.standard_normal(n_paths)   # exact OU step
    path_mean.append(X.mean())

print(round(path_mean[86], 4))   # after 87 days (about one half-life): theory 0.5013
print(round(X.mean(), 4))        # at t = 1: theory e^{-2} = 0.1353
print(round(X.std(), 4))         # at t = 1: theory 0.1486
```

Output:

```
0.5028
0.1329
0.1483
```

The half-life is $\ln 2/2 \approx 0.347$ years $\approx 87$ days, and indeed the average path has halved by then. At $t = 1$ the mean is near $e^{-2} \approx 0.135$ and the SD near $\sqrt{0.0225(1 - e^{-4})} \approx 0.149$ — already close to the stationary SD $0.3/\sqrt{4} = 0.15$.

## Problems

**Problem 1.** Compute the half-life, in years and (where sensible) in trading days, for $\theta = 0.7$ per year and $\theta = 20$ per year. Which is more suitable for a short-term stat-arb desk?

**Problem 2.** A credit spread (in basis points) follows OU with $m = 100$, $\theta = 3$ per year. It is currently 130. What is its expected value in 3 months?

**Problem 3.** An OU spread has $\sigma = 0.02$ and $\theta = 4$ per year, with $m = 0$. Find the stationary standard deviation, and the band that contains about 95% of the spread's values in the long run.

**Problem 4.** Weekly observations ($\Delta t = 1/52$) of a spread give an AR(1) slope $\phi = 0.9$. Estimate $\theta$ per year and the half-life in weeks.

**Problem 5.** A pairs trader shorts a spread when it's 2 stationary SDs above $m$ (call the stationary SD $s$). After exactly one half-life, what are the mean and SD of the spread (in terms of $m$ and $s$)? What's the probability that the spread is *higher* than when the trade was entered (i.e. the trade is losing)?

**Problem 6.** Show that as $\theta \to 0$, the OU variance formula $\frac{\sigma^2}{2\theta}(1 - e^{-2\theta t})$ tends to $\sigma^2 t$. What process does OU become when the spring disappears?

## Solutions

**Solution 1.** $\theta = 0.7$: $t_{1/2} = 0.693/0.7 \approx 0.99$ years — about a year. $\theta = 20$: $t_{1/2} = 0.693/20 \approx 0.0347$ years $\approx 8.7$ trading days. The fast one suits a short-term stat-arb desk: trades resolve in days, capital recycles quickly, and many independent trades per year make results statistically reliable. A one-year half-life ties up capital and exposes the trade to the relationship breaking down.

**Solution 2.** $E[X_{0.25}] = 100 + (130 - 100)e^{-3 \times 0.25} = 100 + 30e^{-0.75} \approx 100 + 30(0.4724) \approx 114.17$ basis points.

**Solution 3.** Stationary SD $= 0.02/\sqrt{2 \times 4} = 0.02/\sqrt{8} \approx 0.00707$. About 95% of long-run values lie within $\pm 2$ SD (more precisely 1.96): roughly $[-0.0141, 0.0141]$.

**Solution 4.** $\theta = -\ln(0.9)/(1/52) \approx 0.10536 \times 52 \approx 5.48$ per year. Half-life in weeks: $\ln 2/(-\ln 0.9) \approx 0.6931/0.10536 \approx 6.58$ weeks.

**Solution 5.** Start at $X_0 = m + 2s$ where $s^2 = \sigma^2/(2\theta)$. After one half-life, $e^{-\theta t} = \tfrac12$, so the mean is $m + 2s \cdot \tfrac12 = m + s$. The variance is $s^2(1 - e^{-2\theta t}) = s^2(1 - \tfrac14) = 0.75s^2$, so the SD is $\sqrt{0.75}\,s \approx 0.866s$. The trade is losing if $X > m + 2s$:

$$P\Big(Z > \frac{(m + 2s) - (m + s)}{0.866s}\Big) = P(Z > 1.155) \approx 0.124.$$

Even at the expected halfway point, about one trade in eight is underwater — which is why position sizing and stop rules matter even for a genuinely mean-reverting spread.

**Solution 6.** For small $\theta$, use $e^{-x} \approx 1 - x$ with $x = 2\theta t$: $1 - e^{-2\theta t} \approx 2\theta t$. Then $\frac{\sigma^2}{2\theta} \cdot 2\theta t = \sigma^2 t$. The mean $m + (X_0 - m)e^{-\theta t} \to X_0$ as well. So with no spring, OU becomes $dX = \sigma\,dW$ — plain (scaled) Brownian motion, whose variance grows without limit. Mean reversion is exactly what the $\theta$ term adds.
