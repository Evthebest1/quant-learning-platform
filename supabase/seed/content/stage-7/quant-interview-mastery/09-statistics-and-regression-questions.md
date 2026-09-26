---
title: "Statistics and Regression Questions"
order: 9
est_minutes: 35
---

## Theory

Quant researcher interviews, especially at systematic hedge funds, lean heavily on statistics. The questions are rarely about memorised formulas. They're about whether you understand what an estimator does when the data changes: what happens to a regression if you duplicate the data, add noise, swap $x$ and $y$, or add a correlated variable. This lesson collects the handful of facts that answer most of these questions and shows how to derive each one quickly. It builds on Stage 1's Statistics and Inference module, especially Simple Linear Regression and Multiple Regression.

### Step 1: Estimators, bias and variance

An **estimator** is a rule that turns data into a guess of an unknown quantity. The sample mean $\bar{x}$ estimates the true mean $\mu$. Two properties matter:

- **Bias**: the difference between the estimator's average value (over many hypothetical samples) and the truth. An estimator with zero bias is **unbiased**.
- **Variance**: how much the estimator jumps around from sample to sample.

Number first. The sample variance with divisor $n$ is biased low: on average it equals $\frac{n-1}{n}\sigma^2$. With $n = 2$ it averages only half the true variance. Dividing by $n - 1$ instead fixes the bias. The reason: the deviations are measured from $\bar{x}$, which is fitted to the same data and therefore sits closer to the points than $\mu$ does.

Interviewers often ask you to build an unbiased estimator: compute the estimator's expectation, then rescale.

### Step 2: The square-root law

The **standard error** of the sample mean is

$$\text{SE}(\bar{x}) = \frac{\sigma}{\sqrt{n}}.$$

To halve the error, you need four times the data. Number first. Daily returns with standard deviation 1%: after 100 days, the standard error of the mean daily return is $1\% / 10 = 0.1\%$. That's huge compared with a typical true mean daily return of a few basis points, which is why mean returns are so hard to estimate and why Stage 4's Backtesting & Strategy Evaluation module stresses statistical significance.

### Step 3: Correlation facts you should derive in seconds

**Correlation** is $\rho(X, Y) = \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}$, always between $-1$ and $1$. Three results come up constantly.

**Correlation of a sum with its part.** If $X$ and $Y$ are independent with the same variance $\sigma^2$, then $\text{Cov}(X, X + Y) = \sigma^2$ and $\text{Var}(X + Y) = 2\sigma^2$, so

$$\rho(X, X + Y) = \frac{\sigma^2}{\sigma \cdot \sqrt{2}\,\sigma} = \frac{1}{\sqrt{2}} \approx 0.707.$$

**Scale invariance.** Correlation doesn't change if you multiply a variable by a positive constant or add a constant. Returns in percent or in decimals give the same correlation.

**Correlation bounds.** If $\rho(A, B)$ and $\rho(B, C)$ are both high, $\rho(A, C)$ can't be arbitrary: the correlation matrix must be valid (positive semi-definite, as in Stage 1's Quadratic Forms and Portfolio Variance). Think of each variable as a unit vector and each correlation as the cosine of the angle between them. If $\rho(A, B) = \cos\theta_1$ and $\rho(B, C) = \cos\theta_2$, then $\rho(A, C)$ lies between $\cos(\theta_1 + \theta_2)$ and $\cos(\theta_1 - \theta_2)$.

### Step 4: The regression slope is a covariance ratio

In the simple regression $y = \alpha + \beta x + \varepsilon$ fitted by ordinary least squares (OLS), the slope is

$$\hat\beta = \frac{\text{Cov}(x, y)}{\text{Var}(x)} = \rho \frac{\sigma_y}{\sigma_x}.$$

Almost every "what happens to the regression if..." question falls out of this one formula. And in simple regression, $R^2 = \rho^2$.

### Step 5: Regressing both ways

