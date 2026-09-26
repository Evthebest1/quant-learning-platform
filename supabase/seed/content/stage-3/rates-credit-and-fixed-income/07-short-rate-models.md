---
title: "Short-Rate Models: Vasicek and Beyond"
order: 7
est_minutes: 35
---

## Theory

Everything so far has been a snapshot: today's curve, today's prices. But rates *move*, and many products depend on how they move: options on bonds, caps and floors, callable bonds, mortgages. Pricing those needs a model of how interest rates evolve randomly over time. The simplest family, and the one every quant learns first, is the **short-rate model**. This lesson builds the classic example, **Vasicek**, from its intuition up, and then shows what it gets right and wrong.

Throughout this lesson, rates are **continuously compounded**, so a zero-coupon bond paying 1 at $T$ is worth $e^{-yT}$ for a yield $y$.

### Step 1: What is "the short rate"?

The **short rate** $r_t$ is the interest rate for borrowing over an instant at time $t$, the very front of the yield curve. In practice think of it as the overnight rate, which central banks steer. If you knew the whole future path of $r_t$ for certain, a zero-coupon bond paying 1 at $T$ would be worth:

$$
P(0,T) = e^{-\int_0^T r_t\,dt}
$$

This is just continuous discounting at a rate that changes over time. The integral adds up all the instantaneous rates along the way.

The future path is random, so the bond price is the *average* of that discount over all possible paths, taken under the risk-neutral measure you met with Black–Scholes:

$$
P(0,T) = \mathbb{E}\!\left[e^{-\int_0^T r_t\,dt}\right]
$$

So a short-rate model only has to describe how $r_t$ moves. The whole yield curve then follows.

### Step 2: What should a rate model look like?

Before writing any equations, list what real short rates do:

1. They move randomly day to day.
2. They don't drift off to infinity or wander forever like a stock price. High rates tend to come down, and low rates tend to go back up. Central banks lean against extremes. This is called **mean reversion**.
3. They tend to be positive, though Europe and Japan went negative for years in the 2010s.

A stock-price model (random walk with growth) fails property 2. We need something that is pulled back towards a long-run level.

### Step 3: The Vasicek model, one term at a time

Vasicek (1977) writes the change in the short rate over a small time step $dt$ as:

$$
dr_t = a(b - r_t)\,dt + \sigma\,dW_t
$$

Read it term by term, with the concrete parameters used below: $a = 0.3$, $b = 0.04$, $\sigma = 0.01$ and starting rate $r_0 = 0.02$.

- $b$ is the **long-run mean**, the level rates are pulled towards (4%).
- $a$ is the **speed of mean reversion**. The pull term $a(b - r_t)$ is positive when $r_t < b$ (rates drift up) and negative when $r_t > b$ (they drift down). Today $r_0 = 2\%$, so the drift is $0.3 \times (0.04 - 0.02) = 0.006$ per year: rates are being pulled up at about 60 bp a year to start with.
- $\sigma\,dW_t$ is the **random shock**. $dW_t$ is a normal random variable with mean 0 and variance $dt$ (the Brownian increment from Stage 2), and $\sigma = 0.01$ scales it. Over a year the shock alone has a standard deviation of 1%, or 100 bp.

A physical picture: a ball attached to a spring (the pull towards $b$) being knocked around randomly (the shocks).

![Fifteen simulated Vasicek short-rate paths starting at 2% and wandering randomly, all loosely pulled upward around a smooth expected-path curve that rises toward the dashed 4% long-run mean](/diagrams/stage-3/rates-credit-and-fixed-income/07-vasicek-short-rate-paths.svg)

### Step 4: The distribution of future rates

Vasicek is popular because everything can be computed exactly. The future short rate is normally distributed, with mean and variance:

$$
\mathbb{E}[r_t] = b + (r_0 - b)e^{-at}, \qquad \text{Var}[r_t] = \frac{\sigma^2}{2a}\left(1 - e^{-2at}\right)
$$

Plug in numbers. After 1 year the mean is $0.04 + (0.02 - 0.04)e^{-0.3} = 0.025184$ and the standard deviation is $0.008672$. After 5 years the mean is $0.035537$ and the standard deviation is $0.012584$.

Two useful things to read off:

- **Half-life.** The gap to the mean shrinks by $e^{-at}$, so it halves after $\ln 2 / a = 2.31$ years. A shock to rates is expected to be half gone in about 2.3 years.
- **Long-run spread.** As $t \to \infty$, the variance stops growing and settles at $\sigma^2/(2a)$, a standard deviation of $0.01/\sqrt{0.6} = 0.012910$. That's mean reversion at work. A random walk's variance would keep growing forever.

### Step 5: Zero-coupon bond prices in closed form

Because $r_t$ is normal, its integral is normal too, and the expectation in Step 1 can be computed exactly. The result is:

