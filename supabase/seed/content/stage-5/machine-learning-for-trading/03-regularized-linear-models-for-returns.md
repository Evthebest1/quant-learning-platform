---
title: "Regularized Linear Models for Returns"
order: 3
est_minutes: 32
---

## Theory

Before reaching for trees or neural networks, most quant desks try a linear model. Linear models are fast, stable, easy to interpret, and in the low signal-to-noise world of Lesson 1 they are often very hard to beat. The catch is that a desk rarely has two or three features. It has dozens or hundreds of candidate signals, most of them useless, and plain least squares falls apart in that setting. This lesson takes the ridge and lasso regressions you derived in Least Squares and Regularization (Optimization Methods) and turns them into a practical tool for return prediction, adding the elastic net and the conventions scikit-learn uses.

### Step 1: The setting: many weak candidate features

A typical research setup: each row is one day (or one stock on one day), the target $y$ is a forward return or a label from Lesson 2, and the columns of $X$ are candidate features. Momentum over several windows, reversal, volatility, volume changes, valuation ratios, analyst revisions: it is easy to reach 100 columns. Researchers call this pile of candidate signals the **factor zoo**.

Two facts about the zoo matter. Most of its members have no real predictive power, and the ones that do are weak (correlations of a few hundredths). You do not know in advance which is which.

### Step 2: Why plain least squares fails here

Ordinary least squares (OLS) fits every coefficient as if every feature mattered. Each coefficient absorbs some noise. With $k$ features and $n$ training rows, there is a clean result for the case where the features are random and normally distributed: the expected squared prediction error of OLS on new data is

$$\text{test MSE} \approx \sigma^2\left(1 + \frac{k}{n - k - 1}\right)$$

where $\sigma^2$ is the variance of the unpredictable noise. The term $k/(n - k - 1)$ is pure estimation error. Plug in numbers: $k = 100$ features and $n = 500$ days give $100/399 \approx 0.25$. estimation error adds about 25% of the noise variance to every prediction's squared error, while the best achievable improvement from a realistic signal is a few percent of variance. The estimation error swamps the signal, so the out-of-sample $R^2$ is negative. Example 2 shows exactly this.

The cure is to accept some **bias** (coefficients pulled toward zero) in exchange for much lower **variance** (coefficients that do not chase noise). That is regularization.

### Step 3: Ridge and lasso, briefly

You already derived both in Optimization Methods. As a recap, with a penalty strength $\lambda \ge 0$:

- **Ridge** minimizes $\|y - X\beta\|^2 + \lambda\|\beta\|^2$. It shrinks every coefficient proportionally toward zero, never exactly to zero. With one standardized feature the slope is $S_{xy}/(S_{xx} + \lambda)$.
- **Lasso** minimizes $\|y - X\beta\|^2 + \lambda\sum_j|\beta_j|$. It subtracts a fixed amount from each coefficient and stops at zero, so weak features are dropped entirely. That makes it a **feature selector**.

What each one assumes about the world differs. Ridge implicitly believes "many features each matter a little". Lasso believes "a few features matter and the rest are zero". In the factor zoo, the truth is somewhere in between, which motivates Step 5.

### Step 4: Standardize first, and know the library's conventions

The penalty treats all coefficients alike, so the features must be on comparable scales. A feature measured in basis points has a coefficient 10,000 times smaller than the same feature measured as a fraction, and the penalty would barely touch it. So always **standardize**: subtract each feature's mean and divide by its standard deviation, using statistics computed on the **training data only** (computing them on the full sample leaks test information into training).

scikit-learn uses a parameter called `alpha` instead of $\lambda$, and scales the objectives differently:

- `Ridge(alpha)` minimizes $\|y - X\beta\|^2 + \alpha\|\beta\|^2$, so `alpha` equals $\lambda$.
- `Lasso(alpha)` minimizes $\frac{1}{2n}\|y - X\beta\|^2 + \alpha\sum_j|\beta_j|$. Multiplying through by $2n$ shows `alpha` corresponds to $\lambda = 2n\alpha$.

Why care? Because a lasso `alpha` chosen on 500 rows means a different $\lambda$ on 5,000 rows. With the $\frac{1}{2n}$ scaling, a single standardized feature with OLS slope $\hat\beta$ has lasso solution

$$\hat\beta_{\text{lasso}} = \operatorname{sign}(\hat\beta)\max(|\hat\beta| - \alpha,\ 0)$$

