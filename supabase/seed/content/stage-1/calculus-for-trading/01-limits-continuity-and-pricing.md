---
title: "Limits, Continuity, and Why They Matter for Pricing"
order: 1
est_minutes: 25
---

## Theory

Every quant model you'll ever touch — a Black-Scholes price, a yield curve, a volatility surface — is built on the assumption that small changes in inputs produce predictable, well-behaved changes in outputs. That assumption rests on two ideas we need to build from scratch: the **limit**, and the **continuity** that's defined using it. Nothing here requires you to already know calculus — we'll build each piece with a concrete number before writing a single formula.

**Step 1: What does it mean for a function to "approach" a value?**

Take a plain function, $f(x) = x^2$, and ask: what happens to $f(x)$ as $x$ gets closer and closer to 3, without necessarily landing exactly on 3? Try some numbers:

- $f(2.9) = 8.41$
- $f(2.99) = 8.9401$
- $f(2.999) = 8.994001$

As $x$ creeps toward 3 from below, $f(x)$ creeps toward 9. If you approached from above ($x = 3.1, 3.01, 3.001, \dots$) you'd see the same thing happen from the other side. The value 9 is what $f(x)$ is being squeezed toward — that squeezed-toward value is called the **limit** of $f(x)$ as $x$ approaches 3.

Once you have that picture in your head, the formal notation is just shorthand for it:

$$\lim_{x \to a} f(x) = L$$

reads "as $x$ approaches $a$, $f(x)$ approaches $L$." Notice this is a claim about *behavior nearby*, not about the single point $a$ itself — which is exactly why limits turn out to be useful for functions that misbehave, or aren't even defined, at the point you actually care about.

**Step 2: Why would you ever want a limit instead of just evaluating the function?**

Here's the case where a limit stops being a curiosity and becomes essential. Consider the ratio

$$\frac{f(x+h) - f(x)}{h}$$

as $h$ shrinks toward 0. If you try to plug in $h=0$ directly, you get $\frac{0}{0}$ — undefined, meaningless as written. But the *limit* of the ratio as $h$ sneaks toward zero (never touching it) is often a perfectly well-defined, finite number: it's the slope of the **secant line** through two nearby points, and as $h$ shrinks, that secant line settles onto the **tangent line** at a single point.

![Secant lines through f(x)=x squared at x=3 rotating toward the tangent as h shrinks to zero](/diagrams/stage-1/calculus-for-trading/01-secant-to-tangent-limit.svg)

Watch the secant slope (0.4-move, 1.5-move) creep toward 6 as $h$ shrinks — that destination value is the limit. You'll compute this exact limit in Lesson 2 — it turns out to be the **derivative**, the mathematical backbone of every sensitivity measure a trading desk uses. The point for now: a limit lets you answer "what value is this expression heading toward" even when the expression itself breaks down at the destination.

**Step 3: The formal definition (and why you don't need to grind through it to trade).**

Rigorously, $\lim_{x\to a} f(x) = L$ means: for any tolerance $\varepsilon > 0$ you demand on the output, I can find a window $\delta > 0$ around $a$ on the input side such that whenever $x$ is within $\delta$ of $a$ (but not equal to $a$), $f(x)$ lands within $\varepsilon$ of $L$. You will not need to run epsilon-delta proofs on a trading desk. But the intuition behind it is worth keeping: "I can pin the output down as tightly as I like, just by controlling the input tightly enough." That is exactly the intuition behind statements like "if the underlying barely moves, the option price barely moves too" — and you'll rely on that intuition constantly once we reach continuity, a few steps from now.

**Step 4: One-sided limits — what happens when the two directions disagree.**

So far we assumed approaching from the left and from the right gives the same answer. That's not guaranteed. The **left-hand limit**, written $\lim_{x\to a^-} f(x)$, only looks at $x$ values sneaking up on $a$ from below; the **right-hand limit**, $\lim_{x\to a^+}f(x)$, only looks at $x$ values approaching from above. If those two one-sided limits disagree, the overall (two-sided) limit does not exist at all — there's no single value the function is being squeezed toward, because it's being pulled toward two different values depending on which side you approach from.

This isn't textbook pedantry. It's precisely what happens at a *kink*: think of the payoff of a call option right at the strike price, or a limit order book price sitting right next to a large resting order. Learning to check one-sided limits separately is how you formally pin down "this thing has a corner here" instead of just eyeballing a graph.

**Step 5: Continuity — turning "no gaps" into a precise, checkable definition.**

Informally, a function is continuous at a point if you could trace its graph through that point without lifting your pen off the paper — no holes, no jumps. To make that checkable rather than just a picture in your head, a function $f$ is **continuous** at a point $a$ if all three of the following hold:

1. $f(a)$ is actually defined (the function has a value there at all).
2. \$\lim_{x\to a} f(x)\$ exists (the two one-sided limits agree on some value).
3. That limit equals $f(a)$ (the value the function is heading toward matches the value it actually lands on).

Why three separate conditions instead of one? Because each one rules out a different way a function can misbehave: condition 1 rules out a hole where the function is simply undefined; condition 2 rules out a jump (a kink where the one-sided limits disagree); condition 3 rules out the subtler case where the limit exists but the function's actual value at that point is some *different* number — a hole that's been "patched" with the wrong value. A function is continuous on an entire interval if it satisfies all three conditions at every point in that interval.

**Step 6: Why traders should care.**

Continuity is the mathematical guarantee that "small input changes produce small output changes." A continuous pricing function means that if the stock moves a cent, the option's fair value moves by some small, bounded amount — not by an arbitrary jump. This is why a vanilla European option's price, as a function of the underlying spot, is continuous (and in fact smooth) almost everywhere: it reflects the no-arbitrage principle that a pricing function can't have a sudden jump unless there's a genuine discrete event baked into the structure — a dividend payment, a jump-to-default, a binary/digital payoff. And when continuity *fails*, that's often exactly where the interesting risk lives: a knock-in/knock-out barrier option has a discontinuous payoff at the barrier, and that discontinuity is exactly why the option is hard to hedge — the so-called "pin risk" near the barrier is a direct consequence of the payoff not being continuous there.

**Step 7: Limits show up again and again, not just here.**

One more thing worth internalizing before you move on: many quantities you'll spend this whole course caring about are themselves *defined* as limits. The instantaneous rate of return, the instantaneous volatility in a stochastic process, the marginal cost of executing one more share — all of these are limits of average quantities as some interval shrinks to zero, exactly the same pattern as the difference-quotient example in Step 2. If "limit" stays a fuzzy idea, all of those downstream concepts stay fuzzy too. Get the limit right here, and derivatives, Taylor expansions, and even stochastic calculus later on become natural extensions of the same one idea, not new ideas each time.

Finally: continuity is a *prerequisite* for differentiability, which is where Lesson 2 goes next — a function must be continuous at a point to even have a chance of being differentiable there, though (as you'll see with the classic example $|x|$ in the examples below) continuity alone isn't enough. This ordering — limits, then continuity, then differentiability — isn't arbitrary; it's the logical scaffolding the rest of the course is built on.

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

![Digital option payoff step function: flat at 0 up to the strike, jumping to 10 just above it](/diagrams/stage-1/calculus-for-trading/01-digital-option-discontinuity.svg)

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
