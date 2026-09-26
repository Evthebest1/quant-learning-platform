---
title: "Mean-Variance Optimization and the Efficient Frontier"
order: 3
est_minutes: 34
---

## Theory

Lessons 1 and 2 gave you the tools to *evaluate* a portfolio: its expected return $\mu_p = w^T\mu$ and its volatility $\sigma_p = \sqrt{w^T\Sigma w}$. This lesson flips the question around: given the assets available, which weights should you *choose*? Harry Markowitz's answer (1952, later a Nobel prize) is **mean-variance optimization**, and it is still the backbone of how institutional portfolios, risk-parity funds and quant equity books are constructed — along with a long list of practical fixes for its weaknesses, which we'll also cover.

### Step 1: The investor's goal, stated plainly

Assume, for now, that an investor cares about exactly two things: they like higher expected return, and they dislike higher volatility. Then every portfolio can be drawn as a single point on a chart with volatility $\sigma_p$ on the horizontal axis and expected return $\mu_p$ on the vertical axis. The investor wants to be as far **up** (more return) and as far **left** (less risk) as possible. Everything in this lesson is about finding the up-and-left edge of the set of achievable points.

### Step 2: Trace out every combination of two assets

Use the two assets from Lesson 1: A with $\mu_A = 0.08$, $\sigma_A = 0.20$; B with $\mu_B = 0.12$, $\sigma_B = 0.30$; correlation $0.3$, so covariance $\sigma_{AB} = 0.3(0.20)(0.30) = 0.018$. Vary the weight in A and compute both numbers each time:

| $w_A$ | $\mu_p$ | $\sigma_p$ |
|---|---|---|
| 1.0 | 0.080 | 0.2000 |
| 0.8 | 0.088 | 0.1870 |
| 0.6 | 0.096 | 0.1935 |
| 0.4 | 0.104 | 0.2178 |
| 0.2 | 0.112 | 0.2549 |
| 0.0 | 0.120 | 0.3000 |

Something surprising happens between the first two rows: moving from 100% A to 80% A *raises* expected return (because B returns more) and *lowers* volatility (because of diversification). Plotted, the points form a curve that bulges to the left — a sideways parabola-like shape (technically a hyperbola). Pure A is not on the useful part of the curve at all: there's a portfolio that beats it on both counts.

### Step 3: Find the lowest-risk point — the minimum-variance portfolio

The leftmost point of that curve is the **minimum-variance portfolio (MVP)**: the lowest-volatility portfolio you can build from these assets. To find it, write variance as a function of $w = w_A$ (with $w_B = 1 - w$):

$$\sigma_p^2(w) = w^2\sigma_A^2 + (1-w)^2\sigma_B^2 + 2w(1-w)\sigma_{AB}$$

This is a quadratic in $w$, so set its derivative to zero:

$$2w\sigma_A^2 - 2(1-w)\sigma_B^2 + 2(1-2w)\sigma_{AB} = 0 \quad\Longrightarrow\quad w^* = \frac{\sigma_B^2 - \sigma_{AB}}{\sigma_A^2 + \sigma_B^2 - 2\sigma_{AB}}$$

Plug in the numbers: $w^* = (0.09 - 0.018)/(0.04 + 0.09 - 0.036) = 0.072/0.094 \approx 0.766$. So the MVP holds about 76.6% A and 23.4% B, with volatility about 0.1867 and expected return about 0.0894. Notice that the MVP holds *some* of the riskier asset B, even though its only goal is low risk: a bit of B diversifies A.

### Step 4: Define the efficient frontier

A portfolio is **dominated** if some other achievable portfolio has at least as high an expected return with lower volatility (or higher return with the same volatility). No sensible mean-variance investor holds a dominated portfolio. The set of portfolios that are *not* dominated is the **efficient frontier**: it is the upper half of the curve, starting at the MVP and going up and to the right. The lower half (below the MVP) is dominated — for every point there, the point directly above it on the curve has the same risk and more return.

![The A-B mean-variance curve, with the upper branch from the MVP to B drawn solid as the efficient frontier and the lower branch through A drawn dashed as dominated](/diagrams/stage-3/portfolio-theory-and-risk/03-efficient-frontier.svg)

The efficient frontier doesn't tell you which single portfolio to hold; that depends on how much risk you're willing to take. It tells you that whatever risk level you pick, you should be *on* the frontier.

