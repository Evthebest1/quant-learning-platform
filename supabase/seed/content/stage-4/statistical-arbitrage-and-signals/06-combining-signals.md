---
title: "Combining Signals"
order: 6
est_minutes: 32
---

## Theory

Every signal from Lesson 4 is weak on its own, with ICs of a few hundredths. Real books are built by combining many such signals into one **composite** score. Done well, combination is the cheapest source of extra performance a desk has: no new data, no new ideas, just better arithmetic. Done badly, it is the fastest way to overfit. This lesson covers the standard methods, from simple averaging to optimal weights, plus the key tool for asking whether a new signal adds anything at all: orthogonalization.

### Step 1: Why combining helps

Two signals, A and B, each with IC 0.04. If they carry *completely different* information (uncorrelated), their average captures both pieces. If they carry the *same* information (perfectly correlated), averaging gains nothing. Everything in between depends on the **correlation between the signals** — the same logic as diversification in Portfolio Theory, where uncorrelated assets reduce risk. Here, uncorrelated signals increase predictive power.

Rule zero: combine only signals that have been normalized to the same scale (Lesson 3), and oriented so higher = buy. Adding a raw earnings yield (around 0.05) to a raw 12-month return (around 0.3) silently gives momentum six times the weight.

### Step 2: The IC of an equal-weighted combination

Let $z_A$ and $z_B$ be two z-scored signals with correlation $\rho$ between them, and ICs $\text{IC}_A$ and $\text{IC}_B$ with the same forward returns $r$. The composite $z_A + z_B$ has covariance with standardized returns $\text{IC}_A + \text{IC}_B$ and standard deviation $\sqrt{2 + 2\rho}$, so

$$\text{IC}_{A+B} = \frac{\text{IC}_A + \text{IC}_B}{\sqrt{2(1 + \rho)}}$$

With both ICs at 0.04:

| $\rho$ | composite IC |
|---|---|
| 0 | 0.0566 |
| 0.5 | 0.0462 |
| 1 | 0.0400 |

Uncorrelated signals improve IC by a factor $\sqrt{2}$; highly correlated ones barely help. With $K$ uncorrelated signals of equal IC, the composite's IC is $\sqrt{K}$ times one signal's — breadth again, this time across *ideas* instead of stocks.

![IC of an equal-weight combination of two 0.04-IC signals: rising as their correlation falls, 0.0566 at zero correlation](/diagrams/stage-4/statistical-arbitrage-and-signals/06-composite-ic-vs-correlation.svg)

### Step 3: Equal weighting can hurt

Equal weights assume equal quality. Suppose A has IC 0.05, B has IC 0.01, and they are uncorrelated. The equal-weighted composite has IC $(0.05 + 0.01)/\sqrt{2} \approx 0.042$ — *worse than A alone*. The weak signal adds almost no information but a full share of noise. So weights should depend on quality.

### Step 4: IC-weighting

The simplest quality-aware scheme: weight each z-scored signal by its (historical, out-of-sample) IC, or by its ICIR if some signals are much noisier than others:

$$z_{\text{combo}} = \sum_k w_k\,z_k, \qquad w_k \propto \text{IC}_k$$

When the signals are uncorrelated, IC-weighting is actually optimal, and the composite IC is

$$\text{IC}_{\text{combo}} = \sqrt{\sum_k \text{IC}_k^2}$$

For A = 0.05, B = 0.01: $\sqrt{0.0025 + 0.0001} \approx 0.051$, better than A alone, as it should be.

### Step 5: The optimal combination

When signals are correlated, the best linear weights solve a problem you have seen before. Let $\mathbf{c}$ be the vector of signal ICs and $\Sigma$ the correlation matrix *between the signals*. The composite $\mathbf{w}^\top \mathbf{z}$ has IC

$$\text{IC}(\mathbf{w}) = \frac{\mathbf{w}^\top \mathbf{c}}{\sqrt{\mathbf{w}^\top \Sigma\,\mathbf{w}}}$$

This is a Sharpe ratio in disguise (expected payoff over risk), and just as in the Mean-Variance lesson, it is maximized by

$$\mathbf{w}^* \propto \Sigma^{-1}\mathbf{c}, \qquad \text{IC}^* = \sqrt{\mathbf{c}^\top \Sigma^{-1}\mathbf{c}}$$

Intuition from the two-signal case: the optimal weight on A is proportional to $\text{IC}_A - \rho\,\text{IC}_B$ — A's IC *minus the part B already explains*.

**Warning.** With many correlated signals, $\Sigma^{-1}$ amplifies estimation error, just as it does for portfolio weights (Estimating Covariance in Practice). The "optimal" weights can be wild, including negative weights on signals that are individually good. Practitioners shrink them toward equal or IC weights, and re-estimate them only on data the signals have not been tuned on.

