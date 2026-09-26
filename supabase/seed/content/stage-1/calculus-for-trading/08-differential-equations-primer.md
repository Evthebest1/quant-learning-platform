---
title: "A First Look at Differential Equations"
order: 8
est_minutes: 30
---

## Theory

We've spent this whole course building intuition for derivatives (rates of change) and integrals (accumulated totals). This final lesson puts them together in the most consequential way possible: a **differential equation** is simply an equation that relates a function to its own derivative. Solving one means finding the actual function that satisfies that relationship. This is the natural capstone of the course, because the two most important continuous-time models in finance — exponential asset growth and the Black-Scholes framework — are both, at their core, differential equations.

**Step 1: An equation where the unknown is a whole function, not a number.**

Every equation you solved in algebra had a number as the unknown: solve $2x+3=7$ and you get $x=2$. A **differential equation** is a different kind of object entirely: the unknown is an entire function, and the equation tells you something about how that function's rate of change relates to the function itself (and possibly to time). Solving it means finding a function $y(t)$ — not a single number — that makes the stated relationship true everywhere it's supposed to hold.

**Step 2: The general notation, once the idea is in place.**

With that framing, the notation is just a compact way to state the relationship. An **ordinary differential equation (ODE)** looks like:

$$\frac{dy}{dt} = f(t, y)$$

which says "the rate of change of $y$ depends, in this specified way, on $t$ and/or on $y$ itself." "Solving" the equation means finding $y(t)$ — an explicit function of $t$ — that makes this relationship hold for all $t$ in some range.

**Step 3: The single most important example — a balance that grows proportional to itself.**

Here's the case you'll use constantly, built from a plain-language observation first. Imagine an account where the *bigger* the balance already is, the *faster* it grows — because you're earning a return proportional to your current balance, not a fixed dollar amount per period. A very large balance earning 5% grows by far more dollars in a year than a small balance at the same 5% rate. The growth rate scales directly with the size of what's already there. That single sentence — "the rate of change is proportional to the current value" — is the entire content of the differential equation:

$$\frac{dy}{dt} = ky$$

where $k$ is the proportionality constant (a growth rate, if $k>0$; a decay rate, if $k<0$).

**Step 4: The solution, and how to check it actually works.**

The general solution to this equation is:

$$y(t) = y(0)\,e^{kt}$$

Rather than deriving this from scratch (a technique beyond this introductory lesson), let's **verify** it — plug the candidate function back into the equation and confirm both sides match, which is the core skill this lesson asks of you. Differentiate $y(t) = y(0)e^{kt}$ using the chain rule from Lesson 3 (the inner function is $kt$, with derivative $k$):

$$y'(t) = y(0)\cdot k\, e^{kt} = k\cdot\big(y(0)e^{kt}\big) = k\cdot y(t)$$

That final expression, $k\cdot y(t)$, is exactly the right-hand side of the original equation, $ky$. The two sides match, so the proposed function genuinely solves the equation. This isn't a coincidence or a lucky guess — it's *the* reason continuously-compounded growth naturally produces exponential functions. Every time you've written $S_0 e^{rt}$ for a stock price growing at a continuously-compounded rate $r$, or $e^{-rt}$ for a discount factor, you've been using the solution to this exact differential equation, even if you never wrote the ODE down explicitly.

**Step 5: Why this course asks you to verify solutions rather than derive them.**

Deriving a differential equation's solution from scratch requires specialized techniques that, for anything more complex than the two equations in this lesson, sit beyond an introductory course. What matters far more for how quants actually work day to day is the skill from Step 4: given a proposed solution, plug it and its derivative back into the equation and confirm both sides agree. You'll use this exact skill to check a solution against a more complex model in Step 8, and again, symbolically, in Problem 6.

**Step 6: Why one equation describes infinitely many curves — and how you pick the right one.**

