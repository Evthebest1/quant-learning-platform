---
title: "Walk-Forward Testing and Cross-Validation for Time Series"
order: 6
est_minutes: 34
---

## Theory

Lesson 5 showed that choosing the best of many strategies on the same data inflates results. The cure is to separate *choosing* from *measuring*: every decision (parameters, model weights, which signal to use) must be made on one stretch of data, and its performance measured on a different stretch that played no part in the choice. For time series that sounds simple, but markets have memory and trading labels overlap in time, so the standard machine-learning recipes leak. This lesson covers walk-forward testing, then cross-validation made safe for finance with **purging** and **embargo**. Forecasting and Out-of-Sample Evaluation (Time Series Analysis) introduced walk-forward for forecasts; here we apply it to whole trading strategies.

### Step 1: What exactly is being "trained"?

Every strategy has choices made from data. Some are obvious: regression coefficients, a machine-learning model's weights. Others are easy to forget: the lookback of a moving average, an entry threshold, which assets are in the universe, the volatility target. All of these are **parameters fitted to data**, even when you picked them by eyeballing charts.

The honest backtest asks: "if on each date I had chosen these parameters using only data available then, and traded the next period with them, what would I have earned?" Anything else mixes selection with measurement.

### Step 2: Walk-forward testing

**Walk-forward testing** answers exactly that question by sliding through time:

1. Pick a **training window** (say 2 years) and a **test window** (say 1 year).
2. On the first training window, choose the parameters (for example, the lookback with the best Sharpe).
3. Trade the next test window with those parameters, recording its returns.
4. Slide both windows forward by the test length and repeat.
5. **Stitch** all the test-window returns together into one out-of-sample track record.

Every day in the stitched record was traded with parameters chosen from strictly earlier data. It's a simulation of what a disciplined researcher who re-optimised once a year would have experienced.

There are two ways to slide the training window:

- **Rolling** (fixed length): always the most recent 2 years. Adapts faster if markets change, but uses less data per fit.
- **Anchored** (expanding): from the start of the data up to now. More data per fit and more stable parameters, but slow to adapt.

A simple number: with 10 years of data, 2-year training and 1-year test windows, you get 8 test years (years 3 to 10), and 8 separate parameter choices.

![Rolling vs anchored walk-forward: each training window is followed by a test window, stepping forward through time](/diagrams/stage-4/backtesting-and-strategy-evaluation/06-walk-forward-windows.svg)

### Step 3: What walk-forward reveals

Compare the walk-forward Sharpe with the Sharpe of the best parameter chosen with hindsight over the same period. The gap measures how much of the in-sample result came from selection. Also look at the **parameter path**: if the chosen lookback jumps between 5 and 200 from one year to the next, the optimisation is chasing noise. A real, stable effect tends to produce similar parameter choices window after window.

Walk-forward has two weaknesses. It uses each data point for testing only once, so the out-of-sample record is only as long as the data minus the first training window. And it's one path: the early years are never tested. That's where cross-validation comes in.

### Step 4: Why ordinary k-fold cross-validation leaks

Standard **k-fold cross-validation** splits the data into $k$ blocks ("folds"). Each fold takes a turn as the test set while the model trains on the other $k - 1$, and the $k$ test scores are averaged. Every point is tested once, and all data is used for training.

In finance, two problems make naive k-fold leak information from test to train:

- **Overlapping labels.** Many strategies predict returns over a **horizon** $h$ (for example, the return over the next 5 days). The **label** for day $t$ then uses prices from $t$ to $t + h - 1$. A training observation at day 98 with a 5-day label uses returns from days 98 to 102. If the test fold starts at day 100, that training label contains test-period returns. The model has seen part of the answer.
- **Serial correlation.** Features and returns near each other in time are correlated (volatility clustering, slowly moving signals). Training on day 121 when the test fold ended at day 120 gives the model information that's very close to what it's being tested on.

Shuffling the data before splitting (common in machine learning) makes both problems far worse, and should never be done with time series.

### Step 5: Purging

**Purging** removes from the training set every observation whose label window overlaps the test fold's time span. If the test fold covers days $a$ to $b$ and labels span $h$ days, a training observation at day $t$ is purged if

$$t + h - 1 \ge a \quad \text{and} \quad t \le b$$

Numbers: test fold days 100 to 149, horizon $h = 5$. Training days 96 to 99 have labels reaching into day 100 or later, so they're purged. Day 95's label covers 95 to 99 and is kept. Days after 149 have labels starting after the test fold, so they don't overlap it (but see the embargo).

