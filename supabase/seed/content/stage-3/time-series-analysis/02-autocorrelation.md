---
title: "Autocorrelation: Does the Past Predict the Future?"
order: 2
est_minutes: 30
---

## Theory

Every short-term trading signal rests on one belief: something about the past tells you something about the future. The simplest version of that belief is "yesterday's return tells me something about today's return." Autocorrelation is the number that measures whether that's true. It is the first thing a quant computes when handed a new series, and it's the foundation for every model in the rest of this module.

### Step 1: Correlation, but with yourself

From Stage 1 you know **correlation**: a number between −1 and 1 measuring how two variables move together. Autocorrelation ("self-correlation") uses the same idea on a single series. Take a column of daily returns, make a copy shifted down by one day, and line them up:

| day | return today | return yesterday |
|---|---|---|
| 2 | $x_2$ | $x_1$ |
| 3 | $x_3$ | $x_2$ |
| 4 | $x_4$ | $x_3$ |

Now compute the correlation between the two columns. That number is the **lag-1 autocorrelation**, written $\rho_1$. If it's positive, an up day tends to be followed by another up day (**momentum**). If it's negative, an up day tends to be followed by a down day (**mean reversion**). If it's zero, yesterday's return tells you nothing linear about today's.

Shift by two days instead of one and you get the **lag-2 autocorrelation** $\rho_2$, and so on. In general $\rho_k$ is the correlation between the series and itself $k$ steps earlier; $k$ is called the **lag**.

### Step 2: The formula, built from pieces you know

For a stationary series with mean $\mu$ and variance $\gamma_0$, define the **autocovariance at lag $k$**:

$$\gamma_k = \text{Cov}(x_t, x_{t-k}) = E[(x_t - \mu)(x_{t-k} - \mu)]$$

Stationarity (Lesson 1) is what makes this well defined: the covariance depends only on the gap $k$, not on the date $t$. At lag $0$ it is just the variance, $\gamma_0 = \text{Var}(x_t)$. Dividing by the variance gives the **autocorrelation**:

$$\rho_k = \frac{\gamma_k}{\gamma_0}$$

So $\rho_0 = 1$ always, and $-1 \le \rho_k \le 1$. The list $\rho_1, \rho_2, \rho_3, \dots$ viewed as a function of $k$ is the **autocorrelation function**, or **ACF**. Plotted as a bar chart against $k$ it's called a **correlogram**.

### Step 3: Computing it from data

With observations $x_1, \dots, x_T$ and sample mean $\bar{x}$, the **sample ACF** is

$$\hat{\rho}_k = \frac{\sum_{t=k+1}^{T} (x_t - \bar{x})(x_{t-k} - \bar{x})}{\sum_{t=1}^{T} (x_t - \bar{x})^2}$$

Tiny example to see the mechanics. Series: $2, 4, 3, 5, 6$. The mean is $4$, so the deviations are $-2, 0, -1, 1, 2$. Denominator: $4 + 0 + 1 + 1 + 4 = 10$. For lag 1, multiply each deviation by the one before it: $(0)(-2) + (-1)(0) + (1)(-1) + (2)(1) = 1$, so $\hat{\rho}_1 = 1/10 = 0.1$. For lag 2, multiply each deviation by the one two steps before: $(-1)(-2) + (1)(0) + (2)(-1) = 0$, so $\hat{\rho}_2 = 0$.

