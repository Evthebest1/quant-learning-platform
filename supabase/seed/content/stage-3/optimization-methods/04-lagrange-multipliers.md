---
title: "Constrained Optimization with Lagrange Multipliers"
order: 4
est_minutes: 33
---

## Theory

Almost nothing on a trading desk is optimized without constraints. Portfolio weights must add up to 100%. A hedge must be beta-neutral. A risk budget must be spent exactly. The Stage 1 recipe "set the derivative to zero" ignores constraints, so it usually hands back an answer you are not allowed to use. **Lagrange multipliers** are the standard way to optimize with equality constraints, and they deliver a bonus: a number that tells you exactly how much the constraint is costing you. This lesson builds the method from a picture, then uses it to derive the most famous closed-form result in portfolio construction: the minimum-variance portfolio.

### Step 1: Why the old recipe fails

Minimize $f(x, y) = x^2 + y^2$ subject to $x + y = 10$. Think of $x$ and $y$ as two positions, $f$ as a risk measure that grows with the square of each position, and the constraint as "the total position must be 10."

Setting the gradient to zero gives $(2x, 2y) = (0, 0)$, so $x = y = 0$. Zero risk, but it violates the constraint: $0 + 0 \ne 10$. The unconstrained minimum is useless here.

For a problem this small, **substitution** works: $y = 10 - x$, so $f = x^2 + (10 - x)^2 = 2x^2 - 20x + 100$. Its derivative $4x - 20$ vanishes at $x = 5$, giving $x = y = 5$ and $f = 50$. But substitution becomes unworkable with many variables, several constraints, or a constraint you cannot solve for one variable. We need a method that treats the constraint directly.

### Step 2: The picture: tangency

Draw the **level curves** of $f$, the sets where $f$ equals a fixed value. For $f = x^2 + y^2$ these are circles centered at the origin: $f = 25$ is a circle of radius 5, $f = 50$ a circle of radius about 7.07. Now draw the constraint $x + y = 10$, a straight line.

You want the smallest circle that still touches the line. Small circles miss it entirely; large circles cut through it at two points. The smallest one that touches it does so at exactly one point, $(5, 5)$, where the circle is **tangent** to the line.

![Three concentric circles around the origin and a straight constraint line: the smallest circle sits entirely inside the line and misses it, the tangent circle touches the line at exactly one point (5,5), and the largest circle crosses the line at two points](/diagrams/stage-3/optimization-methods/04-lagrange-tangency.svg)

Why must the optimum be a tangency point? At a point where the circle *crosses* the line, you could slide along the line toward the inside of the circle and reduce $f$. Only at a tangency is there no such improving direction along the constraint.

### Step 3: Tangency in the language of gradients

Recall that the gradient of a function is perpendicular to its level curves. At a tangency, the level curve of $f$ and the constraint curve share the same tangent direction, so their perpendiculars are parallel. That is:

$$
\nabla f = \lambda \nabla h
$$

where $h(x, y) = x + y$ is the constraint function and $\lambda$ (lambda) is some number, called the **Lagrange multiplier**. It just says "one gradient is a multiple of the other."

Check at $(5, 5)$: $\nabla f = (10, 10)$ and $\nabla h = (1, 1)$, so $\nabla f = 10\,\nabla h$ with $\lambda = 10$. Now check a point that is on the line but not optimal, $(7, 3)$: $\nabla f = (14, 6)$, which is not a multiple of $(1, 1)$. And indeed, moving along the line toward $(6, 4)$ reduces $f$ from $58$ to $52$.

### Step 4: The Lagrangian recipe

To minimize $f(x)$ subject to $h(x) = c$, define the **Lagrangian**

$$
\mathcal{L}(x, \lambda) = f(x) - \lambda\,\big(h(x) - c\big)
$$

and set *all* its partial derivatives to zero: with respect to every $x_i$ (which reproduces $\nabla f = \lambda \nabla h$) and with respect to $\lambda$ (which reproduces the constraint $h(x) = c$). You get as many equations as unknowns. Solve them.

Applied to Step 1: $\mathcal{L} = x^2 + y^2 - \lambda(x + y - 10)$.

- $\partial \mathcal{L}/\partial x = 2x - \lambda = 0$
- $\partial \mathcal{L}/\partial y = 2y - \lambda = 0$
- $\partial \mathcal{L}/\partial \lambda = -(x + y - 10) = 0$

