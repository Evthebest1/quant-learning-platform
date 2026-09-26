---
title: "How an Exchange Actually Works"
order: 1
est_minutes: 25
---

## Theory

Let's start with the most basic question in this entire module: when you tap "buy" on an app and a stock shows up in your account two seconds later, what actually just happened?

Most beginners picture something like a big warehouse where shares of Apple are stored, and buying means the warehouse hands you one. That picture is wrong, and it's worth replacing immediately, because the correct picture is what everything else in this course is built on.

**Step 1: An exchange is not a store. It's a matchmaker.**

A stock exchange does not own any shares and does not sell you anything. It is a marketplace — a piece of infrastructure, largely computerized today — whose only job is to connect a person who wants to buy a given stock with a person who wants to sell that same stock, at a price both of them agree to. Think of it less like Amazon (a store with inventory) and more like a very fast, very organized bulletin board where thousands of "I want to buy" and "I want to sell" notes get pinned up every second, and the exchange's software constantly scans for two notes that match.

Why does this distinction matter? Because if you understand the exchange as a matchmaker, then a lot of things that seem mysterious become obvious: a stock's price isn't set by any company or authority, it's simply the price at which the last match happened. If nobody wants to sell at a price you're willing to pay, your order doesn't get filled — no amount of "wanting" a trade to happen will conjure a seller. Liquidity (how easy it is to find a match) becomes a real, measurable thing, not just a vague word.

**Step 2: Every trade needs two willing sides — a buyer and a seller.**

This sounds trivially obvious, but it's the single most important fact in market structure, so let's slow down on it. For every share that changes hands, there is exactly one buyer and exactly one seller agreeing on a price at that exact instant. If you want to buy 100 shares of a company, somewhere out there, 100 shares' worth of "sell" intent has to exist and has to be willing to trade at a price you'll accept.

*What would go wrong if you got this backwards?* A common beginner mistake is thinking "everyone is buying this stock, so the price must go up" as if buying were a one-sided force. But every single buy has a matched sell on the other side — for someone to buy, someone else had to be willing to sell to them. What actually moves the price is not "more buying than selling" (that's impossible — the number of shares bought always equals the number sold) but how *eager* buyers are relative to sellers, which shows up as buyers being willing to pay higher and higher prices to convince more sellers to let go of their shares. We'll build this idea out fully in Lesson 6 (Price Discovery). For now, just absorb: every trade is a voluntary agreement between two parties, brokered by the exchange.

**Step 3: Orders come from people (and algorithms), the exchange just matches them.**

When you place an order through your broker (Robinhood, Interactive Brokers, Fidelity, whoever), your broker doesn't create the trade itself. It routes your order to an exchange or another venue (we'll cover the "another venue" part in Lesson 7), where it joins a queue of other orders. The exchange's matching engine — a piece of software, not a person — looks at all the outstanding buy and sell orders and pairs up ones that are compatible.

**Step 4: The matching engine follows strict, published rules — it doesn't improvise.**

This is the part that makes exchanges trustworthy enough for trillions of dollars to flow through them daily: the rules for how orders get matched are fixed in advance and applied identically to everyone, whether you're an individual with \$500 or a hedge fund with \$500 million. The dominant rule used by most major exchanges is called **price-time priority**. It works exactly like it sounds:

- **Price priority first:** whoever is offering the best price gets matched first. A buyer willing to pay more gets served before a buyer willing to pay less; a seller willing to accept less gets served before a seller who wants more.
- **Time priority as the tiebreaker:** if two orders are at the identical price, whichever one arrived at the exchange first gets matched first. This is literally "first come, first served" among equally-priced orders.

Why does this rule exist rather than something else? Because it rewards exactly the two behaviors you'd want a market to reward: offering a better price (which benefits the other side of the trade), and showing up early (which rewards patience and commitment rather than trying to jump the queue at the last second). If exchanges instead matched orders randomly, nobody could reliably plan a trading strategy, and there would be no incentive to ever offer a competitive price.

![Three same-priced sell orders match in arrival order, but a later order at a better price jumps ahead of an earlier one](/diagrams/stage-2/market-microstructure/01-price-time-priority.svg)

**Step 5: All of this happens at extreme speed, and that speed is itself infrastructure.**

Modern exchanges are essentially very fast computers sitting in data centers, matching orders in microseconds (millionths of a second). This matters for you as a learner mainly for one reason: because matching is so fast and mechanical, the *type* of order you submit (which we cover in Lesson 3) and the price you're willing to accept (Lesson 4) are the only real levers you control. You cannot negotiate with the exchange or ask it to "hold on" — you can only submit instructions and let the matching engine's fixed rules take it from there.

Put together, here's the full picture: an exchange is a neutral, rule-following matchmaking engine. It holds no inventory, takes no side, and simply pairs compatible buy and sell orders using price-time priority, at very high speed. Every other topic in this module — the order book, order types, spreads, market makers, dark pools, slippage, settlement — is really just an elaboration on this one core machine. Once "matchmaker with fixed rules" is solid in your head, the rest builds naturally on top.

## Examples

**Example 1: Two orders that match immediately**

Imagine the exchange currently has no other orders in a fictional stock, "ZATO Corp." Trader A submits an order to buy 100 shares at \$50.00. One second later, Trader B submits an order to sell 100 shares at 50.00. The matching engine sees these are fully compatible (same price, same size) and executes the trade instantly: Trader A now owns 100 shares of ZATO, Trader B now has \$5,000 (minus fees) and no more shares.

