---
title: "The Overnight Gap"
topic_tag: "trader-thinking"
---

A stock closes at \$60. Overnight, the company announces that a major product is being recalled. The next morning the stock opens at \$54, down 10%, without ever trading at any price in between. That is a **gap**: a jump from one price to another with no chance to act in the middle. Gaps are where many risk assumptions quietly fail, because most tools traders use to limit losses assume prices move continuously. This article looks at how different desks think about gap risk before and after it happens.

## Step 1: Why gaps break stop-losses

Consider a trader with a \$1 million account who follows a common rule: never risk more than 1\% of the account, \$10,000, on one idea. They buy the stock at \$60 and put a stop-loss at \$57, 5% below. The position size that risks \$10,000 on a 5% drop is

$$
\frac{10{,}000}{0.05} = 200{,}000
$$

so they buy \$200,000 of stock. The plan: if the stock falls to \$57, sell and lose \$10,000.

Then the stock opens at \$54. The stop order triggers at the open, but it becomes a market order and fills around \$54, not \$57. The loss is 10\% of \$200,000, or \$20,000: **double the planned risk.** Nothing went wrong with the order; the stop simply cannot protect against a move that skips over it.

The lesson is uncomfortable but important: a stop-loss controls risk only while the market is open and moving continuously. Overnight, over weekends, and around scheduled events, a stop is a guess, not a guarantee.

## Step 2: The stat-arb PM and overnight exposure

A stat-arb PM holds hundreds of positions overnight, every night. Gaps on single names are a constant feature of their P&L. They manage the risk structurally rather than trade by trade:

- **Diversification.** With 300 positions each sized at a fraction of a percent of capital, a 10% gap on one name costs a few basis points of the book. Single-name gaps are expected and absorbed.
- **Event calendars.** Scheduled events (earnings, drug trial results, regulatory decisions) are known sources of gaps. Many PMs automatically shrink or exit positions before them.
- **Separate intraday and overnight returns.** Research often finds that returns during the trading day and returns overnight behave differently: different average drift, different volatility, different responses to signals. A PM who models them separately can hold positions when the overnight risk is worth taking and flatten when it is not. This split is a useful exercise when working through the Backtesting and Strategy Evaluation module.
- **Stress tests.** The PM asks: what happens if my five largest positions each gap 20% against me tonight? If the answer threatens the fund, positions are too concentrated.

## Step 3: The options trader: gaps and gamma

For options traders, gap risk is the reason gamma exists as a concept at all. An options trader who is **short gamma** (for example, short puts) makes steady money from time decay as long as moves are small. They hedge by adjusting their stock position as the price moves. But they can only hedge while the market is open.

Suppose an options trader is short puts on this stock and hedged at the \$60 close. The overnight gap to \$54 means their delta changed dramatically, and they never got the chance to re-hedge along the way. They wake up with a large loss that no amount of good hedging could have prevented. The time decay they collected over the previous weeks might be wiped out in one morning.

This is also why options traders pay close attention to **weekend and holiday risk**. Options lose time value across the weekend, but gaps are also more likely when markets are closed for longer. Pricing that trade-off properly is part of the craft covered in the Options, Greeks and Volatility module.

Conversely, a trader who is **long gamma** (long options) loves gaps. They paid time decay for exactly this kind of jump. Buying a put before an uncertain event is the cleanest way to own gap protection, because a put's payoff does not care whether the price moved continuously or jumped.

## Step 4: The market maker at the open

For market makers, the open after a gap is one of the riskiest moments of the day. Overnight orders, stop orders and news-driven orders all pile into the opening auction. Price discovery is messy: nobody is sure yet whether \$54 is the right price or whether \$52 or \$57 is.

Market makers typically:

- **Quote wider and smaller** in the first minutes after a gapped open.
- **Use the opening auction imbalance** data to see which side is heavier before committing capital.
- **Reduce inventory quickly** if they end up with a large position from the auction.

A trader watching the first fifteen minutes will often see spreads several times wider than normal, then narrow as the price settles.

## Step 5: The macro trader and market-wide gaps

For a macro trader, single-stock gaps are noise. Market-wide gaps are not. When something happens while one major market is closed (a policy announcement over a weekend, a geopolitical event during another region's trading hours), whole indices and currencies can gap.

Macro traders manage this with instruments that trade nearly around the clock, such as index futures and major currency pairs. They can react to news overnight rather than waiting for the cash equity market to open. They also think about **which positions they carry into weekends**: a large directional bet held from Friday close to Monday open has more gap risk than the same position held from Tuesday to Wednesday.

## Step 6: What actually reduces gap risk

Putting the desks together, the practical tools are:

1. **Smaller position sizes** for anything held overnight, sized for the gap, not the stop.
2. **Options for protection**, since they pay off on jumps.
3. **Diversification**, so single-name gaps hurt a little rather than a lot.
4. **An event calendar**, and reduced exposure before known catalysts.
5. **Honest stress tests** that assume the stop does not fill.

## Takeaways

- A gap skips over your stop: the \$57 stop filled at \$54 and doubled the planned \$10,000 loss.
- Size overnight positions for plausible gaps, not for where the stop sits.
- Short-gamma option positions cannot be hedged through a gap; long options are the cleanest gap protection.
- Market makers quote wide and small after a gapped open while price discovery settles.
- Diversification and event-calendar discipline are the main structural defenses for systematic books.
