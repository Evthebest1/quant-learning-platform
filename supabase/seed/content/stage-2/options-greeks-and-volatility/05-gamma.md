---
title: "Gamma: The Rate of Change of Delta"
order: 5
est_minutes: 26
---

## Theory

The last lesson ended on a specific loose end: delta is not a fixed number attached to an option — it changes as the stock price moves, because delta itself is a function of $S$. This lesson names and formalizes exactly *how fast* delta changes, which turns out to be its own important Greek: **gamma**.

### Step 1: Build the idea from a concrete, non-mathematical scenario first

Imagine you're driving a car. Your speed tells you how your position is changing — that's analogous to delta, which tells you how the option's price changes as the stock moves. But your speed itself isn't constant; it changes too, and how fast *it* changes is your acceleration. Gamma is the options equivalent of acceleration: it measures how fast delta itself is changing as the stock price moves.

Concretely: suppose a call has a delta of $0.50$ when the stock is at $S=100$. If the stock rises to $S=101$ and the delta becomes $0.53$, then over that 1 move, delta increased by $0.03$. That $0.03$ change per \$1 move in the stock is (approximately) the option's gamma at that point.

### Step 2: The formal definition

Gamma is the second partial derivative of the option price with respect to the stock price — equivalently, the first derivative of delta with respect to the stock price:

$$\Gamma = \frac{\partial \Delta}{\partial S} = \frac{\partial^2 V}{\partial S^2}$$

This is exactly the calculus relationship you'd expect if you think of delta as a "slope" and gamma as "how the slope itself is changing" — the same relationship as velocity and acceleration, or as a function and its second derivative, both of which you've already worked with in this course's calculus module. The only new content here is the options-specific meaning we attach to it.

### Step 3: Work out the sign — is gamma ever negative for a plain long option?

Reasoning through this rather than just stating it: as the stock rises, a call's delta must rise too (moving from near $0$ when deep OTM toward near $1$ when deep ITM, as we established in Lesson 4) — delta and stock price move in the *same* direction. A quantity that always increases as its input increases has a positive derivative. So for a **long call**, gamma is always positive. The identical reasoning applies to a **long put**: as the stock falls, a put's delta moves from near $0$ toward near $-1$ — meaning delta *decreases* as the stock *decreases*, which is the same as saying delta increases as the stock increases (from $-1$ toward $0$). So a long put's gamma is also always positive.

*Why this matters:* both long calls and long puts have positive gamma. Gamma doesn't care about the direction of your view (bullish vs. bearish) — it only cares about whether you're **long or short optionality**. Being long any option (call or put) means positive gamma; being short any option means negative gamma (the seller's payoff is the mirror image, so the seller's delta changes at exactly the opposite rate). This is a genuinely important distinction from delta, which does flip sign between calls and puts — gamma does not.

### Step 4: Work out where gamma is largest

Think again about the shape of delta as a function of $S$: it starts near $0$ (deep OTM), rises through the middle, and flattens out near $1$ (deep ITM) for a call. Delta changes *slowly* out at the flat extremes (a \$1 move barely nudges an already-near-zero or already-near-one delta) and changes *fastest* right around the strike, where delta is transitioning most rapidly from "unlikely to matter" to "likely to matter." Since gamma measures exactly that rate of change, **gamma is largest for at-the-money options, and shrinks toward zero for options that are deep in- or out-of-the-money.**

![Gamma plotted against stock price: a single hump centered on the strike, near zero on both sides](/diagrams/stage-2/options-greeks-and-volatility/05-gamma-vs-spot.svg)

There's a second important pattern: gamma also grows as expiration approaches, for at-the-money options specifically. Intuitively, with very little time left, even a small stock move can flip an option from "almost certainly worthless" to "almost certainly valuable" (or vice versa) — the delta has to swing hard and fast near the strike as the last bit of uncertainty resolves. This is why **short-dated, at-the-money options have the highest gamma of all** — and why traders describe the days just before expiration as a period of intense "gamma risk" for anyone short options near the money.

![Gamma plotted against stock price for two times to expiration: the 60-day curve is a wide, low hump, the 5-day curve is a narrow, tall spike centered on the same strike](/diagrams/stage-2/options-greeks-and-volatility/05-gamma-vs-time-to-expiry.svg)

### Step 5: Why gamma matters — the limits of a delta hedge, made precise

