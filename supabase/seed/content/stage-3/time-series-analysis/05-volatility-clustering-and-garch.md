---
title: "Volatility Clustering and GARCH"
order: 5
est_minutes: 33
---

## Theory

So far this module has modelled the *level* of a series — today's return given yesterday's. For liquid assets that turned out to be almost unpredictable. But Lesson 2 hinted at something that *is* predictable: the *size* of moves. Big days cluster together, and so do quiet days. This lesson models that directly. The result, GARCH, is one of the most widely used models in finance — behind risk limits, Value-at-Risk, option pricing inputs and position sizing.

### Step 1: What volatility clustering looks like

Look at a daily return chart for any stock index across a crisis. In calm years, daily moves are mostly within ±1%. Then a shock hits, and for weeks, moves of ±3% or ±4% are routine. Eventually things calm down again. Big moves follow big moves (of either sign); small moves follow small moves. This is **volatility clustering**.

![Two stacked panels from a simulated GARCH(1,1) series: daily returns with visible clusters of larger and smaller swings on top, and the conditional volatility below tracking those clusters, rising during turbulent stretches and decaying back toward a dashed long-run level in calm ones](/diagrams/stage-3/time-series-analysis/05-garch-returns-and-volatility.svg)

In ACF terms (Lesson 2): returns $r_t$ show almost no autocorrelation, but squared returns $r_t^2$ — a rough measure of each day's "size" — show clearly positive autocorrelation that decays slowly. Direction is unpredictable; magnitude is not.

### Step 2: Separating direction from size

Write each day's return (after subtracting its small mean) as

$$r_t = \sigma_t z_t$$

where $z_t$ is a standard shock with mean $0$ and variance $1$ (the unpredictable *direction and surprise*), and $\sigma_t$ is today's **conditional volatility** — the standard deviation of today's return *given everything known up to yesterday*. "Conditional" is the key word. The **unconditional** volatility is a single long-run number; the conditional volatility changes every day as news arrives.

If $\sigma_t$ were constant, returns would be white noise with fixed variance. Volatility clustering means $\sigma_t$ moves, and moves predictably. The model's job is to give a rule for updating $\sigma_t^2$ from yesterday's information.

### Step 3: The simplest update rule — ARCH

The most natural rule: if yesterday's move was big, today's variance should be higher.

$$\sigma_t^2 = \omega + \alpha\, r_{t-1}^2$$

This is the **ARCH(1)** model (AutoRegressive Conditional Heteroskedasticity — "heteroskedasticity" just means non-constant variance). Here $\omega > 0$ is a baseline and $\alpha \ge 0$ controls how strongly yesterday's squared return feeds into today's variance. The problem: memory lasts only one day. To capture volatility that stays elevated for weeks, ARCH needs many lags ($r_{t-1}^2, r_{t-2}^2, \dots$), each with its own coefficient.

### Step 4: GARCH(1,1) — adding memory of the variance itself

The elegant fix, due to Bollerslev, is to also include *yesterday's variance*:

$$\sigma_t^2 = \omega + \alpha\, r_{t-1}^2 + \beta\, \sigma_{t-1}^2$$

This is **GARCH(1,1)** (the G is "Generalized"). Read it as a weighted blend of three things:

- $\omega$: a constant that anchors the long-run level.
- $\alpha\, r_{t-1}^2$: the **news** term — how much yesterday's surprise moves today's variance.
- $\beta\, \sigma_{t-1}^2$: the **memory** term — how much of yesterday's variance estimate carries over.

Typical daily estimates for equity indices put $\alpha$ around 0.05–0.10 and $\beta$ around 0.85–0.93. So each day's variance is mostly yesterday's variance, nudged by yesterday's news.

Plug in numbers: $\omega = 0.000002$, $\alpha = 0.08$, $\beta = 0.90$. Suppose yesterday's variance was $\sigma_{t-1}^2 = 0.0001$ (a daily volatility of $\sqrt{0.0001} = 0.01$, i.e. 1%), and yesterday the market fell 3%, so $r_{t-1} = -0.03$ and $r_{t-1}^2 = 0.0009$. Then

