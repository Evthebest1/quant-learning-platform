---
title: "Least Squares and Regularization"
order: 8
est_minutes: 33
---

## Theory

Estimating a stock's beta, building a factor model, fitting a signal that predicts tomorrow's returns from today's features: all of these are regression problems, and regression is an optimization problem. You met linear regression in Stage 1's statistics module as a statistical tool. This lesson looks at it as an optimizer would: what exactly is being minimized, how the closed-form answer falls out of setting a gradient to zero, why that answer can become wildly unstable, and how **regularization** (adding a penalty to the objective) fixes it. Ridge and lasso regression, the two regularizers you will meet here, are standard tools in quant research.

### Step 1: What "best fit" means

You observe pairs $(x_i, y_i)$ for $i = 1, \dots, n$, for example the market's daily return $x_i$ and a stock's daily return $y_i$. You want a line $\hat{y} = \beta_0 + \beta_1 x$ that fits them. For each observation, the **residual** $e_i = y_i - (\beta_0 + \beta_1 x_i)$ is the vertical miss.

**Ordinary least squares** (OLS) chooses the coefficients that minimize the sum of squared residuals:

$$
\min_{\beta_0, \beta_1} \sum_{i=1}^{n} \big(y_i - \beta_0 - \beta_1 x_i\big)^2
$$

Why squares? They make every miss count positively, they punish large misses more than small ones, and they give a smooth, convex objective (a bowl) whose minimum has a formula. That last property is why OLS became the default long before computers.

### Step 2: The matrix form

Stack the data. Let $y$ be the column vector of the $n$ outcomes, and let $X$ be the $n \times k$ **design matrix**: one row per observation, one column per feature. A column of ones handles the intercept. For the line above, row $i$ of $X$ is $(1, x_i)$ and $\beta = (\beta_0, \beta_1)$. The vector of fitted values is $X\beta$, the residual vector is $y - X\beta$, and the objective is its squared length:

$$
\min_\beta \; \|y - X\beta\|^2 = (y - X\beta)^\top (y - X\beta)
$$

Everything below works for any number of features: market, size, value, momentum, whatever columns you put in $X$.

### Step 3: The normal equations

Expand the objective: $y^\top y - 2\beta^\top X^\top y + \beta^\top X^\top X \beta$. Its gradient in $\beta$ (using the rule from Lesson 4 that the gradient of $\beta^\top A \beta$ is $2A\beta$ for symmetric $A$) is

$$
\nabla = -2X^\top y + 2X^\top X \beta
$$

Setting it to zero gives the **normal equations**:

$$
X^\top X\, \beta = X^\top y \qquad \Longrightarrow \qquad \hat\beta = (X^\top X)^{-1} X^\top y
$$

The Hessian is $2X^\top X$, which is PSD (because $\beta^\top X^\top X \beta = \|X\beta\|^2 \ge 0$), so the objective is convex and this stationary point is the global minimum (Lesson 7). When $X^\top X$ is invertible, the solution is unique.

For a single feature plus intercept, the normal equations reduce to the familiar statistics formulas: slope $= S_{xy}/S_{xx}$ and intercept $= \bar{y} - \text{slope} \times \bar{x}$, where $\bar{x}, \bar{y}$ are the means, $S_{xy} = \sum_i (x_i - \bar{x})(y_i - \bar{y})$ and $S_{xx} = \sum_i (x_i - \bar{x})^2$.

### Step 4: When OLS goes wrong

Suppose two features are nearly identical, like two momentum signals built from overlapping windows. Then the columns of $X$ are nearly parallel and $X^\top X$ is **nearly singular**: one of its eigenvalues is close to zero. In the language of Lesson 7, the objective has an almost-flat valley. Along that valley, raising one coefficient and lowering the other barely changes the fit. OLS still returns a single answer, but which point in the valley it picks is decided by noise. The result: large, offsetting coefficients (say $+3.5$ and $-1.7$ when the truth is $1$ and $1$) that flip around from one sample to the next.

The number that measures this is the **condition number** of $X^\top X$: its largest eigenvalue divided by its smallest. Values in the thousands or more mean the solution is very sensitive to small changes in the data.

A second failure: too many features for the data. With 200 candidate signals and 250 days of returns, OLS can fit the past almost perfectly, largely by fitting noise, and then predicts poorly. This is **overfitting**.