This is called **soft thresholding**: `alpha` is literally the size of the smallest coefficient the lasso will keep.

### Step 5: The elastic net

Lasso has a known weakness with **correlated features**. Suppose you include 10-day and 12-day momentum. They carry nearly the same information. The lasso tends to keep one and zero out the other, and which one it keeps can flip from one training window to the next. The coefficients look unstable even though the combined signal is stable. Ridge handles this gracefully by spreading weight over the group, but never removes anything.

The **elastic net** uses both penalties. In scikit-learn's form, with a mixing parameter $\rho$ (`l1_ratio`) between 0 and 1:

$$\min_\beta\ \frac{1}{2n}\|y - X\beta\|^2 + \alpha\rho\sum_j|\beta_j| + \frac{\alpha(1-\rho)}{2}\sum_j\beta_j^2$$

$\rho = 1$ is the lasso, $\rho = 0$ is ridge. With one standardized feature the solution is soft thresholding followed by proportional shrinkage:

$$\hat\beta_{\text{EN}} = \frac{\operatorname{sign}(\hat\beta)\max(|\hat\beta| - \alpha\rho,\ 0)}{1 + \alpha(1-\rho)}$$

In practice, the elastic net drops useless features like the lasso but keeps groups of correlated useful features together like ridge. It is a sensible default for the factor zoo.

### Step 6: Choosing the penalty strength

`alpha` (and `l1_ratio` for the elastic net) are **hyperparameters**: settings chosen before fitting, not learned from the data by the fit itself. The standard approach is cross-validation over a grid of values, which scikit-learn automates with `RidgeCV`, `LassoCV` and `ElasticNetCV`. Their default cross-validation shuffles nothing but also ignores time structure and label overlap. That is acceptable for the independent synthetic data in this lesson; with real overlapping labels you must use purged cross-validation, the subject of Lesson 5.

A useful habit is to look at the **regularization path**: the coefficients as a function of `alpha`, from very large (all zero) down to zero (OLS). Features that enter early and stay are robust. Features that flicker in and out are noise or members of a correlated group.

### Step 7: How a desk uses this

Regularized linear models appear all over quant research:

- **Signal combination.** Combine 50 alpha signals into one forecast with ridge, so weights are stable and not driven by a lucky backtest period.
- **Factor selection.** Use the lasso or elastic net to find which characteristics matter for a universe of stocks, then study the survivors more carefully.
- **Robustness checks.** Refit on rolling windows and check whether coefficients keep their sign. A coefficient that flips sign every year is not a signal.

One caution: the lasso's selections are not proof. On weak, noisy data it will keep some useless features and drop some real ones, as Example 2 shows. Treat selection as a hypothesis to test, not a discovery.

## Examples

### Example 1: The four estimators on one feature

Take four observations of one standardized feature, $x = (1, -1, 1, -1)$ and $y = (0.3, -0.1, 0.2, 0.0)$, with no intercept. Here $\sum x_i^2 = 4 = n$ and $\sum x_iy_i = 0.3 + 0.1 + 0.2 + 0 = 0.6$.

- OLS: $\hat\beta = 0.6/4 = 0.15$.
- Ridge with `alpha` 4: $0.6/(4 + 4) = 0.075$. Half the OLS slope.
- Lasso with `alpha` 0.05: $\max(0.15 - 0.05, 0) = 0.10$. A fixed amount subtracted.
- Elastic net with `alpha` 0.1 and `l1_ratio` 0.5: soft-threshold by $0.1 \times 0.5 = 0.05$ to get 0.10, then divide by $1 + 0.1 \times 0.5 = 1.05$, giving $0.0952$.

```python
import numpy as np
from sklearn.linear_model import LinearRegression, Ridge, Lasso, ElasticNet

x = np.array([[1.0], [-1.0], [1.0], [-1.0]])
y = np.array([0.3, -0.1, 0.2, 0.0])
for name, m in [("OLS", LinearRegression(fit_intercept=False)),
                ("Ridge a=4", Ridge(alpha=4.0, fit_intercept=False)),
                ("Lasso a=0.05", Lasso(alpha=0.05, fit_intercept=False)),
                ("EN a=0.1 r=0.5", ElasticNet(alpha=0.1, l1_ratio=0.5, fit_intercept=False))]:
    print(f"{name:<15} beta = {m.fit(x, y).coef_[0]:.4f}")
```

