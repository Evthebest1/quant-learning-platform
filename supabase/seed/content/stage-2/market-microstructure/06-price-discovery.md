---
title: "Price Discovery and Why Prices Move"
order: 6
est_minutes: 26
---

## Theory

Back in Lesson 1, we deliberately left a thread dangling: every trade requires exactly one buyer and one seller, so it's mathematically impossible for there to literally be "more buying than selling." And yet prices clearly do go up and down all day, every day. This lesson finally resolves that thread. The process by which a market figures out what a stock is worth, moment to moment, is called **price discovery**, and once you understand it, you'll never again think of a rising price as "more buyers than sellers."

**Step 1: If share counts always balance, what actually changes is how eager each side is — measured by the prices they're willing to accept.**

Let's rebuild the intuition from scratch with a simple scenario. Suppose a stock is quietly trading around \$50, with a normal order book: bids clustered just below 50, asks clustered just above. Now suppose genuinely good news breaks — say, the company just announced a surprise, much larger than expected profit. What happens is not that "buyers suddenly outnumber sellers" in a literal headcount sense. What happens is that people who own the stock and were previously willing to sell at 50.05 now think it's worth more, so they cancel that ask and repost at 51.00 instead — or they simply pull their sell order entirely and stop offering to sell at all. Meanwhile, people who want to buy, seeing the same news, become willing to pay more than they were a moment ago — a buyer who'd only bid 49.95 before now bids \$50.80, because they don't want to miss out and they too now believe the stock is worth more.

*Why this matters:* The share count bought and sold in each individual trade still balances exactly (Lesson 1, Step 2) — what changed is the *price* at which people are willing to transact. Sellers are demanding more to let go of their shares, and buyers are willing to pay more to acquire them. The price rises because the whole distribution of acceptable prices for both sides has shifted upward, not because of a lopsided head count.

**Step 2: Price discovery is the ongoing process of the market finding the price where the next marginal buyer and seller agree.**

Formally: **price discovery** is the continuous process by which the interaction of many buyers' and sellers' orders — each reflecting their own information, beliefs, and urgency — converges on a price that both sides of the very next trade are willing to accept. It's called "discovery" rather than "setting" deliberately: no single person or authority decides the price; it emerges, trade by trade, from the collective, decentralized activity of everyone submitting orders. The exchange (Lesson 1) is the mechanism that lets this discovery happen efficiently and transparently, but the exchange itself contributes no opinion about value.

**Step 3: New information is the primary fuel for price discovery — walk through exactly how it propagates into a price change.**

Let's make the mechanism fully explicit with a step-by-step trace, because "new information moves prices" is often stated but rarely unpacked:

- **Step A — Information arrives.** Something genuinely new becomes known: an earnings report, an economic data release, a competitor's product launch, a geopolitical event — anything that changes someone's estimate of what the stock is truly worth.
- **Step B — Individual participants update their own valuation.** Different traders process this information at different speeds and with different models, but broadly, people who now believe the stock is worth more adjust the prices at which they're willing to buy or sell upward; people who believe it's worth less adjust downward.
- **Step C — Orders in the book change.** These updated beliefs get expressed as real actions: new limit orders are posted at different prices, existing orders get canceled and replaced, and some traders submit market orders because they want to act on the information immediately rather than wait.
- **Step D — The book's best bid and ask shift, and trades occur at new prices.** As orders are added, removed, and matched, the top-of-book prices (Lesson 2) move to reflect the new balance of opinions, and the "last traded price" updates to whatever price the most recent match occurred at.

*What would go wrong if you got this backwards?* A beginner might think a price chart moving is some external force acting on the stock, almost like gravity. It isn't — every single tick on that chart is the direct, mechanical output of specific traders submitting specific orders in response to something. There is no price movement without someone, somewhere, changing what price they're willing to trade at.

**Step 4: Not all price-moving information is about "what will happen" — some of it is about "what other people currently want to do," and this includes large orders themselves.**

