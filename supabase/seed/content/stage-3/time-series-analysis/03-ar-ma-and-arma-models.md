---
title: "AR, MA and ARMA Models"
order: 3
est_minutes: 32
---

## Theory

Lesson 2 gave you a way to *measure* memory in a series: the autocorrelation function. This lesson gives you ways to *build* series with memory, as simple equations. These equations are the workhorse models of time-series analysis. Once you can write one down, you can compute its long-run average, its volatility, how fast shocks fade, and — most importantly for a trader — a forecast.

Throughout, $\varepsilon_t$ denotes **white noise**: an unpredictable shock at time $t$ with mean $0$ and variance $\sigma^2$, uncorrelated with every other shock. Think of it as "the news that arrived today."

### Step 1: The autoregressive idea, with numbers

The simplest model with memory says: today's value is a fraction of yesterday's, plus a constant, plus today's news.

$$x_t = c + \phi\, x_{t-1} + \varepsilon_t$$

This is an **autoregressive model of order 1**, or **AR(1)**. "Autoregressive" means the series is regressed on its own past; "order 1" means one lag. The coefficient $\phi$ (the Greek letter phi) controls how much of yesterday carries into today.

Plug in numbers: $c = 0.2$, $\phi = 0.6$, and suppose yesterday $x_{t-1} = 2$. Before today's news arrives, the expected value today is $0.2 + 0.6 \times 2 = 1.4$. If today's shock is $\varepsilon_t = -0.3$, the realised value is $1.1$. Tomorrow repeats the process starting from $1.1$.

### Step 2: When is an AR(1) stationary?

Imagine $\phi = 1$ and $c = 0$: $x_t = x_{t-1} + \varepsilon_t$. That's the random walk from Lesson 1 — shocks accumulate forever and the variance grows without limit. With $\phi = 1.2$ it's worse: each step multiplies the previous value by 1.2, so the series explodes. With $\phi = 0.6$, each step keeps only 60% of yesterday's value, so old shocks fade away geometrically.

The rule: **an AR(1) is stationary if and only if $|\phi| < 1$.** The case $\phi = 1$ is exactly the "unit root" from Lesson 1. Negative $\phi$ (between $-1$ and $0$) is also stationary; it produces a zig-zag series that tends to flip sign every step.

### Step 3: Long-run mean and variance

If the series is stationary, it has a constant mean $\mu$. Take expectations on both sides of the AR(1) equation: $\mu = c + \phi\mu$, since $E[\varepsilon_t] = 0$. Solve for $\mu$:

$$\mu = \frac{c}{1 - \phi}$$

For our numbers, $\mu = 0.2/0.4 = 0.5$. Note that $c$ is *not* the mean — a common mistake.

For the variance, take the variance of both sides. Since today's shock is independent of yesterday's value, the variances add: $\text{Var}(x) = \phi^2 \text{Var}(x) + \sigma^2$, so

$$\text{Var}(x_t) = \frac{\sigma^2}{1 - \phi^2}$$

With $\phi = 0.6$ and $\sigma^2 = 1$: $1/(1 - 0.36) = 1.5625$. Memory makes the series *more* variable than the shocks alone, because shocks pile on top of the leftovers of previous shocks. As $\phi$ approaches 1, this variance blows up — the formula itself tells you why $\phi = 1$ is not stationary.

### Step 4: The ACF of an AR(1), and half-life

Rewrite the model in deviations from the mean: $x_t - \mu = \phi(x_{t-1} - \mu) + \varepsilon_t$. Each step multiplies the deviation by $\phi$. Apply this $k$ times and you find the autocorrelation at lag $k$ is

$$\rho_k = \phi^k$$

For $\phi = 0.6$: $\rho_1 = 0.6$, $\rho_2 = 0.36$, $\rho_3 = 0.216$ — a geometric decay. That's the pattern you saw in Lesson 2's simulated "memory" series.

A trader's way to express the same fact is the **half-life**: how many periods until a deviation from the mean has shrunk by half. Set $\phi^h = 0.5$ and solve:

$$h = \frac{\ln 0.5}{\ln \phi}$$

