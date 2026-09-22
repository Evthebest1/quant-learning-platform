---
title: "Limits, Continuity, and Why They Matter for Pricing"
order: 1
est_minutes: 25
---

## Theory

Every quant model you'll ever touch — a Black-Scholes price, a yield curve, a volatility surface — is built on the assumption that small changes in inputs produce predictable, well-behaved changes in outputs. That assumption has a name: continuity. And continuity itself is defined using an even more basic idea: the limit. So before we touch a single Greek or a single P&L curve, we need to nail down what it actually means for a function to "approach" a value, because everything else in this course sits on top of that foundation.

**The idea of a limit.** Suppose you have a function $f(x)$ and you want to know what happens to $f(x)$ as $x$ gets closer and closer to some point $a$, without necessarily ever reaching $a$. We write this as

$$\lim_{x \to a} f(x) = L$$

which reads: "as $x$ approaches $a$, $f(x)$ approaches $L$." The key word is *approaches*. We are not asking what $f(a)$ equals — we're asking what value $f(x)$ is being squeezed toward as $x$ sneaks up on $a$ from both sides. This distinction matters enormously in practice, because plenty of functions you'll encounter in finance are undefined, or behave strangely, at exactly the point you care about.

A classic example that shows up constantly in derivatives pricing: the ratio

$$\frac{f(x+h) - f(x)}{h}$$

as $h \to 0$. Plug in $h=0$ directly and you get $\frac{0}{0}$ — undefined nonsense. But the *limit* of that ratio as $h$ shrinks toward zero (without hitting it) is often a perfectly well-defined, finite number. That limit, as you'll see in Lesson 2, is the derivative — and it's the mathematical backbone of every sensitivity measure a trading desk uses.

**Formal-ish definition.** Rigorously, $\lim_{x\to a} f(x) = L$ means: for any tolerance $\varepsilon > 0$ you demand, I can find a window $\delta > 0$ around $a$ such that whenever $x$ is within $\delta$ of $a$ (but not equal to $a$), $f(x)$ is within $\varepsilon$ of $L$. You don't need to grind through epsilon-delta proofs to trade, but the intuition — "I can pin down the output as tightly as I like by controlling the input tightly enough" — is exactly the intuition behind statements like "if the underlying barely moves, the option price barely moves too."

**One-sided limits.** Sometimes a function approaches different values from the left ($x \to a^-$) versus the right ($x \to a^+$). If those two one-sided limits disagree, the overall limit doesn't exist. This isn't just textbook pedantry — it's precisely what happens at a *kink*, like the payoff of a call option at the strike, or a limit order book price right at a large resting order. Understanding one-sided limits is how you formally describe "this thing has a corner here."

**Continuity.** A function $f$ is continuous at a point $a$ if three things all hold: (1) $f(a)$ is actually defined, (2) \lim_{x\to a} f(x) exists, and (3) that limit equals $f(a)$. Informally: no holes, no jumps, no need to lift your pen off the paper as you trace the graph through that point. A function is continuous on an interval if it's continuous at every point in that interval.

**Why traders should care.** Continuity is the mathematical guarantee that "small input changes → small output changes." A continuous pricing function means that if the stock moves a cent, the option's fair value moves by some small, bounded amount — not by an arbitrary jump. This is why, for instance, a vanilla European option's price as a function of the underlying spot is continuous (and in fact smooth) almost everywhere: it reflects the no-arbitrage principle that you can't have a pricing function with a sudden jump unless there's a genuine discrete event (like a dividend payment, a jump-to-default, or a binary/digital payoff) baked into the structure. When continuity *fails* — at a discontinuity — that's often precisely where the interesting risk lives: knock-in/knock-out barrier options have discontinuous payoffs at the barrier, and that discontinuity is exactly why they're hard to hedge (the "pin risk" near the barrier is a direct consequence of the payoff not being continuous there).

There's also a deeper reason limits matter: **many quantities you care about are themselves defined as limits.** The instantaneous rate of return, the instantaneous volatility in a stochastic process, the marginal cost of executing one more share — all of these are limits of average quantities as some interval shrinks to zero. If you don't have a clean mental model of "limit," these concepts stay fuzzy forever. Get the limit right, and derivatives, Taylor expansions, and even stochastic calculus later on all become natural extensions of the same idea.

