---
title: "Integrals and Accumulated Quantities"
order: 7
est_minutes: 30
---

## Theory

Every lesson so far has been about *rates* — how fast something changes, instant by instant. Now we flip the question around: if you know the rate at every instant, how do you recover the *total accumulated amount* over a stretch of time? That's the job of the **integral**, and it turns out to be the exact inverse operation of differentiation. For a trader, this single idea underlies cumulative P&L, realized variance, and the very definition of an option's fair value as a discounted expectation. As with every lesson so far, we'll build the idea from something simple before writing the general formula.

**Step 1: The simplest case — a constant rate.**

If your strategy generates a constant \$100 of P&L per hour, and you run it for 3 hours, the total P&L is just $100 \times 3 = 300$ — rate times time, no calculus needed. The complication only arises when the rate *isn't* constant: it speeds up, slows down, or even goes negative at different points in time. You can no longer just multiply one number by another; you need some way to add up a rate that keeps changing, instant by instant, over the whole stretch. That's exactly the problem the integral solves.

**Step 2: Building the integral from tiny slices.**

Here's the intuition, in words, before any notation. Chop the time interval into a huge number of extremely thin slices. Over each tiny slice, the rate is *approximately* constant (because the slice is so thin the rate barely has room to change), so you can approximate that slice's contribution the same way as Step 1: rate at that instant, times the tiny sliver of time. Add up the contributions from every slice, and you get an approximate total. Now let the slices get thinner and thinner, without bound — in the limit, that sum becomes exact, and it's called the **definite integral** of the rate function $f(x)$ from $a$ to $b$:

$$\int_a^b f(x)\,dx$$

Geometrically, this quantity is the (signed) area between the curve $y=f(x)$ and the $x$-axis, from $x=a$ to $x=b$. "Signed" matters here: wherever $f(x)$ is positive, it contributes positively to the total; wherever $f(x)$ is negative, it subtracts. If $f(x)$ represents dollars of P&L earned per unit time at instant $x$, then $\int_a^b f(x)\,dx$ is the *total* P&L accumulated between times $a$ and $b$ — exactly the generalization of the constant-rate case from Step 1, now allowing the rate to vary freely.

**Step 3: You don't actually need to sum infinitely many slices by hand.**

Summing infinitely many infinitesimal slices sounds like it should be impossibly slow to compute directly — and it would be, if you had to do it that way every time. The **Fundamental Theorem of Calculus** is the result that rescues you from ever needing to. It's the single most important structural fact tying together everything in this course, because it converts the area/summing problem in Step 2 into something you can compute in two steps.

**Step 4: The Fundamental Theorem, built in two steps.**

First, some vocabulary: if $F(x)$ is a function whose derivative is $f(x)$ — meaning $F'(x) = f(x)$ — then $F$ is called an **antiderivative** of $f$. It's the "reverse" of differentiation: instead of starting with a function and finding its rate of change, you start with a rate of change and ask "what function would produce this rate?"

The Fundamental Theorem says: to compute the total accumulated change of a rate function $f$ over an interval $[a,b]$, find any antiderivative $F$ of $f$, then just evaluate it at the two endpoints and subtract:

$$\int_a^b f(x)\,dx = F(b) - F(a)$$

That's genuinely remarkable when you sit with it: a problem that looked like it required summing infinitely many pieces (Step 2) collapses into evaluating one function at two points and subtracting. Finding that antiderivative is the only real work left — and that's exactly what Step 5 gives you tools for.

**Step 5: Finding antiderivatives — running the derivative rules backward.**

Since you already know $\frac{d}{dx}x^{n+1} = (n+1)x^n$ from Lesson 2's power rule, dividing both sides by $(n+1)$ tells you how to reverse it:

$$\int x^n\,dx = \frac{x^{n+1}}{n+1} + C \quad (n \ne -1)$$

That "$+C$" is not decoration — it's necessary. Differentiation *destroys* constants: $\frac{d}{dx}[F(x)+C] = F'(x)$ for any constant $C$ whatsoever, since a constant's own derivative is zero. So when you reverse the process and go looking for an antiderivative, you have no way of knowing which constant was originally attached — unless you have extra information, such as a known starting value, to pin it down. (You'll see exactly this "extra information resolves the constant" pattern again in Lesson 8, with initial conditions.) Two other antiderivative rules you'll use constantly:

