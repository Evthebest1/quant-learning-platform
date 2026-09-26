---
title: "Trading Venues: Exchanges, ECNs, and Dark Pools"
order: 7
est_minutes: 24
---

## Theory

Every lesson so far has quietly assumed there's one single exchange where all the action happens. In reality, when you buy a share of a major U.S. stock, your order might get routed to any one of dozens of different competing venues — and understanding why more than one venue exists, and what distinguishes them, is essential before you can understand real-world order routing, execution quality, and why some large trades barely move the visible order book at all.

**Step 1: Start with the venue you already know — the "lit" public exchange.**

Everything covered in Lessons 1–6 describes what's called a **lit exchange** (or "lit market") — "lit" simply means the order book is publicly visible: anyone can see the bids, asks, and depth at every price level, in real time. The New York Stock Exchange and Nasdaq are the two most famous examples in the U.S. The core value of a lit exchange is transparency: because everyone can see the same book, price discovery (Lesson 6) happens out in the open, and the price-time priority rules (Lesson 1) are visibly and verifiably fair to everyone watching.

**Step 2: There isn't just one lit exchange — there are many, all competing for the same order flow.**

Here's the first genuinely new idea: in the U.S., stocks don't trade on a single exchange — they can trade on any of over a dozen registered exchanges (NYSE, Nasdaq, Cboe, IEX, and others), all simultaneously maintaining their own order books for the same stock. An **ECN** (Electronic Communication Network) is, functionally, very similar to an exchange for our purposes: an electronic venue that also matches buy and sell orders using largely the same price-time priority logic, though ECNs historically arose as private, technology-driven alternatives to the older, established exchanges, and some remain structured slightly differently (a few venues, for example, use an "inverted" fee model that pays the liquidity *taker* a rebate and charges the maker — the reverse of the more typical maker-rebate/taker-fee split from Lesson 5).

*Why this matters:* if you place an order, your broker doesn't just send it to "the" exchange — it decides, using a process called **order routing**, which specific venue (among many lit exchanges and ECNs, and the dark pools described next) is likely to give you the best execution at that moment. This is why the same stock can show slightly different best-bid/best-ask prices across different venues for brief instants, and why regulations require orders to be executed at no worse than the best available price across the whole landscape (the National Best Bid and Offer, or NBBO, protected in the U.S. by Regulation NMS's Order Protection Rule, alongside brokers' duty of best execution) rather than favoring one venue arbitrarily.

**Step 3: Now the genuinely new concept — a "dark pool" is a trading venue where the order book is deliberately not shown to the public.**

This is the idea most beginners find surprising, so let's build it carefully. A **dark pool** is a private trading venue where participants can submit buy and sell orders, and those orders can be matched against each other — but, unlike a lit exchange, the order book itself (the resting bids and asks, their sizes, and often even the fact that a trade occurred, until after the fact) is never displayed publicly before the trade happens. "Dark" refers to this lack of pre-trade visibility, in contrast to a "lit" exchange where everything is visible in advance.

**Step 4: Why would anyone want to trade somewhere nobody can see their order? Think back to Lesson 6, Example 2.**

Recall from the price discovery lesson: a very large order, when placed on a visible, lit exchange, can move the price against the trader simply by being seen — other participants may notice a huge resting sell order or a rapidly thinning book and infer that something is happening, adjusting their own orders in response and pushing the price further in an unfavorable direction before the large order even finishes executing. This effect specifically hurts institutional traders (large funds, pension managers) who need to buy or sell very large blocks of stock — a \$50 million order, if placed openly on a lit exchange, telegraphs "someone wants to trade \$50 million of this stock" to the entire market, inviting exactly the kind of adverse price movement described in Lesson 6.

Dark pools solve this specific problem: by hiding the order until after it matches, a large institutional trader can seek a counterparty for a big block trade without broadcasting their intentions to the whole market in advance, reducing the market-impact cost that visibility would otherwise cause. This is the single main reason dark pools exist and are used heavily by institutional trading desks.

**Step 5: Dark pools still follow rules and still eventually report trades — they're private in timing, not in existence.**

