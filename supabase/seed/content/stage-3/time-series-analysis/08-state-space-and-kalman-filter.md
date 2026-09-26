---
title: "State-Space Models and the Kalman Filter"
order: 8
est_minutes: 35
---

## Theory

Many of the quantities traders care about most can't be observed directly. A stock's "fair value" is hidden behind noisy trade prices bouncing between bid and ask. A hedge ratio drifts slowly over time, but you only ever see the two noisy return series it links. Volatility itself is never printed on a screen. This lesson gives you a general framework for *estimating a hidden quantity that changes over time from noisy observations of it* — the state-space model — and the algorithm that does the estimating, the **Kalman filter**. It originated in aerospace navigation and is now a standard tool on quant desks.

### Step 1: Two layers — what's real and what you see

A **state-space model** splits the world into two layers:

- The **state** $x_t$: the hidden quantity you care about (fair value, a hedge ratio, a trend). You never observe it.
- The **observation** $y_t$: what you actually measure, which is the state plus noise.

Each layer gets one equation. The simplest useful version is the **local level model**:

$$\text{State: } x_t = x_{t-1} + w_t, \qquad w_t \sim N(0, Q)$$

$$\text{Observation: } y_t = x_t + v_t, \qquad v_t \sim N(0, R)$$

In words: the true value follows a random walk (it drifts, with step variance $Q$), and each observation is the true value blurred by measurement noise with variance $R$. For a stock: $x_t$ is the efficient price, $y_t$ is the last trade price, and $v_t$ is bid–ask bounce and microstructure noise.

The two noise sizes, $Q$ and $R$, capture the key tension. Large $Q$: the truth moves a lot, so recent observations matter most. Large $R$: observations are unreliable, so you should average many of them.

### Step 2: The core idea — blending two noisy estimates

Before any formulas, here's the one idea the whole filter rests on. You have two estimates of the same thing, each with some uncertainty. How should you combine them?

Suppose your current belief about a fair value is $10$, with variance $6$. A new observation says $13$, with noise variance $4$. The observation is *more* reliable (smaller variance), so it should get more weight. The optimal weights are proportional to each estimate's *precision* (one over its variance), which works out to

$$\text{weight on observation} = \frac{6}{6 + 4} = 0.6, \qquad \text{weight on belief} = 0.4$$

Combined estimate: $0.4 \times 10 + 0.6 \times 13 = 11.8$. Equivalently, start from your belief and move toward the observation by 60% of the gap: $10 + 0.6 \times (13 - 10) = 11.8$. And the combined estimate is more certain than either input: its variance is $(1 - 0.6) \times 6 = 2.4$, smaller than both 6 and 4. That weight, $0.6$, is the **Kalman gain**.

### Step 3: The filter — predict, then update

The Kalman filter just repeats that blending every period, with one extra step to account for the state moving between observations. Notation: $\hat{x}_{t-1}$ is your estimate after seeing data up to $t-1$, and $P_{t-1}$ is its variance (your uncertainty).

**Predict.** Before seeing $y_t$, project forward. In the local level model the best guess doesn't change, but uncertainty grows because the state may have moved:

$$\hat{x}_t^{-} = \hat{x}_{t-1}, \qquad P_t^{-} = P_{t-1} + Q$$

**Update.** When $y_t$ arrives, compute the gain, correct the estimate, and shrink the uncertainty:

$$K_t = \frac{P_t^{-}}{P_t^{-} + R}$$

$$\hat{x}_t = \hat{x}_t^{-} + K_t\,(y_t - \hat{x}_t^{-})$$

$$P_t = (1 - K_t)\,P_t^{-}$$

The term $y_t - \hat{x}_t^{-}$ is the **innovation** — the surprise, how far the observation landed from what you expected. The gain $K_t$ (between 0 and 1) says what fraction of the surprise to believe.

![A scatter of noisy observations around a dashed true hidden random walk, with a smooth Kalman filter estimate line tracking the truth much more closely than any individual observation](/diagrams/stage-3/time-series-analysis/08-kalman-filter-tracking.svg)

### Step 4: Two steps by hand

Take $Q = 1$, $R = 4$, and suppose after the previous step $\hat{x} = 10$ with $P = 5$.

**Period 1**, observation $y = 13$. Predict: $P^{-} = 5 + 1 = 6$. Gain: $K = 6/(6 + 4) = 0.6$. Update: $\hat{x} = 10 + 0.6 \times 3 = 11.8$, and $P = 0.4 \times 6 = 2.4$. (This is exactly Step 2.)

**Period 2**, observation $y = 11$. Predict: $P^{-} = 2.4 + 1 = 3.4$. Gain: $K = 3.4/7.4 = 0.4595$. Update: $\hat{x} = 11.8 + 0.4595 \times (11 - 11.8) = 11.432$, and $P = (1 - 0.4595) \times 3.4 = 1.838$.

