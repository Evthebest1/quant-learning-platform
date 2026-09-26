---
title: "Geometric Brownian Motion: The Standard Stock Model"
order: 4
est_minutes: 32
---

## Theory

Brownian motion (Lesson 3) is the raw ingredient, but on its own it's a poor model for a stock: it can go negative, and it moves by the same dollar amounts whether the stock trades at \$5 or \$500. Geometric Brownian Motion (GBM) fixes both problems with one idea — let Brownian motion drive the *percentage* changes instead of the dollar changes. GBM is the stock model inside Black–Scholes, and it's the default starting point for almost every simulation you'll write.

### Step 1: Think in returns, not dollar moves

A one-dollar move in a ten-dollar stock is a 10% event; in a thousand-dollar stock it's noise. Traders and risk systems think in **returns** — percentage changes — for exactly this reason. So instead of modelling the change $dS$ directly, model the return $dS/S$ over a tiny time step $dt$:

$$\frac{dS_t}{S_t} = \mu\, dt + \sigma\, dW_t.$$

Read it as: *over the next instant, the stock's return is a predictable piece plus a random piece.*

- $\mu$ is the **drift**: the expected return per year (e.g. $\mu = 0.08$ means 8% per year).
- $\sigma$ is the **volatility**: the standard deviation of returns per year (e.g. $\sigma = 0.20$).
- $dW_t$ is the tiny Brownian increment from Lesson 3: normal with mean 0 and variance $dt$.

Multiplying through by $S_t$ gives the standard form of GBM:

$$dS_t = \mu S_t\, dt + \sigma S_t\, dW_t.$$

This is a **stochastic differential equation** (SDE); Lesson 6 treats SDEs in general. The key feature is that both terms are proportional to $S_t$: a stock twice as expensive moves twice as many dollars, i.e. the same percentage.

### Step 2: A discrete-time picture you can compute by hand

Over one day ($\Delta t = 1/252$) with $\mu = 0.08$ and $\sigma = 0.20$, the return is approximately

$$\frac{\Delta S}{S} \approx 0.08 \times \tfrac{1}{252} + 0.20 \times \sqrt{\tfrac{1}{252}}\, Z \approx 0.00032 + 0.0126\, Z,$$

with $Z$ standard normal. The drift adds 0.032% a day; the noise has a standard deviation of 1.26% a day — about 40 times bigger. On a daily scale, a stock is almost pure noise, which is why daily charts look like random walks and why estimating $\mu$ from data is so hard.

### Step 3: The solution — prices are exponentials of Brownian motion

Because returns compound, it's natural to look at the log price $\ln S_t$. Lesson 5 will derive this properly with Itô's lemma; here is the result:

$$S_T = S_0 \exp\!\Big(\big(\mu - \tfrac12\sigma^2\big)T + \sigma W_T\Big).$$

Two things to notice:

1. **The price is always positive.** An exponential of anything is positive. GBM stocks can fall a lot but never below zero — just like real limited-liability shares.
2. **The drift in the exponent is $\mu - \tfrac12\sigma^2$, not $\mu$.** That $-\tfrac12\sigma^2$ is the most famous correction term in quant finance. Where it comes from is Lesson 5; what it *does* is the rest of this lesson.

### Step 4: The log return is normal; the price is log-normal

Take logs of the solution:

$$\ln\frac{S_T}{S_0} = \big(\mu - \tfrac12\sigma^2\big)T + \sigma W_T \sim \mathcal{N}\Big(\big(\mu - \tfrac12\sigma^2\big)T,\; \sigma^2 T\Big).$$

The **log return** over any horizon is normally distributed. A variable whose log is normal is called **log-normal**, so under GBM the stock price $S_T$ is log-normally distributed.

![The log-normal probability density of a GBM terminal price: bounded at zero on the left, a long right tail, with the median (106) to the left of the mean (108) that the tail drags upward](/diagrams/stage-3/stochastic-processes/04-gbm-terminal-distribution.svg)

Unlike a normal distribution, it's skewed: bounded below by 0, with a long right tail (a stock can triple, but can't fall more than 100%) — and that tail is exactly what pulls the mean above the median, the fact Step 5 quantifies next.

### Step 5: Mean vs median — the two numbers people confuse

Use $S_0 = 100$, $\mu = 0.08$, $\sigma = 0.20$, $T = 1$.

**Median.** Since the log return is normal and symmetric, its median equals its mean, $(\mu - \tfrac12\sigma^2)T = 0.08 - 0.02 = 0.06$. Exponentiating preserves the ordering, so the median price is

