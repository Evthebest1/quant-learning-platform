---
title: "Forecasting and Out-of-Sample Evaluation"
order: 7
est_minutes: 32
---

## Theory

Every model in this module can produce a forecast. The hard question is whether that forecast is any good — not on the data you used to build it, but on data it has never seen. This lesson is about answering that question honestly. It is arguably the most important lesson in the module, because the most common way quant strategies fail is not a wrong formula; it's a model that looked brilliant in testing and was never tested properly.

### Step 1: In-sample fit lies, systematically

**In-sample** means evaluating a model on the same data used to estimate it. **Out-of-sample** means evaluating it on data that played no role in building it.

In-sample fit is always too optimistic. Lesson 4 showed why: estimation chooses coefficients to fit this sample as closely as possible, including its random noise. The noise won't repeat, so the part of the fit that came from noise vanishes on new data. The more parameters, and the more models you tried, the bigger the gap.

![A bar chart comparing in-sample and out-of-sample R² for two models: a real weak AR(1) signal, whose out-of-sample R² is smaller but still positive, and an overfit AR(10) fitted to pure noise, whose in-sample R² looks similarly positive but whose out-of-sample R² is negative](/diagrams/stage-3/time-series-analysis/07-in-sample-vs-out-of-sample.svg)

In-sample alone, the real signal and the overfit noise look about equally good — only the out-of-sample bars tell them apart. Concretely, fit an AR(10) to 500 points of pure noise — a series with nothing to predict — and it will still report a positive in-sample $R^2$. (Example 2 does exactly this.)

The only reliable measure of predictive power is performance on data the model hasn't seen.

### Step 2: The basic split — and why you never shuffle

The simplest scheme: split the history into a **training set** (the earlier part) and a **test set** (the later part). Fit on training data, forecast the test period, measure the errors.

In ordinary machine learning, data is often shuffled randomly before splitting. **Never do this with time series.** If a day from 2023 lands in training and a day from 2021 lands in testing, the model has been trained on the future. Because neighbouring days are correlated (autocorrelation, volatility clustering), random splits leak information and inflate results. The test set must come *after* the training set in time.

### Step 3: Walk-forward testing — simulating real life

A single split uses one fixed model for the whole test period. Real trading doesn't work like that: every day (or week, or month) you'd refit with the newest data. **Walk-forward** (also called rolling-origin) testing simulates exactly that:

1. Fit the model using data up to day $t$.
2. Forecast day $t + 1$ (or the next $h$ days).
3. Record the forecast and, once it arrives, the actual value.
4. Move forward, add the new data, refit, repeat.

There are two flavours of the fitting window:

- **Expanding window**: always use all data from the start up to $t$. More data, more stable estimates — but slow to adapt if the world changes.
- **Rolling window**: use only the most recent $W$ observations (say, the last 500 days). Adapts to regime changes — but noisier estimates.

![Two small diagrams of successive training blocks over time: in the expanding-window version each block starts at the same point and grows longer before the next one-step forecast; in the rolling-window version each block has the same fixed width and simply slides forward](/diagrams/stage-3/time-series-analysis/07-walk-forward-windows.svg)

The choice is a genuine trade-off, and you can test both. A practical detail: you don't have to refit every single day; refitting weekly or monthly, while still forecasting daily, is common and much cheaper.

### Step 4: Look-ahead bias — the silent killer

**Look-ahead bias** is any use, in a backtest, of information that wouldn't have been available at the moment the decision was made. It's often subtle:

- **Full-sample parameters.** Estimating a hedge ratio, a mean, or a GARCH model on the whole history and then "trading" that history (Lesson 6, Problem 5).
- **Full-sample normalisation.** Computing a z-score with the mean and standard deviation of the entire dataset. At any earlier date, those numbers were unknown.
- **Timing.** Using today's closing price to generate a signal and also assuming you traded *at* that same close. In reality the signal exists only after the close.
- **Publication lags and revisions.** Economic data such as GDP is released weeks after the period ends and often revised later. A backtest using the final revised number on the period's end date is using information nobody had.
- **Survivorship bias.** Testing only on stocks that exist *today* excludes every company that went bankrupt or was delisted — exactly the ones a strategy would have lost money on.

