---
title: "Risk Model"
slug: "risk-model"
order: 5
description: "Build a portfolio risk engine that measures VaR and expected shortfall three ways, backtests them, and decomposes risk into factor and asset contributions."
tools_tags: ["numpy", "pandas", "scipy", "var", "expected-shortfall", "factor-model"]
milestones:
  - "Simulate fat-tailed daily returns for a small portfolio driven by known factors"
  - "Compute parametric (normal) VaR and expected shortfall and check them against closed-form values"
  - "Compute historical-simulation VaR and ES and compare with the normal model"
  - "Compute Monte Carlo VaR and ES from a fitted distribution"
  - "Backtest VaR with breach counting and the Kupiec test"
  - "Build a factor covariance model from exposures, factor covariance and specific risk"
  - "Decompose portfolio volatility into asset and factor contributions that sum exactly"
  - "Run stress scenarios and produce a one-page risk report"
---

## Goal

Build the core of a risk desk's toolkit. Your engine will answer two questions every morning: "How much could this portfolio lose on a bad day?" and "Where is that risk coming from?" The first is answered with Value at Risk (VaR) and expected shortfall (ES), computed three different ways so you can see how the modelling choice changes the answer. The second is answered with a factor model that splits total volatility into market-wide sources and stock-specific noise, and attributes it to individual positions.

You will generate the data yourself, with deliberately fat tails, so you can watch the normal distribution underestimate risk and then verify that your backtest catches it.

Background lessons: "Value at Risk", "Expected Shortfall and Stress Testing", "Factor Models", "Portfolio Return and Risk" and "Estimating Covariance in Practice" in Portfolio Theory and Risk (Stage 3); "Fat Tails, Skewness, and Kurtosis" in Probability and Distributions (Stage 1); "Volatility Clustering and GARCH" in Time Series Analysis (Stage 3); "Tail Risk and Correlation Breakdown" and "The Risk Function and Limits" in Risk Management in Practice (Stage 4).

## Requirements

Notation follows the VaR and ES lessons: $V$ is today's portfolio value, the loss is $L = -\Delta V$ (positive means money lost), and at confidence level $\alpha$ (e.g. 0.99), $\text{VaR}_\alpha$ is the loss exceeded with probability $1 - \alpha$, and $\text{ES}_\alpha = E[L \mid L \ge \text{VaR}_\alpha]$.

Reference portfolio for the parametric checks: \$1,000,000 with a daily return volatility of 1.5% and zero mean.

1. `parametric_var_es(V, sigma, alpha)` implements the normal model: $\text{VaR}_\alpha = z_\alpha\, \sigma V$ and $\text{ES}_\alpha = \sigma V\, \varphi(z_\alpha) / (1 - \alpha)$.
   - Check: 99% one-day VaR is about \$34,895 and 99\% ES is about \$39,978.
   - Check: 97.5% ES is about \$35,067, very close to the 99% VaR. This is why regulators could swap 99% VaR for 97.5% ES without a large jump in the headline number.
   - Check: square-root-of-time scaling gives a 10-day 99% VaR of about \$110,348. State in a comment which assumptions this scaling relies on.
2. `historical_var_es(losses, alpha)` uses the empirical quantile of the loss sample and the mean of losses at or beyond it.
3. **Fat-tail check.** Simulate 200,000 daily returns from a Student-t distribution with 4 degrees of freedom, rescaled to the same 1.5% daily volatility. Exact values for that distribution are 99% VaR about \$39,700 and 99\% ES about \$55,400; your historical estimates must land within a few percent of these. Report how much the normal model understates each (roughly 12% for VaR but about 28% for ES): tails hurt ES far more than VaR.
4. `monte_carlo_var_es(...)` fits a distribution (normal and Student-t) to a return history, simulates at least 100,000 outcomes, and returns VaR and ES. The Student-t fit should land much closer to the historical ES than the normal fit on the fat-tailed data.
5. `kupiec_test(breaches, n, alpha)` returns the likelihood-ratio statistic and p-value (chi-squared with 1 degree of freedom) for the observed breach count.
   - Check: over 250 days at 99%, the expected number of breaches is 2.5. The one-sided binomial probability of 6 or more breaches under a correct model is about 4.1% (`scipy.stats.binom.sf(5, 250, 0.01)`) — a different, stricter statistic than `kupiec_test`'s own LR/chi-squared p-value, which for exactly 6 breaches comes out closer to 5.9%. Either way, 6 breaches is borderline evidence the model is too optimistic.
   - Backtest the normal VaR on your fat-tailed series with a rolling 250-day estimation window and report breach counts and the test result.
6. **Factor model.** Build the asset covariance matrix as $\Sigma = B\,\Sigma_f B^T + D$, where $B$ is the exposure matrix (assets by factors), $\Sigma_f$ the factor covariance, and $D$ the diagonal matrix of specific variances. Reference inputs (annualised):
   - Exposures: asset 1 has (1.1, 0.3), asset 2 has (0.9, -0.2), asset 3 has (1.3, 0.6) to (market, style)
   - Factor variances 0.04 and 0.01, factor covariance 0.005
   - Specific variances 0.03, 0.02, 0.05
   - Portfolio weights $w = (0.5, 0.3, 0.2)$
   - Check: portfolio exposures $B^T w$ are (1.08, 0.21) and portfolio volatility is about 24.63%.