Regress $y$ on $x$: slope $\rho \sigma_y / \sigma_x$. Regress $x$ on $y$: slope $\rho \sigma_x / \sigma_y$. The product of the two slopes is $\rho^2$, not 1. The two fitted lines are **not** inverses of each other unless $|\rho| = 1$. Intuition: each regression shrinks towards the mean of the variable being predicted (regression to the mean), so both slopes are "flatter" than the naive inverse.

### Step 6: What changes the estimates, and what doesn't

Work each one out from $\hat\beta = \text{Cov}/\text{Var}$ and $\text{SE}(\hat\beta) \propto 1/\sqrt{n}$:

- **Duplicate every data point.** Covariance and variance are unchanged, so $\hat\beta$ is unchanged. But the software thinks $n$ doubled, so reported standard errors shrink by a factor $\sqrt{2}$ and t-statistics grow by $\sqrt{2}$: fake significance. The same thing happens, less obviously, with overlapping returns (for example, daily-sampled 20-day returns).
- **Noise in $y$.** Slope stays unbiased; standard errors grow; $R^2$ falls.
- **Noise in $x$** (measurement error). The slope is biased towards zero: **attenuation bias**. If the noise variance equals the variance of the true $x$, $\text{Var}(x)$ doubles while the covariance stays the same, so the slope halves. Noisy signals look weaker than they are.
- **Rescale $x$ by 100** (percent instead of decimal). The slope divides by 100; t-statistics and $R^2$ don't change.
- **Add a variable correlated with $x$.** The coefficient on $x$ changes, because it now measures the effect of $x$ holding the new variable fixed (omitted variable bias in reverse, see Multiple Regression in Stage 1).

### Step 7: The t-statistic of a Sharpe ratio

A favourite question for research roles: "a strategy has an annualised Sharpe ratio of $S$ over $T$ years. Is it significant?" The mean return divided by its standard error, using annual units, gives approximately

$$t \approx S \sqrt{T}.$$

