---
title: "Barrier Options"
order: 2
est_minutes: 30
---

## Theory

Let's build a barrier option from nothing, one idea at a time.

**Step 1: start with the plain vanilla option you already know.** A vanilla call struck at $K$ pays $\max(S_T - K, 0)$ at expiry — it only cares where the price ends up. Now add exactly one new idea: what if the option's existence also depends on whether the price ever touches some other level, call it $B$ (the **barrier**), at any point *during* the option's life — not just at expiry? That's the entire innovation. Everything else about a barrier option is just bookkeeping around that one new idea.

**Step 2: define "barrier" precisely, in plain language first.** A barrier is a trigger price level. The option's contract says: "watch the underlying's price continuously (or at agreed observation times) from today until expiry. If the price ever touches or crosses $B$, something special happens to this option." What "something special" means splits barrier options into two broad families:

- **Knock-out**: the option starts alive (like a normal vanilla option) and *dies* — becomes worthless, permanently, even if the price later recovers — the moment the barrier is touched.
- **Knock-in**: the option starts *dead* (worth nothing, does nothing) and only comes alive, turning into a normal vanilla option, the moment the barrier is touched.

**Why this matters:** notice these are opposites of each other in a very specific sense. If you hold a knock-out call and a knock-in call with the *same* strike, barrier, and expiry, exactly one of two things happens by expiry: either the barrier was touched at some point (the knock-out died, and the knock-in became a live vanilla call) or it never was (the knock-out survived as a live vanilla call, and the knock-in stayed dead forever). In both cases, exactly one of the two options ends up being "a vanilla call" and the other ends up being worth zero. That means: **knock-out + knock-in (same strike, barrier, expiry) = one ordinary vanilla option, always.** This relationship, called in-out parity, is your single best sanity check whenever you price a barrier option — if your knock-in price plus your knock-out price doesn't equal the vanilla price, you have a bug somewhere.

**Step 3: add the second dimension — up or down.** The barrier $B$ can sit above today's price or below it. That gives four basic flavors when you combine with knock-in/knock-out:

- **Up-and-out**: barrier is above the current price; option dies if price rises to touch it.
- **Down-and-out**: barrier is below the current price; option dies if price falls to touch it.
- **Up-and-in**: barrier is above the current price; option only activates if price rises to touch it.
- **Down-and-in**: barrier is below the current price; option only activates if price falls to touch it.

Each of these four can be built on either a call or a put payoff, giving eight total combinations. Don't try to memorize all eight as separate objects — instead, always rebuild them from the two questions: (1) in or out? (2) up or down relative to today's price? Once you answer both, you know exactly what the option does.

**Step 4: work through the payoff logic as an explicit path exercise, not a formula first.** Take a down-and-out call, strike $K = 100$, barrier $B = 80$, on a stock starting at $S_0 = 100$. Imagine the price path over the option's life: it wanders between 90 and 110 the whole time, never dipping to 80, and ends at $S_T = 115$. **Step 4a:** check the barrier condition first, always, before touching the payoff formula — did the price ever touch 80? No. So the option is still alive at expiry. **Step 4b:** since it survived, it behaves exactly like a vanilla call: payoff is $\max(115 - 100, 0) = 15$. Now imagine a second path: the price drops to 78 in month two (breaching the barrier), then rallies hard and ends at $S_T = 130$. **Step 4a again:** did the price ever touch or cross 80? Yes, at the point it hit 78. **Step 4b:** the option is now dead — permanently — regardless of the fact that it would have been worth 30 as a vanilla call. The payoff is 0.

![Two price paths for the same down-and-out call: one never touches the barrier and survives, the other dips through it and dies forever even though it later rallies](/diagrams/stage-2/exotic-and-structured-products/02-barrier-path-outcomes.svg)

This is the single most important intuition in this lesson: **the barrier check happens first and is irreversible; the vanilla-style payoff formula only applies to the branch where the barrier condition allows the option to still exist.**

**Step 5: connect this back to why a real desk or client wants this.** Recall the treasurer from Lesson 1 who only wanted protection against a *severe* currency move. A down-and-in put with a barrier well below today's spot rate is dead (and therefore doesn't cost anything in the "it's currently worthless" sense of being inactive) unless the currency genuinely weakens past the trigger — exactly matching "I only need protection if things get bad." Because the option spends part of its probability space being worthless by design (dead the whole time, in the in- case, or killed partway through, in the out- case), it is priced *below* the equivalent vanilla option — sometimes dramatically below, if the barrier is likely to matter. That's the entire commercial appeal: **cheaper, targeted protection, in exchange for accepting that certain paths (the ones through the barrier) don't get the payoff you might have expected.**