Finally, continuity is a *prerequisite* for differentiability (Lesson 2) — a function must be continuous at a point to even have a chance of being differentiable there, though continuity alone isn't enough (you'll see the classic counterexample $|x|$ in the examples below). This ordering — limits, then continuity, then differentiability — is not arbitrary; it's the logical scaffolding the rest of the course depends on.

## Examples

**Example 1 — A basic limit computation.**
Evaluate $\displaystyle\lim_{x \to 3} \frac{x^2 - 9}{x - 3}$.

Setup: plugging $x=3$ directly gives $\frac{0}{0}$, so we can't just substitute. Factor the numerator: $x^2 - 9 = (x-3)(x+3)$.

$$\lim_{x \to 3} \frac{(x-3)(x+3)}{x-3} = \lim_{x \to 3} (x+3) = 6$$

For every $x \ne 3$, the function equals $x+3$; the limit only cares about the behavior *near* 3, so we're free to cancel and evaluate the simplified expression.

*Why this matters on a desk*: this is the exact algebraic move — cancel, then evaluate — that turns the raw difference quotient $\frac{f(x+h)-f(x)}{h}$ into a clean derivative formula in Lesson 2. The $\frac{0}{0}$ form isn't a dead end; it's a signal to simplify before you take the limit.

**Example 2 — A discontinuous payoff (finance scenario).**
Consider a digital ("binary") call option on a stock with strike $K = 100$, paying out $10$ at expiry if the stock finishes above $K$, and $0$ otherwise. Let $S$ be the terminal stock price and $V(S)$ the payoff:

$$V(S) = \begin{cases} 0 & S \le 100 \\ 10 & S > 100 \end{cases}$$

Check continuity at $S = 100$. From the left, $\lim_{S \to 100^-} V(S) = 0$. From the right, $\lim_{S \to 100^+} V(S) = 10$. The one-sided limits disagree, so $\lim_{S\to 100} V(S)$ does not exist, and $V$ is discontinuous at $S=100$.

*Why this matters on a desk*: this discontinuity is exactly why digital options are notoriously hard to delta-hedge near the strike close to expiry — a hair's-width move in the underlying swings your payoff by the full \$10, so your hedge ratio (which depends on the *derivative* of the price, not just the payoff) blows up near that point. Structuring desks often approximate a digital with a tight call spread precisely to smooth out this discontinuity into something with bounded, continuous sensitivity.

**Example 3 — Limit at infinity.**
Evaluate $\displaystyle\lim_{n \to \infty} \left(1 + \frac{r}{n}\right)^n$ for a fixed rate $r$.

This is the continuous-compounding limit. As the number of compounding periods $n$ grows without bound, this expression approaches $e^r$:

$$\lim_{n \to \infty} \left(1 + \frac{r}{n}\right)^n = e^r$$

*Why this matters on a desk*: this single limit is *the* reason continuously-compounded returns and discount factors ($e^{rt}$) show up everywhere in quant finance instead of clunky discrete compounding formulas — it's mathematically cleaner to differentiate and integrate, which is exactly what you need for pricing and risk formulas.

## Problems

**Problem 1.** Evaluate $\displaystyle\lim_{x \to 2} \frac{x^2 - x - 2}{x - 2}$.

**Problem 2.** Evaluate $\displaystyle\lim_{h \to 0} \frac{(3+h)^2 - 9}{h}$.

**Problem 3.** Determine whether $f(x) = |x - 5|$ is continuous at $x = 5$. Justify using the definition of continuity (check the value, the limit, and whether they match).

**Problem 4.** A stock's price is modeled piecewise around a scheduled dividend ex-date at time $t = t^*$: $P(t) = 50$ for $t < t^*$ and $P(t) = 50 - d$ for $t \ge t^*$, where $d > 0$ is the dividend amount. Does $\lim_{t \to t^*} P(t)$ exist? Is $P$ continuous at $t^*$? What does this tell you about modeling stock prices through ex-dividend dates?

