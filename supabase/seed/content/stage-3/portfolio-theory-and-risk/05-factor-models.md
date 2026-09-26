---
title: "Factor Models"
order: 5
est_minutes: 33
---

## Theory

CAPM explains every stock's co-movement with a single number: its beta to the market. But look at a day in the market and you'll see more structure than that. Tech stocks rise together while banks fall. Small companies rally while large ones lag. Cheap "value" stocks and expensive "growth" stocks take turns. A **factor model** captures this by explaining returns with *several* common drivers instead of one. Factor models are the engine inside every commercial risk system (MSCI Barra, Axioma, and in-house versions at every quant fund), and "factor investing" is a multi-trillion-dollar product category.

### Step 1: Define a factor, with a single concrete example

A **factor** is a common source of return that many assets are exposed to, to different degrees. The market is one factor. Another example: the **size factor**, measured as the return of small-company stocks minus the return of large-company stocks in a given period. If small caps return 3% in a month and large caps 1%, the size factor's return that month is 2%.

Each asset has an **exposure** (also called a **loading**) to each factor — a sensitivity, exactly like beta. A small biotech might have size exposure 0.8: when small caps beat large caps by 2%, it tends to get an extra $0.8 \times 2\% = 1.6\%$. A mega-cap bank might have size exposure −0.3.

### Step 2: The factor model equation

With $K$ factors, the model for asset $i$'s return is

$$r_i = \alpha_i + \beta_{i1}f_1 + \beta_{i2}f_2 + \cdots + \beta_{iK}f_K + \varepsilon_i$$

- $f_k$ is factor $k$'s return in the period (common to all assets).
- $\beta_{ik}$ is asset $i$'s exposure to factor $k$ (specific to the asset).
- $\varepsilon_i$ is the **specific return** (idiosyncratic): what's left over, assumed uncorrelated with the factors *and* with other assets' specific returns.
- $\alpha_i$ is the average return not explained by factors.

A worked number: a stock has exposures 1.1 to the market, 0.5 to size, −0.3 to value. This month the factors returned 2%, −1% and 1.5%. The factor-driven part of its return is

$$1.1(0.02) + 0.5(-0.01) + (-0.3)(0.015) = 0.022 - 0.005 - 0.0045 = 0.0125$$

If the stock actually returned 2.0%, the other 0.75% is $\alpha + \varepsilon$: the part no factor explains.

CAPM is just the special case $K = 1$ with the market as the only factor.

### Step 3: Three families of factors

Where do the factors come from? Three standard approaches:

- **Macroeconomic factors**: surprises in GDP growth, inflation, interest rates, oil prices. Intuitive, but these series are low-frequency and noisy.
- **Fundamental (characteristic) factors**: built by sorting stocks on a characteristic and going long one end, short the other. The famous Fama-French factors are market, **size** (small minus big, "SMB") and **value** (high book-to-market minus low, "HML"); **momentum** (recent winners minus recent losers) is the usual fourth. Commercial risk models add industries, countries, volatility, leverage and more — typically dozens of factors.
- **Statistical factors**: extracted from the returns data itself using PCA — the eigenvectors of the covariance matrix from Stage 1. The first principal component of a stock universe almost always looks like "the market." These factors fit the data well but often have no economic label.

### Step 4: What a factor model says about covariance

This is the payoff. Take two stocks in a one-factor model: $r_i = \beta_i f + \varepsilon_i$ and $r_j = \beta_j f + \varepsilon_j$. Since specific returns are uncorrelated with the factor and with each other, the only shared source of movement is $f$:

$$\text{Cov}(r_i, r_j) = \beta_i\beta_j\,\sigma_f^2 \quad (i \ne j), \qquad \text{Var}(r_i) = \beta_i^2\sigma_f^2 + \sigma_{\varepsilon_i}^2$$

