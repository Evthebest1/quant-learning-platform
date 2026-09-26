---
title: "Deep Learning in Practice: Baselines, Ensembles and Failure Modes"
order: 6
est_minutes: 35
---

## Theory

Lessons 1 to 5 built the machinery: networks, training, recurrence, convolutions, attention. This lesson is about judgement. When does a deep model actually earn its place on a desk, how do you make its forecasts more stable, and what are the classic ways a deep-learning result fools the person who produced it? Most published "LSTM predicts the stock market" results fail on one of the checks below.

### Step 1: The only question that matters — better than what?

A model's error on its own means nothing. A test MSE of 0.98 could be excellent or useless, depending on what a trivial rule scores on the same data. So every deep-learning result is judged against a **baseline**: the simplest honest alternative, evaluated on exactly the same test period.

The standard ladder, from dumbest to smartest:

1. **Predict zero** (or the historical mean) for returns. For daily returns this is very hard to beat, as Lesson 2's Example 2 showed.
2. **Persistence** for levels: tomorrow's value equals today's. For prices this is the random-walk forecast.
3. **A linear model** on the same features, ideally regularised (see Machine Learning for Trading, Regularized Linear Models for Returns).
4. **Gradient-boosted trees** on the same features. On tabular data (rows of hand-made features) trees are usually the strongest non-deep competitor and often win outright.

A convenient way to report the comparison is the **skill score** $S$, where "base" means the baseline:

$$S = 1 - \frac{\text{MSE}_{\text{model}}}{\text{MSE}_{\text{base}}}$$

A skill score of 0 means no better than the baseline, negative means worse. For daily returns against the predict-zero baseline, a genuine skill of 0.5% (0.005) is already a strong result. If someone reports 30%, look for a bug before celebrating.

### Step 2: The persistence trap — forecasting prices instead of returns

This is the single most common way deep-learning forecasts fool their authors. Someone trains an LSTM to predict tomorrow's *price* from the last 60 prices, then plots forecast against actual. The two lines lie almost on top of each other. The $R^2$ is 0.99. It looks like a breakthrough.

Here is what happened. Prices are close to a random walk, so the best forecast of tomorrow's price is roughly today's price. A network trained with MSE on price levels quickly discovers this and learns "output the last input". Zoom in on the chart and the forecast line is the actual line **shifted one day to the right**: it always arrives one day late.

Why the $R^2$ is so high: $R^2$ compares errors with the variance of the target. The daily error of "tomorrow = today" is about one day's move, say 1 for a stock at 100 with 1% daily volatility. But the price *level* wanders over years, say with a standard deviation of 10. So $R^2 \approx 1 - 1^2/10^2 = 0.99$, and the model has predicted nothing at all.

The cure is simple:

- Forecast **returns** (or price changes), not levels.
- Always report the persistence forecast's score next to the model's.
- Measure what a trader would use: correlation of the forecast with the *realised return*, and P&L after costs.

