---
title: "Quadratic Programming and Portfolio Construction"
order: 6
est_minutes: 33
---

## Theory

In Lesson 4 the minimum-variance portfolio came out as a neat formula, and in Problem 4 of that lesson it told you to short an asset. Many funds cannot short at all, and every fund has position limits. Once you add "no weight below 0" and "no weight above 10%," the formula no longer applies. Portfolio variance is quadratic in the weights and these rules are linear, so the problem becomes a **quadratic program** (QP). QPs are the workhorse of real-world portfolio construction, and this lesson shows how they behave, how to read their solutions, and how to solve them in Python.

### Step 1: What a quadratic program is

A **quadratic program** has a quadratic objective and linear constraints:

$$
\begin{aligned}
\min_{x} \quad & \tfrac{1}{2}x^\top Q x + c^\top x \\
\text{s.t.} \quad & A x \le b, \quad E x = d
\end{aligned}
$$

Here $Q$ is a symmetric matrix (it holds the "squared" and "cross" terms), $c$ is a vector (the linear terms), and the constraints are exactly the kind you saw in LPs. The $\tfrac{1}{2}$ is only there so the gradient comes out tidy: $\nabla\big(\tfrac{1}{2}x^\top Q x + c^\top x\big) = Qx + c$.

The minimum-variance problem fits with $Q = 2\Sigma$ and $c = 0$. The mean-variance problem, "maximize expected return minus a penalty for variance," fits too, as we will see in Step 5. When $Q$ has no negative eigenvalues (always true for a covariance matrix), the QP is convex, and solvers find the global optimum reliably.

### Step 2: The optimum is no longer at a corner

In an LP, the level sets of the objective are straight lines, so the optimum sits at a vertex. In a QP they are curved: for variance, they are ellipses (ellipsoids in higher dimension) around the unconstrained minimum. Picture shrinking an ellipse around the unconstrained optimum until it just touches the feasible polygon. It can touch at a vertex, along the middle of an edge, or not at all, if the unconstrained optimum is already inside the polygon.

A tiny example: minimize $(x - 1)^2 + (y - 1)^2$ subject to $x + y \le 1$. The unconstrained optimum $(1, 1)$ violates the constraint. The closest feasible point is where the circle around $(1, 1)$ touches the line $x + y = 1$: at $(0.5, 0.5)$, the middle of the edge, not a corner.

![Concentric circles around the unconstrained optimum (1,1), shrinking until the smallest one just touches the constraint line at (0.5, 0.5) — the middle of the edge, not a corner](/diagrams/stage-3/optimization-methods/06-qp-edge-optimum.svg)

So you cannot solve QPs by checking vertices; you need the conditions in Step 4.

### Step 3: Constraints kick in only when violated

Here is the most useful intuition for portfolio QPs. Take two assets with volatilities $0.10$ and $0.20$, correlation $0.8$. Lesson 4 gave the unconstrained minimum-variance weights $(4/3, -1/3)$: short the riskier asset as a hedge. Now add the long-only rule $w_i \ge 0$.

The optimizer wants $w_2$ negative, so the constraint $w_2 \ge 0$ binds: $w_2 = 0$. With the budget, $w_1 = 1$. Portfolio volatility is $0.10$, higher than the $0.0894$ of the short-allowed solution. That difference is the cost of the long-only rule.

In general: first compute the unconstrained solution. Constraints it already satisfies play no role. Constraints it violates will typically bind, and the remaining weights re-optimize around them. This is not a guaranteed shortcut (fixing one violation can create another), which is why we need a precise test.

### Step 4: The optimality test (KKT conditions, in plain language)