### Step 5: The same problem with many assets

With $n$ assets you can't draw a table, but the problem is the same: for each target return $m$, find the weights with the smallest variance.

$$\min_w \; w^T\Sigma w \quad \text{subject to} \quad w^T\mu = m, \quad w^T\mathbf{1} = 1$$

Here $\mathbf{1}$ is a vector of ones, so $w^T\mathbf{1} = 1$ means "weights sum to one." This is a **quadratic program** — a quadratic objective with linear constraints — and it's the exact quadratic form from Stage 1 now sitting inside an optimizer. Solving it with Lagrange multipliers (covered properly in the Optimization Methods module) gives closed forms. The one you'll use most is the MVP:

$$w_{\text{MVP}} = \frac{\Sigma^{-1}\mathbf{1}}{\mathbf{1}^T\Sigma^{-1}\mathbf{1}}$$

In words: compute $\Sigma^{-1}\mathbf{1}$, then rescale so the weights add to one. For two assets it reduces exactly to the Step 3 formula. Notice the MVP doesn't use $\mu$ at all — that will matter in Step 7.

### Step 6: Add a risk-free asset — the tangency portfolio

Now let the investor also hold cash earning a **risk-free rate** $r_f$ (say a Treasury bill at 3%), with zero volatility. Mix a fraction $a$ in some risky portfolio P and $1-a$ in cash. Since cash has zero variance and zero covariance with anything:

$$\mu = r_f + a(\mu_P - r_f), \qquad \sigma = a\,\sigma_P$$

Both are linear in $a$, so the combinations form a straight line from $(0, r_f)$ through P, called a **capital allocation line**. Its slope is

$$\text{SR}_P = \frac{\mu_P - r_f}{\sigma_P}$$

the **Sharpe ratio**: excess return per unit of volatility (Lesson 6 covers it in depth). A steeper line is better at every risk level. So the best risky portfolio is the one with the highest Sharpe ratio — the point where a line from $r_f$ just touches the frontier. That's the **tangency portfolio**, and its formula is:

$$w_{\text{tan}} \propto \Sigma^{-1}(\mu - r_f\mathbf{1})$$

(compute the vector, then rescale to sum to one). With $r_f = 0.03$ and our A and B, this gives weights $16/31 \approx 0.516$ in A and $15/31 \approx 0.484$ in B, expected return about 0.0994, volatility about 0.2018, and Sharpe ratio about 0.344 — better than A alone (0.25) or B alone (0.30).

![The efficient frontier with a straight capital allocation line rising from cash at the risk-free rate, touching the frontier exactly once at the tangency portfolio and continuing beyond it](/diagrams/stage-3/portfolio-theory-and-risk/03-capital-allocation-line.svg)

The big conclusion, called **two-fund separation**: every mean-variance investor should hold the *same* risky portfolio (the tangency portfolio) and simply choose how much of it to hold. A cautious investor puts 50% in it and 50% in cash; an aggressive one borrows and puts 150% in it. Risk appetite changes the *amount*, not the *mix*.

### Step 7: Why practitioners don't trust the raw optimizer

The theory is clean; the practice is notorious. The inputs $\mu$ and $\Sigma$ are *estimates*, and expected returns in particular are estimated with enormous error. The optimizer doesn't know that. It treats every input as exact truth and aggressively bets on whichever assets *look* best — which are often the ones whose $\mu$ was overestimated by luck. Practitioners call this **error maximization**. Symptoms: extreme weights, big short positions, and weights that swing wildly when an input changes slightly (you'll see this in Example 3).

Standard fixes, all in daily use:
- **Constraints**: no shorting, position caps (e.g. at most 5% per stock), sector limits.
- **Better $\Sigma$**: shrinkage and factor models (Lessons 5 and 9).
- **Better $\mu$**: shrink expected returns toward a neutral prior — the idea behind the Black-Litterman model.
- **Skip $\mu$ entirely**: use the MVP or risk parity, which need only $\Sigma$ — one reason minimum-volatility funds exist as real products.

## Examples

**Example 1: Minimum-variance portfolio by hand.**
Two assets: $\sigma_1 = 0.15$, $\sigma_2 = 0.25$, $\rho = 0.2$. Covariance $\sigma_{12} = 0.2(0.15)(0.25) = 0.0075$.

