---
title: "Feature Engineering from Order-Book Data"
topic_tag: "ai-ml"
---

The limit order book is the most detailed data most traders will ever see: every resting buy and sell order, every cancellation, every trade, often with microsecond timestamps. It is also one of the few places in finance where machine learning has a genuinely strong signal to work with, because short-horizon price moves are partly driven by the mechanics of the book itself. But raw order-book messages are useless to a model. The value is created in feature engineering: turning a stream of events into numbers that capture pressure, liquidity, and intent. This article builds the core features from scratch with a small worked example, then covers why a good prediction here still may not be a tradeable one.

## The raw material

At any moment, the book has a best bid (the highest price someone will buy at), a best ask (the lowest price someone will sell at), and queues of size at each price level. Take a single snapshot:

| Side | Price | Size (shares) |
|---|---|---|
| Ask | 100.02 | 200 |
| Bid | 100.00 | 800 |

Plus deeper levels behind these, which we will ignore for now. From this snapshot alone, several useful features follow.

## Feature 1: Mid-price and spread

The **mid-price** is the average of the best bid and best ask: $(100.00 + 100.02)/2 = 100.01$. The **spread** is the difference: 0.02, which here is 2 ticks if prices move in increments of 0.01.

The spread is a feature in its own right. Wide spreads indicate uncertainty or thin liquidity, and they tend to precede larger price moves. It is also the cost of trading immediately, which will matter a lot at the end.

## Feature 2: Queue imbalance

Look at the sizes. There are 800 shares wanting to buy at the best bid and only 200 wanting to sell at the best ask. The **queue imbalance** summarizes this:

$$I = \frac{Q_{\text{bid}} - Q_{\text{ask}}}{Q_{\text{bid}} + Q_{\text{ask}}} = \frac{800 - 200}{800 + 200} = 0.6$$

It ranges from $-1$ (all size on the ask) to $+1$ (all size on the bid). The intuition is mechanical: the ask queue of 200 shares can be consumed by a few buy orders, after which the best ask moves up. The bid queue of 800 takes much more selling to exhaust. So the next price change is more likely to be up. Across many markets, queue imbalance is one of the most reliable short-horizon predictors of the direction of the next mid-price move.

## Feature 3: Microprice

The mid-price treats both sides as equal. The **microprice** weights each side's price by the *opposite* side's size, giving a better estimate of where the "fair" price sits:

$$P_{\text{micro}} = \frac{P_{\text{ask}} \, Q_{\text{bid}} + P_{\text{bid}} \, Q_{\text{ask}}}{Q_{\text{bid}} + Q_{\text{ask}}} = \frac{100.02 \times 800 + 100.00 \times 200}{1000} = 100.016$$

The microprice is pulled toward the ask because the bid side is heavier, consistent with the imbalance. The gap between microprice and mid, here 0.006 or 0.6 cents, is itself a feature: a rough short-term prediction of which way the mid will drift.

## Feature 4: Order flow imbalance

Snapshots miss what is *changing*. Order flow imbalance (OFI) measures net pressure from events over a short interval. In its simplest form, when the best prices do not change, it is the change in bid size minus the change in ask size.

Suppose over one second the bid queue grows from 800 to 1,100 shares (+300), and the ask queue shrinks from 200 to 50 (−150), with best prices unchanged. Then

$$\text{OFI} = \Delta Q_{\text{bid}} - \Delta Q_{\text{ask}} = 300 - (-150) = 450$$

Positive OFI means buying pressure is building: buyers are adding and sellers are being consumed or cancelling. When the best price itself moves, the full definition adds rules for those events, but the idea is the same. Aggregated over a few seconds, OFI tends to be strongly related to contemporaneous price changes and somewhat predictive of the next ones.

## More features worth building

- **Depth features:** total size in the top 5 or 10 levels on each side, and imbalance computed on that deeper book.
- **Trade features:** signed trade volume (buyer-initiated minus seller-initiated) over recent windows; the size of the most recent trades relative to typical size.
- **Event intensity:** number of messages, cancellations, or trades per second. Bursts often precede volatility.
- **Time since last price change:** a stale price is more likely to jump.
- **Cancellation ratios:** heavy cancellation on one side can signal that the displayed size is not real intent.

Each should be computed at several time scales (say, 100 milliseconds, 1 second, 10 seconds), since different horizons capture different participants.

## Normalization and hygiene

Order-book features are wild in scale. One stock's typical queue is 300 shares, another's is 300,000. Raw sizes do not transfer across instruments or even across times of day. Use ratios (imbalance is already one), divide sizes by a rolling average of queue size, or express spread in ticks rather than currency. Otherwise a model learns "this is a big stock" rather than "there is buying pressure."

Timestamps are the other trap. Messages have an exchange timestamp and a time your system received them. A feature built on exchange time can look predictive in a backtest because it uses information your strategy would have received later. At this horizon, a few milliseconds of latency can separate a real signal from a mirage. Build features using the time you would actually have known each event.

Finally, remember that consecutive samples are extremely correlated. Millions of rows from one trading day are not millions of independent observations. Split training and test data by day, never randomly by row.

## The catch: prediction versus profit

Here is the uncomfortable part. In our example, the microprice suggests the mid will move up by about 0.6 cents. The spread is 2 cents. If you buy at the ask and later sell at the bid, you pay roughly the full spread, 2 cents, for a round trip. A correctly predicted 0.6 cent move loses money.

This is typical. Order-book features often predict price direction impressively well, often clearly better than a coin flip over the next few price changes, yet the predicted moves are smaller than the cost of crossing the spread. The signal is real, but it is only valuable to someone who does not pay the spread:

- **Market makers** use it to decide when to quote, where to quote, and when to cancel stale quotes before being picked off.
- **Execution algorithms** use it to time orders: wait a few seconds to buy when imbalance says the price is about to tick down, or buy now when it is about to tick up.

For a student, this makes order-book modelling a great learning project and a poor stand-alone trading strategy. Build the features, measure how well they predict, and then always compare the predicted move to the spread before calling it an edge.

## Takeaways

- The raw order book becomes useful through features that capture pressure and liquidity.
- Queue imbalance ($0.6$ in the example) and microprice (100.016 versus a mid of 100.01) are simple, strong predictors of the next move.
- Order flow imbalance measures changing pressure, not just a static snapshot.
- Normalize sizes, build features on receive-time timestamps, and split data by day.
- Predicted moves are often smaller than the spread; the features pay off mainly for market making and execution.
