---
title: "Optimization in Practice"
order: 9
est_minutes: 32
---

## Theory

The previous lessons gave you the theory: formulations, gradient and Newton methods, Lagrange and KKT conditions, LPs, QPs, convexity, and regularized regression. This lesson is about what happens when you actually run an optimizer on real data, in Python, on a deadline. Real optimizations fail in predictable ways: the solver quietly stops early, variables on wildly different scales slow everything down, a non-convex objective traps you in a poor local minimum, the dataset is too large for full gradients, or, most dangerous of all, the optimizer works perfectly and finds a "great" answer that is pure noise. Each has a standard fix.

### Step 1: The `scipy.optimize` toolbox

For most research-scale problems, `scipy.optimize` is enough. The main entry points:

- `minimize(fun, x0, method=...)`: general minimization from a starting point `x0`. Common methods: `"BFGS"` (unconstrained, builds up an approximate Hessian from gradients, so Newton-like speed without second derivatives), `"L-BFGS-B"` (the same idea for large problems, with bounds on each variable), `"SLSQP"` (bounds plus equality and inequality constraints, as in Lesson 6), and `"Nelder-Mead"` (no derivatives at all, slow but robust for small, noisy problems).
- `linprog`: linear programs (Lesson 5).
- `brentq` / `root_scalar`: one-dimensional root-finding with a bracket (Lesson 3).
- `least_squares`: nonlinear least-squares fitting, the natural tool for calibrating a model to market prices.

Every result comes back as an object with fields such as `x` (the solution), `fun` (the objective there), `success`, `message`, and `nit` (iterations used). **Always check `success` and read `message`.** A solver that hit its iteration limit still returns an `x`, and it will look like an answer. If you do not supply the gradient, scipy estimates it by finite differences (nudging each variable slightly), which costs extra function evaluations and adds a little error. For smooth objectives where you know the gradient formula, passing it via `jac=` is faster and more accurate.

### Step 2: Scaling and conditioning

Recall from Lesson 2 that gradient descent on $f(x, y) = x^2 + 5y^2$ zigzags because the curvatures differ. Now make it worse: $f(x, y) = x^2 + 100y^2$. The curvatures are 2 and 200, so the step size must satisfy $\eta < 2/200 = 0.01$. With $\eta$ just under that limit, the $x$ error shrinks by a factor of only about $1 - 0.01 \times 2 = 0.98$ per step, and reducing it a hundredfold takes about 228 steps.

Now change variables: let $u = 10y$. Then $f = x^2 + u^2$, both curvatures are 2, and gradient descent with $\eta = 0.5$ lands on the minimum in one step. Nothing about the problem changed except the units.

This is not a toy concern. Suppose a model has one parameter measured in basis points (values around 50) and another as a decimal (values around 0.02). Or a regression uses raw features where one is a price (around 150) and another is a return (around 0.001). The objective's curvatures then differ by factors of millions: a huge **condition number** (the ratio of largest to smallest curvature, Lessons 2 and 8). Solvers slow down, stop early, or lose accuracy. The rules:

- Put variables on comparable scales: weights as decimals, features standardized (subtract the mean, divide by the standard deviation), parameters in natural units of order 1.
- Keep the objective itself of order 1. Default stopping tolerances are absolute: a portfolio variance of $0.0001$ may be declared "converged" before anything useful has happened. Minimizing variance times 10,000, or volatility in percent, avoids that.

### Step 3: Local minima and multi-start

For a non-convex objective (Lesson 7), any local method returns whichever valley its starting point leads to. The simplest defense is **multi-start**: run the optimizer from many random starting points and keep the best result.

It is not a guarantee, but the odds are easy to reason about. If a random start lands in the global minimum's basin with probability $p$, then $N$ independent starts all miss it with probability $(1 - p)^N$, which shrinks quickly as $N$ grows. Multi-start also gives you diagnostics for free: if all runs agree, the landscape is probably benign; if they scatter across many different answers, the problem is badly posed and deserves a rethink (more constraints, regularization, fewer parameters).

### Step 4: Stochastic gradient descent