Notice that $y(t) = Ce^{kt}$, for *any* constant $C$ whatsoever, also solves $\frac{dy}{dt}=ky$ — you can check this the same way as Step 4, since differentiating $Ce^{kt}$ gives $kCe^{kt} = k\cdot y(t)$ regardless of what $C$ is. So the equation alone describes an entire *family* of curves, not one specific curve. To identify the *one* curve relevant to your actual situation, you need an **initial condition** — a known value of $y$ at some starting time, typically $t=0$. Plugging $t=0$ into the general form gives $y(0) = Ce^{0} = C$ (since $e^0=1$), so $C = y(0)$ — which is exactly why the solution in Step 4 is written with $y(0)$ in place of a generic constant. This plays the same role as the "$+C$" that appeared with indefinite integrals in Lesson 7: an unresolved constant that real-world information — here, a known starting value — resolves.

**Step 7: A richer, second example — a quantity pulled back toward a long-run average.**

Exponential growth captures things that grow or decay without limit. But many quantities in finance — interest rates, volatility levels — don't behave that way at all: they tend to wander, but keep getting pulled back toward some long-run average level. Before writing the equation, picture the mechanism in words: if the quantity is currently *above* its long-run average, something pulls it back down; if it's *below*, something pulls it back up; and the further away it is, the stronger that pull. Many interest rate and volatility models assume exactly this behavior, with a long-run average level $\mu$ and a pull strength $a>0$:

$$\frac{dy}{dt} = a(\mu - y)$$

Check that the equation matches the words: when $y > \mu$ (above the long-run level), the quantity $(\mu - y)$ is negative, so $\frac{dy}{dt} < 0$ — the quantity is pulled down, exactly as described. When $y < \mu$, $(\mu-y)$ is positive, so $\frac{dy}{dt} > 0$ — pulled up. This is the deterministic (non-random) skeleton behind mean-reverting models like the Vasicek interest-rate model or mean-reverting volatility models. The actual financial models add a random noise term on top of this deterministic pull, making them *stochastic* differential equations, well beyond this course — but the *core mechanism*, a restoring force proportional to the distance from a long-run mean, is a direct, ordinary differential equation, exactly the kind you can now recognize and reason about.

**Step 8: Solving (verifying) the mean-reversion equation.**

The solution to this equation — which you can verify using the identical technique from Step 4 — is:

$$y(t) = \mu + (y(0)-\mu)e^{-at}$$

Check the long-run behavior this predicts: as $t \to \infty$, e^{-at} \to 0$ (since $a>0$), so $y(t) \to \mu — the quantity converges to the long-run mean, exactly as the equation's structure promised in Step 7. The speed of that convergence is governed entirely by $a$: a larger $a$ means faster reversion back toward $\mu$.

**Step 9: Why this belongs at the end of a calculus-for-trading course.**

A differential equation is where every tool from this course converges. You need to recognize a derivative when you see one (Lesson 2); you often need to differentiate a proposed solution using the chain rule to check it, exactly as in Steps 4 and 8 (Lesson 3); the exponential solution forms are exactly the kinds of functions whose local behavior you approximated with Taylor series (Lesson 4); real models involve multiple interacting quantities, each following their own differential equation, echoing the multivariable structure of Lesson 5; and finding "equilibrium" or steady-state solutions — where $\frac{dy}{dt}=0$ — is a direct application of the critical-point logic from Lesson 6. Even Lesson 7 connects directly: solving $\frac{dy}{dt} = f(t)$ (with no $y$ on the right-hand side at all) is nothing more than finding the antiderivative of $f$ and applying an initial condition — differential equations and integration are, in the simplest cases, literally the same operation viewed from a different angle.

**Where this leads next.** Full option pricing theory rests on a specific partial differential equation — the Black-Scholes PDE — derived by combining a stochastic model of stock price movement with a no-arbitrage argument, then solved (using boundary conditions from the option's payoff) to produce the closed-form Black-Scholes formula. You now have every prerequisite concept — derivatives, partial derivatives, the chain rule, and the basic idea of a differential equation and its solution — needed to eventually understand how that PDE is set up and interpreted, even though fully deriving and solving it requires additional tools (stochastic calculus, Itô's lemma) that sit beyond this introductory calculus course. Consider this lesson the bridge that makes that next stage legible rather than intimidating.

## Examples

**Example 1 — Verifying a solution to exponential growth.**
Verify that $y(t) = 5e^{0.03t}$ solves the differential equation $\frac{dy}{dt} = 0.03y$, with initial condition $y(0)=5$.