The discipline that prevents all of these: at every simulated date $t$, the model may only touch data time-stamped at or before $t$, as it would have been known then.

### Step 5: Measuring forecast errors

Let $y_t$ be the actual value and $\hat{y}_t$ the forecast. The **forecast error** is $e_t = y_t - \hat{y}_t$. Standard summary metrics over $n$ out-of-sample forecasts:

$$\text{MSE} = \frac{1}{n}\sum e_t^2, \qquad \text{RMSE} = \sqrt{\text{MSE}}, \qquad \text{MAE} = \frac{1}{n}\sum |e_t|$$

- **MSE / RMSE** (mean squared error, root mean squared error) punish big misses heavily, because errors are squared. RMSE is in the same units as the data.
- **MAE** (mean absolute error) treats every unit of error equally; it's less dominated by a few extreme days.
- **Hit rate** is the fraction of forecasts that get the *sign* right. For a trading signal, direction is often what matters.

A small example with daily returns in percent. Actual: $0.5, -0.2, 0.1, 0.4$. Forecasts: $0.3, 0.1, 0.05, 0.2$. Errors: $0.2, -0.3, 0.05, 0.2$. Then MSE $= (0.04 + 0.09 + 0.0025 + 0.04)/4 = 0.0431$, RMSE $= 0.208$, MAE $= (0.2 + 0.3 + 0.05 + 0.2)/4 = 0.1875$, and the hit rate is $3/4$ (the forecast of day 2 had the wrong sign).

### Step 6: Always compare with a benchmark

An RMSE of $0.208$ means nothing on its own. Is that good? The question is always "better than what?" Standard **benchmarks**:

- For returns: the **historical mean** (or simply zero).
- For prices or rates: the **random walk** — "tomorrow equals today."

The benchmark comparison is packaged into the **out-of-sample $R^2$**:

$$R^2_{OS} = 1 - \frac{\sum (y_t - \hat{y}_t)^2}{\sum (y_t - \bar{y}_t)^2}$$

where $\bar{y}_t$ is the benchmark forecast (e.g. the historical mean computed with data up to $t - 1$ only). Positive means the model beat the benchmark; negative means you'd have done better ignoring the model entirely. In the tiny example above, with a benchmark forecast of $0.1$ every day, the benchmark errors are $0.4, -0.3, 0, 0.3$, with squared sum $0.34$, against the model's $0.1725$. So $R^2_{OS} = 1 - 0.1725/0.34 = 0.49$.

For daily stock returns, realistic out-of-sample $R^2$ values are tiny — often below 1%, and frequently negative. That's not a failure of the method: returns are mostly noise, and even a 0.5% $R^2$, applied consistently across many assets and days, can support a profitable strategy.

### Step 7: Protecting the final test

Every time you look at test-set results and then tweak the model, the test set becomes a bit more like training data. After fifty rounds of "tweak, re-test," your out-of-sample result is really in-sample. Good practice:

- Keep a final **holdout** period you evaluate exactly once, after all design decisions are made.
- Record how many variations you tried; the more you tried, the more skeptical you should be of the best one.
- Prefer simple models that do almost as well as complex ones.

### Step 8: Why this matters on a desk

Portfolio managers see hundreds of backtests. The first questions they ask are about process, not results: Was it walk-forward? When was each input known? What's the benchmark? How many variants were tried? A modest but honest out-of-sample result gets funded; a spectacular in-sample one gets ignored — because the people asking have watched spectacular in-sample results lose money live many times.

## Examples

**Example 1: A walk-forward AR(1) forecast.**
We simulate 2000 days of returns with weak but real predictability (an AR(1) with $\phi = 0.1$), then walk forward from day 500: each day we refit the AR(1) using only past data (expanding window), forecast the next day, and compare with the historical-mean benchmark.