$$
P(0,T) = A(T)\,e^{-B(T)\,r_0}, \qquad B(T) = \frac{1 - e^{-aT}}{a}
$$

$$
\ln A(T) = \frac{(B(T) - T)\left(a^2 b - \sigma^2/2\right)}{a^2} - \frac{\sigma^2 B(T)^2}{4a}
$$

You don't need to memorise $A(T)$. Understand $B(T)$ instead. Since $\partial P/\partial r_0 = -B(T)\,P$, **$B(T)$ is the bond's duration with respect to the short rate.** For small $T$, $B(T) \approx T$ (ordinary duration). For large $T$ it levels off at $1/a = 3.33$. Mean reversion means a shock to today's short rate is expected to fade away, so it hardly affects long-dated bonds. That's a real feature of markets: the front end of the curve moves more than the back.

With our parameters, the model's continuously compounded yields $-\ln P(0,T)/T$ are 2.27% at 1 year, 2.49% at 2, 2.95% at 5, 3.34% at 10 and 3.73% at 30.

![The model yield curve rising from 2.27% at 1 year to 3.73% at 30 years, levelling off toward a dashed asymptote just below 3.94%](/diagrams/stage-3/rates-credit-and-fixed-income/07-vasicek-model-yield-curve.svg)

That's an upward-sloping curve, rising from the low starting rate toward the long-run level. As $T \to \infty$ the yield tends to $b - \sigma^2/(2a^2) = 3.94\%$, slightly below $b$. The small gap is a convexity effect: randomness in rates makes bonds slightly more valuable (Lesson 4), which pushes yields down.

### Step 6: Check the formula by simulation

A closed form is only trustworthy if you can reproduce it independently. Simulate many rate paths in small steps (the Euler method), discount each path by $e^{-\int r\,dt}$, and average:

```python
import numpy as np

a, b, sigma, r0 = 0.3, 0.04, 0.01, 0.02     # Vasicek parameters

def vasicek_price(T):
    B = (1 - np.exp(-a * T)) / a
    lnA = (B - T) * (a**2 * b - sigma**2 / 2) / a**2 - sigma**2 * B**2 / (4 * a)
    return np.exp(lnA - B * r0)

# Monte Carlo: simulate short-rate paths, discount by exp(-integral of r dt)
rng = np.random.default_rng(42)
T, steps, paths = 5.0, 5 * 252, 20_000
dt = T / steps
r = np.full(paths, r0)
integral = np.zeros(paths)
for _ in range(steps):
    integral += r * dt
    r = r + a * (b - r) * dt + sigma * np.sqrt(dt) * rng.standard_normal(paths)

print(f"formula P(0,5) = {vasicek_price(5):.6f}")
print(f"Monte Carlo    = {np.exp(-integral).mean():.6f}")
print(f"mean r(5): MC {r.mean():.5f} vs formula {b + (r0 - b) * np.exp(-a * 5):.5f}")
```

```
formula P(0,5) = 0.862924
Monte Carlo    = 0.862931
mean r(5): MC 0.03561 vs formula 0.03554
```

The two agree to within Monte Carlo noise. This pattern (a closed form where one exists, simulation to check it and to price things that have no closed form) is the daily workflow of a quant.

### Step 7: Vasicek's weaknesses, and what came next

- **Negative rates.** Normal distributions have tails on both sides, so Vasicek allows $r_t < 0$. With our parameters the chance is small (about 0.24% at 5 years), but with low $b$ or high $\sigma$ it's substantial. Before 2014 this was treated as a flaw. After negative rates showed up in Europe, it looked more like a feature.
- **CIR (Cox–Ingersoll–Ross)** changes the shock to $\sigma\sqrt{r_t}\,dW_t$. The volatility shrinks as rates approach zero, which keeps rates non-negative. There's still a closed form for bond prices.
- **Doesn't fit today's curve.** With only three parameters, Vasicek produces *a* curve shape but can't match every observed market price. **Hull–White** fixes this by making the long-run level time-dependent, $b \to \theta(t)$, chosen so the model reproduces today's bootstrapped curve (Lesson 5) exactly. That's what desks actually use for pricing, since a model that misprices plain bonds can't be trusted on exotics.
- **One factor.** Every point of the curve is driven by the single random $r_t$, so all yields move together (perfectly correlated). Real curves also twist and bend. Multi-factor models (two-factor Hull–White, and the LIBOR/SOFR market models) address this.

### Step 8: What a desk uses this for

Nobody needs Vasicek to price a plain bond: the bootstrapped curve does that exactly. Short-rate models earn their keep on products whose value depends on **rate volatility and path**: Bermudan swaptions (options to enter a swap on several dates), callable bonds, and the embedded prepayment option in mortgages. A calibrated Hull–White tree or Monte Carlo is still a standard workhorse for these on exotic rates desks.