For least squares on $n$ data points, the gradient is a sum over all $n$ points. With 10 million rows, one gradient is 10 million computations, and gradient descent needs many gradients. **Stochastic gradient descent** (SGD) instead estimates the gradient from a small random **mini-batch** of, say, 32 points, and takes a step using that estimate.

Each estimate is noisy, but on average it points in the right direction (it is an unbiased estimate of the full gradient), and it is hundreds of thousands of times cheaper. You take many cheap, slightly wrong steps instead of a few expensive, exact ones. One pass through the whole dataset is called an **epoch**.

The noise has a consequence: with a fixed step size, SGD does not settle exactly at the minimum. It keeps jittering in a small region around it, whose size depends on the step size.

![A jagged line tracking an estimated coefficient across nearly a thousand mini-batch steps: it drops quickly from zero toward the true value in the first few dozen steps, then jitters in a narrow band around a dashed line marking the true value for the rest of the run](/diagrams/stage-3/optimization-methods/09-sgd-noise-ball.svg)

Practical fixes are to shrink the step size over time (a **learning-rate schedule**) or to average the recent iterates. SGD and its variants (momentum, Adam) are how all modern neural networks are trained, including the return-prediction models used at quant funds.

### Step 5: Overfitting the optimizer

This is the most important section of the module. An optimizer is a machine for finding the best-looking answer. When the objective is measured on historical data, "best-looking" includes "luckiest." Suppose you backtest 200 variants of a strategy (different lookback windows, thresholds, stop-losses) and pick the one with the highest Sharpe ratio. Even if every variant is worthless, the maximum of 200 noisy estimates is far above zero. The optimizer has not found skill; it has found the largest noise.

This is called **overfitting** (or **selection bias**, or in trading, **backtest overfitting**). Its signature: excellent in-sample performance that collapses out-of-sample. It gets worse with more parameters, more variants tried, and less data. Defenses:

- **Hold out data.** Choose parameters on one period, evaluate on a later period never used for any decision. For time series, use **walk-forward** testing: fit on data up to a date, test on the next block, roll forward.
- **Count your trials.** A Sharpe ratio found after testing 200 variants must clear a much higher bar than one found on the first try. There are formal "deflated Sharpe ratio" adjustments for this.
- **Regularize and simplify.** Fewer parameters and penalties (Lesson 8) shrink the space the optimizer can exploit.
- **Demand an economic reason.** A parameter setting that works only at a lookback of exactly 37 days, but not 35 or 40, is almost certainly noise.

### Step 6: A practical checklist

Before trusting any optimization result: Is the problem convex? If not, did I multi-start? Did the solver report success, and do the KKT conditions or a quick perturbation check agree? Are variables and objective sensibly scaled? Do the results make economic sense (no absurd weights, no parameters at their bounds for no reason)? And if the objective came from historical data: how would this look on data the optimizer never saw?

## Examples

**Example 1: Multi-start with `scipy.optimize.minimize`.**
The function $f(x, y) = (x^2 - 1)^2 + 0.3x + y^2$ has two valleys, one near $x = -1$ (deeper, because the $0.3x$ term lowers it) and one near $x = +1$.

```python
import numpy as np
from scipy.optimize import minimize

def f(p):
    x, y = p
    return (x**2 - 1)**2 + 0.3 * x + y**2    # two valleys, near x = -1 and x = +1

rng = np.random.default_rng(42)
results = []
for _ in range(10):
    start = rng.uniform(-2, 2, size=2)
    res = minimize(f, start, method="BFGS")
    results.append((res.fun, res.x))
    print(f"start ({start[0]:+.2f}, {start[1]:+.2f}) -> x = {res.x[0]:+.4f}, f = {res.fun:+.4f}")

best_f, best_x = min(results, key=lambda r: r[0])
print("best found:", np.round(best_x, 4) + 0.0, round(best_f, 4))
```

Output:

```
start (+1.10, -0.24) -> x = +0.9601, f = +0.2941
start (+1.43, +0.79) -> x = +0.9601, f = +0.2941
start (-1.62, +1.90) -> x = -1.0356, f = -0.3054
start (+1.04, +1.14) -> x = +0.9601, f = +0.2941
start (-1.49, -0.20) -> x = -1.0356, f = -0.3054
start (-0.52, +1.71) -> x = -1.0356, f = -0.3054
start (+0.58, +1.29) -> x = +0.9601, f = +0.2941
start (-0.23, -1.09) -> x = -1.0356, f = -0.3054
start (+0.22, -1.74) -> x = +0.9601, f = +0.2941
start (+1.31, +0.53) -> x = +0.9601, f = +0.2941
best found: [-1.0356  0.    ] -0.3054
```

