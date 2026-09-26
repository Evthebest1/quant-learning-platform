---
title: "Taylor Series and Local Approximation"
order: 4
est_minutes: 30
---

## Theory

Here's a problem every options trader faces constantly: recomputing a full option price from scratch — via Black-Scholes, or worse, a Monte Carlo simulation — every time the underlying ticks is too slow for real-time risk management. What you actually want is a fast, good-enough *approximation* of how the price changes for small moves, without re-running the expensive calculation. That's precisely what a **Taylor series** gives you. This lesson is where derivatives (Lesson 2) stop being abstract sensitivity numbers and become a genuinely practical approximation engine — and it's the most direct link between calculus and the "Greeks" language traders use every day.

**Step 1: The core intuition, with plain numbers before any formula.**

Suppose an option is currently worth \$10.00 when the stock is at 100, and you know its delta — its price sensitivity — is 0.50 (meaning the price moves about 0.50 for every 1 move in the stock). If the stock ticks up to 101, you don't need to re-run the pricing model at all: you can estimate the new price as $10.00 + 0.50(1) = 10.50$. You're using one known value (the price at your starting point) plus one known rate of change (the slope there) to estimate a *nearby* value, without ever touching the original function again. That's the entire idea behind everything in this lesson — the rest is just making it more precise and extending it further.

**Step 2: Turning that intuition into a formula — the linear (tangent-line) approximation.**

Generalizing the example above: if you know a function's value $f(a)$ and its derivative $f'(a)$ at some point $a$, you can estimate the function's value at a nearby point $x$ as:

$$f(x) \approx f(a) + f'(a)(x-a)$$

This is exactly the equation of the **tangent line** at $a$ — you're approximating the curve by the straight line that touches it at $a$ and has the same slope there, rather than the true, possibly-curved function. In trading terms, if $V(S)$ is an option's value as a function of spot, and $S_0$ is the current spot:

$$V(S) \approx V(S_0) + \Delta \cdot (S - S_0)$$

where $\Delta = V'(S_0)$ is delta. This is exactly "delta hedging" in mathematical form: you're using a first-order (linear) approximation of the true, curved option-price function. It's a good approximation for small moves — but it has a systematic blind spot for larger moves, which is what Step 3 addresses.

**Step 3: Why the linear approximation isn't good enough on its own.**

A straight line has one property that will always eventually betray it: it can't bend. The true option-price function *does* bend — it has curvature — so for a large enough move in the stock, the straight-line estimate from Step 2 will drift away from the real price, even if it was accurate for small moves. You need a way to capture that bending. That's exactly what the next derivative order gives you.

**Step 4: Adding curvature — the second-order (delta-gamma) approximation.**

Recall from Lesson 2 that the second derivative measures curvature: how the slope itself is changing. Adding a correction term built from the second derivative gives:

$$f(x) \approx f(a) + f'(a)(x-a) + \frac{f''(a)}{2}(x-a)^2$$

In option terms, with $\Gamma = V''(S_0)$ (gamma), this becomes the famous **delta-gamma approximation**:

$$V(S) \approx V(S_0) + \Delta(S-S_0) + \frac12\Gamma(S-S_0)^2$$

This single formula is one of the most-used approximations in all of derivatives trading. It's why gamma matters in the first place: it's the *correction term* that captures how much a delta-only hedge underestimates (or overestimates) the true P&L for a move of a given size. A position with large positive gamma earns more than the linear approximation alone would suggest, on a big move in either direction — this is literally what people mean when they say "long gamma benefits from volatility."

**Step 5: The general pattern — the full Taylor series.**

Steps 2 and 4 are the first two terms of a longer pattern. If you know a function's value and *all* of its derivatives at a point $a$, you can write out the full **Taylor series** of $f$ centered at $a$:

$$f(x) = f(a) + f'(a)(x-a) + \frac{f''(a)}{2!}(x-a)^2 + \frac{f'''(a)}{3!}(x-a)^3 + \cdots$$

