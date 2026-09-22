---
title: "Optimization: Critical Points, Convexity, and Risk-Reward Tradeoffs"
order: 6
est_minutes: 30
---

## Theory

Nearly every serious decision on a trading desk is, underneath, an optimization problem: how much size to put on, how to allocate capital across strategies, what strike to pick for a hedge, how to balance expected return against risk. Calculus gives you the precise machinery for finding the *best* choice — not just a good one — by exploiting a simple fact: at the top of a hill or the bottom of a valley, the slope is zero. This lesson formalizes that observation into a reliable method, and connects it directly to the portfolio-theory idea of a risk-reward tradeoff.

**Critical points.** A **critical point** of $f(x)$ is a point $x=c$ where $f'(c) = 0$ or $f'(c)$ doesn't exist. Why does this matter? Because of a basic fact called **Fermat's theorem**: if $f$ has a local maximum or local minimum at $c$, and $f$ is differentiable there, then $f'(c) = 0$. Intuitively: if the slope were positive at a local max, you could move a little further right and get a higher value, contradicting that it was a max; if the slope were negative, moving left would help — so the only way $c$ can be a genuine peak or valley (with the function differentiable there) is for the slope to be exactly zero. This means: **to find candidates for maxima and minima, find where the derivative equals zero** (or fails to exist), then check each candidate more carefully.

**Not every critical point is a max or min.** Consider $f(x) = x^3$ at $x=0$: $f'(x) = 3x^2$, so $f'(0)=0$, yet $x=0$ is neither a local max nor a local min — it's an **inflection point**, where the curve flattens momentarily but keeps heading the same direction. So finding $f'(c)=0$ only gives you a *candidate*; you need a second test to classify it.

**The second derivative test.** This is where Lesson 2's second derivative earns its keep as a classification tool, not just a curvature measure:

- If $f'(c) = 0$ and $f''(c) > 0$: $c$ is a **local minimum** (the function curves upward around $c$, like the bottom of a bowl).
- If $f'(c) = 0$ and $f''(c) < 0$: $c$ is a **local maximum** (curves downward, like the top of a dome).
- If $f'(c) = 0$ and $f''(c) = 0$: the test is inconclusive — you need another method (e.g., checking the sign of $f'$ on either side of $c$, or going to a third derivative).

**Convexity and concavity — global shape, not just a local test.** A function is **convex** on an interval if $f''(x) \ge 0$ throughout that interval (it curves upward everywhere, like a bowl — any chord connecting two points on the curve lies above the curve). It's **concave** if $f''(x) \le 0$ throughout (curves downward, like a dome — chords lie below the curve). This global shape matters enormously for optimization: **for a convex function, any local minimum is automatically a global minimum** — there's no risk of getting stuck in a "good but not best" valley, because there's only one basin. This is precisely why convex optimization is such a well-behaved, tractable branch of mathematics, and why quants go out of their way to formulate problems (like mean-variance portfolio optimization) as convex whenever possible: convexity is a guarantee that a local solution is *the* solution, not just *a* solution.

