---
title: "Arbitrage: Free Money and Why It Disappears"
order: 2
est_minutes: 25
---

## Theory

In Lesson 1 we said the Law of One Price is enforced by traders doing something called "arbitrage." Now let's actually define that word carefully, because in casual conversation people use "arbitrage" loosely to mean "a really good trade" — but on a desk it means something very specific and much stronger.

**Step 1: the plain-English definition.**

An **arbitrage** is a trade (or set of simultaneous trades) that: costs you nothing to set up (or actually pays you money upfront), and can *never* lose money in the future, no matter what happens — and has at least some chance of making you money. In other words: no risk, no cost, only possible upside. That's a remarkably strong claim, and that strength is exactly the point.

Think about how different this is from a normal "good trade." A normal good trade — say, buying a stock you believe is undervalued — still involves risk. You could be wrong. The stock could fall. An arbitrage has none of that: it's not a bet on your opinion about the future, it's a mechanical, guaranteed lock, built entirely from prices that already exist today.

**Step 2: why arbitrage matters enough to build a whole finance framework around it.**

If arbitrage opportunities existed and persisted, two things would follow, and both are absurd: first, anyone who found one could become infinitely rich with zero risk, simply by scaling the trade up as large as possible (borrow more, buy more, repeat). Second, prices would carry no real information, since any price could be "wrong" forever without consequence. Because neither of those things happens in real, liquid markets, we can build an entire theory of pricing on a single assumption: **genuine, risk-free, costless arbitrage opportunities do not persist.** This is called the **no-arbitrage principle**, and it is the load-bearing wall of this entire module — and of derivatives pricing generally.

**Step 3: two formal "flavors" of arbitrage.**

Arbitrage opportunities come in two shapes, and it's worth knowing the difference precisely:

- **Type 1 (money for nothing, upfront):** you receive positive cash today, and owe nothing — literally zero possibility of a future payment — afterward. Formally, you construct a portfolio with initial value $V_0 < 0$ (meaning you *receive* $-V_0 > 0$ when you set it up) whose value at every future date and in every scenario is $V_T \geq 0$.
- **Type 2 (free lottery ticket):** you pay nothing to set up the trade ($V_0 = 0$), but there's a real chance of a positive payoff later and zero chance of a negative one. Formally, $V_0 = 0$, and $V_T \geq 0$ in every scenario, with $V_T > 0$ in at least one scenario that could actually happen.

Both types are "free money" — the difference is just *when* you collect it (immediately, versus possibly later with no downside risk).

![Type 1 collects cash today with zero future obligation; Type 2 costs nothing today but has a chance of a positive payoff later](/diagrams/stage-2/no-arbitrage-and-pricing-logic/02-arbitrage-types-timeline.svg)

You'll see both types show up when we construct arbitrage trades from mispriced options and forwards later in this module.

**Step 4: walking through how to actually build an arbitrage trade.**

This is the part that trips people up, so let's go slowly with a concrete setup. Suppose you're told: "Asset $A$ is worth 50 today. A portfolio $B$, built entirely out of other assets, is guaranteed to pay exactly the same amount as $A$ at every future date and in every scenario, and $B$ costs only 47 today." Here's how you turn that fact into an actual arbitrage trade:

**Step 4a — identify the cheap side and the expensive side.** $B$ costs 47, $A$ costs 50. $B$ is cheap relative to $A$ (same future payoff, lower price today).

**Step 4b — buy the cheap side, sell (short) the expensive side.** Buy portfolio $B$ for 47. Simultaneously, short-sell asset $A$: this means borrowing asset $A$ from someone who owns it, selling it immediately for 50, and promising to return an identical asset later. You receive 50 in cash from this sale.

**Step 4c — net the cash flows today.** You spent 47 on $B$ and received 50 from shorting $A$. Net cash today: $50 - 47 = 3$, which goes straight into your pocket, right now.

**Step 4d — check what happens later.** At the future date, portfolio $B$ pays out exactly what $A$ would have paid out (that was the given condition). You use that payout to buy back an identical asset to $A$ and return it to whoever you borrowed it from, closing out your short position. Since $B$'s payout exactly matches what you owe, this step costs you nothing extra and leaves no future obligation.

**Step 4e — conclude.** You made 3 today, and you owe nothing, ever, regardless of what happens to the price of $A$ or $B$ in the meantime. That's a genuine arbitrage.

**Step 5: why this can't last (and why that's actually good news for pricing).**

