---
title: "Why Machine Learning in Finance Is Hard"
order: 1
est_minutes: 30
---

## Theory

Machine learning recognizes faces, translates languages and beats world champions at Go. It is natural to expect the same tools to predict stock returns. They mostly don't, at least not out of the box. This lesson explains why, in four concrete reasons. Every later lesson in this module is a response to one of them, so treat this as the map of the problems the rest of the module solves.

First, a few terms. A **feature** is an input you measure before making a decision (yesterday's return, a volatility estimate, an order-book imbalance). A **label** or **target** is the thing you want to predict (next week's return, or whether it will be positive). A **model** is a function from features to a prediction, and **training** means choosing that function using historical examples. **In-sample** means "on the data used for training"; **out-of-sample** means "on data the model has never seen". Only out-of-sample performance makes money.

### Step 1: The signal is tiny compared with the noise

Start with a number. Suppose a feature has a correlation of 0.05 with next-day returns. That sounds useless, but on a desk it would be a very good signal. How much of the variation in returns does it explain? For a single feature, the fraction of variance explained, $R^2$, is the squared correlation:

$$R^2 = \rho^2 = 0.05^2 = 0.0025$$

A quarter of one percent. The other 99.75% of each day's move is noise, as far as this feature is concerned. Compare an image classifier: the pixels of a cat photo almost completely determine that it is a cat, so the achievable accuracy is close to 100%. In finance, even a perfect model of all the information you have would explain only a sliver of returns.

This ratio of explainable variation to unexplainable variation is the **signal-to-noise ratio**. It is low for a structural reason: if a pattern were strong and easy to see, traders would already have traded on it, and their trades would have pushed prices until the pattern mostly disappeared. What survives is faint. (The Fundamental Law of Active Management from Portfolio Theory and Risk shows why a faint signal can still be valuable: an information coefficient of 0.05 applied to many independent bets gives a respectable information ratio.)

What it means for you: a flexible model hunting for patterns in data that is 99% noise will find patterns in the noise. It will look brilliant in-sample and fail out-of-sample. This is **overfitting**, and in finance it is the default outcome, not an edge case.

### Step 2: The world changes under you

A photo of a cat taken in 2010 looks like a photo of a cat taken today. Markets are not like that. A statistical relationship is **stationary** if it stays the same over time (you met stationarity for time series in Time Series Analysis). Financial relationships are **non-stationary**: market structure evolves, regulations change, volatility regimes switch, and most importantly other traders adapt.

Adaptation is the key difference from other ML domains. A cat does not change its appearance because your classifier learned to recognize it. A market pattern does weaken once enough people trade on it. Researchers call this **alpha decay**: once a signal becomes known, its returns shrink as capital crowds in.

What it means for you: ten years of history is not ten years of samples from one fixed distribution. Old data may describe a market that no longer exists. You face a constant trade-off between using more history (more data, less noise) and using recent history (more relevant). No single answer exists, and every validation scheme later in this module has to respect time order, because the future may not look like a random draw from the past.

### Step 3: You have far less data than it looks

Ten years of daily data is about 2,500 observations. An image dataset might have a million. And it gets worse, because financial samples are often not independent.

Suppose you want to predict 20-day returns (a common holding period). On each day $t$, the label is the return from $t+1$ to $t+20$. Tomorrow's label covers days $t+2$ to $t+21$: it shares 19 of its 20 daily returns with today's label. The two labels are almost the same number. With independent daily returns, the correlation between labels one day apart is $19/20 = 0.95$, and between labels $h$ days apart it is $(20 - h)/20$ for $h < 20$.

So 2,480 overlapping labels contain roughly the information of $2{,}500/20 = 125$ independent ones. The **effective sample size**, meaning the number of independent observations your data is worth, is closer to 125 than to 2,480.

Standard errors depend on the effective sample size. The standard error of a sample correlation is roughly $1/\sqrt{n}$. With $n = 2{,}480$ that is about 0.020, so a correlation of 0.05 looks significant (2.5 standard errors). With $n = 125$ it is about 0.089, and 0.05 is well inside the noise.

What it means for you: overlapping labels inflate your confidence, and they also leak information between training and test sets if you split carelessly. Lessons 2 and 5 of this module deal with exactly this.

![Five next-20-day labels starting on consecutive days drawn as bars, overlapping on 19 of their 20 days](/diagrams/stage-5/machine-learning-for-trading/01-overlapping-labels.svg)