For the long-only minimum-variance problem with budget $\sum_i w_i = 1$, define the **marginal variance** of asset $i$ as the $i$-th entry of $2\Sigma w$. It measures how much portfolio variance increases per small increase in $w_i$. At the optimum there is a number $\lambda$ (the budget's multiplier from Lesson 4) such that:

- Every asset held strictly between its bounds has marginal variance exactly $\lambda$. If one held asset had a lower marginal variance than another, you could shift a little weight toward it and lower total variance.
- Every asset at 0 has marginal variance $\ge \lambda$. Adding it would increase variance more than the alternatives, so staying at 0 is right.
- Every asset at its upper cap has marginal variance $\le \lambda$. It would like more weight, but the cap forbids it.

These are the **Karush-Kuhn-Tucker (KKT) conditions** for this problem. They generalize "gradient equals zero" and Lagrange's "$\nabla f = \lambda\nabla h$" to inequality constraints. Each inequality gets its own multiplier, which is zero unless the constraint binds (complementary slackness, as in LPs). For a convex QP, a point satisfying them is guaranteed to be the global optimum.

Check the two-asset case at $w = (1, 0)$: $\Sigma = \begin{pmatrix} 0.01 & 0.016 \\ 0.016 & 0.04 \end{pmatrix}$, so $2\Sigma w = (0.02, 0.032)$. Asset 1 is held, so $\lambda = 0.02$. Asset 2 sits at 0 with marginal variance $0.032 \ge 0.02$. Conditions satisfied: $(1, 0)$ is optimal.

### Step 5: Mean-variance with risk aversion

The minimum-variance portfolio ignores expected returns. The classic Markowitz formulation trades them off:

$$
\max_w \; \mu^\top w - \frac{\gamma}{2} w^\top \Sigma w
$$

where $\mu$ is the vector of expected returns and $\gamma > 0$ is the **risk-aversion** parameter: larger $\gamma$ means variance is penalized more heavily. Flipping the sign gives a QP of the form in Step 1. For a single asset with no constraints, setting the derivative $\mu - \gamma\sigma^2 w$ to zero gives

$$
w^* = \frac{\mu}{\gamma\sigma^2}
$$

More expected return, more weight; more variance or more risk aversion, less weight. With several assets and no constraints, the same algebra gives $w^* = \frac{1}{\gamma}\Sigma^{-1}\mu$. With constraints such as position caps, you solve the QP numerically.

### Step 6: Why constraints are also a safety device

Expected returns are estimated with huge error, and covariances with considerable error. An unconstrained optimizer does not know that. It treats every estimate as truth and bets heavily on whichever assets *look* best, which are disproportionately the ones whose estimates happen to be too optimistic. Practitioners call this "error maximization." Long-only rules and position caps limit how far the optimizer can chase noise. Real portfolios are therefore built with QPs that include caps, sector limits, turnover limits, and a tracking-error budget, solved by dedicated QP solvers (OSQP, Gurobi, MOSEK, or the modeling library `cvxpy` in Python). For small problems, `scipy.optimize.minimize` with the SLSQP method, which handles bounds and equality constraints, is enough.

## Examples

**Example 1: Three assets, three rule sets.**
Assets 1 and 2 are highly correlated (0.9), with asset 1 the less volatile. The unconstrained solution should short asset 2 as a hedge. We compare the budget-only solution, a long-only solution, and a long-only solution with a 50% cap per asset.

```python
import numpy as np
from scipy.optimize import minimize

vols = np.array([0.10, 0.12, 0.20])
corr = np.array([[1.0, 0.9, 0.3],
                 [0.9, 1.0, 0.4],
                 [0.3, 0.4, 1.0]])
Sigma = np.outer(vols, vols) * corr
ones = np.ones(3)

def variance(w):
    return w @ Sigma @ w

def min_variance(upper):
    res = minimize(variance, x0=ones / 3, method="SLSQP",
                   bounds=[(0.0, upper)] * 3,
                   constraints=[{"type": "eq", "fun": lambda w: w.sum() - 1}],
                   options={"ftol": 1e-14})
    return res.x

x = np.linalg.solve(Sigma, ones)             # budget only: closed form
cases = [("budget only", x / x.sum()),
         ("long-only", min_variance(1.0)),
         ("long-only, cap 0.5", min_variance(0.5))]

for name, w in cases:
    w = np.round(w, 4) + 0.0                 # + 0.0 turns -0.0 into 0.0
    print(f"{name:20s} w={w}  vol={np.sqrt(variance(w)):.4f}")
```

Output:

```
budget only          w=[ 1.2857 -0.4221  0.1364]  vol=0.0955
long-only            w=[0.8947 0.     0.1053]  vol=0.0979
long-only, cap 0.5   w=[0.5    0.3636 0.1364]  vol=0.1041
```

Each added rule shrinks the feasible set, so the minimum volatility can only rise: $0.0955 \to 0.0979 \to 0.1041$. Look at what the constraints do. Long-only removes the short in asset 2 and, since asset 2 then adds nothing, drops it to exactly 0. The 50% cap then limits asset 1, and the freed weight flows to asset 2, the closest substitute for asset 1.

*Why this matters on a desk:* the volatility increase from each rule is the concrete "cost" of that rule in risk terms, which is exactly the number a PM needs when arguing with compliance about whether a limit is worth having.

**Example 2: Verifying the KKT conditions.**
For the long-only solution $w = (17/19, 0, 2/19) \approx (0.8947, 0, 0.1053)$, compute $2\Sigma w$ using $\Sigma$ from Example 1 (entries: $\Sigma_{11} = 0.01$, $\Sigma_{12} = 0.0108$, $\Sigma_{13} = 0.006$, $\Sigma_{22} = 0.0144$, $\Sigma_{23} = 0.0096$, $\Sigma_{33} = 0.04$):

- Asset 1: $2(0.01 \times 17/19 + 0.006 \times 2/19) = 2 \times 0.182/19 = 0.019158$
- Asset 2: $2(0.0108 \times 17/19 + 0.0096 \times 2/19) = 2 \times 0.2028/19 = 0.021347$
- Asset 3: $2(0.006 \times 17/19 + 0.04 \times 2/19) = 2 \times 0.182/19 = 0.019158$

The two held assets have equal marginal variance, $\lambda = 0.019158$. Asset 2, at zero, has a higher marginal variance, $0.021347 \ge \lambda$. All conditions hold, so this is the global optimum. (It is also exactly the two-asset minimum-variance portfolio of assets 1 and 3, which you computed in Lesson 4, Problem 3, with the assets in the other order: once asset 2 is out, the problem reduces to the other two.)

For the capped solution $(0.5, 0.3636, 0.1364)$, the marginal variances are $(0.019491, 0.023891, 0.023891)$. Assets 2 and 3 are interior and equal, and asset 1, at its cap, has a *lower* marginal variance: it would like more weight but is not allowed it. Again consistent with the conditions.

*Why this matters on a desk:* when a solver returns weights, checking these conditions is how you confirm it actually converged rather than stopped early, a quick sanity test worth building into any production optimizer.

**Example 3: Mean-variance with a position cap.**
Two uncorrelated assets: $\mu = (0.08, 0.05)$, volatilities $(0.20, 0.10)$, risk aversion $\gamma = 5$. No budget constraint (the rest sits in cash), but each weight must lie in $[0, 0.5]$.

Because the assets are uncorrelated, the objective splits into one term per asset, and each has $w_i^* = \mu_i/(\gamma\sigma_i^2)$:

- Asset 1: $0.08/(5 \times 0.04) = 0.4$, within the cap.
- Asset 2: $0.05/(5 \times 0.01) = 1.0$, above the cap, so it is clipped to $0.5$.

Objective at $(0.4, 0.5)$: $0.032 + 0.025 - 2.5(0.16 \times 0.04 + 0.25 \times 0.01) = 0.057 - 0.02225 = 0.03475$, versus $0.041$ at the unconstrained $(0.4, 1.0)$. At $w_2 = 0.5$ the derivative of the objective in $w_2$ is $0.05 - 5 \times 0.01 \times 0.5 = 0.025 > 0$: the objective still wants more of asset 2, which is why the cap binds, and $0.025$ is that cap's shadow price.

*Why this matters on a desk:* the low-volatility asset gets the huge unconstrained weight because a small variance makes it look like a sure thing. That is exactly the kind of estimate you should trust least, and the cap is what keeps the portfolio from concentrating on it.

## Problems

**Problem 1.** Minimize $(x - 1)^2 + (y - 1)^2$ subject to (a) $x + y \le 1$, (b) $x + y \le 3$. In each case, give the solution, say whether the constraint binds, and whether the solution is at a vertex of the feasible region.

**Problem 2.** A single risky asset has $\mu = 0.06$ and $\sigma = 0.20$. (a) Find the mean-variance optimal weight for $\gamma = 3$. (b) Find it for $\gamma = 1$. (c) If leverage is forbidden ($w \le 1$), what is the constrained solution in (b)?

**Problem 3.** Two assets have volatilities $0.15$ and $0.25$ and correlation $0.9$. (a) Find the unconstrained (budget-only) minimum-variance weights. (b) Find the long-only solution and verify it with the KKT conditions. (c) Add the cap $w_i \le 0.8$. What is the solution and its volatility?

**Problem 4.** A long-only minimum-variance solver returns weights for four assets, with marginal variances $2\Sigma w$ as follows: asset A, weight 0.5, marginal 0.030; asset B, weight 0.3, marginal 0.030; asset C, weight 0.2, marginal 0.034; asset D, weight 0, marginal 0.041. Is this solution optimal? If not, which trade would improve it?

**Problem 5.** Explain in your own words why an unconstrained mean-variance optimizer tends to produce extreme weights when fed estimated expected returns, and why position caps help even if you have no regulatory reason to impose them.

## Solutions

**Solution 1.** (a) The unconstrained minimum $(1, 1)$ has $x + y = 2 > 1$, so the constraint binds. On the line $x + y = 1$, by symmetry (or with a Lagrangian: $2(x - 1) = \lambda$, $2(y - 1) = \lambda$ gives $x = y$), the solution is $(0.5, 0.5)$, with objective $0.25 + 0.25 = 0.5$. The feasible region $x + y \le 1$ is a half-plane with no vertices at all, and the solution is simply on its boundary edge: a QP optimum need not be at a corner.
(b) $(1, 1)$ satisfies $x + y = 2 \le 3$, so it is feasible and the constraint does not bind. The solution is $(1, 1)$ with objective 0, in the interior of the feasible set.

**Solution 2.** (a) $w^* = 0.06/(3 \times 0.04) = 0.5$.
(b) $w^* = 0.06/(1 \times 0.04) = 1.5$: a less risk-averse investor wants 150%, i.e. leverage.
(c) The objective $0.06w - 0.02w^2$ is a downward parabola peaking at $1.5$, so it is increasing on $[0, 1]$. The constrained optimum is $w = 1$, where the cap binds. The derivative there is $0.06 - 0.04 \times 1 = 0.02 > 0$, the cap's shadow price.

**Solution 3.** $\sigma_1^2 = 0.0225$, $\sigma_2^2 = 0.0625$, $\sigma_{12} = 0.9 \times 0.15 \times 0.25 = 0.03375$.
(a) $w_1^* = (0.0625 - 0.03375)/(0.0225 + 0.0625 - 0.0675) = 0.02875/0.0175 = 1.642857$, $w_2^* = -0.642857$.
(b) The unconstrained solution shorts asset 2, so try $w = (1, 0)$. Then $2\Sigma w = (2 \times 0.0225, 2 \times 0.03375) = (0.045, 0.0675)$. Asset 1 is held, so $\lambda = 0.045$; asset 2 is at 0 with marginal $0.0675 \ge 0.045$. KKT holds: $(1, 0)$ is optimal, volatility $0.15$.
(c) Now $w_1 \le 0.8$ and $w_2 \le 0.8$ with $w_1 + w_2 = 1$, so $w_1 \in [0.2, 0.8]$. Variance as a function of $w_1$ is a convex parabola with its minimum at $1.64$, so it is decreasing on $[0.2, 0.8]$ and the solution is $w = (0.8, 0.2)$. Variance: $0.64 \times 0.0225 + 0.04 \times 0.0625 + 2 \times 0.8 \times 0.2 \times 0.03375 = 0.0144 + 0.0025 + 0.0108 = 0.0277$, volatility $\approx 0.1664$. (KKT check: $2\Sigma w = (0.0495, 0.079)$; asset 2 is interior so $\lambda = 0.079$, and asset 1, at its cap, has $0.0495 \le 0.079$.)

**Solution 4.** Not optimal. Assets A, B, and C are all held strictly between their bounds (assuming no caps bind), so they should share the same marginal variance. C's is higher (0.034 vs 0.030), so shifting a little weight from C to A or B lowers total variance: the change is roughly $(0.030 - 0.034) \times \text{(amount shifted)} < 0$. Asset D, at zero with marginal $0.041 \ge 0.030$, correctly stays out. The improving trade: sell some C, buy A and/or B, until the marginals of the held assets equalize (or C hits zero).

**Solution 5.** The optimizer treats estimated expected returns as exact. Assets whose estimates are too high by chance look like unusually good bets, so the optimizer loads up on them, often by shorting assets whose estimates are too low. The largest positions therefore tend to line up with the largest estimation errors, and the portfolio's actual performance is much worse than the optimizer promised. Unconstrained solutions also tend to be highly leveraged, since pairs of similar assets can be traded against each other to exploit tiny estimated return differences. Position caps limit how much of the portfolio any single, possibly wrong, estimate can drive, which reduces the damage from estimation error at the cost of a slightly worse *estimated* objective. It is a deliberate trade: give up a little on paper to gain robustness in reality.
