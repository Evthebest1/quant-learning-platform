---
title: "How Futures Roll Works"
topic_tag: "markets"
---

A stock can be held forever. A futures contract cannot. Every futures contract has an expiry date, after which it either settles in cash or requires physical delivery of the underlying: barrels of oil, bushels of wheat, bonds. Almost nobody trading futures for investment or speculation wants a tanker of crude arriving at their door, so before expiry they close the expiring contract and open the next one. This is the **roll**, and it quietly determines a huge part of the returns of anyone who holds futures for longer than a few weeks.

## The futures curve

At any time, several contracts on the same underlying trade side by side, one for each delivery month. Plotting their prices against expiry gives the **futures curve** (or term structure). Two shapes matter:

- **Contango**: later contracts are more expensive than nearer ones. The curve slopes up.
- **Backwardation**: later contracts are cheaper than nearer ones. The curve slopes down.

Why would the curve slope at all? For financial futures, the answer is mostly **cost of carry**. A futures price reflects the spot price plus the cost of financing a position until expiry, minus any income the asset pays (such as dividends on a stock index). For commodities, storage costs push toward contango, while a scarcity premium for having the physical good now (the **convenience yield**) pushes toward backwardation. The companion article on commodities explains why these forces matter so much more there.

## What rolling actually is

Suppose you want continuous exposure to crude oil via futures. You buy the front-month contract. As its expiry approaches, you:

1. Sell the front-month contract you hold.
2. Buy the next contract out.

Those two legs are usually executed together as a **calendar spread**, a single order to sell one month and buy another at a price difference. Exchanges list calendar spreads as instruments in their own right, so you can trade the roll in one transaction rather than risk the price moving between legs.

Rolling is usually done in a window before expiry, often several days before the last trading day or the first notice day for physically delivered contracts, because liquidity migrates to the next contract and holding into the delivery period can obligate you to take delivery.

## Roll yield: where the money goes

Here is the crucial insight. When you roll, you sell one price and buy another. If the curve is in contango, you sell cheap and buy expensive. Each roll, your position buys fewer contracts per dollar than before.

Hypothetical example: a commodity's front-month future is at \$70 and the next month is at \$72. The spot price stays at \$70 all year, and the curve keeps exactly the same shape. Each month, the contract you bought at \$72 drifts down to \$70 as it becomes the front month (futures converge toward spot as expiry approaches). So every month you lose:

$$\frac{72 - 70}{72} \approx 2.78\%$$

Over twelve monthly rolls, your investment is multiplied by:

$$\left(\frac{70}{72}\right)^{12} \approx 0.713$$

That is a loss of about 28.7% in a year in which **the spot price did not change at all**. This is the famous puzzle of commodity funds that "track" a commodity which ends the year flat while the fund falls sharply. The fund is not broken; it is paying the contango. That slow loss is called **negative roll yield**.

The reverse is also true. In backwardation, you sell the expensive near contract and buy the cheaper far one, and as it rises toward spot you earn a positive roll yield. Historically, some of the returns of long commodity futures strategies have come from periods of backwardation, not from spot prices rising.

## Excess return versus spot return

This is why commodity and futures indexes report returns in pieces:

- **Spot return**: the change in the underlying spot price.
- **Roll return**: the gain or loss from rolling along the curve.
- **Collateral return**: interest earned on the cash backing the position (futures require only margin, so the rest of the capital sits in short-term instruments).

A futures investor's total return is roughly the sum of all three. When people say "commodities returned X%," you should always ask which of these they mean.

## Rolling in practice

Several practical details matter for anyone building a futures strategy:

- **Continuous price series.** To backtest a futures strategy you need a long price history, but each contract only lives a few months. You must stitch contracts into a continuous series. If you just paste them end to end, every roll creates an artificial price jump equal to the calendar spread. Standard fixes are back-adjusting (shifting past prices by the roll gap) or ratio-adjusting. Get this wrong and your backtest will "trade" on phantom jumps.
- **Roll timing.** Big index funds roll on published schedules. Because the timing is predictable, other traders can position ahead of the roll, which can make the roll more expensive for the index funds. Some funds spread their roll over several days or choose which contract to hold to reduce this effect.
- **Which contract to hold.** Holding further-out contracts can reduce roll costs when the front of the curve is steepest, at the cost of liquidity and tracking.
- **Carry as a signal.** The slope of the curve itself is information. Strategies that go long assets in backwardation and short assets in contango, across many markets, are a well-known carry strategy family.

## The bigger lesson

Roll is a clean example of a general principle: **the instrument you hold is not the thing you are trying to get exposure to.** An oil futures position is not the same as owning oil. A volatility futures product is not the same as owning volatility. The mechanics of the wrapper, whether rolling, financing, or rebalancing, can dominate returns over long horizons. Always ask what you actually own and what it costs to keep owning it.

## Takeaways

- Futures expire, so long-term holders must repeatedly roll: sell the expiring contract, buy the next.
- The futures curve is in contango when later contracts cost more, backwardation when they cost less.
- In contango, rolling sells low and buys high; a static curve with a \$70 front and \$72 second month costs about 28.7% a year even with a flat spot price.
- In backwardation, rolling earns a positive roll yield.
- Futures returns decompose into spot, roll, and collateral returns; know which one is being quoted.
- Backtests need properly adjusted continuous series, or roll gaps create phantom returns.
