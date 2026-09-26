---
title: "Derivatives and Rates of Change"
order: 2
est_minutes: 30
---

## Theory

If limits are the foundation, the derivative is the first real tool built on top of them — and it's arguably the single most important mathematical object in quantitative finance. Every "Greek" you'll ever quote on a desk (delta, gamma, vega, theta, rho) is a derivative. Let's build the idea slowly, from something you already understand — an average speed — up to the precise, instantaneous version a trading desk actually uses.

**Step 1: Start with something concrete — the average rate of change.**

Suppose $f(x)$ is the price of an option as a function of the underlying stock price $x$. If the stock is at $x=40$ and the option is worth $f(40) = 3.00$, and the stock moves to $x=41$ where the option is worth $f(41)=3.60$, then over that move the option gained 0.60 for a 1 move in the stock. That ratio, $\frac{0.60}{1} = 0.60$, is the **average rate of change** of the option price over that stretch. In general, for a move from $x$ to $x+h$:

$$\frac{f(x+h) - f(x)}{h}$$

This is just "rise over run" — the slope of the straight line connecting the two points $(x, f(x))$ and $(x+h, f(x+h))$, called a **secant line**. It's a genuinely useful number, but it has a blind spot: it blurs together everything that happened *between* $x$ and $x+h$. If the option's price accelerated partway through that move and decelerated later, the average rate of change hides all of that — it only tells you about the net effect over the whole interval.

**Step 2: Shrink the interval to get the rate at one exact instant.**

To find the rate of change *at the exact instant* $x$ — not averaged over some window, but the true instantaneous slope right there — you shrink $h$ toward zero. As $h$ gets smaller, the secant line gets closer to just touching the curve at a single point rather than crossing it at two points, and the interval you're averaging over shrinks until the "blurring" problem from Step 1 disappears. Taking that shrinking process all the way to its limit gives you:

$$f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}$$

This is the definition of the **derivative** of $f$ at $x$, also written $\frac{df}{dx}$. Geometrically, it's the slope of the **tangent line** — the line that just grazes the curve $y=f(x)$ at the point $x$ without crossing through it — rather than the secant line's cruder two-point slope. A function is called **differentiable** at $x$ if this limit actually exists there (some functions have no well-defined instantaneous slope at certain points, which is Step 3, next).

**Step 3: Differentiability needs continuity — but continuity alone isn't enough.**

Recall from Lesson 1 that a limit only exists if both one-sided limits agree. Applied here, that means differentiability requires the underlying function to be continuous at that point (no gap or jump to average across). But continuity is *not sufficient* on its own — a function can be perfectly continuous and still have no well-defined slope. The standard example is $f(x) = |x|$ at $x=0$: approaching from the right the difference-quotient slope is $+1$, approaching from the left it's $-1$, and since the two one-sided limits disagree, $f'(0)$ doesn't exist even though $f$ has no gap or jump there — just a sharp corner.

![The V-shaped graph of f(x)=|x|, with slope -1 on the left and +1 on the right meeting at a sharp corner](/diagrams/stage-1/calculus-for-trading/02-kink-not-differentiable.svg)