```
OLS             beta = 0.1500
Ridge a=4       beta = 0.0750
Lasso a=0.05    beta = 0.1000
EN a=0.1 r=0.5  beta = 0.0952
```

The library agrees with the hand formulas, confirming the scaling conventions in Step 4.

### Example 2: 100 features, 5 real signals

We simulate 1,000 days with 100 standardized features. Only the first five matter, with small coefficients; the other 95 are noise. We train on the first 500 days, test on the last 500, and let each regularized model pick its penalty by 5-fold cross-validation on the training set.

```python
import numpy as np
from sklearn.linear_model import LinearRegression, RidgeCV, LassoCV, ElasticNetCV
from sklearn.metrics import r2_score

rng = np.random.default_rng(3)
n, k = 1000, 100
X = rng.normal(size=(n, k))
beta_true = np.zeros(k)
beta_true[:5] = [0.15, -0.12, 0.10, 0.08, -0.06]   # 5 real signals, 95 useless
y = X @ beta_true + rng.normal(size=n)

Xtr, Xte, ytr, yte = X[:500], X[500:], y[:500], y[500:]
models = {
    "OLS":        LinearRegression(),
    "Ridge":      RidgeCV(alphas=np.logspace(0, 4, 30)),
    "Lasso":      LassoCV(cv=5),
    "ElasticNet": ElasticNetCV(l1_ratio=0.5, cv=5),
}
for name, m in models.items():
    m.fit(Xtr, ytr)
    nonzero = int(np.sum(np.abs(m.coef_) > 1e-10))
    print(f"{name:<10} train R2={r2_score(ytr, m.predict(Xtr)):7.4f}  "
          f"test R2={r2_score(yte, m.predict(Xte)):7.4f}  nonzero={nonzero:3d}")
print(f"true model test R2={r2_score(yte, Xte @ beta_true):7.4f}")
lasso = models["Lasso"]
print("lasso alpha:", round(lasso.alpha_, 4))
print("lasso coefs on the 5 real signals:", np.round(lasso.coef_[:5], 3).tolist())
print("useless features kept by lasso:", int(np.sum(np.abs(lasso.coef_[5:]) > 1e-10)))
```

```
OLS        train R2= 0.2608  test R2=-0.2012  nonzero=100
Ridge      train R2= 0.1403  test R2= 0.0025  nonzero=100
Lasso      train R2= 0.1328  test R2= 0.0177  nonzero= 24
ElasticNet train R2= 0.1377  test R2= 0.0164  nonzero= 26
true model test R2= 0.0548
lasso alpha: 0.0579
lasso coefs on the 5 real signals: [0.093, -0.108, 0.062, 0.042, 0.0]
useless features kept by lasso: 20
```

Read it carefully. OLS has test $R^2$ of $-0.20$, close to Step 2's prediction of roughly $0.055 - 0.25$. All three regularized models turn a loss into a small positive $R^2$, with lasso and elastic net best. None reaches the true model's 0.055: with 500 noisy rows, some signal is unrecoverable. And the lasso's selection is imperfect: it found four of the five real signals (with coefficients shrunk toward zero, as soft thresholding predicts) and kept 20 useless ones. Useful, but not a list of discoveries.

### Example 3: Correlated features: select one or share?

Two features are noisy copies of the same underlying signal (think 10-day and 12-day momentum), with correlation 0.99.

```python
import numpy as np
from sklearn.linear_model import Ridge, Lasso, ElasticNet

rng = np.random.default_rng(11)
n = 2000
signal = rng.normal(size=n)
# two versions of the same signal, e.g. 10-day and 12-day momentum
x1 = signal + 0.1 * rng.normal(size=n)
x2 = signal + 0.1 * rng.normal(size=n)
X = np.column_stack([x1, x2])
X = (X - X.mean(0)) / X.std(0)
y = 0.1 * signal + rng.normal(size=n)

print("corr(x1, x2):", round(np.corrcoef(X.T)[0, 1], 3))
for name, m in [("Ridge", Ridge(alpha=100.0)),
                ("Lasso", Lasso(alpha=0.03)),
                ("ElasticNet", ElasticNet(alpha=0.06, l1_ratio=0.5))]:
    print(f"{name:<10}", np.round(m.fit(X, y).coef_, 4).tolist())
```