### Step 5: Ridge regression: penalize large coefficients

**Ridge regression** adds a penalty on the squared size of the coefficients:

$$
\min_\beta \; \|y - X\beta\|^2 + \lambda \|\beta\|^2
$$

where $\lambda \ge 0$ is a tuning parameter chosen by you and $\|\beta\|^2 = \sum_j \beta_j^2$. Setting the gradient to zero exactly as before:

$$
\hat\beta_{\text{ridge}} = (X^\top X + \lambda I)^{-1} X^\top y
$$

Adding $\lambda I$ raises every eigenvalue of $X^\top X$ by $\lambda$. A near-zero eigenvalue becomes at least $\lambda$, the flat valley gets a floor, and the matrix is always invertible for $\lambda > 0$. This is precisely the fix from Lesson 7, Problem 5.

With one centered feature (means subtracted, no intercept), the ridge slope is simply $S_{xy}/(S_{xx} + \lambda)$: the OLS slope shrunk toward zero. Larger $\lambda$ means more shrinkage. You accept a little bias (estimates pulled toward zero) in exchange for much lower variance (estimates that do not jump around). In practice the intercept is not penalized, and features are standardized first so that a single $\lambda$ treats them fairly.

### Step 6: Lasso: penalize absolute size and get exact zeros

The **lasso** uses absolute values instead of squares:

$$
\min_\beta \; \|y - X\beta\|^2 + \lambda \sum_j |\beta_j|
$$

The objective is still convex, but the $|\beta_j|$ term has a kink at zero. That kink changes behavior dramatically. With one centered feature, the solution is

$$
\hat\beta_{\text{lasso}} = \frac{\operatorname{sign}(S_{xy})\,\max\!\big(|S_{xy}| - \lambda/2,\; 0\big)}{S_{xx}}
$$

Instead of shrinking proportionally, the lasso subtracts a fixed amount and stops at exactly zero. Why? Move $\beta$ a tiny step away from zero. The squared-error term falls at a rate of at most $2|S_{xy}|$ (its slope at zero), while the penalty rises at rate $\lambda$ however small the step. If $2|S_{xy}| < \lambda$, every move away from zero makes the objective worse, so zero wins outright. Ridge's penalty $\lambda\beta^2$ has zero slope at zero, so it never quite gets there.

![Fitted slope against penalty strength λ for the same data: the ridge curve decays smoothly and flattens just above zero, while the lasso line decays linearly and locks onto exactly zero once λ passes 14](/diagrams/stage-3/optimization-methods/08-ridge-vs-lasso-shrinkage.svg)

Exact zeros mean the lasso performs **feature selection**: out of 200 candidate signals, it keeps the handful that earn their place. That is why it is popular for sparse factor models and for building portfolios with few names (a convex stand-in for the non-convex "at most 30 names" rule of Lesson 7).

### Step 7: Choosing $\lambda$

$\lambda$ controls the trade-off: $\lambda = 0$ is plain OLS, very large $\lambda$ forces everything to zero. The standard way to choose it is **cross-validation**: fit on part of the data, measure prediction error on the held-out part, and pick the $\lambda$ with the best out-of-sample error. For time series, the held-out part must come *after* the training part, otherwise future information leaks into the fit.

## Examples

**Example 1: OLS by the normal equations.**
Four observations: $x = (1, 2, 3, 4)$ and $y = (2, 3, 5, 6)$. The design matrix has rows $(1, x_i)$, so

$$
X^\top X = \begin{pmatrix} 4 & 10 \\ 10 & 30 \end{pmatrix}, \qquad X^\top y = \begin{pmatrix} 16 \\ 47 \end{pmatrix}
$$

(entries: $n = 4$, $\sum x_i = 10$, $\sum x_i^2 = 30$, $\sum y_i = 16$, $\sum x_i y_i = 2 + 6 + 15 + 24 = 47$). The determinant is $4 \times 30 - 10 \times 10 = 20$, so

$$
\hat\beta = \frac{1}{20}\begin{pmatrix} 30 & -10 \\ -10 & 4 \end{pmatrix}\begin{pmatrix} 16 \\ 47 \end{pmatrix} = \frac{1}{20}\begin{pmatrix} 10 \\ 28 \end{pmatrix} = \begin{pmatrix} 0.5 \\ 1.4 \end{pmatrix}
$$