![Forecast vs actual price: RÂ² of 0.993 overall, but zooming in shows the forecast is just yesterday's price shifted one day](/diagrams/stage-5/deep-learning-and-sequence-models/06-persistence-trap.svg)

### Step 3: Where deep learning really does beat simpler models

Deep models win when three things line up: **lots of data**, **real non-linear structure**, and a **raw input that is hard to summarise by hand**. In finance that is true in a few places:

- **Order-book and tick data** (Lesson 8). Millions of labelled events per day, and a raw input (dozens of price levels and sizes) where the useful combinations are not obvious.
- **Text** (Lesson 7). Language is the textbook case of raw input you can't hand-engineer well, and pretrained language models bring knowledge learned from billions of words.
- **Large cross-sections.** A widely cited 2020 study by Gu, Kelly and Xiu, predicting monthly returns of thousands of US stocks, found that tree models and neural networks beat linear models, with the best networks being fairly *shallow* (a few hidden layers). Pooling thousands of stocks gives the data volume a single stock never can.
- **Pricing surrogates** (Lesson 1). Training data can be generated without limit from a slow pricer, so there is no noise problem at all.

Where deep learning usually loses: one asset, daily or lower frequency, a few thousand rows, a dozen features. There, regularised linear models or trees tend to match or beat it, and are faster, cheaper and easier to debug.

### Step 4: Ensembling — averaging away the model's own noise

A neural network trained on noisy data is itself noisy: change the random seed (which sets the initial weights and the order of minibatches) and you get a noticeably different model. **Ensembling** means training several models and averaging their forecasts.

Why it helps: suppose each of $M$ models has forecast error with variance $\sigma^2$, and any two models' errors have correlation $\rho$. The error of the average has variance

$$\operatorname{Var}\!\left(\frac{1}{M}\sum_{m=1}^{M} e_m\right) = \rho\,\sigma^2 + \frac{(1 - \rho)\,\sigma^2}{M}$$

The first term is the part every model gets wrong together; averaging can never remove it. The second term, the model-specific part, shrinks like $1/M$. With $\sigma^2 = 1$, $\rho = 0.3$ and $M = 10$: $0.3 + 0.07 = 0.37$, a 63% cut in error variance for the price of ten training runs.

Two lessons follow. First, diminishing returns: going from 10 to 100 models only removes another $0.063$. Second, **diversity beats count**: lowering $\rho$ helps more than adding copies. That is why desks often average a network with a gradient-boosted model and a linear model; they make different kinds of mistakes. (The same maths drives signal combination in Statistical Arbitrage & Signals, Combining Signals.)

A side benefit: the spread between seeds is a free diagnostic. If ten seeds give ten very different backtests, the "signal" is mostly training noise.

![Error variance of an average of M models falling toward a floor set by their correlation, 0.3 or 0.1](/diagrams/stage-5/deep-learning-and-sequence-models/06-ensemble-variance.svg)

### Step 5: The failure-mode checklist

Before believing any deep-learning trading result, run through these. Each one alone can manufacture a great backtest from pure noise.

1. **Shuffled train/test split.** Standard deep-learning code shuffles samples randomly. With overlapping windows (today's 60-day window shares 59 days with yesterday's) and overlapping labels (5-day forward returns), a random split puts near-copies of every test sample in the training set. Always split by time, with a gap at least as long as the label horizon (see Backtesting & Strategy Evaluation, Walk-Forward Testing and Cross-Validation for Time Series).
2. **Full-sample normalisation.** Scaling inputs with the mean and standard deviation of the whole dataset leaks the future's level and volatility into the past. Fit scalers on the training window only.
3. **The persistence trap** from Step 2.
4. **The seed and hyperparameter lottery.** Try 100 configurations, keep the best test score, and you have run 100 tests (see Backtesting & Strategy Evaluation, Overfitting and Multiple Testing). The best of many noisy scores is biased upwards even when every model is worthless.
5. **Ignoring costs and turnover.** Network forecasts tend to jump around from day to day. A forecast that flips sign often trades often, and costs can eat all of a small edge.
6. **Regime change.** A model trained on 2010–2019 learned the rules of that decade. Retrain on a rolling window and track live performance against the backtest.

### Step 6: A sensible workflow

Put together, a disciplined deep-learning project looks like this: define the target as a return at the horizon you will trade; build the baseline ladder first; split by time with a gap; start with the smallest network that could work; train several seeds and average them; compare against trees and linear models on identical data; count every configuration you tried; and judge the survivor on P&L after costs over a period you never touched while developing. If the network beats the baselines by a margin that survives all of that, it has earned its complexity.

![Shuffled split puts a test day among overlapping training labels; a chronological split with a gap has no overlap](/diagrams/stage-5/deep-learning-and-sequence-models/06-shuffled-vs-chronological-split.svg)

## Examples

### Example 1: The persistence trap in numbers

We simulate a price that is a pure random walk (nothing is predictable) and score the "model" that a price-level LSTM usually collapses to: tomorrow equals today.

```python
import numpy as np

rng = np.random.default_rng(0)
r = 0.01 * rng.standard_normal(1000)          # daily returns: pure noise, 1% vol
price = 100 * np.exp(np.cumsum(r))

actual = price[1:]                             # tomorrow's price
naive = price[:-1]                             # "model": tomorrow = today

def r2(y, yhat):
    return 1 - np.sum((y - yhat) ** 2) / np.sum((y - y.mean()) ** 2)

print(f"R^2 on price levels:  {r2(actual, naive):.4f}")
print(f"corr(forecast, actual) on levels: {np.corrcoef(naive, actual)[0, 1]:.4f}")
ret_actual = actual / price[:-1] - 1           # what actually happened
ret_fcst = naive / price[:-1] - 1              # implied return forecast: always 0
print(f"implied return forecasts: min {ret_fcst.min():.1f}, max {ret_fcst.max():.1f}")
print(f"R^2 on returns:       {r2(ret_actual, ret_fcst):.4f}")
```

Output:

```
R^2 on price levels:  0.9928
corr(forecast, actual) on levels: 0.9964
implied return forecasts: min 0.0, max 0.0
R^2 on returns:       -0.0020
```

On price levels the "model" scores an $R^2$ of 0.993 and a correlation of 0.996, numbers that would headline a naive research report. Converted to what a trader needs, a forecast of tomorrow's return, it says "0%" every single day and has an $R^2$ slightly below zero. The data was pure noise by construction, so there was nothing to find; the impressive level-based metrics measured only that prices are persistent. Any real model trained on levels must be compared against exactly this line.

### Example 2: Ensembling, simulated and by formula

We give each of 10 models an error made of a shared part (correlation $\rho = 0.3$ between models) and a private part, with total variance 1, and check the averaging formula of Step 4.

```python
import numpy as np

rng = np.random.default_rng(3)
n, M, rho = 100_000, 10, 0.3
common = rng.standard_normal(n)                # error shared by all models
errors = np.sqrt(rho) * common[:, None] + np.sqrt(1 - rho) * rng.standard_normal((n, M))

print(f"single model error variance:  {errors[:, 0].var():.3f}")
for m in (2, 5, 10):
    avg = errors[:, :m].mean(axis=1)
    print(f"average of {m:2d}: simulated {avg.var():.3f}  formula {rho + (1 - rho) / m:.3f}")
```

Output:

```
single model error variance:  0.998
average of  2: simulated 0.648  formula 0.650
average of  5: simulated 0.440  formula 0.440
average of 10: simulated 0.369  formula 0.370
```

Simulation and formula agree. Most of the gain arrives early: two models already remove 35% of the error variance, ten remove 63%, and the floor is $\rho = 0.3$ no matter how many you add. To go below the floor you need models whose errors are less correlated, not more copies of the same one.

### Example 3: How a shuffled split invents a signal

Returns are pure noise, so no model can genuinely predict them. The features are the trailing 60-day return and trailing 60-day volatility, which change slowly from day to day; the label is the next 20-day return, so neighbouring labels overlap. The "model" is a 5-nearest-neighbour average, which makes the leak easy to see: it predicts a test day's label by averaging the labels of the training days with the most similar features.

```python
import numpy as np

rng = np.random.default_rng(7)
r = 0.01 * rng.standard_normal(3000)                # pure noise: nothing to predict
c = np.concatenate([[0.0], np.cumsum(r)])

t = np.arange(60, len(r) - 20)                      # decision days
mom = c[t] - c[t - 60]                              # trailing 60-day return
vol = np.array([r[i - 60:i].std() for i in t])      # trailing 60-day volatility
X = np.c_[mom / mom.std(), vol / vol.std()]
y = c[t + 20] - c[t]                                # label: next 20-day return

def knn_predict(Xtr, ytr, Xte, k=5):
    d = ((Xte[:, None, :] - Xtr[None, :, :]) ** 2).sum(axis=2)
    idx = np.argsort(d, axis=1)[:, :k]
    return ytr[idx].mean(axis=1)

n = len(t); cut = int(0.8 * n)
perm = rng.permutation(n)                           # shuffled split
tr, te = perm[:cut], perm[cut:]
p = knn_predict(X[tr], y[tr], X[te])
print(f"shuffled split:      corr(pred, actual) = {np.corrcoef(p, y[te])[0, 1]:.3f}")

tr, te = np.arange(cut), np.arange(cut + 20, n)     # chronological, 20-day gap
p = knn_predict(X[tr], y[tr], X[te])
print(f"chronological split: corr(pred, actual) = {np.corrcoef(p, y[te])[0, 1]:.3f}")
```

Output:

```
shuffled split:      corr(pred, actual) = 0.353
chronological split: corr(pred, actual) = 0.076
```

With the shuffled split, a correlation of 0.35 between forecast and outcome, on data that contains no signal at all. The mechanism: the training days whose features look most like test day $t$ are mostly days $t-1$, $t+1$, $t-2$, $t+2$, and so on, and their 20-day labels share up to 19 of their 20 days with the test label. The model is not predicting the future; it is looking it up. With a chronological split and a 20-day gap, the correlation drops to 0.076. That is not zero, but the test period's roughly 560 overlapping labels contain only about 28 non-overlapping 20-day periods, so its standard error is around $1/\sqrt{28} \approx 0.19$: indistinguishable from nothing. A neural network with the same shuffled split leaks in exactly the same way, just less visibly.

## Problems

**Problem 1.** On a test period of daily returns (in units where the predict-zero baseline has MSE 1.0000), a network scores MSE 0.9985. Compute its skill score. Is this a worthless result? Roughly what correlation with next-day returns does it correspond to, and about how many independent days are needed for that correlation to be 2 standard errors from zero?

**Problem 2.** Using the ensemble formula with $\sigma^2 = 1$: (a) compute the error variance of an average of 5 models with $\rho = 0.5$, and the limit as $M \to \infty$; (b) repeat for $\rho = 0.1$ with 5 and with 20 models. Which is better: 20 near-identical networks, or 5 genuinely different model types?

**Problem 3.** A stock trades around 50 with 2% daily volatility. Over the test period its price level has a standard deviation of 10. A colleague's LSTM forecasts tomorrow's closing price with an RMSE of 1.0 and reports $R^2 = 0.99$. What $R^2$ would the forecast "tomorrow = today" roughly score? What should you ask for instead?

**Problem 4.** You build samples from 60-day windows with stride 1 and 5-day forward-return labels, then split 80/20 at random. For a given test day $t$, how many of the eight days $t \pm 1, \dots, t \pm 4$ do you expect to find in the training set? What is the probability that none of them is in it? Describe the correct split.

**Problem 5.** You try 5 architectures with 20 seeds each and keep the one with the best test-period Sharpe ratio. Assume every one of the 100 models is worthless (true Sharpe 0), and each measured Sharpe is approximately normal with standard error 0.5. The expected maximum of 100 independent standard normals is about 2.5. What Sharpe do you expect to report? What should you do instead?

**Problem 6.** For each project, say whether you would start with a deep network or something simpler, and why: (a) predicting the S&P 500's next-day return from 15 daily macro and technical features, 3,000 days of history; (b) predicting next-month returns for 3,000 stocks from 100 characteristics over 20 years of monthly data; (c) predicting the next mid-price move of a liquid futures contract from the raw order book, with millions of events per day.

## Solutions

**Solution 1.** Skill $= 1 - 0.9985/1.0000 = 0.0015$, or 0.15%. That is not automatically worthless: for daily returns, a forecast explaining 0.15% of the variance can be economically meaningful across many stocks. It corresponds to a correlation of roughly $\sqrt{0.0015} \approx 0.039$ (for a well-scaled forecast, $R^2 \approx \rho^2$). A correlation has standard error about $1/\sqrt{n}$, so 2 standard errors needs $1/\sqrt{n} \le 0.039/2$, i.e. $n \ge (2/0.039)^2 \approx 2{,}700$ independent days, more than ten years (compare Machine Learning for Trading, Why Machine Learning in Finance Is Hard). A single test period of a year or two cannot distinguish this from luck; it needs a long walk-forward test, ideally across many assets.

**Solution 2.** (a) $0.5 + 0.5/5 = 0.6$; as $M \to \infty$ the variance falls to $\rho = 0.5$. (b) $0.1 + 0.9/5 = 0.28$ with 5 models, $0.1 + 0.9/20 = 0.145$ with 20. Near-identical networks have high $\rho$ (say 0.5), so even infinitely many cannot go below 0.5. Five genuinely different models with $\rho = 0.1$ already reach 0.28, far better. Diversity beats count.

**Solution 3.** Tomorrow = today has a daily error of about one day's move: $2\% \times 50 = 1$, so an RMSE of about 1.0, the same as the LSTM. Its $R^2 \approx 1 - 1^2/10^2 = 0.99$. The LSTM's number is exactly what a model with no information scores, and it has very likely learned to copy the last price. Ask for: the persistence baseline's score on the same period, the forecast converted to a return and its correlation with realised returns (or skill against predict-zero), and a P&L after costs.

**Solution 4.** Each neighbouring day lands in the training set with probability 0.8, so the expected number is $8 \times 0.8 = 6.4$. The probability that none does is $0.2^8 \approx 0.0000026$: essentially every test sample has near-duplicate windows and heavily overlapping labels in training. Correct split: by time. Train on an early block, test on a later block, and leave a gap of at least 5 days (the label horizon) between the last training label and the first test sample, so no training label covers days in the test period. For repeated evaluation, use walk-forward with the same gap.

**Solution 5.** The best of 100 is about $2.5$ standard errors above the true value: $0 + 2.5 \times 0.5 = 1.25$. You would report a Sharpe of about 1.25 from a set of models that have no edge at all. Instead: pick the configuration on a validation period, then evaluate that single choice once on an untouched test period; report how many configurations were tried and deflate the Sharpe for it (see Backtesting & Strategy Evaluation, Overfitting and Multiple Testing); and prefer averaging the seeds (Step 4) over picking the luckiest one.

**Solution 6.** (a) Start simple: a regularised linear model or small gradient-boosted trees. 3,000 noisy rows and 15 features is the regime where deep networks overfit and trees or ridge match them. (b) Trees and a shallow network are both reasonable, and an ensemble of the two is a strong choice. Pooling 3,000 stocks over 240 months gives hundreds of thousands of rows and genuine non-linear interactions between characteristics, which is where studies like Gu, Kelly and Xiu found nets and trees beating linear models. Still build the linear baseline first. (c) A deep network is a natural candidate. There are millions of samples, the signal at very short horizons is comparatively strong, and the raw book is hard to summarise by hand (Lesson 8). Even here, benchmark against a logistic regression on hand-made features such as order-book imbalance.
