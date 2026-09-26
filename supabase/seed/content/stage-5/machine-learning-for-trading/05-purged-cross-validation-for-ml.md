---
title: "Cross-Validation for Financial ML: Purging and Embargo"
order: 5
est_minutes: 33
---

## Theory

You met purging and embargo in Walk-Forward Testing and Cross-Validation (Backtesting & Strategy Evaluation), for a strategy with a fixed label horizon. ML research leans on cross-validation far harder than strategy backtesting does: every hyperparameter, every early-stopping decision, every feature importance number (Lesson 6) and every calibration fit (Lesson 7) is computed on cross-validation folds. If the folds leak, all of those numbers are wrong together, and they are wrong in the flattering direction. This lesson extends the idea to labels with variable end times from the triple-barrier method (Lesson 2), shows how big the leak is for a flexible model, plugs a purged splitter into scikit-learn, and introduces combinatorial purged cross-validation.

### Step 1: The leak, restated for ML models

**$k$-fold cross-validation** splits the rows into $k$ groups called **folds**, trains on $k - 1$ of them and scores on the remaining one, rotating so each fold is scored once. It assumes rows are independent. Financial rows are not, for two reasons you have already seen:

- **Overlapping labels.** Day $t$'s 20-day label and day $t+1$'s share 19 of 20 daily returns (Lesson 1). Put one in training and the other in the test fold, and the model has effectively seen the test answer.
- **Persistent features.** Many features (valuation ratios, 60-day volatility, slow moving averages) barely change from one day to the next. A row in the test fold has near-twins in the training set with almost identical features.

Combine the two and a flexible model can cheat without any real signal: it learns "when the features look like *this*, the label was +1", and in the test fold the neighbouring day, with nearly the same features and nearly the same label, is sitting there to be predicted. A tree ensemble with small leaves (Lesson 4) is the perfect instrument for this kind of memorization.

**Shuffled** $k$-fold makes it worse: it scatters rows at random, so almost every test row has its neighbours in training. Example 2 shows a random forest scoring 85% accuracy on labels that are pure coin flips, just by shuffling.

### Step 2: Labels with variable end times

With fixed-horizon labels, every label covers the same number of days, so the rows to purge form a neat block of $h$ rows before the test fold. Triple-barrier labels (Lesson 2) are messier: each label $i$ starts at $t_i$ and ends at its own exit time $t_{1,i}$, which might be 2 days later or 20.

The general rule works with intervals. Let the test fold contain rows whose labels start between day $a$ and day $b$. The test labels together touch the days from $a$ to

$$b^* = \max_{j \in \text{test}} t_{1,j}$$

the latest exit time among the test labels. Note $b^*$ can be well after $b$. A training row $i$ is **purged** if its label interval $[t_i, t_{1,i}]$ overlaps $[a, b^*]$, that is, if

$$t_i \le b^* \quad \text{and} \quad t_{1,i} \ge a$$

Two consequences follow from the variable lengths. Purged rows need not form a contiguous block: a short label that ends before $a$ survives even if a longer label that started earlier gets purged. And rows that start *after* the last test row can still be purged, because they begin before the test labels have finished (Example 1).

### Step 3: Embargo

Purging removes training labels that overlap the test labels. It does not handle features computed from windows that reach back into the test period. A 20-day moving average computed on the day after the test fold contains 20 days of test-period prices. The **embargo** drops a buffer of rows immediately after $b^*$ from training. Size it to at least the longest feature lookback that matters, or a small percentage of the sample (1% to 2% is a common starting point). Embargo is only needed after the test fold: rows before it cannot contain information from later days, provided the features respect the timeline rule of Feature Engineering Without Leakage (Financial Data Engineering).

### Step 4: Where leaky CV does its damage

Leakage does not just inflate one reported number. It corrupts every choice made with it:

- **Hyperparameter tuning.** A grid search picks the setting with the best CV score. With leaky folds, the most flexible setting (smallest leaves, deepest trees, most boosting rounds) wins, because it memorizes best. You end up choosing exactly the model that will fail live.
- **Early stopping.** If the validation set used to stop boosting is a random subset of rows, the model keeps adding rounds while it improves on leaked neighbours.
- **Preprocessing.** Scalers, winsorization limits and feature selection fitted on all rows before the CV loop leak test statistics into training (Lesson 3, Problem 4). Put them inside a `Pipeline` so they are refit on each training fold.
- **Everything downstream.** Feature importance, calibration and meta-label models (Lessons 6 to 8) are all fitted or scored on CV folds.