$$\text{median}(S_T) = S_0\, e^{(\mu - \frac12\sigma^2)T} = 100\, e^{0.06} \approx 106.18.$$

**Mean.** For a normal $X$ with mean $m$ and variance $v$, a standard result is $E[e^X] = e^{m + v/2}$. Here $m + v/2 = (\mu - \tfrac12\sigma^2)T + \tfrac12\sigma^2 T = \mu T$, so the $\sigma^2$ terms cancel exactly:

$$E[S_T] = S_0\, e^{\mu T} = 100\, e^{0.08} \approx 108.33.$$

That's the whole point of the $-\tfrac12\sigma^2$: it's exactly what's needed so that $\mu$ really is the expected rate of return. **Half of all paths end below 106.18, even though the average is 108.33.** The gap grows with volatility — this is Jensen's inequality from Stage 1 in action, since $e^x$ is convex.

![20 GBM sample paths over one year, with the mean path S₀e^(μt) pulling visibly above the dashed median path as volatility drag compounds](/diagrams/stage-3/stochastic-processes/04-gbm-paths-mean-vs-median.svg)

Watch the two dashed reference curves against the paths: most individual paths hug the lower median curve, while the mean curve is dragged up by the rare big winners.

For completeness, the variance of the price is $\text{Var}(S_T) = S_0^2 e^{2\mu T}\big(e^{\sigma^2 T} - 1\big)$, which gives a standard deviation of about 21.88 here.

### Step 6: Probabilities and ranges

Because the log return is normal, any probability about $S_T$ becomes a normal-table lookup. The probability the stock ends above a level $K$:

$$P(S_T > K) = P\Big(\ln\tfrac{S_T}{S_0} > \ln\tfrac{K}{S_0}\Big) = N\!\left(\frac{\ln(S_0/K) + (\mu - \frac12\sigma^2)T}{\sigma\sqrt{T}}\right),$$

where $N(\cdot)$ is the standard normal CDF. With $K = 100$: $N(0.06/0.20) = N(0.3) \approx 0.6179$.

If that formula looks familiar, it should: replace $\mu$ by the risk-free rate $r$ and it's exactly $N(d_2)$ from Black–Scholes. Stage 2 described $N(d_2)$ as the risk-neutral probability of finishing in-the-money; now you can see *why* — it's the GBM probability of $S_T > K$ under a drift of $r$.

A 95% range for $S_T$ comes from the 95% range of the log return, $0.06 \pm 1.96 \times 0.20$, which is $[-0.332,\, 0.452]$. Exponentiating: $[100e^{-0.332},\, 100e^{0.452}] \approx [71.75,\, 157.15]$. The range is **asymmetric** around 100 — the upside stretches further than the downside, as log-normality predicts.

### Step 7: Where GBM is right and where it's wrong

GBM gets the big things right: positive prices, percentage-based moves, uncertainty growing like $\sqrt{T}$, and a tractable closed-form distribution. That's why Black–Scholes built on it.

What it gets wrong is well documented. Real returns have **fat tails** (crashes far more often than a normal distribution allows — see jumps in Lesson 8), **volatility that changes over time** and clusters (calm and volatile regimes, as in Lesson 2), and the **implied volatility smile** from Stage 2, which is precisely the market's correction for GBM's constant $\sigma$. Treat GBM as the baseline you measure everything else against — not as the truth.

## Examples

**Example 1: The full distribution for a single stock.**
$S_0 = 100$, $\mu = 0.08$, $\sigma = 0.20$, $T = 1$. From the Theory: mean 108.33, median 106.18, $P(S_T > 100) \approx 0.6179$, and a 95% range of about $[71.75, 157.15]$.

Interpretation for a portfolio manager: owning this stock for a year, you expect to make 8.33 on average, you have about a 62% chance of being up at all, and there's a 2.5% chance of losing more than about 28%.

**Example 2: High volatility — most paths lose, yet the mean rises.**
A speculative stock: $S_0 = 100$, $\mu = 0.10$, $\sigma = 0.60$, $T = 1$.

Mean: $100e^{0.10} \approx 110.52$. Median: $100e^{(0.10 - 0.18)} = 100e^{-0.08} \approx 92.31$. Probability of being up:

$$P(S_T > 100) = N\!\Big(\frac{-0.08}{0.60}\Big) = N(-0.133) \approx 0.447.$$

The expected price rises 10.5%, but the typical (median) outcome is a 7.7% *loss*, and 55% of paths end down. The average is propped up by a minority of huge winners. This is why a portfolio of many high-volatility stocks can have a healthy average return while most of its individual holdings lose money — and why "expected return" alone is a misleading summary for volatile assets.

