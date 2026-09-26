---
title: "Tree Ensembles: Random Forests and Gradient Boosting"
order: 4
est_minutes: 35
---

## Theory

Lesson 3's linear models assume every feature pushes the forecast in one fixed direction, by one fixed amount, whatever else is going on. Markets rarely behave that way. Momentum can work in calm markets and reverse in turbulent ones. A value signal can matter only for small stocks. A linear model cannot represent "it depends", unless you guess the interaction in advance and build it as a feature. Tree ensembles find such effects on their own, which is why random forests and gradient boosting are the workhorses of ML on tabular financial data. This lesson builds them from a single split upward, and shows why their flexibility is a danger in the low signal-to-noise world of Lesson 1.

### Step 1: What a nonlinear effect looks like

Take two features: $x_0$, a momentum score, and $x_1$, a volatility z-score (how far current volatility is above its average, in standard deviations). Suppose the truth is: when $x_1 < 0$ (calm), tomorrow's expected return is $+0.25\,x_0$; when $x_1 > 0$ (turbulent), it is $-0.25\,x_0$.

Averaged over both regimes, momentum's linear effect is zero. A linear regression on $x_0$ and $x_1$ finds nothing, even though a trader who knew the rule could make money every day. This is an **interaction**: the effect of one feature depends on the value of another. A **threshold effect** (a feature matters only past some level) is the other common nonlinear pattern. Trees capture both naturally.

### Step 2: A decision tree

A **decision tree** predicts by asking a sequence of yes/no questions about the features. "Is $x_1 < 0$?" If yes, go left; then "Is $x_0 > 0.5$?", and so on. Each question is a **split**; each end point is a **leaf**. For regression, a leaf's prediction is simply the average label of the training rows that landed in it.

How does the tree choose a split? It tries every feature and every threshold, and picks the one that most reduces the **sum of squared errors** (SSE). Before the split, the SSE is $\sum_i (y_i - \bar{y})^2$ around the overall mean. After the split, each side is measured around its own mean:

$$\text{SSE}_{\text{split}} = \sum_{i \in L}(y_i - \bar{y}_L)^2 + \sum_{i \in R}(y_i - \bar{y}_R)^2$$

where $L$ and $R$ are the rows going left and right. The best split has the smallest $\text{SSE}_{\text{split}}$. The tree then repeats the process inside each side, and keeps going until a stopping rule fires. (For classification the idea is the same, with a measure of class mixing called **impurity**, such as the Gini index, in place of SSE.)

Example 1 does this by hand on six points.

### Step 3: Why a single tree is a bad model

Left alone, a tree keeps splitting until every leaf holds one training row. Its training error is then zero, and its predictions on new data are one noisy past observation each. In finance that is disastrous: Example 2 shows a fully grown tree with training $R^2$ of 1.00 and test $R^2$ of about $-1$.

Two settings control this:

- **`max_depth`**: the maximum number of questions from root to leaf.
- **`min_samples_leaf`**: the minimum number of training rows per leaf. A leaf averaging 100 labels is a much less noisy estimate than a leaf averaging one.

Even a restrained tree is unstable: change a few training rows and the first split can move, changing the whole tree below it. A statistician says the tree has **high variance**. The two ensemble methods below fix this in opposite ways.

### Step 4: Bagging and random forests

**Bagging** (bootstrap aggregating) trains many trees on different random resamples of the data and averages their predictions. A **bootstrap sample** draws $n$ rows from the $n$ training rows *with replacement*, so some rows appear twice and some not at all. On average a bootstrap sample contains about 63.2% of the distinct rows (Problem 6).

Averaging helps because the trees' errors partly cancel. If each of $B$ trees has prediction variance $\sigma^2$ and every pair of trees has correlation $\rho$, the variance of their average is

$$\text{Var}(\text{average}) = \rho\sigma^2 + \frac{(1-\rho)\sigma^2}{B}$$

Plug in $\sigma^2 = 1$, $\rho = 0.5$: 10 trees give $0.5 + 0.05 = 0.55$; 1,000 trees give $0.5005$. More trees help, but only down to the floor $\rho\sigma^2$. To lower the floor you must make the trees less alike.

A **random forest** does exactly that. At every split, each tree may only consider a random subset of the features (the `max_features` setting). A tree that cannot always grab the strongest feature is forced to find other structure, so the trees become less correlated and the average improves.

Lesson 2 adds a finance-specific twist. With overlapping labels, a bootstrap sample of 2,000 rows contains many near-copies of the same observation, so the trees end up alike ($\rho$ stays high). Setting each tree's sample size (`max_samples`) near the effective sample size $\sum_i \bar{u}_i$, and passing uniqueness as `sample_weight`, keeps the trees more diverse.