```python
import numpy as np

rng = np.random.default_rng(5)
T = 2000
r = np.zeros(T)
for t in range(1, T):                     # weakly predictable returns: true phi = 0.1
    r[t] = 0.1 * r[t - 1] + rng.normal(0, 1)

start = 500                                # first 500 days: initial training window
fc_model, fc_bench, actual = [], [], []
for t in range(start, T):                  # walk forward one day at a time
    past = r[:t]                           # ONLY data known before day t
    phi_hat, c_hat = np.polyfit(past[:-1], past[1:], 1)
    fc_model.append(c_hat + phi_hat * r[t - 1])
    fc_bench.append(past.mean())           # benchmark: historical mean
    actual.append(r[t])

fc_model, fc_bench, actual = map(np.array, (fc_model, fc_bench, actual))
err_m, err_b = actual - fc_model, actual - fc_bench
print("RMSE model / bench:", round(np.sqrt(np.mean(err_m**2)), 4), round(np.sqrt(np.mean(err_b**2)), 4))
print("MAE  model / bench:", round(np.mean(np.abs(err_m)), 4), round(np.mean(np.abs(err_b)), 4))
print("out-of-sample R^2: ", round(1 - np.sum(err_m**2) / np.sum(err_b**2), 4))
print("hit rate (sign):   ", round(np.mean(np.sign(fc_model) == np.sign(actual)), 3))
```

Output:

```
RMSE model / bench: 0.989 0.9972
MAE  model / bench: 0.7817 0.7872
out-of-sample R^2:  0.0164
hit rate (sign):    0.549
```

The model beats the benchmark, but only just: RMSE improves by less than 1%, the out-of-sample $R^2$ is 1.64%, and the hit rate is 54.9%. Note the line `past = r[:t]` — that's the whole defence against look-ahead bias: at day $t$, the model sees only days $0$ to $t-1$.

*Why this matters on a desk:* this is what a *real* edge looks like. A 55% hit rate, applied over 1500 trades, is highly valuable if costs are low; it would look like nothing on a chart. Expecting large $R^2$ values leads people to throw away genuine signals — or to believe fake ones.

**Example 2: Overfitting pure noise.**
We fit an AR(10) to the first half of 1000 points of pure noise and evaluate it on the second half.

```python
import numpy as np

rng = np.random.default_rng(8)
r = rng.normal(0, 1, 1000)                 # pure noise: nothing to predict
p = 10
X = np.column_stack([np.ones(len(r) - p)] + [r[p - k:len(r) - k] for k in range(1, p + 1)])
y = r[p:]
train, test = slice(0, 495), slice(495, len(y))      # first half / second half

beta, *_ = np.linalg.lstsq(X[train], y[train], rcond=None)
def r2(idx):
    err = y[idx] - X[idx] @ beta
    bench = y[idx] - y[train].mean()       # benchmark: training-sample mean
    return 1 - np.sum(err**2) / np.sum(bench**2)
print("AR(10) R^2 in-sample:    ", round(r2(train), 4))
print("AR(10) R^2 out-of-sample:", round(r2(test), 4))
```

Output:

```
AR(10) R^2 in-sample:     0.0131
AR(10) R^2 out-of-sample: -0.019
```

In-sample, the model "explains" 1.31% of the variance — roughly the size of the real edge in Example 1. Out of sample it's worse than just predicting the mean. The in-sample number came entirely from fitting noise.

*Why this matters on a desk:* in-sample, the fake signal here and the real signal in Example 1 look about equally good. Only the out-of-sample test tells them apart.

**Example 3: Spotting look-ahead bias in a pairs backtest.**
A researcher backtests the z-score pairs rule from Lesson 6 over 2016–2024. They compute the spread's mean and standard deviation once, on all nine years, and report a Sharpe ratio of 2.8. Rebuilding the backtest so that each day's z-score uses only the previous 250 days' mean and standard deviation, the Sharpe ratio falls to 1.1.

*Why this matters on a desk:* the full-sample mean is the level the spread *actually* ended up oscillating around — information unavailable in 2016. The rolling version is what a trader could really have done. The difference between the two numbers is pure look-ahead bias, and it's typical in size.

## Problems