With $\phi = 0.6$, $h = 1.36$ periods — very fast. With $\phi = 0.95$ on daily data, $h = 13.5$ days. Half-life is the single most important number for a mean-reversion trade: it tells you how long you'll typically hold the position.

### Step 5: Forecasting with an AR(1)

Because deviations shrink by $\phi$ each step, the forecast $h$ steps ahead, made at time $t$, is

$$\hat{x}_{t+h} = \mu + \phi^h (x_t - \mu)$$

With $\mu = 0.5$, $\phi = 0.6$ and today's value $x_t = 2$: one step ahead, $0.5 + 0.6 \times 1.5 = 1.4$; two steps ahead, $0.5 + 0.36 \times 1.5 = 1.04$. Far ahead, the forecast converges to the mean $0.5$. That is the whole trading logic of mean reversion in one line.

### Step 6: The moving-average idea

A different way to build memory: let today's value depend on *yesterday's shock* rather than yesterday's value.

$$x_t = \mu + \varepsilon_t + \theta\, \varepsilon_{t-1}$$

This is a **moving-average model of order 1**, **MA(1)** ($\theta$ is theta). The name is historical — it's a weighted combination of recent shocks, not the moving average of prices from technical analysis. Intuition: a news shock affects today fully and tomorrow partially, then disappears completely. An MA(1) is always stationary, for any $\theta$.

Its properties follow from the fact that shocks are uncorrelated. The variance is $\sigma^2(1 + \theta^2)$. Today and yesterday share exactly one shock ($\varepsilon_{t-1}$), so

$$\rho_1 = \frac{\theta}{1 + \theta^2}, \qquad \rho_k = 0 \text{ for } k \ge 2$$

With $\theta = 0.5$: $\rho_1 = 0.5/1.25 = 0.4$, and every longer lag is exactly zero. This **sharp cut-off** after lag $q$ is the fingerprint of an MA($q$). By contrast, an AR's ACF decays gradually and never hits exactly zero. (One subtlety: $\theta = 2$ gives the same $\rho_1 = 0.4$. By convention we choose $|\theta| < 1$, called the **invertible** version.)

Where does MA structure show up in markets? Bid–ask bounce creates MA(1)-like negative $\rho_1$ in trade-price returns; overlapping returns (e.g. daily observations of 5-day returns) create MA(4) structure mechanically, because neighbouring observations share days.

### Step 7: Combining them — ARMA, and higher orders

Nothing stops you from using both ingredients:

$$x_t = c + \phi\, x_{t-1} + \varepsilon_t + \theta\, \varepsilon_{t-1}$$

This is **ARMA(1,1)**. More generally, **AR($p$)** uses $p$ past values, **MA($q$)** uses $q$ past shocks, and **ARMA($p$,$q$)** uses both. ARMA models can capture a lot of structure with very few parameters, which matters because every extra parameter is another chance to overfit noise.

How do you tell from data which kind to try? Besides the ACF you use the **partial autocorrelation function (PACF)**: the correlation between $x_t$ and $x_{t-k}$ *after removing* the influence of the lags in between.

![Six small bar charts: ACF on top, PACF below, for an AR(1), an MA(1) and an AR(2). The AR(1) ACF decays gradually with a single PACF spike; the MA(1) ACF cuts off after lag 1 while its PACF decays; the AR(2) ACF decays gradually with two PACF spikes](/diagrams/stage-3/time-series-analysis/03-acf-pacf-signatures.svg)

The rules of thumb, visible directly in the two rows above:

- **AR($p$):** ACF decays gradually; PACF cuts off after lag $p$.
- **MA($q$):** ACF cuts off after lag $q$; PACF decays gradually.
- **ARMA:** both decay gradually.

Finally, if a series needs differencing first (like log prices), you model its difference with an ARMA. That combination is called **ARIMA($p$,$d$,$q$)**, where $d$ is the number of differences. An ARIMA(0,1,0) is just a random walk.

### Step 8: Why this matters on a desk