### Step 5: Gradient boosting

Boosting takes the opposite route. Instead of many deep, independent trees averaged together, it builds many **shallow** trees in sequence, each one correcting the mistakes of those before it.

1. Start with a constant prediction $F_0$, the mean of the labels.
2. Compute the **residuals** $y_i - F_0(x_i)$: what the current model gets wrong.
3. Fit a small tree (often depth 2 to 4) to the residuals.
4. Add a shrunken copy of it: $F_1(x) = F_0(x) + \eta\,\text{tree}_1(x)$, where $\eta$ is the **learning rate** (typically 0.01 to 0.1).
5. Repeat from step 2 for $M$ rounds.

Each tree is weak, but together they build a detailed function. The name comes from the fact that residuals are the negative gradient of the squared-error loss, so each round takes a small gradient-descent step (Optimization Methods), with trees as the steps. Other losses, such as log-loss for classification, work the same way with their own gradients.

The learning rate and the number of rounds trade off: a smaller $\eta$ needs more rounds but usually generalizes better. Boosting keeps reducing training error as rounds are added, so it will eventually fit noise. The standard defence is **early stopping**: watch the error on a validation set and stop when it stops improving. That validation set must respect time and overlap (Lesson 5), or early stopping will happily fit leaked information.

Example 3 runs two rounds of boosting by hand.

### Step 6: Settings that matter in finance

The defaults in most libraries are tuned for high signal-to-noise problems. For returns, lean hard toward simplicity:

- **Large leaves.** `min_samples_leaf` in the tens or hundreds, not 1. Each leaf should average enough labels for its mean to be more signal than noise.
- **Shallow trees for boosting**, a small learning rate, and early stopping on a purged validation set.
- **Feature subsampling** (`max_features` below 1) for forests, to decorrelate trees.
- **Sample weights** from Lesson 2, so crowded periods do not dominate.

Two limitations to remember. Trees **cannot extrapolate**: a leaf predicts an average of training labels, so a feature value far outside the training range gets the prediction of the edge leaf. And trees split on thresholds, so a smooth linear effect is approximated by a staircase that needs many splits (and much data) to get right. If the true effect is linear, Lesson 3's models will beat a forest.

### Step 7: How a desk uses this