Once you see this trade, so does everyone else with access to the same markets. Every trader who does this trade buys $B$ (pushing its price up from 47) and sells $A$ (pushing its price down from 50). This keeps happening — mechanically, without anyone needing to agree on an "opinion" about the future — until the prices meet somewhere in the middle and the 3 of riskless profit disappears. This is *precisely* the mechanism from Lesson 1 that enforces the Law of One Price. Arbitrage isn't a separate topic from the Law of One Price — it's the enforcement engine for it.

**Step 6: what would go wrong if you priced things ignoring this?**

If you built a pricing model that allowed for a persistent, exploitable arbitrage, that model would be self-destructing: as soon as real traders found the arbitrage, they'd trade it away, and the model's predicted price would stop matching reality. That's why, throughout this course, whenever we derive a pricing formula (for a forward, an option via put-call parity, a bond via discounting), the derivation always follows the same shape as the example above: assume the formula is wrong, construct the specific arbitrage trade that would exploit the gap, and show it produces free money — which then justifies saying the gap "shouldn't exist," meaning the formula must hold.

**Step 7: real market frictions — the honest caveat.**

In practice, true, zero-cost, zero-risk arbitrage is rare and usually small and short-lived, because sophisticated traders and automated systems are constantly hunting for it. What you'll actually see on a desk is closer to "near-arbitrage": a genuine mispricing that is profitable *after* accounting for transaction costs, the cost of borrowing to short, margin requirements, and execution risk (prices can move in the few seconds it takes to place two trades instead of one instantaneous trade). None of that changes the theory — it just means the "no-arbitrage price" from a formula is really a target that real prices sit very close to, with small gaps explained by these frictions rather than by the theory being wrong.

**Step 8: one more subtlety — arbitrage vs. just "a good deal."**

Don't confuse arbitrage with buying something because you think it will go up. If you buy a stock because you believe it's undervalued, you are taking on risk — you could be wrong, and you could lose money. That is *speculation*, not arbitrage, no matter how confident you are. The defining feature of arbitrage is that it requires **no view about the future at all** — it works whether the market goes up, down, or sideways, because the two sides of the trade are mathematically guaranteed to cancel out. Keeping this distinction sharp will save you from misusing the word "arbitrage" for the rest of your trading career.

## Examples

**Example 1: the textbook two-market arbitrage.**

Gold trades for 1,950 per ounce on Market 1 and 1,956 per ounce on Market 2 (same product, same delivery terms, same everything, ignoring the tiny cost of physically or contractually settling the trade). A trader buys 100 ounces on Market 1 for 195,000 and simultaneously sells 100 ounces on Market 2 for 195,600.

![Buying gold at \$1,950 and simultaneously selling it at \$1,956 locks in a \$6 profit per ounce with no future risk](/diagrams/stage-2/no-arbitrage-and-pricing-logic/03-two-market-arbitrage.svg)

*Why this matters on a desk:* net profit is 600, locked in immediately, with the buy and sell offsetting each other completely — the trader is never exposed to gold's price moving up or down afterward, since they're flat (zero net position) the instant both trades execute. This is Type 1 arbitrage: cash in hand today, no future obligation.

**Example 2: a "free lottery ticket" (Type 2) setup.**

Suppose a contract costs exactly 0 to enter (say, an exchange-mandated fee-free position swap offered as a promotion, though such clean cases are rare — think of it as a constructed teaching example) and guarantees you receive \$100 if a particular stock closes above 50 in one month, and \$0 otherwise, with no possibility of you ever paying anything.

*Why this matters on a desk:* even though you might receive nothing, you can never lose money, and there's a real chance of receiving 100. This is exactly the Type 2 arbitrage described in Step 3 — no cost, no downside, only possible upside. In real markets these are extremely rare and usually vanish within seconds of appearing (often the result of a temporary system glitch or a stale quote), which is itself evidence of the no-arbitrage principle at work.

**Example 3: the "near-arbitrage" that isn't quite free.**

A trader spots the gold price gap from Example 1, but this time it's only 2 per ounce (1,950 vs. 1,952), and moving 100 ounces between markets costs 1.50 per ounce in fees and settlement costs. Buying and selling nets only $2.00 - 1.50 = 0.50$ per ounce, or 50 total on 100 ounces.

*Why this matters on a desk:* this is still worth doing if you can do it reliably and at scale (trading desks do exactly this kind of thing thousands of times a day, in tiny increments, using automated systems), but it illustrates Step 7 — real markets have frictions, so the "true" no-arbitrage gap that's actually exploitable is smaller than the raw price difference suggests. A desk deciding whether to run this strategy needs to know its true costs, not just the headline price gap.

## Problems

**Problem 1.** Define, in your own words, the difference between Type 1 and Type 2 arbitrage. Give one original example of each (not copied from the lesson).