The first two give $x = y = \lambda/2$; the third gives $\lambda = 10$, so $x = y = 5$. The trick: a constrained problem in 2 variables became an unconstrained "set everything to zero" problem in 3 variables. With several constraints you add one multiplier per constraint.

The recipe finds candidates, just like $f'(x) = 0$ did in Stage 1. To be sure a candidate is a minimum you still need an argument, and the cleanest one is convexity: a convex objective with linear equality constraints has any such candidate as its global minimum (Lesson 7).

### Step 5: What $\lambda$ means: the shadow price

The multiplier is not just a bookkeeping device. It equals the rate at which the optimal value changes as you loosen the constraint:

$$
\lambda = \frac{d f^*}{d c}
$$

where $f^*(c)$ is the best achievable objective when the constraint level is $c$. Check: with $x + y = c$, the optimum is $x = y = c/2$ and $f^* = c^2/2$, whose derivative at $c = 10$ is $10$. That is exactly $\lambda$.

Economists call $\lambda$ a **shadow price**: what one more unit of the constrained resource is worth in units of the objective. On a desk, it answers questions like "how much extra risk do I take on per extra dollar of required exposure?" or "how much return am I giving up because of this compliance limit?" A constraint with a large multiplier is expensive; one with a multiplier near zero is barely costing anything.

### Step 6: The minimum-variance portfolio

Now the payoff. You have $n$ assets with covariance matrix $\Sigma$ (the $n \times n$ matrix whose diagonal holds the variances and whose off-diagonal entries hold the covariances). A portfolio with weights $w = (w_1, \dots, w_n)$ has variance $w^\top \Sigma w$. You want the fully invested portfolio with the lowest variance:

$$
\min_w \; w^\top \Sigma w \quad \text{subject to} \quad \mathbf{1}^\top w = 1
$$

where $\mathbf{1}$ is the vector of all ones, so $\mathbf{1}^\top w = w_1 + \cdots + w_n$.

One fact from matrix calculus: for a symmetric matrix $\Sigma$, the gradient of $w^\top \Sigma w$ is $2\Sigma w$. (For one asset this is just "the derivative of $\sigma^2 w^2$ is $2\sigma^2 w$.") The Lagrangian is

$$
\mathcal{L}(w, \lambda) = w^\top \Sigma w - \lambda(\mathbf{1}^\top w - 1)
$$

Setting the gradient in $w$ to zero: $2\Sigma w = \lambda \mathbf{1}$, so $w = \frac{\lambda}{2}\Sigma^{-1}\mathbf{1}$. The weights are proportional to the vector $\Sigma^{-1}\mathbf{1}$. The constraint fixes the scale: the weights must sum to 1, so divide by their sum:

$$
w^* = \frac{\Sigma^{-1}\mathbf{1}}{\mathbf{1}^\top \Sigma^{-1}\mathbf{1}}
$$

Two things worth noticing. First, expected returns do not appear at all: the minimum-variance portfolio depends only on the covariance matrix, which is estimated far more reliably than expected returns. That is a big reason practitioners like it. Second, nothing forces the weights to be positive. If two assets are highly correlated, the solution may short one to hedge the other. Forbidding that requires an inequality constraint, which is the subject of Lesson 6.

For two assets with variances $\sigma_1^2$, $\sigma_2^2$ and covariance $\sigma_{12}$, the formula works out to

$$
w_1^* = \frac{\sigma_2^2 - \sigma_{12}}{\sigma_1^2 + \sigma_2^2 - 2\sigma_{12}}, \qquad w_2^* = 1 - w_1^*
$$

## Examples

**Example 1: Two-asset minimum variance, via the Lagrangian.**
Asset 1 has volatility $0.20$, asset 2 has volatility $0.30$, correlation $0.25$. So $\sigma_1^2 = 0.04$, $\sigma_2^2 = 0.09$, and $\sigma_{12} = 0.25 \times 0.20 \times 0.30 = 0.015$.

The Lagrangian is $\mathcal{L} = 0.04w_1^2 + 0.09w_2^2 + 2(0.015)w_1w_2 - \lambda(w_1 + w_2 - 1)$. Setting partials to zero:

- $0.08w_1 + 0.03w_2 = \lambda$
- $0.18w_2 + 0.03w_1 = \lambda$