Recall from Lesson 4 that a delta hedge only stays neutral for small moves, and drifts out of balance as the stock moves further, requiring rebalancing. Gamma is precisely the number that tells you **how badly and how quickly a delta hedge will drift.** A position with high gamma needs to be rebalanced frequently and in larger size as the stock moves; a position with low gamma (deep ITM or OTM options) barely needs rebalancing at all, because its delta is nearly constant.

This connects directly to risk management in a very concrete way. Consider a market maker who is short a large number of at-the-money options (a common position, since market makers often sell options to clients). Being short options means negative gamma, which has an uncomfortable implication: as the stock rises, their (negative) delta becomes more negative faster and faster — meaning they need to *buy* stock to stay hedged, and they need to buy *more* of it *the further the stock has already risen.* Symmetrically, as the stock falls, they need to keep selling stock, more urgently as it falls further. In other words, **being short gamma forces you to buy high and sell low as the stock whips around** — the exact opposite of what you want to be doing, and a genuine, measurable drag on P&L that accumulates with every rebalance. This is called negative gamma bleed, and it is one of the most concrete, quantifiable risks that options desks manage on a daily basis.

The mirror image is also true and worth stating explicitly: being **long gamma** means your delta moves in your favor automatically as the stock moves — you effectively get to sell high and buy low as part of rebalancing, which is a genuine edge, but one you pay for upfront (long options cost premium, which decays via theta, the subject of the next lesson). This tension — long gamma is good for rebalancing P&L but costs you time decay, while short gamma collects time decay but costs you on rebalancing — is one of the central trade-offs of running an options book, and it's why gamma and theta are almost always discussed as a pair.

*What would go wrong if you got this backwards:* if a trader mistakenly believed gamma was symmetric in sign the same way delta is (positive for calls, negative for puts), they might think a portfolio of long calls and long puts in equal number is "gamma neutral." It is not — both contribute *positive* gamma, so the position's gamma would be roughly double a single position's, not zero. Confusing this could leave a trader dramatically under-hedged against exactly the risk they thought they'd eliminated.

## Examples

**Example 1: Watching delta accelerate near the strike.**
A stock trades at $S=100$. A call struck at $K=100$ has delta $0.52$ and gamma $0.06$. If the stock moves to $S=101$, the *new* delta is approximately the old delta plus gamma times the move: $0.52 + 0.06(1) = 0.58$. Compare this to a deep ITM call (strike $K=60$) with delta $0.95$ and gamma $0.01$: the same 1 move only nudges its delta to about $0.95+0.01=0.96$. The at-the-money option's delta moved six times as much for the identical \$1 stock move — a direct, numerical illustration of Step 4's claim that gamma peaks at-the-money.

*Why this matters on a desk:* this is exactly why traders describe ATM options as "the fastest-moving" part of an option chain in terms of hedge requirements — small stock moves force large, frequent rebalancing precisely where gamma is highest.

**Example 2: Quantifying negative gamma bleed.**
A market maker is short 50 at-the-money call contracts (100 shares each), with gamma $0.08$ per contract-share (i.e., per share of the 100 underlying each contract represents). Total position gamma (as an option holder would have it) would be $50 \times 100 \times 0.08 = 400$; since they're *short*, their position gamma is $-400$. If the stock rises by 2, their delta becomes more negative by approximately $-400 \times 2 = -800$ shares worth, meaning they must buy roughly 800 shares just to stay hedged — right after the stock has already become more expensive. If the stock then reverses and falls by \$2 back to where it started, they must now sell a similar amount back, likely at a lower price than they bought. Each round trip like this bleeds a small amount of value, which is the tangible cost of running a negative-gamma book in a choppy, range-bound market.

*Why this matters on a desk:* this is precisely why option sellers prefer calm, trending, low-realized-volatility markets, while option buyers (long gamma) benefit from choppy, high-realized-volatility markets — their rebalancing trades work in their favor instead of against them.

**Example 3: Gamma increasing as expiration nears.**
An at-the-money call with 60 days to expiration has gamma $0.04$. The "same" option (same strike, same stock price, now with only 5 days left) has gamma $0.14$. Even though nothing about the stock has changed, the shrinking time window has made the option's delta far more sensitive to small stock moves — a 1 move that used to nudge delta by $0.04$ now nudges it by $0.14$, over three times as much.

*Why this matters on a desk:* this is why the final week before expiration is often called "gamma week" on options desks — hedging books with a lot of near-the-money, near-expiry options requires much more active, careful rebalancing than a book of longer-dated options, even if the total dollar exposure looks similar on paper.

