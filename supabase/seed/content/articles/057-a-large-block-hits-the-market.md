---
title: "A Large Block Hits the Market"
topic_tag: "trader-thinking"
---

A pension fund needs to sell 2 million shares of a stock that normally trades 4 million shares a day. The stock is at \$50, so the order is worth \$100 million, and it equals half a day of the entire market's volume. The fund cannot just press "sell." How this block gets turned into cash, and who ends up on the other side, is a good lens on how different desks think about liquidity, information and risk.

## Step 1: The seller's problem

The seller faces a trade-off that sits at the heart of the Execution Algorithms module:

- **Sell fast**, and you push the price down. Every share you sell eats through the order book, and other traders see heavy selling and step back.
- **Sell slowly**, and you reduce that impact, but you stay exposed to the stock's random moves for longer. You also give other traders more time to notice what you are doing.

A standard rule of thumb for market impact is the **square-root law**: the cost of a trade grows with the square root of its size relative to daily volume. One common form is

$$
\text{impact} \approx c \,\sigma_{\text{daily}} \sqrt{\frac{Q}{V}}
$$

where $Q$ is the order size, $V$ the daily volume, $\sigma_{\text{daily}}$ the stock's daily volatility and $c$ a constant around 0.5 to 1. With daily volatility of 2%, $Q/V = 0.5$ and $c = 0.5$:

$$
0.5 \times 2\% \times \sqrt{0.5} \approx 0.71\%
$$

On \$100 million, that is roughly \$700,000 of expected cost. It is an estimate, not a law of physics, but it gets the order of magnitude right. The seller now has two main routes.

## Step 2: Route one, the algorithm

The first option is to work the order through an execution algorithm. If the algo participates at 20% of volume, it needs

$$
\frac{2{,}000{,}000}{0.20 \times 4{,}000{,}000} = 2.5 \text{ days}
$$

to finish. That is two and a half days of exposure to market moves, news and anyone who spots the pattern. Sophisticated high-frequency firms look for exactly this footprint: a persistent seller slicing orders at regular intervals. Good algos randomize their timing and use dark pools to hide, but a seller of half a day's volume will be noticed eventually.

## Step 3: Route two, the risk trade

The second option is to call a bank or a large market maker and ask for a **risk price**: a single price at which the dealer buys all 2 million shares right now. The seller gets immediacy and certainty. The dealer gets the whole problem.

This is where the market maker's thinking comes in. The dealer asks:

1. **How long to unwind?** Same arithmetic as the seller: two to three days at a reasonable participation rate.
2. **What is the risk while holding it?** A \$100 million position with 2\% daily vol has a one-day standard deviation of about \$2 million. Over three days, the risk is larger. The dealer needs to be paid for carrying that.
3. **Is the seller informed?** This is the big one. If the seller knows something bad about the company, the price will keep falling after the trade and the dealer loses. A pension fund rebalancing its portfolio for asset-allocation reasons is probably uninformed. A hedge fund dumping a position the day before earnings might not be.
4. **Can I hedge?** The dealer can short a sector ETF or index futures to strip out market risk, leaving only the stock-specific part.

Suppose the stock last traded at \$50.00 and the dealer bids \$48.90, a 2.2% discount. That covers expected impact on the unwind, a charge for holding risk, and a buffer against adverse selection. The seller compares this to the roughly 0.71% expected impact of working the order. The risk bid is more expensive, but it is certain and immediate. A seller who fears information leakage, or who must be out today, may take it.

## Step 4: The stat-arb PM on the other side

When the block prints (often reported to the tape shortly after), stat-arb and short-term trading desks react.

A large block trade that drives the stock down 2% with no news is often a **liquidity event**, not an information event. That pattern tends to partially revert: the price was pushed away from fair value by someone who needed to trade, and it drifts back once the pressure is gone. Short-term reversal is one of the oldest stat-arb signals, covered in the Statistical Arbitrage and Signals module.

But the PM does not buy blindly. They check:

- **Was there news?** If the stock is down on a real announcement, the move may be information, and reversal is less likely.
- **Did peers move?** If the whole sector is down, the "dislocation" might be a sector move, not a liquidity push.
- **Is more selling coming?** If the dealer who bought the block is now unwinding it, there is still supply overhang. The PM may wait for that to clear.

The reversal trade works on average, over many events. On any single event, it is a probabilistic bet.

## Step 5: The macro view

A single block rarely matters to a macro trader. But patterns of blocks do. If large holders are selling blocks across a whole sector over several weeks, that can signal a shift in institutional positioning. Macro traders who track fund flows, ETF redemptions and block activity are watching for these regime-level shifts, not individual trades.

## Step 6: How it plays out

The pension fund accepts the risk bid at \$48.90. The dealer hedges with a sector ETF and unwinds the stock over three days at an average of \$49.30. The stock itself recovers to \$49.60 over the week. The dealer made about 0.8\% on the position before hedging costs: fair pay for holding \$100 million of risk and the chance the seller knew something.

The stat-arb PM who bought around \$49 captured a small reversal. The pension fund paid more than the algo would have cost on average, but got certainty and no information leakage, which was the point.

## Takeaways

- Large orders face a trade-off between market impact (going fast) and timing risk (going slow).
- The square-root law gives a quick impact estimate: roughly $c\,\sigma\sqrt{Q/V}$.
- A risk trade sells immediacy: the dealer's discount pays for unwind cost, holding risk and adverse selection.
- Dealers care most about whether the seller is informed; uninformed flow gets better prices.
- Blocks without news often partially revert, which is the basis of short-term reversal signals.
