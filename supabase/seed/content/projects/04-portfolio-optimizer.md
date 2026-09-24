---
title: "Portfolio Optimizer"
slug: "portfolio-optimizer"
order: 4
description: "Build a Markowitz mean-variance optimizer that traces the efficient frontier, finds the minimum-variance and tangency portfolios, and handles real-world constraints."
tools_tags: ["numpy", "scipy", "markowitz", "efficient-frontier", "quadratic-programming", "covariance"]
milestones:
  - "Set up expected returns and a covariance matrix, and compute portfolio return and volatility"
  - "Derive the global minimum-variance portfolio in closed form"
  - "Derive the tangency (maximum Sharpe) portfolio and the capital market line"
  - "Trace the unconstrained efficient frontier analytically"
  - "Re-solve the frontier numerically with scipy and confirm it matches"
  - "Add long-only and weight-cap constraints and compare the constrained frontier"
  - "Estimate inputs from simulated returns and measure estimation error"
  - "Stress the optimizer with noisy inputs and write up its sensitivity"
---

## Goal

Build a portfolio optimizer that answers the question at the heart of modern portfolio theory: for a given level of risk, which mix of assets gives the highest expected return? You will compute the efficient frontier both analytically (with linear algebra) and numerically (with a constrained solver), locate the two portfolios everyone quotes (global minimum variance and maximum Sharpe), and add the constraints real portfolios live under.

Then you will break it on purpose. Mean-variance optimization is famous for turning small errors in expected returns into wild, concentrated weights. Seeing that happen in your own code, with inputs estimated from simulated data, is the most useful lesson in the project.

Background lessons: "Portfolio Return and Risk", "Diversification: Why Combining Assets Reduces Risk", "Mean-Variance Optimization and the Efficient Frontier", "Sharpe Ratio and Performance Metrics" and "Estimating Covariance in Practice" in Portfolio Theory and Risk (Stage 3); "Constrained Optimization with Lagrange Multipliers" and "Quadratic Programming and Portfolio Construction" in Optimization Methods (Stage 3); "Quadratic Forms and Portfolio Variance" in Linear Algebra Essentials (Stage 1).

## Requirements

Notation follows the mean-variance lesson: weights $w$, expected returns $\mu$, covariance $\Sigma$, portfolio return $\mu_p = w^T\mu$ and volatility $\sigma_p = \sqrt{w^T\Sigma w}$. Weights sum to one: $w^T\mathbf{1} = 1$.

Reference universe (annualised), used for every check below:

- Expected returns $\mu = (0.06, 0.08, 0.10, 0.12)$
- Volatilities $(0.10, 0.15, 0.20, 0.25)$
- Correlations: 0.3 between assets 1 and 2, 0.2 between 1 and 3, 0.1 between 1 and 4, 0.4 between 2 and 3, 0.2 between 2 and 4, 0.5 between 3 and 4
- Risk-free rate 2%

1. `port_stats(w, mu, Sigma)` returns $(\mu_p, \sigma_p)$. Check: the equal-weight portfolio has return 9.00% and volatility about 12.40%.
2. `min_variance(Sigma)` returns the global minimum-variance (GMV) portfolio $w = \Sigma^{-1}\mathbf{1} / (\mathbf{1}^T\Sigma^{-1}\mathbf{1})$.
   - Check: weights about (0.713, 0.182, 0.040, 0.066), return about 6.92%, volatility about 9.09%.
   - The GMV volatility must be below the lowest single-asset volatility (10%): that is diversification at work.
3. `tangency(mu, Sigma, rf)` returns the maximum-Sharpe portfolio $w \propto \Sigma^{-1}(\mu - r_f\mathbf{1})$, rescaled to sum to one.
   - Check: weights about (0.479, 0.237, 0.105, 0.179), return about 7.97%, volatility about 10.02%, Sharpe ratio about 0.596.
   - No other portfolio on your frontier grid may have a higher Sharpe ratio.
4. `frontier_analytic(mu, Sigma, targets)` returns the minimum volatility for each target return using the closed-form two-constraint Lagrangian solution.
   - Check: at a 9% target, volatility is about 12.33% with weights about (0.250, 0.290, 0.170, 0.290). Note that equal weight (12.40%) is close to, but not on, the frontier.
   - Check: at an 11% target, the unconstrained solution shorts asset 1 (weight about -0.194) and has volatility about 18.68%.
5. `frontier_numeric(mu, Sigma, targets, bounds)` solves the same problem with `scipy.optimize.minimize` (method `SLSQP`). Without bounds it matches the analytic frontier to at least 4 decimal places in volatility (tighten `ftol` if needed).
6. **Constraints.** With long-only bounds $0 \le w_i \le 1$:
   - At 9% the answer is unchanged (the unconstrained weights are already positive).
   - At 11% volatility rises to about 19.22%, with asset 1 at zero weight. The constrained frontier must never lie below the unconstrained one.
   - A 13% target is infeasible (the highest-returning asset earns 12%); your function must detect and report this rather than return a solver's garbage.