Differentiate: $y'(t) = 5\cdot 0.03\, e^{0.03t} = 0.03\cdot(5e^{0.03t}) = 0.03\,y(t)$. This matches the equation exactly. Check the initial condition: $y(0) = 5e^{0} = 5$ — matches.

*Why this matters on a desk*: this is the full verification procedure you'd use to confirm that a proposed continuously-compounded growth formula genuinely represents a claimed constant growth rate — differentiate the candidate, compare to the rate you expect, and check the starting value.

**Example 2 — Continuously compounded account balance (finance scenario).**
An account earns interest continuously at a rate proportional to its current balance, with continuously-compounded rate $r=0.05$ (5%), starting with $y(0) = 10{,}000$. The governing equation is $\frac{dy}{dt} = 0.05y$. Find the balance after 10 years.

Using the known solution form $y(t) = y(0)e^{rt}$:
$$y(10) = 10{,}000\,e^{0.05(10)} = 10{,}000\,e^{0.5} \approx 10{,}000(1.6487) = 16{,}487$$

![The balance curve growing from $10,000 to about $16,487 over 10 years, bending upward as it grows](/diagrams/stage-1/calculus-for-trading/08-exponential-growth.svg)

*Why this matters on a desk*: this is the differential-equation justification for why every continuous-compounding formula you've ever used ($Pe^{rt}$) is not just a convenient formula but the exact solution to "the balance grows at a rate proportional to itself" — a fact worth knowing cold rather than treating as a memorized formula.

**Example 3 — Mean reversion convergence.**
A short-term interest rate is modeled with mean-reversion equation $\frac{dr}{dt} = 0.4(0.03 - r)$, currently at $r(0) = 0.06$ (6%), reverting toward long-run level $\mu = 0.03$ (3%) with speed $a=0.4$. Using the known solution form, find $r(t)$ at $t=2$ years, and comment on the direction of movement.

$$r(t) = \mu + (r(0)-\mu)e^{-at} = 0.03 + (0.06-0.03)e^{-0.4t} = 0.03 + 0.03\,e^{-0.4t}$$
At $t=2$: $r(2) = 0.03 + 0.03\,e^{-0.8} = 0.03 + 0.03(0.4493) \approx 0.03 + 0.0135 = 0.0435$ (4.35%).

![The rate curve decaying from 6% toward the long-run level of 3%, with r(2) marked at about 4.35% on the way down](/diagrams/stage-1/calculus-for-trading/08-mean-reversion.svg)

*Why this matters on a desk*: the rate started at 6%, well above its long-run level of 3%, and after 2 years has fallen roughly halfway back toward that long-run level (to 4.35%) — exactly the qualitative behavior a mean-reversion model is built to produce, and precisely the kind of pattern rates traders expect and price into forward curves.

## Problems

**Problem 1.** Verify that $y(t) = 7e^{-0.2t}$ solves $\frac{dy}{dt} = -0.2y$ with $y(0)=7$.

**Problem 2.** For the differential equation $\frac{dy}{dt} = 0.1y$ with initial condition $y(0)=200$, find $y(t)$ explicitly, and evaluate $y(5)$.

