---
title: "Fitting and Diagnosing a Time Series Model"
order: 4
est_minutes: 34
---

## Theory

Lesson 3 treated the model's coefficients as known: "$\phi = 0.6$, so the half-life is 1.36." In practice nobody hands you $\phi$. You have a column of data and three questions: *which* model (AR(1)? AR(3)? ARMA(1,1)?), *what* are its coefficients, and *is it any good*? This lesson is the workflow a quant runs every time: estimate, compare, check the leftovers. It's the same discipline as regression diagnostics in Stage 1, adapted to data that arrives in time order.

### Step 1: Estimating an AR model is just a regression

Look at the AR(1) equation again: $x_t = c + \phi\, x_{t-1} + \varepsilon_t$. That's a linear regression — the "y" variable is today's value, the "x" variable is yesterday's value, the intercept is $c$, the slope is $\phi$, and the errors are $\varepsilon_t$. So you can estimate it with ordinary least squares (OLS), exactly as in Stage 1.

Concretely, from a series $x_1, \dots, x_T$ you build pairs: $(x_1, x_2), (x_2, x_3), \dots, (x_{T-1}, x_T)$ — yesterday on the left, today on the right — and fit a straight line. The slope is $\hat{\phi}$ and the intercept is $\hat{c}$. For an AR($p$), add more columns: $x_{t-1}, x_{t-2}, \dots, x_{t-p}$. The **residuals** $\hat{\varepsilon}_t = x_t - \hat{x}_t$ are your estimates of the shocks.

MA and ARMA models can't be fitted by plain OLS (the past shocks aren't observed), so software uses **maximum likelihood**: it searches for the coefficients under which the observed data would have been most probable. For AR models, OLS and maximum likelihood give nearly identical answers.

### Step 2: The likelihood, as a score

The **log-likelihood**, written $\ln L$, is the number maximum likelihood maximises: higher means the model explains the data better. For a model with normal shocks fitted to $n$ observations, it depends only on the size of the residuals:

$$\ln L = -\frac{n}{2}\left(\ln(2\pi\hat{\sigma}^2) + 1\right), \qquad \hat{\sigma}^2 = \frac{1}{n}\sum \hat{\varepsilon}_t^2$$

Smaller residual variance $\Rightarrow$ higher log-likelihood. The catch: adding more lags can *never* make the in-sample residuals bigger. An AR(10) will always score at least as well as an AR(2) on the data it was fitted to — even if lags 3 through 10 are pure noise. Likelihood alone always favours the biggest model, which is the definition of overfitting.

### Step 3: Information criteria — likelihood with a penalty

The fix is to charge a price for each parameter. Let $k$ be the number of estimated parameters (constant, coefficients and the shock variance). Two standard scores:

$$\text{AIC} = -2\ln L + 2k$$

$$\text{BIC} = -2\ln L + k\ln n$$

**AIC** is the Akaike information criterion; **BIC** is the Bayesian information criterion. For both, **lower is better**. The first term rewards fit; the second penalises complexity.

A worked comparison with $n = 500$ observations. Model A has $\ln L = -700$ with $k = 3$; model B has $\ln L = -697$ with $k = 5$. So B fits a bit better but uses two more parameters.

- AIC: A scores $1400 + 6 = 1406$; B scores $1394 + 10 = 1404$. AIC prefers B.
- BIC: $\ln 500 = 6.215$, so A scores $1400 + 18.64 = 1418.64$; B scores $1394 + 31.07 = 1425.07$. BIC prefers A.

They disagree because BIC's penalty per parameter ($\ln n = 6.2$) is bigger than AIC's ($2$) whenever $n > 7$.

![A line chart of AIC and BIC against AR model order, both dropping sharply then flattening; AIC keeps inching down and picks the larger order while BIC turns back up sooner and picks the smaller, true order](/diagrams/stage-3/time-series-analysis/04-aic-bic-vs-order.svg)

BIC leans toward smaller models; AIC is more willing to add terms — visible above as AIC still favouring one extra lag that barely moves the curve. Neither is "right" — they answer slightly different questions — but in trading, where overfitting is the main enemy, many quants lean on BIC or break ties toward the simpler model.

One practical rule: only compare criteria across models fitted to *exactly the same observations*. An AR(4) loses four starting points to lags, so fit every candidate on the sample starting at $t = 5$.

### Step 4: Residual checks — did the model capture the memory?