Notice the gain fell from 0.6 to 0.46: as you accumulate information, you become more confident in your estimate and react less to each new observation.

![A line chart of the Kalman gain over 500 days: it starts near 0.8, falls sharply over the first handful of days, then flattens out at a dashed steady-state level around 0.18](/diagrams/stage-3/time-series-analysis/08-kalman-gain-settling.svg)

### Step 5: The steady state — and a familiar friend

In the local level model the gain doesn't depend on the observed values, only on $Q$ and $R$, and it quickly settles to a constant. Setting the predicted variance equal from one period to the next gives the quadratic $P^2 - QP - QR = 0$, whose positive root is

$$P^{-}_{\infty} = \frac{Q + \sqrt{Q^2 + 4QR}}{2}, \qquad K_\infty = \frac{P^{-}_{\infty}}{P^{-}_{\infty} + R}$$

With $Q = 1$, $R = 4$: $P^{-}_{\infty} = (1 + \sqrt{17})/2 = 2.562$ and $K_\infty = 0.390$.

Now look at the update with a constant gain: $\hat{x}_t = (1 - K)\hat{x}_{t-1} + K\,y_t$. That's an **exponentially weighted moving average**, the same structure as EWMA volatility in Lesson 5. So the Kalman filter explains *why* EWMA smoothing works and tells you *what weight to use*: the gain is set by the signal-to-noise ratio $Q/R$. Noisy observations (large $R$) mean a small gain and heavy smoothing; a fast-moving truth (large $Q$) means a large gain and fast reaction.

### Step 6: The general form

The local level model is the simplest case. In general the state can be a vector and the equations can include matrices:

$$x_t = F x_{t-1} + w_t, \qquad y_t = H_t x_t + v_t$$

$F$ describes how the state evolves (for example, a mean-reverting AR(1) state uses $F = \phi$), and $H_t$ maps the state to what you observe. The predict–update logic is identical; scalars become matrices. In fact, every ARMA model from Lesson 3 can be written in state-space form, which is how software computes their likelihood.

### Step 7: The killer application — a time-varying hedge ratio

In Lesson 6, a fixed hedge ratio $\beta$ was a weak point: relationships drift. State-space handles this naturally. Let the hedge ratio itself be the hidden state:

$$\beta_t = \beta_{t-1} + w_t, \qquad y_t = \beta_t\, x_t + v_t$$

Here $y_t$ and $x_t$ are the two assets' returns (or prices), and $H_t = x_t$ changes every day. The filter becomes

$$K_t = \frac{P_t^{-}\,x_t}{x_t^2 P_t^{-} + R}, \qquad \hat{\beta}_t = \hat{\beta}_{t-1} + K_t\,(y_t - \hat{\beta}_{t-1} x_t), \qquad P_t = (1 - K_t x_t)\,P_t^{-}$$

Each day, the filter asks "how far was today's return from what the current beta predicted?" and nudges beta by a fraction of that surprise. Big market moves ($x_t$ large) are informative about beta and move the estimate more; quiet days barely change it. No window length to choose, no data point that suddenly drops out of a rolling window — and you get the uncertainty $P_t$ for free.

### Step 8: Pitfalls

- **Choosing $Q$ and $R$.** Everything depends on them. They're usually estimated by maximum likelihood using the innovations, or tuned out of sample (Lesson 7). Set $Q$ too high and the estimate chases noise; too low and it lags reality.
- **Filter versus smoother.** The **filter** estimates $x_t$ using data up to $t$. The **Kalman smoother** re-estimates every $x_t$ using the *whole* sample, including the future. Smoothed estimates look beautiful and are pure look-ahead bias in a backtest.
- **Model assumptions.** The standard filter assumes linear equations and normal noise. Fat-tailed jumps produce huge innovations that drag the estimate too far; robust or nonlinear variants exist for this.
- **Diagnostics.** If the model is right, the standardised innovations should be white noise — so the Ljung–Box test from Lesson 4 applies directly.

## Examples

**Example 1: Recovering a hidden fair value.**
A hidden fair value follows a random walk with $Q = 0.01$. We observe it with noise of variance $R = 0.25$ (standard deviation 0.5, five times the daily true move). We compare the raw observations, a 10-day moving average and the Kalman filter at tracking the truth.

