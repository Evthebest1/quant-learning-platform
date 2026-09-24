---
title: "Feature Importance Done Carefully"
order: 6
est_minutes: 33
---

## Theory

A tree ensemble (Lesson 4) is a black box of hundreds of trees. Before trusting it with capital, you want to know what it is actually using. Is its forecast driven by the momentum feature you designed, or by a data artefact? Does it rely on one fragile input? Feature importance answers these questions, and it is also a research tool in its own right: studying which features matter, under honest cross-validation, is much less prone to overfitting than repeatedly backtesting strategy variants (Overfitting and Multiple Testing, Backtesting & Strategy Evaluation). This lesson covers the three families of methods, the traps in each, and the one trap they all share: correlated features.

### Step 1: What "importance" can mean

Two different questions hide behind the word:

- **Global importance:** across all predictions, how much does the model rely on feature $j$? This is what you use in research: which signals carry information?
- **Local importance (attribution):** for *this one* prediction (today, this stock), how much did each feature push the forecast up or down? This is what a portfolio manager asks when the model suddenly wants to sell.

Mean decrease impurity and permutation importance answer the global question. Shapley values answer the local one, and can be averaged to answer the global one.

### Step 2: Mean decrease impurity (MDI)

Recall from Lesson 4 that every split in a tree reduces the SSE (or, for classification, the impurity). **Mean decrease impurity** adds up, for each feature, the reductions from all splits that used it, weighted by how many training rows passed through the split, and averages across trees. scikit-learn reports it as `feature_importances_`, normalized to sum to 1.

MDI is free (it is computed during training) but has two serious flaws:

1. **It is in-sample.** It measures how much the feature helped fit the *training* data, including the noise. A feature the model used to memorize noise still collects credit.
2. **It favours features with many possible split points.** A continuous feature offers thousands of thresholds to try; a binary feature offers one. With many tries, a pure-noise continuous feature will find some split that reduces training impurity a little, every time. In Example 2, four noise features collect nearly a quarter of the total MDI.

MDI never goes negative, so it cannot tell you that a feature is useless: every feature gets a share of a total fixed at 1.

### Step 3: Permutation importance (MDA)

**Permutation importance**, also called **mean decrease accuracy** (MDA), asks a direct question: if this feature's values were scrambled, how much worse would the model predict *on data it has not seen*?

1. Fit the model on the training fold.
2. Score it on the test fold (for example with log-loss). Call this the baseline.
3. Randomly shuffle column $j$ of the test features, breaking its link to the label while keeping its distribution. Score again.
4. Importance of $j$ = score with $j$ shuffled minus baseline (for a loss, an increase means the feature mattered).
5. Repeat the shuffle several times and average; repeat over folds.

Because it is measured out-of-sample, a noise feature scores close to zero, sometimes slightly negative (shuffling a useless feature can improve the score by luck). A clearly negative importance is a useful signal that the model is overfitting on that feature. The test fold must come from purged cross-validation (Lesson 5); on a leaky fold, permutation importance measures how well a feature helps memorize neighbours.

Use a probabilistic score like **log-loss** rather than accuracy when you can. Accuracy only changes when a shuffle flips a prediction across 0.5, so it is a coarse, noisy measure of a weak signal.

### Step 4: The substitution effect

Suppose features A and A_twin are 95% correlated. Shuffle A alone: the model still has A_twin, which carries almost the same information, so performance barely drops, and A looks unimportant. The same happens to A_twin. Both can look weak even though removing the pair would cripple the model. This is the **substitution effect**, the importance-side version of the lasso picking one twin arbitrarily (Lesson 3, Example 3).

MDI suffers too, differently: the trees split on A in some places and A_twin in others, so the credit is divided between them, and each looks half as important as the underlying signal.

Two fixes:

