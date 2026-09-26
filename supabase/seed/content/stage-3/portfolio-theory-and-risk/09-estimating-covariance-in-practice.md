---
title: "Estimating Covariance in Practice"
order: 9
est_minutes: 34
---

## Theory

Every lesson in this module has used a covariance matrix $\Sigma$ as if someone handed it to you: portfolio volatility, the efficient frontier, beta, factor risk, VaR. In reality nobody hands it to you. You estimate it from past returns, and the estimate is noisy, lagging and sometimes structurally broken. This lesson covers the three practical problems and the standard fixes: **sampling noise**, the **high-dimension problem** (and **shrinkage**), and **time-varying risk** (and **EWMA**).

### Step 1: The sample covariance matrix, and what it costs

Given $T$ periods of returns on $N$ assets, the **sample covariance** between assets $i$ and $j$ is the Stage 1 formula:

$$S_{ij} = \frac{1}{T-1}\sum_{t=1}^{T}(r_{it} - \bar{r}_i)(r_{jt} - \bar{r}_j)$$

Collect all of them into an $N \times N$ matrix $S$. In numpy it's one line: `np.cov(returns, rowvar=False)`. Simple. The catch is how many numbers you're estimating: $N(N+1)/2$. For 200 stocks that's 20,100 distinct entries. One year of daily data gives $252 \times 200 = 50{,}400$ individual return observations — about 2.5 data points per parameter. That's thin.

### Step 2: Sampling noise in a single number

Start small: how precise is one estimated correlation? A useful approximation for the standard error of a sample correlation $\hat\rho$ from $T$ observations (with roughly normal returns) is

$$\text{SE}(\hat\rho) \approx \frac{1 - \rho^2}{\sqrt{T}}$$

With a year of daily data ($T = 252$) and true $\rho = 0.3$: $\text{SE} \approx 0.91/15.87 \approx 0.057$. So an estimate of 0.3 is really "somewhere around 0.19 to 0.41" at about 95% confidence. With five years of *monthly* data ($T = 60$) and $\rho = 0.5$: $\text{SE} \approx 0.75/7.75 \approx 0.097$ — an interval of roughly 0.31 to 0.69. Those error bars are wide enough to change which portfolio an optimizer picks. (Volatilities are estimated more precisely than correlations, and both are estimated far more precisely than expected returns — the reason Lesson 3's minimum-variance portfolio is more robust than the tangency portfolio.)

### Step 3: When N is large relative to T, errors stop averaging out

Individually noisy entries would be tolerable if the errors cancelled. They don't — they pile up in a structured way. The clearest way to see this is through eigenvalues (Stage 1: each eigenvalue is the variance of a particular portfolio direction).

Suppose the true $\Sigma$ is the identity matrix: every asset has variance 1, zero correlations, so *every* eigenvalue is exactly 1. Now estimate $S$ from $T = 250$ observations of $N = 100$ assets. The sample eigenvalues will not all be near 1. Random-matrix theory (the Marchenko–Pastur result) says that for large $N$ and $T$ they spread out roughly between

$$\left(1 - \sqrt{N/T}\right)^2 \approx 0.14 \quad\text{and}\quad \left(1 + \sqrt{N/T}\right)^2 \approx 2.66$$

The sample says some portfolios have variance 0.14 and others 2.66, when truly every portfolio (of unit length) has variance 1. **Small eigenvalues are underestimated and large ones overestimated**, purely from noise.

![Sorted eigenvalues of a 100-asset sample covariance matrix, spreading from about 0.14 up to about 2.66 even though every true eigenvalue is exactly 1, shown as a flat reference line](/diagrams/stage-3/portfolio-theory-and-risk/09-sample-eigenvalue-spread.svg)

And if $N \ge T$, it's worse: $S$ has rank at most $T - 1$, so some eigenvalues are exactly zero — $S$ claims there are riskless portfolios, and it can't be inverted at all.

### Step 4: Why the optimizer makes it worse

Recall the minimum-variance portfolio $w \propto \Sigma^{-1}\mathbf{1}$ from Lesson 3. The optimizer's job is to find the lowest-variance directions — and the lowest-variance directions of $S$ are exactly where the noise made risk look artificially small. So the optimizer systematically loads up on the most underestimated combinations. Two consequences:

- The optimized portfolio's **predicted** risk (computed with $S$) is too low.
- Its **true** risk is higher than it would be with a better estimate — and the gap is invisible from the in-sample numbers.

This is the covariance version of Lesson 3's "error maximization." Example 2 shows it numerically.

### Step 5: Shrinkage — blend noisy with simple

The main fix is **shrinkage**: pull the sample matrix toward a simple, stable **target** matrix $F$:

$$\hat\Sigma = \delta F + (1 - \delta)S, \qquad 0 \le \delta \le 1$$

$\delta$ is the **shrinkage intensity**. The target has almost no estimation noise but is "wrong" (biased) because it's so simple. The sample matrix is unbiased but noisy. Blending trades a little bias for a big reduction in noise — the same bias–variance trade-off from Stage 1 statistics. Common targets:

- **Diagonal**: keep each sample variance but set all correlations to zero (pulls every correlation toward 0).
- **Constant correlation**: keep variances, set every correlation to the average sample correlation.
- **Factor model**: use the factor-model covariance $BFB^T + D$ from Lesson 5 as the target (here $F$ in that formula is the factor covariance, not the target) — the most common choice at quant funds.

A concrete two-asset number: sample correlation 0.8, constant-correlation target 0.3 (the universe average), $\delta = 0.4$. The shrunk correlation is $0.4(0.3) + 0.6(0.8) = 0.60$. The pair still looks strongly related, but the extreme value is pulled toward what's typical.

How to choose $\delta$? Ledoit and Wolf (2003–2004) derived a formula for the $\delta$ that minimizes expected estimation error, computed from the data itself: more shrinkage when $T$ is small relative to $N$ or the sample is noisy, less when data is plentiful. "Ledoit–Wolf shrinkage" is a standard option in scikit-learn and nearly every portfolio library. Shrinkage also fixes Step 3's invertibility problem: a positive definite target blended with any $\delta > 0$ gives a positive definite result.

### Step 6: Risk changes over time — EWMA

The sample formula gives every day in the window equal weight. But volatility **clusters**: it's high for weeks after a shock, then decays. An equal-weighted 1-year window reacts slowly to a new crisis (today's crash is 1/252 of the estimate) and then remembers it too long (the crash stays fully weighted for a year, then drops out abruptly).