### Step 4: You are competing against other models

In most ML problems, the data does not fight back. In trading, every edge you find is an edge someone else is also looking for, and profits go to whoever finds it first, trades it most cheaply, or understands it best. Two consequences follow.

- **Easy patterns are gone.** Anything a default model finds in public daily price data in an afternoon has almost certainly been found and arbitraged. Real edges tend to come from better data (Financial Data Engineering, the previous module), better labels, better handling of costs, or faster execution.
- **Costs matter as much as predictions.** A model that is right 52% of the time on daily moves can easily lose money after transaction costs and market impact (Execution Algorithms, Stage 4). An ML metric like accuracy says nothing about whether you can profit. Lesson 7 connects prediction metrics to trading metrics.

### Step 5: Putting it together: the overfitting trap

Combine the four facts. You have (1) a faint signal, (2) a shifting target, (3) a small effective sample, and (4) no easy wins. Now hand this problem to a model with thousands of free parameters and let it try hundreds of feature combinations. The model will almost always find something that works in-sample. The question is always whether it found signal or noise.

A useful rule of thumb: the more **degrees of freedom** you spend (features, parameters, hyperparameter settings, strategy variants tried), the more of your in-sample performance is noise. The Examples show a model with 50 features and one weak true signal: in-sample it explains 15% of the variance, out-of-sample it does much worse than predicting the average.

### Step 6: How the rest of this module responds

Each problem has a standard response, and each has its own lesson:

| Problem | Response | Lesson |
|---|---|---|
| Noisy labels, arbitrary horizons | Better labeling (triple-barrier) and sample weights | 2 |
| Too many parameters for the signal | Regularization, shrinkage | 3 |
| Nonlinear effects in tabular features | Tree ensembles | 4 |
| Leakage from overlapping samples | Purged cross-validation with embargo | 5 |
| Not knowing what the model uses | Feature importance done carefully | 6 |
| Accuracy is not profit | Calibration and bet sizing | 7 |
| Signals that are right only sometimes | Meta-labeling | 8 |

Lesson 9 runs the whole pipeline end to end on synthetic data, with an honest evaluation at the end. The overall attitude to adopt: in finance, ML is a tool for extracting a small, fragile edge, and most of the work is in not fooling yourself.

## Examples

### Example 1: How much a "good" signal explains

A desk has a signal with correlation 0.08 to next-week returns. What fraction of the variance of weekly returns does it explain, and how many weeks of data do you need before the correlation is two standard errors from zero?

$R^2 = 0.08^2 = 0.0064$, about 0.64% of the variance. For significance, the standard error is about $1/\sqrt{n}$, and we need $0.08 \ge 2/\sqrt{n}$, so $\sqrt{n} \ge 25$ and $n \ge 625$ weeks, which is about 12 years of weekly data. And that assumes the relationship was stable for all 12 years (Step 2). This is the everyday reality of return prediction: even a strong signal needs a lot of history just to be distinguished from luck.

### Example 2: A model that learns noise

We generate 1,000 days with 50 random features. Only feature 0 matters, with a true coefficient of 0.05 against unit-variance noise. We fit ordinary least squares (Optimization Methods) on the first 500 days and test on the last 500.

```python
import numpy as np

rng = np.random.default_rng(0)
n_train, n_test, k = 500, 500, 50
X = rng.normal(size=(n_train + n_test, k))
# true signal: only feature 0 matters, and only a little
y = 0.05 * X[:, 0] + rng.normal(size=n_train + n_test)

Xtr, Xte, ytr, yte = X[:n_train], X[n_train:], y[:n_train], y[n_train:]
A = np.column_stack([np.ones(n_train), Xtr])
beta, *_ = np.linalg.lstsq(A, ytr, rcond=None)

def r2(y, yhat):
    return 1 - np.sum((y - yhat) ** 2) / np.sum((y - y.mean()) ** 2)

pred_tr = A @ beta
pred_te = np.column_stack([np.ones(n_test), Xte]) @ beta
print(f"in-sample R^2:     {r2(ytr, pred_tr):.4f}")
print(f"out-of-sample R^2: {r2(yte, pred_te):.4f}")
print(f"true R^2 ceiling:  {0.05**2 / (0.05**2 + 1):.4f}")
```

```
in-sample R^2:     0.1543
out-of-sample R^2: -0.2487
true R^2 ceiling:  0.0025
```

