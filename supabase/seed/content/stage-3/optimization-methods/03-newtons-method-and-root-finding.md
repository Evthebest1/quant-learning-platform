---
title: "Newton's Method and Root-Finding"
order: 3
est_minutes: 32
---

## Theory

In Stage 2 you saw that implied volatility is "the volatility that makes Black-Scholes match the market price." That sentence hides a real computational problem: Black-Scholes gives price as a function of volatility, but there is no formula that runs it backwards. The same is true of a bond's yield to maturity. Every options desk and every fixed-income desk solves this kind of "run the formula backwards" problem millions of times a day. The tools are called **root-finding** methods, and the two you need to know are bisection (slow, bulletproof) and Newton's method (fast, occasionally fragile). Newton's method is also, it turns out, a sharper optimization method than gradient descent.

### Step 1: What root-finding means, and why it is an optimization tool

A **root** of a function $g$ is a value $x$ where $g(x) = 0$. Many "solve for" problems are root-finding problems once you move everything to one side:

- **Implied volatility.** Find $\sigma$ with $\text{BS}(\sigma) - C_{\text{mkt}} = 0$, where $\text{BS}(\sigma)$ is the Black-Scholes price at volatility $\sigma$ and $C_{\text{mkt}}$ is the quoted price.
- **Yield to maturity (YTM).** Find the single discount rate $y$ at which the bond's discounted cash flows equal its market price: $P(y) - P_{\text{mkt}} = 0$.

And here is the link to optimization: in Stage 1 you learned that a smooth function's minimum sits where $f'(x) = 0$. So minimizing $f$ is the same as finding a root of $g = f'$. Any root-finder is secretly an optimizer.

### Step 2: Bisection, the method that cannot fail

Suppose $g$ is continuous, $g(a) < 0$ and $g(b) > 0$. Then somewhere between $a$ and $b$ the function must cross zero (the intermediate value theorem). **Bisection** exploits this: check the midpoint $m = (a+b)/2$. If $g(m) > 0$, the root is in $[a, m]$; otherwise it is in $[m, b]$. Keep the half that still has a sign change, and repeat.

Try it on $g(x) = x^2 - 2$, whose positive root is $\sqrt{2} \approx 1.41421$. Start with $[1, 2]$ since $g(1) = -1 < 0$ and $g(2) = 2 > 0$.

- Midpoint $1.5$: $g(1.5) = 0.25 > 0$, keep $[1, 1.5]$.
- Midpoint $1.25$: $g = -0.4375 < 0$, keep $[1.25, 1.5]$.
- Midpoint $1.375$: $g < 0$, keep $[1.375, 1.5]$.
- Midpoint $1.4375$: $g > 0$, keep $[1.375, 1.4375]$.

Each step halves the interval, so after $n$ steps its width is $(b - a)/2^n$. That is guaranteed, which is the good news. The bad news: it gains only one binary digit per step, so reaching a width of $10^{-10}$ from a width of 1 takes about 34 steps.

### Step 3: Newton's method, from a tangent line

Newton's idea: near your current guess $x_k$, the curve looks like its tangent line (the first-order Taylor approximation from Stage 1):

$$
g(x) \approx g(x_k) + g'(x_k)(x - x_k)
$$

A line is easy to solve. Set the right side to zero and call the solution your next guess:

$$
x_{k+1} = x_k - \frac{g(x_k)}{g'(x_k)}
$$

On $g(x) = x^2 - 2$ with $g'(x) = 2x$, starting at $x_0 = 1$:

- $x_1 = 1 - \frac{1 - 2}{2} = 1.5$
- $x_2 = 1.5 - \frac{0.25}{3} = 1.4166667$
- $x_3 = 1.4142157$
- $x_4 = 1.4142136$ (correct to all 7 digits shown, and in fact to about 12)

Compare: bisection after four steps knew the answer was between $1.375$ and $1.4375$. Newton after four steps has it to about 12 digits.

### Step 4: Why Newton is so fast, and when it breaks

Near the root, Newton's method has **quadratic convergence**: the error at the next step is roughly proportional to the *square* of the current error. If you are off by $0.01$, next you are off by about $0.0001$, then $0.00000001$. The number of correct digits roughly doubles each step. You can see it above: the errors are about $0.086$, $0.0025$, $0.000002$, then about $10^{-12}$.

![A log-scale error plot for finding √2: bisection's error falls in a straight line (halving each step), while Newton's error falls off a cliff, reaching machine precision in about five steps](/diagrams/stage-3/optimization-methods/03-bisection-vs-newton-convergence.svg)

The price for that speed is fragility:

- **Flat derivative.** The step is $g(x_k)/g'(x_k)$. If $g'(x_k)$ is close to zero, you divide by a tiny number and get thrown far away.
- **Bad starting point.** Far from the root the tangent line can be a poor guide and the iterates can overshoot, oscillate, or leave the region where the function is defined (for example, a negative volatility).
- **You need the derivative.** Bisection only needs values of $g$.

This is why production code commonly uses a **safeguarded** method: try a Newton step, and if it lands outside the current bracket or fails to reduce $|g|$, fall back to a bisection step. You get Newton's speed when things are nice and bisection's guarantee when they are not. `scipy.optimize.brentq`, the standard library root-finder, is a refined version of this idea.

### Step 5: Newton's method as an optimizer

To minimize $f$, apply Newton to $g = f'$. Then $g' = f''$ and the update becomes

$$
x_{k+1} = x_k - \frac{f'(x_k)}{f''(x_k)}
$$

Compare with gradient descent, $x_{k+1} = x_k - \eta f'(x_k)$. Newton is gradient descent with step size $\eta = 1/f''(x_k)$: a step automatically scaled by the curvature. In a sharply curved valley it takes small steps, in a flat one large steps. You no longer have to tune $\eta$. For a quadratic function, Newton lands on the minimum in exactly one step, because the tangent-line model of $f'$ is exact.

In several variables, $f''$ becomes the **Hessian matrix** $H$ (the matrix of second partial derivatives), and the step is $x_{k+1} = x_k - H^{-1}\nabla f(x_k)$. That matrix solve is expensive when there are many variables, which is why huge machine learning models use gradient methods, while small, smooth problems (a handful of model parameters) often use Newton-type methods.

### Step 6: Implied volatility, the flagship application

For implied volatility, $g(\sigma) = \text{BS}(\sigma) - C_{\text{mkt}}$ and its derivative is $g'(\sigma) = \partial \text{BS}/\partial \sigma$, which is exactly **vega**, the Greek you met in Stage 2. So the Newton update is

$$
\sigma_{k+1} = \sigma_k - \frac{\text{BS}(\sigma_k) - C_{\text{mkt}}}{\text{vega}(\sigma_k)}
$$

Two facts make this problem well-behaved. Vega is positive, so price increases steadily with volatility and there is only one root. And near the money, vega is large and changes slowly, so Newton converges in three or four steps from a starting guess like $\sigma_0 = 0.2$. The danger zone is deep out-of-the-money or very short-dated options, where vega is tiny: a small price error divided by a tiny vega gives a wild step. That is exactly where desks bracket the answer and fall back on bisection.

## Examples

**Example 1: Implied volatility by hand, then in code.**
A one-year at-the-money call has $S = 100$, $K = 100$, $r = 0.05$, and trades at 12.00. Start from $\sigma_0 = 0.20$.

- At $\sigma_0 = 0.20$: Black-Scholes price $10.4506$, vega $37.524$. Price error $-1.5494$. Step: $\sigma_1 = 0.20 + 1.5494/37.524 = 0.241291$.
- At $\sigma_1 = 0.241291$: price $12.00659$, vega $37.807$. Error $+0.00659$. Step: $\sigma_2 = 0.241291 - 0.00659/37.807 = 0.241117$.
- At $\sigma_2$: price error about $7 \times 10^{-8}$. One more step brings it to machine precision.

Implied volatility is about 24.11%. The code below does the same with a bisection comparison.

```python
from math import log, sqrt, exp
from scipy.stats import norm

def bs_call(S, K, T, r, sigma):
    d1 = (log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * sqrt(T))
    d2 = d1 - sigma * sqrt(T)
    return S * norm.cdf(d1) - K * exp(-r * T) * norm.cdf(d2)

def vega(S, K, T, r, sigma):
    d1 = (log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * sqrt(T))
    return S * norm.pdf(d1) * sqrt(T)

def implied_vol_newton(price, S, K, T, r, sigma=0.2, tol=1e-10):
    for i in range(50):
        diff = bs_call(S, K, T, r, sigma) - price
        print(f"iter {i}: sigma={sigma:.8f}  price error={diff:+.2e}")
        if abs(diff) < tol:
            return sigma
        sigma -= diff / vega(S, K, T, r, sigma)
    raise RuntimeError("did not converge")

def implied_vol_bisection(price, S, K, T, r, lo=0.01, hi=2.0, tol=1e-10):
    n = 0
    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        if bs_call(S, K, T, r, mid) > price:
            hi = mid
        else:
            lo = mid
        n += 1
    return 0.5 * (lo + hi), n

print(implied_vol_newton(12.00, S=100, K=100, T=1.0, r=0.05))
print(implied_vol_bisection(12.00, S=100, K=100, T=1.0, r=0.05))
```

Output:

```
iter 0: sigma=0.20000000  price error=-1.55e+00
iter 1: sigma=0.24129131  price error=+6.59e-03
iter 2: sigma=0.24111690  price error=+6.77e-08
iter 3: sigma=0.24111689  price error=+7.11e-15
0.2411168936821648
(0.24111689368597575, 35)
```

Newton needed 3 updates; bisection needed 35 halvings to pin the same answer to about 10 digits. Watch the price error: $10^{0}$, $10^{-3}$, $10^{-8}$, $10^{-15}$. That doubling of correct digits is quadratic convergence in action.

*Why this matters on a desk:* a volatility surface built from thousands of option quotes, refreshed many times a second, requires an implied-vol solver that is both fast and never fails. Newton with a bisection fallback is the standard answer.

**Example 2: Yield to maturity.**
A 3-year bond with face value 100 pays an annual coupon of 5 and trades at 97. The YTM $y$ solves

$$
P(y) = \frac{5}{1+y} + \frac{5}{(1+y)^2} + \frac{105}{(1+y)^3} = 97
$$

The derivative is $P'(y) = -\frac{5}{(1+y)^2} - \frac{10}{(1+y)^3} - \frac{315}{(1+y)^4}$. Start at the coupon rate, $y_0 = 0.05$, where the bond prices at par: $P(0.05) = 100$, $P'(0.05) = -272.325$.

- $y_1 = 0.05 - \frac{100 - 97}{-272.325} = 0.061016$. Then $P(y_1) = 97.0609$, $P'(y_1) = -261.368$.
- $y_2 = 0.061016 - \frac{0.0609}{-261.368} = 0.061249$. Then $P(y_2) = 97.000026$.
- $y_3 = 0.0612492$, with pricing error around $5 \times 10^{-12}$.

The YTM is about 6.125%. It makes sense that it is above the 5% coupon: the bond trades below par, so the buyer earns the coupon plus a pull-to-par gain.

*Why this matters on a desk:* every bond quoted "on yield" requires this inversion, and the derivative $P'(y)$ is (up to sign and scaling) the bond's duration, so Newton's method for yields literally uses duration as its step-size rule.

**Example 3: Newton as a one-step optimizer on a quadratic.**
Minimize $V(h) = 0.0625 - 0.09h + 0.04h^2$, the hedged variance from Lesson 1. $V'(h) = -0.09 + 0.08h$ and $V''(h) = 0.08$. From any start, say $h_0 = 0$:

$$
h_1 = 0 - \frac{-0.09}{0.08} = 1.125
$$

That is the exact answer, in one step. Gradient descent with $\eta = 10$ needed several steps to get close (Lesson 2, Problem 4). The reason: Newton's step size $1/V''$ is precisely the ideal step size for a quadratic.

*Why this matters on a desk:* many objectives in portfolio construction are close to quadratic near the optimum, which is why second-order (Newton-type) solvers typically converge to high precision in only a handful of iterations on them.

## Problems

**Problem 1.** Apply bisection to $g(x) = x^2 - 2$ on $[1, 2]$. (a) Give the interval after each of the first four steps. (b) How many steps are needed to guarantee an interval narrower than $10^{-6}$?

**Problem 2.** Use Newton's method to find $\sqrt[3]{10}$, i.e. the root of $g(x) = x^3 - 10$, starting from $x_0 = 2$. Compute three iterates to 7 decimal places.

**Problem 3.** Minimize $f(x) = e^x - 2x$ using Newton's method for optimization, starting from $x_0 = 0$. Write the update formula, compute $x_1$, $x_2$, $x_3$, and compare with the exact minimizer.

**Problem 4.** A 2-year bond with face value 100 pays an annual coupon of 4 and trades at 98. Take one Newton step for the YTM starting from $y_0 = 0.04$. Is the result above or below the true YTM of about 0.050768?

**Problem 5.** You are solving for the implied volatility of a deep out-of-the-money call. At your initial guess $\sigma_0 = 0.20$, the model price is 0.05 and the market price is 0.25, and vega is 0.40. (a) What volatility does one Newton step give? (b) Why is this step suspicious, and what would a robust solver do instead?

## Solutions

**Solution 1.** (a) Step 1: midpoint 1.5, $g(1.5) = 0.25 > 0$, interval $[1, 1.5]$. Step 2: midpoint 1.25, $g = -0.4375$, interval $[1.25, 1.5]$. Step 3: midpoint 1.375, $g = -0.109375$, interval $[1.375, 1.5]$. Step 4: midpoint 1.4375, $g = 0.06640625$, interval $[1.375, 1.4375]$.
(b) After $n$ steps the width is $1/2^n$. We need $2^n > 10^6$. Since $2^{19} = 524{,}288$ and $2^{20} = 1{,}048{,}576$, we need $n = 20$ steps.

**Solution 2.** $g'(x) = 3x^2$, so $x_{k+1} = x_k - \frac{x_k^3 - 10}{3x_k^2}$.
$x_1 = 2 - \frac{8 - 10}{12} = 2.1666667$.
$x_2 = 2.1666667 - \frac{10.1712963 - 10}{14.0833333} = 2.1545036$.
$x_3 = 2.1544347$.
The true value is $\sqrt[3]{10} = 2.1544347$ to 7 decimals, so three steps from a rough guess already give 7-digit accuracy.

**Solution 3.** $f'(x) = e^x - 2$ and $f''(x) = e^x$. The update is

$$
x_{k+1} = x_k - \frac{e^{x_k} - 2}{e^{x_k}} = x_k - 1 + 2e^{-x_k}
$$

$x_1 = 0 - 1 + 2 = 1$. $x_2 = 1 - 1 + 2e^{-1} = 0.735759$. $x_3 = 0.735759 - 1 + 2e^{-0.735759} = 0.694042$. The exact minimizer solves $e^x = 2$, so $x^* = \ln 2 = 0.693147$. The errors are $0.307$, $0.0426$, $0.00090$: each one is roughly half the square of the previous one ($0.5 \times 0.307^2 \approx 0.047$, $0.5 \times 0.0426^2 \approx 0.00091$), which is quadratic convergence. Since $f''(x) = e^x > 0$ everywhere, $f$ is convex and this is the global minimum.

**Solution 4.** $P(y) = \frac{4}{1+y} + \frac{104}{(1+y)^2}$ and $P'(y) = -\frac{4}{(1+y)^2} - \frac{208}{(1+y)^3}$. At $y_0 = 0.04$ the bond is at par: $P(0.04) = 100$, and $P'(0.04) = -3.6982 - 184.9112 = -188.609$. Newton step:

$$
y_1 = 0.04 - \frac{100 - 98}{-188.609} = 0.04 + 0.010604 = 0.050604
$$

This is slightly below the true YTM of $0.050768$ (check: $P(0.050604) = 98.030$, still a bit above 98, so the yield needs to rise a little more). The reason it undershoots: the price-yield curve is convex, so the tangent line at $y_0$ is steeper than the curve further out, and the linear approximation reaches 98 a bit too early. A second step closes the gap.

**Solution 5.** (a) $\sigma_1 = 0.20 - \frac{0.05 - 0.25}{0.40} = 0.20 + 0.50 = 0.70$.
(b) More than tripling the volatility guess in one step is a red flag. Vega is small for deep OTM options, and the model price is highly nonlinear in $\sigma$ there, so the tangent line is a poor guide: the step is likely to overshoot (and a larger price error or smaller vega could even push $\sigma$ negative, where Black-Scholes is undefined). A robust solver first brackets the root: find $\sigma_{\text{lo}}$ with model price below 0.25 and $\sigma_{\text{hi}}$ with model price above 0.25 (possible because price increases with $\sigma$). It then takes Newton steps only when they stay inside the bracket and reduce the error, and otherwise bisects. This keeps the guarantee of bisection with most of Newton's speed.