- **Group permutation.** Cluster correlated features (for example, group any pair with absolute correlation above 0.7) and shuffle each cluster together, using the same row shuffle for all columns in it. The cluster's importance is then the importance of the underlying information. In Example 2, permuting A and A_twin together costs about twice as much as the two separate importances added up.
- **Single-feature importance.** Fit a model on each feature alone and score it out-of-sample. No substitution is possible, but interactions are missed.

### Step 5: Shapley values

Local attribution needs a fair way to split one prediction among the features. **Shapley values** come from cooperative game theory, where they split a team's payoff among players according to each player's average contribution.

Define $v(S)$ as the model's prediction when only the features in set $S$ are "known" (in practice, the other features are replaced by values from a background dataset and averaged over). The empty set gives $v(\varnothing)$, the average prediction. Feature $j$'s marginal contribution to a coalition $S$ is $v(S \cup \{j\}) - v(S)$. The Shapley value of $j$ averages this contribution over every order in which features could be added. With two features, there are two orders:

$$\phi_1 = \tfrac{1}{2}\big[v(\{1\}) - v(\varnothing)\big] + \tfrac{1}{2}\big[v(\{1,2\}) - v(\{2\})\big]$$

The key property is **additivity**: the Shapley values always add up to the prediction minus the average prediction,

$$\sum_j \phi_j = f(x) - v(\varnothing)$$

so they give a complete, signed breakdown: "the model predicts $+0.45\%$ above its average: $+0.60$ from momentum, $-0.15$ from volatility." For a linear model with independent features the answer is simply $\phi_j = \beta_j(x_j - \bar{x}_j)$ (Example 3). For tree models, the SHAP library computes exact Shapley values quickly with an algorithm called TreeSHAP. Averaging $|\phi_j|$ over many predictions gives a global importance.

Shapley values inherit the substitution problem: with correlated features, how credit is split between twins depends on how "unknown" features are filled in, and neither answer is uniquely right. And like MDI, if you compute them on training data they describe what the model learned, noise included, not what is truly predictive.

### Step 6: How a desk uses importance

- **Research before backtesting.** Compute permutation importance under purged CV for all candidate features. Drop features that are consistently near zero or negative. Only then build and backtest a strategy, so the number of strategy variants tried stays small.
- **Stability over folds.** A feature that is important in one fold and useless in the next is not a reliable signal. Report the mean and the spread across folds, and prefer features whose importance is consistently positive.
- **Sanity checks.** Add a few pure-noise columns on purpose. Any real feature should beat them clearly; if many "signals" rank alongside the noise, they are noise.
- **Explaining trades.** Shapley values on live predictions let a risk manager see why the model wants a position, and catch a broken data feed (one feature suddenly dominating) quickly.

Importance explains the *model*, not the market. A feature can be important because it carries real information, or because it proxies a leak, such as a timestamp that happens to identify a period with an unusual label mix.

## Examples

### Example 1: Shapley values by hand

A model with two features has these coalition values (predictions in basis points of expected return):

- $v(\varnothing) = 0$ (average prediction),
- $v(\{1\}) = 6$ (only feature 1 known),
- $v(\{2\}) = 2$ (only feature 2 known),
- $v(\{1, 2\}) = 10$ (the actual prediction).

Order "1 then 2": feature 1 adds $6 - 0 = 6$; feature 2 adds $10 - 6 = 4$. Order "2 then 1": feature 2 adds $2 - 0 = 2$; feature 1 adds $10 - 2 = 8$. Averaging:

$$\phi_1 = \tfrac{1}{2}(6 + 8) = 7, \qquad \phi_2 = \tfrac{1}{2}(4 + 2) = 3$$

Check additivity: $7 + 3 = 10 = v(\{1,2\}) - v(\varnothing)$. The two features add more together (10) than separately ($6 + 2 = 8$): that extra 2 is an interaction, and Shapley splits it equally between them.

### Example 2: MDI versus permutation, with a correlated twin

