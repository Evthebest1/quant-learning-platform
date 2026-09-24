---
title: "Who Is on the Other Side of Your Trade"
topic_tag: "markets"
---

Every trade has two sides. When you buy, someone sells, and when you sell, someone buys. That sounds obvious, but it has an uncomfortable implication: whenever you think a stock is cheap enough to buy, another participant has decided it is expensive enough to sell at the same price. Before you trade, it is worth asking who that person is and why they are willing to take the opposite view. Sometimes the answer is harmless. Sometimes the answer is "someone who knows more than you."

## The main species of market participant

Markets are an ecosystem. Roughly, the participants fall into a handful of groups, each with different motives:

- **Market makers**: firms that continuously post bids and offers and earn the spread. They do not want a view on direction; they want to buy and sell roughly equal amounts and pocket the difference.
- **Long-term institutional investors**: pension funds, mutual funds, insurers. They trade in large size to rebalance portfolios, invest inflows, or pay redemptions. Their trades are often driven by cash flows, not short-term forecasts.
- **Index funds and passive vehicles**: they trade because an index changed, because money came in, or because a rebalance date arrived. Their demand is predictable in timing and largely insensitive to price.
- **Hedge funds and proprietary traders**: they trade because they believe they have an edge, from fundamental research, statistical signals, or speed.
- **Hedgers**: companies and funds reducing a risk they already carry, such as an airline buying fuel futures or an exporter selling a foreign currency forward. They accept a small expected cost in exchange for less risk.
- **Retail investors**: individuals, trading in small size, with a mix of motives from long-term saving to speculation.

The key distinction for a quant is not who these groups are but **why they trade**. Some trade for reasons unrelated to the future price (liquidity needs, hedging, index changes). Others trade because they have information about the future price.

## Informed versus uninformed flow

Market microstructure theory draws a sharp line between **informed** and **uninformed** (or "noise") traders. An uninformed trader buys because they received a bonus or a pension contribution, not because they know the stock will rise. An informed trader buys because they have reason to believe the price is too low.

To a market maker, uninformed flow is profitable and informed flow is poison. Here is a hypothetical example. A market maker quotes a stock at \$50.00 bid and \$50.02 offer, so it earns 1 cent per share (half the spread) relative to the midpoint on each trade. Suppose it trades 1,000 shares with various counterparties:

- 900 shares go to uninformed traders. The price does not move afterward, so it earns 1 cent on each: 900 × 0.01 = \$9.
- 100 shares go to informed traders, who were right: the price moves 10 cents against the market maker afterward. It loses 10 cents on each: 100 × 0.10 = \$10.

Net result: a \$1 loss, even though 90% of its trades were profitable. This is **adverse selection**, and it is why spreads exist at all. The spread is not a fee a market maker charges for fun; it is the minimum price it needs to break even against the fraction of traders who know more than it does. When a market maker suspects more informed traders are around, such as before an earnings announcement, it widens its spread or shrinks its size.

## What this means when you trade

Flip the perspective. When you place an order, you are one of those counterparties. If your order fills instantly and the price immediately moves against you, you were likely the uninformed side of an informed trade. If you post a limit order to buy and it fills, ask why: it fills precisely when someone was eager to sell at that price, which is more likely to happen just before the price falls. This effect is sometimes called the **winner's curse of limit orders**: you tend to get filled when you would rather not have been.

A simple test of any strategy is to look at what happens to prices in the seconds, minutes, and days after your fills. If the price systematically moves against you right after you trade, your counterparties are, on average, better informed than you, and your apparent edge is probably being eaten by them.

## Where your edge can actually come from

If the market is full of informed traders, how does anyone make money? Because not everyone is trading on information about the future price. A durable edge usually comes from one of these:

1. **Providing a service others will pay for.** Market makers provide immediacy and are paid the spread. Liquidity providers during index rebalances absorb large, predictable, price-insensitive flows and are paid a small concession for it.
2. **Taking risks others want to shed.** Hedgers pay a premium to offload risk. Whoever takes that risk earns the premium over time, while bearing the losses in bad periods. Many risk premia in futures and options markets work this way.
3. **Better information or processing.** Faster data, better models, alternative datasets, or simply more careful analysis. This is the most competitive category, and the one where you must be most honest about who else is chasing the same signal.
4. **Behavioral and structural constraints on others.** Some investors cannot hold certain assets, must sell when a bond is downgraded, or must buy when an index adds a stock. Their constraints create predictable price pressure.

The first two are the most reliable for a newcomer, because they do not require you to be smarter than the smartest person in the market. They require you to be willing to do something others would rather pay to avoid.

## Reading the room

A useful habit: before placing any trade, write down in one sentence who you think is on the other side and why they are happy to trade with you. "An index fund that must sell this stock today regardless of price" is a satisfying answer. "Someone who does not realize earnings will beat expectations" is a weak one, because you should ask why you know that and they do not. "I have no idea" is the most common answer, and a warning sign.

The Market Microstructure module formalizes these ideas with models of informed trading, where the spread and price impact emerge naturally from the mix of informed and uninformed participants.

## Takeaways

- Every trade has a counterparty who took the opposite view at the same price; always ask who they are.
- Participants differ mainly in why they trade: liquidity needs, hedging, index mechanics, or information.
- Market makers profit from uninformed flow and lose to informed flow; the spread is their protection against adverse selection.
- If prices move against you right after your fills, your counterparties are likely better informed than you.
- Durable edges often come from providing liquidity or absorbing risk others want to shed, not from out-predicting everyone.
- Before trading, state in one sentence who is on the other side and why; if you cannot, be cautious.