Six of the ten runs end in the worse valley, and every one of them reports success. Only the comparison across starts reveals that $f = 0.2941$ is not the true minimum. Here the starting $x$ fully decides the outcome (negative starts go left, positive go right, since the hump sits near $x = 0.075$), which is typical: basins of attraction are regions of starting points.

*Why this matters on a desk:* model calibrations are routinely run from a few different starting points, and the spread of the resulting parameters is itself reported as a measure of how well identified the model is.

**Example 2: Stochastic gradient descent on a regression.**

```python
import numpy as np

rng = np.random.default_rng(1)
n = 10_000
X = rng.normal(0, 1, size=(n, 2))
y = X @ np.array([0.5, -0.3]) + rng.normal(0, 1, n)

beta = np.zeros(2)
eta, batch = 0.05, 32
for epoch in range(3):
    order = rng.permutation(n)
    for start in range(0, n, batch):
        idx = order[start:start + batch]
        Xb, yb = X[idx], y[idx]
        grad = 2 * Xb.T @ (Xb @ beta - yb) / len(idx)   # gradient on a mini-batch only
        beta -= eta * grad
    print(f"epoch {epoch + 1}: beta = {np.round(beta, 4)}")

print("exact OLS:     ", np.round(np.linalg.lstsq(X, y, rcond=None)[0], 4))
```

Output:

```
epoch 1: beta = [ 0.4865 -0.3546]
epoch 2: beta = [ 0.491  -0.2699]
epoch 3: beta = [ 0.5208 -0.3317]
exact OLS:      [ 0.5086 -0.302 ]
```

Each mini-batch gradient uses only 32 of the 10,000 rows, yet after a single epoch the estimate is already close to the exact OLS answer. Notice that it does not keep improving: the second coefficient goes $-0.3546$, $-0.2699$, $-0.3317$, jittering around $-0.302$. That is the noise ball of a constant step size. Shrinking $\eta$ over the epochs would let it settle.

*Why this matters on a desk:* with tick data or large cross-sections of features, exact solutions are too slow to recompute continually, while SGD can update a model incrementally as each new batch of data arrives.

**Example 3: The optimizer finds noise.**

```python
import numpy as np

rng = np.random.default_rng(7)
days_in, days_out, n_strats = 500, 500, 200
# 200 "strategies" whose daily returns are pure noise: true Sharpe ratio = 0 for all
rets = rng.normal(0, 0.01, size=(days_in + days_out, n_strats))

def sharpe(r):
    return np.sqrt(252) * r.mean(axis=0) / r.std(axis=0)

s_in = sharpe(rets[:days_in])
s_out = sharpe(rets[days_in:])
best = np.argmax(s_in)
print(f"best in-sample Sharpe:      {s_in[best]:.2f}")
print(f"same strategy out-of-sample: {s_out[best]:.2f}")
print(f"average out-of-sample:      {s_out.mean():.2f}")
```

Output:

```
best in-sample Sharpe:      2.43
same strategy out-of-sample: -0.11
average out-of-sample:      0.05
```

Every strategy is a coin flip, yet choosing the best of 200 on two years of data produced an in-sample annualized Sharpe of 2.43, a number that would impress most allocators. On the next two years, the same strategy scored $-0.11$. The "optimization" here is just `argmax`, but any parameter search over a backtest does the same thing in a more disguised form.

*Why this matters on a desk:* this is arguably the single most common way quant strategies fail after launch. Experienced researchers assume every backtest is overfit until an honest out-of-sample test says otherwise.

## Problems

**Problem 1.** For $f(x, y) = x^2 + 100y^2$: (a) what is the largest step size for which gradient descent converges? (b) Using $\eta = 0.009$, by what factor does the $x$ error shrink each step, and about how many steps are needed to reduce it a hundredfold? (c) Rescale with $u = 10y$. What step size now solves the problem in one step?