### Step 6: Orthogonalization — does a new signal add anything?

A researcher brings you signal B with a nice IC of 0.04. But you already trade A, and B has correlation 0.8 with A. Is B new information, or A in disguise?

**Orthogonalize** B against A: on each date, regress B on A across stocks and keep the residual,

$$B^{\perp} = B - \hat{\gamma}A, \qquad \hat{\gamma} = \frac{\operatorname{cov}(A, B)}{\operatorname{var}(A)}$$

The residual $B^{\perp}$ is, by construction, uncorrelated with A: it is the part of B that A cannot explain. Its IC is B's **marginal** predictive power. With standardized signals it works out to

$$\text{IC}(B^{\perp}) = \frac{\text{IC}_B - \rho\,\text{IC}_A}{\sqrt{1 - \rho^2}}$$

If this is near zero, B is a repackaging of A. If it is clearly positive, B brings something new, and $B^{\perp}$ can be added to the composite as an uncorrelated component (Step 4).

Order matters: orthogonalizing B against A keeps all of A and only B's residual. Desks orthogonalize new signals against the existing composite and against standard factors (Lesson 4), so that each new signal is credited only for what it adds.

![Vector B split into the part along A and a perpendicular part BâŠ¥, the only new information B adds](/diagrams/stage-4/statistical-arbitrage-and-signals/06-orthogonalization-geometry.svg)

### Step 7: Staying honest

Every weight you estimate is a parameter fitted to history. Five practical rules:

1. Estimate ICs and correlations out of sample (the Forecasting and Out-of-Sample Evaluation lesson).
2. Prefer simple schemes (equal or IC weights) unless the optimal weights are stable across sub-periods.
3. Change weights slowly; a composite whose weights jump every month adds turnover (Lesson 7) and noise.
4. Do not flip a signal's sign because an optimizer asks for a small negative weight; set it to zero instead.
5. Check that the composite's IC is higher *out of sample* than the best individual signal's — the whole point of combining.

## Examples

### Example 1: Equal, IC-weighted, and orthogonalized — on simulated data

Two signals with correlation about 0.3, both genuinely predictive. We compare their ICs, two composites, and B's marginal IC after orthogonalizing against A.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(5)
T, N, rho = 120, 500, 0.3
A = rng.normal(size=(T, N))
B = rho * A + np.sqrt(1 - rho**2) * rng.normal(size=(T, N))   # corr(A, B) = 0.3
ret = 0.04 * A + 0.03 * B + rng.normal(size=(T, N))           # next-period returns (scaled)

def mean_ic(s):
    return pd.DataFrame(s).corrwith(pd.DataFrame(ret), axis=1).mean()

def cs_z(s):                                                  # cross-sectional z-score per date
    return (s - s.mean(axis=1, keepdims=True)) / s.std(axis=1, keepdims=True)

ic_A, ic_B = mean_ic(A), mean_ic(B)
equal = cs_z(A + B)
ic_w = cs_z(ic_A * A + ic_B * B)
# orthogonalize B against A, date by date: keep the residual of B regressed on A
slope = (A * B).mean(axis=1, keepdims=True) / (A * A).mean(axis=1, keepdims=True)
B_orth = B - slope * A