### Step 6: Embargo

Purging handles observations *before* the test fold. Observations *after* it can still leak through serial correlation: a feature computed at day 150 (say a 20-day moving average) contains information from days 131 to 150, inside the test fold. The **embargo** simply drops a buffer of observations immediately after each test fold from training. A common choice is about 1% to 2% of the sample, or at least as long as the longest feature lookback or label horizon.

Together, purging and embargo produce **purged k-fold cross-validation**: each fold is a clean test, and each training set contains no information from its test period. Extensions (combinatorial purged cross-validation) test many combinations of folds to build a distribution of out-of-sample paths, not just one.

### Step 7: Walk-forward or cross-validation?

- **Walk-forward** is the most realistic: it only ever trains on the past, exactly as live trading would. Use it for the final, reportable backtest.
- **Purged k-fold** uses the data more efficiently and tests every period, including the early ones, so it's better for *choosing* between models and tuning hyperparameters in research. Its training sets sometimes include data *after* the test fold, which is fine for estimating a stable relationship but not a realistic simulation of trading.

A common pipeline: select model families and hyperparameters with purged k-fold on the research data, then confirm the final choice with walk-forward, then (once) on the holdout from Lesson 5.

### Step 8: What this looks like on a desk

A systematic team typically re-estimates models on a schedule (monthly or quarterly), and the backtest mirrors that schedule exactly, walk-forward. Code reviews check that every fitted object (scalers, models, universe filters, volatility estimates) is refit inside the loop on training data only. The most common bug is fitting a preprocessing step, like a z-score normalisation or a PCA, on the full dataset before the walk-forward loop starts. That's lookahead (Lesson 2), just hidden one level deeper.

## Examples

### Example 1: Walk-forward selection of a trend lookback

The data is pure noise with no predictability. Each year we pick the moving-average lookback (from 6 candidates) with the best Sharpe over the previous 2 years and trade it for the next year.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(6)
n = 2520
rets = pd.Series(rng.normal(0.0, 0.01, n))          # no real edge anywhere
prices = (1 + rets).cumprod()
lookbacks = [5, 10, 20, 50, 100, 200]

def strat_returns(lb):
    pos = np.sign(prices - prices.rolling(lb).mean()).shift(1).fillna(0.0)
    return pos * rets                                # long above MA, short below

all_r = pd.DataFrame({lb: strat_returns(lb) for lb in lookbacks})

def sharpe(x):
    return np.sqrt(252) * x.mean() / x.std()

train, test = 504, 252                               # 2 years to choose, 1 year to trade
oos_pieces = []
for start in range(0, n - train - test + 1, test):
    fit = all_r.iloc[start:start + train]
    best = sharpe(fit).idxmax()                      # choose using the past only
    oos = all_r[best].iloc[start + train:start + train + test]
    oos_pieces.append(oos)
    print(f"train days {start:>4}-{start + train - 1:>4}: pick {best:>3}, "
          f"next-year Sharpe {sharpe(oos):+.2f}")

oos_all = pd.concat(oos_pieces)
hindsight = sharpe(all_r.loc[oos_all.index]).max()
print(f"hindsight best lookback, same period: {hindsight:.2f}")
print(f"walk-forward (honest) result:         {sharpe(oos_all):.2f}")
```

```
train days    0- 503: pick   5, next-year Sharpe -0.18
train days  252- 755: pick   5, next-year Sharpe -0.18
train days  504-1007: pick   5, next-year Sharpe -0.84
train days  756-1259: pick  50, next-year Sharpe +0.95
train days 1008-1511: pick 200, next-year Sharpe +0.91
train days 1260-1763: pick 100, next-year Sharpe -0.24
train days 1512-2015: pick 100, next-year Sharpe -0.64
train days 1764-2267: pick  10, next-year Sharpe +0.60
hindsight best lookback, same period: 0.17
walk-forward (honest) result:         0.05
```

Three signs of noise: the chosen lookback wanders from 5 to 200 and back to 10; individual years swing between −0.84 and +0.95; and the stitched walk-forward Sharpe is about zero, the true value. Picking the best lookback with hindsight over the same 8 years gives 0.17, a small in-sample flattery even with only 6 candidates. With more candidates the gap would be larger (Lesson 5).

### Example 2: Purged k-fold with an embargo

A small helper that builds purged, embargoed folds for 20 observations, 4 folds, a 3-day label horizon and a 2-observation embargo.

```python
import numpy as np