**Problem 5.** A barrier option knocks out (becomes worthless) the instant the underlying touches $B = 120$ from below; otherwise its value just before the barrier, call it $V(S)$ for $S$ near 120, approaches some positive number $V(120^-) = 4.30$ as $S \to 120^-$. Given the knock-out rule, what is $\lim_{S \to 120^+} V(S)$ if the option can never come back to life once knocked out, and what does the disagreement between the two one-sided limits imply for a trader trying to hedge a position sitting just below the barrier?

**Problem 6.** Evaluate $\displaystyle\lim_{n\to\infty}\left(1+\frac{0.08}{n}\right)^{n}$ and interpret it as an effective annual growth factor if the stated nominal annual rate is 8%, compounded increasingly frequently.

## Solutions

**Solution 1.** Factor: $x^2 - x - 2 = (x-2)(x+1)$. So
$$\lim_{x\to 2} \frac{(x-2)(x+1)}{x-2} = \lim_{x \to 2}(x+1) = 3.$$
Direct substitution gave $\frac{0}{0}$, which told us to factor and cancel rather than conclude the limit doesn't exist.

**Solution 2.** Expand the numerator: $(3+h)^2 - 9 = 9 + 6h + h^2 - 9 = 6h + h^2$. Then
$$\lim_{h\to 0} \frac{6h+h^2}{h} = \lim_{h \to 0} (6+h) = 6.$$
This is a difference quotient for $f(x) = x^2$ at $x=3$ — notice it matches the answer to Example 1's structure and previews the derivative of $x^2$, which you'll formally derive in Lesson 2.

**Solution 3.** First, $f(5) = |5-5| = 0$, so the function value is defined and equals 0. Next, check the limit: for $x$ slightly above 5, $f(x) = x - 5 \to 0^+$; for $x$ slightly below 5, $f(x) = 5 - x \to 0^+$ as well. Both one-sided limits equal 0, so $\lim_{x\to 5} f(x) = 0$. Since $f(5) = 0$ and $\lim_{x\to 5}f(x) = 0$ match, $f$ is continuous at $x=5$ (even though, as you'll see in Lesson 2, it is *not* differentiable there — continuity doesn't guarantee smoothness).

**Solution 4.** From the left, $\lim_{t\to t^{*-}} P(t) = 50$. From the right, $\lim_{t \to t^{*+}} P(t) = 50 - d$. Since $d > 0$, these disagree, so $\lim_{t\to t^*} P(t)$ does not exist, and $P$ is discontinuous at $t^*$. This reflects reality: an ex-dividend drop is a genuine, mechanical jump in price (the company paid out cash, so the equity is worth less), not a smooth transition. Any pricing model that treats stock prices as continuous everywhere needs an explicit jump term or adjustment to handle ex-dividend dates correctly — pretending everything is smooth here would misprice options spanning the ex-date.

**Solution 5.** By the knock-out rule, once $S$ reaches or exceeds 120 the option is permanently worthless, so $V(S) = 0$ for all $S \ge 120$, meaning $\lim_{S\to 120^+} V(S) = 0$. Compare that to the given $\lim_{S\to120^-}V(S) = 4.30$. The two one-sided limits disagree (4.30 vs. 0), so the value function is discontinuous at the barrier — there's a genuine cliff, not a slope. For a trader hedging a position just below the barrier, this means the position's value (and hence any delta-based hedge ratio) can change enormously for an infinitesimally small move in the underlying. Standard continuous-hedging assumptions break down near the barrier; this is exactly the "pin risk" / discontinuity risk that makes barrier options require special hedging techniques (like static replication with vanilla options) rather than naive delta-hedging.

**Solution 6.** By the continuous-compounding limit rule with $r = 0.08$:
$$\lim_{n\to\infty}\left(1+\frac{0.08}{n}\right)^n = e^{0.08} \approx 1.0833.$$
So compounding a nominal 8% rate infinitely often (continuously) is equivalent to an effective annual growth factor of about 1.0833, i.e., an effective annual rate of roughly 8.33%. This is why continuously-compounded rates are the natural building block for pricing formulas — they represent the limiting, idealized case of "compounding as often as possible," and they make later calculus (differentiating growth, discounting cash flows) far cleaner than working with discrete compounding periods.