Equating: $0.05w_1 = 0.15w_2$, so $w_1 = 3w_2$. With $w_1 + w_2 = 1$: $w_2 = 0.25$, $w_1 = 0.75$. (The two-asset formula agrees: $(0.09 - 0.015)/(0.04 + 0.09 - 0.03) = 0.075/0.10 = 0.75$.)

Portfolio variance: $0.5625 \times 0.04 + 0.0625 \times 0.09 + 2 \times 0.75 \times 0.25 \times 0.015 = 0.0225 + 0.005625 + 0.005625 = 0.03375$, a volatility of $0.1837$. That is below the volatility of either asset alone: diversification, found by calculus. The multiplier is $\lambda = 0.08 \times 0.75 + 0.03 \times 0.25 = 0.0675$.

*Why this matters on a desk:* this is the core calculation behind every "risk-minimizing" allocation, and it is fast enough to rerun every day as covariances are re-estimated.

**Example 2: Three assets in code.**

```python
import numpy as np

vols = np.array([0.15, 0.20, 0.25])
corr = np.array([[1.0, 0.3, 0.2],
                 [0.3, 1.0, 0.5],
                 [0.2, 0.5, 1.0]])
Sigma = np.outer(vols, vols) * corr          # covariance matrix
ones = np.ones(3)

x = np.linalg.solve(Sigma, ones)             # Sigma^{-1} 1, without forming the inverse
w = x / (ones @ x)                           # normalize so weights sum to 1

print("weights:", np.round(w, 4), " sum =", round(w.sum(), 10))
print("portfolio vol:", round(np.sqrt(w @ Sigma @ w), 4))
print("equal-weight vol:", round(np.sqrt(ones @ Sigma @ ones) / 3, 4))
print("lambda (2 * min variance):", round(2 * w @ Sigma @ w, 6))
```

Output:

```
weights: [0.6616 0.2228 0.1156]  sum = 1.0
portfolio vol: 0.1333
equal-weight vol: 0.152
lambda (2 * min variance): 0.035515
```

The lowest-volatility asset gets the largest weight, but the others still get some: their imperfect correlation with asset 1 makes them useful diversifiers. The result, 13.33% volatility, beats both equal weighting (15.2%) and holding asset 1 alone (15%). Note the use of `np.linalg.solve` rather than computing $\Sigma^{-1}$ explicitly: solving the linear system is faster and numerically more accurate.

*Why this matters on a desk:* with hundreds of assets, this exact formula (with a better covariance estimate, see Lesson 8 on regularization) is a standard baseline that more complicated allocation methods must beat.

**Example 3: Reading the multiplier.**
In Example 1, $\lambda = 0.0675$. Why is it twice the minimum variance? Multiply the stationarity condition $2\Sigma w^* = \lambda\mathbf{1}$ on the left by $w^{*\top}$: $2\,w^{*\top}\Sigma w^* = \lambda\, \mathbf{1}^\top w^* = \lambda$. So $\lambda = 2\sigma^2_{\min}$.

Shadow-price interpretation: if the budget constraint were $w_1 + w_2 = 1 + \varepsilon$ (invest slightly more than your capital, using a little leverage), the minimum variance would rise by about $\lambda\varepsilon$. Check directly: every weight scales by $(1 + \varepsilon)$, so variance scales by $(1 + \varepsilon)^2 \approx 1 + 2\varepsilon$, giving $0.03375 + 0.0675\varepsilon$. It matches.

*Why this matters on a desk:* in larger problems with several constraints (sector limits, beta-neutrality), comparing the multipliers tells the PM which rule is costing the most risk or return, and therefore which one is worth renegotiating with the risk committee.

## Problems

**Problem 1.** Maximize $f(x, y) = xy$ subject to $x + y = 20$ using a Lagrangian. Find the optimum and $\lambda$, and verify that $\lambda$ equals $df^*/dc$ at $c = 20$ (where $c$ is the right-hand side of the constraint).

**Problem 2.** Minimize $f(x, y) = 2x^2 + 3y^2$ subject to $x + y = 10$. Find $x$, $y$, $\lambda$, and the minimum value. Then use $\lambda$ to estimate the minimum value if the constraint becomes $x + y = 10.5$, and compare with the exact value.

**Problem 3.** Asset 1 has volatility $0.20$, asset 2 has volatility $0.10$, correlation $0.3$. Find the minimum-variance weights and the resulting portfolio volatility.