**Example 3: Checking the formulas by simulation.**
Sample 200,000 terminal prices directly from the exact solution.

```python
import numpy as np

rng = np.random.default_rng(42)
S0, mu, sigma, T = 100.0, 0.08, 0.20, 1.0
Z = rng.standard_normal(200_000)
ST = S0 * np.exp((mu - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)

print(round(ST.mean(), 2))        # theory: 108.33
print(round(np.median(ST), 2))    # theory: 106.18
print(round(np.mean(ST > 100), 4))  # theory: 0.6179
```

Output:

```
108.33
106.12
0.6172
```

All three match the theory to within sampling noise. Notice no time-stepping was needed: because GBM has an exact solution, you can jump straight to $S_T$ with one normal draw. Lesson 9 builds on this.

## Problems

**Problem 1.** A stock follows GBM with $S_0 = 50$, $\mu = 0.10$, $\sigma = 0.30$. Over $T = 2$ years, find the mean and the median of $S_T$.

**Problem 2.** For the stock in Problem 1, find the probability that $S_T > 60$ after 2 years.

**Problem 3.** A stock follows GBM with $\mu = 0.12$ and $\sigma = 0.25$. What are the mean and standard deviation of its log return over 3 months ($T = 0.25$)?

**Problem 4.** Someone proposes modelling a \$100 stock as *arithmetic* Brownian motion: $S_T = 100 + 20 W_T$ (dollar volatility 20 per year, no drift). What is the probability that the price is negative at $T = 1$? At $T = 25$? What does this say about using arithmetic BM for long-horizon stock models?

**Problem 5.** Daily log returns of a stock have sample mean 0.0004 and sample standard deviation 0.012. Assuming GBM and 252 trading days per year, estimate $\sigma$ and $\mu$. (Careful: which quantity does the mean log return estimate?)

**Problem 6.** Explain, without formulas, why increasing $\sigma$ while holding $\mu$ fixed *lowers* the median of $S_T$ but leaves its mean unchanged.

## Solutions

**Solution 1.** Mean: $50e^{0.10 \times 2} = 50e^{0.2} \approx 61.07$. Median: $\mu - \tfrac12\sigma^2 = 0.10 - 0.045 = 0.055$, so the median is $50e^{0.055 \times 2} = 50e^{0.11} \approx 55.81$.

**Solution 2.** The log return is normal with mean $0.055 \times 2 = 0.11$ and SD $0.30\sqrt{2} \approx 0.4243$. We need $\ln(S_T/50) > \ln(1.2) \approx 0.1823$:

$$P(S_T > 60) = N\!\Big(\frac{0.11 - 0.1823}{0.4243}\Big) = N(-0.170) \approx 0.432.$$

**Solution 3.** Mean: $(0.12 - \tfrac12 \times 0.0625) \times 0.25 = (0.12 - 0.03125) \times 0.25 \approx 0.0222$. Standard deviation: $0.25\sqrt{0.25} = 0.125$.

**Solution 4.** $S_T \sim \mathcal{N}(100, 400T)$. At $T = 1$ the SD is 20, so $P(S_T < 0) = P(Z < -5) \approx 2.9 \times 10^{-7}$ — negligible. At $T = 25$ the SD is $20 \times 5 = 100$, so $P(S_T < 0) = P(Z < -1) \approx 0.159$. A model that gives a 16% chance of a negative stock price is broken at long horizons. Arithmetic BM can be acceptable over short horizons (and is used for some rates and spreads that *can* go negative), but for equities GBM's multiplicative structure is the right default.

**Solution 5.** Volatility: $\sigma \approx 0.012\sqrt{252} \approx 0.1905$. The mean *log* return per year estimates $\mu - \tfrac12\sigma^2$, not $\mu$: $0.0004 \times 252 = 0.1008$. So $\mu \approx 0.1008 + \tfrac12(0.1905)^2 \approx 0.1008 + 0.0181 = 0.1189$, about 11.9% per year. (In practice this $\mu$ estimate would have a huge standard error — see Lesson 3, Problem 6.)

**Solution 6.** The median of $S_T$ is set by the typical log return, and higher volatility makes the typical path worse: a +20% move followed by a −20% move leaves you at 0.96, and bigger swings compound to bigger losses. That's the $-\tfrac12\sigma^2$ pulling the median down. The mean, though, is an average over *all* paths including the rare huge winners, and higher volatility makes those winners bigger. In GBM these two effects exactly balance, so the mean stays at $S_0 e^{\mu T}$ while the median falls and the distribution becomes more skewed.
