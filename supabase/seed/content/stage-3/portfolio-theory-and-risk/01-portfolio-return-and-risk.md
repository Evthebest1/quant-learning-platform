---
title: "Portfolio Return and Risk"
order: 1
est_minutes: 28
---

## Theory

In Stage 1 you learned that portfolio variance is the quadratic form $w^T\Sigma w$. That was the linear-algebra view. This module is the finance view: what do "return" and "risk" actually mean for a portfolio, how do you measure them, and how do real funds use those two numbers to decide what to hold? This first lesson sets up the vocabulary and the two core formulas that every later lesson in the module builds on.

### Step 1: What a return is, with one concrete number

A **return** is the percentage gain or loss on an investment over some period. If you buy a share at \$50 and one month later it is worth \$53 (and paid no dividend), your **simple return** for that month is

$$r = \frac{P_1 - P_0}{P_0} = \frac{53 - 50}{50} = 0.06$$

or 6%. Returns are what quants work with instead of prices because they are comparable: a 6% move means the same thing on a \$50 stock and a 5,000 stock, while a \$3 move does not.

Before the period starts, you don't know what the return will be, so we treat it as a random variable. Its **expected return**, written $\mu = E[r]$, is the probability-weighted average outcome — your best single guess. In practice $\mu$ is estimated from history or from a model, and (as you'll see in Lesson 9 and in later stages) it is the hardest number in finance to estimate well.

### Step 2: Define a portfolio and its weights

A **portfolio** is a collection of positions. We describe it by its **weights**: the fraction of total capital in each asset. If you have \$100,000 and put 60,000 in asset A and \$40,000 in asset B, the weights are

$$w_A = \frac{60{,}000}{100{,}000} = 0.6, \qquad w_B = 0.4$$

For a fully invested portfolio the weights sum to one: $\sum_i w_i = 1$. Weights can be negative — a negative weight is a **short position**, where you borrowed and sold the asset, so you profit if it falls. A portfolio with weights $(1.3, -0.3)$ has sold 30,000 of B short and used the proceeds, plus its own 100,000, to buy \$130,000 of A. Hedge funds routinely hold negative weights; most retail portfolios don't.

### Step 3: Portfolio return is a weighted average — always

Suppose over one month A returns 5% and B returns −2%. Your \$60,000 in A becomes 63,000 and your 40,000 in B becomes 39,200, so the portfolio goes from 100,000 to \$102,200: a 2.2% return. Now check the weighted average:

$$r_p = w_A r_A + w_B r_B = 0.6(0.05) + 0.4(-0.02) = 0.030 - 0.008 = 0.022$$

Same answer, and not by coincidence: the dollar gain of each position is its weight times its return times the total capital. In vector form, $r_p = w^T r$. Because expectation is linear, the same holds for expected returns:

$$\mu_p = w^T\mu = \sum_i w_i \mu_i$$

So expected return is easy: it is exactly the weighted average of the pieces. If A is expected to return 8% a year and B 12%, the 60/40 portfolio is expected to return $0.6(0.08) + 0.4(0.12) = 0.096$, or 9.6%. No surprises.

### Step 4: Risk as volatility

"Risk" can mean many things, and later lessons in this module will add others (drawdowns, Value at Risk, Expected Shortfall). The starting point, and still the most used, is **volatility**: the standard deviation of returns, written $\sigma$. Volatility measures how widely returns typically scatter around their mean. An asset with $\sigma = 0.20$ per year has returns that, in a typical year, land within roughly ±20 percentage points of the expected return. **Variance** is volatility squared, $\sigma^2$; we compute with variance because it adds up nicely, and report volatility because it is in the same units as returns.

Throughout this module, $\mu$ and $\sigma$ are **annual** unless stated otherwise. Lesson 6 shows how to convert daily numbers into annual ones.

### Step 5: Portfolio volatility is NOT a weighted average

Here is where portfolios get interesting. Take A with $\sigma_A = 0.20$ and B with $\sigma_B = 0.30$. The naive guess for the 60/40 portfolio's volatility is $0.6(0.20) + 0.4(0.30) = 0.24$. That guess is only right in one special case.

The real answer comes from the variance of a sum of two random variables, which you met in Stage 1:

$$\sigma_p^2 = w_A^2\sigma_A^2 + w_B^2\sigma_B^2 + 2w_Aw_B\,\sigma_{AB}$$

The first two terms are each asset's own variance, scaled by its squared weight. The third is the **cross term**, driven by the **covariance** $\sigma_{AB}$ — how much the two assets move together. Covariance is awkward to interpret on its own, so we usually write it as $\sigma_{AB} = \rho\,\sigma_A\sigma_B$, where $\rho$ is the **correlation**, a number between $-1$ and $1$:

$$\sigma_p^2 = w_A^2\sigma_A^2 + w_B^2\sigma_B^2 + 2w_Aw_B\,\rho\,\sigma_A\sigma_B$$

Plug in the 60/40 portfolio with $\rho = 0.3$:

$$\sigma_p^2 = 0.36(0.04) + 0.16(0.09) + 2(0.6)(0.4)(0.3)(0.20)(0.30) = 0.0144 + 0.0144 + 0.00864 = 0.03744$$

so $\sigma_p = \sqrt{0.03744} \approx 0.1935$, about 19.35% — noticeably below the naive 24%.

![Portfolio volatility plotted against the correlation between A and B, curving up from 0 at ρ=−1 to 0.24 at ρ=1, where it exactly touches the flat dashed naive-average line](/diagrams/stage-3/portfolio-theory-and-risk/01-volatility-vs-correlation.svg)

The only case where the naive weighted average is right is $\rho = 1$: then the formula becomes $(w_A\sigma_A + w_B\sigma_B)^2$, a perfect square. For any $\rho < 1$ (with positive weights), portfolio volatility is strictly less than the weighted average of the volatilities. That gap is **diversification**, the subject of the next lesson.

### Step 6: The general case is the quadratic form you already know

With $n$ assets, the same logic gives one cross term for every pair, and the whole thing collapses into the Stage 1 formula:

$$\sigma_p^2 = w^T\Sigma w$$

where $\Sigma$ is the covariance matrix, with variances $\sigma_i^2$ on the diagonal and covariances $\rho_{ij}\sigma_i\sigma_j$ off the diagonal. The two-asset formula in Step 5 is just this quadratic form written out for $n = 2$. In code, you never expand the sum by hand — you build $\Sigma$ and compute `w @ Sigma @ w`.

### Step 7: Why this pair of numbers runs the industry

Every portfolio is summarized, to a first approximation, by two numbers: expected return $\mu_p$ (the reward) and volatility $\sigma_p$ (the risk). The asymmetry you just saw — return is a plain weighted average, but risk is *less* than a weighted average whenever assets aren't perfectly correlated — is the engine of modern portfolio management. It means combining assets can reduce risk without reducing expected return, which is the closest thing finance has to a free lunch. A risk system at a hedge fund recomputes $w^T\Sigma w$ for the live book many times a day; a pension fund's asset allocation committee argues about $\mu$ and $\Sigma$ once a quarter. Same formulas, different speed.

## Examples

**Example 1: From dollar positions to weights and return.**
A trader has \$250,000 in stock X, 150,000 in stock Y, and 100,000 in a bond fund Z, for 500,000 total. Weights: $w_X = 250/500 = 0.5$, $w_Y = 150/500 = 0.3$, $w_Z = 100/500 = 0.2$. Over a week, X returns 2%, Y returns −4%, Z returns 0.5%. Portfolio return:

$$r_p = 0.5(0.02) + 0.3(-0.04) + 0.2(0.005) = 0.010 - 0.012 + 0.001 = -0.001$$

a loss of 0.1%, or \$500. Check in dollars: X gains 5,000, Y loses 6,000, Z gains 500, net −\$500. ✓

*Why this matters on a desk:* P&L attribution — "which position made or lost the money" — is exactly this weighted sum broken into its individual terms.

**Example 2: Portfolio volatility under different correlations.**
Same two assets as the Theory ($\sigma_A = 0.20$, $\sigma_B = 0.30$, weights 0.6/0.4). Only $\rho$ changes:

| $\rho$ | $\sigma_p^2$ | $\sigma_p$ |
|---|---|---|
| 1 | 0.0576 | 0.2400 |
| 0.3 | 0.03744 | 0.1935 |
| 0 | 0.0288 | 0.1697 |
| −0.5 | 0.0144 | 0.1200 |

Each row uses $\sigma_p^2 = 0.0144 + 0.0144 + 0.0288\rho$ (the cross term is $2(0.6)(0.4)(0.20)(0.30)\rho = 0.0288\rho$). Expected return is 9.6% in every row — correlation doesn't touch it — but volatility halves as $\rho$ moves from 1 to −0.5.

*Why this matters on a desk:* when a portfolio manager says two positions "diversify each other," they are making a claim about $\rho$, and this table shows how much that claim is worth.

**Example 3: Three assets with the matrix formula.**
Assets with volatilities 0.15, 0.25, 0.10, correlations $\rho_{12} = 0.5$, $\rho_{13} = 0.1$, $\rho_{23} = -0.2$, weights $(0.4, 0.3, 0.3)$, expected returns $(0.07, 0.11, 0.04)$. Build $\Sigma = D R D$, where $D$ is the diagonal matrix of volatilities and $R$ the correlation matrix:

