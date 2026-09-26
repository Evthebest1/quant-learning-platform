---
title: "The Chain Rule and Composite Sensitivities"
order: 3
est_minutes: 25
---

## Theory

Here's a question that comes up constantly on a real desk: you know how an option's price responds to implied volatility, and you know how implied volatility itself tends to move when the underlying sells off (the well-known "vol skew" effect). How much does the option's price *actually* move, once you account for both effects together? You can't just multiply two unrelated numbers and hope for the best — you need the **chain rule**, the tool for differentiating a function whose input is itself another function. We'll build it from a simple example before writing any general formula.

**Step 1: What is a "function of a function"?**

Suppose $u = x^2$, and separately, $y = u + 5$. If you wanted $y$ in terms of $x$ directly, you'd substitute: $y = x^2 + 5$. Nothing exotic is happening — $y$ depends on $x$ *through* $u$. This layered relationship, where an "outer" function ($y = u+5$) is applied to the output of an "inner" function ($u = x^2$), is called a **composite function**, written $y = f(g(x))$ where $g$ is the inner function and $f$ is the outer one:

![Flow diagram: x feeds into g(x)=x squared, whose output u feeds into f(u)=u+5, producing y](/diagrams/stage-1/calculus-for-trading/03-composite-function-chain.svg)

**Step 2: Why can't you just differentiate the outer part and stop there?**

If you only looked at the outer relationship $y = u+5$, you'd say $\frac{dy}{du}=1$ and conclude $y$ doesn't change as $x$ changes — obviously wrong, since $y=x^2+5$ clearly does depend on $x$. The missing piece is that $u$ itself moves as $x$ moves ($\frac{du}{dx}=2x$), and that movement has to be accounted for too. This is the entire motivation for the chain rule: you need to track *both* how the outer function reacts to the inner one, *and* how the inner one reacts to $x$, then combine them.

**Step 3: The chain rule, stated formally.**

If $y=f(u)$ and $u=g(x)$, so that $y$ is a composite function of $x$ via $y=f(g(x))$, the chain rule says:

$$\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}$$

or, in prime notation, if $y = f(g(x))$ then

$$\frac{dy}{dx} = f'(g(x)) \cdot g'(x)$$

Read it as: "the rate of change of the outer function with respect to the inner one, times the rate of change of the inner function with respect to $x$." The notation $\frac{dy}{du}\cdot\frac{du}{dx}$ looks like the $du$'s are literally canceling, as if these were ordinary fractions — they're not *technically* fractions, but that mnemonic is a genuinely useful and mostly-safe way to remember the rule, and it even helps you set up multi-step chains, coming up in Step 5.

**Step 4: Why this isn't optional — nearly everything in finance is a composite.**

Nearly every function you'll actually differentiate in finance is layered like this. A bond price is a function of yield, which is a function of the discount curve, which is a function of central bank policy expectations. An option price is a function of two intermediate quantities called $d_1$ and $d_2$ (in Black-Scholes), which are themselves functions of spot, strike, volatility, time, and rate. If you tried to expand every one of these composites into one giant explicit formula before differentiating, you'd drown in algebra. The chain rule lets you differentiate layer by layer instead, which is both more tractable and far less error-prone.

**Step 5: Chaining more than two layers.**

The chain rule extends to any number of nested layers, not just two. If $y = f(g(h(x)))$ — three layers deep — then

$$\frac{dy}{dx} = f'(g(h(x))) \cdot g'(h(x)) \cdot h'(x)$$

Each layer contributes exactly one multiplicative factor, evaluated at the appropriate "input from the layer below." The pattern is mechanical once you see it: peel off the outermost layer, multiply by the derivative of the next layer in, and keep going until you run out of layers.

**Step 6: Two combinations worth memorizing directly — exponentials and logs.**

Because continuous compounding, discount factors, and log-returns are exponential or logarithmic functions of *other* quantities almost by definition, two chain-rule combinations show up constantly enough that it's worth knowing them by heart rather than re-deriving them each time:

$$\frac{d}{dx} e^{g(x)} = e^{g(x)} \cdot g'(x), \qquad \frac{d}{dx}\ln(g(x)) = \frac{g'(x)}{g(x)}$$

For example, a discount factor $D(t) = e^{-rt}$ is an exponential function of $t$ (with $r$ held fixed) — differentiating it with respect to $t$ is a direct application of the first formula above, with $g(t) = -rt$ playing the role of the inner function.

**Step 7: Composite sensitivities — where the chain rule earns its keep in risk management.**