(Notice the denominator uses all $T$ terms while the numerator only has $T-k$. That's the standard convention; it shrinks the estimates slightly toward zero at long lags and keeps the ACF well behaved.)

### Step 4: White noise — the "no memory" benchmark

**White noise** is a series of uncorrelated values with constant mean and variance: every $\rho_k = 0$ for $k \ge 1$. It is the time-series version of "pure randomness," and it's the null hypothesis for almost everything: if returns are white noise, their past contains no linear forecasting information.

But even true white noise produces sample autocorrelations that aren't exactly zero — you're estimating from finite data. How big can they get by pure chance? For white noise, each $\hat{\rho}_k$ is approximately normal with mean $0$ and standard deviation $1/\sqrt{T}$. So a 95% band is

$$\pm \frac{1.96}{\sqrt{T}}$$

With one year of daily data ($T = 250$) the band is $\pm 0.124$. With four years ($T = 1000$) it's $\pm 0.062$. Any $\hat{\rho}_k$ inside the band is consistent with "no real autocorrelation." These are the dashed lines you see on every correlogram.

![Two correlograms side by side: white-noise autocorrelation bars mostly inside a dashed significance band, next to a series-with-memory whose bars start high and decay geometrically, well outside the band at short lags](/diagrams/stage-3/time-series-analysis/02-correlogram-white-noise-vs-memory.svg)

A crucial caveat: at the 5% level, one bar in twenty will poke outside the band *even for pure noise*. Look at 20 lags and you should expect about one "significant" spike by luck. Lesson 4 introduces the Ljung–Box test, which checks many lags jointly to avoid exactly this trap.

### Step 5: What autocorrelation means for forecasting

For a stationary series, the best *linear* forecast of today's value using only yesterday's is

$$\hat{x}_t = \mu + \rho_1 (x_{t-1} - \mu)$$

So $\rho_1$ is literally the fraction of yesterday's deviation from the mean that you expect to persist. With $\rho_1 = 0.3$, a day 2 units above average predicts tomorrow 0.6 units above average. And the share of today's variance this forecast explains is $\rho_1^2$ — so $\rho_1 = 0.1$ explains just 1%. In liquid markets, return autocorrelations are usually tiny, which is why simple "yesterday predicts today" strategies rarely survive transaction costs.

### Step 6: What real markets look like

The ACF of real financial series has a few famous signatures:

- **Price levels:** $\hat{\rho}_k$ close to 1 at every lag, decaying very slowly. That's the signature of a random walk — each price is basically yesterday's price plus a small change. It is also a warning sign that you're looking at a non-stationary series.
- **Daily returns of liquid stocks and indices:** almost all bars inside the band. Markets are roughly efficient at this horizon.
- **Small or illiquid stocks, or very short intraday horizons:** sometimes noticeable negative $\rho_1$ — from **bid–ask bounce** (trades alternately printing at the bid and ask make measured returns flip sign) or from temporary price pressure reversing.
- **Squared or absolute returns:** clearly positive autocorrelation that decays slowly over many lags. Big moves follow big moves, even though the *direction* is unpredictable. This is **volatility clustering**, and it's the subject of Lesson 5.

![Two correlograms: daily returns with every bar inside the significance band, next to squared daily returns whose bars sit persistently well above the band for ten lags](/diagrams/stage-3/time-series-analysis/02-returns-vs-squared-returns-acf.svg)

That last point teaches something important: zero autocorrelation in returns does *not* mean returns are independent. Uncorrelated means no *linear* relationship in the level; there can still be strong dependence in the size of moves.

### Step 7: Why this matters on a desk

Autocorrelation is the quickest possible health check. Before building a signal, a quant looks at the ACF of the returns being traded (is there any linear predictability at all?), the ACF of squared returns (is volatility clustering, so risk estimates need to adapt?), and later the ACF of a model's residuals (did the model capture all the structure?). It also matters for risk: positively autocorrelated returns make the naive $\sqrt{t}$ volatility scaling underestimate multi-day risk, while negatively autocorrelated returns make it overestimate.

## Examples

**Example 1: Computing a correlogram, and a false alarm.**
We compute the sample ACF for 1000 values of simulated white noise, and for a series with built-in memory where each value is half of the previous one plus a fresh shock.

```python
import numpy as np

def acf(x, max_lag):
    """Sample autocorrelations at lags 1..max_lag."""
    d = x - x.mean()
    denom = np.sum(d**2)
    return np.array([np.sum(d[k:] * d[:-k]) / denom for k in range(1, max_lag + 1)])

rng = np.random.default_rng(42)
T = 1000
noise = rng.normal(0, 1, T)            # white noise: no memory at all

ar = np.zeros(T)                        # a series with memory:
for t in range(1, T):                   # today = 0.5 * yesterday + new shock
    ar[t] = 0.5 * ar[t - 1] + noise[t]

print("95% band: +/-", round(1.96 / np.sqrt(T), 3))
print("white noise ACF:", np.round(acf(noise, 5), 3))
print("memory ACF:     ", np.round(acf(ar, 5), 3))
print("theory 0.5^k:   ", np.round(0.5 ** np.arange(1, 6), 3))
```

Output:

```
95% band: +/- 0.062
white noise ACF: [ 0.087 -0.033 -0.002 -0.009 -0.011]
memory ACF:      [0.547 0.246 0.115 0.043 0.007]
theory 0.5^k:    [0.5   0.25  0.125 0.062 0.031]
```

The memory series has a clear, geometrically decaying ACF, close to the theoretical $0.5^k$ pattern you'll derive in Lesson 3. The white noise is inside the band at lags 2–5 — but its lag-1 value, $0.087$, is *outside* the $\pm 0.062$ band, even though we know for certain the series has no memory.

*Why this matters on a desk:* this is the false-alarm problem in action. A researcher who scanned many series and traded every one with a "significant" lag-1 bar would be trading pure noise a meaningful fraction of the time. One bar outside the band is weak evidence; a persistent, interpretable pattern across lags is strong evidence.

**Example 2: Turning an autocorrelation into a forecast.**
A small-cap stock's daily returns have mean $0.0004$ and lag-1 autocorrelation $\hat{\rho}_1 = -0.15$ (estimated from 1000 days, well outside the $\pm 0.062$ band). Yesterday's return was $+0.03$. The forecast for today is

$$\hat{x}_t = 0.0004 + (-0.15)(0.03 - 0.0004) = 0.0004 - 0.00444 = -0.00404$$

about −0.40%. The model expects a partial reversal of yesterday's jump.

*Why this matters on a desk:* the forecast explains only $0.15^2 = 0.0225$, about 2.25%, of daily variance. Whether that's tradeable depends entirely on costs: if the round-trip bid–ask spread on this stock is around 0.5%, the expected edge of 0.4% is wiped out. And negative $\rho_1$ in small caps is often caused by bid–ask bounce itself, which you cannot profit from by crossing the spread.

**Example 3: Returns uncorrelated, squared returns not.**
Suppose that for a major equity index the sample ACF of daily returns at lags 1–10 is all within $\pm 0.04$ on 2500 days (band $\pm 1.96/\sqrt{2500} = \pm 0.039$, so borderline at most). The ACF of *squared* returns is $0.25, 0.30, 0.22, 0.20, \dots$, staying well above the band for dozens of lags.

*Why this matters on a desk:* direction is essentially unpredictable, but the *magnitude* of tomorrow's move is quite predictable from recent magnitudes. That's why risk desks update volatility estimates daily (Lesson 5) and why options traders care so much about recent realised volatility.

## Problems

**Problem 1.** Compute $\hat{\rho}_1$ and $\hat{\rho}_2$ by hand for the series $5, 3, 6, 2, 4$. Does this look like momentum or mean reversion?

**Problem 2.** From 400 daily returns you estimate $\hat{\rho}_1 = 0.08$. Is this significantly different from zero at the 5% level using the white-noise band? What if the same value came from 1600 days?

**Problem 3.** A stationary return series has mean $0$ and $\rho_1 = -0.1$. Yesterday's return was $+0.02$. What is the best linear forecast for today, and what fraction of today's variance does this forecast explain?

**Problem 4.** You check the ACF of a strategy's daily returns at lags 1 through 40 and find two bars outside the 95% band (at lags 13 and 31). Your colleague says "there's significant autocorrelation at lags 13 and 31, let's build a signal." Respond.

**Problem 5.** Explain why the sample ACF of a stock's *price level* is close to 1 at lag 1 and still large at lag 50, while the ACF of its daily *returns* is near zero at every lag.

**Problem 6.** A hedge fund reports monthly returns with lag-1 autocorrelation of $0.4$, far higher than any liquid market index. Give one economic explanation other than genuine momentum, and explain why it would make the fund's reported volatility misleadingly low.

## Solutions

**Solution 1.** Mean $= 20/5 = 4$. Deviations: $1, -1, 2, -2, 0$. Denominator: $1 + 1 + 4 + 4 + 0 = 10$. Lag 1 products: $(-1)(1) + (2)(-1) + (-2)(2) + (0)(-2) = -1 - 2 - 4 + 0 = -7$, so $\hat{\rho}_1 = -0.7$. Lag 2 products: $(2)(1) + (-2)(-1) + (0)(2) = 2 + 2 + 0 = 4$, so $\hat{\rho}_2 = 0.4$. Strongly negative lag 1 means each value tends to fall on the opposite side of the mean from the previous one — mean reversion (a zig-zag pattern). With only 5 points, of course, none of this is statistically meaningful.

**Solution 2.** With $T = 400$ the band is $1.96/\sqrt{400} = 1.96/20 = 0.098$. Since $0.08 < 0.098$, it's not significant at 5%. With $T = 1600$ the band is $1.96/40 = 0.049$, and $0.08$ is outside it, so it would be significant. The same estimate becomes more convincing with more data because the sampling noise shrinks like $1/\sqrt{T}$.

**Solution 3.** $\hat{x}_t = 0 + (-0.1)(0.02 - 0) = -0.002$, a forecast of −0.2%. The fraction of variance explained is $\rho_1^2 = 0.01$, just 1% — a very weak signal.

**Solution 4.** With 40 lags tested at the 5% level, you'd expect about $40 \times 0.05 = 2$ bars outside the band from pure noise. Two exceedances is exactly what randomness predicts. Lags 13 and 31 also have no obvious economic story (unlike, say, lag 5 for a weekly effect or lag 21 for a monthly one). The right move is a joint test across all lags (Ljung–Box, Lesson 4) and an out-of-sample check before believing either spike.

**Solution 5.** The price level is roughly a random walk: today's price equals yesterday's plus a small change, so the two are almost identical, giving $\hat{\rho}_1$ near 1. Even 50 days apart, prices share most of their history (all shocks before the earlier date), so they remain highly correlated — the ACF decays very slowly, the classic signature of a non-stationary series. Returns are the *changes*, which in an efficient market are close to unpredictable, so their ACF is near zero at every lag.

**Solution 6.** The most common explanation is **stale or smoothed pricing**: the fund holds illiquid assets (private credit, real estate, thinly traded bonds) that are marked using appraisals or last-trade prices that update slowly. A true market move gets spread over several months of reported returns, which creates positive autocorrelation. Smoothing makes each month's reported return less extreme, so the measured monthly volatility is too low — and the Sharpe ratio looks too high. Correctly scaling risk to longer horizons with positive autocorrelation requires more than the $\sqrt{t}$ rule: the true multi-month volatility is larger than monthly volatility times $\sqrt{t}$.