```
corr(x1, x2): 0.99
Ridge      [0.0522, 0.0396]
Lasso      [0.064, 0.0]
ElasticNet [0.041, 0.0221]
```

Ridge spreads the weight across both copies, the lasso keeps only one, and the elastic net keeps both with shrinkage. All three produce similar total exposure to the underlying signal (about 0.06 to 0.09). But if you read the lasso output as "12-day momentum does not matter", you would be wrong: it was dropped only because its twin was already in the model. The same substitution effect reappears for feature importance in Lesson 6.

## Problems

**Problem 1.** Using Step 2's formula, estimate the out-of-sample MSE inflation of OLS relative to $\sigma^2$ for (a) $k = 20$, $n = 1{,}000$; (b) $k = 200$, $n = 1{,}000$; (c) $k = 200$, $n = 250$. Comment on (c).

**Problem 2.** A standardized feature (with $\sum x_i^2 = n$) has OLS slope 0.08. Compute the scikit-learn lasso coefficient for `alpha` 0.03 and 0.10, and the elastic-net coefficient for `alpha` 0.06 with `l1_ratio` 0.5.

**Problem 3.** You tune a lasso on 500 rows and find `alpha` 0.05 works well. You then refit on 2,000 rows with the same `alpha`. In terms of Stage 3's $\lambda$ (objective $\|y - X\beta\|^2 + \lambda\sum|\beta_j|$), what $\lambda$ did you use in each case? Which fit is more permissive about keeping small coefficients, relative to the size of the squared-error term?

**Problem 4.** A researcher standardizes features using the mean and standard deviation of the full 10-year dataset, then trains on years 1–7 and tests on years 8–10. Explain what leaks, and how to fix it.

**Problem 5.** Refitting a lasso every quarter, you notice "20-day reversal" is selected in some quarters and "15-day reversal" in others, never both. The combined forecast is stable. What is happening, and what would you change?

## Solutions

**Solution 1.** Inflation factor $k/(n - k - 1)$. (a) $20/979 \approx 0.020$, i.e. 2% extra error. (b) $200/799 \approx 0.25$. (c) $200/49 \approx 4.08$: test MSE is about five times the noise variance. With only 250 rows and 200 features, OLS is useless: predictions are dominated by estimation noise. You need strong regularization, fewer features, or more data.

**Solution 2.** Lasso is $\operatorname{sign}(\hat\beta)\max(|\hat\beta| - \alpha, 0)$. For `alpha` 0.03: $0.08 - 0.03 = 0.05$. For `alpha` 0.10: $\max(0.08 - 0.10, 0) = 0$, the feature is dropped. Elastic net: threshold by $\alpha\rho = 0.03$ to get 0.05, divide by $1 + \alpha(1 - \rho) = 1.03$: $0.05/1.03 \approx 0.0485$.

**Solution 3.** $\lambda = 2n\alpha$. With 500 rows, $\lambda = 2 \times 500 \times 0.05 = 50$. With 2,000 rows, $\lambda = 200$. The squared-error term also grows roughly in proportion to $n$, so relative to the fit term the penalty is the same: scikit-learn's per-row scaling keeps the soft-threshold level at `alpha` 0.05 in both cases, on the scale of the standardized slope. Neither is more permissive in that sense. The practical point is that `alpha` transfers across sample sizes while $\lambda$ does not. (Whether the same threshold is still optimal with more data is a separate question: with more rows, coefficient estimates are less noisy, and cross-validation will usually pick a smaller `alpha`.)

**Solution 4.** The full-sample mean and standard deviation include years 8–10. The training features were therefore scaled using information about the test period's levels and volatility. For a feature whose level drifts over time (e.g. a valuation ratio), this can noticeably change which training rows look extreme, and the model's test performance is no longer an honest simulation of live trading. Fix: compute the mean and standard deviation on years 1–7 only and apply those numbers to years 8–10 (in scikit-learn, put `StandardScaler` inside a `Pipeline` so it is fit only on training folds).

**Solution 5.** The two reversal features are highly correlated, and the lasso picks one member of a correlated group more or less arbitrarily, so small changes in the data flip the choice (Step 5, Example 3). The underlying signal is stable; the attribution is not. Options: switch to the elastic net (or ridge) so both get weight; or combine them into one feature (e.g. their average) before fitting; and in any case interpret the group, not the individual member.