The **exponentially weighted moving average (EWMA)** fixes both. Each day, update the variance estimate by mixing yesterday's estimate with today's squared return:

$$\sigma_t^2 = \lambda\,\sigma_{t-1}^2 + (1 - \lambda)\,r_{t-1}^2$$

where $0 < \lambda < 1$ is the **decay factor**. (The mean daily return is assumed to be about zero, which is standard for daily risk estimation.) RiskMetrics popularized $\lambda = 0.94$ for daily data. Worked number: yesterday's estimate is 1% daily volatility ($\sigma^2 = 0.0001$), and today the asset drops 3% ($r^2 = 0.0009$):

$$\sigma^2_{\text{new}} = 0.94(0.0001) + 0.06(0.0009) = 0.000094 + 0.000054 = 0.000148$$

so volatility jumps to $\sqrt{0.000148} \approx 1.22\%$ immediately. Unrolling the recursion shows the weight on a return $k$ days ago is $(1 - \lambda)\lambda^k$ — geometric decay.

![The EWMA weight on a return, plotted against how many days in the past it occurred, starting near 6% and decaying smoothly to near zero by day 60, with a dashed marker at the half-life](/diagrams/stage-3/portfolio-theory-and-risk/09-ewma-weight-decay.svg)

The **half-life**, the lag at which the weight halves, is $\ln(0.5)/\ln(\lambda)$: about 11.2 days for $\lambda = 0.94$. Covariances update the same way: $\sigma_{ij,t} = \lambda\,\sigma_{ij,t-1} + (1 - \lambda)\,r_{i,t-1}r_{j,t-1}$, and because every entry uses the same $\lambda$, the matrix stays positive semi-definite.

The choice of $\lambda$ is a trade-off: lower $\lambda$ reacts faster but is noisier (fewer effective observations); higher $\lambda$ is smoother but lags. Many risk systems use a fast $\lambda$ for volatilities and a slower one for correlations, which need more data. (GARCH models, covered in the Time Series module, generalize EWMA by also pulling volatility back toward a long-run level.)

### Step 7: A practitioner's checklist