$$\int e^x\,dx = e^x + C, \qquad \int \frac{1}{x}\,dx = \ln|x| + C$$

**Step 6: Applying this directly — cumulative P&L as an integral.**

Put Steps 2 through 5 together on a concrete financial quantity. If $r(t)$ is your portfolio's instantaneous rate of P&L generation at time $t$ (dollars per unit time), then your total P&L accumulated from time $0$ to time $T$ is:

$$\text{Total P\&L} = \int_0^T r(t)\,dt$$

This is the direct financial reading of "area under the rate curve" from Step 2. It's also exactly why a cumulative P&L chart — the classic upward- or downward-drifting line every trader watches — is, mathematically, the running antiderivative of the daily P&L series; and conversely, daily P&L is the *derivative* (or, in discrete time, the day-to-day difference) of cumulative P&L. Integration and differentiation are simply the same underlying process, viewed from opposite directions.

**Step 7: A second application — expected value, and the bridge to option pricing.**

Here's a less obvious place the same machinery shows up. If $X$ is a continuous random variable — say, a stock's terminal price — its behavior is described by a **probability density function** $p(x)$, a function where the area under $p$ between any two values tells you the probability $X$ falls in that range. The **expected value** of $X$, its probability-weighted average outcome, is defined as an integral:

$$E[X] = \int_{-\infty}^{\infty} x\,p(x)\,dx$$

Why an integral? Because you're doing exactly the same "sum up infinitely many tiny contributions" operation from Step 2 — except now, instead of summing "rate times a sliver of time," you're summing "outcome value times its sliver of probability," across every possible outcome. An option's fair value under risk-neutral pricing is, at its core, exactly this kind of integral: the discounted expected value of the payoff, weighted by the risk-neutral probability density across every possible terminal stock price. You don't need to be able to solve the full Black-Scholes integral by hand to take the structural point away: **"expected payoff" is fundamentally an integral**, for the same reason cumulative P&L is — you're continuously summing something over a range, each piece weighted appropriately.

**Step 8: A preview — realized variance is the same idea again.**

In continuous-time finance, the realized variance of a price path over $[0,T]$ is conceptually $\int_0^T \sigma(t)^2\,dt$ — the accumulated instantaneous variance rate over time, exactly the same "rate accumulated into a total" pattern as Step 6, just with a variance rate in place of a P&L rate. Variance swaps are literally structured to pay out based on an estimate of exactly this integral. You don't need stochastic calculus to appreciate the pattern: whenever you hear "accumulated," "cumulative," "total realized," or "integrated" in a quant finance context, that's your cue to immediately think "this is being defined as an integral of some instantaneous rate."

**Step 9: When there's no clean antiderivative to find.**

Everything above assumed you could find a tidy closed-form antiderivative $F(x)$. Many real-world functions — complex payoff structures, empirically-estimated densities — simply don't have one. In practice, quants approximate definite integrals numerically instead, using methods like the trapezoidal rule (approximating the area with a series of straight-line slices) or Monte Carlo simulation (approximating an integral of an expectation by averaging over many random draws). We won't derive these numerical methods in detail here, but it's worth knowing they exist precisely *because* the Fundamental Theorem doesn't always hand you a convenient $F(x)$ — sometimes the only option is to approximate the area directly, going back to something closer to Step 2's original slicing idea.

**Why this lesson matters even though a lot of quant modeling happens numerically.** In practice, much real trading-desk work uses numerical methods rather than hand-computed antiderivatives. But understanding integrals analytically — what they represent, how they invert derivatives, why "expected value" and "cumulative total" are integrals — is what lets you *interpret* those numerical outputs correctly, sanity-check a Greeks-based P&L reconciliation, and recognize when a "cumulative" quantity in a report is fundamentally an integral of something you already understand as a rate.

## Examples

**Example 1 — Basic definite integral.**
Evaluate $\displaystyle\int_1^3 (2x + 1)\,dx$.

