---
title: "Partial Derivatives and Multivariable Sensitivity"
order: 5
est_minutes: 30
---

## Theory

Real pricing models don't depend on one variable — they depend on several at once. An option's value depends on spot, strike, time to expiry, volatility, and the interest rate, all simultaneously. A portfolio's value depends on the price of every position it holds. Lessons 2–4 taught you to handle one input at a time; this lesson generalizes that machinery to the multi-factor world every desk actually operates in. We'll build each new idea from a simple concrete case before writing the general formula.

**Step 1: Freezing everything except one variable.**

Take a function of two variables, $f(x,y) = x^2 y$. Suppose $y$ is fixed at $y=3$ for a moment — then $f$ becomes an ordinary function of $x$ alone: $f(x,3) = 3x^2$, and you already know how to differentiate that from Lesson 2: $\frac{d}{dx}[3x^2] = 6x$.

![The curve f(x,3)=3x squared with a tangent line at x=1, illustrating a two-variable function sliced at a fixed y](/diagrams/stage-1/calculus-for-trading/05-partial-derivative-slice.svg)

Freezing $y$ collapses the surface down to an ordinary curve you already know how to differentiate. That's the entire idea of a **partial derivative**: pick one variable to differentiate with respect to, and treat every other variable as if it were just a fixed number — a constant — for that calculation.

**Step 2: The formal notation, and why it looks different from an ordinary derivative.**

The **partial derivative of $f$ with respect to $x$**, written $\frac{\partial f}{\partial x}$ (the symbol $\partial$ is a stylized "d," used specifically to signal "there's more than one variable here, and I'm holding the others fixed"), is defined the same way an ordinary derivative is — as a limit of a difference quotient — except now $y$ is carried along, unchanged, on both sides of the subtraction:

$$\frac{\partial f}{\partial x} = \lim_{h\to 0} \frac{f(x+h, y) - f(x,y)}{h}$$

Mechanically, this changes nothing about *how* you differentiate: you use exactly the same rules from Lessons 2–3, just pretending every variable other than the one you're targeting is an ordinary number.

**Step 3: A worked illustration.**

For $f(x,y) = x^2 y + 3y^3$, find both partial derivatives. Differentiating with respect to $x$ (treating $y$ as a fixed constant multiplier on $x^2$, and noticing the $3y^3$ term has no $x$ in it at all, so it vanishes like any constant would):

$$\frac{\partial f}{\partial x} = 2xy$$

Differentiating with respect to $y$ instead (now $x^2$ is the fixed constant multiplier, and this time the $3y^3$ term is the one that actually changes):

$$\frac{\partial f}{\partial y} = x^2 + 9y^2$$

Nothing conceptually new happened in either calculation beyond "freeze everything except the one variable you're differentiating with respect to."

**Step 4: This is exactly what the Greeks are.**

An option value $V(S, \sigma, t, r, K)$ is a function of five variables. Every Greek you've heard quoted on a desk is just one partial derivative of $V$:

$$\Delta = \frac{\partial V}{\partial S}, \qquad \text{Vega} = \frac{\partial V}{\partial \sigma}, \qquad \Theta = -\frac{\partial V}{\partial t}, \qquad \rho = \frac{\partial V}{\partial r}$$

Each Greek isolates one channel of risk by asking, "if only *this* input moved, holding all the others fixed, how much would the price move?" — precisely the partial-derivative definition from Step 2, no more and no less. Understanding this cold demystifies why traders quote five separate "Greek" numbers for the exact same option: they're simply the five partial derivatives of one multivariable function, each computed the way you just practiced in Step 3.

**Step 5: Differentiating twice, with two variables — the mixed partial.**