```python
import numpy as np

rng = np.random.default_rng(21)
T, Q, R = 500, 0.01, 0.25                  # state noise variance Q, measurement noise variance R
true = 100 + np.cumsum(rng.normal(0, np.sqrt(Q), T))   # hidden "fair value": a random walk
obs = true + rng.normal(0, np.sqrt(R), T)               # noisy observed prices

x_hat, P = obs[0], 1.0                     # initial guess and its uncertainty
est, gains = np.zeros(T), np.zeros(T)
for t in range(T):
    P_pred = P + Q                          # predict: state may have moved, uncertainty grows
    K = P_pred / (P_pred + R)               # Kalman gain: how much to trust the new observation
    x_hat = x_hat + K * (obs[t] - x_hat)    # update: move toward the observation by fraction K
    P = (1 - K) * P_pred                    # uncertainty shrinks after seeing data
    est[t], gains[t] = x_hat, K

ma10 = np.convolve(obs, np.ones(10) / 10, mode="valid")  # 10-day moving average, for comparison
rmse = lambda a, b: np.sqrt(np.mean((a - b) ** 2))
print("RMSE raw observations:", round(rmse(obs[9:], true[9:]), 3))
print("RMSE 10-day average:  ", round(rmse(ma10, true[9:]), 3))
print("RMSE Kalman filter:   ", round(rmse(est[9:], true[9:]), 3))
print("gain at t=0, 1, 2, 499:", np.round(gains[[0, 1, 2, 499]], 4))
```

Output:

```
RMSE raw observations: 0.504
RMSE 10-day average:   0.236
RMSE Kalman filter:    0.216
gain at t=0, 1, 2, 499: [0.8016 0.457  0.332  0.181 ]
```

The filter cuts the tracking error of the raw observations by more than half and beats an arbitrary 10-day average. The gain starts high (the initial guess was uncertain), then settles at $0.181$ — exactly the steady-state formula: with $Q = 0.01$, $R = 0.25$, $P^{-}_{\infty} = (0.01 + \sqrt{0.0001 + 0.01})/2 = 0.0552$ and $K_\infty = 0.0552/0.3052 = 0.181$.

*Why this matters on a desk:* market makers and execution algorithms estimate a "micro-price" or fair value from noisy quotes and trades in exactly this way; trading off the filtered value rather than the last print avoids reacting to pure bounce.

**Example 2: A drifting beta, and why $Q$ is the key choice.**
A stock's true beta to the market drifts from 0.8 to 1.4 over 1000 days. We estimate it with a rolling 250-day regression and with the Kalman filter at three settings of $Q$, measuring tracking error over days 250–1000.

```python
import numpy as np

rng = np.random.default_rng(4)
T = 1000
beta_true = np.linspace(0.8, 1.4, T)          # the stock's true beta drifts upward
x = rng.normal(0, 0.01, T)                    # market returns
y = beta_true * x + rng.normal(0, 0.01, T)    # stock returns

def kalman_beta(Q, R=1e-4):
    b, P = 1.0, 1.0                            # vague starting guess for beta
    out = np.zeros(T)
    for t in range(T):
        P_pred = P + Q
        K = P_pred * x[t] / (x[t]**2 * P_pred + R)   # gain now depends on x_t
        b = b + K * (y[t] - b * x[t])                # correct beta using today's surprise
        P = (1 - K * x[t]) * P_pred
        out[t] = b
    return out

roll = np.array([np.sum(x[t-249:t+1] * y[t-249:t+1]) / np.sum(x[t-249:t+1]**2)
                 for t in range(249, T)])     # rolling 250-day OLS beta (through origin)

err = lambda est: np.sqrt(np.mean((est - beta_true[249:]) ** 2))
print("tracking RMSE, days 250-1000")
print("  rolling 250-day OLS:", round(err(roll), 3))
for Q in (1e-5, 1e-4, 1e-3):
    print(f"  Kalman, Q={Q:g}:".ljust(24), round(err(kalman_beta(Q)[249:]), 3))
```

Output:

```
tracking RMSE, days 250-1000
  rolling 250-day OLS: 0.066
  Kalman, Q=1e-05:       0.132
  Kalman, Q=0.0001:      0.065
  Kalman, Q=0.001:       0.111
```

With a well-chosen $Q$, the filter matches the rolling regression. With $Q$ ten times too small, it adapts too slowly and lags the drift (error doubles); ten times too large, it chases noise. The filter is not magic — $Q$ plays the role the window length plays for the rolling regression.

*Why this matters on a desk:* the Kalman version's practical advantages are a smooth, principled weighting (no cliff where a day drops out of the window), a running uncertainty $P_t$ that can size positions, and a one-line update each day. But its $Q$ must be chosen honestly — ideally by maximum likelihood or out-of-sample testing, never by picking whatever looked best on the full backtest.

**Example 3: A dynamic hedge ratio update by hand.**
A pairs desk tracks $\beta_t$ between two stocks' daily returns with $R = 0.0001$ and $Q = 0.0001$. Yesterday $\hat{\beta} = 1.0$ with $P = 0.04$. Today stock X returned $x_t = 0.02$ and stock Y returned $y_t = 0.03$.