**Problem 3.** A population/quantity $y(t)$ satisfies $\frac{dy}{dt} = -0.5y$ with $y(0) = 1000$. Find $y(t)$ and determine the time $t$ at which $y(t)$ has fallen to half its initial value (this is a "half-life" calculation — you'll need to solve $e^{-0.5t} = 0.5$ using logarithms).

**Problem 4 (finance).** A trader deposits $y(0) = 50{,}000$ into an account that compounds continuously at rate $r = 0.04$, governed by $\frac{dy}{dt} = 0.04y$. (a) Write $y(t)$ explicitly. (b) Find how many years it takes for the balance to double (solve $2 = e^{0.04t}$ using logarithms — this is the continuous-compounding analogue of the "Rule of 72").

**Problem 5 (finance).** A volatility index is modeled with mean reversion $\frac{d\sigma}{dt} = 2(0.20 - \sigma)$, currently spiked to $\sigma(0) = 0.45$ (45%), reverting toward a long-run level of 20%. (a) Write the solution $\sigma(t)$ explicitly. (b) Evaluate $\sigma(t)$ at $t=1$ (one year — treat this as a purely illustrative long horizon for a vol index, ignoring realism) and interpret how far it has reverted.

**Problem 6.** Confirm that $y(t) = \mu + (y(0)-\mu)e^{-at}$ genuinely solves $\frac{dy}{dt} = a(\mu-y)$ in general (i.e., do the verification symbolically, not for specific numbers) — differentiate the proposed solution and show it equals $a(\mu - y(t))$.

## Solutions

**Solution 1.** Differentiate: $y'(t) = 7\cdot(-0.2)e^{-0.2t} = -0.2\cdot(7e^{-0.2t}) = -0.2\,y(t)$ — matches the equation. Initial condition: $y(0) = 7e^0 = 7$ — matches. Verified.

**Solution 2.** Using the standard exponential-growth solution form $y(t) = y(0)e^{kt}$ with $k=0.1$ and $y(0)=200$:
$$y(t) = 200\,e^{0.1t}$$
At $t=5$: $y(5) = 200\,e^{0.5} \approx 200(1.6487) \approx 329.74$.

**Solution 3.** $y(t) = 1000\,e^{-0.5t}$. Set $y(t) = 500$ (half of 1000):
$$1000\,e^{-0.5t} = 500 \implies e^{-0.5t} = 0.5$$
Take the natural log of both sides: $-0.5t = \ln(0.5) = -\ln 2 \approx -0.6931$.
$$t = \frac{0.6931}{0.5} \approx 1.386$$
So the quantity falls to half its initial value at approximately $t \approx 1.386$ (time units as given in the problem).

**Solution 4.** (a) $y(t) = 50{,}000\,e^{0.04t}$.

(b) Set $y(t) = 100{,}000$ (double the initial deposit):
$$50{,}000\,e^{0.04t} = 100{,}000 \implies e^{0.04t} = 2$$
Take the natural log: $0.04t = \ln 2 \approx 0.6931$.
$$t = \frac{0.6931}{0.04} \approx 17.33 \text{ years}$$
This is the exact continuous-compounding version of the "Rule of 72" approximation (which would estimate $72/4 = 18$ years for a 4% rate) — the calculus-based answer, 17.33 years, is the precise figure the rule of thumb is approximating.

**Solution 5.** (a) Using $\sigma(t) = \mu + (\sigma(0)-\mu)e^{-at}$ with $\mu=0.20$, $a=2$, $\sigma(0)=0.45$:
$$\sigma(t) = 0.20 + (0.45-0.20)e^{-2t} = 0.20 + 0.25\,e^{-2t}$$
(b) At $t=1$: $\sigma(1) = 0.20 + 0.25\,e^{-2} = 0.20 + 0.25(0.1353) \approx 0.20+0.0338 = 0.2338$ (23.38%).

The vol index started 25 percentage points above its long-run level (45% vs. 20%) and after one (illustrative) time unit has reverted to within about 3.4 points of that long-run level — the vast majority of the reversion has already happened, consistent with a fairly fast reversion speed of $a=2$.

**Solution 6.** Let $y(t) = \mu + (y(0)-\mu)e^{-at}$. Differentiate with respect to $t$, treating $\mu$, $y(0)$, and $a$ as constants:
$$y'(t) = (y(0)-\mu)\cdot(-a)e^{-at} = -a(y(0)-\mu)e^{-at}$$
Now examine the right-hand side of the original equation, $a(\mu - y(t))$, substituting the proposed solution for $y(t)$:
$$a(\mu - y(t)) = a\Big(\mu - \big[\mu + (y(0)-\mu)e^{-at}\big]\Big) = a\Big(-(y(0)-\mu)e^{-at}\Big) = -a(y(0)-\mu)e^{-at}$$
Both sides equal $-a(y(0)-\mu)e^{-at}$, so $y'(t) = a(\mu-y(t))$ holds for all $t$ — confirming the proposed solution satisfies the differential equation in general, not just for the specific numbers used in Example 3 and Problem 5. This is the same "differentiate the candidate, compare to what the equation demands" verification technique used throughout this lesson, just carried out symbolically rather than numerically.