Just as in one variable, you can take a second derivative. $\frac{\partial^2 V}{\partial S^2}$ (differentiate with respect to $S$, then with respect to $S$ again) is gamma, exactly as in Lesson 2. But with more than one variable available, a genuinely new possibility opens up: you could differentiate with respect to *one* variable, then differentiate the result with respect to a *different* variable. That's called a **mixed partial**. For an option, $\frac{\partial^2 V}{\partial \sigma\,\partial S}$ — first differentiate $V$ with respect to $S$ (getting delta as a function of $S$ and $\sigma$), then differentiate that result with respect to $\sigma$ — measures how delta itself changes as volatility changes. This particular mixed partial has a name on real desks: **vanna**.

**Step 6: A convenient fact about mixed partials — order doesn't matter.**

Here's a fact worth knowing precisely because it saves work and because it's genuinely surprising the first time you see it: under mild smoothness conditions that hold for essentially every pricing function you'll encounter, mixed partials are **symmetric** — it doesn't matter which order you differentiate in:

$$\frac{\partial^2 V}{\partial S \partial \sigma} = \frac{\partial^2 V}{\partial \sigma \partial S}$$

In plain terms: "how does vega change when spot moves" and "how does delta change when vol moves" are guaranteed to be the exact same number, computed either way. You'll verify this directly for a specific function in Example 3.

**Step 7: Packaging every partial into one object — the gradient.**

If a function depends on several variables, you'll often want *all* of its partial derivatives at once, not just one at a time. Collect them into a vector, in order, and you get the **gradient**:

$$\nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}, \frac{\partial f}{\partial z}, \dots\right)$$

