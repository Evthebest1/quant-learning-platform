---
title: "Order Types: Market, Limit, Stop, and Beyond"
order: 3
est_minutes: 28
---

## Theory

Now that you know exchanges are matchmakers (Lesson 1) and that unmatched orders sit in a sorted order book (Lesson 2), the natural next question is: what exact instructions can you actually give the exchange? The instruction you attach to an order — called the **order type** — is the single biggest lever you control as a trader. Get it wrong, and you can pay far more than you intended, or miss a trade entirely, or get a fill at a moment you never wanted one. Let's build these up one at a time, from simplest to most nuanced.

**Step 1: The market order — "fill me now, whatever the price."**

The simplest possible instruction you can give an exchange is: "I want to buy (or sell) this quantity immediately, at whatever price is currently available." This is called a **market order**. It has no price attached at all — you're not naming a number, you're just naming a quantity and a direction (buy or sell).

Here's the plain-language intuition: imagine you walk up to a fruit stand and just say "give me five apples," without asking the price first. You'll get five apples, but you had no control over what you paid for them. That's a market order.

Formally: a market order instructs the exchange to match immediately against the best available price(s) on the opposite side of the book, consuming as much depth as needed until the full quantity is filled (recall Lesson 2's "walking down the book" example).

*Why this matters / what goes wrong if you get it backwards:* A market order guarantees you a fill (assuming there's anyone at all on the other side), but it does *not* guarantee a price. If you fire off a large market order into a thin book, you can pay dramatically more than the quoted top-of-book price — this is exactly the market impact effect from Lesson 2, Example 2, and it's the whole subject of Lesson 8. Beginners often assume "market order" means "get the price I see on my screen." It doesn't — it means "get whatever price it takes to fill me completely, right now."

**Step 2: The limit order — "fill me only at this price or better."**

The second-simplest instruction flips the guarantee: instead of guaranteeing a fill, you guarantee a price ceiling (if buying) or floor (if selling). This is a **limit order**: you name both a quantity *and* a specific price, and you tell the exchange, "only execute this if you can do so at my price or better — otherwise, just let it sit and wait."

Back to the fruit stand: this time you say, "I'll buy apples, but only if they're \$1 or less each." If the stand is selling apples at \$1.20, you don't buy anything yet — you just wait (or leave). That's a limit order: it protects your price, at the cost of not guaranteeing you actually get a trade.

Formally: a **limit buy order** at price $P$ will only execute at $P$ or lower; if no seller is currently offering at $P$ or lower, the order rests in the order book (as a new bid) until either a matching seller arrives, the price you set becomes reachable, or you cancel it. A **limit sell order** at price $P$ works the mirror way — it only executes at $P$ or higher.

*Why this matters:* Limit orders are what actually *populate* the order book you learned to read in Lesson 2 — every bid and ask sitting in that book is somebody's resting limit order. Market orders, by contrast, never sit in the book; they consume it instantly. This is a crucial mental model: limit orders supply liquidity (they wait, patiently offering a price to whoever wants to trade against them), while market orders take liquidity (they immediately consume whatever is resting). This "maker vs. taker" distinction resurfaces directly in Lesson 5 on market makers.

**Step 3: The stop order — a limit or market order that stays dormant until a trigger price is touched.**

Both order types above are active the instant you submit them. But sometimes you want an order that does nothing *until* the price moves to a certain level, and only then springs into action. This is a **stop order** (sometimes called a "stop-loss order" when used to limit losses on a position you already hold).

Plain-language intuition: imagine telling a friend, "if the price of this stock ever drops to \$40, sell my shares" — you're not selling now, you're setting a trap that triggers automatically later, in case things go badly while you're not watching.

Formally, a stop order has a **stop price** (the trigger) and, once triggered, converts into either a market order or a limit order:

- A **stop-market order**: once the stock trades at or through your stop price, the order instantly becomes a market order — guaranteeing a fill, but (as in Step 1) not guaranteeing the exact price you get, especially if the price is moving fast when the trigger fires.
- A **stop-limit order**: once triggered, it becomes a limit order at a price you also specify — guaranteeing a price ceiling/floor, but (as in Step 2) not guaranteeing you get filled at all, especially if the price gaps past your limit before it can be matched.

*What would go wrong if you got this backwards?* A common and costly mistake is using a stop-market order expecting it to protect you at exactly your stop price. In a fast-moving, low-liquidity moment, the price can blow straight through your stop level before the resulting market order finds a match, and you can be filled meaningfully worse than the stop price you set. Understanding that "stop" only controls *when* the order activates, not *what price you get*, is essential before you ever place one with real money.

**Step 4: Time-in-force instructions — how long an order stays alive.**

Separate from *what* triggers an order and *what price* it accepts, you also need to tell the exchange *how long* the instruction should remain valid. This is called **time-in-force**. The most common settings:

- **Day order:** stays active only until the end of the current trading day; if unfilled, it's automatically canceled.
- **Good-'til-canceled (GTC):** stays active across multiple days until it either fills or you manually cancel it.
- **Immediate-or-cancel (IOC):** execute whatever portion can be filled immediately, and cancel the rest — nothing is left resting in the book.
- **Fill-or-kill (FOK):** execute the entire order immediately in full, or cancel the whole thing — no partial fills allowed.

*Why this matters:* Time-in-force and order type are independent choices you combine — you might place a "limit order, good-'til-canceled" or a "limit order, immediate-or-cancel." Professional desks use IOC/FOK constantly when they want to test for available liquidity without leaving a visible trace resting in the book (a concept that connects to the "hidden" order behavior discussed in Lesson 7 on dark pools).

**Step 5: Putting the pieces together — every order is a combination of these choices.**

Every order you'll ever place is really answering three independent questions: (1) What triggers it — immediately, or only once a stop price is touched? (2) What price constraint applies once active — none (market) or a specific limit? (3) How long should it remain valid — day, GTC, IOC, FOK?

![Every order answers three independent questions: trigger, price limit, and duration](/diagrams/stage-2/market-microstructure/04-order-type-decision-tree.svg)

Seeing order types as combinations of these three dimensions, rather than as an unrelated list to memorize, is what lets you reason about brand-new or exotic order types you'll encounter later in your trading career without having to look each one up from scratch.

## Examples

**Example 1: Market order consuming depth**

Recall the NUVA book from Lesson 2:
```
ASKS
Price   Size
$24.55   300
$24.58   600
$24.60   900
```
A trader submits a market buy order for 400 shares. The first 300 fill at \$24.55, and the remaining 100 fill at \$24.58. There was no way to avoid this — a market order accepts whatever price is required to complete the fill.

*Why this matters on a desk:* Traders who need guaranteed, immediate execution (e.g., closing a position before market close, or reacting to breaking news) accept this price uncertainty as the cost of speed and certainty of fill.

**Example 2: Limit order resting, then filling later**

A trader places a limit buy order for 200 shares of NUVA at \$24.52 — a price better than nothing currently offers (best ask is 24.55), so it doesn't fill immediately; it rests as a new best bid, ahead of the existing 24.50 bid from Lesson 2. Ten minutes later, a seller places a market sell order for 150 shares. Because 24.52 is now the best bid, the seller's order matches against it — 150 of the trader's 200 shares fill at \$24.52, and 50 shares remain resting in the book, still waiting.

*Why this matters on a desk:* This shows the two-sided nature of limit orders: they trade off *certainty of execution* (you don't know if or when you'll get filled) for *certainty of price* (you know exactly what you'll pay if you do). It also shows partial fills are normal and expected.

**Example 3: A stop-market order triggering during a fast drop**

A trader owns shares of a stock currently trading at \$60.00 and places a stop-market sell order with a stop price of 58.00, intending to limit losses. News breaks, and the price drops rapidly: 59, 58.50, 58.00 (trigger touched — the stop order becomes a live market sell order), but by the time it reaches the book and matches, the best bid has already fallen further to 57.40 because other sellers reacted at the same instant.

![Price dropping from \$60 through the \$58 stop trigger to an actual fill of \$57.40](/diagrams/stage-2/market-microstructure/05-stop-order-gap.svg)

The trader's shares sell at 57.40, not \$58.00.

*Why this matters on a desk:* This is the single most important thing to understand about stop-market orders before relying on one to "protect" a position: the stop price is a trigger, not a guarantee. In fast or thin markets, the realized fill can be meaningfully worse than the stop level — a gap traders call "slippage on the stop," which previews the general slippage concept covered fully in Lesson 8.

## Problems

**Problem 1.** Explain the core trade-off between a market order and a limit order in one or two sentences.

**Problem 2.** A stock's book shows best ask \$15.00 (200 shares) then \$15.05 (500 shares). A trader submits a market buy for 500 shares. Compute the number of shares filled at each price and the average price paid.

**Problem 3.** A trader submits a limit sell order for 300 shares at \$15.10, when the best bid is 14.95 and best ask is \$15.00. Will this order fill immediately, partially, or not at all? Explain why, and describe what happens to the order.

**Problem 4.** Explain the difference between a stop-market order and a stop-limit order, and describe one specific scenario where each type could fail to behave the way a beginner might naively expect.

**Problem 5.** A trader wants to guarantee they get either the entire 1,000-share order filled right now at a price no worse than \$40.00, or nothing at all (no partial fill, nothing left resting). Name the exact order type and time-in-force combination that achieves this, and explain why each of the other combinations you can think of would fail to achieve it.

**Problem 6.** A trader places a GTC limit buy order for 100 shares of a stock at \$25.00 on Monday. The stock doesn't trade anywhere near 25.00 all week. On Friday, unrelated news causes the price to briefly crash to \$24.80 before recovering. Walk through, step by step, what happens to this order and why — referencing time-in-force explicitly.

## Solutions

**Solution 1.** A market order guarantees you get filled (assuming a counterparty exists) but does not guarantee the price you'll pay, since it accepts whatever price is needed to complete the full quantity. A limit order guarantees the price you'll pay (or better) but does not guarantee you'll get filled at all, since it only executes if a matching counterparty exists at or better than your specified price.

**Solution 2.** The first 200 shares fill at \$15.00 (exhausting that level), and the remaining 300 shares fill at \$15.05. Average price:
$$\text{Average price} = \frac{200(15.00) + 300(15.05)}{500} = \frac{3000 + 4515}{500} = \frac{7515}{500} = 15.03$$
So the average price paid is \$15.03, higher than the \$15.00 top-of-book price the trader might have naively expected.

**Solution 3.** It will not fill at all initially — a limit sell at \$15.10 only executes at 15.10 or higher, but the best bid (the highest price any buyer is currently offering) is only 14.95, well below 15.10. Since there's no compatible buyer, the order rests in the book as a new ask, sitting above the existing best ask of 15.00, waiting until either a buyer is willing to pay \$15.10 or more, or the trader cancels it.

**Solution 4.** A stop-market order, once triggered, becomes a market order — it guarantees a fill but not a price; a beginner might expect to get filled at exactly the stop price, but in a fast-moving or thin market the actual fill can be noticeably worse (see Example 3). A stop-limit order, once triggered, becomes a limit order at a specified price — it guarantees a price ceiling/floor but not a fill; a beginner might expect the stop to always "save" them once triggered, but if the price gaps down past the limit price before the order can match (e.g., stop at \$58, limit at 57.90, but the price crashes straight through to \$56 with no trades in between), the order simply sits unfilled while the price continues moving away, providing no protection at all.

**Solution 5.** A limit order at \$40.00 with fill-or-kill (FOK) time-in-force. FOK requires the entire order to execute immediately and completely at the specified price or better, or the whole order is canceled with nothing resting — exactly the "all or nothing, right now, at a guaranteed price" requirement. A plain market order would guarantee the fill and immediacy but not the \$40.00 price ceiling. A plain limit order (day or GTC) could get a partial fill and leave the rest resting rather than canceling everything. An immediate-or-cancel (IOC) limit order would allow a partial fill (executing whatever portion is available immediately and canceling only the unfilled remainder) rather than requiring all-or-nothing — so it fails the "entire order or nothing" requirement that only FOK satisfies.

**Solution 6.** Step 1: The order is submitted Monday as good-'til-canceled (GTC), meaning — unlike a day order — it does not expire at the end of Monday's session; it remains live across multiple trading days. Step 2: Tuesday through Thursday, the price never reaches \$25.00 or below, so the order simply continues resting in the book, unfilled, exactly as it did on Monday — GTC orders don't need to be resubmitted each day. Step 3: On Friday, the price crashes to 24.80, which is below the trader's 25.00 limit — since a limit buy order executes at the limit price or better (lower), and 24.80 is better than 25.00 for a buyer, the order becomes matchable, and it fills (fully or partially, depending on available size) during the brief crash — most likely at exactly \$25.00, because a resting limit order is filled at its own limit price when sellers hit it on the way down, not at the lower prices the stock trades through afterward. Step 4: Once filled, the order is removed from the book; if only partially filled, the unfilled remainder continues resting under the same GTC instruction unless the trader cancels it.