def purged_kfold(n, k, horizon, embargo):
    """Yield (train_idx, test_idx). Label at t uses data t..t+horizon-1."""
    folds = np.array_split(np.arange(n), k)
    for test in folds:
        lo, hi = test[0], test[-1]
        idx = np.arange(n)
        # purge: training labels whose window overlaps [lo, hi]
        overlaps = (idx + horizon - 1 >= lo) & (idx <= hi)
        # embargo: drop the first `embargo` points after the test block
        embargoed = (idx > hi) & (idx <= hi + embargo)
        train = idx[~overlaps & ~embargoed]
        yield train, test

for train, test in purged_kfold(n=20, k=4, horizon=3, embargo=2):
    print("test", test.tolist(), "| train", train.tolist())
```

```
test [0, 1, 2, 3, 4] | train [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
test [5, 6, 7, 8, 9] | train [0, 1, 2, 12, 13, 14, 15, 16, 17, 18, 19]
test [10, 11, 12, 13, 14] | train [0, 1, 2, 3, 4, 5, 6, 7, 17, 18, 19]
test [15, 16, 17, 18, 19] | train [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
```

Take the second fold (test days 5 to 9). Days 3 and 4 are purged: their 3-day labels (3 to 5 and 4 to 6) reach into the test fold. Day 2's label covers 2 to 4 and is kept. Days 10 and 11 are embargoed, so training resumes at 12. A naive k-fold would have trained on days 0 to 4 and 10 to 19: four extra observations, each of which leaks information about the test fold.

![Four purged folds over 20 days: test block, purged days before it, embargoed days after it, and training elsewhere](/diagrams/stage-4/backtesting-and-strategy-evaluation/06-purged-kfold.svg)

### Example 3: Counting walk-forward windows

Data: 15 years. Rolling training window 3 years, test window 6 months, stepping by 6 months. The first test period starts after year 3, so the out-of-sample record covers years 3 to 15: 12 years, split into $12/0.5 = 24$ test windows, each with its own fitted parameters. With an anchored window instead, the first fit also uses 3 years, the last one uses 14.5 years; the number of test windows (24) is unchanged.

## Problems

**Problem 1.** You have 12 years of daily data. A walk-forward test uses a 4-year rolling training window and a 1-year test window, stepping by 1 year. How many test windows are there, and how many years does the stitched out-of-sample record cover?

**Problem 2.** A model predicts 10-day forward returns (label at day $t$ uses days $t$ to $t + 9$). A test fold covers days 500 to 599. Which training days must be purged? If you add an embargo of 15 days, which additional days are excluded?

**Problem 3.** A researcher z-scores all features using the full-sample mean and standard deviation, then runs a careful walk-forward test. Explain the problem and how to fix it.

**Problem 4.** In a walk-forward test, the optimised parameter in successive windows is: 20, 22, 19, 21, 20, 23. In another strategy it's: 5, 120, 15, 200, 40, 10. What does each pattern suggest?

**Problem 5.** Explain why purged k-fold cross-validation, which sometimes trains on data after the test fold, is still acceptable for model selection but not as the final reported backtest.

## Solutions

**Solution 1.** The first test year is year 5 (after 4 training years). Test years run from 5 to 12: 8 windows, covering 8 years of out-of-sample returns.

**Solution 2.** Purge training days $t$ with $t + 9 \ge 500$ and $t \le 599$, i.e. days 491 to 599 (days 500 to 599 are the test fold itself, so the extra purged days are 491 to 499). Embargo: days 600 to 614 are also dropped. Training uses days up to 490 and from 615 onward.

**Solution 3.** The full-sample mean and standard deviation include future data, so every early feature value is scaled using information from later periods: lookahead. The walk-forward logic can't undo it because the leak happened before the loop. Fix: compute the normalisation inside each training window (or with an expanding/rolling window that only uses past data), and apply those training-window statistics to the test window.

**Solution 4.** The first pattern is stable: nearby parameters chosen each time, suggesting a real and persistent effect whose best setting doesn't depend much on the sample. The second jumps across an enormous range, suggesting the in-sample performance differences between parameters are mostly noise, so each window's "best" is essentially random. Expect the second strategy's walk-forward performance to be much worse than its in-sample optimum.

**Solution 5.** For model selection we want an unbiased estimate of how well a model family generalises to unseen data. Purging and embargo ensure no test-period information enters training, so the estimate is honest even if some training data comes later in time, provided the relationship being learned is reasonably stable. But a reported backtest should simulate what a trader could have done on each date, and no trader can train on the future. If the relationship changes over time, a model trained partly on later data may look better than any real-time model could have been. So the final number should come from walk-forward.