**Problem 2.** You run `minimize` to calibrate a model and get back `success: False`, `message: 'Maximum number of iterations has been exceeded.'`, and a parameter vector that looks plausible. List three things you should check or try before using the result.

**Problem 3.** For a non-convex calibration, a random starting point ends up in the global minimum's basin with probability 0.3. (a) With 10 independent starts, what is the probability at least one finds the global minimum? (b) How many starts are needed for at least 99%?

**Problem 4.** Fit $y = \beta x$ by SGD on squared error. The current estimate is $\beta = 0$, the step size is $\eta = 0.1$, and the mini-batch is the two points $(x, y) = (1, 2)$ and $(2, 3)$. Using the mini-batch gradient $\frac{2}{|B|}\sum_{i \in B} x_i(\beta x_i - y_i)$, where $|B|$ is the batch size, compute the updated $\beta$.

**Problem 5.** A researcher tests 100 variants of a strategy on 4 years of daily data and reports the best annualized Sharpe ratio. Suppose every variant truly has a Sharpe of 0, the estimated annualized Sharpe of each is roughly normal with standard deviation $1/\sqrt{\text{years}}$, and the expected maximum of 100 independent standard normals is about 2.5. Estimate the expected best reported Sharpe. What does this imply about how to read a backtest?

## Solutions

**Solution 1.** (a) The largest curvature is 200, so $\eta < 2/200 = 0.01$.
(b) The $x$ update is $x_{k+1} = (1 - 2\eta)x_k = (1 - 0.018)x_k = 0.982x_k$. To shrink by 100: $0.982^k \le 0.01$, so $k \ge \ln(0.01)/\ln(0.982) \approx 253.5$, i.e. 254 steps. (The $y$ factor is $1 - 200 \times 0.009 = -0.8$, so $y$ converges quickly; $x$ is the bottleneck.)
(c) With $u = 10y$, $f = x^2 + u^2$, gradient $(2x, 2u)$. With $\eta = 0.5$: $x_1 = x_0 - 0.5 \times 2x_0 = 0$ and likewise $u_1 = 0$. One step. The problem is identical; only the units changed, and the condition number dropped from 100 to 1.

**Solution 2.** (1) Check whether the objective was still falling meaningfully at the end: if so, raise the iteration limit and rerun from the returned point. (2) Check scaling: are the parameters of wildly different magnitudes, or is the objective very small in absolute terms? Rescale and rerun (Step 2). (3) Check whether some parameters are pinned at their bounds or drifting toward extreme values, which suggests the model is poorly identified or the formulation is wrong. Also useful: supply an analytic gradient if possible, try a different method (for example L-BFGS-B instead of Nelder-Mead), and multi-start to see whether different runs agree. Never use a non-converged result without understanding why it did not converge.

**Solution 3.** (a) All 10 starts miss with probability $0.7^{10} = 0.0282$, so at least one hits with probability $1 - 0.0282 = 0.9718$, about 97%.
(b) Need $0.7^N \le 0.01$: $N \ge \ln(0.01)/\ln(0.7) = 12.9$, so 13 starts.

**Solution 4.** Residuals at $\beta = 0$: $\beta x_i - y_i = -2$ and $-3$. Gradient: $\frac{2}{2}\big(1 \times (-2) + 2 \times (-3)\big) = -8$. Update: $\beta = 0 - 0.1 \times (-8) = 0.8$. (For comparison, the least-squares slope through the origin for just these two points is $(1 \times 2 + 2 \times 3)/(1 + 4) = 1.6$, so this step moved half the way there. Other mini-batches would pull it in slightly different directions.)

**Solution 5.** The standard deviation of each estimate is $1/\sqrt{4} = 0.5$. The best of 100 lands about 2.5 standard deviations above the true value of 0: $2.5 \times 0.5 = 1.25$. So a researcher with no skill at all should expect to report a Sharpe around 1.25 after testing 100 variants. A backtest Sharpe means little without knowing how many things were tried: the more variants tested, the higher the bar. The honest benchmark is performance on data that played no part in the selection, and any reported in-sample figure should be discounted for the number of trials behind it.
