---
title: "Slippage, Market Impact, and Execution Cost"
order: 8
est_minutes: 28
---

## Theory

Every previous lesson has been building toward this one, one piece at a time: the order book and depth (Lesson 2), how market orders consume that depth (Lesson 3), the bid-ask spread as a baseline cost (Lesson 4), market makers managing inventory risk (Lesson 5), and how large orders themselves move prices (Lesson 6). This lesson finally puts a name and a number on the gap between "the price you expected" and "the price you actually got." That gap is called **slippage**, and the specific piece of it caused by your own order's size is called **market impact**. Together, these make up what desks call **execution cost** — arguably the single most practically important concept in this entire module for anyone who will actually place real trades.

**Step 1: Define slippage in the simplest possible terms — the difference between the price you expected and the price you got.**

Here's the plain-language version first. Imagine you check a stock's price on your screen — it says \$100.00 — and you decide to buy. By the time your order actually executes, a fraction of a second later, you end up paying \$100.06. That six-cent gap between what you expected and what you got is **slippage**. Formally:

$$\text{Slippage} = \text{Actual Execution Price} - \text{Expected (Reference) Price}$$

(with the sign flipped for a sell order, since a worse outcome for a seller is a *lower* execution price than expected). Slippage can be positive (worse than expected) or occasionally negative (better than expected, sometimes called "positive slippage" or "price improvement") — but on average, for orders that need immediacy, it tends to work against the trader, for reasons we're about to unpack.

**Step 2: Slippage has (at least) two distinct causes, and it's essential to tell them apart.**

This is the core insight of the whole lesson. Slippage isn't one single phenomenon — it's the combination of several separate effects, and conflating them leads to bad decisions about how to trade. Let's separate them out:

- **Cause 1 — The bid-ask spread (Lesson 4).** Even a tiny order suffers some slippage relative to the mid-price, simply because a market buy pays the ask (above mid) and a market sell receives the bid (below mid). This piece of slippage exists no matter how small your order is.
- **Cause 2 — Market impact (this lesson's main new idea).** This is the *additional* slippage that appears specifically because your order is large enough to consume more than just the best price level, walking down into worse levels of the book (Lesson 2, Example 2). Market impact grows with order size — a 100-share order might barely register it, while a 500,000-share order might move the price substantially.
- **Cause 3 — Price movement during the time your order takes to fill (sometimes called "timing risk" or, in this context, "latency slippage").** Even if your order is small, if the market itself moves between when you decided to trade and when your order actually reaches the exchange and executes, you'll experience slippage from that unrelated price movement — this isn't caused by your order's size at all, just by the passage of time in a moving market.

*Why this matters:* if you only think of slippage as one blob, you can't diagnose what's actually costing you money. A trader losing money to spread cost needs a different fix (e.g., use limit orders more) than a trader losing money to market impact (e.g., break orders into smaller pieces) or to timing risk (e.g., trade faster or more decisively). This module has, in fact, already built each of these three pieces separately — this lesson's job is mainly to name market impact precisely and show you how to estimate and manage it.

**Step 3: Market impact specifically — define it, then build the intuition for why it grows with size.**

**Market impact** is the portion of slippage caused directly by the size of your own order relative to the available depth in the book. Think back to Lesson 2's NUVA example: a 1,000-share market buy against a book with only 300 shares at the best ask had to walk through three price levels, producing an average price of \$24.573 against a top-of-book price of \$24.55 — that 2.3-cent gap is market impact, pure and simple, arising entirely from order size versus available depth, with no news and no time delay involved at all.

*What would go wrong if you got this backwards?* A trader might assume that because a stock's "price" is \$24.55, they can trade any quantity at that price. As you now know from Lesson 2 onward, this is false for any order that exceeds the size resting at the best level — and market impact is precisely the cost of that false assumption, quantified in dollars and cents.

**Step 4: A simple, useful way to estimate market impact cost before trading — comparing your order size to available depth.**

While real trading desks use far more sophisticated statistical models, the core intuition can be captured simply: market impact tends to be small when your order size is a small fraction of the available depth (or of the stock's typical daily trading volume), and grows as your order size becomes a large fraction of it. A widely used rough rule of thumb on trading desks (the "square-root law") is that market impact cost *per share* tends to scale with something like the square root of order size relative to typical volume, rather than growing in direct proportion — meaning doubling your order size less than doubles the impact cost per share, but because that higher per-share cost applies to every share, a 10x larger order produces dramatically more than 10x the total impact cost (roughly $10^{1.5} \approx 32$ times). The precise math behind this scaling is beyond this lesson's scope, but the qualitative lesson is critical: **bigger orders cost more per share, and disproportionately more in total, to execute**, which is exactly why large institutional traders break big orders into many smaller pieces spread out over time (a practice called "order slicing" or working an order via an execution algorithm) rather than sending the whole thing to the market at once.

**Step 5: How to reduce execution cost in practice — the direct, practical payoff of this entire module.**

Now that you can decompose execution cost into spread, market impact, and timing risk, you can see concretely how each lesson's tools help manage it:

- To reduce **spread cost**, use limit orders (Lesson 3) instead of market orders when you don't need instant execution, so you can potentially trade at the mid-price or better rather than always crossing the full spread.
- To reduce **market impact**, break large orders into smaller pieces over time, or route to venues designed to reduce visibility and impact, such as dark pools (Lesson 7), rather than sending the full size to one lit book at once.
- To reduce **timing risk**, act decisively once you've decided to trade, and be aware that during periods of high volatility (Lesson 6's fast-moving price discovery), the same delay produces much more potential slippage than during a calm period.

**Step 6: Execution cost is real money, and it compounds — this is why it's treated as seriously as the "idea" behind a trade.**

A trading strategy isn't just "buy when you think the price will go up" — every single trade you make pays some combination of spread, impact, and timing cost before you even find out if your idea was right. A strategy that correctly predicts price direction 55% of the time can still lose money overall if its average execution cost per trade exceeds its average edge per trade. This is precisely why professional trading desks employ dedicated execution specialists and sophisticated algorithms whose entire job is minimizing these costs — the "what to trade" decision and the "how to trade it" decision are treated as two genuinely separate, equally important skills.

## Examples

**Example 1: Decomposing slippage into spread and impact**

A trader sees stock RSTU quoted at bid \$90.00 / ask 90.10 (mid-price = 90.05) and wants to buy 2,000 shares. The book shows 400 shares at 90.10, 800 shares at 90.20, and 1,000 shares at 90.30. A market order for 2,000 shares fills: 400 at 90.10, 800 at 90.20, 800 at \$90.30.

$$\text{Average price} = \frac{400(90.10) + 800(90.20) + 800(90.30)}{2000} = \frac{36{,}040 + 72{,}160 + 72{,}240}{2000} = \frac{180{,}440}{2000} = 90.22$$

Total slippage relative to mid-price: $90.22 - 90.05 = 0.17$ per share. Of that, the spread alone accounts for $90.10 - 90.05 = 0.05$ (half the spread, the standard way to isolate the spread's contribution to a buy order relative to mid), leaving $0.17 - 0.05 = 0.12$ per share attributable to market impact from walking through the deeper, worse-priced levels.

![The \$0.17 total slippage splits into \$0.05 of spread cost and \$0.12 of market impact, stacked in one bar](/diagrams/stage-2/market-microstructure/11-slippage-decomposition.svg)

*Why this matters on a desk:* Separating the \$0.17 total slippage into a 0.05 spread component and a \$0.12 impact component tells the trader exactly where the cost came from — here, impact (from order size vs. depth) is more than twice as large as the spread cost, meaning the fix is to trade smaller and slower, not to worry about which venue has a tighter spread.

**Example 2: Comparing impact cost across two order sizes on the same book**

Stock VWXY has best ask \$60.00 with 1,000 shares available, then 60.05 with 2,000 shares, then \$60.10 with 3,000 shares. Compare a 1,000-share market buy to a 4,000-share market buy.

For 1,000 shares: fully filled at \$60.00, average price \$60.00, zero impact beyond the ask itself.

For 4,000 shares: 1,000 at \$60.00, 2,000 at 60.05, 1,000 at \$60.10:
$$\text{Average price} = \frac{1000(60.00) + 2000(60.05) + 1000(60.10)}{4000} = \frac{60{,}000 + 120{,}100 + 60{,}100}{4000} = \frac{240{,}200}{4000} = 60.05$$

![Average execution price rising from \$60.00 for a 1,000-share order to \$60.05 for a 4,000-share order](/diagrams/stage-2/market-microstructure/12-impact-vs-order-size.svg)

*Why this matters on a desk:* Even though the order is only 4x larger, notice the average price only rose 5 cents (from \$60.00 to 60.05) — but that 5 cents applies to all 4,000 shares, not just the extra ones, so the total impact cost ($4{,}000 \times 0.05 = 200$) is a real, calculable number a desk would compare against the expected profit of the trade idea before deciding whether to proceed, or whether to split the order instead.

**Example 3: Splitting an order to reduce impact**

Using the VWXY book from Example 2, suppose instead of sending the full 4,000 shares at once, a trader splits it into four separate 1,000-share orders, spaced out over an hour, giving the book time to refill with new resting sell orders between each piece (a realistic assumption for a liquid stock, since market makers, per Lesson 5, continuously replenish quotes). If each 1,000-share slice fills at approximately \$60.00–60.02 (since the book has time to recover to something close to its original depth between orders) rather than progressively walking up the same snapshot of the book, the trader's overall average price could come in meaningfully below the \$60.05 all-at-once average from Example 2.

*Why this matters on a desk:* This is the entire logic behind execution algorithms that "work" a large order over time instead of firing it all at once — trading off *speed* of execution against *market impact cost*, exactly the same fundamental trade-off between a market order and a limit order from Lesson 3, just applied at the level of an entire large trade rather than a single order.

## Problems

**Problem 1.** Define slippage in one sentence, and name the three distinct causes of slippage discussed in Step 2.

**Problem 2.** A stock's mid-price is \$75.00, best ask is 75.08. A trader's market buy order fills entirely at an average price of \$75.08 (small order, no impact). Compute the total slippage relative to mid-price, and state how much of it is attributable to the spread.

**Problem 3.** A book shows best ask \$12.00 (500 shares), then 12.04 (700 shares), then 12.10 (1,000 shares). A trader submits a market buy for 1,500 shares. Compute the average execution price and the total dollar market impact cost relative to what the trader would have paid if the entire order filled at the best ask price of \$12.00.

**Problem 4.** Explain why a trader who is only 55% accurate at predicting short-term price direction could still lose money overall, connecting your answer to execution cost.

**Problem 5.** A trader needs to sell 100,000 shares of a stock that typically trades only 200,000 shares a day (so this order is 50% of typical daily volume — very large). Explain, using the ideas from Steps 4–5, why sending the entire order as one market order would likely be a poor choice, and describe two alternative approaches that would likely reduce total execution cost.

**Problem 6.** A trader decides to buy a stock at 10:00:00 AM when it's quoted at \$40.00, but due to a slow internet connection, the order doesn't actually reach the exchange until 10:00:03 AM, by which point the price has moved to \$40.15 with no change in order size or book depth otherwise. Which of the three causes of slippage from Step 2 is responsible here, and why is it different from market impact?

## Solutions

**Solution 1.** Slippage is the difference between the price a trader expected to pay (or receive) and the price they actually got. The three causes are: (1) the bid-ask spread, which affects even small orders; (2) market impact, caused by an order's own size exceeding the depth available at the best price and having to walk into worse levels; and (3) timing risk (or latency slippage), caused by the price simply moving during the time between deciding to trade and the order actually executing.

**Solution 2.** Total slippage $= 75.08 - 75.00 = 0.08$ per share. Since this order was small enough to fill entirely at the best ask with no deeper levels touched, all of the slippage is attributable to the spread (specifically, half the full spread relative to mid, since mid sits exactly between bid and ask) — none of it is market impact, since no additional, worse price levels were needed.

**Solution 3.** The first 500 shares fill at \$12.00, the next 700 at 12.04, and the remaining 300 (of the 1,500 needed) at \$12.10:
$$\text{Average price} = \frac{500(12.00) + 700(12.04) + 300(12.10)}{1500} = \frac{6000 + 8428 + 3630}{1500} = \frac{18{,}058}{1500} = 12.0387$$
If the entire order had filled at \$12.00, total cost would have been $1500 \times 12.00 = 18{,}000$. The actual cost was $1500 \times 12.0387 \approx 18{,}058$ (matching the exact sum above). Market impact cost $= 18{,}058 - 18{,}000 = 58$, or about $0.0387$ per share.

**Solution 4.** Being right 55% of the time about direction means the trader's average gain per correct trade must outweigh the average loss per incorrect trade by enough to be net profitable before costs — but every single trade, win or lose, also incurs execution cost (spread, possibly market impact, possibly timing slippage). If that average execution cost per trade exceeds the strategy's average statistical edge (the expected profit purely from being right 55% of the time versus 50%), then the strategy loses money overall even though its directional predictions are genuinely better than a coin flip — the trading "idea" can be sound while the "how you trade it" erases all the value, exactly the distinction drawn in Step 6.

**Solution 5.** Sending the full 100,000 shares as a single market order would force it to walk through many price levels of the book (since the order is far larger than the depth likely resting at the best price for a stock with only 200,000 shares of typical daily volume), producing large market impact cost, and the visible presence of such a large order could also trigger the kind of adverse inference from other traders discussed in Lesson 6, worsening the price further before the order even finishes. Two better approaches: (1) split the order into many smaller pieces executed over the course of the day (or several days), giving the book time to refill with fresh liquidity between each piece, similar to Example 3; (2) route some or all of the order through a dark pool (Lesson 7), seeking a hidden counterparty for a large block without displaying the order's size to the public market in advance, reducing both the depth-driven and inference-driven components of impact.

**Solution 6.** This is timing risk (latency slippage), not market impact. Market impact is caused specifically by the trader's own order size exceeding the depth at the best price, forcing it into worse levels of the *same* book snapshot — but here, the order size and depth weren't the issue at all; the price simply moved on its own (for whatever underlying reason — new information, other traders' activity) during the three-second delay before the order even reached the exchange. The distinguishing test: market impact happens because of what your order does to the book at a single moment in time; timing risk happens because of what the book does on its own between the moment you decide to trade and the moment your order actually executes.