Picking a model by AIC or BIC tells you which candidate is best; it doesn't tell you whether *any* candidate is adequate. For that you look at the residuals. If the model has captured all the linear structure, the residuals should look like **white noise**: mean zero, no autocorrelation, constant variance.

The checks, in order:

1. **Plot the residuals over time.** Look for trends, level shifts, or periods of much larger residuals (a sign of volatility clustering, Lesson 5).
2. **ACF of the residuals.** Bars should sit inside $\pm 1.96/\sqrt{n}$. A spike you can explain (lag 5 on daily data = a weekly effect) suggests a lag to add.
3. **ACF of squared residuals.** Structure here means the *variance* is predictable — a job for GARCH, not more AR terms.
4. **Distribution.** A histogram or normal Q–Q plot. Financial residuals nearly always have **fat tails** (more extreme values than a normal distribution); that doesn't invalidate the AR coefficients, but it does make normal-based risk estimates too optimistic.

### Step 5: The Ljung–Box test — checking many lags at once

Lesson 2 warned that looking at 20 ACF bars one by one guarantees a false alarm now and then. The **Ljung–Box test** combines them into one number. For residual autocorrelations $\hat{\rho}_1, \dots, \hat{\rho}_m$ from $n$ observations:

$$Q = n(n+2)\sum_{k=1}^{m} \frac{\hat{\rho}_k^2}{n - k}$$

Squaring means positive and negative autocorrelations both count as evidence. Under the null hypothesis "no autocorrelation up to lag $m$," $Q$ follows a **chi-squared distribution** with $m$ degrees of freedom — reduced by the number of ARMA coefficients you estimated ($p + q$), because fitting those coefficients already forced some residual autocorrelations toward zero. A large $Q$ (small p-value) means the residuals still contain memory and the model is missing something.

Hand calculation: $n = 100$, $m = 3$, raw series (no model, so no reduction), with $\hat{\rho}_1 = 0.2$, $\hat{\rho}_2 = 0.1$, $\hat{\rho}_3 = -0.05$:

$$Q = 100 \times 102 \times \left(\frac{0.04}{99} + \frac{0.01}{98} + \frac{0.0025}{97}\right) = 5.42$$

The 5% critical value of a chi-squared with 3 degrees of freedom is $7.81$. Since $5.42 < 7.81$ (p-value 0.143), we can't reject "no autocorrelation" — even though $\hat{\rho}_1 = 0.2$ sits right at the edge of the single-lag band $1.96/\sqrt{100} = 0.196$. The joint test is more cautious than eyeballing the biggest bar.

Choosing $m$: common choices are around 10 for daily data, or roughly $\ln n$. Too small and you miss longer-lag structure; too large and the test loses power.

### Step 6: The full workflow

Put together, fitting a time-series model looks like this:

1. Make the series stationary (returns, differences, or a spread — Lesson 1).
2. Look at the ACF and PACF for candidate orders (Lesson 3).
3. Fit several candidates on a common sample; compare AIC and BIC.
4. Check the residuals of the chosen model: ACF, Ljung–Box, squared residuals, tails.
5. If residuals fail, revise the model; if they pass, move on to the real test — **out-of-sample** forecasting (Lesson 7).

### Step 7: Why this matters on a desk

A model that passes in-sample diagnostics has merely earned the right to be tested; it hasn't made money yet. But skipping diagnostics is how people end up trading a model whose "edge" lives entirely in a mis-specified error structure. And the residual checks do more than validate: a Ljung–Box failure on squared residuals is exactly the evidence that pushes a risk model from constant volatility to GARCH, and a spike at lag 5 can reveal a weekly flow pattern worth researching in its own right.

## Examples