$$\sigma_t^2 = 0.000002 + 0.08 \times 0.0009 + 0.90 \times 0.0001 = 0.000164$$

Today's volatility is $\sqrt{0.000164} = 0.0128$, or 1.28%. One bad day raised the volatility estimate by more than a quarter. Notice the sign didn't matter — a +3% day would have done the same, because the return is squared.

### Step 5: Persistence and the long-run variance

Two numbers summarise a GARCH(1,1).

**Persistence** is $\alpha + \beta$. It measures how long volatility shocks last. The model is stationary (volatility doesn't drift off to infinity) only if $\alpha + \beta < 1$. Here, $0.08 + 0.90 = 0.98$.

**Long-run variance** $V_L$ is where the variance settles when there's no unusual news. Set $\sigma_t^2 = \sigma_{t-1}^2 = V_L$ and replace $r_{t-1}^2$ by its average, $V_L$: then $V_L = \omega + (\alpha + \beta)V_L$, so

$$V_L = \frac{\omega}{1 - \alpha - \beta}$$

With our numbers, $V_L = 0.000002/0.02 = 0.0001$: a long-run daily volatility of 1%, or $\sqrt{252} \times 0.01 = 15.9\%$ annualised.

### Step 6: Forecasting volatility and its half-life

GARCH forecasts mean-revert toward $V_L$ at rate $\alpha + \beta$. Standing at day $t$ with next-day variance $\sigma_{t+1}^2$ already computed, the forecast $h$ days ahead is

$$E[\sigma_{t+h}^2] = V_L + (\alpha + \beta)^{h-1}\left(\sigma_{t+1}^2 - V_L\right)$$

This is exactly the AR(1) forecast from Lesson 3, applied to variance, with $\alpha + \beta$ playing the role of $\phi$. So the **half-life** of a volatility shock is

$$h = \frac{\ln 0.5}{\ln(\alpha + \beta)}$$

With persistence 0.98, $h = 34.3$ days. After the 3% drop above, variance was $0.000164$, which is $0.000064$ above $V_L$. Ten days later, the expected excess is $0.98^9 \times 0.000064$, giving a forecast variance of $0.000153$ — volatility of about 1.24%, still elevated.

![A line chart of the forecast daily volatility after the 3% shock, starting near 1.28% and decaying smoothly toward a dashed 1.0% long-run level, crossing the half-life mark at about 34 days](/diagrams/stage-3/time-series-analysis/05-garch-volatility-forecast-decay.svg)

That's why post-crash volatility lingers for weeks — the curve above is still well above its long-run level a full month out.

### Step 7: Why clustering creates fat tails

Even if each $z_t$ is perfectly normal, a GARCH series has **fat tails** — more extreme days than a normal distribution with the same overall variance. The reason: the return distribution is a mixture of calm days (small $\sigma_t$) and turbulent days (large $\sigma_t$). Mixing normals with different spreads produces a sharper peak and heavier tails. Measured by **kurtosis** (normal = 3), GARCH returns exceed 3. Real returns often exceed it by even more, which is why practitioners frequently use a fat-tailed Student-t distribution for $z_t$.

### Step 8: Variants and practice

A few extensions you'll meet constantly:

- **EWMA** (RiskMetrics): $\sigma_t^2 = \lambda\sigma_{t-1}^2 + (1-\lambda)r_{t-1}^2$, with $\lambda \approx 0.94$ for daily data. It's GARCH with $\omega = 0$ and $\alpha + \beta = 1$ — no long-run anchor, so forecasts don't mean-revert. Simple and robust, which is why risk systems love it.
- **GJR-GARCH / EGARCH**: let negative returns raise volatility more than positive ones (the **leverage effect** — equity volatility jumps on sell-offs much more than on rallies).
- Parameters are estimated by maximum likelihood (Lesson 4); in Python the `arch` package is the standard tool.

### Step 9: Why this matters on a desk

GARCH turns "risk" from a fixed historical number into a daily forecast. Risk desks set Value-at-Risk limits from it; volatility-targeting funds scale positions down when forecast volatility rises; options traders compare GARCH forecasts with implied volatility to judge whether options are cheap or rich. And as a diagnostic, a Ljung–Box test on squared residuals (Lesson 4) is how you learn you need it in the first place.

## Examples

**Example 1: Simulating GARCH and checking its fingerprints.**
We simulate 5000 days from the GARCH(1,1) above and check: overall volatility versus $\sqrt{V_L}$, the ACF of returns versus squared returns, kurtosis, and how far the daily volatility swings.

```python
import numpy as np

def acf(x, max_lag):
    d = x - x.mean()
    return np.array([np.sum(d[k:] * d[:-k]) for k in range(1, max_lag + 1)]) / np.sum(d**2)

omega, alpha, beta = 0.000002, 0.08, 0.90
long_run_var = omega / (1 - alpha - beta)

rng = np.random.default_rng(3)
T = 5000
r = np.zeros(T)
var = np.full(T, long_run_var)            # start at the long-run variance
for t in range(1, T):
    var[t] = omega + alpha * r[t - 1]**2 + beta * var[t - 1]
    r[t] = np.sqrt(var[t]) * rng.normal()

print("long-run daily vol (theory):", round(np.sqrt(long_run_var), 4))
print("sample daily vol:           ", round(r.std(), 4))
print("ACF of returns,         lags 1-5:", np.round(acf(r, 5), 3))
print("ACF of squared returns, lags 1-5:", np.round(acf(r**2, 5), 3))
kurt = np.mean((r - r.mean())**4) / r.var()**2
print("kurtosis (normal = 3):", round(kurt, 2))
print("lowest / highest daily vol in sample:", round(np.sqrt(var.min()), 4), round(np.sqrt(var.max()), 4))
```

Output:

```
long-run daily vol (theory): 0.01
sample daily vol:            0.0101
ACF of returns,         lags 1-5: [-0.006 -0.017  0.01   0.027 -0.005]
ACF of squared returns, lags 1-5: [0.221 0.197 0.185 0.168 0.185]
kurtosis (normal = 3): 3.92
lowest / highest daily vol in sample: 0.0057 0.025
```

Every fingerprint of real market data appears, even though each shock $z_t$ was drawn from a normal distribution: returns are uncorrelated (all within the $\pm 1.96/\sqrt{5000} = \pm 0.028$ band), squared returns are strongly and persistently autocorrelated, kurtosis is above 3, and the conditional daily volatility ranged from 0.57% to 2.5% — more than a fourfold swing — around a long-run value of 1%.

*Why this matters on a desk:* a risk model using the single number 1.01% would be roughly right on average and badly wrong exactly when it matters most — in the turbulent stretches.

**Example 2: How GARCH changes a risk number.**
A desk holds a 1,000,000 position in an index with the GARCH parameters above. A simple one-day 95% Value-at-Risk (VaR) is $1.645 \times \sigma \times$ position size. Using the long-run volatility of 1%, VaR is 16,450. After yesterday's 3% drop, the GARCH volatility for today is 1.2806%, so VaR is $1.645 \times 0.012806 \times 1{,}000{,}000 \approx 21{,}066$ — about 28% higher.

*Why this matters on a desk:* if the VaR limit is 20,000, the desk was comfortably inside it yesterday and is over it today without having traded. It must cut the position by about 5% (to $20{,}000/21{,}066$ of its size), exactly the kind of mechanical de-risking many firms apply after a shock.

**Example 3: Volatility over a 10-day horizon.**
Continuing the same example, what's the total variance over the next 10 days? Sum the daily forecasts: $\sum_{h=1}^{10}\left[V_L + 0.98^{h-1}(0.000164 - 0.0001)\right] = 0.001585$, giving a 10-day volatility of $\sqrt{0.001585} = 3.98\%$. The naive $\sqrt{10} \times 1\% = 3.16\%$ understates it, because it ignores that volatility is currently elevated and will stay that way for weeks.

*Why this matters on a desk:* options with 10 days to expiry depend on exactly this cumulative variance. A trader using the long-run number would think options priced for 4% ten-day volatility were expensive; the GARCH forecast says they're about fair.

## Problems

**Problem 1.** A GARCH(1,1) has $\omega = 0.000005$, $\alpha = 0.10$, $\beta = 0.85$. Compute the persistence, the long-run daily variance and volatility, and the half-life of volatility shocks.

**Problem 2.** Using the model in Problem 1, yesterday's conditional variance was $0.0002$ and yesterday's return was $+0.5\%$. Compute today's conditional variance and volatility. Did volatility go up or down, and why?

**Problem 3.** Someone estimates a GARCH(1,1) and reports $\alpha = 0.12$, $\beta = 0.90$. What's wrong with using this model for long-horizon forecasting?

**Problem 4.** An EWMA model with $\lambda = 0.94$ has yesterday's variance $0.0001$, and yesterday's return was $-2\%$. Compute today's variance and volatility. Why doesn't EWMA have a long-run variance?

**Problem 5.** With the parameters of Problem 1, the next-day variance is $\sigma_{t+1}^2 = 0.0004$ after a market shock. Forecast the daily variance 20 days ahead, $E[\sigma_{t+20}^2]$, and the corresponding daily volatility.

**Problem 6.** Explain in words why a GARCH model driven by *normal* shocks still produces return distributions with fat tails, and why this matters for a risk manager who computes VaR assuming a normal distribution with the full-sample standard deviation.

## Solutions

**Solution 1.** Persistence $\alpha + \beta = 0.95$. Long-run variance $V_L = 0.000005/(1 - 0.95) = 0.0001$, so long-run daily volatility is $1\%$ (about 15.9% annualised). Half-life $= \ln 0.5/\ln 0.95 = 13.5$ days.

**Solution 2.** $\sigma_t^2 = 0.000005 + 0.10 \times 0.005^2 + 0.85 \times 0.0002 = 0.000005 + 0.0000025 + 0.00017 = 0.0001775$. Volatility $= \sqrt{0.0001775} = 1.332\%$, down from $\sqrt{0.0002} = 1.414\%$. Yesterday's move (0.5%) was small relative to yesterday's expected volatility, so the news term added little while the memory term shrank the old variance by 15%. Quiet days pull volatility down toward the 1% long-run level.

**Solution 3.** Persistence $= 0.12 + 0.90 = 1.02 > 1$. The model is not stationary: the long-run variance formula gives $\omega/(1 - 1.02) < 0$, which is meaningless, and multi-step forecasts $V_L + 1.02^{h-1}(\dots)$ grow without bound instead of mean-reverting. In practice this usually signals an estimation problem (a structural break, such as a shift from a calm to a volatile regime, can push estimated persistence to 1 or above). The estimate should be re-checked or re-estimated with the constraint $\alpha + \beta < 1$.

**Solution 4.** $\sigma_t^2 = 0.94 \times 0.0001 + 0.06 \times 0.0004 = 0.000094 + 0.000024 = 0.000118$, so volatility is $\sqrt{0.000118} = 1.086\%$. EWMA is GARCH with $\omega = 0$ and $\alpha + \beta = 0.06 + 0.94 = 1$. The long-run formula $\omega/(1 - \alpha - \beta)$ becomes $0/0$ — undefined. Economically, EWMA forecasts that today's variance persists indefinitely; it never pulls back toward a long-run level.

**Solution 5.** $E[\sigma_{t+20}^2] = V_L + 0.95^{19}(0.0004 - 0.0001) = 0.0001 + 0.37735 \times 0.0003 = 0.0002132$. Daily volatility $= \sqrt{0.0002132} = 1.46\%$. Twenty days on, the forecast is still well above the 1% long-run level, although the excess variance above $V_L$ has shrunk to about 38% of its starting size ($0.0001132$ versus $0.0003$).

**Solution 6.** In a GARCH model each day's return is a normal draw scaled by that day's volatility, and that volatility varies. Over a long sample, the returns are therefore a mixture of narrow normals (calm days) and wide normals (turbulent days). Such a mixture has more observations near zero *and* more extreme observations than a single normal with the same average variance — higher kurtosis, fatter tails. A risk manager using one normal distribution with the full-sample standard deviation will underestimate the frequency of large losses overall, and especially during turbulent periods, when the true conditional volatility is far above the average. Their VaR will be breached much more often than the nominal 5% (or 1%) in exactly the periods when losses hurt most.