Each additional term adds a correction based on a progressively higher-order derivative, divided by a growing factorial ($2! = 2$, $3! = 6$, and so on). In practice, you almost never use infinitely many terms — you truncate after one, two, or occasionally three terms, because for $x$ close to $a$, the higher-order terms shrink extremely fast: they're multiplied by $(x-a)^n$, which becomes tiny when $x-a$ is small and $n$ is large, and divided by a rapidly-growing factorial on top of that.

**Step 6: How much error are you accepting by truncating — and does it matter?**

Every time you cut the series short, you leave out a **remainder term** representing everything the truncated approximation misses. For small $(x-a)$, that remainder stays small — formally, the size of the error is governed by the next term you dropped and how large the corresponding derivative gets over the stretch between $a$ and $x$. The practical takeaway: the smaller the move, the better a low-order Taylor approximation performs, and the larger the move, the more you need higher-order terms — or the exact, non-approximated function — to stay accurate. This is exactly the tradeoff behind why delta-gamma hedges get "reset" frequently on a desk: a hedge that's good for a 1% move in the underlying can become materially wrong for a 10% move, because the third derivative (and beyond) starts to matter at that scale.

**Step 7: Taylor series as a modeling shortcut, not just a math trick.**

Sometimes you don't have a clean closed-form pricing formula at all — you have a model that's expensive to evaluate directly, like a Monte Carlo simulation. Taylor expansion around a base case lets you build a fast *local* model instead: compute the Greeks once, expensively, via simulation or a pricing library, and then use the local Taylor expansion for rapid what-if scenario analysis across many nearby scenarios, without re-running the expensive model every single time. This is standard practice in real-time risk systems — full repricing happens periodically, and Taylor-based approximation fills the gaps in between.

**Why this lesson sits where it does.** Lesson 2 gave you the first derivative as "instantaneous rate of change." Lesson 3 gave you tools to differentiate composites. This lesson shows you *what the derivative — and its higher-order siblings — are actually for*: building a local model of a function's behavior that's cheap to evaluate and good enough for small moves. Lesson 5 extends this same idea to functions of several variables at once (the full multivariable Taylor expansion behind a complete Greeks-based P&L attribution), and Lesson 6 uses the second-derivative term specifically to reason about convexity and optimization.

## Examples

**Example 1 — Linear approximation of a square root.**
Approximate $\sqrt{101}$ using a first-order Taylor expansion of $f(x) = \sqrt{x}$ around $a = 100$.

$f(a) = \sqrt{100} = 10$. $f'(x) = \frac{1}{2\sqrt{x}}$, so $f'(100) = \frac{1}{20} = 0.05$.

$$f(101) \approx f(100) + f'(100)(101-100) = 10 + 0.05(1) = 10.05$$

(The true value is $\sqrt{101} \approx 10.0499$ — the approximation is accurate to three decimal places.)

![The curve f(x)=square root of x barely distinguishable from its tangent line at x=100, both very close to the true value at x=101](/diagrams/stage-1/calculus-for-trading/04-tangent-line-approximation.svg)

*Why this matters on a desk*: this is the exact mechanical pattern of every "delta-only" approximation — evaluate the function and its derivative once at a base point, then use a simple linear formula for nearby points instead of recomputing the (potentially expensive) original function.

**Example 2 — Delta-gamma P&L estimate (finance scenario).**
A portfolio of options has current value $V_0 = 250{,}000$, delta $\Delta = 8{,}000$ (dollars of value per 1 move in the index), and gamma $\Gamma = 1{,}200$ (dollars of delta-change per 1 move). The underlying index, currently at $S_0 = 4{,}500$, jumps to $S = 4{,}530$ overnight (a $+30$ move). Estimate the new portfolio value using the delta-gamma approximation.

$$V(S) \approx V_0 + \Delta(S-S_0) + \tfrac12\Gamma(S-S_0)^2$$
$$V(4530) \approx 250{,}000 + 8{,}000(30) + \tfrac12(1{,}200)(30)^2$$
$$= 250{,}000 + 240{,}000 + \tfrac12(1{,}200)(900) = 250{,}000 + 240{,}000 + 540{,}000 = 1{,}030{,}000$$