Real return series rarely have large AR or MA coefficients — if they did, they'd be arbitraged away. Where these models earn their keep is on series that *should* mean-revert: spreads between related assets, interest-rate spreads, basis between futures and spot, order-flow imbalances, and a strategy's own signals. For those, an AR(1) fit immediately gives the long-run level, the typical size of deviations, the half-life, and a forecast — the four numbers you need to size and time a mean-reversion trade.

## Examples

**Example 1: Checking the formulas by simulation.**
We simulate 100,000 steps of the AR(1) $x_t = 0.2 + 0.6x_{t-1} + \varepsilon_t$ and the MA(1) $y_t = \varepsilon_t + 0.5\varepsilon_{t-1}$, both with $\sigma^2 = 1$, and compare the sample statistics with theory.

```python
import numpy as np

def acf(x, max_lag):
    d = x - x.mean()
    return np.array([np.sum(d[k:] * d[:-k]) for k in range(1, max_lag + 1)]) / np.sum(d**2)

rng = np.random.default_rng(0)
T = 100_000
eps = rng.normal(0, 1, T)

# AR(1): x_t = 0.2 + 0.6 x_{t-1} + eps_t
x = np.zeros(T)
x[0] = 0.5
for t in range(1, T):
    x[t] = 0.2 + 0.6 * x[t - 1] + eps[t]

# MA(1): y_t = eps_t + 0.5 eps_{t-1}
y = eps[1:] + 0.5 * eps[:-1]

print("AR(1) mean:", round(x.mean(), 3), " theory:", 0.2 / (1 - 0.6))
print("AR(1) var: ", round(x.var(), 3), " theory:", 1 / (1 - 0.6**2))
print("AR(1) ACF: ", np.round(acf(x, 4), 3), " theory:", np.round(0.6 ** np.arange(1, 5), 3))
print("MA(1) ACF: ", np.round(acf(y, 4), 3), " theory: [0.4 0. 0. 0.]")
```

Output:

```
AR(1) mean: 0.498  theory: 0.5
AR(1) var:  1.56  theory: 1.5625
AR(1) ACF:  [0.599 0.36  0.213 0.124]  theory: [0.6   0.36  0.216 0.13 ]
MA(1) ACF:  [ 0.4    0.003 -0.002 -0.007]  theory: [0.4 0. 0. 0.]
```

The AR(1) ACF decays geometrically; the MA(1) ACF is $0.4$ at lag 1 and then essentially zero. (The theory for $\phi^4$ is $0.1296$, printed rounded as $0.13$.)

*Why this matters on a desk:* when you see a correlogram of real data, these two shapes — gradual decay versus sharp cut-off — are the first clue to which model to fit.

**Example 2: A mean-reverting spread.**
The daily spread between two related interest rates (in basis points) is modelled as $s_t = 1 + 0.95\, s_{t-1} + \varepsilon_t$ with shock standard deviation $\sigma = 2$. Long-run mean: $1/(1 - 0.95) = 20$ bp. Long-run standard deviation: $\sqrt{4/(1 - 0.9025)} = \sqrt{41.03} = 6.41$ bp. Half-life: $\ln 0.5 / \ln 0.95 = 13.5$ days.

Today the spread is $35$ bp, 15 bp above its mean. The 20-day-ahead forecast is $20 + 0.95^{20} \times 15 = 20 + 0.3585 \times 15 = 25.4$ bp.

*Why this matters on a desk:* a trader betting on the spread narrowing expects to capture about 9.6 bp of the 15 bp deviation over a month — and should size the position knowing that the spread's typical day-to-day noise is 2 bp and its long-run spread around the mean is about 6.4 bp.

**Example 3: The ACF of an ARMA(1,1).**
For an ARMA(1,1) with $\phi = 0.8$ and $\theta = -0.4$, the lag-1 autocorrelation is given by the standard formula

$$\rho_1 = \frac{(1 + \phi\theta)(\phi + \theta)}{1 + 2\phi\theta + \theta^2} = \frac{(0.68)(0.4)}{0.52} = 0.523$$

and after that each lag is multiplied by $\phi$: $\rho_2 = 0.8 \times 0.523 = 0.418$, $\rho_3 = 0.335$. The MA part changes the *starting* level of the ACF; the AR part controls the *rate of decay*.

