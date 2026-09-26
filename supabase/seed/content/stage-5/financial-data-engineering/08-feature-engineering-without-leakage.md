---
title: "Feature Engineering Without Leakage"
order: 8
est_minutes: 36
---

## Theory

A **feature** is a number computed from data that a model uses to make a prediction: a stock's 20-day momentum, its volatility, its rank on book-to-market. A **target** (or **label**) is what the model tries to predict, such as next week's return. Building features is where most quant research time goes, and it is also where most fake alpha is born. **Leakage** means any path by which information from the future slips into a feature or into the way a target is aligned with its features. You met the backtest version of this — lookahead bias — in Backtesting and Strategy Evaluation. This lesson is about preventing it at the data layer, before a model ever sees the numbers.

### Step 1: The timeline rule

Everything in this lesson follows from one rule. For every row, write down two timestamps:

- The **decision time** $t$: when the strategy would act on the row. For daily data, often "at the close of day $t$" or "at the open of day $t+1$".
- The **availability time** of each input: when that input actually became known (Lesson 4).

A feature is legal only if every input's availability time is at or before the decision time. The target must describe what happens strictly *after* the decision time.

Most leakage bugs are violations of this rule that nobody wrote down. Writing the two timestamps for each column is the cheapest defence there is.

![Timeline: a 5-day momentum feature ending at the close of t, a valid target r(t+1) after it, and a leaky target r(t)](/diagrams/stage-5/financial-data-engineering/08-feature-target-timeline.svg)

### Step 2: Returns — the basic building block

The **simple return** from day $t-1$ to day $t$ is $r_t = P_t/P_{t-1} - 1$, and the **log return** is $\ln(P_t/P_{t-1})$. Log returns add over time; simple returns aggregate across assets in a portfolio. Always compute them from adjusted prices or total returns (Lesson 3), and always **per security** — in a long-format table, a plain `pct_change()` without grouping would compute a "return" between the last row of one stock and the first row of the next.

A **$k$-day momentum** feature is $P_t/P_{t-k} - 1$: the return over the last $k$ days, known at the close of day $t$. In pandas, `groupby("ticker")["close"].pct_change(k)`.

A classic refinement: many momentum signals **skip the most recent period** (for example, 12-month momentum excluding the last month), because very short-term returns tend to partially reverse. That skip is a modelling choice, not a leakage fix — but it shows that the exact alignment of windows is part of the feature's definition.

### Step 3: Rolling features must look only backward

A **rolling feature** summarises a trailing window: 20-day volatility, 60-day average volume, 250-day beta. Rules:

- Use **trailing** windows only. `rolling(20)` in pandas is trailing by default and includes the current row, which is fine if the current row is known at decision time. `rolling(20, center=True)` uses 9 future rows — useful for cleaning (Lesson 5), never for features.
- **Normalisation** must also be trailing. A z-score $(x_t - \mu)/\sigma$ using the mean and standard deviation of the *whole sample* leaks the future: the 2015 value is scaled by statistics that include 2024. Use a rolling or expanding mean and standard deviation instead.
- The same applies to anything **fitted**: PCA loadings, regression betas, clustering, thresholds, winsorisation cut-offs. If it is estimated from data, it must be estimated only from data before the decision time. Fitting a scaler on the full dataset before splitting into train and test is one of the most common leaks in machine-learning code.
- **Warm-up periods** produce NaN (a 20-day window needs 20 observations). Drop those rows; do not back-fill them, which would copy future values into the past.

### Step 4: Cross-sectional features

Many equity strategies care about how a stock compares with its peers *on the same date*, not its absolute value. A **cross-sectional rank** converts a raw feature into a percentile within each date:

$$\text{rank}_{i,t} = \frac{\text{position of stock } i \text{ when sorting all stocks on date } t}{N_t}$$

