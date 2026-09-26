---
title: "Delta: Sensitivity to the Underlying"
order: 4
est_minutes: 28
---

## Theory

Black-Scholes gives us a formula for an option's price. But on a trading desk, the far more common question isn't "what is this option worth right now" — it's "how much will this option's price change if the stock moves by a dollar?" That question has a specific, named answer, and it's the first of the "Greeks" — a family of sensitivity measures that describe how an option's price reacts to changes in each of the Black-Scholes inputs. This lesson covers the most important one: **delta**.

### Step 1: Define delta in plain language, before any formula

**Delta** measures how much an option's price is expected to change when the underlying stock price moves by \$1, holding everything else (time, volatility, rates) fixed. If a call option has a delta of $0.60$, that means: if the stock goes up by 1, the option's price should go up by roughly 0.60. If the stock drops by 1, the option's price should drop by roughly \$0.60.

Formally, delta is the first partial derivative of the option price with respect to the stock price:

$$\Delta = \frac{\partial V}{\partial S}$$

where $V$ is the option's value (either $C$ for a call or $P$ for a put). If you've done calculus, this is exactly what you'd expect a "sensitivity" to mean — the slope of the option's price, plotted against the stock price, at the current point. Everything else in this lesson is about building intuition for *why* that slope behaves the way it does for options specifically.

### Step 2: Work out the sign and range for a call, one boundary at a time

Rather than stating "a call's delta is between 0 and 1" and moving on, let's derive it by reasoning through the extremes.

**Extreme 1: a call that's deep out-of-the-money.** Imagine a call with strike $K=200$ on a stock trading at $S=50$. This option is essentially worthless and, more importantly, a 1 move in the stock (say from $50$ to $51$) does almost nothing to change the odds that the stock will somehow reach $200$ before expiration. If the option's price barely reacts to a 1 stock move, its delta is close to $0$.

**Extreme 2: a call that's deep in-the-money.** Now imagine a call with strike $K=10$ on that same $50$ stock. This option is so far in-the-money that it will almost certainly be exercised, and at this point it behaves almost exactly like owning the stock itself — a 1 rise in the stock translates into essentially a 1 rise in the option's value, because the "will it finish above the strike" question is already answered with near-certainty. Delta here is close to $1$.