*Why this matters on a desk*: notice the gamma term contributed \$540,000 — over twice as much as the delta term! This is a deliberately dramatic (and somewhat exaggerated for teaching purposes) illustration of why a book with large gamma can have P&L wildly different from what a delta-only estimate would suggest; in real books gamma contributions are usually a smaller fraction of the delta term, but the direction of the lesson — convexity can dominate for big moves — is exactly right.

**Example 3 — Estimating error from truncation.**
For $f(x) = e^x$ near $a=0$, the first-order approximation is $f(x) \approx 1 + x$. Compare this approximation to the true value at $x = 0.1$ and $x = 1$.

At $x=0.1$: approximation gives $1.1$; true value $e^{0.1} \approx 1.1052$ — error $\approx 0.0052$, quite small.
At $x=1$: approximation gives $2.0$; true value $e^1 \approx 2.7183$ — error $\approx 0.72$, large.

![Three curves: true e^x, its linear approximation 1+x, and its quadratic approximation 1+x+x squared over 2, diverging away from x=0](/diagrams/stage-1/calculus-for-trading/04-taylor-approximation-orders.svg)

Both approximations hug the true curve (dashed) near $x=0$, but the linear one (blue) peels away fast; adding the quadratic term (orange) keeps the estimate close for longer, exactly the delta-vs-delta-gamma pattern from Step 4.

*Why this matters on a desk*: the error grows fast as you move away from the center point — this is the mathematical reason "small moves" is a load-bearing qualifier every time someone says "delta approximates the price change." For big moves, you need higher-order terms or the exact formula.

## Problems

**Problem 1.** Write the first-order (linear) Taylor approximation of $f(x) = \ln x$ around $a = 1$, and use it to approximate $\ln(1.05)$.

**Problem 2.** Write the second-order Taylor approximation of $f(x) = e^x$ around $a=0$, and use it to approximate $e^{0.2}$. Compare to the true value $e^{0.2}\approx 1.2214$.

**Problem 3.** For $f(x) = x^3$, find the first- and second-order Taylor approximations around $a = 2$, and use each to estimate $f(2.1)$. Compare both estimates to the exact value $2.1^3 = 9.261$.

**Problem 4 (finance).** A bond's price as a function of yield is $P(y)$, with $P(0.05) = 980$, $P'(0.05) = -4{,}200$ (dollar duration-like sensitivity), and $P''(0.05) = 38{,}000$ (convexity term). Estimate the bond's price if yield rises to $y = 0.055$ using (a) a first-order approximation only, and (b) a second-order approximation including convexity.

**Problem 5 (finance).** An options book has $V_0 = 500{,}000$, delta $\Delta = -6{,}000$ (short delta), and gamma $\Gamma = 900$. Using delta-gamma, estimate the book's value if the underlying, currently at $S_0=100$, (a) rises to $S=104$, and (b) falls to $S=96$. Compare the magnitude of the P&L in the two cases and explain, using the sign of gamma, why they aren't mirror images of each other.

**Problem 6.** For the same book as Problem 5, suppose management wants to know: at what move size $|S - S_0|$ does the gamma (second-order) term contribute exactly half as much to the P&L estimate as the delta (first-order) term, for a move up? Set up and solve $\frac12\Gamma(S-S_0)^2 = \frac12 \cdot \Delta(S-S_0)$ for $(S - S_0)$, using $\Delta = 6{,}000$ (use the magnitude) and $\Gamma = 900$.

## Solutions

**Solution 1.** $f(1) = \ln 1 = 0$. $f'(x) = 1/x$, so $f'(1) = 1$. Linear approximation:
$$f(x) \approx 0 + 1\cdot(x-1) = x - 1$$
At $x = 1.05$: $\ln(1.05) \approx 1.05 - 1 = 0.05$. (True value $\approx 0.04879$ — close, small error as expected for a small move.)