Gradient-boosted trees (the popular libraries are XGBoost, LightGBM and CatBoost, plus scikit-learn's `HistGradientBoostingRegressor`) are the default model for tabular prediction at many quant shops: cross-sectional stock ranking, short-horizon signals built from order-book features, default prediction in credit. Random forests are common as a robust baseline and for feature importance studies (Lesson 6). The usual workflow is to fit a regularized linear model first, then a tree ensemble, and accept the ensemble only if it beats the linear model out-of-sample by a margin that survives costs. On many return-prediction problems it does not.

## Examples

### Example 1: Choosing a split by hand

Six days, with a volatility z-score $x$ and the next day's return $y$ in percent:

| $x$ | −1.2 | −0.8 | −0.3 | 0.4 | 0.9 | 1.5 |
|---|---|---|---|---|---|---|
| $y$ | 0.4 | 0.2 | 0.3 | −0.5 | −0.1 | −0.6 |

The overall mean is $-0.3/6 = -0.05$. The SSE around it is $0.45^2 + 0.25^2 + 0.35^2 + 0.45^2 + 0.05^2 + 0.55^2 = 0.895$.

Split between −0.3 and 0.4 (the question "is $x < 0.05$?"). The left side $\{0.4, 0.2, 0.3\}$ has mean 0.3 and SSE $0.01 + 0.01 + 0 = 0.02$. The right side $\{-0.5, -0.1, -0.6\}$ has mean $-0.4$ and SSE $0.01 + 0.09 + 0.04 = 0.14$. Total: $0.16$, a reduction of $0.735$.

Compare the split between 0.4 and 0.9. Left: $\{0.4, 0.2, 0.3, -0.5\}$, mean 0.1, SSE $0.09 + 0.01 + 0.04 + 0.36 = 0.50$. Right: $\{-0.1, -0.6\}$, mean $-0.35$, SSE $0.0625 + 0.0625 = 0.125$. Total: $0.625$.

Checking all five possible thresholds gives totals 0.652, 0.5275, 0.16, 0.625, 0.532, so the tree splits at $x < 0.05$ and predicts $+0.3\%$ on calm days and $-0.4\%$ on turbulent ones.

![Six points of next-day return vs volatility z-score, split at x = 0.05 into a flat +0.3% prediction on the calm side and −0.4% on the turbulent side](/diagrams/stage-5/machine-learning-for-trading/04-tree-split.svg)

### Example 2: Linear model, tree and ensembles on a regime-dependent signal

We simulate Step 1's rule on 8,000 days with 10 features: $x_0$ (momentum), $x_1$ (volatility z-score) and eight useless ones. Train on the first 5,000 days, test on the last 3,000.

```python
import numpy as np
from sklearn.linear_model import RidgeCV
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.metrics import r2_score

rng = np.random.default_rng(4)
n, k = 8000, 10
X = rng.normal(size=(n, k))
# x0 = momentum, x1 = volatility z-score, x2..x9 = useless.
# Momentum pays in calm markets (x1 < 0) and reverses in turbulent ones (x1 > 0).
y = 0.25 * X[:, 0] * np.where(X[:, 1] < 0, 1, -1) + rng.normal(size=n)

Xtr, Xte, ytr, yte = X[:5000], X[5000:], y[:5000], y[5000:]
models = {
    "Ridge":         RidgeCV(alphas=np.logspace(-2, 3, 20)),
    "Deep tree":     DecisionTreeRegressor(random_state=0),
    "Random forest": RandomForestRegressor(n_estimators=300, min_samples_leaf=50,
                                           max_features=0.5, random_state=0),
    "Boosting":      HistGradientBoostingRegressor(learning_rate=0.05, max_iter=200,
                                                   max_depth=3, min_samples_leaf=50,
                                                   random_state=0),
}
for name, m in models.items():
    m.fit(Xtr, ytr)
    print(f"{name:<14} train R2={r2_score(ytr, m.predict(Xtr)):7.4f}  "
          f"test R2={r2_score(yte, m.predict(Xte)):7.4f}")
true = 0.25 * Xte[:, 0] * np.where(Xte[:, 1] < 0, 1, -1)
print(f"true model     test R2={r2_score(yte, true):7.4f}")
```

```
Ridge          train R2= 0.0009  test R2=-0.0005
Deep tree      train R2= 1.0000  test R2=-0.9859
Random forest  train R2= 0.1104  test R2= 0.0160
Boosting       train R2= 0.1011  test R2= 0.0185
true model     test R2= 0.0476
```

Three lessons in one table. Ridge finds nothing: the interaction is invisible to a linear model. The unrestricted tree memorizes the training set and is catastrophic out-of-sample. The forest and boosting, both with large leaves, recover a real share of the signal, about a third to 40% of the true model's $R^2$. Notice their training $R^2$ (about 0.10 to 0.11) is still more than double the true ceiling of about 0.05: even restrained ensembles fit some noise.

### Example 3: Two rounds of boosting by hand

Four points: $x = (1, 2, 3, 4)$, $y = (0.2, 0.4, 1.0, 1.4)$. Use stumps (depth-1 trees) and learning rate $\eta = 0.5$.

**Start.** $F_0 = $ mean $= 0.75$. Residuals: $(-0.55, -0.35, 0.25, 0.65)$. SSE $= 0.91$.

**Round 1.** The best stump on the residuals splits between $x = 2$ and $x = 3$: left mean $-0.45$, right mean $0.45$ (SSE of the fit 0.10; splitting after $x = 1$ or $x = 3$ gives 0.507 or 0.347). Update: left points get $0.75 + 0.5 \times (-0.45) = 0.525$, right points $0.75 + 0.5 \times 0.45 = 0.975$. New residuals: $(-0.325, -0.125, 0.025, 0.425)$, SSE $= 0.3025$.

**Round 2.** Now the best stump splits between $x = 3$ and $x = 4$: left mean $(-0.325 - 0.125 + 0.025)/3 = -0.1417$, right mean $0.425$. Update: the first three points move by $0.5 \times (-0.1417) = -0.0708$, the last by $0.5 \times 0.425 = 0.2125$. Predictions: $(0.4542, 0.4542, 0.9042, 1.1875)$, SSE $= 0.1219$.

Each round attacks whatever is currently worst. Round 2 chose a different split from round 1 because, after round 1, the largest error was on the last point. With enough rounds boosting would fit these four points exactly, noise included, which is why early stopping matters.

## Problems

**Problem 1.** Five observations: $x = (1, 2, 3, 4, 5)$, $y = (1, 1, 2, 5, 6)$. Compute the SSE before splitting, and the total SSE for the splits "$x \le 2$" and "$x \le 3$". Which does the tree choose?

**Problem 2.** Each tree in a forest has prediction variance $\sigma^2 = 1$. Compute the variance of the forest average with (a) $\rho = 0.6$, $B = 100$; (b) $\rho = 0.2$, $B = 100$; (c) $\rho = 0.2$, $B = 10{,}000$. What does this say about adding trees versus lowering `max_features`?

**Problem 3.** A boosting model currently predicts $F = 0.40$ for some row. The next tree puts that row in a leaf whose mean residual is $0.80$. What is the new prediction with $\eta = 0.1$? Why do practitioners prefer $\eta = 0.05$ with 400 rounds over $\eta = 0.5$ with 40 rounds?

**Problem 4.** A forest is trained on a valuation feature that ranged from −2 to +2 standard deviations in the training period. In a bubble, the feature reaches +5. What does the forest predict, and how does this differ from a linear model? Is either behaviour obviously right?

**Problem 5.** A researcher trains a random forest with `min_samples_leaf=1` and default bootstrap settings on 2,000 daily rows with 20-day overlapping labels. Give two reasons this is a bad configuration, citing Lesson 1 and Lesson 2.

**Problem 6.** Show that the probability that a given row is *not* chosen in a bootstrap sample of size $n$ from $n$ rows is $(1 - 1/n)^n$, and evaluate it for $n = 10$ and $n = 1{,}000$. What fraction of distinct rows does a large bootstrap sample contain?

## Solutions

**Solution 1.** Mean $= 15/5 = 3$; SSE $= 4 + 4 + 1 + 4 + 9 = 22$. Split $x \le 2$: left $\{1, 1\}$ mean 1, SSE 0; right $\{2, 5, 6\}$ mean $13/3 \approx 4.333$, SSE $= 2.333^2 + 0.667^2 + 1.667^2 = 5.444 + 0.444 + 2.778 = 8.667$. Total 8.667. Split $x \le 3$: left $\{1, 1, 2\}$ mean $4/3$, SSE $= 0.111 + 0.111 + 0.444 = 0.667$; right $\{5, 6\}$ mean 5.5, SSE $0.25 + 0.25 = 0.5$. Total 1.167. The tree chooses $x \le 3$.

**Solution 2.** $\rho\sigma^2 + (1 - \rho)\sigma^2/B$. (a) $0.6 + 0.4/100 = 0.604$. (b) $0.2 + 0.8/100 = 0.208$. (c) $0.2 + 0.8/10{,}000 = 0.20008$. Past a few hundred trees, adding more barely helps: the variance is stuck at the floor $\rho\sigma^2$. Lowering the correlation between trees (smaller `max_features`, smaller `max_samples`) moves the floor itself, which matters far more. The limit is that trees restricted too much become individually worse (their $\sigma^2$ and bias rise), so `max_features` is tuned, not minimized.

**Solution 3.** $0.40 + 0.1 \times 0.80 = 0.48$. A small learning rate means each tree only nudges the model, so no single tree's noise-fitting has a big effect, and later trees can correct earlier ones. The model approaches the fit gradually, which also gives early stopping a fine-grained choice of where to stop. With $\eta = 0.5$ each tree makes a large jump, and the model overshoots into fitting noise within a few rounds.

**Solution 4.** The forest predicts whatever the leaves covering the highest training values predict, i.e. its prediction at +5 is the same as at roughly +2: it is flat beyond the training range. A linear model extrapolates the slope, predicting an effect 2.5 times larger than at +2. Neither is obviously right. The linear model may produce an extreme forecast from a relationship never tested at that level; the forest silently assumes nothing changes beyond the data. The practical response is to monitor features that move outside their training range (Lesson 9) and to cap or winsorize features (Financial Data Engineering) so that extreme values do not produce extreme positions.

**Solution 5.** (1) Leaves of one row are single noisy labels: with the low signal-to-noise of Lesson 1, each tree memorizes noise, and the forest average only partly cancels it. Use leaves of tens to hundreds of rows. (2) The 2,000 overlapping labels carry roughly the information of $2{,}000/20 = 100$ independent ones. Bootstrap samples of 2,000 rows are therefore full of near-duplicates, the trees are highly correlated, and the averaging barely reduces variance. Use `max_samples` near the effective sample size and uniqueness weights (Lesson 2). A third reason: any validation of this model must use purged cross-validation (Lesson 5), because a deep tree trained on day $t$'s label can "recall" day $t+1$'s nearly identical label.

**Solution 6.** Each of the $n$ draws misses the given row with probability $1 - 1/n$, and draws are independent, so it is missed entirely with probability $(1 - 1/n)^n$. For $n = 10$: $0.9^{10} \approx 0.349$. For $n = 1{,}000$: $0.999^{1000} \approx 0.368$. As $n$ grows this tends to $e^{-1} \approx 0.368$, so a large bootstrap sample contains about $1 - 0.368 = 63.2\%$ of the distinct rows. The unused 36.8% are called **out-of-bag** rows and can be used to score each tree, but with overlapping labels the out-of-bag rows have near-twins in the sample, so out-of-bag scores are inflated, just like shuffled cross-validation (Lesson 5).