With $K$ factors, stack the exposures into an $N \times K$ matrix $B$ (row $i$ holds asset $i$'s exposures), let $F$ be the $K \times K$ covariance matrix of the factors, and $D$ the diagonal matrix of specific variances. Then the full $N \times N$ covariance matrix is

$$\Sigma = BFB^T + D$$

Read it as two layers: $BFB^T$ is the covariance that comes from shared factors, and $D$ adds each asset's own noise on the diagonal only. Every correlation between two stocks is explained by their shared factor exposures — nothing else.

### Step 5: Why this matters — counting parameters

Suppose you manage a universe of $N = 500$ stocks. A full covariance matrix has $N(N+1)/2 = 125{,}250$ distinct numbers to estimate (variances plus covariances, counting each pair once). With a few years of daily data, that's far too many for the data to pin down, and the estimate will be dominated by noise (Lesson 9 shows this concretely).

A factor model with $K = 10$ factors needs: $500 \times 10 = 5{,}000$ exposures, $10 \times 11/2 = 55$ factor covariances, and $500$ specific variances — $5{,}555$ numbers in total, about 23 times fewer.

![A log-scale bar chart comparing parameter counts: the full covariance matrix for 500 stocks needs 125,250 numbers, while a 10-factor model needs only 5,555](/diagrams/stage-3/portfolio-theory-and-risk/05-factor-model-parameter-count.svg)

And the structure it imposes (correlation only through factors) is roughly how markets actually behave. The resulting $\Sigma$ is also guaranteed to be positive definite as long as the specific variances are positive — a property the optimizer in Lesson 3 needs.

### Step 6: Portfolio-level factor exposure and risk decomposition

For a portfolio with weights $w$, its exposure to each factor is the weighted sum of its holdings' exposures, $x = B^Tw$ — a $K$-vector. Plug $\Sigma = BFB^T + D$ into $w^T\Sigma w$:

$$\sigma_p^2 = \underbrace{x^TFx}_{\text{factor risk}} + \underbrace{w^TDw}_{\text{specific risk}}$$

This split is the first thing a risk manager reads each morning. A "stock picker" whose risk is 80% factor risk isn't really picking stocks — they're making disguised bets on size, value or the market. A well-run market-neutral fund aims for mostly specific risk, because that's the part its research is supposed to predict.

### Step 7: How the model is used on a desk

- **Risk forecasting**: $\Sigma = BFB^T + D$ feeds portfolio volatility, VaR (Lesson 7) and optimizers.
- **Factor neutralization**: choose $w$ so that $B^Tw = 0$ for unwanted factors — e.g. zero market and industry exposure — isolating the manager's stock-specific ideas.
- **Performance attribution**: split realized P&L into "made money from being long value" versus "made money from specific picks." Returns explained by cheap, replicable factors aren't worth hedge-fund fees.
- **Factor investing**: products that deliberately *seek* exposure to value, momentum, low volatility or quality, sold as "smart beta."

**Estimation**: for fundamental or macro factors with known factor returns, each asset's exposures are estimated by a time-series regression of its returns on the factor returns — the same least-squares idea as estimating beta in Lesson 4, just with several regressors.

## Examples

**Example 1: Building a covariance matrix from a two-factor model.**
Two stocks, two uncorrelated factors: market (volatility 0.16, variance 0.0256) and value (volatility 0.08, variance 0.0064). Exposures: stock 1 $(1.2, 0.5)$, stock 2 $(0.9, -0.4)$. Specific variances 0.04 and 0.03.

- $\Sigma_{11} = 1.2^2(0.0256) + 0.5^2(0.0064) + 0.04 = 0.036864 + 0.0016 + 0.04 = 0.078464$
- $\Sigma_{22} = 0.9^2(0.0256) + (-0.4)^2(0.0064) + 0.03 = 0.020736 + 0.001024 + 0.03 = 0.05176$
- $\Sigma_{12} = 1.2(0.9)(0.0256) + 0.5(-0.4)(0.0064) = 0.027648 - 0.00128 = 0.026368$

Correlation: $0.026368/\sqrt{0.078464 \times 0.05176} \approx 0.414$. The two stocks share market exposure (pushing correlation up) but have opposite value exposures (pulling it slightly down).

*Why this matters on a desk:* this is literally how a commercial risk model computes the correlation between any two of thousands of stocks — through their exposures, never by estimating that pair directly.

**Example 2: Factor versus specific risk of a portfolio.**
Hold the two stocks from Example 1 at 50/50. Portfolio exposures: $x = (0.5 \cdot 1.2 + 0.5 \cdot 0.9,\; 0.5 \cdot 0.5 + 0.5 \cdot (-0.4)) = (1.05, 0.05)$. Factor variance: $1.05^2(0.0256) + 0.05^2(0.0064) = 0.028224 + 0.000016 = 0.02824$. Specific variance: $0.25(0.04) + 0.25(0.03) = 0.0175$. Total: $0.04574$, so $\sigma_p \approx 0.2139$. Factor risk is $0.02824/0.04574 \approx 62\%$ of the total — almost all of it market. Value exposure nearly cancelled out between the two names.

**Example 3: Estimating exposures by regression.**
Simulate 3 years of daily returns for three factors and one stock with known exposures, then recover them with least squares:

```python
import numpy as np

rng = np.random.default_rng(3)
T = 756
factors = rng.normal(0, [0.010, 0.005, 0.004], size=(T, 3))  # market, size, value
true_beta = np.array([1.1, 0.5, -0.3])
specific = rng.normal(0, 0.012, T)
r = 0.0002 + factors @ true_beta + specific

X = np.column_stack([np.ones(T), factors])   # column of ones for alpha
coef, *_ = np.linalg.lstsq(X, r, rcond=None)
resid = r - X @ coef
r2 = 1 - resid.var() / r.var()

print("alpha:", round(coef[0], 6))
print("exposures:", coef[1:].round(3))
print("R-squared:", round(r2, 3))
```

```
alpha: -0.000306
exposures: [ 1.176  0.636 -0.311]
R-squared: 0.484
```

The estimates are in the right neighbourhood of the true $(1.1, 0.5, -0.3)$ but visibly off — size comes out at 0.636 instead of 0.5 — and the estimated alpha even has the wrong sign (true daily alpha was +0.0002). A rough standard error for each exposure is (specific volatility) / (factor volatility $\times \sqrt{T}$): about $0.012/(0.010\sqrt{756}) \approx 0.04$ for the market but about $0.09$ for size and $0.11$ for value, because those factors move less and so give the regression less information. Three years of daily data pins exposures down only roughly, and alpha hardly at all. Also note $R^2 \approx 0.48$: about half this stock's variance is specific.

## Problems

**Problem 1.** A stock has alpha 0.1% per month, exposures 0.9 (market), 0.6 (size), 0.2 (momentum). This month the factors return 3%, −2% and 1%, and the specific return is 0.5%. What is the stock's total return?

**Problem 2.** A risk team covers $N = 1{,}000$ stocks. How many distinct parameters does a full sample covariance matrix need? How many does a 5-factor model need (exposures, factor covariance matrix, specific variances)?

**Problem 3.** In a one-factor model with factor volatility 18%, stock A has exposure 0.8 and specific volatility 25%; stock B has exposure 1.5 and specific volatility 35%. Compute their covariance, each total variance, and their correlation.

**Problem 4.** Stock A has market exposure 1.2 and value exposure 0.3; stock B has market exposure 0.8 and value exposure −0.2. You buy \$1,000,000 of A. How much of B must you short to be market-neutral? What is the resulting position's dollar value exposure? What lesson does this teach about hedging one factor at a time?

**Problem 5.** Give two reasons a factor-model covariance matrix is usually preferred over the raw sample covariance matrix for portfolio optimization, and one risk of using it.

## Solutions

**Solution 1.**

$$r = 0.001 + 0.9(0.03) + 0.6(-0.02) + 0.2(0.01) + 0.005 = 0.001 + 0.027 - 0.012 + 0.002 + 0.005 = 0.023$$

A 2.3% return, of which 1.7% is factor-driven, 0.1% alpha and 0.5% specific.

**Solution 2.** Full matrix: $N(N+1)/2 = 1000 \times 1001/2 = 500{,}500$. Factor model: $1000 \times 5 = 5{,}000$ exposures, $5 \times 6/2 = 15$ factor covariances, $1{,}000$ specific variances — $6{,}015$ total, about 83 times fewer.

**Solution 3.** Factor variance $0.18^2 = 0.0324$. Covariance: $0.8 \times 1.5 \times 0.0324 = 0.03888$. Variances: A: $0.64(0.0324) + 0.0625 = 0.020736 + 0.0625 = 0.083236$; B: $2.25(0.0324) + 0.1225 = 0.0729 + 0.1225 = 0.1954$. Correlation: $0.03888/\sqrt{0.083236 \times 0.1954} \approx 0.305$.

**Solution 4.** Market exposure of the long leg: $1.2 \times 1{,}000{,}000 = 1{,}200{,}000$. Shorting $S$ dollars of B removes $0.8S$. Set $0.8S = 1{,}200{,}000$, so $S = 1{,}500{,}000$: short 1,500,000 of B. Value exposure: A contributes $0.3 \times 1{,}000{,}000 = 300{,}000$; the short in B contributes $-(-0.2) \times 1{,}500{,}000 = +300{,}000$. Total: 600,000 of value exposure — *double* what A alone had. Neutralizing one factor can silently amplify another. That's why real desks neutralize all unwanted factors jointly, by solving $B^Tw = 0$ for every factor at once, instead of hedging them one at a time.

**Solution 5.** Reasons: (1) far fewer parameters to estimate, so much less estimation noise — optimizers are less likely to exploit spurious correlations; (2) the result is guaranteed positive definite (as long as specific variances are positive), so it's always invertible and a valid covariance matrix, even when $N$ exceeds the number of observations. It also gives an interpretable risk breakdown. Risk: if an important common factor is *missing*, the model wrongly assumes that co-movement is zero — it will understate the risk of portfolios concentrated in that hidden factor, which is exactly the portfolio an optimizer may drift toward.