No single straight line can be tangent to that corner — the left and right slopes never converge to one answer. A vanilla option's payoff, at expiry, has exactly this issue at the strike: it's continuous (no jump in value) but not differentiable (there's a kink) right at the strike price.

**Step 4: A toolkit of shortcut rules — so you don't re-derive the limit every time.**

You won't grind through the limit definition every time you need a derivative — you'll use a small set of standard rules, each of which is itself provable from the limit definition above (you'll do exactly that for $f(x)=x^2$ in Example 1). Here's the toolkit you need immediately:

- **Power rule**: $\frac{d}{dx} x^n = n x^{n-1}$
- **Constant multiple**: $\frac{d}{dx}[c \cdot f(x)] = c \cdot f'(x)$
- **Sum rule**: $\frac{d}{dx}[f(x) + g(x)] = f'(x) + g'(x)$
- **Product rule**: $\frac{d}{dx}[f(x)g(x)] = f'(x)g(x) + f(x)g'(x)$
- **Quotient rule**: $\frac{d}{dx}\left[\frac{f(x)}{g(x)}\right] = \frac{f'(x)g(x) - f(x)g'(x)}{g(x)^2}$
- **Exponential**: $\frac{d}{dx} e^x = e^x$
- **Natural log**: $\frac{d}{dx} \ln x = \frac{1}{x}$

One rule is deliberately missing from this list: the **chain rule**, for differentiating a function of a function. It's arguably the most important single rule for finance, since almost every quantity you'll differentiate is a composite of several layers — so it gets its own full lesson next (Lesson 3) rather than a single bullet point here.

**Step 5: Differentiating a derivative — the second derivative.**

Since $f'(x)$ is itself a function of $x$, nothing stops you from differentiating it again. Do that, and you get the **second derivative**, written $f''(x)$ or $\frac{d^2f}{dx^2}$. What does it mean? $f'(x)$ measures the rate of change of $f$; $f''(x)$ measures the rate of change *of that rate of change* — in other words, how the slope itself is changing as $x$ moves. Geometrically, this tells you about **curvature**: if $f''(x) > 0$, the slope is increasing, which means the curve bends upward (convex, like the inside of a bowl); if $f''(x) < 0$, the slope is decreasing, which means the curve bends downward (concave, like the top of a dome). This becomes central in Lesson 6 (optimization and convexity), and it's exactly what "gamma" measures for an option, as you'll see in Step 6.

**Step 6: Why this is the language of trading sensitivity.**

Now put the pieces together. Consider an option pricing function $V(S, \sigma, t, r)$ that depends on the underlying spot price $S$, volatility $\sigma$, time $t$, and interest rate $r$. Every Greek you'll ever quote is just a derivative of $V$ with respect to one of these inputs, holding the others fixed for the moment (this "holding others fixed" idea is a **partial derivative**, formally covered in Lesson 5 — for now, just read it the same way you read an ordinary derivative):

- **Delta** $\Delta = \frac{\partial V}{\partial S}$ — how much the option price moves per \$1 move in the underlying.
- **Gamma** $\Gamma = \frac{\partial^2 V}{\partial S^2}$ — how much delta itself moves per \$1 move in the underlying (the second derivative from Step 5 — curvature of the price curve).
- **Vega** — sensitivity to volatility, $\frac{\partial V}{\partial \sigma}$.
- **Theta** — sensitivity to time decay, $\frac{\partial V}{\partial t}$ (with a sign convention).
- **Rho** — sensitivity to interest rates, $\frac{\partial V}{\partial r}$.

The pattern to internalize right now, before we've even formally covered partial derivatives, is simpler than the list makes it look: **a derivative is a precise, local measure of sensitivity.** "How much does my P&L move if this one input wiggles by a tiny amount, holding everything else fixed?" is a question calculus answers directly and exactly, rather than through a rough approximation. This is also why "derivatives" (the calculus concept) and "derivatives" (the financial instrument, i.e. options and swaps) share a name in spirit, even though the two usages arose somewhat independently: an option's value is fundamentally about its *sensitivity* to an underlying, and sensitivity is a derivative.

**Step 7: Why this matters concretely — delta as your hedge ratio.**

Here's the practical payoff. If a call option has $\Delta = 0.60$, that means for a small move in the stock, the option's value moves by roughly 60% as much. So to be delta-neutral — meaning your position's value doesn't move (to first order) if the stock ticks — you'd short 60 shares of stock per 100 option contracts (adjusting for contract multipliers). This isn't a hand-wavy rule of thumb; it follows directly from the mathematical definition of the derivative as the instantaneous rate of change of the option price with respect to the stock price. And because delta itself changes as the stock moves — that's exactly what gamma measures — real hedging is a continuous re-balancing act, not a one-time calculation. That's precisely why higher-order derivatives matter here, not just the first one.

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

![The curve x cubed minus 6x squared plus 9x, concave (dome-shaped) before x=2 and convex (bowl-shaped) after it](/diagrams/stage-1/calculus-for-trading/02-concavity-convexity-cubic.svg)

The curvature visibly flips at $x=2$ (the inflection point), which is exactly why $f''$ has opposite signs at $x=1$ and $x=3$.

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
The negative sign confirms the well-known inverse relationship between bond price and yield: as yield rises, price falls, at a rate of roughly \$2,700 per unit (100 percentage points) change in yield near this yield level — i.e., roughly 0.27 per basis point (since 100 percentage points = 10{,}000 basis points, $2700 / 10{,}000 = 0.27$), consistent with the bond having negative dollar duration with respect to yield.

**Solution 6.** Differentiate:
$$\Pi'(n) = 0.8 - 0.0008n.$$
At $n=500$: $\Pi'(500) = 0.8 - 0.0008(500) = 0.8 - 0.4 = 0.4 > 0$ — holding one more share still adds positive marginal P&L.
At $n=1200$: $\Pi'(1200) = 0.8 - 0.0008(1200) = 0.8 - 0.96 = -0.16 < 0$ — holding one more share now *subtracts* from P&L on the margin.
The sign flip means there's a point (where $\Pi'(n) = 0$, i.e. $n = 1000$) beyond which growing the position further destroys value rather than adding it — a direct preview of the critical-point logic in Lesson 6, where you'll find that optimum explicitly rather than just checking two sample points.