```python
import numpy as np

vol = np.array([0.15, 0.25, 0.10])
R = np.array([[1.0, 0.5, 0.1],
              [0.5, 1.0, -0.2],
              [0.1, -0.2, 1.0]])
Sigma = np.diag(vol) @ R @ np.diag(vol)
w = np.array([0.4, 0.3, 0.3])
mu = np.array([0.07, 0.11, 0.04])

print("expected return:", round(w @ mu, 4))
print("variance:", round(w @ Sigma @ w, 6))
print("volatility:", round(np.sqrt(w @ Sigma @ w), 4))
print("naive weighted-average vol:", round(w @ vol, 4))
```

```
expected return: 0.073
variance: 0.014085
volatility: 0.1187
naive weighted-average vol: 0.165
```

Volatility is 11.87%, far below the naive 16.5%, thanks to the modest and even negative correlations.

## Problems

**Problem 1.** You hold \$30,000 of asset P and \$70,000 of asset Q. Over a quarter P returns 10% and Q returns −3%. Compute the weights, the portfolio return, and the dollar P&L.

**Problem 2.** Asset A has expected return 6% and volatility 15%; asset B has expected return 10% and volatility 25%; correlation is 0.2. For a 50/50 portfolio, compute the expected return, variance and volatility.

**Problem 3.** Using the same A and B as Problem 2, a trader holds weights $(1.5, -0.5)$: long A, short B. Compute the expected return and volatility. Is the volatility higher or lower than holding 100% A? Explain why in one sentence.

**Problem 4.** Show algebraically that when $\rho = 1$ and both weights are non-negative, $\sigma_p = w_A\sigma_A + w_B\sigma_B$.

**Problem 5.** A portfolio has weights $w = (0.5, 0.5)$ and covariance matrix $\Sigma = \begin{bmatrix} 0.04 & 0.006 \\ 0.006 & 0.01 \end{bmatrix}$. Read off each asset's volatility and the correlation, then compute $\sigma_p$.

## Solutions

**Solution 1.** Total capital is \$100,000, so $w_P = 0.3$, $w_Q = 0.7$. Portfolio return: $0.3(0.10) + 0.7(-0.03) = 0.030 - 0.021 = 0.009$, i.e. 0.9\%. Dollar P&L: $0.009 \times 100{,}000 = 900$, i.e. 900. Check: P gains 3,000, Q loses 2,100, net \$900. ✓

**Solution 2.** Expected return: $0.5(0.06) + 0.5(0.10) = 0.08$, i.e. 8%. Variance:

$$\sigma_p^2 = 0.25(0.0225) + 0.25(0.0625) + 2(0.5)(0.5)(0.2)(0.15)(0.25) = 0.005625 + 0.015625 + 0.00375 = 0.025$$

Volatility: $\sqrt{0.025} \approx 0.1581$, about 15.8% — well below the naive average of 20%.

**Solution 3.** Expected return: $1.5(0.06) + (-0.5)(0.10) = 0.09 - 0.05 = 0.04$, i.e. 4%. Variance:

$$\sigma_p^2 = 2.25(0.0225) + 0.25(0.0625) + 2(1.5)(-0.5)(0.2)(0.15)(0.25) = 0.050625 + 0.015625 - 0.01125 = 0.055$$

Volatility: $\sqrt{0.055} \approx 0.2345$, about 23.5%, higher than 100% A (15%). The short position in B is not a hedge here: A and B are only weakly correlated (0.2), so shorting B mostly *adds* B's own risk (and the leverage on A adds more), while giving up B's higher expected return.

**Solution 4.** With $\rho = 1$:

$$\sigma_p^2 = w_A^2\sigma_A^2 + w_B^2\sigma_B^2 + 2w_Aw_B\sigma_A\sigma_B = (w_A\sigma_A + w_B\sigma_B)^2$$

which is the expansion of a perfect square. Taking the square root, and noting $w_A\sigma_A + w_B\sigma_B \ge 0$ because both weights and both volatilities are non-negative, gives $\sigma_p = w_A\sigma_A + w_B\sigma_B$.

**Solution 5.** Volatilities: $\sigma_1 = \sqrt{0.04} = 0.20$, $\sigma_2 = \sqrt{0.01} = 0.10$. Correlation: $\rho = 0.006/(0.20 \times 0.10) = 0.3$. Variance:

$$\sigma_p^2 = 0.25(0.04) + 0.25(0.01) + 2(0.25)(0.006) = 0.01 + 0.0025 + 0.003 = 0.0155$$

so $\sigma_p = \sqrt{0.0155} \approx 0.1245$, about 12.4%.
