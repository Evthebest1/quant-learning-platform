---
title: "How ETFs Create and Redeem Shares"
topic_tag: "markets"
---

An exchange-traded fund looks like a stock: it has a ticker, trades all day, and has a bid and an ask. But it holds a basket of other securities, and its value should track that basket. What stops an ETF's price from drifting away from the value of what it owns? The answer is an elegant arbitrage mechanism called **creation and redemption**, run by a small group of specialist firms. Understanding it explains why most ETFs trade very close to fair value, and why a few occasionally do not.

## Two prices for one fund

Every ETF has two relevant numbers:

- **Market price**: what the ETF's shares trade for on the exchange, set by supply and demand.
- **Net asset value (NAV)**: the value of the fund's holdings per share, computed from the prices of the underlying securities. During the day, an estimate of this (often called the indicative value) is published frequently.

When the market price is above NAV, the ETF trades at a **premium**. When it is below, it trades at a **discount**. For a large, liquid ETF holding liquid stocks, these gaps are typically tiny. The reason is that a specific group of firms can profit whenever they are not.

## Authorized participants

The fund sponsor does not sell ETF shares to the public one at a time. Instead, it deals only with a few large institutions called **authorized participants** (APs), usually big banks or market-making firms. APs can do something nobody else can: exchange baskets of securities for new ETF shares with the fund, or vice versa.

- **Creation**: the AP delivers a specified basket of the underlying securities (plus a small cash component) to the fund. In return, the fund issues a large block of new ETF shares, called a **creation unit**, often tens of thousands of shares.
- **Redemption**: the AP delivers a creation unit of ETF shares back to the fund, which cancels them and hands the AP the underlying basket.

Crucially, these exchanges happen at NAV. The fund does not care whether the ETF trades at a premium or discount on the exchange; it just swaps baskets for shares at fair value.

## The arbitrage, with numbers

Suppose, hypothetically, an ETF's NAV is \$50.00 per share, but strong buying demand has pushed its market price to \$50.10. A creation unit is 50,000 shares. An AP can:

1. Buy the underlying basket in the market for 50,000 × \$50.00 = \$2,500,000.
2. Deliver the basket to the fund and receive 50,000 new ETF shares.
3. Sell those ETF shares on the exchange at \$50.10.

Gross profit: 50,000 × \$0.10 = \$5,000, before trading costs and the fund's creation fee. In practice, APs and market makers do this continuously and hedge in real time, so they act the moment the premium exceeds their costs. The effect of selling ETF shares pushes the price down toward NAV; the effect of buying the basket pushes NAV up slightly. The gap closes.

If the ETF trades at a discount instead, the AP does the reverse: buys cheap ETF shares on the exchange, redeems them to the fund for the more valuable basket, and sells the basket. That buying lifts the ETF price back toward NAV.

In practice most day-to-day ETF trading never triggers creation or redemption at all. Buyers and sellers simply trade with each other, and market makers hedge their ETF inventory with the underlying stocks or futures. Creation and redemption is the **backstop** that anchors the price; it only needs to be used at the margin.

## Why ETFs can be tax efficient

A side effect of redemption "in kind" (baskets of securities rather than cash) is tax efficiency in some jurisdictions. When a traditional mutual fund meets redemptions, it may have to sell holdings for cash, realizing capital gains that are passed on to all remaining investors. An ETF can instead hand out securities to the redeeming AP, often choosing the lots with the lowest cost basis, which can let the fund avoid realizing gains. Rules differ by country, so this benefit is not universal.

## When the mechanism strains

The arbitrage works best when the underlying assets are easy to trade at the same time as the ETF. It strains when they are not:

- **Illiquid underlying assets.** Bond ETFs hold bonds that may trade rarely and only through dealers. In stressed markets, the ETF, which trades on an exchange all day, can move faster than the stale prices used to calculate NAV. The ETF may show a large "discount" that partly reflects NAV being out of date, not the ETF being mispriced. In that sense the ETF price can be the more accurate number.
- **Different time zones.** An ETF holding foreign stocks can trade while the foreign market is closed. Its price reflects new information that the NAV, computed from the last foreign close, does not yet include. Apparent premiums and discounts then reflect timing, not inefficiency.
- **Constraints on APs.** If APs pull back in a crisis, because of balance-sheet limits or because hedging the basket becomes too risky, the arbitrage weakens and gaps can widen.
- **Niche and leveraged products.** Thinly traded, complex, or daily-rebalanced products may have wider spreads and less robust arbitrage.

## What this means for a quant

A few practical lessons:

- **Check the premium/discount history** before trusting an ETF as a clean proxy for its underlying.
- **ETF liquidity is layered.** An ETF's own trading volume understates how easily you can trade it, because an AP can create or redeem shares against the underlying basket. Conversely, a thinly traded ETF with illiquid holdings offers less backstop.
- **ETF-versus-basket relationships** are a classic arbitrage and hedging playground, but the obvious gaps are competed away by specialists with low costs.
- **Flows show up in the underlying.** Heavy creations in a sector ETF mean APs are buying the underlying stocks, which can move them.

## Takeaways

- An ETF has a market price and a NAV; the gap is the premium or discount.
- Authorized participants create ETF shares by delivering baskets, and redeem them by returning shares for baskets, all at NAV.
- If the ETF trades above NAV, APs create and sell; below NAV, they buy and redeem; both push the price back toward NAV.
- Most ETF trading happens between ordinary buyers and sellers; creation and redemption is the backstop.
- The mechanism strains with illiquid holdings, time-zone gaps, and stressed APs, where the NAV itself can be stale.
- Before using an ETF as a proxy, check its premium/discount history and the liquidity of what it holds.