Two real signals, A (stronger) and B (weaker); A_twin, a near-copy of A (correlation about 0.96); and four pure-noise features. A forest is trained on the first 4,000 rows; permutation importance uses the last 2,000.

```python
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import log_loss

rng = np.random.default_rng(1)
n = 6000
sig_a = rng.normal(size=n)                     # real signal A
sig_b = rng.normal(size=n)                     # real signal B (weaker)
X = np.column_stack([
    sig_a,
    sig_a + 0.3 * rng.normal(size=n),          # A_twin: a near-copy of A
    sig_b,
    rng.normal(size=(n, 4)),                   # four pure-noise features
])
names = ["A", "A_twin", "B", "noise1", "noise2", "noise3", "noise4"]
y = (0.4 * sig_a + 0.2 * sig_b + rng.normal(size=n) > 0).astype(int)

Xtr, Xte, ytr, yte = X[:4000], X[4000:], y[:4000], y[4000:]
rf = RandomForestClassifier(n_estimators=300, min_samples_leaf=50,
                            max_features=3, random_state=0).fit(Xtr, ytr)
perm = permutation_importance(rf, Xte, yte, scoring="neg_log_loss",
                              n_repeats=10, random_state=0)
print("feature   MDI    permutation (log-loss increase)")
for i, nm in enumerate(names):
    print(f"{nm:<8} {rf.feature_importances_[i]:.3f}   {perm.importances_mean[i]:+.4f}")

# permute A and A_twin together (same shuffle for both columns)
base = log_loss(yte, rf.predict_proba(Xte)[:, 1])
Xp = Xte.copy()
order = rng.permutation(len(Xte))
Xp[:, [0, 1]] = Xte[order][:, [0, 1]]
print(f"A + A_twin permuted together: {log_loss(yte, rf.predict_proba(Xp)[:, 1]) - base:+.4f}")
```

```
feature   MDI    permutation (log-loss increase)
A        0.339   +0.0290
A_twin   0.268   +0.0116
B        0.165   +0.0176
noise1   0.062   -0.0019
noise2   0.055   +0.0001
noise3   0.048   -0.0001
noise4   0.063   -0.0011
A + A_twin permuted together: +0.0805
```

Three things to read off. First, MDI gives the four noise features 0.228 of the total, and ranks A_twin (a noisier copy of A) well above B, a genuinely independent signal. Second, permutation importance on test data puts all noise features at essentially zero (three slightly negative), which is the honest answer. Third, substitution: shuffling A alone costs 0.029, A_twin alone 0.012, but shuffling both together costs 0.081, about twice the sum. Judged feature by feature, the A signal looks less than half as important as it really is.

### Example 3: Shapley values for a linear model

A linear model predicts next-week return (in percent) as $f(x) = 0.02 + 0.5\,x_{\text{mom}} - 0.3\,x_{\text{vol}}$, with standardized features of mean zero, so the average prediction is 0.02. Today $x_{\text{mom}} = 1.2$ and $x_{\text{vol}} = 0.5$.

With independent features, each Shapley value is the coefficient times the feature's deviation from its mean:

$$\phi_{\text{mom}} = 0.5 \times 1.2 = 0.60, \qquad \phi_{\text{vol}} = -0.3 \times 0.5 = -0.15$$

The prediction is $0.02 + 0.60 - 0.15 = 0.47$, and $0.60 - 0.15 = 0.45 = 0.47 - 0.02$, confirming additivity. The breakdown reads: strong momentum pushes the forecast up by 0.60 points; above-average volatility pulls it down by 0.15. For a tree ensemble the numbers come from TreeSHAP rather than a formula, but the reading is identical.

## Problems

**Problem 1.** Coalition values: $v(\varnothing) = 1$, $v(\{1\}) = 4$, $v(\{2\}) = 3$, $v(\{1,2\}) = 5$. Compute both Shapley values and check additivity. Is the interaction between the features positive or negative?