**In between: at-the-money.** Right around $S=K$, the outcome is genuinely uncertain, and delta sits somewhere in the middle — often close to $0.50$ for a standard at-the-money call, though not exactly (we'll see the precise value below).

Putting the three together: a call's delta ranges continuously from $0$ (deep OTM) to $1$ (deep ITM), passing through roughly the middle as the option crosses from OTM to ITM. *Why this matters:* this immediately tells you that delta is not just an abstract derivative — you can estimate it by eye just from knowing how far in- or out-of-the-money an option is, which is a fast sanity check every trader uses.

### Step 3: Do the same reasoning for a put

A put's value moves in the *opposite* direction from the stock (the put becomes more valuable as the stock falls), so its delta must be negative. Running the same two extremes:

- Deep out-of-the-money put (stock far above strike): barely reacts to a \$1 stock move, delta near $0$.
- Deep in-the-money put (stock far below strike): behaves almost like a short stock position — a \$1 rise in the stock costs the put almost exactly 1 in value — delta near $-1$.

So a put's delta ranges from $-1$ (deep ITM) to $0$ (deep OTM). The picture below plots both S-shaped curves against the stock price:

![Delta plotted against stock price: the call's curve rises smoothly from 0 to 1, the put's from -1 to 0, both centered near the strike](/diagrams/stage-2/options-greeks-and-volatility/04-delta-vs-spot.svg)

A useful, exact relationship ties the two together: for a call and put with the same strike and expiration, $\Delta_{\text{call}} - \Delta_{\text{put}} = 1$ (this follows directly from put-call parity). So if you know a call's delta is $0.60$, the corresponding put's delta must be $0.60 - 1 = -0.40$, no separate calculation needed.

### Step 4: The formal expression, and why $N(d_1)$ reappears

Recall from Lesson 3 that the Black-Scholes call price is $C = S\,N(d_1) - Ke^{-rT}N(d_2)$. If you take the derivative of $C$ with respect to $S$ (a calculation that looks intimidating because $d_1$ and $d_2$ both depend on $S$, but simplifies beautifully because the extra terms from differentiating $N(d_1)$ and $N(d_2)$ exactly cancel each other out), you get a remarkably clean result:

$$\Delta_{\text{call}} = N(d_1), \qquad \Delta_{\text{put}} = N(d_1) - 1$$

This is why we flagged $N(d_1)$ as special back in Lesson 3: it isn't just a piece of arithmetic inside the pricing formula, it *is* the delta. Since $N(\cdot)$ is a cumulative probability, it's always between $0$ and $1$ by construction — which is exactly the range we derived by pure reasoning in Step 2, now confirmed by the formula. Similarly, $N(d_1)-1$ is always between $-1$ and $0$, matching Step 3.

*A caution on interpretation:* it's tempting (and common, even among practitioners) to read $N(d_1)$ as literally "the probability the option finishes in-the-money." That's actually closer to what $N(d_2)$ represents (with the same "risk-neutral" caveat mentioned in Lesson 3). $N(d_1)$ is a related but distinct quantity — a probability-like measure specifically weighted for the stock-price term. In casual desk conversation, delta is very often described loosely as "roughly the probability of finishing in-the-money," and this is a useful rule of thumb — just know it's an approximation, not an exact identity.

### Step 5: Why traders care about delta — the hedge ratio interpretation

Here's the reason delta matters more than any other single number on an options desk: **delta tells you how many shares of stock you'd need to hold to offset the option's price sensitivity.** If you're short one call option with delta $0.60$ (meaning you'd lose $0.60$ per 1 stock increase), you can neutralize that stock-price risk by simultaneously buying $60$ shares of stock (since one option contract typically covers 100 shares, $0.60 \times 100 = 60$). If the stock ticks up by 1, you lose $0.60$ on the short call but gain $0.60$ on the shares you hold — the two offset, and your combined position is, for small moves, insensitive to the stock price. This is called being **delta-neutral**, and it's the foundational technique behind how market makers manage risk: they don't try to predict direction, they hedge it away and profit from other sources (like the bid-ask spread, or other Greeks we'll cover soon).

*What would go wrong if you got this backwards:* if you mistakenly treated a call's delta as, say, "the amount of stock exposure equivalent to owning the option outright" without the sign convention for puts, you'd hedge a short put position by *selling* stock instead of buying it — doubling your directional risk instead of neutralizing it. Getting the sign and magnitude of delta right isn't a detail; it's the difference between being hedged and being badly exposed.

## Examples

**Example 1: Reading delta off a quote.**
A trader sees a call option quoted with delta $0.35$. This tells them two things at once: first, a 1 move in the stock should move this option's price by about 0.35; second, this option is out-of-the-money (delta well below $0.50$), and very roughly, the market is pricing in something like a 35% chance it finishes in-the-money (using the loose interpretation from Step 4). If the stock is at $S=98$ and the option is struck at $K=105$, this all makes sense together — moderately OTM, moderate delta.

*Why this matters on a desk:* traders often refer to options by their delta rather than their strike — "the 25-delta put" is a completely standard way to describe an option, especially when comparing options across different stocks with very different price levels, where comparing raw strikes wouldn't mean much.

**Example 2: Constructing a delta-neutral hedge.**
A market maker sells 20 call option contracts (each covering 100 shares), and the calls have a delta of $0.45$. Total delta exposure from the short calls: $-20 \times 100 \times 0.45 = -900$ (negative because they're short calls, which lose value... wait, short calls *gain* value when the stock falls, so being short calls means the position's value moves *opposite* to a long call — its net delta exposure is $-900$, meaning the position loses 900 for every 1 the stock rises). To hedge, the market maker buys $900$ shares of stock. Now a 1 stock increase: the short calls lose about 900 in value ($20 \times 100 \times 0.45$), but the $900$ shares gain exactly $900$ — net effect approximately zero.

*Why this matters on a desk:* this is literally what a market-making operation does dozens of times a day, at scale, across thousands of option positions, using automated systems that continuously recompute aggregate delta and rebalance the stock hedge.

**Example 3: Delta as a rough probability, sanity-checked against extremes.**
Two calls on the same stock, same expiration: one struck deep in-the-money with delta $0.92$, one struck deep out-of-the-money with delta $0.08$. These numbers alone tell an experienced trader, without looking at strikes at all, that the first option is almost certain to be exercised and the second almost certainly won't be — consistent with the boundary reasoning in Step 2. If someone showed you a delta of $1.15$ or $-1.30$, you'd immediately know it was an error (perhaps a stale quote or a data feed bug), because those values fall outside the mathematically required $[-1, 1]$ range.

## Problems

**Problem 1.** A put option has delta $-0.28$. What is the delta of the call with the same strike and expiration? Is this call more likely ITM or OTM, roughly speaking?

**Problem 2.** You are short 10 put option contracts (100 shares each) with delta $-0.40$ each. What is your net delta exposure, and what stock trade (buy or sell how many shares) would make you approximately delta-neutral?

**Problem 3.** A deep in-the-money put has delta $-0.95$. Explain in words (no calculation needed) why this makes sense, using the "behaves like a stock position" reasoning from the Theory section.

**Problem 4.** Using $d_1 = 0.30$, compute the call delta and the put delta. (You may use $N(0.30) \approx 0.6179$.)

**Problem 5.** A trader holds 5 long call contracts, delta $0.55$ each, and 3 long put contracts (different strike, same underlying), delta $-0.20$ each. Find the position's total net delta (in shares) and describe, in words, what stock trade would flatten it.

**Problem 6.** Explain why it would be a mistake to assume delta stays constant as the stock price moves — i.e., why a hedge that is delta-neutral today might not remain delta-neutral tomorrow even if you do nothing. (You do not need to name the next lesson's topic explicitly, just reason about what must be true if delta itself is a function of $S$.)

## Solutions

**Solution 1.** Using $\Delta_{\text{call}} - \Delta_{\text{put}} = 1$: $\Delta_{\text{call}} = 1 + (-0.28) = 0.72$. A delta of $0.72$ is well above $0.50$, so this call is comfortably in-the-money (loosely, a fairly high chance of finishing ITM).

**Solution 2.** Being short puts means the position gains when the stock falls and loses when the stock rises (opposite of being long a put). Net delta from the position: short 10 contracts of delta $-0.40$ each $= -10 \times 100 \times (-0.40) = +400$ (short a negative-delta instrument yields positive delta exposure — the position behaves like being long 400 "shares" of exposure). To hedge, sell 400 shares of stock, which would offset that exposure and bring net delta to approximately zero.

**Solution 3.** A deep in-the-money put means the stock is trading well below the strike, and it's very likely to stay that way — the put will almost certainly be exercised. In that regime, the put behaves almost exactly like a short stock position: a \$1 rise in the stock costs the put holder almost exactly 1 in value, matching what a 1 rise would cost someone short the stock outright. Since being short stock has a "delta" of $-1$ per share by definition, an option that behaves just like short stock should have a delta close to $-1$, which is exactly what we're told.

**Solution 4.** $\Delta_{\text{call}} = N(d_1) = N(0.30) \approx 0.6179$. $\Delta_{\text{put}} = N(d_1) - 1 = 0.6179 - 1 = -0.3821$.

**Solution 5.** Calls: $5 \times 100 \times 0.55 = 275$. Puts (long): $3 \times 100 \times (-0.20) = -60$. Total net delta $= 275 + (-60) = 215$. This position behaves like being long 215 shares of stock. To flatten it, sell 215 shares of stock — that would bring the combined delta of stock plus options to approximately zero.

**Solution 6.** Delta is itself a function of the stock price (it equals $N(d_1)$, and $d_1$ depends on $S$), not a fixed constant attached to an option. As the stock price moves, $d_1$ changes, and so does $N(d_1)$ — meaning the option's delta changes too. So a hedge built by matching today's delta with an offsetting stock position is only exactly neutral at today's stock price; the moment the stock moves even slightly, the option's delta shifts to a new value, while the stock hedge (a fixed number of shares) doesn't automatically adjust. The hedge therefore drifts out of balance and needs to be rebalanced — which is precisely why delta hedging in practice is a continuous, repeated process rather than a one-time trade, and why the *rate* at which delta itself changes is important enough to deserve its own name and its own lesson.