Find an antiderivative: $F(x) = x^2 + x$ (check: $F'(x) = 2x+1$, matches). Apply the Fundamental Theorem:

$$\int_1^3 (2x+1)\,dx = F(3) - F(1) = (9+3) - (1+1) = 12 - 2 = 10$$

*Why this matters on a desk*: this "find $F$, then subtract $F(a)$ from $F(b)$" mechanical process is exactly what you'd run to compute total accumulated P&L if you had a clean formula for your instantaneous P&L rate.

**Example 2 — Cumulative P&L from a rate function (finance scenario).**
A strategy's instantaneous P&L generation rate over the course of a trading day is modeled as $r(t) = 500 - 40t$ dollars per hour, where $t$ is hours since market open (rate is high at the open and decays, even going negative late in the day as costs accumulate). Find the total P&L accumulated over the first 6 hours of trading.

Antiderivative: $R(t) = 500t - 20t^2$ (check: $R'(t) = 500-40t$, matches).

$$\text{Total P\&L} = \int_0^6 (500-40t)\,dt = R(6) - R(0) = [500(6) - 20(36)] - 0 = 3{,}000 - 720 = 2{,}280$$

![The declining P&L rate line from 500 down to 180, with the area under it from t=0 to t=6 shaded to represent the accumulated total](/diagrams/stage-1/calculus-for-trading/07-area-under-pnl-rate.svg)

*Why this matters on a desk*: even though the *rate* of P&L generation was declining (and would eventually turn negative later in the day, at $t=12.5$ when $r(t)=0$), the *cumulative* P&L over the first 6 hours is still solidly positive — a reminder that a declining rate doesn't necessarily mean declining cumulative totals; you have to actually integrate to know the accumulated figure, not just eyeball the current rate.

**Example 3 — A simple "expected value as integral" illustration.**
Suppose a (deliberately simplified, non-realistic) outcome variable $X$ has density $p(x) = 2x$ for $x \in [0,1]$ (and zero elsewhere) — check first that this is a valid density: $\int_0^1 2x\,dx = [x^2]_0^1 = 1-0=1$, good, total probability is 1. Find $E[X]$.

$$E[X] = \int_0^1 x\cdot p(x)\,dx = \int_0^1 x\cdot 2x\,dx = \int_0^1 2x^2\,dx = \left[\frac{2x^3}{3}\right]_0^1 = \frac{2}{3} - 0 = \frac{2}{3}$$

![The density line p(x)=2x rising from 0 to 2, with the shaded area under it (total probability 1) and the expected value 2/3 marked with a dashed line](/diagrams/stage-1/calculus-for-trading/07-expected-value-density.svg)

*Why this matters on a desk*: this toy calculation is structurally identical to computing a risk-neutral expected option payoff — you multiply the outcome value by its probability density and integrate over all possible outcomes; the only difference in real option pricing is that $p(x)$ is a much richer density (e.g., lognormal under Black-Scholes assumptions) and the payoff function replaces the simple "$x$" here.

## Problems

**Problem 1.** Evaluate $\displaystyle\int_0^2 (3x^2 - 4x + 5)\,dx$.

**Problem 2.** Evaluate $\displaystyle\int_1^e \frac{1}{x}\,dx$ (recall $\ln 1 = 0$ and $\ln e = 1$).

**Problem 3.** Find the general antiderivative (indefinite integral, include $+C$) of $f(x) = e^{2x}$. (Hint: use the chain rule in reverse — guess a form $F(x) = A e^{2x}$ and solve for $A$ so that $F'(x) = f(x)$.)

**Problem 4 (finance).** A market-making desk's instantaneous inventory-risk cost rate is modeled as $c(t) = 0.02t^2$ dollars per minute, where $t$ is minutes since the position was opened. Find the total accumulated inventory cost over the first 30 minutes, i.e., $\int_0^{30} c(t)\,dt$.

**Problem 5 (finance).** A trading strategy's daily P&L rate over a quarter (63 trading days) is approximated by the continuous function $r(t) = 200 + 3t - 0.05t^2$ (dollars per day, $t$ = trading day index from 0 to 63), capturing a ramp-up followed by decay as the edge gets arbitraged away. (a) Find the antiderivative $R(t)$. (b) Compute the total P&L over the full quarter, $\int_0^{63} r(t)\,dt$, and round to the nearest dollar.

**Problem 6.** A (toy, simplified) terminal stock price outcome $X$ has density $p(x) = \frac{3}{8}x^2$ for $x \in [0,2]$ and zero elsewhere. (a) Verify this is a valid density by checking $\int_0^2 p(x)\,dx = 1$. (b) Find $E[X] = \int_0^2 x\,p(x)\,dx$.

## Solutions

**Solution 1.** Antiderivative: $F(x) = x^3 - 2x^2 + 5x$ (check: $F'(x) = 3x^2-4x+5$, matches).
$$\int_0^2(3x^2-4x+5)\,dx = F(2)-F(0) = [8 - 8 + 10] - [0] = 10$$

**Solution 2.** The antiderivative of $\frac{1}{x}$ is $\ln|x|$.
$$\int_1^e \frac{1}{x}\,dx = \ln e - \ln 1 = 1 - 0 = 1$$

**Solution 3.** Guess $F(x) = Ae^{2x}$. Then $F'(x) = 2Ae^{2x}$ (chain rule). We need $2Ae^{2x} = e^{2x}$, so $2A=1 \Rightarrow A = \frac12$. So:
$$\int e^{2x}\,dx = \frac12 e^{2x} + C$$
(Check: $\frac{d}{dx}\left[\frac12 e^{2x}\right] = \frac12\cdot 2e^{2x} = e^{2x}$ — matches.)

**Solution 4.** Antiderivative of $0.02t^2$ is $\frac{0.02t^3}{3} \approx 0.006\overline{6}\,t^3$; let's keep it exact as $\frac{0.02}{3}t^3$.
$$\int_0^{30} 0.02t^2\,dt = \left[\frac{0.02}{3}t^3\right]_0^{30} = \frac{0.02}{3}(27{,}000) - 0 = \frac{540}{3} = 180$$
Total accumulated inventory-risk cost over the first 30 minutes: \$180.

**Solution 5.** (a) Antiderivative term by term:
$$R(t) = 200t + \frac{3t^2}{2} - \frac{0.05t^3}{3} = 200t + 1.5t^2 - 0.01\overline{6}\,t^3$$
(b) Evaluate at $t=63$ and $t=0$:
$$R(63) = 200(63) + 1.5(63)^2 - \frac{0.05}{3}(63)^3$$
Compute each piece: $200(63) = 12{,}600$. $1.5(63)^2 = 1.5(3{,}969) = 5{,}953.5$. $(63)^3 = 250{,}047$, so $\frac{0.05}{3}(250{,}047) = \frac{12{,}502.35}{3} = 4{,}167.45$.
$$R(63) = 12{,}600 + 5{,}953.5 - 4{,}167.45 = 14{,}386.05$$
$R(0) = 0$. So total P&L over the quarter:
$$\int_0^{63} r(t)\,dt = R(63) - R(0) \approx \$14{,}386$$

**Solution 6.** (a) Antiderivative of $\frac38 x^2$ is $\frac38\cdot\frac{x^3}{3} = \frac{x^3}{8}$.
$$\int_0^2 \frac38x^2\,dx = \left[\frac{x^3}{8}\right]_0^2 = \frac{8}{8} - 0 = 1$$
Confirmed valid — total probability integrates to exactly 1.

(b) $E[X] = \int_0^2 x\cdot\frac38x^2\,dx = \int_0^2 \frac38x^3\,dx = \left[\frac38\cdot\frac{x^4}{4}\right]_0^2 = \left[\frac{3x^4}{32}\right]_0^2 = \frac{3(16)}{32} - 0 = \frac{48}{32} = 1.5$

So the expected outcome under this density is $E[X] = 1.5$, again computed with exactly the same "multiply outcome by density, integrate over the full range" mechanics used in Example 3 and, in a more elaborate form, in real risk-neutral option pricing.