Suppose the value of your portfolio $V$ depends on an economic factor $F$ — say, a broad equity index level — but $F$ itself depends on time $t$, evolving along some path. If you want to know $\frac{dV}{dt}$, how your portfolio value moves as time passes, mediated entirely through $F$, you can't just guess at a combined number. You chain the two sensitivities together:

$$\frac{dV}{dt} = \frac{dV}{dF}\cdot\frac{dF}{dt}$$

Here, $\frac{dV}{dF}$ is your **exposure** — how sensitive your book is to a move in the factor — and $\frac{dF}{dt}$ is how fast that factor itself is moving. Multiply them together and you get your actual realized rate of P&L change. This is exactly how risk desks think about "factor exposure" in practice: rather than separately modeling every possible driver of your P&L from scratch, you chain together your sensitivity to an intermediate factor with that factor's own dynamics.

**Step 8: A concrete, fully worked instance — skew-adjusted delta.**

Let's walk through a real complication this solves. Suppose an option's price $V$ is a function of implied volatility $\sigma$, and $\sigma$ itself is a function of the underlying spot price $S$ — this is the empirical "skew" relationship, where vol tends to rise as spot falls for equities. If you only looked at the option's direct sensitivity to spot (its raw delta, holding vol fixed) you'd be missing an entire channel: spot moving *also* moves vol, which *also* moves the option price. The chain rule tells you exactly how to add that missing piece back in:

$$\frac{dV}{dS}\bigg|_{\text{skew-adjusted}} = \underbrace{\frac{\partial V}{\partial S}}_{\text{delta, vol fixed}} + \underbrace{\frac{\partial V}{\partial \sigma}}_{\text{vega}} \cdot \underbrace{\frac{d\sigma}{dS}}_{\text{skew slope}}$$

(We're using partial-derivative notation $\partial$ here as a preview of Lesson 5 — for now, just read $\partial$ exactly the way you'd read $d$: a rate of change holding other things fixed.)

![Flow diagram: spot S affects V directly (raw delta), and indirectly through volatility via the skew slope and vega](/diagrams/stage-1/calculus-for-trading/03-skew-adjusted-delta-flow.svg)

The direct path is the effect of spot on price with vol held fixed; the indirect path — vega times the skew slope — is spot moving vol, which then moves price. This is a genuinely important real-world correction: a naive "sticky-strike" delta that ignores the indirect path systematically mis-hedges an options book, which is exactly why traders distinguish "skew-adjusted delta" from plain Black-Scholes delta.

**Why this matters going forward.** The chain rule is also the computational backbone of *implied* quantities: backing out an implied volatility from a market price, or tracing how a small change in one assumed parameter cascades through a multi-step pricing model, is — whether you notice it or not — an application of the chain rule at every link in the chain. Get comfortable differentiating composites now, because Lesson 4 (Taylor series) and Lesson 5 (multivariable sensitivity) both lean on it heavily.

## Examples

**Example 1 — Straightforward composite.**
Differentiate $y = (3x^2 + 1)^5$.

Let $u = 3x^2+1$ (inner) and $y = u^5$ (outer). Then $\frac{dy}{du} = 5u^4$ and $\frac{du}{dx} = 6x$.

$$\frac{dy}{dx} = 5u^4 \cdot 6x = 5(3x^2+1)^4 \cdot 6x = 30x(3x^2+1)^4$$

*Why this matters on a desk*: this "outer function to a power, inner function inside" pattern is exactly the shape of many risk-weighted or penalty-style formulas (e.g. tracking-error terms with a squared deviation raised further, or convexity adjustments) — recognizing the outer/inner split instantly is a huge time-saver.

**Example 2 — Discount factor sensitivity (finance scenario).**
A discount factor is given by $D(t) = e^{-0.04t}$ (continuous compounding at a flat 4% rate). Find $D'(t)$ and interpret its value at $t = 5$ years.

Here the outer function is $e^{u}$ and the inner function is $u = -0.04t$, so $u' = -0.04$.

$$D'(t) = e^{-0.04t}\cdot(-0.04) = -0.04\,e^{-0.04t}$$

At $t=5$: $D'(5) = -0.04\,e^{-0.2} \approx -0.04(0.8187) \approx -0.0327$.

*Why this matters on a desk*: this tells you that around the 5-year point, the discount factor is falling at roughly 3.27% per year (of the notional), which feeds directly into duration and DV01-style sensitivity calculations for fixed income — you're differentiating an exponential of a linear function, the single most common chain-rule shape in rates.

**Example 3 — Two-layer chain with log.**
Differentiate $y = \ln\!\big((x^2+4)^3\big)$.

