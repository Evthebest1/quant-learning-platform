---
title: "What Actually Happens When You Click Buy"
topic_tag: "markets"
---

You open a brokerage app, type in 100 shares, and tap "Buy." Half a second later a notification says your order filled. It feels like a single event, but in that half second your order passed through at least four different businesses, a chain of risk checks, a routing decision, a matching engine, and a clearing process that will not actually finish until the next business day. If you want to trade systematically, you need to know every link in that chain, because each one is a place where money leaks out of your returns.

## Step 1: The broker receives and checks your order

Your order first lands at your broker's servers. Before anything leaves the building, the broker runs pre-trade risk checks: Do you have the cash or margin to pay for this? Is the quantity absurd (a "fat finger")? Is the price wildly away from the current market? Is the stock halted? Regulators require brokers to run these checks, because a broker that sends a bad order to an exchange is on the hook for it.

Your order also carries a type. The two basic ones are:

- **Market order**: "Buy 100 shares now, at whatever price is available." Guarantees execution, not price.
- **Limit order**: "Buy 100 shares, but pay no more than \$100.01." Guarantees price, not execution.

This distinction matters more than it looks. A market order is a request to consume whatever liquidity is sitting in the market. A limit order that does not immediately match becomes liquidity itself, resting in the book for someone else to hit.

## Step 2: The routing decision

Next, the broker decides where to send the order. In most developed equity markets, a single stock trades on many venues at once: several exchanges, plus off-exchange venues such as dark pools and wholesale market makers. The broker's smart order router looks at the prices available across venues and chooses a destination.

For retail orders in some markets, the answer is often "a wholesaler": a large market-making firm that pays the broker for the right to fill its customers' orders. This is called payment for order flow. The wholesaler fills your order internally, usually at or slightly better than the best public price, and profits from the spread on a large volume of small, mostly uninformed orders. Whether this is good or bad for retail investors is a real debate; the key fact is that your order may never touch an exchange at all.

Institutional orders go through more elaborate routers that slice large orders into small pieces, hide them, and spray them across venues to avoid moving the price. The Market Microstructure module covers these execution algorithms in depth.

## Step 3: The matching engine

Suppose your order does go to an exchange. There it meets the **limit order book**: the list of all resting buy orders (bids) and sell orders (asks), sorted by price and then by time of arrival. Here is a hypothetical snapshot for a stock:

| Side | Price | Shares |
|---|---|---|
| Ask | 100.03 | 200 |
| Ask | 100.02 | 60 |
| Bid | 100.00 | 150 |
| Bid | 99.99 | 400 |

The best bid is \$100.00 and the best ask is \$100.02, so the spread is 2 cents and the midpoint is \$100.01.

Your market order for 100 shares arrives. The matching engine applies price-time priority: it fills you against the best-priced sell orders first, and among orders at the same price, the oldest first. There are only 60 shares at \$100.02, so you take all of them, then take 40 more from the \$100.03 level. Your average price is:

$$\frac{60 \times 100.02 + 40 \times 100.03}{100} = 100.024$$

Compared with the midpoint of \$100.01, you paid 1.4 cents per share more, or \$1.40 on the whole order. That gap has two parts: half the spread (1 cent, the price of immediacy) and market impact (the extra 0.4 cents from walking one level deeper into the book). On 100 shares it is trivial. On 100,000 shares, it is the single biggest cost many strategies face.

The whole match takes microseconds. The exchange then publishes the trades to the public data feed and sends an execution report back to your broker, which forwards it to your app.

## Step 4: Clearing and settlement

At this point you "own" the shares in the sense that the trade is locked in. But no shares and no cash have actually moved yet. That happens in two further stages:

1. **Clearing**: the trade is reported to a central counterparty (a clearinghouse). The clearinghouse steps into the middle, becoming the buyer to every seller and the seller to every buyer. It nets all of a firm's trades for the day into one obligation per stock and collects margin to cover the risk that someone defaults before settlement.
2. **Settlement**: the actual exchange of cash for shares, on the books of a central securities depository. In US equities this now happens one business day after the trade (T+1); many other markets settle on T+2.

Your broker handles all of this. You typically see the shares in your account immediately, because the broker is extending you that view while settlement catches up. The companion article on clearing and settlement walks through why this plumbing exists and what happens when it breaks.

## Where the costs hide

Put the chain together and you can see every place a trade costs money:

- **Explicit costs**: commissions (often zero for retail now) and exchange or regulatory fees, which are small per share.
- **Spread**: crossing from mid to the ask costs half the spread every time you trade with a market order.
- **Market impact**: large orders walk the book and push the price against you, and the effect partly persists after you finish.
- **Timing and opportunity cost**: a limit order may not fill at all, and the stock can run away from you while you wait.
- **Information leakage**: sophisticated participants can detect a large order being worked and trade ahead of it.

A quant strategy that looks profitable in a backtest using midpoint prices can become a loser once these costs are applied. A strategy that trades a 20-cent-average-profit signal but pays 3 cents of spread and impact on each side keeps 14 cents; a strategy with a 4-cent edge and the same costs loses money. This is why every serious backtest models transaction costs explicitly, and why so much quant effort goes into execution rather than prediction.

## Why this matters for you

Knowing the plumbing changes how you think about strategies. Short-horizon signals live or die on execution quality. The choice between market and limit orders is really a choice between paying the spread and taking on the risk of not filling. And "the price" of a stock is not one number: it is a bid, an ask, and a stack of depth behind each, all of which move while your order is in flight.

## Takeaways

- A single click passes through broker risk checks, a routing decision, a matching engine, and a clearing and settlement process.
- Market orders guarantee execution but not price; limit orders guarantee price but not execution.
- Exchanges match by price-time priority; a market order larger than the top level walks the book and pays impact.
- Your fill versus the midpoint measures your real trading cost: half-spread plus impact.
- Trades lock in instantly but settle later (T+1 or T+2), via a clearinghouse that nets and guarantees them.
- Transaction costs routinely decide whether a backtested edge survives in live trading.