print(f"corr(A, B)         = {np.corrcoef(A.ravel(), B.ravel())[0, 1]:.3f}")
print(f"IC of A            = {ic_A:.4f}")
print(f"IC of B            = {ic_B:.4f}")
print(f"IC equal-weight    = {mean_ic(equal):.4f}")
print(f"IC IC-weighted     = {mean_ic(ic_w):.4f}")
print(f"IC of B orth. to A = {mean_ic(B_orth):.4f}")
```

```
corr(A, B)         = 0.294
IC of A            = 0.0502
IC of B            = 0.0454
IC equal-weight    = 0.0594
IC IC-weighted     = 0.0596
IC of B orth. to A = 0.0321
```

(The slope uses raw second moments rather than demeaned covariances; since the simulated signals have mean zero, the difference is negligible.)

Check against the formulas. Equal weights: $(0.0502 + 0.0454)/\sqrt{2 \times 1.294} = 0.0956/1.6087 \approx 0.0594$, matching. Optimal: $\text{IC}^* = \sqrt{\mathbf{c}^\top\Sigma^{-1}\mathbf{c}} \approx 0.0596$, so IC-weighting is essentially optimal here because the two ICs are similar. B's marginal IC: $(0.0454 - 0.294 \times 0.0502)/\sqrt{1 - 0.294^2} \approx 0.0306/0.9558 \approx 0.032$, matching. About 70% of B's IC is genuinely new information; the rest overlaps with A. Combining lifts the IC from 0.050 to 0.060, a 19% improvement for free.

### Example 2: Three uncorrelated classic signals

Value, momentum and quality have ICs 0.03, 0.04 and 0.02 and (for this example) are uncorrelated.

- Equal weights: $(0.03 + 0.04 + 0.02)/\sqrt{3} = 0.09/1.732 \approx 0.052$.
- IC weights (optimal when uncorrelated): $\sqrt{0.0009 + 0.0016 + 0.0004} = \sqrt{0.0029} \approx 0.054$.

Both beat the best single signal (0.04) by 30% or more. In reality value and momentum are *negatively* correlated (cheap stocks have usually fallen), which makes the combination even better — the classic reason desks run value and momentum together.

### Example 3: A signal that adds nothing

Existing signal A has IC 0.05. Candidate B has IC 0.04 and correlation 0.8 with A. Marginal IC:

$$\text{IC}(B^{\perp}) = \frac{0.04 - 0.8 \times 0.05}{\sqrt{1 - 0.64}} = \frac{0.04 - 0.04}{0.6} = 0$$

B's entire IC is explained by its overlap with A. Despite looking good on its own, it adds nothing, and including it would only double-count A.

## Problems

**Problem 1.** Two signals each have IC 0.03 and correlation 0.2. What is the IC of their equal-weighted composite?

**Problem 2.** Repeat Problem 1 with correlation −0.3. Why does negative correlation between signals help?

**Problem 3.** Signal A has IC 0.05 and signal B has IC 0.01; they are uncorrelated. Compute the composite IC with equal weights and with IC weights. Which is better than A alone?

**Problem 4.** Two signals have ICs 0.04 and 0.03 and correlation 0.5. Find the optimal weights (normalized to sum to 1) and the optimal composite IC.

**Problem 5.** You trade signal A (IC 0.05). A new signal B has IC 0.03 and correlation 0.6 with A. What is B's marginal IC after orthogonalizing against A? Interpret.

**Problem 6.** A researcher optimizes the weights of 20 signals on five years of data and reports that the composite's in-sample IC is 0.09, while the best single signal's is 0.04. Give two reasons to expect a much lower IC live, and two things you would do about it.

## Solutions

**Solution 1.** $\text{IC} = (0.03 + 0.03)/\sqrt{2 \times 1.2} = 0.06/\sqrt{2.4} \approx 0.06/1.549 \approx 0.0387$.

**Solution 2.** $0.06/\sqrt{2 \times 0.7} = 0.06/\sqrt{1.4} \approx 0.06/1.183 \approx 0.0507$. Negatively correlated signals partly cancel each other's *noise* while their *predictions* both point toward future returns. The composite's variance shrinks (the denominator falls) while its covariance with returns stays the same, so the IC rises — the signal-space version of hedging.

**Solution 3.** Equal: $(0.05 + 0.01)/\sqrt{2} \approx 0.0424$, worse than A alone. IC-weighted: $\sqrt{0.05^2 + 0.01^2} = \sqrt{0.0026} \approx 0.0510$, slightly better than A alone. With very unequal quality, equal weighting dilutes the good signal.

**Solution 4.** Unnormalized weights $\Sigma^{-1}\mathbf{c} \propto (\text{IC}_A - \rho\,\text{IC}_B,\ \text{IC}_B - \rho\,\text{IC}_A) = (0.04 - 0.015,\ 0.03 - 0.02) = (0.025,\ 0.010)$ (the common factor $1/(1 - \rho^2)$ does not affect the ratio). Normalized: $0.025/0.035 \approx 0.714$ and $0.010/0.035 \approx 0.286$. Optimal IC: $\mathbf{c}^\top\Sigma^{-1}\mathbf{c} = (0.04 \times 0.025 + 0.03 \times 0.010)/(1 - 0.25) = 0.0013/0.75 \approx 0.001733$, so $\text{IC}^* \approx \sqrt{0.001733} \approx 0.0416$. Only slightly above A's 0.04: with correlation 0.5, B has little to add.

**Solution 5.** $\text{IC}(B^{\perp}) = (0.03 - 0.6 \times 0.05)/\sqrt{1 - 0.36} = (0.03 - 0.03)/0.8 = 0$. B's predictive power is entirely the part it shares with A. Adding B would just increase A's effective weight; it is not a new signal.

**Solution 6.** Reasons: (1) with 20 weights fitted to the same data used to measure the IC, the optimizer exploits noise — it finds weights that happened to work in that sample (overfitting); (2) $\Sigma^{-1}$ with 20 correlated signals amplifies estimation errors, producing extreme weights that do not persist; also, some of the 20 signals may themselves have been selected on the same data. Remedies: estimate weights on one period and measure the composite IC on a later, untouched period (or with rolling out-of-sample re-estimation); shrink the weights toward equal or IC weights; and constrain weights to be non-negative for signals with a positive stand-alone IC.