The fitted line is $\hat y = 0.5 + 1.4x$. Cross-check with the statistics formulas: $\bar x = 2.5$, $\bar y = 4$, $S_{xy} = 7$, $S_{xx} = 5$, slope $7/5 = 1.4$, intercept $4 - 1.4 \times 2.5 = 0.5$.

*Why this matters on a desk:* replace $x$ with market returns and $y$ with a stock's returns, and the slope is the stock's beta, the number used to size index hedges every day.

**Example 2: Ridge and lasso on the same data.**
Center the data from Example 1: $x_c = (-1.5, -0.5, 0.5, 1.5)$, $y_c = (-2, -1, 1, 2)$, so $S_{xx} = 5$ and $S_{xy} = 7$, and the OLS slope is $1.4$.

- Ridge with $\lambda = 2$: $7/(5 + 2) = 1.0$. With $\lambda = 5$: $0.7$. With $\lambda = 45$: $0.14$. The slope shrinks smoothly but never reaches zero.
- Lasso with $\lambda = 4$: $(7 - 2)/5 = 1.0$. With $\lambda = 10$: $(7 - 5)/5 = 0.4$. With $\lambda = 14$: $(7 - 7)/5 = 0$, and it stays exactly 0 for any larger $\lambda$.

Both methods pull the slope toward zero; only the lasso gets there and stays.

*Why this matters on a desk:* a researcher testing 200 signals wants most of them switched off entirely, not kept at tiny weights that still generate trades and costs. That is the lasso's niche.

**Example 3: Collinear factors, OLS versus ridge.**

```python
import numpy as np

rng = np.random.default_rng(2)
n = 60
f1 = rng.normal(0, 1, n)                     # factor 1
f2 = f1 + rng.normal(0, 0.02, n)             # factor 2: almost a copy of factor 1
y = 1.0 * f1 + 1.0 * f2 + rng.normal(0, 1, n)  # true betas: 1 and 1
X = np.column_stack([f1, f2])

def ols(X, y):
    return np.linalg.solve(X.T @ X, X.T @ y)          # normal equations

def ridge(X, y, lam):
    k = X.shape[1]
    return np.linalg.solve(X.T @ X + lam * np.eye(k), X.T @ y)

print("condition number of X^T X:", round(np.linalg.cond(X.T @ X)))
print("OLS   betas:", np.round(ols(X, y), 3))
for lam in [1, 10]:
    print(f"ridge lam={lam:2d}:", np.round(ridge(X, y, lam), 3))
```

Output:

```
condition number of X^T X: 10888
OLS   betas: [ 3.498 -1.722]
ridge lam= 1: [0.915 0.855]
ridge lam=10: [0.828 0.819]
```

The true coefficients are $1$ and $1$. OLS reports $3.5$ and $-1.7$: their sum (about 1.78) is roughly right, because the data does pin down the combined effect, but the split between two near-identical factors is decided by noise. A condition number above 10,000 is the warning sign. Ridge with $\lambda = 1$ gives two sensible, similar coefficients. With $\lambda = 10$ they shrink further toward zero: more stability, more bias.

*Why this matters on a desk:* a model that says "long 3.5 units of one momentum signal, short 1.7 of its twin" is betting on noise and will trade heavily as the estimates flip. Ridge-style shrinkage is standard in factor models and in covariance estimation for exactly this reason.

## Problems

**Problem 1.** A stock's returns over three days are $y = (0.02, -0.03, 0.04)$ and the market's are $x = (0.01, -0.02, 0.03)$. Fit $y = \beta x$ with no intercept by least squares: derive the formula for $\hat\beta$ by setting the derivative of $\sum_i (y_i - \beta x_i)^2$ to zero, then compute it.

**Problem 2.** Fit $y = \beta_0 + \beta_1 x$ to the data $x = (0, 1, 2)$, $y = (1, 3, 4)$ by writing out and solving the normal equations.

**Problem 3.** For the centered data of Example 2 ($S_{xx} = 5$, $S_{xy} = 7$), give the ridge slope for $\lambda = 0, 5, 45$ and describe what happens as $\lambda \to \infty$.

**Problem 4.** For the same data, give the lasso slope for $\lambda = 4, 10, 14, 20$. At what value of $\lambda$ does the lasso first set the slope to exactly zero, and why that value?