Predict: $P^{-} = 0.04 + 0.0001 = 0.0401$. Gain: $K = \dfrac{0.0401 \times 0.02}{0.0004 \times 0.0401 + 0.0001} = \dfrac{0.000802}{0.00011604} = 6.911$. Innovation: $0.03 - 1.0 \times 0.02 = 0.01$. Update: $\hat{\beta} = 1.0 + 6.911 \times 0.01 = 1.069$. New variance: $P = (1 - 6.911 \times 0.02) \times 0.0401 = 0.0346$.

(The gain is larger than 1 here because it multiplies a *return* surprise to produce a *beta* change; the fraction-of-surprise interpretation applies to $K_t x_t = 0.138$.)

*Why this matters on a desk:* Y outperformed what the old beta predicted on a big market day, so the filter raises the hedge ratio by about 0.07. The desk would sell a little more X per unit of Y to stay hedged.

## Problems

**Problem 1.** In a local level model with $Q = 0.5$ and $R = 2.5$, your previous estimate is $\hat{x} = 50$ with $P = 2$. The new observation is $y = 53$. Compute $P^{-}$, the gain $K$, the updated estimate and the updated variance.

**Problem 2.** What happens to the Kalman gain as $R \to \infty$? As $R \to 0$? Interpret each case in words, using the example of estimating a stock's fair value from trade prices.

**Problem 3.** For the local level model with $Q = R = 1$, compute the steady-state predicted variance and gain. Written as an EWMA $\hat{x}_t = (1 - K)\hat{x}_{t-1} + K y_t$, what weight does the filter put on the newest observation?

**Problem 4.** Continuing Example 3, suppose tomorrow X returns $0.00$ (a flat market day) and Y returns $0.01$. Without computing, what happens to $\hat{\beta}$ and why? Then state the formula result for $K$.

**Problem 5.** A researcher backtests a pairs strategy using hedge ratios from the Kalman *smoother* and reports an excellent Sharpe ratio. What's the problem?

**Problem 6.** After fitting a Kalman filter to a spread, you compute the standardised innovations and find their lag-1 autocorrelation is $0.35$ over 1000 days. What does this tell you, and what could you change?

## Solutions

**Solution 1.** Predict: $P^{-} = 2 + 0.5 = 2.5$. Gain: $K = 2.5/(2.5 + 2.5) = 0.5$. Update: $\hat{x} = 50 + 0.5 \times (53 - 50) = 51.5$. Variance: $P = (1 - 0.5) \times 2.5 = 1.25$. The prediction and the observation are equally uncertain, so the filter lands exactly halfway between them.

**Solution 2.** As $R \to \infty$, $K = P^{-}/(P^{-} + R) \to 0$: observations are so noisy they carry no information, and the estimate ignores them — like refusing to update your fair value on trades you believe are pure noise. As $R \to 0$, $K \to 1$: observations are perfect, so the estimate simply equals the latest observation — like treating every trade print as the true value. Real markets sit in between, and the gain sets the balance.

**Solution 3.** $P^{-}_{\infty} = (1 + \sqrt{1 + 4})/2 = (1 + 2.236)/2 = 1.618$. Gain: $K_\infty = 1.618/2.618 = 0.618$. As an EWMA, the filter puts weight $0.618$ on the newest observation and $0.382$ on the previous estimate. Equal state and measurement noise means the filter reacts strongly to new data.

**Solution 4.** With $x_t = 0$, the observation equation is $y_t = \beta_t \times 0 + v_t$ — the observation contains no information about beta at all. So $\hat{\beta}$ stays at $1.069$. The formula agrees: $K = P^{-} \times 0/(0 + R) = 0$. (The 1% move in Y is attributed entirely to noise $v_t$.) Meanwhile $P$ *increases* by $Q$, since beta may have drifted and nothing was learned.

**Solution 5.** The smoother estimates each day's hedge ratio using data from the entire sample, including days after the trade. That's look-ahead bias (Lesson 7): the backtest uses hedge ratios nobody could have known at the time, and they fit the realised path unrealistically well. The backtest must use *filtered* estimates, which only use data up to each date, and the reported Sharpe ratio will likely fall.

**Solution 6.** Under a correct model, standardised innovations are white noise; with 1000 observations the 95% band is $\pm 1.96/\sqrt{1000} = \pm 0.062$, so $0.35$ is far outside it. The filter is systematically under-reacting: positive surprises tend to be followed by more positive surprises, meaning the estimate lags the truth. Likely fixes: increase $Q$ relative to $R$ (let the state move faster), re-estimate $Q$ and $R$ by maximum likelihood, or enrich the state — for example, add a trend or mean-reversion term through $F$ — so the model can capture the structure it's missing. Then re-check the innovations with Ljung–Box.