The best possible model explains 0.25% of variance. The fitted model claims 15.4% in-sample, sixty times the true ceiling, because its 51 coefficients bent to fit noise. Out-of-sample its $R^2$ is negative: it predicts worse than simply guessing the average. The exact numbers depend on the random seed, but the pattern (big in-sample, negative out-of-sample) is what you should expect whenever parameters are plentiful and signal is faint.

### Example 3: Overlapping labels shrink your sample

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(1)
daily = pd.Series(rng.normal(0, 0.01, 2500))     # 10 years of iid daily returns
fwd20 = daily[::-1].rolling(20).sum()[::-1].shift(-1).dropna()  # next-20-day return

print("rows of 20-day labels:", len(fwd20))
print("lag-1 autocorrelation:", round(fwd20.autocorr(1), 3))
print("lag-10 autocorrelation:", round(fwd20.autocorr(10), 3))
print("non-overlapping labels:", len(fwd20.iloc[::20]))
```

```
rows of 20-day labels: 2480
lag-1 autocorrelation: 0.946
lag-10 autocorrelation: 0.463
non-overlapping labels: 124
```

The daily returns are independent by construction, yet the 20-day labels have autocorrelation 0.946 at lag 1 and 0.463 at lag 10, close to the theoretical $19/20 = 0.95$ and $10/20 = 0.5$. The 2,480 rows carry roughly the information of the 124 non-overlapping ones.

## Problems

**Problem 1.** A feature has correlation 0.03 with next-day returns. What $R^2$ does it deliver? Roughly how many independent daily observations are needed for this correlation to be 2 standard errors from zero?

**Problem 2.** You build labels as 5-day forward returns on 1,000 days of data, from independent daily returns. What is the correlation between labels 1 day apart? 3 days apart? 7 days apart? About how many independent labels do you effectively have?

**Problem 3.** A colleague reports that a gradient-boosting model with 300 features explains 12% of the variance of daily returns in-sample. Using Step 1 and Step 5, explain why you should be skeptical, and what single number you would ask for first.

**Problem 4.** Give two reasons why a model trained on 2005–2015 data might fail in 2024, even if it was not overfit to its training period.

**Problem 5.** A signal predicts the direction of daily moves correctly 52% of the time, with up and down moves of equal average size (1%). The round-trip transaction cost is 0.05% per trade and you trade every day. Does it make money? What if the cost is 0.03%?

## Solutions

**Solution 1.** $R^2 = 0.03^2 = 0.0009$, i.e. 0.09% of variance. For 2 standard errors: $0.03 \ge 2/\sqrt{n}$ gives $\sqrt{n} \ge 66.7$, so $n \ge 4{,}445$ independent days, about 17.6 years of daily data (at 252 trading days a year). Over that span Step 2's non-stationarity makes it doubtful the relationship was constant.

**Solution 2.** Labels $h$ days apart share $5 - h$ of their 5 daily returns, so for independent, equal-variance daily returns the correlation is $(5 - h)/5$ for $h < 5$ and 0 otherwise. Lag 1: $4/5 = 0.8$. Lag 3: $2/5 = 0.4$. Lag 7: 0 (no overlap). Effective sample size is roughly $1{,}000/5 = 200$ independent labels.

**Solution 3.** A realistic ceiling for daily-return $R^2$ from any single strong signal is a fraction of a percent (Step 1). 12% in-sample with 300 features is exactly what fitting noise looks like (Step 5, Example 2). The first number to ask for is the out-of-sample $R^2$ (or out-of-sample performance of any kind), computed on data strictly after the training period and never used for any modeling decision. If it is near zero or negative, the 12% was noise.

**Solution 4.** (a) Non-stationarity of market structure: e.g. the growth of electronic and high-frequency trading, changes in tick sizes, or a new volatility regime change how prices respond to the features. (b) Alpha decay through competition: if the pattern was profitable and discoverable, others found and traded it after 2015, shrinking or eliminating it. Other valid answers: regulatory changes, changes in the interest-rate environment, changes in how the underlying data is produced.

**Solution 5.** Expected gross return per trade: $0.52 \times 1 - 0.48 \times 1 = 0.04$, i.e. 0.04% per day. With a 0.05% cost, the net is $0.04 - 0.05 = -0.01$, i.e. -0.01% per day: it loses money. With a 0.03% cost, the net is +0.01% per day, about 2.5% a year over 252 days, before market impact. A 52% hit rate is a fine ML result and a marginal trading result; costs decide.