**Constrained optimization and the risk-reward tradeoff.** The classic portfolio problem is: maximize expected return subject to a fixed level of risk, or equivalently, minimize risk (often measured as return variance) subject to a target expected return. This is a convex optimization problem when risk is measured by variance (a convex, in fact strictly convex, quadratic function), which is exactly why mean-variance portfolio theory (Markowitz's framework) is mathematically tractable: you're minimizing a convex function, so you're guaranteed a unique, well-defined optimal portfolio for each target return level — no risk of local-optimum traps.

At a conceptual level, the tradeoff curve that emerges — the **efficient frontier**, plotting minimum achievable risk against each level of target return — has its own shape governed by the same calculus: it's typically itself convex (or its risk-vs-return relationship shows diminishing marginal risk-reduction), meaning that pushing for slightly higher returns costs you increasingly more risk as you move further out. Formally locating any point on this frontier, or finding the single portfolio that maximizes a risk-adjusted return metric like Sharpe ratio, is itself a calculus optimization problem: differentiate the objective with respect to the portfolio weights, set the resulting expression (a vector of partial derivatives — the gradient from Lesson 5) to zero, and solve.

**A practical optimization every trader intuitively does: sizing a bet.** Suppose you model expected P&L as a function of position size $n$, net of increasing costs (market impact, financing, risk capital charges) that grow faster than linearly as size grows — a natural setup is P&L that's linear in the "edge" term but has a cost term that grows quadratically (or faster) in size, which makes the objective concave in $n$ for large enough $n$. Taking the derivative with respect to $n$, setting it to zero, and checking the second derivative is negative gives you the size that maximizes expected P&L — this is the same logic behind the famous "Kelly criterion" style position-sizing arguments used across trading desks, even though the full Kelly derivation involves probability theory beyond what we cover here. The calculus skeleton — differentiate the objective, set to zero, verify concavity — is identical to what you're learning in this lesson.

**Why this lesson caps the differential-calculus arc.** Lessons 1–5 built up the tools: limits and continuity, derivatives, the chain rule, Taylor approximation, and multivariable sensitivity. This lesson shows what all of that machinery is *for*: making optimal decisions, precisely and provably, rather than by guesswork. Every time you hear "the optimal hedge ratio," "the portfolio that maximizes Sharpe ratio," or "the strike that minimizes expected hedging cost," someone has run exactly this process — differentiate, find where the slope vanishes, confirm it's a genuine optimum via the second derivative or convexity — even if the underlying function is far more complex than the toy examples below.

## Examples

**Example 1 — Basic critical point and classification.**
Find and classify the critical points of $f(x) = x^3 - 3x^2 - 9x + 5$.

$f'(x) = 3x^2 - 6x - 9 = 3(x^2 - 2x - 3) = 3(x-3)(x+1)$. Setting $f'(x)=0$ gives $x = 3$ and $x=-1$.

$f''(x) = 6x - 6$. At $x=3$: $f''(3) = 12 > 0$, so $x=3$ is a local minimum. At $x=-1$: $f''(-1) = -12 < 0$, so $x=-1$ is a local maximum.

*Why this matters on a desk*: this "find zero-slope points, classify with the second derivative" procedure is exactly the two-step process you'd run on any cost or P&L function to find optimal sizing, optimal strike selection, or breakeven-style tradeoffs.

**Example 2 — Optimal position size (finance scenario).**
A desk estimates that trading a strategy at size $n$ (in units of standard lot size) generates expected P&L
$$\Pi(n) = 50n - 0.02n^2$$
in dollars per day, where the quadratic term captures growing market-impact costs as size increases. Find the size $n$ that maximizes expected daily P&L.

$$\Pi'(n) = 50 - 0.04n$$
Set to zero: $50 - 0.04n = 0 \Rightarrow n = 1{,}250$.

Check: $\Pi''(n) = -0.04 < 0$ everywhere, so $\Pi$ is concave throughout, meaning this critical point is a genuine (and global, thanks to concavity) maximum.

Maximum expected P&L: $\Pi(1250) = 50(1250) - 0.02(1250)^2 = 62{,}500 - 31{,}250 = 31{,}250$.

*Why this matters on a desk*: this shows precisely why "bigger size is always better" is wrong — impact costs eventually eat more than the added edge, and calculus finds the exact size where the marginal edge and marginal cost balance, rather than relying on trial and error.

**Example 3 — Convexity check for a risk function.**
A simplified portfolio "risk penalty" function used in an optimizer is $R(w) = 4w^2 - 12w + 20$ for portfolio weight $w \in [0,1]$ on a particular asset. Confirm $R$ is convex, and find the weight that minimizes risk.

$R'(w) = 8w - 12$, $R''(w) = 8 > 0$ for all $w$ — so $R$ is convex everywhere, guaranteeing any critical point is a global minimum.

Set $R'(w) = 0$: $8w - 12 = 0 \Rightarrow w = 1.5$.

But $w=1.5$ is outside the allowed range $[0,1]$! Since $R$ is convex and its unconstrained minimum lies to the right of the feasible interval, $R$ must be decreasing throughout $[0,1]$ (check: $R'(1) = 8(1)-12 = -4 <0$, confirming it's still decreasing at the right edge). So the constrained minimum occurs at the boundary $w=1$.

*Why this matters on a desk*: real portfolio weights are always constrained (no shorting past a certain limit, weights summing to 1, position caps) — this example is a reminder that the "set derivative to zero" recipe only finds *unconstrained* optima, and you must always check whether that solution actually satisfies your real-world constraints before trusting it.

## Problems

**Problem 1.** Find and classify all critical points of $f(x) = x^3 - 12x + 1$.

**Problem 2.** Find and classify all critical points of $f(x) = -2x^2 + 8x - 3$. Is this function convex or concave everywhere?

**Problem 3.** For $f(x) = x^4 - 4x^3$, find all critical points and classify each using the second derivative test (note: one point may require extra care if the second derivative test is inconclusive there).

**Problem 4 (finance).** A market maker's expected daily profit from quoting a bid-ask spread of width $s$ (in cents) is modeled as $\Pi(s) = 40s - 0.5s^2 - 200$ for $s > 0$, where wider spreads earn more per trade but reduce the number of trades executed (captured by the quadratic term), and the -200 is a fixed daily cost. Find the spread $s$ that maximizes expected profit, confirm it's a maximum, and compute the maximum expected profit.

**Problem 5 (finance).** A simplified two-asset portfolio risk model gives variance as a function of the weight $w$ on Asset A (with weight $1-w$ on Asset B) as $\text{Var}(w) = 0.04w^2 - 0.03w + 0.02$ for $w \in [0,1]$. (a) Confirm this variance function is convex. (b) Find the weight $w^*$ that minimizes portfolio variance, and confirm it lies within the feasible range $[0,1]$.

**Problem 6.** A trader is choosing how many contracts $n$ of a hedge to buy, where the total cost of under-hedging plus over-hedging risk is modeled as $C(n) = 0.01(n - 300)^2 + 15n$ (the first term penalizes deviating from a "natural" hedge amount of 300 contracts, the second term is a linear cost per contract). Find the $n$ that minimizes total cost $C(n)$, and interpret why the optimal answer is not simply $n=300$.

## Solutions

**Solution 1.** $f'(x) = 3x^2 - 12 = 3(x^2-4) = 3(x-2)(x+2)$. Critical points at $x=2$ and $x=-2$.

$f''(x) = 6x$. At $x=2$: $f''(2)=12>0$, local minimum. At $x=-2$: $f''(-2) = -12 < 0$, local maximum.

**Solution 2.** $f'(x) = -4x+8$. Setting to zero: $x=2$. $f''(x) = -4 < 0$ for all $x$, so $x=2$ is a local (and, since $f''<0$ everywhere, global) maximum, and $f$ is concave everywhere (this is just a downward parabola).

**Solution 3.** $f'(x) = 4x^3 - 12x^2 = 4x^2(x-3)$. Critical points at $x=0$ and $x=3$.

$f''(x) = 12x^2 - 24x$. At $x=3$: $f''(3) = 108-72=36>0$, local minimum. At $x=0$: $f''(0) = 0$ — the second derivative test is inconclusive.

To classify $x=0$, check the sign of $f'(x) = 4x^2(x-3)$ on either side: for $x$ slightly less than 0 (say $x=-0.1$), $4x^2>0$ and $(x-3)<0$, so $f'(x) < 0$. For $x$ slightly more than 0 (say $x=0.1$), $4x^2>0$ and $(x-3)<0$ still, so $f'(x) < 0$ again. Since $f'$ is negative on *both* sides of $x=0$, the function is decreasing through that point without turning around — $x=0$ is neither a max nor a min; it's an inflection-like flat point (a "saddle" in the single-variable sense).

**Solution 4.** $\Pi'(s) = 40 - s$. Setting to zero: $s = 40$.

$\Pi''(s) = -1 < 0$ everywhere, so $\Pi$ is concave throughout and $s=40$ is a genuine (global) maximum.

Maximum profit: $\Pi(40) = 40(40) - 0.5(40)^2 - 200 = 1{,}600 - 800 - 200 = 600$. So the profit-maximizing spread is 40 cents, generating an expected \$600/day — wider or narrower spreads both leave money on the table relative to this optimum.

**Solution 5.** (a) $\text{Var}'(w) = 0.08w - 0.03$, and $\text{Var}''(w) = 0.08 > 0$ for all $w$ — confirmed convex everywhere.

(b) Set $\text{Var}'(w) = 0$: $0.08w - 0.03 = 0 \Rightarrow w = 0.375$. Since $0 \le 0.375 \le 1$, this critical point lies within the feasible range, and by convexity it is the global minimum on that interval (no need to separately check the boundaries — convexity guarantees the interior critical point beats both endpoints). Minimum variance: $\text{Var}(0.375) = 0.04(0.375)^2 - 0.03(0.375) + 0.02 = 0.005625 - 0.01125 + 0.02 = 0.014375$.

**Solution 6.** Expand or differentiate directly. $C(n) = 0.01(n-300)^2 + 15n$.
$$C'(n) = 0.02(n-300) + 15$$
Set to zero: $0.02(n-300) + 15 = 0 \Rightarrow 0.02(n-300) = -15 \Rightarrow n - 300 = -750 \Rightarrow n = -450$.

That's not economically sensible (negative contracts), so let's double check the setup — actually this reveals something important: re-examine the problem. Since $C''(n) = 0.02 > 0$, $C$ is convex, so the unconstrained critical point genuinely minimizes $C$ mathematically — but $n=-450$ falls outside any sensible feasible range ($n \ge 0$ presumably). Since $C$ is convex with its unconstrained minimum at a negative value, and $C'(0) = 0.02(0-300)+15 = -6+15 = 9 > 0$, the function is already increasing at $n=0$, meaning $C$ is increasing throughout the feasible region $n\ge 0$. The constrained minimum is therefore at the boundary $n=0$.

The lesson here: the linear cost term ($15n$) pulls the optimum toward smaller $n$ than the "natural" quadratic-penalty center of 300, and in this case it pulls it so hard that the true unconstrained optimum is negative — economically meaningless — so the real-world optimal hedge, given the actual cost tradeoffs in this (deliberately exaggerated) model, is to hedge as little as the constraint allows. This is a useful cautionary example: always sanity-check that an unconstrained calculus answer actually respects the real constraints of the problem, exactly as flagged in Example 3 above.
