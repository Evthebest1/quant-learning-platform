---
title: "Derivatives and Rates of Change"
order: 2
est_minutes: 30
---

## Theory

If limits are the foundation, the derivative is the first real tool built on top of it — and it's arguably the single most important mathematical object in quantitative finance. Every "Greek" you'll ever quote on a desk (delta, gamma, vega, theta, rho) is a derivative. So it's worth building this concept slowly and getting the intuition rock-solid.

**From average rate of change to instantaneous rate of change.** Suppose $f(x)$ is some function — say, the price of an option as a function of the underlying stock price $x$. The *average* rate of change of $f$ between $x$ and $x+h$ is the familiar "rise over run":

$$\frac{f(x+h) - f(x)}{h}$$

This tells you the average slope of the secant line connecting the two points $(x, f(x))$ and $(x+h, f(x+h))$. It's useful, but it blurs together everything that happens between $x$ and $x+h$. If you want the rate of change *at the exact instant* $x$ — not averaged over some window — you shrink $h$ toward zero and take the limit:

$$f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}$$

This is the definition of the **derivative** of $f$ at $x$, often also written $\frac{df}{dx}$. Geometrically, it's the slope of the tangent line to the curve $y = f(x)$ at the point $x$ — the "instantaneous slope." A function is called **differentiable** at $x$ if this limit exists there.

Note the connection to Lesson 1: differentiability requires the limit to exist, which requires continuity at that point. But continuity is not sufficient — recall $f(x) = |x|$ is continuous at $x=0$, yet it has a sharp corner there. Approaching from the right, the slope is $+1$; approaching from the left, the slope is $-1$. The two one-sided limits of the difference quotient disagree, so $f'(0)$ doesn't exist. A kinked payoff (like a vanilla option's payoff at the strike, at expiry) has exactly this issue — it's continuous but not differentiable at the kink.

**Basic derivative rules.** You won't re-derive these from the limit definition every time — you'll use a toolkit of standard rules. The ones you need immediately:

- **Power rule**: $\frac{d}{dx} x^n = n x^{n-1}$
- **Constant multiple**: $\frac{d}{dx}[c \cdot f(x)] = c \cdot f'(x)$
- **Sum rule**: $\frac{d}{dx}[f(x) + g(x)] = f'(x) + g'(x)$
- **Product rule**: $\frac{d}{dx}[f(x)g(x)] = f'(x)g(x) + f(x)g'(x)$
- **Quotient rule**: $\frac{d}{dx}\left[\frac{f(x)}{g(x)}\right] = \frac{f'(x)g(x) - f(x)g'(x)}{g(x)^2}$
- **Exponential**: $\frac{d}{dx} e^x = e^x$
- **Natural log**: $\frac{d}{dx} \ln x = \frac{1}{x}$

The chain rule — arguably the most important one for finance, since almost every quantity you'll differentiate is a composite function of something else — gets its own full lesson next (Lesson 3), because it deserves the space.

**Higher-order derivatives.** You can differentiate a derivative. The **second derivative**, written $f''(x)$ or $\frac{d^2f}{dx^2}$, measures the rate of change *of the rate of change* — i.e., how the slope itself is changing. Geometrically, it tells you about curvature: $f''(x) > 0$ means the function curves upward (convex), $f''(x) < 0$ means it curves downward (concave). This will become central in Lesson 6 (optimization and convexity) and is exactly what "gamma" measures for an option.

**Why this is the language of trading sensitivity.** Consider an option pricing function $V(S, \sigma, t, r)$ depending on the underlying spot price $S$, volatility $\sigma$, time $t$, and interest rate $r$. Every Greek is just a partial derivative of $V$ with respect to one of these inputs, holding the others fixed:

- **Delta** $\Delta = \frac{\partial V}{\partial S}$ — how much the option price moves per \$1 move in the underlying.
- **Gamma** $\Gamma = \frac{\partial^2 V}{\partial S^2}$ — how much delta itself moves per \$1 move in the underlying (the second derivative — curvature of the price curve).
- **Vega** — sensitivity to volatility, $\frac{\partial V}{\partial \sigma}$.
- **Theta** — sensitivity to time decay, $\frac{\partial V}{\partial t}$ (with a sign convention).
- **Rho** — sensitivity to interest rates, $\frac{\partial V}{\partial r}$.

We haven't formally covered partial derivatives yet (that's Lesson 5), but the pattern to internalize right now is simpler: **a derivative is a precise, local measure of sensitivity.** "How much does my P&L move if this one input wiggles by a tiny amount, holding everything else fixed?" is a question calculus answers directly and exactly, rather than through some rough approximation. This is why derivatives (the calculus kind) show up under the name "derivatives" (the financial instrument kind) is not a coincidence in spirit, even though the terms arose somewhat independently — an option's value is fundamentally about its *sensitivity* to an underlying, and sensitivity is a derivative.