**Problem 1.** Actual daily returns (in percent): $1.0, -0.5, 0.2, -0.3, 0.6$. Forecasts: $0.4, -0.1, 0.3, 0.2, 0.1$. Compute the MSE, RMSE, MAE and hit rate.

**Problem 2.** For the data in Problem 1, compute the out-of-sample $R^2$ against a benchmark that always forecasts $0$. Then interpret: if a model on real data had $R^2_{OS} = -0.02$, what would that mean?

**Problem 3.** For each setup, say whether it contains look-ahead bias and why: (a) a signal uses today's closing price and the backtest assumes execution at tomorrow's open; (b) a strategy uses quarterly earnings, stamped on the last day of the quarter they refer to; (c) the stock universe is "today's S&P 500 members," tested back to 2010; (d) a GARCH model is refitted every month using data up to the previous day.

**Problem 4.** You have 2520 days (10 years) of data. You use the first 756 days (3 years) as the initial training window, then walk forward, refitting every 21 days (monthly) and forecasting daily. How many refits happen during the test period? How many daily forecasts are produced?

**Problem 5.** Explain the trade-off between an expanding window and a rolling 250-day window for re-estimating a GARCH model, and describe a market situation where each would be better.

**Problem 6.** A researcher tests 200 variations of a signal on the test period, picks the best, and reports its out-of-sample $R^2$ of 3%. Why is this number not really out-of-sample, and what should they have done?

## Solutions

**Solution 1.** Errors $e = y - \hat{y}$: $0.6, -0.4, -0.1, -0.5, 0.5$. Squared: $0.36, 0.16, 0.01, 0.25, 0.25$, sum $1.03$. MSE $= 1.03/5 = 0.206$. RMSE $= \sqrt{0.206} = 0.454$. MAE $= (0.6 + 0.4 + 0.1 + 0.5 + 0.5)/5 = 0.42$. Hit rate: the signs match on days 1, 2, 3 and 5 but not day 4 (actual negative, forecast positive), so $4/5 = 0.8$.

**Solution 2.** Benchmark errors are the actual values themselves; squared sum $= 1.00 + 0.25 + 0.04 + 0.09 + 0.36 = 1.74$. $R^2_{OS} = 1 - 1.03/1.74 = 0.408$. (On five points this means nothing statistically — it just shows the mechanics.) An $R^2_{OS}$ of $-0.02$ means the model's squared errors were 2% *larger* than those of the naive benchmark: using the model made forecasts worse than ignoring it.

**Solution 3.** (a) No look-ahead: the signal is known after today's close and acted on at the next available price. (b) Look-ahead: earnings are typically released weeks after the quarter ends, so on the quarter-end date that information wasn't known. Use the actual announcement date. (c) Look-ahead (survivorship bias): today's index members are, by construction, companies that survived and grew; firms removed since 2010 (often after large declines) are excluded. Use point-in-time membership. (d) No look-ahead: each fit uses only data available before the forecast.

**Solution 4.** The test period is $2520 - 756 = 1764$ days, so it produces 1764 daily forecasts. Refitting every 21 days gives $1764/21 = 84$ refits (the first at the start of the test period, then every 21 days).

**Solution 5.** An expanding window uses all history: estimates are more precise, and the long-run variance in particular is pinned down by many calm and turbulent periods — but after a genuine regime change, old data dominates and the model adapts slowly. A rolling 250-day window adapts faster but gives noisier parameters, and one year may contain no crisis at all, making the model underestimate how high volatility can go. The expanding window is better when the underlying process is stable and precision matters (e.g. estimating persistence reliably). The rolling window is better after a structural shift — say, a market whose volatility regime changed permanently after a change in market structure or policy.

**Solution 6.** Choosing the best of 200 variants *using* the test period turns the test period into part of the training process: the winner is partly the variant that best fitted the test period's noise. With 200 tries, a 3% $R^2$ can easily arise by chance. They should have made all selection decisions using only training data (or a separate validation period), then evaluated the single chosen model once on an untouched holdout. They should also report how many variants were tried so readers can discount the result accordingly.
