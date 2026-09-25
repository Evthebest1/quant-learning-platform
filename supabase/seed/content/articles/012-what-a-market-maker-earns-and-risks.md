---
title: "What a Market Maker Earns and Risks"
topic_tag: "markets"
---

Market makers look like they have the easiest job in finance: quote a price to buy slightly below a price to sell, and collect the difference all day. In reality, the spread is a thin margin earned on enormous volume, and it is constantly under attack from two directions: traders who know more than you, and prices that move while you are holding inventory. Understanding a market maker's profit and loss is one of the best ways to understand how markets actually work, because almost every trade you will ever make has one of these firms on the other side.

## The revenue line: capturing the spread

A market maker posts a **bid** (the price at which it will buy) and an **offer** or ask (the price at which it will sell). If a stock's bid is \$39.99 and its offer is \$40.01, the midpoint is \$40.00 and the spread is 2 cents. Each time someone sells to the market maker at the bid or buys from it at the offer, the market maker earns roughly half the spread, 1 cent, measured against the midpoint.

That is tiny, so the business depends on volume. A hypothetical market maker that trades 2 million shares a day in this stock collects:

$$
2{,}000{,}000 \times 0.01 = 20{,}000
$$

so about \$20,000 per day of **gross spread capture**. In some markets, exchanges also pay a small rebate to whoever posts resting orders, which adds to this line. That rebate exists because exchanges want visible liquidity on their books.

Note what is missing: a view on direction. A pure market maker does not want to be long or short. It wants to buy and sell roughly equal amounts and be paid for standing in the middle.

## Cost 1: adverse selection

The gross number assumes the price does not move after each trade. It does. Some counterparties trade because they have better information, and after trading with them, the price tends to move against the market maker. The companion article on who is on the other side of your trade covers this in detail. The key point here is that adverse selection is not an occasional loss. It is a steady tax on the whole business.

Suppose, hypothetically, that adverse selection eats 40% of gross spread capture. Then:

- Gross capture: \$20,000
- After adverse selection: $20{,}000 \times 0.6 = 12{,}000$, so \$12,000
- Exchange and clearing fees, say 0.2 cents per share: $2{,}000{,}000 \times 0.002 = 4{,}000$, so \$4,000
- Net trading profit: \$8,000 per day

Over 250 trading days that is \$2 million a year from one stock, before technology, staff and capital costs. Spread this across hundreds or thousands of instruments and the business can be large. But every line is a thin margin, and a small change in adverse selection can flip the whole thing to a loss. If it rose from 40\% to 60\%, capture after adverse selection would drop to \$8,000 and net profit would halve to \$4,000. At 80%, capture would only cover fees and net profit would be zero.

This is why market makers obsess over **markouts**: measuring where the price is 1 second, 10 seconds and 1 minute after each fill. Markouts tell them which flow is profitable to trade against and which is toxic.

## Cost 2: inventory risk

Buys and sells never arrive perfectly balanced. A wave of sellers arrives and the market maker ends up holding 50,000 shares it did not particularly want. Until it sells them, it is exposed to the price.

Here is the uncomfortable arithmetic. 50,000 shares at \$40 is \$2 million of stock. If the stock moves 2% in a day, a normal-sized move for many stocks, that inventory gains or loses:

$$
50{,}000 \times 40 \times 0.02 = 40{,}000
$$

so about \$40,000. That is five days of net spread profit from the example above, gained or lost on one ordinary price move. Inventory risk is the main way a market maker can have a bad day, and occasionally a catastrophic one.

## How market makers manage inventory

Market makers use a few standard tools to keep inventory small:

- **Quote skewing.** If the firm is long too much stock, it lowers both its bid and its offer slightly. A lower offer attracts buyers who take inventory off its hands; a lower bid discourages more sellers. Prices move its inventory back toward zero without paying to cross the spread.
- **Size management.** It shows less size on the side that would add to its position, and more on the side that would reduce it.
- **Hedging.** A market maker in hundreds of stocks can hedge its net market exposure with index futures or ETFs. An options market maker hedges delta with the underlying stock. Hedging turns a large directional risk into a smaller residual one, at the cost of paying some spread on the hedge.
- **Widening or pulling quotes.** When volatility jumps or news is due, inventory risk and adverse selection both rise, so the spread widens or the firm steps back. This is why liquidity often disappears exactly when people want it most.

A simple model captures the trade-off. The spread a market maker needs grows with volatility (inventory risk per unit of time), with the share of informed flow (adverse selection), and with how long it expects to hold inventory before offloading it. When any of those rises, so does the spread you pay.

## Other risks that do not show up in the daily P&L

- **Technology risk.** A market maker quotes thousands of prices per second. A bug that quotes the wrong price, or keeps quoting after a data feed stalls, can lose more in minutes than the firm earns in a year. Serious firms invest heavily in pre-trade risk checks and kill switches.
- **Competition.** If several firms quote the same instrument, spreads compress toward the minimum any of them can survive on. The margin goes to whoever has the lowest costs and the best adverse-selection filtering.
- **Gap risk.** Prices can jump overnight or on news with no chance to trade in between. Inventory held into a jump cannot be hedged at the old price.

## What this means for you as a trader

When you pay the spread, you are paying for a real service: immediate execution, and someone else bearing inventory and information risk. When spreads widen, it is not market makers being greedy; their costs just rose. And if you post limit orders yourself, you become a part-time market maker, exposed to the same two enemies: you get filled most often by people who know more than you, and you hold the position while the price moves.

## Takeaways

- Market makers earn roughly half the spread per share traded, a thin margin that only works at large volume.
- Adverse selection, losing to better-informed traders, is a constant tax on that revenue, measured with markouts.
- Inventory risk is the dominant source of big losses: one ordinary price move on unwanted inventory can wipe out days of profit.
- Quote skewing, size management, hedging and widening spreads are the main tools for controlling inventory.
- Spreads widen when volatility, informed flow or expected holding time rise, which is why liquidity dries up in stress.
- Posting limit orders makes you a small market maker with the same risks.