**Problem 5.** Suppose two features are *exactly* identical: both columns of $X$ equal the centered $x_c$ from Example 2, and $y_c$ is as in Example 2. (a) Show that $X^\top X$ is singular, so OLS has no unique solution. (b) Compute the ridge solution with $\lambda = 1$ and explain the result.

## Solutions

**Solution 1.** Let $S(\beta) = \sum_i (y_i - \beta x_i)^2$. Then $S'(\beta) = -2\sum_i x_i(y_i - \beta x_i) = 0$ gives

$$
\hat\beta = \frac{\sum_i x_i y_i}{\sum_i x_i^2}
$$

and $S''(\beta) = 2\sum_i x_i^2 > 0$ confirms a minimum. Numbers: $\sum x_i y_i = 0.0002 + 0.0006 + 0.0012 = 0.002$ and $\sum x_i^2 = 0.0001 + 0.0004 + 0.0009 = 0.0014$, so $\hat\beta = 0.002/0.0014 = 1.4286$. The stock moves about 1.43 times as much as the market on these days.

**Solution 2.** Rows of $X$: $(1, 0), (1, 1), (1, 2)$. Then

$$
X^\top X = \begin{pmatrix} 3 & 3 \\ 3 & 5 \end{pmatrix}, \qquad X^\top y = \begin{pmatrix} 8 \\ 11 \end{pmatrix}
$$

(since $\sum y_i = 8$ and $\sum x_i y_i = 0 + 3 + 8 = 11$). Determinant $15 - 9 = 6$:

$$
\hat\beta = \frac{1}{6}\begin{pmatrix} 5 & -3 \\ -3 & 3 \end{pmatrix}\begin{pmatrix} 8 \\ 11 \end{pmatrix} = \frac{1}{6}\begin{pmatrix} 7 \\ 9 \end{pmatrix} = \begin{pmatrix} 1.1667 \\ 1.5 \end{pmatrix}
$$

Check: $\bar x = 1$, $\bar y = 8/3$, $S_{xy} = 3$, $S_{xx} = 2$, slope $1.5$, intercept $8/3 - 1.5 = 1.1667$.

**Solution 3.** Ridge slope $= 7/(5 + \lambda)$: $\lambda = 0$ gives $1.4$ (plain OLS), $\lambda = 5$ gives $0.7$ (halved), $\lambda = 45$ gives $0.14$. As $\lambda \to \infty$ the slope tends to 0 but is never exactly 0 for any finite $\lambda$: ridge shrinks, it does not select.

**Solution 4.** Lasso slope $= \max(7 - \lambda/2, 0)/5$: $\lambda = 4 \to 5/5 = 1.0$; $\lambda = 10 \to 2/5 = 0.4$; $\lambda = 14 \to 0$; $\lambda = 20 \to 0$ (the formula would give a negative numerator, which the max clips to zero). The slope first hits zero at $\lambda = 2S_{xy} = 14$. At that point the penalty's constant slope $\lambda$ matches the strongest pull the data can exert near $\beta = 0$, which is the derivative of the squared error there, $2S_{xy} = 14$. For any larger $\lambda$, moving away from zero in either direction increases the objective, so zero is optimal.

**Solution 5.** (a) Both columns are $x_c$, so every entry of $X^\top X$ equals $x_c^\top x_c = S_{xx} = 5$: $X^\top X = \begin{pmatrix} 5 & 5 \\ 5 & 5 \end{pmatrix}$, with determinant $25 - 25 = 0$. Singular. Any $(\beta_1, \beta_2)$ with $\beta_1 + \beta_2 = 1.4$ gives the same fit, a whole line of OLS solutions.
(b) Ridge solves $\begin{pmatrix} 6 & 5 \\ 5 & 6 \end{pmatrix}\beta = \begin{pmatrix} 7 \\ 7 \end{pmatrix}$. By symmetry $\beta_1 = \beta_2 = b$, so $11b = 7$ and $b = 7/11 \approx 0.6364$. Ridge splits the effect equally between the identical features, with total $1.2727$, a bit below the OLS total of 1.4 because of shrinkage. For any split with the same total $\beta_1 + \beta_2$ the fit is identical, so the penalty decides: it prefers the split with the smallest $\beta_1^2 + \beta_2^2$, which is the even one. (As $\lambda \to 0$, ridge tends to $(0.7, 0.7)$, the even split of the OLS total.) That is the sensible answer when you genuinely cannot tell two signals apart.