The warning sign is a model whose CV score is much better than its walk-forward score. A gap like that usually means leakage, not bad luck.

### Step 5: Plugging a purged splitter into scikit-learn

scikit-learn's `cross_val_score`, `GridSearchCV` and friends accept `cv=` as either a splitter object or simply a list of `(train_indices, test_indices)` pairs. So a purged cross-validation needs no special library: write a function that, given each row's exit time $t_{1,i}$, yields the purged and embargoed index pairs (Example 2 does it in ten lines), and pass the resulting list as `cv`. Two practical points:

- Keep the rows **sorted by start time**, and store the exit times as row positions (or timestamps) alongside the features.
- Pass **sample weights** (Lesson 2's uniqueness) to both the fit and the scoring, or the score will over-count crowded periods.

### Step 6: Combinatorial purged cross-validation

Walk-forward testing gives one out-of-sample path through history, and ordinary purged $k$-fold gives one too (each row is scored once). One path means one Sharpe ratio, with no sense of how much it could vary.

**Combinatorial purged cross-validation (CPCV)** splits the data into $N$ time-ordered groups and, instead of testing one group at a time, tests every combination of $k$ groups, training on the other $N - k$ (with purging and embargo around each test group). The number of train/test splits is

$$\binom{N}{k}$$

Each group appears in the test set of $\binom{N-1}{k-1}$ splits. Taking one test prediction for each group, from a different split each time, stitches together a complete out-of-sample history. That gives

$$\varphi = \binom{N-1}{k-1}$$

separate **backtest paths**, each covering the whole sample. With $N = 6$ and $k = 2$: 15 splits and 5 paths. You now get 5 Sharpe ratios instead of one, and can report their spread. The price is compute (15 model fits) and the same caveat as ordinary $k$-fold: some training data comes from after the test period, so CPCV is for research and model selection, and the final reported backtest should still be walk-forward.

### Step 7: A desk workflow

A sensible research loop: (1) sort rows by time and attach exit times; (2) choose models and hyperparameters with purged, embargoed $k$-fold (or CPCV) on the research period; (3) confirm the chosen model with walk-forward on the same period; (4) run the untouched holdout once (Overfitting and Multiple Testing). If step 2 and step 3 disagree sharply, find the leak before doing anything else.

## Examples

### Example 1: Purging variable-length labels by hand

Twelve labels, each starting on the day equal to its row number, with exit times from the triple-barrier method:

| row $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $t_{1,i}$ | 3 | 2 | 6 | 4 | 5 | 9 | 7 | 8 | 11 | 10 | 12 | 13 |

The test fold is rows 5, 6, 7, with a 1-day embargo.

Test span: $a = 5$, $b^* = \max(9, 7, 8) = 9$. The test labels touch days 5 to 9, not 5 to 7.

Purge every training row with $t_i \le 9$ and $t_{1,i} \ge 5$:

- Row 0 (0 to 3), row 1 (1 to 2), row 3 (3 to 4): end before day 5. Kept.
- Row 2 (2 to 6) and row 4 (4 to 5): reach into day 5 or later. Purged.
- Row 8 (8 to 11) and row 9 (9 to 10): start after the last test row, but on or before day 9, while test labels are still running. Purged.
- Row 10 starts on day 10, after $b^*$, but falls in the 1-day embargo. Dropped.
- Row 11 (11 to 13): kept.

Training set: rows 0, 1, 3, 11. Row 3 survives although row 2 before it was purged: with variable exit times, purging is not a single block. And a naive rule that only purged rows before the fold would have left rows 8 and 9 in, although both share days with row 5's test label (days 8 to 9 and day 9 respectively).

![Twelve label bars from start to exit time: test rows 5 to 7 span days 5 to 9, rows 2, 4, 8, 9 are purged, row 10 embargoed, rows 0, 1, 3, 11 kept](/diagrams/stage-5/machine-learning-for-trading/05-purging-variable-labels.svg)

### Example 2: How much does shuffling inflate accuracy?

Labels are the sign of the next 20-day return of a random walk: nothing can predict them. Features are five slow-moving noise series (daily persistence 0.99), unrelated to returns. A random forest is scored three ways.

```python
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import KFold, cross_val_score

def purged_kfold(t1, n_splits=5, embargo=0):
    """Yield (train, test) index arrays. Row i's label spans days i..t1[i]."""
    n = len(t1)
    idx = np.arange(n)
    for test in np.array_split(idx, n_splits):
        lo, hi = test[0], t1[test].max()          # days the test labels touch
        overlaps = (idx <= hi) & (t1 >= lo)        # label interval meets [lo, hi]
        embargoed = (idx > hi) & (idx <= hi + embargo)
        yield idx[~overlaps & ~embargoed], test

rng = np.random.default_rng(0)
n, h = 2000, 20
rets = rng.normal(0, 0.01, n + h)
# label: sign of the next-20-day return. No feature can predict it.
fwd = np.array([rets[t + 1:t + 1 + h].sum() for t in range(n)])
y = (fwd > 0).astype(int)
t1 = np.minimum(np.arange(n) + h, n - 1)
# features: slow-moving noise (like a valuation ratio), unrelated to returns
X = np.zeros((n, 5))
for t in range(1, n):
    X[t] = 0.99 * X[t - 1] + rng.normal(size=5)

model = RandomForestClassifier(n_estimators=200, min_samples_leaf=5, random_state=0)
cvs = {
    "shuffled k-fold": KFold(5, shuffle=True, random_state=0),
    "unshuffled k-fold": KFold(5),
    "purged + embargo": list(purged_kfold(t1, 5, embargo=20)),
}
for name, cv in cvs.items():
    acc = cross_val_score(model, X, y, cv=cv, scoring="accuracy")
    print(f"{name:<18} mean accuracy = {acc.mean():.3f}")
print(f"base rate (share of 1s) = {y.mean():.3f}")
```

```
shuffled k-fold    mean accuracy = 0.848
unshuffled k-fold  mean accuracy = 0.486
purged + embargo   mean accuracy = 0.490
base rate (share of 1s) = 0.438
```

Shuffled $k$-fold reports 85% accuracy on unpredictable labels. Every test row had its neighbours, with almost the same features and almost the same label, in the training set. The time-ordered versions report about 49%, which is no skill at all (always predicting "down" would score $1 - 0.438 = 56\%$ here, because this path happened to fall more often than it rose).

In this example most of the damage comes from shuffling; unshuffled and purged folds give similar numbers because only the rows at the fold boundaries leak. Purging matters more when labels are long relative to the folds, when there are many folds (as in CPCV), and in hyperparameter searches where a small boundary leak is enough to tip the choice toward the most flexible model.

### Example 3: Counting CPCV paths

With $N = 6$ groups and $k = 2$ test groups per split:

```python
from itertools import combinations
from math import comb

N, k = 6, 2
splits = list(combinations(range(N), k))       # which groups are tested in each split
print("number of splits:", len(splits), "=", comb(N, k))
print("paths:", comb(N - 1, k - 1))
# assemble paths: path p uses, for each group g, the p-th split in which g was tested
used = {g: [s for s, test in enumerate(splits) if g in test] for g in range(N)}
for p in range(comb(N - 1, k - 1)):
    print(f"path {p}: split used for groups 0..5 ->", [used[g][p] for g in range(N)])
```

```
number of splits: 15 = 15
paths: 5
path 0: split used for groups 0..5 -> [0, 0, 1, 2, 3, 4]
path 1: split used for groups 0..5 -> [1, 5, 5, 6, 7, 8]
path 2: split used for groups 0..5 -> [2, 6, 9, 9, 10, 11]
path 3: split used for groups 0..5 -> [3, 7, 10, 12, 12, 13]
path 4: split used for groups 0..5 -> [4, 8, 11, 13, 14, 14]
```

Split 0 tests groups (0, 1), split 1 tests (0, 2), and so on. Path 0 takes group 0's and group 1's predictions from split 0, group 2's from split 1, and so on through the list. Each path is a full out-of-sample history of six groups, and every split's test predictions are used exactly once across the five paths ($15 \times 2 = 30 = 5 \times 6$). Five paths give five Sharpe ratios, whose spread shows how much the result depends on which data trained the model.

## Problems

**Problem 1.** Ten labels start on days 0 to 9 with exit times $t_1 = (2, 5, 3, 6, 4, 8, 7, 9, 9, 9)$. The test fold is rows 3 and 4. Find $b^*$, the purged rows, and the training set with an embargo of 1 day.

**Problem 2.** Your features include a 60-day volatility and a 5-day reversal. Labels have exit times of at most 10 days. The sample has 3,000 days. Propose an embargo length and justify it.

**Problem 3.** For CPCV with $N = 10$ groups and $k = 2$: how many splits, how many backtest paths, and what fraction of the data is in each training set before purging? How do these change with $k = 3$?

**Problem 4.** A colleague reports that a gradient-boosting model reaches 0.58 accuracy with 5-fold shuffled CV, but 0.51 with purged CV and 0.50 in walk-forward. They argue the truth is "somewhere around 0.54". Respond.

**Problem 5.** Identify every leak in this workflow and fix it: (1) winsorize all features at the 1st and 99th percentiles of the full dataset; (2) run `GridSearchCV` with `cv=5` over `min_samples_leaf` in {1, 5, 50, 200}; (3) for the chosen model, set the number of boosting rounds by early stopping on a random 10% of the training rows.

## Solutions

**Solution 1.** $a = 3$, $b^* = \max(t_{1,3}, t_{1,4}) = \max(6, 4) = 6$. Purge training rows with $t_i \le 6$ and $t_{1,i} \ge 3$: row 0 ends at 2, kept; row 1 (1 to 5) purged; row 2 (2 to 3) purged; row 5 (5 to 8) purged; row 6 (6 to 7) purged; rows 7 to 9 start after day 6, not purged. Embargo of 1 day drops row 7. Training set: rows 0, 8, 9.

**Solution 2.** The embargo has to cover information that flows backward from the test period into features computed after it. The 60-day volatility computed on any of the 60 days after the test fold includes test-period returns, so a strict embargo is 60 days. The 5-day reversal only needs 5. A 60-day embargo costs $60/3{,}000 = 2\%$ of the data per fold, which is affordable, so use 60. (If it were not affordable, one could compromise at a shorter embargo, accepting some leak through the volatility feature, which is persistent but usually weakly related to the label's sign.)

**Solution 3.** Splits: $\binom{10}{2} = 45$. Paths: $\binom{9}{1} = 9$. Each training set has $N - k = 8$ of 10 groups, i.e. 80% before purging. With $k = 3$: $\binom{10}{3} = 120$ splits, $\binom{9}{2} = 36$ paths, 70% training data. More paths, but each model trains on less data and there are purge gaps around three test groups instead of two.

**Solution 4.** Averaging is wrong because the three numbers are not noisy estimates of the same thing. The shuffled CV number is biased upward by leakage (Step 1, Example 2), so it should be discarded, not averaged. Purged CV (0.51) and walk-forward (0.50) agree: the model has essentially no skill. Compare also with the base rate: if 51% of labels are in the majority class, 0.51 accuracy is exactly what a model that learned nothing would score. Before continuing, check what caused the 7-point gap; it indicates the model memorizes neighbouring rows, which means it is too flexible for the data.

**Solution 5.** (1) Full-sample percentiles use test-period data. Fix: compute the winsorization limits inside each training fold (a transformer in a `Pipeline`). (2) `cv=5` is unshuffled `KFold` for regression (and `StratifiedKFold` for classification), with no purging and no embargo, so boundary rows leak, and the leak favours small leaves like `min_samples_leaf=1`. Fix: pass `cv=list(purged_kfold(t1, 5, embargo))`. (3) A random 10% of rows as the early-stopping set has near-twins in the remaining 90%, so validation error keeps falling while the model fits leaked information and it runs too many rounds. Fix: use the last block of the training period as the validation set, with a purge gap and embargo between it and the rows used for fitting.