There's a practical trading implication too: **delta tells you your hedge ratio.** If a call option has $\Delta = 0.60$, that means for a small move in the stock, the option's value moves by roughly 60% as much — so to be delta-neutral, you'd short 60 shares of stock per 100 option contracts (adjusting for contract multipliers). This isn't a hand-wavy approximation of hedging; it comes directly from the mathematical definition of the derivative as the instantaneous rate of change of the option price with respect to the stock price. As the stock moves, delta itself changes (that's gamma), so real hedging is a continuous re-balancing act — which is exactly why higher-order derivatives matter, not just the first one.

## Examples

**Example 1 — Derivative from first principles.**
Find $f'(x)$ for $f(x) = x^2$ using the limit definition, then check it against the power rule.

$$f'(x) = \lim_{h\to 0} \frac{(x+h)^2 - x^2}{h} = \lim_{h \to 0} \frac{x^2 + 2xh + h^2 - x^2}{h} = \lim_{h\to 0}\frac{2xh+h^2}{h} = \lim_{h\to0}(2x+h) = 2x$$

The power rule confirms it instantly: $\frac{d}{dx}x^2 = 2x$.

*Why this matters on a desk*: this is literally the computation from Problem/Example work in Lesson 1, generalized — every "shortcut rule" you use daily is provable from the same limit definition, so when a rule seems to misbehave (e.g., at a kink), you can always fall back to first principles to see why.

**Example 2 — Delta of a simplified option-like payoff (finance scenario).**
Suppose (for illustration, not full Black-Scholes) a simplified pricing function for a call-like structure is given by $V(S) = 0.02 S^2 + 0.5 S - 15$ for $S$ near current levels, where $S$ is the stock price in dollars and $V$ is the option value in dollars. Find the delta at $S = 40$.

$$V'(S) = \frac{d}{dS}\left[0.02S^2 + 0.5S - 15\right] = 0.04S + 0.5$$

At $S = 40$: $V'(40) = 0.04(40) + 0.5 = 1.6 + 0.5 = 2.1$.

Wait — a delta of 2.1 is unrealistic for a single vanilla option (delta is normally bounded between 0 and 1 for a call), which flags that this toy quadratic is just for illustrating the mechanics, not a real pricing model. Treat it as a stand-in "sensitivity function," not literal Black-Scholes.

*Why this matters on a desk*: this is exactly the workflow you'd follow with a real pricing formula — differentiate the pricing function with respect to spot, then plug in the current spot to get your live hedge ratio. The mechanics never change; only the formula for $V(S)$ gets more sophisticated.

**Example 3 — Second derivative and curvature.**
For $f(x) = x^3 - 6x^2 + 9x$, find $f'(x)$ and $f''(x)$, and evaluate both at $x = 1$ and $x = 3$.

$$f'(x) = 3x^2 - 12x + 9, \qquad f''(x) = 6x - 12$$

At $x=1$: $f'(1) = 3 - 12 + 9 = 0$, and $f''(1) = 6 - 12 = -6 < 0$ (concave down here).
At $x=3$: $f'(3) = 27 - 36 + 9 = 0$, and $f''(3) = 18 - 12 = 6 > 0$ (concave up here).

*Why this matters on a desk*: both points have zero slope (candidates for local max/min, covered fully in Lesson 6), but the sign of the second derivative tells them apart instantly — this is exactly the gamma-style logic used to distinguish a position that's "long convexity" from one that's "short convexity" at a given point.

## Problems

**Problem 1.** Find $f'(x)$ for $f(x) = 5x^3 - 2x^2 + 7x - 4$.

**Problem 2.** Using the limit definition directly, find $f'(x)$ for $f(x) = 3x + 2$ (a linear function). Confirm your answer matches what you'd expect intuitively for a straight line.

**Problem 3.** Find $\frac{d}{dx}\left[(2x+1)(x^2 - 3)\right]$ using the product rule.

**Problem 4.** Find $\frac{d}{dx}\left[\frac{x^2}{x+1}\right]$ using the quotient rule.

**Problem 5 (finance).** A simplified bond price function as a function of yield $y$ (in decimal, e.g. 0.05 for 5%) is approximated near current yields by $P(y) = 1000 - 4200y + 15000y^2$. (a) Find $P'(y)$, the approximate price sensitivity to yield (related to a bond's "dollar duration"). (b) Evaluate $P'(0.05)$ and interpret the sign.