The gradient is the natural multivariable generalization of "the derivative" — it packages every partial sensitivity into a single object, and (as you'll use directly in Lesson 6) it points in the direction of steepest increase of $f$. For a trading book, the gradient of your P&L function with respect to all your risk factors *is* your full risk report: every entry is one factor's sensitivity, holding the others fixed exactly as in Step 1.

**Step 8: What happens when several inputs move at the same time?**

Everything so far assumed you move one variable while freezing the rest. But in practice several inputs move simultaneously — spot ticks, vol shifts, and a day passes, all at once. Here's the key insight that makes combining them easy: for *small* simultaneous moves, the effects add up independently, one term per variable, rather than interacting with each other in some complicated way. This additive combination is called the **total differential**:

$$dV = \frac{\partial V}{\partial S}dS + \frac{\partial V}{\partial \sigma}d\sigma + \frac{\partial V}{\partial t}dt + \frac{\partial V}{\partial r}dr$$

This is the direct multivariable generalization of the first-order Taylor approximation from Lesson 4 — instead of one term $f'(a)(x-a)$, you sum one such term *per variable*.

**Step 9: The total differential in practice — Greeks-based P&L attribution.**

In practice, this is exactly the formula behind a standard **Greeks-based P&L attribution**: compute each Greek once, multiply it by the actual observed move in that factor, and sum the pieces to explain (or predict) your total P&L:

$$\Delta V \approx \Delta \cdot \Delta S + \text{Vega}\cdot\Delta\sigma + \Theta\cdot\Delta t + \rho\cdot\Delta r$$

This decomposition is exactly how a risk-management report breaks down "why did we make or lose money today" into "X% from delta, Y% from vega, Z% from theta" — each term is one factor's partial derivative multiplied by that factor's actual move, added together via the total differential.

**Step 10: A common early confusion, addressed directly.**

A natural worry at this point: do partial derivatives somehow interact *multiplicatively* in the total differential, the way the two factors did in the chain rule (Lesson 3)? No — each partial contributes its own separate, additive term, precisely because the total differential is a *linear* (first-order) approximation, summing independent, small effects. Genuine interactions between two variables moving *together* — like the vanna effect from Step 5 — only show up once you go to second order, which is exactly the generalization of the delta-gamma logic from Lesson 4, now extended across multiple variables at once. That fuller, second-order multivariable Taylor expansion is what a truly complete P&L attribution uses; the first-order total differential above is the workhorse approximation for small, simultaneous moves, and the one you'll use in the examples and problems below.

## Examples

**Example 1 — Basic partial derivatives.**
For $f(x,y) = 3x^2y - 5y^3 + 2x$, find $\frac{\partial f}{\partial x}$ and $\frac{\partial f}{\partial y}$.

Treating $y$ as constant while differentiating with respect to $x$:
$$\frac{\partial f}{\partial x} = 6xy + 2$$
Treating $x$ as constant while differentiating with respect to $y$:
$$\frac{\partial f}{\partial y} = 3x^2 - 15y^2$$

*Why this matters on a desk*: this mechanical "freeze the other variables" process is literally how a pricing library computes each Greek internally (via finite differences or automatic differentiation) — you bump one input, hold the rest fixed, and measure the response.

**Example 2 — Greeks-based P&L attribution (finance scenario).**
An option currently priced at $V_0 = 4.20$ has $\Delta = 0.45$, Vega $= 0.12$ (dollars per 1 percentage point of vol), and $\Theta = -0.03$ (dollars per day, already signed for time decay). Overnight, the stock moves $+1.50$, implied vol drops by $2$ points, and one day passes. Estimate the new option price using the total differential.

$$dV \approx \Delta\cdot dS + \text{Vega}\cdot d\sigma + \Theta \cdot dt = (0.45)(1.50) + (0.12)(-2) + (-0.03)(1)$$
$$= 0.675 - 0.24 - 0.03 = 0.405$$

New estimated price: $V \approx 4.20 + 0.405 = 4.605$.

![Horizontal bar chart of delta, vega, and theta contributions to the price change, summing to the total](/diagrams/stage-1/calculus-for-trading/05-pnl-attribution-bars.svg)

*Why this matters on a desk*: this is precisely how a trading desk's daily P&L explain report is built — each risk factor's move is multiplied by its own Greek and summed, letting a trader see at a glance that the delta effect was mostly offset by the vega and theta effects.

**Example 3 — Mixed partial (vanna).**
For a (simplified, illustrative) option value function $V(S,\sigma) = 0.5 S \sigma + 0.02 S^2 \sigma^2$, find $\frac{\partial^2 V}{\partial S \partial \sigma}$ (vanna).

First take $\frac{\partial V}{\partial S} = 0.5\sigma + 0.04 S \sigma^2$ (this is delta, as a function of both $S$ and $\sigma$). Now differentiate that with respect to $\sigma$:

$$\frac{\partial^2 V}{\partial \sigma \partial S} = 0.5 + 0.08 S \sigma$$

Check the other order: $\frac{\partial V}{\partial \sigma} = 0.5S + 0.04 S^2\sigma$ (vega), then differentiate with respect to $S$: $\frac{\partial^2 V}{\partial S\partial \sigma} = 0.5 + 0.08S\sigma$ — matches, confirming the symmetry of mixed partials.

*Why this matters on a desk*: vanna tells an options desk how much their delta hedge will need adjusting if volatility jumps (a common event around earnings or macro releases) — a book with large vanna can find itself suddenly mis-hedged purely from a vol move, even if spot hasn't budged at all.

## Problems

**Problem 1.** For $f(x,y) = 4x^3y^2 - 2xy + 7$, find $\frac{\partial f}{\partial x}$ and $\frac{\partial f}{\partial y}$.

**Problem 2.** For $f(x,y) = e^{xy}$, find $\frac{\partial f}{\partial x}$ and $\frac{\partial f}{\partial y}$ (use the chain rule from Lesson 3 for each).

**Problem 3.** For $f(x,y) = x^2 y^3$, find the mixed partial $\frac{\partial^2 f}{\partial x \partial y}$ two ways (differentiate with respect to $x$ first, then $y$; and vice versa) to confirm they match.

**Problem 4 (finance).** A bond portfolio's value depends on two yield curve factors, a level shift $L$ and a slope shift $S$ (both in decimal, e.g. 0.01 = 100bp): $V(L, S) = 1{,}000{,}000 - 4{,}500{,}000\,L - 900{,}000\,S$. Find $\frac{\partial V}{\partial L}$ and $\frac{\partial V}{\partial S}$, and use the total differential to estimate the change in portfolio value if $L$ rises by $0.002$ (20bp) and $S$ falls by $0.001$ (10bp).

**Problem 5 (finance).** An option has $\Delta = 0.60$, Gamma $= 0.05$, Vega $= 8$, and Theta $= -0.10$ (per day). Over one trading day, the stock moves $+2$, implied vol rises by $1.5$ points, and (of course) exactly one day passes. Using the total differential (first-order only — delta, vega, theta; ignore gamma for this problem), estimate the total P&L change on this option.

**Problem 6.** Now redo Problem 5, but include the gamma (second-order, spot-only) correction: add a term $\frac12\Gamma(dS)^2$ to your estimate from Problem 5. By how much does including gamma change your estimate, and why does gamma's contribution not depend on the *direction* of the spot move (only its magnitude)?

## Solutions

**Solution 1.**
$$\frac{\partial f}{\partial x} = 12x^2y^2 - 2y, \qquad \frac{\partial f}{\partial y} = 8x^3y - 2x$$

**Solution 2.** Treating $y$ as a constant, $f = e^{xy}$ has inner function $xy$ (linear in $x$ with slope $y$), so by the chain rule:
$$\frac{\partial f}{\partial x} = e^{xy}\cdot y = y\,e^{xy}$$
Symmetrically, treating $x$ as constant (inner function $xy$, linear in $y$ with slope $x$):
$$\frac{\partial f}{\partial y} = e^{xy}\cdot x = x\,e^{xy}$$

**Solution 3.** Differentiate with respect to $x$ first: $\frac{\partial f}{\partial x} = 2xy^3$. Then with respect to $y$: $\frac{\partial}{\partial y}(2xy^3) = 6xy^2$.

Now the other order: $\frac{\partial f}{\partial y} = 3x^2y^2$. Then with respect to $x$: $\frac{\partial}{\partial x}(3x^2y^2) = 6xy^2$.

Both orders give $6xy^2$ — confirming the symmetry of mixed partials, exactly as claimed in the theory section.

**Solution 4.** Both terms are linear in $L$ and $S$ respectively, so the partials are just the constant coefficients:
$$\frac{\partial V}{\partial L} = -4{,}500{,}000, \qquad \frac{\partial V}{\partial S} = -900{,}000$$
Total differential estimate with $dL = 0.002$ and $dS = -0.001$:
$$dV \approx (-4{,}500{,}000)(0.002) + (-900{,}000)(-0.001) = -9{,}000 + 900 = -8{,}100$$
The portfolio is estimated to lose about \$8,100 from this combined curve move — dominated by the level-shift exposure, which is about 5x larger in magnitude than the slope exposure here.

**Solution 5.** Apply the total differential with the three given factor moves:
$$dV \approx \Delta\cdot dS + \text{Vega}\cdot d\sigma + \Theta\cdot dt = (0.60)(2) + (8)(1.5) + (-0.10)(1)$$
$$= 1.2 + 12 - 0.1 = 13.1$$
The estimated P&L change is $+13.10$, driven overwhelmingly by the vega effect (a 1.5-point vol rise on a vega of 8 contributes 12 of the total \$13.10) — a reminder that theta and delta don't always dominate; a large vega position can be the main P&L driver on any given day.

**Solution 6.** Add the gamma correction term to the Problem 5 estimate:
$$\tfrac12\Gamma(dS)^2 = \tfrac12(0.05)(2)^2 = \tfrac12(0.05)(4) = 0.10$$
New total estimate: $13.1 + 0.10 = 13.20$ — gamma adds an extra 0.10, a relatively small correction here because the spot move (\$2) is small and gamma (0.05) is modest.

Gamma's contribution doesn't depend on the *direction* of the spot move because the correction term involves $(dS)^2$, and squaring a number always produces a non-negative result regardless of whether $dS$ was positive or negative — this is the same structural fact used in Lesson 4's delta-gamma discussion: a positive-gamma position benefits from movement in *either* direction, which is exactly why gamma is often described as a measure of "convexity value" rather than a directional bet.