$$w_1^* = \frac{0.0625 - 0.0075}{0.0225 + 0.0625 - 0.015} = \frac{0.055}{0.07} \approx 0.7857$$

so $w_2^* \approx 0.2143$. Variance: $0.7857^2(0.0225) + 0.2143^2(0.0625) + 2(0.7857)(0.2143)(0.0075) \approx 0.013890 + 0.002870 + 0.002526 = 0.019286$, giving $\sigma_{\text{MVP}} \approx 0.1389$ — lower than either asset alone.

*Why this matters on a desk:* minimum-variance equity strategies are built on exactly this calculation scaled up to hundreds of stocks, and they have historically delivered stock-market-like returns with noticeably less volatility.

**Example 2: Tangency portfolio by hand.**
Same two assets with $\mu = (0.06, 0.10)$ and $r_f = 0.02$. Excess returns: $\mu - r_f\mathbf{1} = (0.04, 0.08)$. Solve $\Sigma x = (0.04, 0.08)$ with $\Sigma = \begin{bmatrix} 0.0225 & 0.0075 \\ 0.0075 & 0.0625 \end{bmatrix}$. The determinant is $0.0225(0.0625) - 0.0075^2 = 0.00135$, so

$$x_1 = \frac{0.0625(0.04) - 0.0075(0.08)}{0.00135} = \frac{0.0019}{0.00135} \approx 1.4074, \qquad x_2 = \frac{0.0225(0.08) - 0.0075(0.04)}{0.00135} = \frac{0.0015}{0.00135} \approx 1.1111$$

Rescale to sum to one: $w_{\text{tan}} = (0.0019, 0.0015)/0.0034 = (19/34, 15/34) \approx (0.5588, 0.4412)$. Then $\mu_{\text{tan}} \approx 0.5588(0.06) + 0.4412(0.10) \approx 0.0776$, $\sigma_{\text{tan}} \approx 0.1513$, and Sharpe $\approx (0.0776 - 0.02)/0.1513 \approx 0.381$. Asset 1 alone has Sharpe $0.04/0.15 \approx 0.267$; asset 2 alone $0.08/0.25 = 0.32$.

**Example 3: Three assets in numpy, and how fragile the answer is.**
Using the three assets from Lesson 1, Example 3, compute the MVP and tangency portfolio, then nudge one expected return by one percentage point:

```python
import numpy as np

vol = np.array([0.15, 0.25, 0.10])
R = np.array([[1.0, 0.5, 0.1],
              [0.5, 1.0, -0.2],
              [0.1, -0.2, 1.0]])
Sigma = np.diag(vol) @ R @ np.diag(vol)
mu = np.array([0.07, 0.11, 0.04])
rf = 0.02
ones = np.ones(3)

x = np.linalg.solve(Sigma, ones)
w_mvp = x / x.sum()
print("MVP weights:", w_mvp.round(4), " vol:", round(np.sqrt(w_mvp @ Sigma @ w_mvp), 4))

def tangency(mu):
    x = np.linalg.solve(Sigma, mu - rf)
    return x / x.sum()

w_tan = tangency(mu)
sr = (w_tan @ mu - rf) / np.sqrt(w_tan @ Sigma @ w_tan)
print("Tangency weights:", w_tan.round(4), " Sharpe:", round(sr, 4))

mu_bumped = mu + np.array([0.01, 0.0, 0.0])   # asset 1: 7% -> 8%
print("Tangency after bump:", tangency(mu_bumped).round(4))
```

```
MVP weights: [0.1561 0.1208 0.7231]  vol: 0.0828
Tangency weights: [0.1884 0.2839 0.5278]  Sharpe: 0.4689
Tangency after bump: [0.304  0.2308 0.4653]
```

A single one-percentage-point change in one expected return — well inside the error of any real estimate — moves asset 1's tangency weight from about 19% to about 30% — a 60% increase in the position. With hundreds of assets and correlated names, the swings are far larger. This is Step 7's fragility, seen directly.

## Problems

**Problem 1.** Two uncorrelated assets have volatilities 10% and 20%. Show that the minimum-variance weight in asset 1 is $\sigma_2^2/(\sigma_1^2 + \sigma_2^2)$ when $\rho = 0$, compute it, and find the MVP volatility.