where $N_t$ is the number of stocks with a value on date $t$. In pandas, `groupby("date")[col].rank(pct=True)`. Ranks are robust to outliers and remove market-wide shifts (if every stock's momentum rises during a rally, the ranks do not change). A **cross-sectional z-score** (subtract the date's mean, divide by the date's standard deviation) is a close cousin.

Cross-sectional features are leak-free *as long as the universe on each date is point-in-time*. If the universe is "stocks in the index today", then the rank on a 2012 date is computed among the survivors only, which leaks survivorship into every rank.

### Step 5: Constructing the target and lagging correctly

The target for a row at decision time $t$ is the return realised *after* $t$. With decisions at the close of day $t$, a 1-day target is $r_{t+1} = P_{t+1}/P_t - 1$. In pandas that means shifting the return series *backward* by one row within each stock: `groupby("ticker")[ret].shift(-1)`. The negative shift pulls tomorrow's value onto today's row.

Two alignment mistakes cover most leakage cases:

1. **Forgetting the shift on the target**: using $r_t$ as the target for features computed at the close of $t$. Any feature that includes day $t$'s price (momentum, moving averages) then "predicts" $r_t$ because it *contains* $r_t$.
2. **Using features that are not yet available**: for example, using the close of day $t$ to trade at the open of day $t$, or an earnings number on its period-end date. The fix is to shift the *feature* forward — `shift(1)` within each stock — until its availability time is at or before the decision time.

A second concern for multi-day targets: if each row's target is the next 5-day return, consecutive rows' targets overlap by 4 days. The overlap makes observations dependent, so naive standard errors are too small, and a random train/test split puts almost-identical targets on both sides. Use time-ordered splits with a **gap** (sometimes called purging or an embargo) of at least the target horizon between training and test periods.

![Random 80/20 split interleaves test days among training days; a time-ordered split with a 10-day gap does not](/diagrams/stage-5/financial-data-engineering/08-train-test-gap.svg)

### Step 6: A leakage checklist

Before trusting any feature table:

1. For every column, can you state its availability time relative to the decision time?
2. Are returns computed within each security, from adjusted or total-return prices?
3. Are all windows trailing, and all normalisations and fitted transforms estimated on past data only?
4. Is the universe on each date point-in-time, including delisted stocks?
5. Is the target shifted so it starts strictly after the decision time?
6. Is the train/test split time-ordered with a gap of at least the target horizon?
7. Does a sanity test on **random data** give no predictability? If a random-walk price series produces a strong signal through your pipeline, the pipeline leaks.

Item 7 is powerful and cheap: generate prices with no predictability at all, run them through the full feature and target code, and check that the correlation between features and targets is near zero. Any clear correlation is proof of a bug.

## Examples

### Example 1: Detecting leakage with random data

We simulate five stocks as pure random walks — nothing can predict them. We build a 5-day momentum feature, the correct target (tomorrow's return) and a leaky target (today's return), plus a cross-sectional rank.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(0)
dates = pd.bdate_range("2023-01-02", periods=500)
tickers = ["AAA", "BBB", "CCC", "DDD", "EEE"]
rets = pd.DataFrame(rng.normal(0, 0.01, (500, 5)), index=dates, columns=tickers)
close = 100 * (1 + rets).cumprod()

long = close.stack().rename("close").reset_index()
long.columns = ["date", "ticker", "close"]
g = long.groupby("ticker")["close"]
long["ret_1d"] = g.pct_change()
long["mom_5d"] = g.pct_change(5)                    # known at today's close
long["target"] = g.pct_change().groupby(long["ticker"]).shift(-1)   # tomorrow's return
long["leaky_target"] = long["ret_1d"]               # forgot the shift
long["mom_rank"] = long.groupby("date")["mom_5d"].rank(pct=True)

d = long.dropna()
print("corr(mom_5d, target)       =", round(d["mom_5d"].corr(d["target"]), 3))
print("corr(mom_5d, leaky_target) =", round(d["mom_5d"].corr(d["leaky_target"]), 3))
print(long[long["date"] == dates[10]][["ticker", "mom_5d", "mom_rank"]].round(4).to_string(index=False))
```

Output:

```
corr(mom_5d, target)       = -0.012
corr(mom_5d, leaky_target) = 0.447
ticker  mom_5d  mom_rank
   AAA -0.0187       0.2
   BBB  0.0087       0.4
   CCC  0.0303       0.8
   DDD  0.0464       1.0
   EEE  0.0199       0.6
```

With the correct target, the correlation is about zero, as it must be for a random walk. With the leaky target, it is 0.447 — a spectacular "signal" in data that contains none. The number is not an accident: the 5-day return is roughly the sum of five independent daily returns, one of which is the target itself, so the correlation is about $1/\sqrt{5} \approx 0.447$. The ranks on one date map the five momentum values to 0.2, 0.4, ..., 1.0.

### Example 2: The full-sample z-score leak

A researcher standardises a valuation ratio as $z_t = (x_t - \bar{x})/s$, with $\bar{x}$ and $s$ computed over 2010–2024. Suppose the ratio trended up over the period, from around 10 to around 20, with $\bar{x} = 15$. In 2010, every stock-date gets a strongly negative $z$ simply because the future average is higher. A model trained on these features learns "low $z$ in early years" — information about the future trend. The fix: $z_t = (x_t - \bar{x}_{t,\text{trailing}})/s_{t,\text{trailing}}$ using, say, a 3-year rolling window ending at $t$, or cross-sectional standardisation within each date, which uses only same-date values.

### Example 3: Aligning a feature published after the close

An analyst sentiment score is published each day at 18:00, after the 16:00 close. The strategy trades at the close. On day $t$ the strategy can use the score published on day $t-1$ (at 18:00 the evening before), not the score of day $t$. So the feature column must be `score.groupby(ticker).shift(1)`, and the target stays $r_{t+1}$. If instead you trade at the next morning's open, you can use the day-$t$ score unshifted, but the target must become the return from the open of $t+1$ to the next decision point — the price you trade at changes along with the feature timing. The target and features have to be aligned to the same decision time.

## Problems

**Problem 1.** In a long-format table sorted by ticker then date, a colleague computes `df["ret"] = df["close"].pct_change()`. What is wrong with the first row of each ticker, and how do you fix it?

**Problem 2.** Features are computed at the close of day $t$. Which of these are legal targets: (a) $r_t$; (b) $r_{t+1}$; (c) the return from the close of $t$ to the close of $t+5$; (d) the return from the close of $t-1$ to the close of $t+1$?

**Problem 3.** Explain why a 20-day moving average computed with `rolling(20, center=True)` leaks, and how many future days it uses.

**Problem 4.** In Example 1 the leaky correlation was about $1/\sqrt{5}$. What correlation would you expect between a 20-day momentum feature and the unshifted 1-day return on random-walk data? And for a 1-day return feature?

**Problem 5.** Targets are 10-day forward returns on daily rows. A researcher splits rows randomly 80/20 into train and test and reports a test $R^2$ far above the train $R^2$ of a similar model with a time-ordered split. What is likely happening, and what split should be used?

**Problem 6.** A feature is the cross-sectional rank of book-to-market among "current index members". Name two leaks in this definition.

## Solutions

**Solution 1.** Without grouping, the first row of each ticker computes its return relative to the last close of the *previous* ticker, a meaningless number that may be huge. Fix: `df["ret"] = df.groupby("ticker")["close"].pct_change()`, which starts each ticker with NaN.

**Solution 2.** (a) Illegal: it is already contained in data up to the close of $t$. (b) Legal. (c) Legal: all of it happens after the decision. (d) Illegal: it includes the day-$t$ return, which is known at decision time; a feature containing day $t$'s price would partly "predict" it mechanically.

**Solution 3.** A centred 20-day window at day $t$ covers roughly 10 days before and 9 days after $t$ (pandas places the extra point on the past side for even windows), so the average at $t$ depends on up to 9 future prices. A strategy using it would know where the price is heading. Use the default trailing window, which covers days $t-19$ through $t$.

**Solution 4.** On a random walk, a $k$-day return is a sum of $k$ independent, equal-variance daily returns, one of which is the day-$t$ return. The covariance with $r_t$ is $\sigma^2$, and the standard deviations are $\sqrt{k}\sigma$ and $\sigma$, so the correlation is $1/\sqrt{k}$. For $k = 20$: $1/\sqrt{20} \approx 0.224$. For $k = 1$: the feature *is* the target, correlation 1.

**Solution 5.** Overlapping 10-day targets mean that neighbouring rows have nearly identical targets. A random split puts day $t$ in test and days $t-1$ and $t+1$ in train, so the model effectively sees the test answers during training — leakage through overlap. Use a time-ordered split (train on an earlier period, test on a later one) with a gap of at least 10 trading days between the end of training and the start of testing, so no training target overlaps any test target.

**Solution 6.** (1) Survivorship: "current index members" excludes companies that were in the index historically but were removed, delisted or went bankrupt, so each historical rank is computed among future survivors. (2) Reporting lag: book value is a fundamental that must be joined on its report date, not its period end (Lesson 4); and index membership itself must be point-in-time. A third possibility: if book-to-market uses an adjusted price level, the price must match the book value's share basis on that date (Lesson 3).
