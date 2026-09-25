---
title: "Why Covariance Matrices Are Noisy (and How Shrinkage Helps)"
topic_tag: "math-stats"
---

Almost every portfolio tool, from mean-variance optimisation to risk budgeting to hedging, starts from a covariance matrix: the table of how much each asset moves and how each pair of assets moves together. The standard way to get one is to take historical returns and compute the sample covariance. It is simple, unbiased entry by entry, and taught everywhere. It is also, for realistic portfolio sizes, badly noisy in a way that an optimiser will exploit against you. This article shows where the noise comes from, why optimisers amplify it, and why the fix, shrinkage, works.

## Counting parameters

A covariance matrix for $N$ assets has $N$ variances on the diagonal and $N(N-1)/2$ distinct covariances off it. For 100 stocks that is

$$
100 + \frac{100 \times 99}{2} = 100 + 4950 = 5050
$$

numbers to estimate. One year of daily data gives about 250 observations per stock, or 25,000 numbers in total. That sounds like plenty, but it is roughly five data points per parameter, and each parameter is a second moment, which is harder to pin down than a mean. The key quantity is the ratio

$$
q = \frac{N}{T},
$$

the number of assets divided by the number of observations. Here $q = 100/250 = 0.4$. When $q$ is not close to zero, sample covariance matrices behave badly, and when $N \ge T$ the matrix cannot even be inverted.

## Noise in each correlation

Look at a single pair first. If two assets are truly uncorrelated, the sample correlation from $T$ observations has a standard error of roughly $1/\sqrt{T}$. With $T = 250$ that is about 0.063. Small, for one pair.

But you have 4950 pairs. In a simulation of 100 truly independent assets over 250 days, the sample correlations spread with a standard deviation of about 0.064, as expected, and the most extreme pairs came out around $+0.20$ and $-0.23$. With no true relationship anywhere, the matrix still "finds" pairs that look meaningfully correlated or anti-correlated. With thousands of estimates, a few will always look interesting by chance, the same winner's-curse logic that affects strategy selection.

## Noise in the whole matrix: eigenvalues

The damage is clearer when you look at the matrix as a whole. The **eigenvalues** of a correlation matrix measure how much variance lies along each independent direction (combination of assets). For truly independent assets, every eigenvalue equals 1: no direction is riskier than any other.

The sample matrix disagrees. In the same simulation (100 independent assets, 250 days), the sample eigenvalues ranged from about **0.14 to 2.64**. Random matrix theory predicts this: for pure noise, the eigenvalues spread across the Marchenko–Pastur range

$$
\left[(1 - \sqrt{q})^2,\; (1 + \sqrt{q})^2\right] = [0.135,\; 2.665] \quad \text{for } q = 0.4.
$$

So the sample matrix claims that some portfolios are more than twice as risky as the average direction, and others are nearly seven times *less* risky, when in truth all directions are identical. The smallest eigenvalues are underestimated the most, and that is exactly where the trouble starts.

## Why optimisers make it worse

A minimum-variance optimiser searches for the portfolio with the lowest estimated risk. It will naturally load up on the directions where the sample matrix *says* risk is lowest, which are precisely the directions where estimation noise has pushed the variance down. The optimiser is not finding safe portfolios; it is finding estimation errors. This is sometimes called **error maximisation**.

A simulation makes the cost concrete. Take 100 hypothetical stocks, each with 25% annual volatility and a true pairwise correlation of 0.3. The true minimum-variance portfolio has an annual volatility of about **13.9%**. Now estimate the covariance matrix from 250 days of simulated returns, optimise on the estimate, and repeat 300 times. On average:

- The optimiser **predicts** a volatility of about **10.7%**.
- The portfolio's **true** volatility is about **17.8%**.
- Gross exposure (sum of absolute weights) is about 4.3 times capital, with large offsetting long and short positions.

The optimiser promised a portfolio safer than the true optimum and delivered one riskier than it. The gap between predicted and realised risk is the signature of a noisy covariance matrix, and it tends to show up in live trading as risk that is consistently larger than the model said.

## Shrinkage: trade a little bias for a lot less noise

**Shrinkage** blends the noisy sample matrix $S$ with a simple, stable **target** $F$ that has few parameters:

$$
\Sigma_{\text{shrunk}} = \delta F + (1 - \delta)\, S, \qquad 0 \le \delta \le 1.
$$

Common targets include:

- **Scaled identity:** all assets have the same variance and zero correlation.
- **Constant correlation:** keep each asset's own sample variance, but replace every pairwise correlation with the average correlation.
- **Factor model:** covariances implied by a few common factors such as the market.

The target is wrong in its details, since real assets do not all share one correlation, but it is estimated from very few numbers, so it is stable. The sample matrix is right on average but noisy. Blending them trades a small amount of bias for a large reduction in variance, the same trade-off behind shrinking a strategy's backtested Sharpe toward the group average.

Continue the simulation with a constant-correlation target and $\delta = 0.5$:

- Predicted volatility rises to about **12.7%**, less over-optimistic.
- True volatility falls to about **14.9%**, much closer to the true optimum of 13.9%.
- Gross exposure roughly halves, to about 2.2 times capital.

Nothing about the data changed. The portfolio is safer, cheaper to trade, and its risk forecast is more honest, simply because the optimiser has fewer fake low-risk directions to chase.

How do you pick $\delta$? Here it was fixed at 0.5 for illustration. In practice, well-known methods (Ledoit–Wolf is the standard reference, and common Python libraries implement it) choose $\delta$ from the data by estimating how noisy the sample matrix is. The intuition matches the formula for shrinking a single estimate: the higher $q = N/T$, the noisier $S$ is, and the more weight goes to the target.

## Other practical defences

- **Use more data, carefully.** Longer histories reduce noise but mix in stale regimes; higher-frequency data helps variances more than correlations.
- **Reduce $N$.** Optimise over sectors or factors instead of individual names where possible.
- **Constrain the optimiser.** Position limits and no-short constraints act like implicit shrinkage.
- **Test out of sample.** Always compare predicted risk to realised risk on data the estimate did not see. A persistent gap is a diagnostic.

## Takeaways

- A covariance matrix for $N$ assets has $N(N+1)/2$ parameters; the ratio $q = N/T$ governs how noisy it is.
- Even with no true correlation, thousands of sample correlations will include some that look meaningful.
- Sample eigenvalues spread out: small ones are too small, large ones too large.
- Optimisers pile into the falsely low-risk directions, so predicted risk is too low and realised risk too high.
- Shrinkage, $\delta F + (1 - \delta) S$, trades a little bias for much less noise and gives more robust portfolios.