*Why this matters on a desk:* here the ACF decays at rate $0.8$ but starts at only $0.523$, whereas a pure AR(1) with $\phi = 0.8$ would start at $0.8$. A gap like that in real data is a hint that short-lived noise — like measurement error or bid–ask bounce — sits on top of a slower mean-reverting process. That's exactly the setting where the Kalman filter of Lesson 8 shines.

## Problems

**Problem 1.** For $x_t = 1 + 0.8\,x_{t-1} + \varepsilon_t$ with $\sigma^2 = 0.36$, find the long-run mean, the long-run variance, and $\rho_3$.

**Problem 2.** Which of these AR(1) models are stationary? (a) $\phi = 0.9$; (b) $\phi = -0.7$; (c) $\phi = 1$; (d) $\phi = 1.2$. Describe in words what a sample path of (b) looks like.

**Problem 3.** For the MA(1) $x_t = \varepsilon_t - 0.6\,\varepsilon_{t-1}$ with shock variance $\sigma^2$, compute the variance of $x_t$, $\rho_1$ and $\rho_2$.

**Problem 4.** A pairs-trading spread is well described by an AR(1) with $\phi = 0.9$ on daily data. What is its half-life? If you also have a rule that you close any trade that hasn't converged after four half-lives, how many days is that?

**Problem 5.** An AR(1) has $\mu = 0$, $\phi = 0.7$, $\sigma^2 = 1$ and today $x_t = 2$. Find the 5-step-ahead forecast. The variance of the $h$-step forecast error for an AR(1) is $\sigma^2 (1 - \phi^{2h})/(1 - \phi^2)$; compute it for $h = 5$ and compare it with the unconditional variance.

**Problem 6.** Match each description to AR(1), AR(2), or MA(2): (i) ACF has non-zero values at lags 1 and 2 and is essentially zero after; (ii) ACF decays geometrically, PACF has one significant spike at lag 1; (iii) ACF decays gradually, PACF has significant spikes at lags 1 and 2 only.

## Solutions

**Solution 1.** Mean: $\mu = 1/(1 - 0.8) = 5$. Variance: $0.36/(1 - 0.64) = 0.36/0.36 = 1$. Autocorrelation: $\rho_3 = 0.8^3 = 0.512$.

**Solution 2.** Stationary iff $|\phi| < 1$: (a) yes; (b) yes; (c) no — this is a random walk (unit root); (d) no — it explodes. For (b), each value is $-0.7$ times the previous one plus noise, so the series tends to alternate sign: above the mean, then below, then above. The ACF alternates too: $\rho_1 = -0.7$, $\rho_2 = 0.49$, $\rho_3 = -0.343$.

**Solution 3.** Here $\theta = -0.6$. Variance: $\sigma^2(1 + 0.36) = 1.36\sigma^2$. Lag 1: $\rho_1 = -0.6/1.36 = -0.441$. Lag 2: $\rho_2 = 0$, since $x_t$ and $x_{t-2}$ share no shocks.

**Solution 4.** $h = \ln 0.5 / \ln 0.9 = -0.6931 / -0.1054 = 6.58$ days. Four half-lives is $4 \times 6.58 = 26.3$ days, after which only $0.5^4 = 1/16$ of the original deviation would be expected to remain.

**Solution 5.** Forecast: $0 + 0.7^5 \times 2 = 0.16807 \times 2 = 0.336$. Forecast error variance: $(1 - 0.7^{10})/(1 - 0.49) = (1 - 0.02825)/0.51 = 1.905$, a standard deviation of $1.380$. The unconditional variance is $1/0.51 = 1.961$. After just 5 steps the forecast has lost almost all its value: the uncertainty is nearly as large as if you knew nothing about today's value, and the point forecast has collapsed toward the mean.

**Solution 6.** (i) MA(2): an ACF that cuts off sharply after lag $q = 2$ is the MA fingerprint. (ii) AR(1): geometric ACF decay with a PACF that cuts off after lag 1. (iii) AR(2): gradual ACF decay with a PACF that cuts off after lag 2.