It's important not to over-extend the "hidden" idea: dark pools are regulated venues, and trades that occur inside them are still required to be reported to the public tape (a consolidated record of trades) shortly after execution — typically within seconds. What's hidden is the *pre-trade* information (the resting orders, their sizes, who's looking to trade) — not the *post-trade* record that a transaction occurred. This distinction matters: dark pools improve execution for large trades without eliminating overall market transparency or accountability.

**Step 6: Dark pools also change how price discovery works — they rely on lit markets for their reference price, they don't generate it independently.**

Here's a subtlety worth flagging: most dark pool trades are matched at a price derived from the lit market (very commonly, the midpoint between the current best bid and best ask on the public exchanges — the "mid-price" concept from Lesson 4). This means dark pools are, in a sense, "price takers" rather than "price makers": they depend on lit exchanges to establish the reference price through open price discovery (Lesson 6), and then let institutional traders transact large size around that reference price without adding their own visible supply/demand signal to the public book. *What would go wrong if you got this backwards?* If every venue were dark, there would be no visible order book anywhere for anyone to reference — price discovery, as described in Lesson 6, depends fundamentally on a critical mass of activity happening in full public view. This is exactly why some regulators cap how much of total trading volume is allowed to migrate into dark venues (the EU does this under MiFID II/MiFIR; the U.S. has no hard cap but monitors dark volume closely) — too much darkness would degrade the very price discovery process that dark pools themselves rely on.

**Step 7: Putting the whole landscape together.**

A modern stock doesn't trade in one place — it trades across a fragmented landscape of multiple competing lit exchanges and ECNs (all publicly visible, all price-time priority matching engines, as in Lessons 1–3) plus a layer of dark pools operating alongside them (privately matching large orders, typically at prices referenced from the lit markets). Retail orders (yours and mine) are, in the U.S., mostly routed by brokers to large wholesale market makers that fill them off-exchange at or better than the NBBO (the rest go to whichever lit venue currently offers the best visible price), while large institutional orders are frequently routed first through dark pools, seeking a hidden match before resorting to the lit market and potentially causing the kind of price impact described in Lesson 6.

## Examples

**Example 1: The same stock, slightly different prices across venues**

At a given instant, stock EFGH shows best bid \$67.20 / best ask 67.24 on Exchange A, but best bid 67.21 / best ask 67.25 on Exchange B (a different, competing lit exchange). A broker routing a market buy order for a retail client is required to seek out the best available price across all lit venues — here, Exchange A's ask of 67.24 is better (lower) than Exchange B's \$67.25, so the order is routed to Exchange A.

![A broker's order routed to whichever of several competing exchanges or a dark pool currently offers the best price](/diagrams/stage-2/market-microstructure/10-venue-routing-map.svg)

*Why this matters on a desk:* This is NBBO protection in action from Step 2 — order routing isn't arbitrary, it's a search across a fragmented set of venues for the best currently available price, happening automatically and near-instantly behind the scenes every time you place an order.

**Example 2: An institutional block trade using a dark pool**

A pension fund needs to sell 2 million shares of stock IJKL, currently quoted at \$80.00 bid / 80.04 ask on the lit market, with only about 5,000 shares of depth at each nearby price level. Placing this order directly on the lit exchange would walk through hundreds of price levels (as in Lesson 2's depth example, but far more extreme) and likely crash the visible price well below 80.00 before completing. Instead, the fund routes the order to a dark pool, where it's matched — invisibly, before execution — against a large institutional buyer also looking for size, at the current lit-market midpoint of 80.02. The 2-million-share trade executes in one shot at \$80.02, and only afterward is it reported to the public tape.

*Why this matters on a desk:* The fund achieved a price far better than what walking through the visible order book would have produced, and it avoided signaling its selling intention to the broader market in advance — directly illustrating why dark pools exist (Step 4).

**Example 3: Dark pool volume depending on lit market price discovery**

Suppose, hypothetically, that 90% of all trading in a particular stock happened in dark pools, leaving only a thin, barely-updated lit order book. New earnings news breaks. Because so little trading happens in the visible lit market, there are too few active participants repricing bids and asks in public for the market to efficiently discover the stock's new fair value (recall Lesson 6, Step 6, on liquidity's role in price discovery accuracy) — and since dark pool trades reference the lit market's midpoint (Step 6), the dark pool trades themselves end up referencing a stale, poorly-informed price.

*Why this matters on a desk:* This illustrates exactly why regulators are cautious about dark pool volume growing too large relative to lit volume — dark pools are a genuinely useful tool for reducing market impact on big trades, but they are structurally dependent on a healthy, sufficiently active lit market to generate the reference prices they use.

## Problems

**Problem 1.** Explain the core difference between a "lit" exchange and a "dark pool," focusing specifically on what information is or isn't visible, and when.

**Problem 2.** A retail trader's broker sees best ask \$45.10 on Venue X and best ask \$45.08 on Venue Y for the same stock. Which venue should the broker route a market buy order to, and what rule requires this?

**Problem 3.** Explain, step by step, why a very large institutional order is more likely to receive a worse average price on a lit exchange than in a dark pool, referencing the "walking down the book" mechanic from Lesson 2.

**Problem 4.** A dark pool trade for stock MNOP executes at \$55.00. Explain where that \$55.00 price most likely came from, given that dark pools don't independently discover prices the way lit exchanges do.

**Problem 5.** Explain why some regulators (e.g., in the EU) restrict the fraction of total trading volume that can occur in dark pools, connecting your answer to Lesson 6's discussion of liquidity and accurate price discovery.

**Problem 6.** A new trader claims: "Dark pools let big traders hide their trades from the public forever." Correct this claim, using the distinction between pre-trade and post-trade transparency from Step 5.

## Solutions

**Solution 1.** On a lit exchange, the order book — every resting bid and ask, at every price level, with its size — is publicly visible in real time before any trade happens (pre-trade transparency); this is what allows public price discovery (Lesson 6) to occur openly. In a dark pool, that same pre-trade information (resting orders, sizes, intentions) is hidden from public view; only after a trade executes is it reported to the public tape. The difference is entirely about pre-trade visibility, not about whether trades are ultimately disclosed at all.

**Solution 2.** The broker should route to Venue Y, since \$45.08 is a better (lower) price for a buyer than \$45.10. This is required by NBBO protection (the National Best Bid and Offer, enforced by Regulation NMS's Order Protection Rule together with the broker's duty of best execution), which obligates executing at the best price currently available across the fragmented landscape of competing venues, rather than defaulting to any single exchange.

**Solution 3.** On a lit exchange, a very large order must match against the visible depth in the book level by level; if the order size exceeds what's available at the best price, it "walks down the book" (Lesson 2) into progressively worse price levels, and because the order's size and progress are visible to other participants in real time, they may adjust their own quotes in anticipation, worsening the price even further (Lesson 6, Step 4). In a dark pool, the order is never displayed before it matches, so it can be paired directly against another large hidden order (often at the lit market's current midpoint) without ever being exposed to the visible book's limited depth or to other traders reacting to its presence — avoiding both the depth-driven and the inference-driven components of price impact.

**Solution 4.** The \$55.00 dark pool execution price most likely came from a reference calculation based on the concurrent lit market — most commonly the midpoint between the best bid and best ask currently quoted on the public lit exchanges at the moment of the match (Lesson 4's mid-price concept). Dark pools generally don't generate an independent price through their own open competition of orders; they borrow the reference price that lit market price discovery has already established.

**Solution 5.** Accurate price discovery (Lesson 6) depends on having enough participants actively posting and adjusting visible orders in the lit market so that new information gets reflected in prices quickly and reliably. If too much trading volume migrated into dark pools, the lit market would have thinner books and less active quoting (lower liquidity, as in Lesson 5), making price discovery slower and less accurate — and since dark pools themselves rely on the lit market's midpoint as their reference price (Step 6), a degraded lit market would mean dark pool trades were increasingly referencing a stale or unreliable price, undermining the whole system, including the dark pools' own execution quality. Where regulators cap dark pool volume (as the EU does), they do so specifically to preserve a sufficiently robust, informative lit market.

**Solution 6.** The claim is incorrect: dark pools hide orders only *before* they execute (pre-trade transparency is what's suppressed), but once a trade completes, it must still be reported to the public tape, typically within seconds, becoming part of the public record just like a lit-exchange trade. What a dark pool actually provides is protection from having your *intentions* (the resting order, before it's filled) visible to others who might trade against you unfavorably — it does not provide permanent secrecy about the fact that a trade occurred.