*Why this matters on a desk:* This is the cleanest possible case, and it's rare in practice — most of the time your order lands in a book that already has dozens of other orders sitting at different prices. But it illustrates the core mechanic without any noise: a trade is nothing more than two matched intentions.

**Example 2: Price-time priority deciding who gets filled**

Now imagine three traders all want to sell ZATO at \$50.10 (the top panel in the diagram above): Trader C submitted first (9:30:01 AM), Trader D second (9:30:02 AM), Trader E third (9:30:03 AM), each offering 100 shares. A buyer, Trader F, shows up wanting only 100 shares at \$50.10. Because all three sell orders are at the identical price, time priority decides: Trader C, who arrived first, gets matched with Trader F. Traders D and E remain unmatched, still waiting in line.

*Why this matters on a desk:* This is why professional trading desks care intensely about being fast and about submitting orders early relative to competitors at the same price — arriving even a few milliseconds sooner can be the difference between getting filled and not. It's also why "queue position" is a real concept traders track, not an abstraction.

**Example 3: Price priority overriding time**

Reuse the setup above (the bottom panel above), but now suppose Trader D — who arrived second — decides to sell at \$50.05 instead of \$50.10 (a better, lower price for a buyer). Even though Trader C arrived earlier, Trader F (who is buying) will match with Trader D first, because a buyer always prefers the lowest available selling price, and price priority ranks above time priority. Trader C's better time position is worthless once someone offers a better price.

*Why this matters on a desk:* This is the mechanism that keeps markets competitive — an order sitting patiently in line for a long time earns no protection against someone undercutting it on price. If you want guaranteed priority, you have to be willing to offer the best price, not just be early.

## Problems

**Problem 1.** In your own words, explain why an exchange cannot make a stock's price go up or down directly.

**Problem 2.** Two sell orders for the same stock, both at \$20.00, arrive at 10:00:00.100 (Order X) and 10:00:00.050 (Order Y). A matching buy order for the full size of one of them arrives next. Which sell order gets filled, and why?

**Problem 3.** A buy order at \$30.50 (Order M, arrived first) and a buy order at \$30.55 (Order N, arrived second) are both resting when a matching sell order shows up for only one lot. Which one is filled first, and which priority rule is doing the work here?

**Problem 4.** A friend tells you: "I bought shares today, so there must have been more buyers than sellers." Explain precisely what is wrong with this statement, using the "two willing sides" idea from Theory Step 2.

**Problem 5.** Explain, step by step, what happens inside the exchange between the moment you click "buy" in a broker app and the moment your order either fills or starts resting in the book. Reference the matching engine and price-time priority explicitly.

**Problem 6.** Suppose an exchange decided to match orders in a random order instead of price-time priority. Name two specific bad consequences this would have for traders, connecting each to a specific incentive that price-time priority currently provides.

## Solutions

**Solution 1.** The exchange itself is a neutral matching mechanism — it holds no opinion and takes no position on price. It only pairs existing buy and sell orders that traders have chosen to submit. The price moves only because of what traders themselves are willing to pay or accept; the exchange just records and executes whichever match satisfies both sides' stated prices. The "mover" is always trader behavior (how aggressively they price their orders), never the exchange itself.

**Solution 2.** Order Y is filled first. Both orders are at the identical price (\$20.00), so price priority doesn't distinguish them — the tiebreaker is time priority, and Order Y arrived earlier (10:00:00.050 vs. 10:00:00.100).

**Solution 3.** Order N (\$30.55) is filled first. Even though Order M arrived earlier, a seller filling one buy order will always prefer to sell to whoever is offering to pay *more* — and Order N offers a higher price. This is price priority overriding time priority, exactly as in Theory Step 4/Example 3: price ranks above time, and time is only used to break ties between identical prices.

**Solution 4.** The statement conflates "a lot of buying activity happened" with "there were more buy shares than sell shares," but that's structurally impossible: every single share bought has exactly one share sold to match it, by definition of how a trade works (Theory Step 2). The number of shares bought always exactly equals the number of shares sold, every single day, for every single stock — that isn't a fact about market sentiment, it's a mechanical accounting identity. What the friend probably means is that buyers were more *eager* — willing to keep raising their bid price to convince sellers to sell — which is a real phenomenon, but it's about price aggressiveness, not there being literally more buyers than sellers in share-count terms.

**Solution 5.** Step 1: You submit the order in your broker's app, specifying stock, size, price/type. Step 2: Your broker transmits (routes) the order to an exchange (or another venue — see Lesson 7). Step 3: The exchange's matching engine checks the order book for a compatible order on the other side (a sell order if you're buying, at a price you're willing to pay or better). Step 4: If a compatible order exists, the matching engine executes the trade immediately, using price-time priority to decide exactly which resting order you get matched against if there are several candidates. Step 5: If no compatible order exists yet, your order is added to the book and rests there, waiting, ranked by price and then by arrival time among orders at the same price, until a matching order arrives or you cancel it.

**Solution 6.** First, random matching would remove the incentive to offer a competitive price: since a resting order at a worse price would have just as much chance of being picked as one at a better price, traders would have no mechanical reward for narrowing their price toward the other side, and the market would likely become less efficient (wider gaps between what buyers offer and sellers ask). Second, it would remove the incentive to arrive early and rest patiently: a trader who submitted an order first would have no better chance of getting filled than one who submitted an identical order moments before a match happened, discouraging the kind of steady, visible liquidity provision that keeps markets functioning (this connects directly to market-maker behavior, covered in Lesson 5).
