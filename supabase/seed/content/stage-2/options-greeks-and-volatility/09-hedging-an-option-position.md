---
title: "Hedging an Option Position"
order: 9
est_minutes: 30
---

## Theory

This final lesson doesn't introduce a new concept so much as it assembles everything from Lessons 4 through 8 into the actual, repeated, day-to-day workflow that gives options market-making its shape: **hedging**. We'll build it step by step, starting from the simplest possible hedge and adding complexity only once the previous layer is solid.

### Step 1: Why hedge at all? The market maker's actual business model

Start with a basic question: why would anyone sell an option, given that (as Lesson 1 established) a short option position has capped gains and potentially large losses? The answer is that most professional option sellers — market makers, dealer desks — don't intend to simply hold that directional risk and hope the stock cooperates. Their business is providing liquidity: quoting prices so that clients can buy or sell options whenever they want, and earning a small, consistent profit from the bid-ask spread on each trade. To make that business viable, they need to **strip out the directional risk** of each option they trade, so that a random stock move doesn't wipe out the thin margin they earn from spreads. Hedging is how they do that.

*Why this matters:* this reframes everything you've learned about Greeks. They aren't abstract sensitivities for their own sake — they are literally the risk-management toolkit that makes options market-making a repeatable business rather than a series of one-off directional bets.

### Step 2: The simplest hedge — delta hedging, revisited

You already built the core idea in Lesson 4: if you're short a call with delta $0.60$, you can offset the resulting stock-price sensitivity by buying $60$ shares per contract (delta $\times$ 100 shares). Let's now walk through what happens *over time*, not just at a single instant, because that's the part that makes hedging a genuine, ongoing activity rather than a one-time trade.

**Step 2a: set up the initial hedge.** A market maker sells one call contract, delta $0.60$, and buys 60 shares to be delta-neutral at that moment.

**Step 2b: the stock moves, and delta changes.** Suppose the stock rises, and the call's delta increases to $0.68$ (recall from Lesson 5 that delta moves in response to a stock price change, at a rate given by gamma). The market maker's short call position is now more sensitive to the stock than before, but their stock hedge (still 60 shares) hasn't changed. They are no longer delta-neutral — they now need $68$ shares to match the new delta, so they must buy $8$ more shares to re-hedge.

**Step 2c: rebalance, and repeat.** This buy-more-as-it-rises (or sell-more-as-it-falls) pattern is exactly the negative-gamma bleed described in Lesson 5, Step 5 — the market maker, being short the option (short gamma), is forced to trade in the direction the stock just moved, which is a genuine, repeated cost embedded in running a short-options book. This is why delta hedging isn't a single trade at inception — it's a continuous process of monitoring the position's current delta and adjusting the stock hedge to match, repeated as often as the desk's risk tolerance and transaction costs allow (in practice, ranging from many times a day for very active books to once a day for calmer ones).

