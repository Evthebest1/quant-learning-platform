---
title: "Partial Derivatives and Multivariable Sensitivity"
order: 5
est_minutes: 30
---

## Theory

Real pricing models don't depend on one variable — they depend on several at once. An option's value depends on spot, strike, time to expiry, volatility, and the interest rate, all simultaneously. A portfolio's value depends on the price of every position it holds. To talk about sensitivity in this richer setting, you need **partial derivatives**, and to talk about a *total* change from moving several variables at once, you need the **multivariable chain rule** and the **total differential**. This lesson is where the single-variable machinery from Lessons 2–4 gets generalized to the real, multi-factor world every desk actually operates in.

**Partial derivatives — holding everything else fixed.** If $f(x, y)$ is a function of two (or more) variables, the **partial derivative with respect to $x$**, written $\frac{\partial f}{\partial x}$, measures the rate of change of $f$ with respect to $x$ *while treating every other variable as a constant*. Mechanically, this means you differentiate exactly as you did in Lessons 2–3, just pretending the other variables are ordinary numbers:

$$\frac{\partial f}{\partial x} = \lim_{h\to 0} \frac{f(x+h, y) - f(x,y)}{h}$$

For example, if $f(x,y) = x^2 y + 3y^3$, then:

$$\frac{\partial f}{\partial x} = 2xy \quad \text{(treat $y$ as a constant multiplier)}$$
$$\frac{\partial f}{\partial y} = x^2 + 9y^2 \quad \text{(treat $x$ as a constant, differentiate the $y$-terms)}$$

Nothing conceptually new happens here beyond "freeze everything except the one variable you're differentiating with respect to." The notation $\partial$ (a stylized "d") is simply a signal that you're in a multivariable context and holding other inputs fixed.

**This is exactly what the Greeks are.** An option value $V(S, \sigma, t, r, K)$ is a function of five variables. Every Greek is one partial derivative:

$$\Delta = \frac{\partial V}{\partial S}, \qquad \text{Vega} = \frac{\partial V}{\partial \sigma}, \qquad \Theta = -\frac{\partial V}{\partial t}, \qquad \rho = \frac{\partial V}{\partial r}$$

Each Greek isolates one channel of risk by asking, "if only *this* input moved, holding all the others fixed, how much would the price move?" This is precisely the partial derivative definition — no more, no less. Understanding this cold demystifies why traders can quote five separate "Greek" numbers for the exact same option: they're just the five partial derivatives of one multivariable function.

**Second-order and mixed partials.** Just as in one variable, you can take a second derivative. $\frac{\partial^2 V}{\partial S^2}$ is gamma. But with multiple variables, a new type of second derivative appears: the **mixed partial**, $\frac{\partial^2 V}{\partial S\,\partial \sigma}$, which measures how delta itself changes as volatility changes (equivalently, how vega changes as spot changes). This particular mixed partial has a name on real desks: **vanna**. Under mild smoothness conditions (true for essentially every pricing function you'll encounter), mixed partials are symmetric — it doesn't matter which order you differentiate in: $\frac{\partial^2 V}{\partial S \partial \sigma} = \frac{\partial^2 V}{\partial \sigma \partial S}$. This is a genuinely convenient fact, not just a technicality: it means "how does vega change when spot moves" and "how does delta change when vol moves" are guaranteed to be the exact same number.

**The gradient.** Collect all the first partial derivatives of $f(x,y,z,\dots)$ into a vector, and you get the **gradient**:

$$\nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}, \frac{\partial f}{\partial z}, \dots\right)$$

The gradient is the natural multivariable generalization of "the derivative" — it packages every partial sensitivity into one object, and (as you'll use directly in Lesson 6) it points in the direction of steepest increase of $f$. For a trading book, the gradient of your P&L function with respect to all your risk factors *is* your full risk report: every entry is one factor's sensitivity, holding the others fixed.

**The total differential — combining sensitivities when everything moves at once.** In practice, several inputs move simultaneously: spot ticks, vol shifts, and a day passes, all at once. The **total differential** tells you how to combine the individual partial sensitivities into one estimate of the total change:

$$dV = \frac{\partial V}{\partial S}dS + \frac{\partial V}{\partial \sigma}d\sigma + \frac{\partial V}{\partial t}dt + \frac{\partial V}{\partial r}dr$$

This is the direct multivariable generalization of the first-order Taylor approximation from Lesson 4 — instead of one term $f'(a)(x-a)$, you sum one such term *per variable*. In practice, this is exactly the formula behind a standard **Greeks-based P&L attribution**: you compute each Greek once, multiply by the actual observed move in that factor, and sum the pieces to explain (or predict) your total P&L:

$$\Delta V \approx \Delta \cdot \Delta S + \text{Vega}\cdot\Delta\sigma + \Theta\cdot\Delta t + \rho\cdot\Delta r$$

This decomposition is exactly how risk management reports break down "why did we make or lose money today" into "X% from delta, Y% from vega, Z% from theta" — each term is one factor's partial derivative multiplied by that factor's actual move, added together via the total differential.

**Why order matters less than you'd think, but structure matters a lot.** A common early confusion is worrying about "which variable to differentiate first" in a mixed partial, or whether partial derivatives somehow interact multiplicatively rather than additively in the total differential. They don't multiply in the total differential — each partial contributes its own additive term, precisely because the total differential is a linear (first-order) approximation, summing independent, small, first-order effects. Nonlinear interactions between two variables moving together (like the vanna effect above) only show up once you go to second order — which is exactly the generalization of the delta-gamma logic from Lesson 4, now extended across multiple variables at once. That fuller multivariable Taylor expansion is what a genuinely complete P&L attribution uses; the first-order total differential above is the workhorse approximation for small, simultaneous moves.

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

*Why this matters on a desk*: this is precisely how a trading desk's daily P&L explain report is built — each risk factor's move is multiplied by its own Greek and summed, letting a trader see at a glance that the delta effect (+0.675) was mostly offset by the vega effect (-0.24) and a small theta drag (-0.03).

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