- **Big universes**: use a factor model (Lesson 5) or shrinkage; never feed a raw sample $S$ with $N$ near $T$ to an optimizer.
- **Timeliness**: use EWMA (or GARCH) weighting so risk estimates respond to regime changes.
- **Data frequency**: daily data gives more observations, but for assets trading in different time zones (Tokyo closes before New York opens), daily correlations are **understated** because the prices aren't simultaneous; weekly returns or synchronization adjustments help.
- **Sanity checks**: confirm the matrix is positive semi-definite (Stage 1 eigenvalue check), and compare predicted versus realized portfolio volatility over time — a risk model whose predictions keep being too low is broken, whatever its in-sample fit.

## Examples

**Example 1: Three days of EWMA updates.**
Start with daily variance $0.0001$ (1% volatility), $\lambda = 0.94$. Daily returns arrive: −3%, +1%, −2%.

- After −3%: $0.94(0.0001) + 0.06(0.0009) = 0.000148$; volatility $\approx 1.217\%$.
- After +1%: $0.94(0.000148) + 0.06(0.0001) = 0.00013912 + 0.000006 = 0.00014512$; volatility $\approx 1.205\%$.
- After −2%: $0.94(0.00014512) + 0.06(0.0004) = 0.0001364128 + 0.000024 = 0.0001604128$; volatility $\approx 1.267\%$.

The estimate jumped on the big move, eased slightly on the quiet day, and rose again. An equal-weighted 252-day window would barely have moved.

*Why this matters on a desk:* this is why a desk's VaR spikes the day after a market shock. With the same positions, VaR can rise 20–30% overnight purely because the EWMA volatility jumped — and traders may be forced to cut positions to stay within limits, which is itself one way shocks spread.

**Example 2: Sample noise and shrinkage, measured.**
Build a known "true" covariance for 100 stocks (a one-factor model), simulate one year of daily returns, and compare minimum-variance portfolios built from the true matrix, the raw sample matrix, and a shrunk matrix (diagonal target, $\delta = 0.5$). For each, compare the volatility the matrix *predicts* with the portfolio's *true* volatility:

```python
import numpy as np

rng = np.random.default_rng(1)
N, T = 100, 250
beta = rng.uniform(0.5, 1.5, N)
true_cov = np.outer(beta, beta) * 0.01**2 + np.diag(rng.uniform(0.01, 0.02, N)**2)

returns = rng.multivariate_normal(np.zeros(N), true_cov, size=T)
S = np.cov(returns, rowvar=False)

eig_true = np.linalg.eigvalsh(true_cov)
eig_S = np.linalg.eigvalsh(S)
print(f"smallest eigenvalue  true: {eig_true[0]:.2e}   sample: {eig_S[0]:.2e}")
print(f"largest eigenvalue   true: {eig_true[-1]:.2e}   sample: {eig_S[-1]:.2e}")

target = np.diag(np.diag(S))
delta = 0.5
S_shrunk = delta * target + (1 - delta) * S

def mvp(C):
    x = np.linalg.solve(C, np.ones(N))
    return x / x.sum()

for name, C in [("true", true_cov), ("sample", S), ("shrunk", S_shrunk)]:
    w = mvp(C)
    predicted = np.sqrt(w @ C @ w)
    actual = np.sqrt(w @ true_cov @ w)
    print(f"{name:>6} MVP: predicted vol {predicted:.5f}, true vol {actual:.5f}")
```

```
smallest eigenvalue  true: 1.03e-04   sample: 2.52e-05
largest eigenvalue   true: 1.13e-02   sample: 1.24e-02
  true MVP: predicted vol 0.00480, true vol 0.00480
sample MVP: predicted vol 0.00398, true vol 0.00629
shrunk MVP: predicted vol 0.00460, true vol 0.00546
```

Read it line by line. The sample matrix's smallest eigenvalue is about a quarter of the true one (Step 3's distortion). The sample-based MVP *predicts* daily volatility of 0.00398 but truly has 0.00629 — it's 58% riskier than it claims, and 31% riskier than the best achievable 0.00480. The shrunk version is both more honest (predicts 0.00460, truly 0.00546) and genuinely less risky. Even a crude target and a fixed $\delta$ close much of the gap.

**Example 3: Shrinking a 2×2 matrix by hand.**
Two stocks with sample volatilities 0.20 and 0.30 (annual) and sample correlation 0.80, so $S_{12} = 0.8(0.20)(0.30) = 0.048$. Target: same variances, constant correlation 0.30, so $F_{12} = 0.3(0.20)(0.30) = 0.018$. With $\delta = 0.4$:

$$\hat\Sigma_{12} = 0.4(0.018) + 0.6(0.048) = 0.0072 + 0.0288 = 0.036$$