7. **Risk decomposition.** The factor share of variance $w^T B\,\Sigma_f B^T w / \sigma_p^2$ is about 81.4% and the specific share about 18.6%. Asset contributions to volatility, $w_i (\Sigma w)_i / \sigma_p$, are about 0.1338, 0.0540 and 0.0585 (54.3%, 21.9%, 23.7% of the total). Assert that the contributions sum to $\sigma_p$ to within $10^{-12}$.
8. **Stress scenarios.** Apply at least three hand-written factor shocks (for example, market -10% with style +3%) and report the resulting portfolio P&L in dollars through the factor exposures.
9. A final risk report cell prints a clean table: VaR and ES by method, backtest results, factor versus specific split, top risk contributor, and the worst stress scenario.

## Suggested approach

1. **Simulate returns.** Generate factor returns (Student-t shocks, correlated using a Cholesky factor of $\Sigma_f$), then asset returns as exposures times factor returns plus specific noise. Scale annual figures to daily by dividing variances by 252.
2. **Parametric model.** Implement requirement 1 with `scipy.stats.norm.ppf` and `norm.pdf`. Check all four reference numbers before moving on.
3. **Historical simulation.** Convert returns to losses in dollars, take `np.quantile`, average the tail. Remember that the loss is the negative of the return times $V$.
4. **Fat tails.** Run the Student-t experiment in requirement 3 and put the three sets of numbers (normal, t exact, historical) in one table.
5. **Monte Carlo.** Fit a Student-t with `scipy.stats.t.fit`, simulate, and compare to the normal fit.
6. **Rolling backtest.** Each day, estimate volatility from the previous 250 days only, forecast tomorrow's VaR, and record whether the realised loss exceeded it. Count breaches and run Kupiec.
7. **Factor covariance.** Build $\Sigma$ from $B$, $\Sigma_f$ and $D$. Then estimate $B$ from your simulated data by regressing each asset on the factor returns and compare with the true exposures.
8. **Euler decomposition.** Because volatility is homogeneous of degree one in the weights, the marginal contributions times the weights add up exactly to the total. Implement it for assets and for factors plus specific risk.
9. **Stress tests and report.** Push factor shocks through $B^T w$, then assemble the report.

## Stretch goals

- Replace the constant-volatility forecast with an exponentially weighted (EWMA, $\lambda = 0.94$) or GARCH(1,1) forecast and compare breach counts.
- Add Christoffersen's independence test: breaches from a good model should not cluster.
- Estimate the factor model from data with PCA instead of known factors (see "Principal Component Analysis: Intuition and Mechanics" in Linear Algebra Essentials, Stage 1) and compare the variance explained.
- Add an options position and compute delta-gamma VaR versus full revaluation (see "Risk of an Options Book" in Risk Management in Practice, Stage 4).
- Compute component ES (each asset's contribution to expected shortfall) by averaging asset losses on tail days.

## Tools & libraries

- `numpy` for simulation, Cholesky factors and linear algebra
- `scipy.stats` (`norm`, `t`, `chi2`) for quantiles, fitting and the Kupiec p-value
- `pandas` for rolling windows and the final report table
- `matplotlib` for loss histograms with VaR/ES lines and a breach timeline

## Resources & data

All data is simulated so the true distribution is known. For a realistic extension, paste a small public CSV of daily index returns (for example a few years of a broad equity index) into the notebook as a string and run the same three VaR methods and the backtest on it. Crisis periods in real data make the gap between the normal model and historical ES very visible.

## Starter code

```python
import numpy as np
from scipy.stats import norm, t

V, sigma, alpha = 1_000_000, 0.015, 0.99

def parametric_var_es(V, sigma, alpha):
    z = norm.ppf(alpha)
    return z * sigma * V, sigma * V * norm.pdf(z) / (1 - alpha)

def historical_var_es(losses, alpha):
    # TODO: empirical quantile and tail mean
    raise NotImplementedError

def simulate_fat_tailed(n=200_000, nu=4, sigma=0.015, seed=0):
    rng = np.random.default_rng(seed)
    scale = sigma / np.sqrt(nu / (nu - 2))   # rescale so the std dev is sigma
    return t.rvs(nu, size=n, random_state=rng) * scale

B = np.array([[1.1, 0.3], [0.9, -0.2], [1.3, 0.6]])
Sigma_f = np.array([[0.04, 0.005], [0.005, 0.01]])
D = np.diag([0.03, 0.02, 0.05])
w = np.array([0.5, 0.3, 0.2])
Sigma = B @ Sigma_f @ B.T + D

print("normal VaR, ES:", np.round(parametric_var_es(V, sigma, alpha), 0))  # ~34895, ~39978
print("portfolio vol:", round(np.sqrt(w @ Sigma @ w), 4))                   # ~0.2463
# TODO: losses = -simulate_fat_tailed() * V ; compare historical vs normal
# TODO: contributions = w * (Sigma @ w) / sqrt(w @ Sigma @ w)
```