**Problem 6 (finance).** A trading desk's approximate daily P&L as a function of the number of shares held overnight, $n$, net of financing cost, is modeled as $\Pi(n) = 0.8n - 0.0004n^2$ (in dollars), valid for $n \ge 0$. Find $\Pi'(n)$ and evaluate it at $n = 500$ and $n = 1200$. What does the changing sign of $\Pi'$ suggest is happening to the marginal value of holding one more share as $n$ grows?

## Solutions

**Solution 1.** Apply the power rule term by term:
$$f'(x) = 15x^2 - 4x + 7.$$

**Solution 2.** Using the definition:
$$f'(x) = \lim_{h\to0} \frac{[3(x+h)+2] - [3x+2]}{h} = \lim_{h\to0} \frac{3x+3h+2-3x-2}{h} = \lim_{h\to0}\frac{3h}{h} = \lim_{h\to0} 3 = 3.$$
This matches intuition: a line $y = 3x+2$ has constant slope 3 everywhere, so its derivative is the constant function $3$ — consistent with the fact that a straight secant line and the tangent line are literally the same line for a linear function.

**Solution 3.** Let $u = 2x+1$, $v = x^2-3$, so $u' = 2$, $v' = 2x$. By the product rule:
$$\frac{d}{dx}[uv] = u'v + uv' = 2(x^2-3) + (2x+1)(2x) = 2x^2 - 6 + 4x^2 + 2x = 6x^2 + 2x - 6.$$
(Check: expanding $uv$ directly first gives $2x^3 + x^2 - 6x - 3$, whose derivative is $6x^2 + 2x - 6$ — matches.)

**Solution 4.** Let $u = x^2$, $v = x+1$, so $u' = 2x$, $v' = 1$. By the quotient rule:
$$\frac{d}{dx}\left[\frac{u}{v}\right] = \frac{u'v - uv'}{v^2} = \frac{2x(x+1) - x^2(1)}{(x+1)^2} = \frac{2x^2+2x-x^2}{(x+1)^2} = \frac{x^2+2x}{(x+1)^2}.$$

**Solution 5.** (a) Differentiate term by term:
$$P'(y) = -4200 + 30000y.$$
(b) At $y = 0.05$: $P'(0.05) = -4200 + 30000(0.05) = -4200 + 1500 = -2700$.
The negative sign confirms the well-known inverse relationship between bond price and yield: as yield rises, price falls, at a rate of roughly \$2,700 per unit (100 percentage points) change in yield near this yield level — i.e., roughly \$0.27 per basis point (since 100 percentage points = 10{,}000 basis points, $2700 / 10{,}000 = \$0.27$), consistent with the bond having negative dollar duration with respect to yield.

**Solution 6.** Differentiate:
$$\Pi'(n) = 0.8 - 0.0008n.$$
At $n=500$: $\Pi'(500) = 0.8 - 0.0008(500) = 0.8 - 0.4 = 0.4 > 0$ — holding one more share still adds positive marginal P&L.
At $n=1200$: $\Pi'(1200) = 0.8 - 0.0008(1200) = 0.8 - 0.96 = -0.16 < 0$ — holding one more share now *subtracts* from P&L on the margin.
The sign flip means there's a point (where $\Pi'(n) = 0$, i.e. $n = 1000$) beyond which growing the position further destroys value rather than adding it — a direct preview of the critical-point logic in Lesson 6, where you'll find that optimum explicitly rather than just checking two sample points.