**Problem 2.** Portfolio P has expected return 10% and volatility 18%. Portfolio Q has expected return 9% and volatility 20%. Portfolio R has expected return 12% and volatility 25%. Which, if any, are clearly dominated using only these three? Can you tell whether R is on the efficient frontier from this information alone?

**Problem 3.** The risk-free rate is 2%. The tangency portfolio has expected return 9% and volatility 15%. (a) What is its Sharpe ratio? (b) An investor wants 10% volatility: how much goes in the tangency portfolio, and what expected return do they get? (c) Another wants 20% volatility: what must they do, and what is their expected return?

**Problem 4.** Using A and B from the Theory ($\mu = (0.08, 0.12)$, $\sigma_{A}^2 = 0.04$, $\sigma_B^2 = 0.09$, $\sigma_{AB} = 0.018$) and $r_f = 0.03$, verify by hand that the tangency weights are $(16/31, 15/31)$.

**Problem 5.** Explain why the minimum-variance portfolio is often preferred in practice over the tangency portfolio, even though the tangency portfolio has the highest Sharpe ratio *in theory*.

## Solutions

**Solution 1.** With $\sigma_{12} = 0$, the Step 3 formula $w^* = (\sigma_2^2 - \sigma_{12})/(\sigma_1^2 + \sigma_2^2 - 2\sigma_{12})$ becomes $\sigma_2^2/(\sigma_1^2 + \sigma_2^2)$. Numbers: $0.04/(0.01 + 0.04) = 0.8$, so 80% in asset 1, 20% in asset 2. Variance: $0.64(0.01) + 0.04(0.04) = 0.0064 + 0.0016 = 0.008$, so $\sigma_{\text{MVP}} = \sqrt{0.008} \approx 0.0894$ — below even the safer asset's 10%. Each weight is proportional to the inverse of that asset's variance ($1/0.01 = 100$ versus $1/0.04 = 25$, i.e. 4 to 1).

**Solution 2.** Q is dominated by P: P has higher expected return (10% vs 9%) *and* lower volatility (18% vs 20%). P and R don't dominate each other: R has more return but also more risk. Whether R is efficient can't be decided from three points — there might be some other combination of assets with 25% volatility and more than 12% expected return. Efficiency is always relative to the *whole* set of achievable portfolios.

**Solution 3.** (a) $\text{SR} = (0.09 - 0.02)/0.15 \approx 0.4667$. (b) $\sigma = a\sigma_{\text{tan}}$ gives $a = 0.10/0.15 = 2/3$: about 66.7% in the tangency portfolio, 33.3% in cash. Expected return $= 0.02 + (2/3)(0.07) \approx 0.0667$. (c) $a = 0.20/0.15 = 4/3$: they borrow one third of their capital at the risk-free rate and put 133.3% in the tangency portfolio. Expected return $= 0.02 + (4/3)(0.07) \approx 0.1133$. Both investors sit on the same line with slope 0.4667.

**Solution 4.** Excess returns: $(0.05, 0.09)$. Solve $\Sigma x = (0.05, 0.09)$. Determinant: $0.04(0.09) - 0.018^2 = 0.0036 - 0.000324 = 0.003276$.

$$x_A = \frac{0.09(0.05) - 0.018(0.09)}{0.003276} = \frac{0.00288}{0.003276}, \qquad x_B = \frac{0.04(0.09) - 0.018(0.05)}{0.003276} = \frac{0.0027}{0.003276}$$

The common denominator cancels when rescaling: $w_A = 0.00288/(0.00288 + 0.0027) = 0.00288/0.00558 = 16/31 \approx 0.516$, and $w_B = 0.0027/0.00558 = 15/31 \approx 0.484$. ✓

**Solution 5.** The tangency portfolio depends on expected returns $\mu$, which are extremely hard to estimate: a stock's true expected return might be 8% or 12%, and years of data can't tell those apart reliably. The optimizer then over-bets on assets whose $\mu$ happens to be overestimated, producing extreme, unstable weights (Example 3). The MVP uses only $\Sigma$, which is estimated far more accurately than $\mu$ (Lesson 9 explains why). So the MVP's "theoretically worse" Sharpe ratio is often better *out of sample*, because it isn't built on the noisiest input. Many real strategies make exactly this trade: give up the theoretical optimum to avoid estimation error.