## Problems

**Problem 1.** A put option has delta $-0.40$ and gamma $0.05$. If the stock rises by \$1, estimate the new delta.

**Problem 2.** Explain why a portfolio consisting of one long call and one long put on the same stock and strike cannot have zero total gamma, even though such a combination (a straddle, from Lesson 1's problems) can be constructed to have zero total delta.

**Problem 3.** Two calls on the same stock, same expiration: Call A is deep in-the-money (delta $0.97$), Call B is at-the-money (delta $0.51$). Which one has higher gamma, and why?

**Problem 4.** A trader is short 20 put contracts (100 shares each), gamma $0.07$ per share. Is the trader's overall gamma position positive or negative? If the stock drops by \$3, approximately how much does their net delta (in shares) change, and in which direction?

**Problem 5.** A trader claims: "I'm short both calls and puts on the same underlying in equal quantity, so my gamma must be zero, just like a straddle's delta can be zero." Identify the error in this reasoning.

**Problem 6.** An at-the-money option's gamma increases sharply as expiration approaches. Using the "acceleration" analogy and the idea of delta needing to swing from near 0 (or near ±1) to a decisive extreme with very little time left, explain in your own words why this happens — specifically, why a short-dated ATM option's delta is more sensitive to a stock move than a long-dated ATM option's delta.

## Solutions

**Solution 1.** New delta $\approx -0.40 + 0.05(1) = -0.35$. (Gamma is positive for a long put, as established in Step 3, so a rising stock makes a put's delta less negative — move toward zero — which matches this result.)

**Solution 2.** Delta can be engineered to zero because a call's delta is positive and a put's delta is negative — with the right relative sizing (or, at the same strike as in a standard straddle, they partially offset by construction), the two can cancel. Gamma, however, is positive for *both* a long call and a long put (Step 3 established gamma doesn't flip sign between calls and puts the way delta does). Since both legs of a straddle contribute positive gamma, their gammas add together rather than canceling — a straddle is delta-neutral (at the strike) but has substantial positive gamma, not zero.

**Solution 3.** Call B (at-the-money) has higher gamma. Gamma peaks at-the-money because that's where delta is changing fastest as the stock moves (transitioning through the region of greatest uncertainty about the final outcome), while deep in-the-money options have deltas already close to their ceiling of $1$ and therefore barely respond to further stock moves — their delta is nearly flat, meaning gamma is close to zero.

**Solution 4.** Being short puts means negative gamma (the mirror image of being long puts, which is positive gamma) — so their overall gamma position is negative: $-20 \times 100 \times 0.07 = -140$. For a 3 drop in the stock, the change in net delta is approximately gamma $\times$ the stock move, but with the sign flipped because the position is short: their effective (short-position) gamma is $-140$, so the delta changes by approximately $-140 \times (-3) = +420$ shares — their net delta moves up by about 420 shares. In practical terms: as the stock falls, a short-put position's (already positive) delta exposure becomes even longer (more positive), meaning they'd need to sell stock to stay hedged as the price falls — exactly the "sell low" bleed pattern described in Step 5.

**Solution 5.** The error is treating gamma as if it could cancel between calls and puts the same way delta does. Delta is negative for puts and positive for calls, so being short both (in the right ratio) really can make net delta zero. But gamma for a *short* call is negative, and gamma for a *short* put is *also* negative (since long puts have positive gamma, short puts have negative gamma) — both legs push gamma in the same direction. So being short both calls and puts in equal quantity actually makes the trader's total gamma *more* negative, not zero — the opposite of the delta-neutral property they were trying to draw an analogy to.

**Solution 6.** Delta reflects (loosely) the market's assessment of how likely the option is to finish in-the-money. With a long time to expiration, a stock moving by, say, \$1 doesn't change that probability assessment much — there's still plenty of time for things to change again, so delta shifts only gradually (low gamma). But with only a day or two left, a \$1 move can be the difference between "this option is now almost certainly going to finish in-the-money" and "almost certainly not," because there's no time left for the situation to reverse. Delta has to swing hard, from somewhere near the middle toward one of its extremes (0 or 1 for a call), over a very small stock move — exactly the definition of high gamma. This is the same "acceleration" idea as before: the closer you are to the moment the uncertainty must resolve, the more abruptly the option's directional exposure (delta) has to snap toward its final, binary-like outcome.