**Problem 4.** Asset 1 has volatility $0.10$, asset 2 has volatility $0.20$, correlation $0.8$. Find the minimum-variance weights. Interpret the sign of $w_2$, and compute the portfolio volatility.

**Problem 5.** Use Lagrange multipliers to find the candidates for the extremes of $f(x, y) = x + y$ on the circle $x^2 + y^2 = 2$. Which is the maximum and which is the minimum? What does this tell you about using the Lagrange recipe blindly?

## Solutions

**Solution 1.** $\mathcal{L} = xy - \lambda(x + y - 20)$. Partials: $y - \lambda = 0$, $x - \lambda = 0$, $x + y = 20$. So $x = y = \lambda = 10$, and $f^* = 100$. With a general constraint level $c$, the same steps give $x = y = c/2$ and $f^*(c) = c^2/4$, so $df^*/dc = c/2 = 10$ at $c = 20$, matching $\lambda = 10$. (It is a maximum: along the line, $f = x(20 - x)$ is a downward parabola.)

**Solution 2.** $\mathcal{L} = 2x^2 + 3y^2 - \lambda(x + y - 10)$. Partials: $4x = \lambda$, $6y = \lambda$, $x + y = 10$. So $x = \lambda/4$, $y = \lambda/6$, and $\lambda(1/4 + 1/6) = 10$, i.e. $\lambda \cdot 5/12 = 10$, $\lambda = 24$. Then $x = 6$, $y = 4$, and $f^* = 2(36) + 3(16) = 120$.
Estimate for $c = 10.5$: $f^* \approx 120 + 24 \times 0.5 = 132$. Exact: scaling gives $x = 0.6c$, $y = 0.4c$, $f^*(c) = 1.2c^2$, so $f^*(10.5) = 1.2 \times 110.25 = 132.3$. The estimate is off by only 0.3, because $\lambda$ is a first-order (tangent-line) approximation.

**Solution 3.** $\sigma_1^2 = 0.04$, $\sigma_2^2 = 0.01$, $\sigma_{12} = 0.3 \times 0.20 \times 0.10 = 0.006$.

$$
w_1^* = \frac{0.01 - 0.006}{0.04 + 0.01 - 0.012} = \frac{0.004}{0.038} = 0.1053, \qquad w_2^* = 0.8947
$$

Variance: $0.1053^2(0.04) + 0.8947^2(0.01) + 2(0.1053)(0.8947)(0.006) = 0.009579$, so volatility $\approx 0.0979$, slightly below the 0.10 of asset 2 alone. A small allocation to the riskier asset still helps, because the correlation is well below 1.

**Solution 4.** $\sigma_1^2 = 0.01$, $\sigma_2^2 = 0.04$, $\sigma_{12} = 0.8 \times 0.10 \times 0.20 = 0.016$.

$$
w_1^* = \frac{0.04 - 0.016}{0.01 + 0.04 - 0.032} = \frac{0.024}{0.018} = \frac{4}{3}, \qquad w_2^* = -\frac{1}{3}
$$

The negative $w_2$ means shorting asset 2. Because the two assets are highly correlated, asset 2 acts as a hedge for asset 1: shorting a third of a unit of it cancels part of asset 1's risk, and the proceeds fund the extra third in asset 1. Variance: $(16/9)(0.01) + (1/9)(0.04) + 2(4/3)(-1/3)(0.016) = 0.017778 + 0.004444 - 0.014222 = 0.008$, volatility $\approx 0.0894$, lower than holding asset 1 alone (0.10). If shorting is not allowed, this solution is unusable, which is exactly the motivation for Lesson 6.

**Solution 5.** $\mathcal{L} = x + y - \lambda(x^2 + y^2 - 2)$. Partials: $1 = 2\lambda x$, $1 = 2\lambda y$, and $x^2 + y^2 = 2$. The first two give $x = y = 1/(2\lambda)$; the constraint gives $2x^2 = 2$, so $x = \pm 1$. Candidates: $(1, 1)$ with $f = 2$ and $\lambda = 1/2$, and $(-1, -1)$ with $f = -2$ and $\lambda = -1/2$. The first is the maximum and the second the minimum. The lesson: the Lagrange conditions find every tangency point, whether it is a maximum, a minimum, or neither. You must still compare candidates (or use a convexity argument) to know which one you want.