Here's a subtlety worth flagging early, since it will matter enormously in Lesson 8: a very large order to buy or sell, all by itself, can move the price, even with zero new information about the company. Why? Because filling a large order requires "walking down the book" (Lesson 2, Example 2) — consuming multiple price levels — and because other market participants, seeing a large order or a sudden shift in the book, may reasonably infer that someone knows something and adjust their own orders in response, amplifying the move further. This is a second, distinct channel of price discovery — not "new facts about the company" but "new facts about what other traders are doing right now" — and it's part of why large trades are handled carefully (see Lesson 7's discussion of dark pools, which exist partly to reduce this exact effect).

**Step 5: Prices don't just discover value once — they do it continuously, all day, converging and re-converging.**

It's tempting to imagine price discovery as something that happens occasionally, in response to big news, with the market "resting" the rest of the time. In reality it's constant: even without any major news, small differences in opinion, minor order flow imbalances, routine portfolio rebalancing, and traders' shifting short-term needs cause a steady stream of small trades and quote updates all day. Price discovery is the name for this entire ongoing process, big moves and small alike — it's not a special event, it's simply what a functioning market is always doing.

**Step 6: A liquid market with many active, well-informed participants tends to discover prices more accurately and quickly than an illiquid one.**

Connecting back to Lesson 5: price discovery works best when many participants — with different information, different opinions, and enough capital and willingness to act on their views — are actively trading. If very few people trade a stock, prices can sit "wrong" (out of step with the true underlying value) for a long time simply because not enough informed activity exists to correct it. This is one more reason liquidity matters beyond just transaction cost — it directly affects how efficiently a market reflects true information.

Put together: prices move because the population of buyers' and sellers' acceptable prices shifts — driven by new information about the company, or new information about what other traders are doing — and this shift gets translated into real order book changes and trades through the mechanical process covered in Lessons 1–3. Price discovery is simply the name for this constant, decentralized, information-driven process of the market converging on a price, trade by trade.

## Examples

**Example 1: Good news raising the price, traced through the book**

Stock QRST trades at a \$40.00 best bid / 40.05 best ask. Before the open, the company announces earnings far above expectations. Overnight and pre-market, resting sell orders that were at 40.05, 40.10, 40.15 get canceled and replaced much higher — say, 44.00, 44.50, 45.00 — because sellers now believe the stock is worth more and won't part with it cheaply. Simultaneously, buyers who see the same news submit new bids around 43.50–44.00, no longer content bidding 40.00.

![Every resting bid and ask level shifting upward overnight, before a single trade occurs at the open](/diagrams/stage-2/market-microstructure/09-book-repricing-on-news.svg)

When trading opens, the first trades occur around \$44.00 — not because "more people wanted to buy than sell" in a headcount sense, but because both sides' acceptable price ranges shifted upward together.

*Why this matters on a desk:* This is why a stock can "gap" to a dramatically different price at the open after big news, with no trades at all in between the old and new price — the entire order book re-prices before a single share changes hands at the new level.

**Example 2: A large order moving price with no new company information**

Stock UVWX is quietly trading at \$25.00. A large institutional fund needs to sell 500,000 shares quickly (perhaps to raise cash for an unrelated reason, with no view at all on whether 25.00 is "fair"). As this order walks down through the book's bid levels (25.00, 24.95, 24.85, \$24.70...), the price drops meaningfully, and other traders watching the book, noticing the sudden heavy selling, may reasonably suspect something is wrong and start lowering their own bids too, amplifying the decline further — even though no actual news about the company has occurred.

*Why this matters on a desk:* This illustrates Step 4 directly: price discovery isn't only about company fundamentals — it also reflects supply-and-demand pressure and what traders infer from each other's behavior. This is precisely the phenomenon Lesson 8 (slippage and market impact) will quantify.

**Example 3: Price discovery correcting a temporary mispricing**

Stock YZAB briefly trades down to \$18.00 due to a wave of panicked selling triggered by a rumor that turns out to be false. Within minutes, informed traders who recognize the rumor is baseless start buying aggressively at 18.00, 18.10, 18.20, betting the price will recover — and it does, climbing back to \$21.00 (its prior level) within the hour as their buy orders absorb the panic sellers and push resting asks back up.

*Why this matters on a desk:* This shows price discovery working in the corrective direction too — informed participants acting on their belief that the price is temporarily "wrong" is exactly the mechanism that pulls prices back toward true value. It also shows why liquidity and active participation (Lesson 5) matter for market health: without traders willing to step in and buy the dip, the mispricing could have persisted far longer.

## Problems

**Problem 1.** Explain, in your own words, why "the number of shares bought always equals the number of shares sold" is fully consistent with prices rising and falling constantly.

**Problem 2.** Walk through Steps A–D from Theory Step 3, applied to a hypothetical scenario: a company unexpectedly loses a major lawsuit. Describe what happens at each step.

**Problem 3.** Explain the difference between a price move driven by "new information about the company" versus a price move driven by "a large order with no new company information," using Examples 1 and 2 to illustrate each.

**Problem 4.** A trader says: "The stock went up 3% today, so there must have been way more buy orders than sell orders." Correct this statement precisely, referencing Theory Step 1.

**Problem 5.** Explain why a highly liquid, actively traded stock tends to correct a false rumor (like in Example 3) faster than an illiquid, rarely traded stock would.

**Problem 6.** Describe a scenario (different from the ones in Examples 1–3) where price discovery could temporarily produce a price that is "wrong" relative to a company's true underlying value, and explain what would eventually need to happen for the price to correct.

## Solutions

**Solution 1.** Every individual trade, by definition, matches exactly one buyer's order with exactly one seller's order for the same number of shares — that accounting identity can never be violated (Lesson 1, Step 2). What causes prices to rise and fall is not an imbalance in the number of shares changing hands, but a shift in the *prices* at which buyers and sellers are willing to transact: when new information makes both sides revise their acceptable prices upward, trades start happening at higher and higher prices even though, at every single moment, share counts bought and sold remain perfectly equal.

**Solution 2.** Step A: The company loses the lawsuit — new, genuine information becomes public. Step B: Traders holding the stock, or considering buying it, revise their valuation downward, since a large legal loss likely means lower future profits (from damages, fines, or reputational harm); people who previously thought the stock was worth \$60 might now think it's worth \$50. Step C: Holders who now see it as overvalued cancel their resting sell orders at higher prices and repost them lower, or submit market sell orders to exit immediately; potential buyers lower their bid prices or withdraw bids entirely, unwilling to pay the old price anymore. Step D: The best bid and ask in the order book shift downward as these new/adjusted orders take effect, and trades begin occurring at progressively lower prices, with the last-traded price falling to reflect the new consensus.

**Solution 3.** A move driven by new company information (Example 1) happens because participants' beliefs about the company's underlying value genuinely change — both buyers and sellers reprice their orders because they think the company itself is now worth more or less. A move driven by a large order with no new company information (Example 2) happens purely from supply-and-demand pressure on the order book — a big seller consuming multiple bid levels pushes the price down mechanically, and other traders may amplify this by inferring (rightly or wrongly) that something is wrong, even though no actual fact about the company has changed. The first reflects a shift in fundamental valuation; the second reflects short-term order flow and inference from other traders' behavior.

**Solution 4.** The corrected statement: it's not that more shares were bought than sold (impossible, since every share traded has exactly one buyer and one seller — Theory Step 1), but that buyers became more eager, willing to pay progressively higher prices to convince sellers to part with their shares, while sellers simultaneously demanded higher prices to be willing to sell — the whole distribution of acceptable trading prices shifted upward, and trades occurred at successively higher levels as a result, driving the day's 3% gain.

**Solution 5.** A highly liquid, actively traded stock has many participants constantly watching it, including sophisticated traders and market makers with the capital, information-processing speed, and willingness to act quickly on a mispricing — when the rumor causes an unjustified drop, informed buyers are more likely to be present and ready to step in immediately, buying the dip and pushing the price back toward true value quickly (as in Example 3). An illiquid, rarely traded stock has far fewer active participants watching it at any given moment, so a similar false rumor might persist uncorrected for much longer simply because not enough informed capital is paying attention or willing to trade against the temporary panic — connecting back to Lesson 5's point that liquidity affects not just trading cost but the market's ability to find accurate prices efficiently.

**Solution 6.** One plausible scenario: a stock is included in a major market index, and funds that passively track that index are contractually required to buy it regardless of their opinion on its value, simply because it's now part of the index. This forced, valuation-insensitive buying can push the price above what informed, valuation-driven investors would consider fair, purely due to mechanical index-related demand rather than any change in the company's actual prospects. For the price to correct, valuation-driven traders (e.g., investors who believe the stock is now overpriced relative to fundamentals) would need to step in and sell (or short) enough to counteract the mechanical buying pressure, pulling the price back toward a level that reflects the company's true underlying value rather than technical/mechanical demand.