**Problem 2.** Baseline test log-loss is 0.6900. After shuffling each feature: momentum 0.6950, value 0.6915, size 0.6893, day-of-week 0.6901. Rank the features, and say what you would conclude about size.

**Problem 3.** A model uses 10-day and 12-day momentum. Permutation importance gives each about 0.0005, far below the other features, but a model refitted without both loses much of its performance. Explain, and describe a better importance calculation.

**Problem 4.** Explain why MDI can rank a pure-noise continuous feature above a genuinely useful binary feature (for example "earnings announced this week").

**Problem 5.** A feature's permutation importance across five purged CV folds is $+0.004, +0.006, -0.001, +0.005, +0.003$. Another's is $+0.015, -0.004, -0.003, +0.012, -0.005$. Compute each mean. Which would you keep, and why?

**Problem 6.** A model's highest-importance feature turns out to be "row number" (the position of the row in the dataset). What is probably going on?

## Solutions

**Solution 1.** Order 1 then 2: feature 1 adds $4 - 1 = 3$, feature 2 adds $5 - 4 = 1$. Order 2 then 1: feature 2 adds $3 - 1 = 2$, feature 1 adds $5 - 3 = 2$. $\phi_1 = (3 + 2)/2 = 2.5$, $\phi_2 = (1 + 2)/2 = 1.5$. Sum $= 4 = 5 - 1$. Alone, the features add $3 + 2 = 5$; together only 4. The interaction is negative ($-1$): the features partly carry the same information, so knowing both is worth less than the sum of knowing each.

**Solution 2.** Increases in log-loss: momentum $+0.0050$, value $+0.0015$, day-of-week $+0.0001$, size $-0.0007$. Ranking: momentum, value, then day-of-week (effectively zero), then size. Size's negative importance means the model scored better with size scrambled: the model's use of size is fitting noise and hurting out-of-sample. Check across folds; if it is consistently at or below zero, drop it. (One fold's numbers this small could be chance, so rely on several folds and repeats before concluding.)

**Solution 3.** Substitution effect: the two momentum features are highly correlated, so when either is shuffled the model falls back on the other, and each looks unimportant on its own. The information they share is important, as the refit shows. Better: cluster the two (and any other highly correlated features) and permute each cluster jointly with one shared row shuffle, reporting cluster importances; or compute single-feature importance for each.

**Solution 4.** MDI is computed on the training data and rewards any impurity reduction. A continuous noise feature offers thousands of candidate thresholds at every node, and by chance some threshold always reduces training impurity a little, so it gets chosen repeatedly and accumulates credit. The binary feature has only one possible split per node, so it can only be chosen where it genuinely helps (or by chance at that one threshold). With enough nodes, the noise feature's many small, spurious gains can exceed the binary feature's genuine ones. Permutation importance on held-out data does not have this bias.

**Solution 5.** First: $(0.004 + 0.006 - 0.001 + 0.005 + 0.003)/5 = 0.017/5 = 0.0034$. Second: $(0.015 - 0.004 - 0.003 + 0.012 - 0.005)/5 = 0.015/5 = 0.0030$. The means are similar, but the first is positive in four of five folds with small spread, while the second is large in two folds and negative in three. Keep the first: it is a consistent, if small, contributor. The second looks like a feature that works only in certain periods (or fits noise in them); it deserves investigation (is it regime-dependent?) before being trusted.

**Solution 6.** Row number encodes time. The model is using it to identify periods, for example "rows after 1,500 had mostly +1 labels". That can only work in-sample or with leaky folds: in a purged, time-ordered test fold, the test rows' numbers fall in a stretch the training data never covered (beyond its range, in walk-forward), so the tree can only apply the label mix of some other period, and cannot extrapolate (Lesson 4). Most likely the importance was computed with MDI or on shuffled CV, and the model is memorizing the label mix of each period. Remove the feature, and recheck the CV scheme. More generally, any feature that identifies time (a date, a counter, a slowly trending level) can act as a leak channel.
