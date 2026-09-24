---
title: "Why Liquidity Vanishes in a Crisis"
topic_tag: "markets"
---

In calm markets, liquidity feels like a permanent feature, like tap water. You can sell a large position in a big stock or a major bond future in seconds, at a price very close to the last trade. Then a crisis hits, and the tap runs dry. Spreads widen many times over, order books thin out, and prices gap from one level to the next with little trading in between. This is not bad luck. It is a predictable consequence of who provides liquidity and what they need in order to keep providing it.

## What liquidity really is

Liquidity is the ability to trade a meaningful size quickly without moving the price much. It has three dimensions:

- **Tightness**: how narrow the bid-ask spread is.
- **Depth**: how much size sits at or near the best prices.
- **Resilience**: how quickly the book refills after a large trade.

Most of the time, this liquidity is supplied by **market makers and other short-term liquidity providers** posting limit orders. Crucially, they are not obligated (in most markets) to keep quoting. They choose to, as long as the expected profit from the spread outweighs the risks they take. When those risks rise, they quote less. That single fact explains most of what happens in a crisis.

## A worked example: depth disappears

Consider a hypothetical stock with the bid side of the book looking like this in a calm market: 5,000 shares at each price level, levels one cent apart, starting at \$100.00. You need to sell 20,000 shares.

- Calm market: you sell 5,000 at each of \$100.00, \$99.99, \$99.98, and \$99.97. Average price: \$99.985. Cost relative to the best bid: 1.5 cents per share.

Now a crisis. Liquidity providers pull back. The book now has only 1,000 shares per level, and levels are five cents apart, still starting at \$100.00 for the sake of comparison (in reality the whole price would likely have fallen too).

- Crisis market: you must walk down 20 levels, from \$100.00 to \$99.05. Average price: \$99.525. Cost: 47.5 cents per share.

The cost of the same trade rose by a factor of more than 30. And this understates reality, because in a real crisis the book does not stand still while you trade. Other sellers are competing to hit the same bids, and resilience collapses: consumed levels do not refill.

## Why providers pull back

Several forces hit liquidity providers at once in a crisis:

1. **Volatility raises inventory risk.** A market maker holding shares for a few seconds or minutes risks the price moving against it. When volatility doubles, that risk doubles. To stay compensated, spreads must widen or size must shrink.
2. **Adverse selection rises.** In a crisis, a larger share of order flow comes from traders who know something, or who are being forced to sell, and the price keeps moving in their direction. Market makers who keep buying from panicking sellers accumulate losing inventory.
3. **Risk limits bind.** Liquidity providers work within risk limits based on volatility and losses. When volatility jumps, the same position suddenly uses more of the limit, so they must shrink, often at the worst moment.
4. **Funding and margin tighten.** Clearinghouses and brokers raise margin requirements when volatility rises. Providers need more capital for the same positions, and capital is precisely what is scarce.
5. **Correlations spike.** Positions that normally hedge each other stop doing so. Diversified inventory becomes concentrated risk.

Each of these alone would reduce liquidity. Together, they can make it evaporate.

## The feedback loop

The dangerous part is that liquidity and prices interact. A simplified version of the spiral:

1. Prices fall and volatility rises.
2. Margin requirements increase and losses erode capital.
3. Leveraged holders are forced to sell to meet margin calls.
4. Liquidity providers, facing the same pressures, step back.
5. Forced selling into a thin market pushes prices down further.
6. Return to step 1.

This loop, sometimes called a **liquidity spiral**, links two things that are easy to think about separately: **market liquidity** (how easily assets trade) and **funding liquidity** (how easily traders can borrow). In a crisis they collapse together and feed each other. Assets that were considered perfectly safe can become hard to sell, not because their fundamental value changed, but because everyone who would normally buy them is also trying to raise cash.

## Liquidity is a crowded trade

Another lesson: the positions hardest to exit in a crisis are often the ones everyone holds. If thousands of funds hold the same popular strategy and all need to cut risk at once, they are all sellers and nobody is a buyer. A position that looked liquid based on normal daily volume can be impossible to exit at anything close to its marked price, because normal volume was built on a mix of buyers and sellers that no longer exists.

This is also why **historical liquidity statistics are misleading**. Average spreads and average volumes are measured mostly in calm conditions. The liquidity you will actually face when you most need to trade is the crisis liquidity, which is much worse and correlated with your losses.

## What this means for a quant

Practical implications for building strategies:

- **Stress-test transaction costs.** Backtest with spreads and impact several times higher in volatile periods, not just average costs.
- **Size positions to crisis liquidity.** Ask how many days it would take to exit at, say, 10% of volume if volume halved and spreads tripled.
- **Beware short-volatility-like payoffs.** Strategies that earn small steady returns by providing liquidity, collecting premium, or harvesting carry are often implicitly short crisis liquidity. They lose precisely when liquidity disappears.
- **Keep cash buffers.** Margin calls arrive when markets are worst. Being forced to sell at the bottom is how good strategies die.
- **Liquidity provision can be an edge.** The flip side: those with capital and nerve to supply liquidity in a crisis are paid unusually well for it, if they can survive the drawdown.

## Takeaways

- Liquidity has three parts: tight spreads, deep books, and fast recovery after trades.
- Most liquidity is supplied voluntarily by providers who withdraw when risk rises.
- In a hypothetical example, thinner, wider-spaced levels raised the cost of selling 20,000 shares from 1.5 cents to 47.5 cents per share.
- Volatility, adverse selection, risk limits, margin, and correlation spikes all push providers out at once.
- Market liquidity and funding liquidity can spiral down together through forced selling.
- Size positions and model costs for crisis liquidity, not average liquidity.
