---
title: "Walk-Forward Evaluation: Testing the Way You Will Trade"
topic_tag: "research"
---

A single train/test split answers a narrow question: how did a model fitted on one stretch of history do on the next stretch? A real strategy faces a different situation. It gets refitted periodically, it trades through many different market conditions, and at every moment it only knows the past. Walk-forward evaluation simulates exactly that process. It is the standard way to test anything that learns from data in trading, and once you understand it, a plain "80% train, 20% test" result will start to look incomplete.

## The procedure

Walk-forward evaluation repeats three steps, moving forward through time:

1. **Fit** the model (or choose parameters) using only a training window of past data.
2. **Test** it on the period immediately after, without changing anything.
3. **Slide** forward and repeat.

At the end, you stitch the test periods together into one continuous out-of-sample track record. Every point on that record was produced by a model that had never seen it, just as in live trading.

There are two flavours of training window:

- **Rolling (fixed length):** always the most recent, say, 3 years. Old data drops out. This adapts faster to changing markets but uses less data per fit.
- **Expanding:** everything from the start up to now. Uses more data, so estimates are more stable, but adapts slowly because old regimes never leave.

Neither is always better. If you believe the relationship you are modelling is stable, expanding windows reduce noise. If you believe it drifts, rolling windows track it. Testing both is a cheap and informative experiment.

## A concrete layout

Suppose you have 10 years of daily data, about 2,520 trading days. You choose:

- Training window: 3 years (756 days), rolling.
- Test window: 1 year (252 days).
- Step: 1 year, so each test period follows the previous one.
- Embargo: 20 days between training and test (explained below).

Here is a short function that generates the splits:

```python
def walk_forward(n_days, train, test, embargo):
    start = 0
    while start + train + embargo + test <= n_days:
        tr = range(start, start + train)
        te_start = start + train + embargo
        yield tr, range(te_start, te_start + test)
        start += test

for tr, te in walk_forward(2520, 756, 252, 20):
    print(tr.start, tr.stop - 1, "->", te.start, te.stop - 1)
```

It prints six folds:

```
0 755 -> 776 1027
252 1007 -> 1028 1279
504 1259 -> 1280 1531
756 1511 -> 1532 1783
1008 1763 -> 1784 2035
1260 2015 -> 2036 2287
```

The first three years are only ever used for training, which is the price of never testing on the past. Notice also that the embargo pushes each test year a few weeks later, so with this simple step the final few months are left unused; a real implementation would add a shorter final fold.

## Why the embargo

Suppose your label is the 20-day forward return. The last training row, on day 755, has a label covering days 756 to 775. If the first test row were day 756, its features would overlap with information already baked into the last training labels. A model can exploit that overlap without learning anything real. Leaving a gap at least as long as the label horizon removes it. The rule of thumb: **embargo length at least equal to the longest look-forward in your labels.**

## Reading the results

Say the six test years produce these Sharpe ratios:

| Fold | Test Sharpe |
|---|---|
| 1 | 0.9 |
| 2 | 1.4 |
| 3 | -0.3 |
| 4 | 0.6 |
| 5 | 1.1 |
| 6 | 0.2 |

The average is 0.65, with a standard deviation across folds of about 0.62. Five of six years were positive. Meanwhile, suppose the same model scored a Sharpe around 1.8 on its own training windows.

Several things are worth reading off this:

- **The gap between in-sample (1.8) and out-of-sample (0.65) is the overfitting tax.** A large gap is normal. What matters is that the out-of-sample number is still worth trading after costs.
- **Year-to-year dispersion is large.** The standard error of a Sharpe ratio measured over a single year is roughly 1, so a spread of 0.62 across one-year folds is well within what noise alone produces. One negative year is not evidence the model broke.
- **The stitched curve is your real backtest.** Report its Sharpe, drawdown, and turnover, not the average of fold statistics, because the stitched curve is what an account would have experienced.

## What else walk-forward reveals

**Parameter stability.** Record the parameters or feature importances chosen in each fold. If the "best" lookback jumps from 10 days to 60 days to 15 days between folds, the model is fitting noise and the good out-of-sample result is fragile. Stable choices across folds are a strong sign of a real effect.

**Refit frequency.** You can compare refitting every year, every quarter, or every month. More frequent refits help when relationships drift, but each refit is a chance to pick up noise and generates extra turnover from changing positions. The best refit frequency is an empirical question, and walk-forward is the tool to answer it.

**Decay over time.** If fold Sharpes trend downward from early to late, the effect may be getting arbitraged away. That is useful to know before deploying, not after.

## Traps that survive walk-forward

Walk-forward is necessary, not sufficient.

- **Repeated use.** If you run walk-forward, tweak the model, and run it again forty times, the stitched out-of-sample record has become in-sample. Every design decision informed by the results leaks information. Count your iterations and keep a final holdout that you touch once.
- **Global preprocessing.** Scaling or selecting features using the full dataset before splitting reintroduces lookahead. Every transformation must be fitted inside each training window.
- **Survivorship in the universe.** Walk-forward on a universe of today's survivors is still biased, however careful the splits.
- **Too few folds.** With three folds you cannot distinguish a good model from a lucky one. More folds with shorter test windows give more data points on consistency, at the cost of noisier individual results.

## Takeaways

- Walk-forward repeatedly fits on the past, tests on the next period, and slides forward, mimicking live refitting.
- Rolling windows adapt faster; expanding windows are more stable. Try both.
- Leave an embargo at least as long as your label horizon between training and test.
- Judge the stitched out-of-sample curve and the stability of parameters across folds, not a single split.
- Every rerun after looking at results spends out-of-sample data; keep a final holdout untouched.