*What would go wrong if you got this backwards:* a beginner might think "I hedged it once, so I'm safe." But because delta is a moving target (per Lesson 4's closing point, formalized by gamma in Lesson 5), a static hedge decays in accuracy the moment the stock moves away from the level at which the hedge was set. Treating delta hedging as a one-time task rather than an ongoing process is one of the most consequential misunderstandings a new options trader can carry into practice.

### Step 3: Delta hedging isn't free — quantify the trade-off explicitly

Rebalancing a delta hedge means buying and selling stock repeatedly, and every trade incurs some transaction cost (commissions, bid-ask spread on the stock itself, market impact for large size). There's also the P&L consequence from Lesson 5: a short-gamma position forces you to buy after the stock has risen and sell after it's fallen — a structural, built-in tendency to trade unfavorably relative to the recent move, distinct from explicit transaction costs but just as real a drag on P&L.

Against this cost sits the compensation the option seller is receiving: the premium collected upfront, which (via theta, from Lesson 6) decays in the seller's favor every day that passes. The entire economic logic of running a short-options, delta-hedged book comes down to a race between these two forces:

$$\text{Theta collected (time decay, working in the seller's favor)} \quad \text{vs.} \quad \text{Gamma cost (rebalancing losses, working against the seller)}$$

If the stock moves around less than what the option's implied volatility priced in (i.e., **realized volatility comes in below implied volatility**), the seller's rebalancing losses are smaller than the theta they collect, and the position profits. If the stock moves around *more* than implied volatility suggested (realized volatility exceeds implied), rebalancing losses can exceed the theta collected, and the position loses money — even though the seller was "right" that the stock would end up somewhere manageable, and even without ever taking a directional view at all. This realized-vs-implied volatility comparison is, in a very real sense, *the* central bet embedded in every delta-hedged option position, long or short — a genuinely important synthesis of nearly every idea covered in this module.

### Step 4: Beyond delta — hedging gamma and vega too

Delta hedging with stock neutralizes first-order directional risk, but stock has zero gamma and zero vega of its own (a share of stock's price is, trivially, always exactly one-to-one with itself, with no convexity and no dependence on volatility) — so **stock alone can never hedge gamma or vega exposure.** To offset those, a desk needs *other options*, not just shares.

**Gamma hedging, concretely:** suppose a desk is short a large number of at-the-money calls, giving them negative gamma. To neutralize that gamma, they can buy a smaller quantity of a different, often longer-dated or different-strike option that has positive gamma of its own — sized so that the bought option's gamma offsets the sold options' gamma. Once gamma is neutralized this way, the position's delta will change much more slowly as the stock moves, meaning far less frequent (and far less costly) rebalancing is needed to stay delta-hedged going forward.

**Vega hedging, concretely:** similarly, if a desk's book has accumulated unwanted vega exposure (say, from having sold a large volume of options at one particular expiration), they can buy or sell options at a different expiration to bring net vega back toward zero, without necessarily disturbing their carefully-managed delta and gamma numbers, provided the added options are chosen and sized carefully.

*Why this matters:* real options books run by professional desks are managed as a portfolio problem across *all* the Greeks simultaneously — delta, gamma, theta, vega (and, for very long-dated positions, rho) — with target ranges or hard limits set for each one, not just delta. Achieving a target for one Greek (say, delta) using the "cheapest available" instrument (stock, for delta) while managing the others with a different set of instruments (other options, for gamma and vega) is the practical, everyday craft of running an options book, and it's the natural culmination of everything from Lessons 4 through 8: you cannot even *have* this conversation without first understanding what each Greek measures, how it behaves across strikes and time (including gamma and vega's opposite relationships with time-to-expiration, from Lesson 6), and how the volatility surface (Lessons 7–8) determines the actual inputs being hedged against.

### Step 5: Hedging isn't free of model risk either

One last, important caveat: every hedge described above is computed using Greeks, and every Greek is computed using a model (Black-Scholes, or more sophisticated variants) with its own assumptions (Lesson 3, Step 5). If the model's assumptions are wrong in some way that matters — for instance, if a stock is prone to sudden jumps that the continuous-price-path assumption doesn't capture — a hedge that looks perfect on paper (computed Greeks summing to zero) can still lose money in reality, because the actual price behavior didn't match what those Greeks assumed. This is why desks supplement Greek-based hedging with **stress testing** (asking "what happens to my P&L if the stock jumps 15% overnight, or if implied volatility across the whole surface spikes by 10 points?") rather than relying on Greeks alone, which are fundamentally *local* measures (accurate for small moves, per the Taylor expansion in Lesson 6) and can understate risk from large, sudden moves. Keeping this limitation in mind is the mark of a mature understanding of hedging — Greeks are an essential, indispensable tool, but they are an approximation of risk, not a guarantee against it.

## Examples

**Example 1: A full delta-hedging cycle, with numbers.**
A market maker sells 10 call contracts (100 shares each), initial delta $0.50$ each, stock at $S=100$. They buy $10 \times 100 \times 0.50 = 500$ shares to hedge. The stock rises to $S=103$; the calls' delta rises to $0.61$ (gamma made this jump larger than a purely linear estimate would suggest, since the stock moved several dollars, not just one). New required hedge: $10 \times 100 \times 0.61 = 610$ shares. The market maker buys $610 - 500 = 110$ more shares at the now-higher price of $103$. If the stock then falls back to $S=100$ the next day, delta falls back to about $0.50$, requiring only $500$ shares again — the market maker must now sell the $110$ shares they just bought at $103$, likely at a lower price. This round trip (buy at 103, sell lower) is the concrete cash cost of negative gamma bleed described abstractly in Step 3.

*Why this matters on a desk:* this exact pattern, repeated across thousands of positions and multiple times a day, is why "gamma P&L" is tracked as its own line item on a market-making desk's daily P&L report, separate from the theta collected over the same period.

**Example 2: Comparing realized vs. implied volatility outcomes.**
A trader sells a one-month at-the-money straddle (a short call and short put at the same strike, recall Lesson 1, Problem 5) when implied volatility is 25%, and delta-hedges it daily. If the stock's actual realized volatility over the following month turns out to be only 18% (the stock moved around less than the option prices had assumed), the trader's rebalancing costs from delta hedging turn out smaller than the theta they collected — the position is profitable overall, purely from having sold volatility "too rich" relative to what actually happened. If instead realized volatility comes in at 35% (the stock was choppier than expected), the rebalancing losses from constantly buying high and selling low would likely exceed the theta collected, and the position loses money, even though the trader never took an explicit directional view on the stock at all.

*Why this matters on a desk:* this is precisely why volatility trading desks describe their core activity as "trading realized versus implied volatility" — a genuinely distinct kind of bet from simply guessing whether a stock goes up or down, and one that only makes sense once you've internalized theta and gamma as opposing forces in a delta-hedged position.

**Example 3: Adding a gamma hedge to reduce rebalancing frequency.**
A desk is short a large book of one-week, at-the-money options (very high gamma, per Lesson 5, Step 4) and finds it needs to rebalance its delta hedge many times per day, incurring meaningful transaction costs each time. They buy a smaller quantity of longer-dated (six-month), similarly-struck calls, which have lower gamma per contract but are sized up in quantity to offset the short book's total gamma. After this gamma hedge is in place, the combined position's delta changes much more slowly as the stock moves, and the desk finds it only needs to rebalance its stock hedge once or twice a day instead of continuously — a direct, practical reduction in transaction costs, achieved by using other options (not stock) to manage a Greek that stock alone cannot touch.

*Why this matters on a desk:* this illustrates the layered nature of professional hedging: stock is cheap and simple but can only address delta; other options are more complex to source and manage but are the only tool available for gamma and vega — and a well-run book uses each tool for the job it's actually suited to.

## Problems

**Problem 1.** A market maker is short 5 put contracts (100 shares each), delta $-0.35$ each. What stock position (buy or sell how many shares) makes them delta-neutral?

**Problem 2.** The stock in Problem 1 then falls, and the puts' delta becomes $-0.48$ each. What rebalancing trade (buy or sell how many shares) is now required to restore delta-neutrality? Is this trade consistent with the "short gamma forces you to trade unfavorably" pattern described in Step 2 — explain why or why not.

**Problem 3.** A trader delta-hedges a short straddle daily for one month. At the end of the month, realized volatility over that period turns out to have been noticeably lower than the implied volatility at which the straddle was sold. Without doing any arithmetic, state whether the position most likely showed a profit or a loss, and explain your reasoning using the theta-versus-gamma framework from Step 3.

**Problem 4.** Explain why a desk cannot use shares of stock to hedge away unwanted vega exposure, connecting your answer to what vega actually measures and what a share of stock's price depends on.

**Problem 5.** A risk manager reviews a book and finds it is delta-neutral and gamma-neutral, and concludes the book has no meaningful risk left. Identify at least one gap in this conclusion, drawing on ideas from this lesson and Lesson 6.

**Problem 6.** A trader argues: "If I perfectly delta-hedge continuously, with zero transaction costs, and the stock's actual behavior perfectly matches the model's assumptions, then my P&L from a short option position should be exactly zero, no better and no worse, regardless of what happens to the stock." Explain whether this claim is roughly consistent with the theta-versus-gamma framework, and under what condition (stated in Step 3) the trader would end up with a profit or a loss instead of exactly zero.

## Solutions

**Solution 1.** Short 5 put contracts, delta $-0.35$ each: total delta exposure $= 5 \times 100 \times (-0.35) = -175$, but since they are *short* the puts, their actual exposure is the negative of that: $-1 \times (-175) = +175$ (being short a negative-delta instrument gives positive delta exposure, exactly as reasoned in Lesson 4, Solution 2). To hedge $+175$ of delta exposure, the market maker should sell 175 shares of stock.

**Solution 2.** New delta exposure: puts now have delta $-0.48$ each, so being short gives exposure of $5\times100\times0.48=240$ (positive, same reasoning as above). Previously they were hedged against $+175$ by being short 175 shares; now they need to be short 240 shares, so they must sell an additional $240-175=65$ shares. Since the stock has fallen, and this rebalance requires selling more stock at the now-lower price, this is indeed the unfavorable "sell low" pattern from Step 2 — the market maker, having been short puts (short gamma, since being short any option gives negative gamma per Lesson 5), is forced to sell into a falling market, exactly the behavior negative gamma bleed predicts.

**Solution 3.** The position most likely showed a profit. In the theta-versus-gamma race, the seller of the straddle collects theta throughout the month (working in their favor) while incurring rebalancing costs proportional to how much the stock actually moved around (gamma cost, working against them). Since realized volatility (actual stock movement) came in lower than the implied volatility priced into the straddle at the time of sale, the rebalancing costs were smaller than what the option's price had assumed they'd need to be — meaning the theta collected likely exceeded the gamma-driven rebalancing losses, producing a net profit.

**Solution 4.** Vega measures sensitivity to a change in the *volatility* input used to price an option — but a share of stock's value depends only on its own price, with no dependence on any volatility assumption at all (a share is worth exactly its current price, full stop, regardless of how the market expects it to behave going forward). Since stock has no vega of its own to offset another position's vega, holding more or fewer shares can never change a portfolio's net vega — only other options, whose prices do depend on volatility via the Black-Scholes formula (per Lesson 6, Step 2), can be used to add or subtract vega exposure.

**Solution 5.** Being delta- and gamma-neutral says nothing about the book's theta or vega exposure — a book could easily be flat on both delta and gamma while still carrying substantial vega risk (e.g., large exposure to a shift in the overall level of implied volatility) or theta exposure, both of which represent real, sizable P&L risk untouched by a delta/gamma-only hedge. Additionally (from Lesson 8), being flat on the "overall" Greeks computed from a simplified, single-volatility view says nothing about skew risk — a shift in the relative pricing between different strikes could still hurt the book even if its aggregate delta and gamma are flat. A thorough risk review needs to check vega, theta, and skew exposure explicitly, not infer their absence from delta and gamma alone.

**Solution 6.** The claim is roughly consistent with the theta-versus-gamma framework only under one very specific condition: that realized volatility over the life of the option turns out to exactly equal the implied volatility at which the option was priced (and hedged) — in that special case, the theta collected and the gamma-driven rebalancing costs are designed, by the mathematics of the model, to offset each other exactly, leaving zero net P&L from the hedged position (a well-known theoretical result, though the full derivation is beyond this lesson). If realized volatility comes in *below* implied volatility (as in Example 2 and Problem 3), the theta collected exceeds the rebalancing cost, producing a profit for the seller. If realized volatility comes in *above* implied volatility, rebalancing costs exceed theta collected, producing a loss. So the trader's claim of "exactly zero regardless of what happens" is too strong — it's only exactly zero in the knife-edge case where realized volatility matches implied volatility precisely; any deviation between the two, in either direction, produces a real profit or loss for the delta-hedged position.