You could expand using log rules first ($\ln(u^3) = 3\ln u$), which is often the smarter move:
$$y = 3\ln(x^2+4)$$
$$\frac{dy}{dx} = 3\cdot\frac{2x}{x^2+4} = \frac{6x}{x^2+4}$$

*Why this matters on a desk*: simplifying with log/exponent rules *before* differentiating (rather than brute-forcing the chain rule on the unsimplified expression) is a habit that saves real time and reduces algebra mistakes — always scan for a simplification first.

## Problems

**Problem 1.** Differentiate $y = (5x - 2)^4$.

**Problem 2.** Differentiate $y = e^{-0.5x^2}$.

**Problem 3.** Differentiate $y = \ln(4x^3 + 2x)$.

**Problem 4.** Differentiate $y = \sqrt{9 - x^2}$ (hint: rewrite as a power, $(9-x^2)^{1/2}$).

**Problem 5 (finance).** A trader models a stock's price as $S(t) = 100\,e^{0.06t - 0.02t^2}$ for $t$ in years (a toy drift model, not a full stochastic process). Find $S'(t)$ using the chain rule, and evaluate the instantaneous growth rate $\frac{S'(t)}{S(t)}$ at $t = 2$.

**Problem 6 (finance, skew-adjusted delta).** Suppose an option's value is $V(S,\sigma) $ with $\frac{\partial V}{\partial S} = 0.55$ (raw delta at fixed vol) and $\frac{\partial V}{\partial \sigma} = 12$ (vega, in dollars per 1.00 = 100% change in vol, so per unit of $\sigma$). The market's empirical skew relationship is $\sigma(S) = 0.30 - 0.004(S - 100)$ for $S$ near 100. Find the skew-adjusted delta $\frac{dV}{dS} = \frac{\partial V}{\partial S} + \frac{\partial V}{\partial \sigma}\cdot\frac{d\sigma}{dS}$ at $S=100$, and compare it to the raw delta.

## Solutions

**Solution 1.** Inner $u = 5x-2$, outer $u^4$. $\frac{dy}{dx} = 4u^3 \cdot 5 = 20(5x-2)^3$.

**Solution 2.** Inner $u = -0.5x^2$, so $u' = -x$. Outer $e^u$.
$$\frac{dy}{dx} = e^{-0.5x^2}\cdot(-x) = -x\,e^{-0.5x^2}$$

**Solution 3.** Inner $u = 4x^3+2x$, $u' = 12x^2+2$. Outer $\ln u$.
$$\frac{dy}{dx} = \frac{12x^2+2}{4x^3+2x}$$

**Solution 4.** Write $y = (9-x^2)^{1/2}$. Inner $u = 9-x^2$, $u'=-2x$. Outer $u^{1/2}$, derivative $\frac12 u^{-1/2}$.
$$\frac{dy}{dx} = \frac12(9-x^2)^{-1/2}\cdot(-2x) = \frac{-x}{\sqrt{9-x^2}}$$

**Solution 5.** Write $S(t) = 100\,e^{u(t)}$ with $u(t) = 0.06t - 0.02t^2$, so $u'(t) = 0.06 - 0.04t$.
$$S'(t) = 100\,e^{u(t)}\cdot u'(t) = S(t)\cdot(0.06-0.04t)$$
This already reveals that $\frac{S'(t)}{S(t)} = 0.06 - 0.04t$ directly (the exponential's own derivative structure makes the growth rate fall right out — no need to separately compute $S(t)$ and divide). At $t=2$: $\frac{S'(2)}{S(2)} = 0.06 - 0.04(2) = 0.06-0.08 = -0.02$, i.e. the stock's instantaneous growth rate at $t=2$ is $-2\%$ per year under this toy model — the quadratic drag term has overtaken the linear drift by that point.

**Solution 6.** First find $\frac{d\sigma}{dS}$ from $\sigma(S) = 0.30 - 0.004(S-100)$: this is linear in $S$, so $\frac{d\sigma}{dS} = -0.004$ for all $S$ (constant slope).

Now apply the chain-rule correction:
$$\frac{dV}{dS} = \frac{\partial V}{\partial S} + \frac{\partial V}{\partial \sigma}\cdot\frac{d\sigma}{dS} = 0.55 + (12)(-0.004) = 0.55 - 0.048 = 0.502$$

The skew-adjusted delta (0.502) is noticeably lower than the raw delta (0.55). Intuitively: as the stock rises, the skew relationship says implied vol *falls* (negative skew slope), and since the option has positive vega, falling vol drags the option's value down somewhat — partially offsetting the pure spot-driven gain captured by raw delta. A trader hedging with the naive 0.55 delta would be systematically over-hedged relative to how the option actually trades in a market with this skew dynamic.