Number first. Sharpe 1 over 4 years: $t \approx 2$, borderline. Sharpe 0.5 needs $T = (2 / 0.5)^2 = 16$ years for $t \approx 2$. Low-Sharpe strategies take decades to verify statistically, which is why researchers care about Sharpe ratios and multiple testing (Stage 4's Overfitting and Multiple Testing).

### Step 8: The interview method

1. **Write the defining formula** (covariance ratio, SE, expectation of the estimator).
2. **Trace the change** through each piece of the formula.
3. **Give intuition** in one sentence.
4. **Mention the practical consequence** ("so a noisy signal will look weaker in-sample than it is").

## Examples

### Example 1: Two regressions

Question: "Regressing $y$ on $x$ gives slope 0.8. Regressing $x$ on $y$ gives slope 0.45. What's the correlation, and what's $R^2$?"

**Model thought process.** "Product of slopes is $\rho^2$: $0.8 \times 0.45 = 0.36$. So $R^2 = 0.36$ for both regressions and $\rho = 0.6$, positive because both slopes are positive." Then the ratio gives $\sigma_y^2 / \sigma_x^2 = 0.8 / 0.45 \approx 1.78$, so $y$ has about 1.33 times the standard deviation of $x$. That extra step shows command of the formula.

![Scatter with two fitted lines: y on x with slope 0.8, and x on y with slope 0.45; their product is the squared correlation 0.36](/diagrams/stage-7/quant-interview-mastery/09-two-regressions.svg)

### Example 2: Duplicated data

Question: "Your colleague accidentally appended a copy of the dataset to itself before running a regression. What changed?"

**Model thought process.** "The slope is $\text{Cov}/\text{Var}$, and both are unchanged by duplicating every point, so the coefficients and $R^2$ are the same. But the regression thinks $n$ doubled, so standard errors are too small by a factor of $\sqrt{2}$ and t-statistics too big by $\sqrt{2} \approx 1.41$. A t-stat of 1.6 would show up as about 2.26, falsely significant." Add: "Overlapping observations cause the same problem in a milder, hidden form."

### Example 3: A correlation bound

Question: "A and B have correlation 0.8. B and C have correlation 0.8. What's the smallest possible correlation between A and C?"

**Model thought process.** "Angles: $\cos\theta = 0.8$, so $\theta \approx 36.9$ degrees. The largest angle between A and C is $2\theta$, so the minimum correlation is $\cos(2\theta) = 2\cos^2\theta - 1 = 2(0.64) - 1 = 0.28$." Many candidates say "0.64" by multiplying; that's the value if A and C are related only through B, not the minimum.

## Problems

**Problem 1.** $\rho(A, B) = 0.9$ and $\rho(B, C) = 0.9$. What is the minimum possible $\rho(A, C)$? What is the maximum?

**Problem 2.** $X$ and $Y$ are independent with equal variance. Compute (a) $\rho(X, X + Y)$ and (b) $\rho(X + Y, X - Y)$.

**Problem 3.** $\text{Var}(x) = 4$, $\text{Var}(y) = 9$, and regressing $y$ on $x$ gives slope 0.5. Find the correlation, the slope of $x$ regressed on $y$, and $R^2$.

**Problem 4.** Daily returns have standard deviation 1%. How many days of data do you need for the standard error of the mean daily return to be 0.05%?

**Problem 5.** You observe three independent draws from a uniform distribution on $[0, \theta]$ and want to estimate $\theta$. (a) Show that $E[\max] = \frac{3}{4}\theta$. (b) Give an unbiased estimator based on the maximum.

**Problem 6.** (a) A strategy has an annualised Sharpe ratio of 1.0 over 4 years. What's its approximate t-statistic? (b) How many years would a Sharpe 0.5 strategy need for a t-statistic of 3?

## Solutions

**Solution 1.** $\cos\theta = 0.9$. Minimum: $\cos(2\theta) = 2(0.81) - 1 = 0.62$. Maximum: $\cos(\theta - \theta) = \cos 0 = 1$ (A and C could be the same variable). So $\rho(A, C) \in [0.62, 1]$.

**Solution 2.** (a) $\text{Cov}(X, X + Y) = \sigma^2$, $\text{Var}(X + Y) = 2\sigma^2$, so $\rho = \frac{\sigma^2}{\sigma \sqrt{2}\sigma} = \frac{1}{\sqrt{2}} \approx 0.707$. (b) $\text{Cov}(X + Y, X - Y) = \text{Var}(X) - \text{Var}(Y) = 0$, so $\rho = 0$. They're uncorrelated even though both are built from the same two variables. (Both checked by simulation with a million draws: about 0.707 and about 0.)

**Solution 3.** $\sigma_x = 2$, $\sigma_y = 3$. Slope $0.5 = \rho \times 3/2$, so $\rho = 1/3$. Slope of $x$ on $y$: $\rho \sigma_x / \sigma_y = \frac{1}{3} \times \frac{2}{3} = \frac{2}{9} \approx 0.222$. $R^2 = \rho^2 = 1/9 \approx 0.111$. Check: product of slopes $0.5 \times 2/9 = 1/9 = \rho^2$. (Simulation: slopes 0.500 and 0.222.)

**Solution 4.** $\sigma / \sqrt{n} = 0.05\%$ with $\sigma = 1\%$: $\sqrt{n} = 20$, $n = 400$ days, about 1.6 years of trading days.

**Solution 5.** (a) $P(\max \le m) = (m/\theta)^3$ for $0 \le m \le \theta$, so the density is $3m^2/\theta^3$ and $E[\max] = \int_0^\theta m \cdot \frac{3m^2}{\theta^3}\,dm = \frac{3}{\theta^3} \cdot \frac{\theta^4}{4} = \frac{3}{4}\theta$. (b) $\hat\theta = \frac{4}{3}\max$ has expectation $\theta$, so it's unbiased. (Simulation with $\theta = 1$: mean of the estimator about 1.000.)

**Solution 6.** (a) $t \approx S\sqrt{T} = 1 \times \sqrt{4} = 2$. (b) $3 = 0.5\sqrt{T}$ gives $\sqrt{T} = 6$ and $T = 36$ years. A t-stat of 3 is a common hurdle once you account for having tested many strategies, which is why low-Sharpe results are almost impossible to confirm from history alone.