**Step 6: understand the pricing intuition (formal pricing models come later in the curriculum) — barrier options are worth less than the corresponding vanilla in the knock-out case, because you're removing value from some paths (the ones that touch the barrier) and giving it to nobody.** In the knock-in case, the same logic in reverse: you only get value on paths that touch the barrier, so its price is exactly "vanilla price minus knock-out price," directly from the parity relationship in Step 2. One immediate consequence worth internalizing: as the barrier gets very far away from today's price (e.g., a down-and-out call with a barrier near zero), the knock-out probability shrinks toward zero, and the barrier option's price converges toward the plain vanilla price — because the barrier essentially never gets touched. As the barrier gets very close to today's price, the knock-out option's price shrinks toward zero (it will almost certainly die almost immediately), while the knock-in option's price converges toward the vanilla price.

**Step 7: watch for the trap beginners fall into — path monitoring frequency matters.** A barrier that's checked continuously (every instant the market is open) is touched more easily than one checked only once a day at the close, which is touched more easily than one checked only once a week. This is not a minor technicality: a discretely-monitored barrier (checked, say, only at each day's closing price) is systematically less likely to be triggered than a continuously-monitored one, because a price could spike through the barrier intraday and revert before the close, and a discrete monitor would simply never see it. **What goes wrong if you get this backwards:** if you price a barrier option assuming continuous monitoring when the actual contract only checks daily closes, you will overstate the knock-out probability and underprice a knock-out option (or overprice a knock-in) — a real, economically meaningful error, not a rounding issue. Always confirm the observation frequency written into the contract before pricing or reasoning about a barrier's behavior.

**Step 8: one more real-world wrinkle — rebates.** Some barrier contracts include a small fixed cash payment (a "rebate") paid if the option knocks out (or fails to knock in), as a partial consolation to the buyer. This is a simple add-on once you understand the base structure: it doesn't change any of the logic above, it just adds a small guaranteed cash flow on the "dead" branch of the outcome tree.

## Examples

**Example 1: Tracing an up-and-out put, step by step.**
Consider an up-and-out put: strike $K = 50$, barrier $B = 60$, on a stock starting at $S_0 = 45$. Path: the stock rises steadily, touches exactly 60 on day 40, then falls back and finishes at $S_T = 38$.
**Step 1:** check the barrier — did the price touch or cross 60 at any point? Yes, on day 40.
**Step 2:** because this is an up-and-*out* option, touching the barrier kills it immediately and permanently.
**Step 3:** even though the terminal price of 38 would have produced a healthy vanilla put payoff of $\max(50-38,0) = 12$, the option is already dead — final payoff is 0.
*Why this matters on a desk:* this is exactly the scenario a buyer of this structure needs to understand before trading it — they are explicitly giving up protection in the "stock spikes then crashes" scenario in exchange for a lower premium than a vanilla put. If a client didn't realize that trade-off, this is where a bad conversation happens after the fact.

**Example 2: Using in-out parity to check a price.**
A trader is quoted a down-and-in call at 4.20 and a down-and-out call (same strike, barrier, expiry, underlying) at 7.10. The corresponding vanilla call, struck and expiring identically, trades at 11.30. Parity says knock-in price plus knock-out price should equal the vanilla price: $4.20 + 7.10 = 11.30$. It checks out exactly.
*Why this matters on a desk:* this is the fastest live sanity check available on a barrier desk — before ever opening a pricing model, add the in and out prices and compare to the vanilla mid. A mismatch here (say, the two summed to 10.80 instead of 11.30) means one of the two quotes is stale, mis-keyed, or the model has a live bug, and you'd catch that in seconds instead of after a bad trade.

**Example 3: Why the barrier level changes the price non-linearly.**
A down-and-out put, strike $K=100$, on a stock at $S_0=100$, is priced with three different barriers: $B=95$, $B=80$, and $B=50$. With $B=95$ (very close to spot), the barrier is easy to touch on ordinary day-to-day volatility, so the option knocks out often and is priced far below the vanilla put. With $B=80$, the barrier requires a meaningfully large move, so more of the vanilla put's value survives — the price sits meaningfully closer to (but still below) the vanilla put. With $B=50$, the barrier is so far away that it's rarely touched before expiry, and the down-and-out price converges to nearly the full vanilla put price.

![Illustrative down-and-out put prices for barriers at 95, 80, and 50, converging toward the vanilla put price as the barrier moves further from spot](/diagrams/stage-2/exotic-and-structured-products/03-barrier-distance-vs-price.svg)
*Why this matters on a desk:* clients often ask "what if we move the barrier a little closer/further" expecting a small, linear price change. In reality, moving the barrier close to spot can crater the price quickly (it starts eating into the meat of the payoff distribution), while moving it far from spot has a much smaller effect near the tails. Knowing this shape helps you push back intelligently when a client's requested barrier level doesn't match the premium they expect to pay.