Diagonal entries are unchanged ($0.04$ and $0.09$, since target and sample agree there). The implied correlation is $0.036/(0.20 \times 0.30) = 0.60$ — matching the direct calculation $0.4(0.3) + 0.6(0.8) = 0.60$.

## Problems

**Problem 1.** A risk team wants a sample covariance matrix for 300 stocks using one year (252 days) of daily returns. How many distinct parameters must be estimated? Can the resulting matrix be inverted for a minimum-variance optimization? Explain.

**Problem 2.** Using EWMA with $\lambda = 0.94$, yesterday's daily volatility estimate was 2%. Today's return is +1%. Compute the updated volatility. Did it go up or down, and why?

**Problem 3.** Compute the half-life of EWMA weights for $\lambda = 0.97$. Compared with $\lambda = 0.94$, will the estimate react faster or slower to a shock? What do you gain in exchange?

**Problem 4.** From 60 monthly observations, you estimate a correlation of 0.5 between two hedge fund strategies. Give an approximate 95% interval for the true correlation using $\text{SE} \approx (1-\rho^2)/\sqrt{T}$. Should a portfolio allocation depend heavily on the difference between 0.5 and 0.4?

**Problem 5.** A sample correlation matrix entry is 0.75; the average correlation across the universe is 0.25. Using a constant-correlation target and shrinkage intensity $\delta = 0.3$, what is the shrunk correlation? What would $\delta = 1$ and $\delta = 0$ mean in words?

**Problem 6.** A quant builds a minimum-variance portfolio from a sample covariance matrix of 400 stocks estimated on 500 days. The model predicts 8% annual volatility. Explain why the realized volatility is likely to be higher than 8%, and name two changes that would make the prediction more reliable.

## Solutions

**Solution 1.** $N(N+1)/2 = 300 \times 301/2 = 45{,}150$ parameters. The matrix cannot be inverted: with $T = 252$ observations, the sample covariance has rank at most $T - 1 = 251 < 300$, so at least 49 eigenvalues are exactly zero. $S$ claims some portfolios are riskless, and $S^{-1}$ doesn't exist. A factor model or shrinkage is required.

**Solution 2.** $\sigma^2_{\text{prev}} = 0.02^2 = 0.0004$. $\sigma^2_{\text{new}} = 0.94(0.0004) + 0.06(0.01^2) = 0.000376 + 0.000006 = 0.000382$, so $\sigma_{\text{new}} = \sqrt{0.000382} \approx 0.01954$, about 1.95%. It went *down*, even though the return was a gain rather than a loss, because a 1% move is smaller than the 2% "typical" move the model expected. EWMA reacts to the *size* of moves, not their direction.

**Solution 3.** Half-life $= \ln(0.5)/\ln(0.97) \approx (-0.6931)/(-0.03046) \approx 22.8$ days, about double the 11.2 days for $\lambda = 0.94$. With $\lambda = 0.97$ the estimate reacts more *slowly* (a new squared return gets weight 0.03 instead of 0.06). In exchange it's smoother and less noisy, because it effectively averages over more past observations.

**Solution 4.** $\text{SE} \approx (1 - 0.25)/\sqrt{60} = 0.75/7.746 \approx 0.097$. An approximate 95% interval is $0.5 \pm 1.96(0.097)$, roughly 0.31 to 0.69. The value 0.4 sits comfortably inside that range, so the data can't reliably distinguish 0.5 from 0.4. An allocation that swings substantially between those two values is fitting noise; it should be made robust (constraints, shrinkage) rather than relying on the point estimate.

**Solution 5.** $0.3(0.25) + 0.7(0.75) = 0.075 + 0.525 = 0.60$. $\delta = 1$ means ignoring the sample entirely and using the target (every pair gets correlation 0.25); $\delta = 0$ means trusting the sample fully (0.75, no shrinkage).

**Solution 6.** With $N = 400$ and $T = 500$, $N/T = 0.8$ is large, so the sample eigenvalues are badly spread: the smallest-variance directions are heavily underestimated (Step 3). The minimum-variance optimizer loads up on exactly those directions, so the in-sample prediction of 8% is biased low and realized volatility will be higher (Example 2 showed about 58% higher in a similar setup). Fixes: (1) shrink $S$ toward a structured target, with Ledoit–Wolf intensity; (2) replace $S$ with a factor-model covariance $BFB^T + D$; additionally, (3) add constraints (position caps, no shorting) which limit how hard the optimizer can exploit noise, or use more data (longer history or EWMA-weighted factor covariances) where appropriate.