## Examples

**Example 1: Expected path and uncertainty.**
With $a = 0.3$, $b = 0.04$, $\sigma = 0.01$ and $r_0 = 0.02$: the expected rate in 1 year is 2.52% with standard deviation 0.87%. A rough 95% range (±2 standard deviations) is 0.78% to 4.25%. The chance of a negative rate in 1 year is $\Phi(-0.025184/0.008672) = 0.18\%$, where $\Phi$ is the standard normal CDF. *Why this matters on a desk:* risk managers use exactly this kind of distribution to size stress scenarios for rate-sensitive books.

**Example 2: Short-rate duration $B(T)$.**
$B(1) = 0.864$, $B(5) = 2.590$, $B(10) = 3.167$ and $B(30) = 3.333$. If the short rate jumps 10 bp and the model is right, a 30-year zero moves by only about $3.333 \times 0.001 = 0.33\%$ in price, not the $30 \times 0.001 = 3\%$ that a parallel shift would cause. *Why this matters on a desk:* a one-factor model says long bonds hardly react to central-bank moves. Real 30-year yields do react somewhat, one sign that a single mean-reverting factor is too simple for long-end risk.

**Example 3: Reading off the model yield curve.**
The model gives $P(0,1) = 0.977548$ and $P(0,10) = 0.716274$, so yields $-\ln(0.977548)/1 = 2.27\%$ and $-\ln(0.716274)/10 = 3.34\%$. If the market's 10-year zero yield were 3.60%, this uncalibrated Vasicek would misprice 10-year bonds by about 26 bp. *Why this matters on a desk:* that gap is exactly why desks use Hull–White with a fitted $\theta(t)$ rather than raw Vasicek.

## Problems

**Problem 1.** A Vasicek model has $a = 0.5$, $b = 0.03$, $\sigma = 0.015$ and $r_0 = 0.05$. Compute the mean and standard deviation of $r_2$ (the short rate in 2 years).

**Problem 2.** For the model in Problem 1, compute the half-life of a rate shock and the long-run standard deviation of the short rate.

**Problem 3.** Using the model in Problem 1, compute $B(3)$ and use it to explain how much a 3-year zero's price changes (in percent) for a 10 bp jump in $r_0$.

**Problem 4.** The Problem 1 model gives $P(0,1) = 0.955317$ and $P(0,3) = 0.886304$. Compute the continuously compounded 1-year and 3-year yields. Is the model curve upward or downward sloping here? Explain why, using $r_0$ and $b$.

**Problem 5.** A colleague proposes pricing a 10-year Bermudan swaption with an uncalibrated Vasicek model because "it has a closed form, so it's exact." Give two distinct reasons this is a bad idea.

## Solutions

**Solution 1.** Mean: $0.03 + (0.05 - 0.03)e^{-0.5 \times 2} = 0.03 + 0.02 \times 0.367879 = 0.037358$, about 3.74%. Variance: $\frac{0.015^2}{2 \times 0.5}(1 - e^{-2}) = 0.000225 \times 0.864665 = 0.00019455$. Standard deviation: $\sqrt{0.00019455} = 0.013948$, about 1.39%.

**Solution 2.** Half-life $= \ln 2/a = 0.693147/0.5 = 1.386$ years. Long-run standard deviation $= \sigma/\sqrt{2a} = 0.015/\sqrt{1} = 0.015$, i.e. 1.5%.

**Solution 3.** $B(3) = (1 - e^{-1.5})/0.5 = (1 - 0.223130)/0.5 = 1.553740$. Since $\partial P/\partial r_0 = -B\,P$, a 10 bp rise changes the price by about $-1.5537 \times 0.001 = -0.155\%$. A parallel yield shift would move a 3-year zero by about 0.3%. Mean reversion halves the effect, because a jump in today's short rate is expected to fade.

**Solution 4.** $y_1 = -\ln(0.955317) = 4.571\%$. $y_3 = -\ln(0.886304)/3 = 4.023\%$. The curve slopes **downward**. Today's short rate (5%) is above the long-run mean (3%), so the model expects rates to fall. Longer yields average in those lower expected future rates.

**Solution 5.** (1) *It won't match the market.* An uncalibrated Vasicek doesn't reproduce today's bootstrapped curve, so it misprices even the underlying swaps. Any option value built on top inherits that error. A closed form is exact *within the model*, and that doesn't make the model right. Use Hull–White fitted to the curve and calibrated to swaption volatilities. (2) *One factor with normal rates may be the wrong dynamics.* A Bermudan's value depends on how different parts of the curve move relative to each other over time, and a one-factor model forces perfect correlation between them. Also, a Bermudan swaption has no closed form in Vasicek anyway (early exercise needs a tree, a PDE or Monte Carlo with regression), so the premise itself is wrong.