## Problems

**Problem 1.** Define, in your own words, the difference between a knock-in and a knock-out barrier option, and state the in-out parity relationship that links a knock-in, a knock-out, and a vanilla option with identical strike, barrier, and expiry.

**Problem 2.** A down-and-in put has strike $K=70$, barrier $B=60$, on a stock starting at $S_0=80$. Trace the following price path step by step and determine the final payoff: the stock falls to 65, then to 58, then rallies to end at $S_T = 55$.

**Problem 3.** An up-and-out call has strike $K=40$, barrier $B=55$, on a stock starting at $S_0=42$. Trace this path: the stock rises to 52, drops to 45, rises again to 54 (never reaching 55), and finishes at $S_T = 53$. What is the payoff, and why?

**Problem 4.** Explain why a knock-out option's price must always be less than or equal to the corresponding vanilla option's price, using the in-out parity relationship (assume the knock-in option's price cannot be negative).

**Problem 5.** A risk manager is comparing two down-and-out puts on the same stock and strike, both expiring in six months: one has barrier $B=90$ (stock is currently at 100) and the other has barrier $B=40$. Without doing any calculation, rank which one should be priced closer to the equivalent vanilla put, and explain your reasoning using the idea of barrier-touch probability.

**Problem 6 (harder).** A trader argues: "A continuously-monitored down-and-out put and a daily-close-monitored down-and-out put with the same barrier level should have exactly the same price, since the barrier level itself hasn't changed." Explain why this reasoning is flawed, and state which of the two should be priced higher, all else equal.

## Solutions

**Solution 1.** A knock-out option starts alive (behaves like a normal vanilla option) and permanently becomes worthless the instant the underlying touches the barrier — even if the price later moves back to a "favorable" level. A knock-in option starts worthless (inactive) and only becomes a normal vanilla option once the underlying touches the barrier; if the barrier is never touched, it expires worthless no matter where the underlying ends up. In-out parity: for identical strike, barrier, and expiry, (knock-in price) + (knock-out price) = (vanilla price), because on any given price path exactly one of the two barrier options ends up equivalent to the vanilla option and the other ends up worth zero.

**Solution 2.** Step 1: check the barrier continuously along the path — the stock falls to 65 (barrier not yet touched, since $B=60$), then to 58 (barrier touched/crossed, since $58 \le 60$). Step 2: because this is a down-and-*in* option, touching the barrier activates it — it becomes a live vanilla put from that point forward. Step 3: at expiry, the terminal price is 55, so the payoff is that of a vanilla put: $\max(70-55,0) = 15$. Final payoff: 15.

**Solution 3.** Step 1: check the barrier continuously — the path goes 42 → 52 → 45 → 54 → 53, and 55 is never touched or crossed at any point (the highest point reached is 54). Step 2: because the barrier was never breached, this up-and-*out* call survives to expiry as a live vanilla call. Step 3: payoff is $\max(53-40,0) = 13$. The key reasoning point: it doesn't matter how close the path came to 55 — only whether it actually touched or crossed it, and it did not.

**Solution 4.** From parity, knock-out price = vanilla price − knock-in price. Since a knock-in option is itself an option (a contract that can only pay a non-negative amount, and requires paying no more to enter than its expected value under the pricing measure), its price cannot be negative. Therefore knock-out price = vanilla price − (a non-negative number) ≤ vanilla price. The knock-out can only equal the vanilla price in the limiting case where the knock-in is worth exactly zero (i.e., the barrier is essentially never going to be touched).

**Solution 5.** The put with barrier $B=90$ should be priced *further* from the vanilla put (i.e., cheaper, more discounted), and the one with barrier $B=40$ should be priced *closer* to the vanilla put. Reasoning: with the stock at 100, a barrier at 90 is only a 10% move away and has a meaningfully high probability of being touched by ordinary volatility over six months, so this option knocks out fairly often, destroying a larger share of the vanilla put's value. A barrier at 40 requires a 60% decline, which is a rare, extreme event over six months for most stocks, so the option only very rarely knocks out, and its price sits much closer to the full vanilla put price.

**Solution 6.** The reasoning is flawed because "touching the barrier" isn't just a function of the barrier level — it's a function of the barrier level *combined with how often the price is checked against it*. A continuously-monitored barrier catches every intraday touch, including brief spikes that occur between daily closes and then revert. A daily-close-monitored barrier only checks the price once per day, so it can completely miss an intraday breach that reverts before the close is recorded. This means the continuously-monitored down-and-out put has a strictly higher probability of knocking out (all else equal) than the daily-monitored version, so it destroys more value on average and should be priced *lower* than the daily-close-monitored version. Equivalently: the daily-close-monitored down-and-out put should be priced higher (closer to the vanilla put) than the continuously-monitored one, because it survives more paths.