**Problem 2.** A trader tells you: "I bought a stock because I'm 95% sure it's going up. If I'm right, I make money with zero risk." Explain precisely why this is not arbitrage, even though the trader feels very confident.

**Problem 3.** Silver trades at 24.10 per ounce on Exchange 1 and 24.30 per ounce on Exchange 2, with no transaction costs assumed. Describe the exact arbitrage trade (both legs), the immediate cash flow, and confirm there is no future risk.

**Problem 4.** Using the same silver prices as Problem 3, now suppose it costs 0.15 per ounce in total fees to execute both legs of the trade. Is there still an arbitrage opportunity? If so, what is the profit per ounce after costs?

**Problem 5.** A friend claims: "I found an arbitrage: I bought a stock for 40, and a year later I sold it for 45, so I made a risk-free 5." Explain what's wrong with calling this an arbitrage, using the formal definition from Step 1.

**Problem 6 (harder).** Two portfolios, $C$ and $D$, are guaranteed to produce identical payoffs at time $T$ in every scenario. Today, $C$ costs 80 and $D$ costs 84. Walk through, step by step (using the structure from Step 4 of the Theory section), the exact arbitrage trade you would construct, the immediate profit, and explicitly confirm why there is no future risk regardless of what happens to the price of the underlying assets in $C$ or $D$ between now and $T$.

## Solutions

**Solution 1.** Type 1 arbitrage means you receive positive cash *today* with zero possibility of ever owing money later — "money for nothing, right now." Type 2 arbitrage means the trade costs exactly zero to set up, you can never lose money later, but there's a real chance of a positive payoff later — "a free lottery ticket." Original Type 1 example: a currency trades at two different implied exchange rates across two brokers simultaneously, letting you convert currency A to B to C and back to A for a guaranteed profit today (a "triangular arbitrage"). Original Type 2 example: a promotional trading contract that costs nothing to enter, refunds your entry fee no matter what, and additionally pays a bonus if a coin flip lands heads — you can't lose, and you might win.

**Solution 2.** This is not arbitrage because it involves genuine risk of loss — the trader could be wrong, and 95% confidence is not 100% certainty. Arbitrage, by definition, requires that there is *no possible scenario* in which you lose money; a probabilistic bet, no matter how strongly favored, is speculation, because a low-probability bad outcome (the stock falling) is still a possible outcome. Confusing high-confidence speculation with arbitrage is a common and important mistake to avoid.

**Solution 3.** Buy silver on Exchange 1 at 24.10 per ounce; simultaneously sell (short, or sell if you already hold silver) an equal quantity on Exchange 2 at 24.30 per ounce. Immediate cash flow per ounce: $24.30 - 24.10 = 0.20$ received today. There is no future risk because the position is immediately flat — you are simultaneously long one ounce (via the purchase) and short one ounce (via the sale) of the identical asset, so any subsequent price move affects the two legs identically and cancels out; you never need to touch the position again.

**Solution 4.** Yes, there is still an arbitrage opportunity, just a smaller one. The raw price gap is $24.30 - 24.10 = 0.20$ per ounce. Subtracting the 0.15 total cost of executing both legs leaves a profit of $0.20 - 0.15 = 0.05$ per ounce — still strictly positive and still risk-free, so it remains a genuine (if thin) arbitrage.

**Solution 5.** This is not arbitrage because the trader was exposed to risk during the entire year they held the stock — the price could have fallen instead of risen, meaning a loss was a real possible outcome at the time the position was open. The fact that it *happened* to work out does not retroactively make it risk-free; arbitrage requires that there was never any possibility of loss, which was not true here (only hindsight makes it look "safe"). This is a classic confusion between a trade that turned out well and a trade that was guaranteed to turn out well.

**Solution 6.** **Step 1:** identify that $D$ (84) is expensive relative to $C$ (80) for the same guaranteed future payoff, so $C$ is the cheap side and $D$ is the expensive side. **Step 2:** buy portfolio $C$ today for 80. **Step 3:** simultaneously short-sell portfolio $D$ — sell it (having borrowed it, or its component assets) for 84, receiving 84 in cash. **Step 4:** net today's cash flow: $84 - 80 = 4$ received immediately, pocketed with no net investment of your own money. **Step 5:** at time $T$, portfolio $C$'s payoff exactly matches what you owe on the short position in $D$, since by assumption $C$ and $D$ produce identical payoffs in every scenario — so you use $C$'s payout to close out the short in $D$ at zero additional cost. **Step 6:** there is no future risk because whatever happens to the value of the underlying assets between now and $T$, $C$ and $D$ move together (their payoffs are identical by construction), so the long-$C$/short-$D$ position's value change is always exactly zero — only the upfront 4 you collected today is at stake, and it's already yours, risk-free.