**Solution 2.** $f(0)=1$, $f'(x) = e^x \Rightarrow f'(0)=1$, $f''(x)=e^x \Rightarrow f''(0) = 1$. Second-order approximation:
$$f(x) \approx 1 + x + \frac{x^2}{2}$$
At $x=0.2$: $1 + 0.2 + \frac{0.04}{2} = 1 + 0.2 + 0.02 = 1.22$. Compare to true value $1.2214$ — error only about $0.0014$, much tighter than a first-order approximation would give ($1+0.2 = 1.2$, error $0.0214$ — the second-order term cut the error by roughly 15x).

**Solution 3.** $f(2) = 8$. $f'(x) = 3x^2 \Rightarrow f'(2) = 12$. $f''(x) = 6x \Rightarrow f''(2) = 12$.

First-order: $f(x) \approx 8 + 12(x-2)$. At $x=2.1$: $8 + 12(0.1) = 8+1.2 = 9.2$.

Second-order: $f(x) \approx 8 + 12(x-2) + \frac{12}{2}(x-2)^2$. At $x=2.1$: $8 + 1.2 + 6(0.01) = 8+1.2+0.06 = 9.26$.

Exact value: $9.261$. The first-order estimate (9.2) has error $0.061$; the second-order estimate (9.26) has error only $0.001$ — dramatically better, showing exactly how each additional Taylor term tightens the approximation.

**Solution 4.** Let $\Delta y = 0.055 - 0.05 = 0.005$.

(a) First-order only: $P(0.055) \approx P(0.05) + P'(0.05)\Delta y = 980 + (-4200)(0.005) = 980 - 21 = 959$.

(b) Second-order (adding convexity): $P(0.055) \approx 980 + (-4200)(0.005) + \frac12(38{,}000)(0.005)^2$
$= 980 - 21 + \frac12(38{,}000)(0.000025) = 980 - 21 + 0.475 = 959.475$.

The convexity term adds back about \$0.475 — small here, but this is exactly why bond convexity is described as a "second-order correction that helps the bondholder": it always adds a positive adjustment (since $P'' > 0$ typically, and $(\Delta y)^2 \ge 0$ regardless of the direction yields move), partially offsetting losses when yields rise and adding extra gains when yields fall.

**Solution 5.** $\Delta = -6{,}000$, $\Gamma = 900$, $V_0 = 500{,}000$.

(a) $S$ rises to 104, so $S - S_0 = 4$:
$$V \approx 500{,}000 + (-6{,}000)(4) + \tfrac12(900)(4)^2 = 500{,}000 - 24{,}000 + 7{,}200 = 483{,}200$$

(b) $S$ falls to 96, so $S - S_0 = -4$:
$$V \approx 500{,}000 + (-6{,}000)(-4) + \tfrac12(900)(-4)^2 = 500{,}000 + 24{,}000 + 7{,}200 = 531{,}200$$

The delta term flips sign between the two scenarios (as expected — it's linear in the move), but the gamma term is $+7,200$ in *both* cases, because it depends on $(S-S_0)^2$, which is always non-negative regardless of direction. This is precisely why positive gamma is valuable in both directions: it adds a cushion on the down-move (softening the loss from being short delta) and adds extra gain on the up-move. The two P&L outcomes ($-16,800$ and $+31,200$ relative to $V_0$) are therefore not symmetric — the up-move outcome is better by exactly $2\times7{,}200 = 14{,}400$ purely due to the combination of being short delta and long gamma.

**Solution 6.** Set the two terms equal (using magnitudes, and letting $x = S - S_0 > 0$ for an up-move):
$$\tfrac12(900)x^2 = \tfrac12(6{,}000)x$$
Divide both sides by $\tfrac12 x$ (valid since $x \ne 0$):
$$900x = 6{,}000 \implies x = \frac{6{,}000}{900} = 6.\overline{6}$$
So once the underlying moves by about \$6.67 (roughly 6.7\% of the \$100 base level here), the gamma term contributes exactly half as much as the delta term to the estimated P&L — beyond that move size, gamma's relative contribution keeps growing (since it scales with the square of the move), which is exactly why large moves make delta-only hedging increasingly unreliable and is the underlying justification for gamma hedging on positions expected to see large swings.