**Example 1: Order selection on simulated data.**
We simulate 500 points from an AR(2) process (the analyst doesn't know this), fit AR(0) through AR(4) on a common sample by OLS, and compare AIC, BIC and the Ljung–Box test on each model's residuals with $m = 10$.

```python
import numpy as np
from scipy.stats import chi2

rng = np.random.default_rng(1)
T = 500
x = np.zeros(T)
for t in range(2, T):                      # the "true" process (unknown to the analyst)
    x[t] = 0.1 + 0.5 * x[t - 1] + 0.2 * x[t - 2] + rng.normal()

def fit_ar(x, p, max_p=4):
    """OLS fit of AR(p). Uses the same sample (t >= max_p) for every p so AIC/BIC are comparable."""
    y = x[max_p:]
    X = np.column_stack([np.ones(len(y))] + [x[max_p - k:len(x) - k] for k in range(1, p + 1)])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    n = len(y)
    sigma2 = np.sum(resid**2) / n
    loglik = -0.5 * n * (np.log(2 * np.pi * sigma2) + 1)
    k = p + 2                                  # constant + p lags + sigma^2
    return beta, resid, -2 * loglik + 2 * k, -2 * loglik + k * np.log(n)

def ljung_box(resid, m, fitted_params):
    n = len(resid)
    d = resid - resid.mean()
    rho = np.array([np.sum(d[k:] * d[:-k]) for k in range(1, m + 1)]) / np.sum(d**2)
    Q = n * (n + 2) * np.sum(rho**2 / (n - np.arange(1, m + 1)))
    return Q, chi2.sf(Q, m - fitted_params)

for p in range(5):
    beta, resid, aic, bic = fit_ar(x, p)
    Q, pval = ljung_box(resid, 10, p)
    print(f"AR({p}): AIC={aic:8.2f}  BIC={bic:8.2f}  Ljung-Box Q(10)={Q:6.2f}  p={pval:.3f}")

beta, *_ = fit_ar(x, 2)
print("AR(2) estimates (c, phi1, phi2):", np.round(beta, 3))
```

Output:

```
AR(0): AIC= 1499.28  BIC= 1507.69  Ljung-Box Q(10)=356.29  p=0.000
AR(1): AIC= 1343.68  BIC= 1356.30  Ljung-Box Q(10)= 32.41  p=0.000
AR(2): AIC= 1323.18  BIC= 1340.01  Ljung-Box Q(10)= 10.62  p=0.224
AR(3): AIC= 1321.11  BIC= 1342.14  Ljung-Box Q(10)=  7.11  p=0.418
AR(4): AIC= 1322.99  BIC= 1348.23  Ljung-Box Q(10)=  7.30  p=0.294
AR(2) estimates (c, phi1, phi2): [0.078 0.411 0.212]
```

Reading it: AR(0) and AR(1) fail Ljung–Box badly — their residuals still carry memory. AR(2) passes. AIC picks AR(3), by a hair (1321.11 vs 1323.18); BIC picks AR(2), the true model. Note also that the estimated $\hat{\phi}_1 = 0.411$ is noticeably off from the true $0.5$ — 500 observations leave real estimation error.

*Why this matters on a desk:* this is the typical picture. The criteria narrow the field, the residual test rules out models that are too small, and the final choice between close candidates should favour simplicity — the extra AR(3) coefficient buys almost nothing and is one more thing that can fail out of sample.

**Example 2: Diagnosing a lag-5 spike.**
A quant fits an AR(1) to the daily net order flow of an ETF (buy volume minus sell volume). Ljung–Box on the residuals with $m = 10$ gives a p-value of 0.002. The residual ACF shows everything inside the band except a clear spike at lag 5.

*Why this matters on a desk:* lag 5 on daily data means "same weekday last week." A plausible story is a weekly rebalancing flow — e.g. funds that trade every Friday. The fix is to add $x_{t-5}$ to the regression (a "seasonal" lag) rather than jumping to an AR(5) with four useless coefficients in between. After refitting, re-run Ljung–Box to confirm the residuals are now clean.

**Example 3: Clean residuals, dirty squared residuals.**
An AR(1) fitted to 2000 days of an FX carry strategy's returns gives residuals whose Ljung–Box p-value at $m = 10$ is 0.61 — no remaining autocorrelation. But Ljung–Box on the *squared* residuals gives $Q = 410$, p-value essentially 0.

*Why this matters on a desk:* the mean model is fine; the variance is not constant. Calm and turbulent periods cluster. Any risk number built on a single historical standard deviation will be too high in calm periods and dangerously too low in turbulent ones. The next lesson's GARCH model is the standard response.

## Problems

**Problem 1.** Two models are fitted to the same $n = 250$ observations. Model A: $\ln L = -410$, $k = 3$. Model B: $\ln L = -406$, $k = 6$. Compute AIC and BIC for both. Which does each criterion prefer?

**Problem 2.** Estimate an AR(1) by OLS by hand for the series $0.5, 1.0, 0.2, 0.8, 0.4, 0.9$. Report $\hat{c}$ and $\hat{\phi}$, and say what the sign of $\hat{\phi}$ tells you.

**Problem 3.** After fitting an AR(1) to $n = 250$ observations, the first five residual autocorrelations are $0.12$, $0.09$, $0.03$, $0.02$, $0.05$. Compute the Ljung–Box statistic with $m = 5$, state the degrees of freedom, and decide at the 5% level. (The 5% chi-squared critical values are $9.49$ for 4 degrees of freedom and $11.07$ for 5.)

**Problem 4.** Why does adding a lag to an AR model never decrease the in-sample log-likelihood? What does that imply about using $\ln L$ or $R^2$ alone for model selection?

**Problem 5.** You fit an ARMA(1,1) and run Ljung–Box on its residuals with $m = 10$. How many degrees of freedom should the chi-squared reference distribution have, and why is it not 10? (The 5% critical value for your answer is $15.51$.)

**Problem 6.** A researcher tries 40 different AR/MA orders on the same series and reports the one with the lowest AIC, which also passes Ljung–Box. Explain why this model's in-sample performance is likely to overstate its forecasting ability, and what they should do before trusting it.

## Solutions

**Solution 1.** AIC: A $= 820 + 6 = 826$; B $= 812 + 12 = 824$. AIC prefers B (lower). BIC with $\ln 250 = 5.521$: A $= 820 + 3 \times 5.521 = 836.56$; B $= 812 + 6 \times 5.521 = 845.13$. BIC prefers A. The extra three parameters improve $-2\ln L$ by 8, which beats AIC's penalty of 6 but not BIC's penalty of about 16.6.

**Solution 2.** Pairs (yesterday, today): $(0.5, 1.0), (1.0, 0.2), (0.2, 0.8), (0.8, 0.4), (0.4, 0.9)$. Mean of yesterdays $= 0.58$; mean of todays $= 0.66$. Deviations of yesterdays: $-0.08, 0.42, -0.38, 0.22, -0.18$. Deviations of todays: $0.34, -0.46, 0.14, -0.26, 0.24$. Sum of cross-products: $-0.0272 - 0.1932 - 0.0532 - 0.0572 - 0.0432 = -0.374$. Sum of squared yesterday deviations: $0.0064 + 0.1764 + 0.1444 + 0.0484 + 0.0324 = 0.408$. So $\hat{\phi} = -0.374/0.408 = -0.917$ and $\hat{c} = 0.66 - (-0.917)(0.58) = 1.192$. The strongly negative slope says the series zig-zags: high values are followed by low ones and vice versa. (With five pairs, the estimate is of course extremely noisy.)

**Solution 3.** $Q = 250 \times 252 \times \left(\frac{0.0144}{249} + \frac{0.0081}{248} + \frac{0.0009}{247} + \frac{0.0004}{246} + \frac{0.0025}{245}\right) = 6.68$. One AR coefficient was estimated, so the degrees of freedom are $5 - 1 = 4$, with critical value $9.49$. Since $6.68 < 9.49$ (p-value about 0.15), we do not reject the null: no evidence of remaining autocorrelation, and the AR(1) looks adequate on this check.

**Solution 4.** A model with an extra lag contains the smaller model as a special case (set the new coefficient to zero). OLS/maximum likelihood can always choose that zero, so the best fit with the extra lag is at least as good as without — usually slightly better, because the new coefficient latches onto random patterns in the sample. Therefore $\ln L$ and $R^2$ mechanically favour the largest model, and selecting on them alone leads to overfitting. That's why AIC and BIC add an explicit penalty per parameter.

**Solution 5.** Degrees of freedom $= m - p - q = 10 - 1 - 1 = 8$. Fitting the two ARMA coefficients forces the residual autocorrelations at short lags to be smaller than they would be for pure noise, so $Q$ is systematically smaller than a chi-squared with 10 degrees of freedom. Using 10 would make the test too lenient; reducing to 8 corrects for this.

**Solution 6.** Trying 40 specifications and keeping the best is a form of **data snooping**: the winner is partly the model that best fits this sample's particular noise, and AIC's penalty only accounts for the parameters within one model, not for the 40-way search. Its in-sample fit is therefore optimistically biased. Before trusting it, they should evaluate it on data not used for selection — a held-out period or walk-forward test (Lesson 7) — and compare its forecasts to a simple benchmark like the historical mean or an AR(1). If the simpler model does as well out of sample, use the simpler model.