7. A plot shows: individual assets as points, the unconstrained and long-only frontiers, the GMV and tangency portfolios, and the capital market line from $(0, r_f)$ through the tangency portfolio.
8. **Estimation error.** Simulate 5 years of daily returns from the reference $\mu$ and $\Sigma$ (multivariate normal, scaled to daily), re-estimate both, re-optimize, and report how far the estimated tangency weights are from the true ones. Repeat for 100 simulated histories and show the spread of weights.

## Suggested approach

1. **Build inputs.** Turn volatilities and the correlation matrix into $\Sigma = D\,C\,D$, where $D$ is the diagonal matrix of volatilities. Check that $\Sigma$ is symmetric and positive definite (all eigenvalues positive).
2. **Portfolio statistics.** Implement `port_stats` and test it on equal weights.
3. **GMV in closed form.** Minimise $w^T\Sigma w$ subject to $w^T\mathbf{1} = 1$ with one Lagrange multiplier. Use `np.linalg.solve` rather than explicitly inverting $\Sigma$ when you can.
4. **Tangency portfolio.** Implement the formula, then verify it by brute force: evaluate the Sharpe ratio along a fine frontier grid and confirm the maximum is at your tangency point.
5. **Analytic frontier.** With the scalars $A = \mathbf{1}^T\Sigma^{-1}\mathbf{1}$, $B = \mathbf{1}^T\Sigma^{-1}\mu$, $C = \mu^T\Sigma^{-1}\mu$ and $D = AC - B^2$, the minimum variance for target $m$ is $(Am^2 - 2Bm + C)/D$. Derive this from the Lagrangian yourself before using it.
6. **Numerical frontier.** Loop over targets, calling `minimize` with an equality constraint for the budget and one for the target return. Compare with step 5.
7. **Constraints.** Add `bounds`, then try a 40% cap per asset. Explain in a markdown cell why constrained frontiers bend away from the unconstrained one at high target returns.
8. **Plot.** Put everything on one risk/return chart as described in requirement 7.
9. **Estimation error experiment.** Simulate histories, re-estimate, re-optimize, and plot a histogram of each asset's tangency weight. Compare how much the weights move when you estimate $\mu$ versus when you give the optimizer the true $\mu$ and only estimate $\Sigma$. This shows which input causes the instability.

## Stretch goals

- Implement shrinkage of the covariance matrix towards a constant-correlation target and compare out-of-sample volatility of the resulting GMV portfolios (see "Estimating Covariance in Practice").
- Add a risk-aversion formulation: maximise $w^T\mu - \frac{\lambda}{2} w^T\Sigma w$ and show how varying $\lambda$ traces the same frontier.
- Implement risk parity (equal risk contribution) and compare it to GMV and equal weight.
- Resampled efficiency: average the optimal weights across the 100 simulated histories and compare stability with the single-history optimum.
- Add a turnover penalty relative to current weights and show how it dampens rebalancing.

## Tools & libraries

- `numpy` for linear algebra (`solve`, `inv`, `eigvalsh`) and simulation (`multivariate_normal`)
- `scipy.optimize.minimize` (SLSQP) for constrained optimisation
- `matplotlib` for the frontier chart and weight histograms

## Resources & data

The reference universe above is deliberately synthetic so every number can be checked. For a realistic extension, paste a small public CSV of monthly returns for a handful of asset-class indices or ETFs into the notebook as a string, estimate $\mu$ and $\Sigma$ from it, and compare the resulting frontier with the synthetic one. Annualise consistently: multiply mean daily returns by 252 and the daily covariance by 252 (or monthly figures by 12).

## Starter code

```python
import numpy as np
from scipy.optimize import minimize

mu = np.array([0.06, 0.08, 0.10, 0.12])
vol = np.array([0.10, 0.15, 0.20, 0.25])
corr = np.array([[1.0, 0.3, 0.2, 0.1],
                 [0.3, 1.0, 0.4, 0.2],
                 [0.2, 0.4, 1.0, 0.5],
                 [0.1, 0.2, 0.5, 1.0]])
Sigma = np.diag(vol) @ corr @ np.diag(vol)
rf = 0.02

def port_stats(w, mu, Sigma):
    return w @ mu, np.sqrt(w @ Sigma @ w)

def min_variance(Sigma):
    ones = np.ones(len(Sigma))
    x = np.linalg.solve(Sigma, ones)
    return x / x.sum()

def tangency(mu, Sigma, rf):
    # TODO: solve Sigma x = (mu - rf), rescale to sum to 1
    raise NotImplementedError

def frontier_numeric(mu, Sigma, target, bounds=None):
    n = len(mu)
    cons = [{"type": "eq", "fun": lambda w: w.sum() - 1},
            {"type": "eq", "fun": lambda w: w @ mu - target}]
    res = minimize(lambda w: w @ Sigma @ w, np.ones(n) / n, method="SLSQP",
                   bounds=bounds, constraints=cons, options={"ftol": 1e-12})
    # TODO: check res.success and feasibility before trusting res.x
    return res.x

print("equal weight:", np.round(port_stats(np.ones(4) / 4, mu, Sigma), 4))  # (0.09, 0.124)
w_gmv = min_variance(Sigma)
print("GMV:", np.round(w_gmv, 3), np.round(port_stats(w_gmv, mu, Sigma), 4))
```
