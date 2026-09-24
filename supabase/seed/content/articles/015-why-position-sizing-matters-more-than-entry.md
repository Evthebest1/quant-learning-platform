---
title: "Why Position Sizing Matters More Than Entry"
topic_tag: "trading"
---

Most people who get interested in trading spend nearly all their energy on entries: which signal, which indicator, which moment to buy. Experienced traders tend to say the opposite. Entries matter, but **how much you put on each trade decides whether you survive long enough for your edge to pay off.** Two traders with exactly the same signals can end up in completely different places because of sizing alone.

## Same trades, different outcomes

Imagine two traders, A and B. They take exactly the same trades, with the same entries and exits. The only difference:

- Trader A risks 1% of the account on each trade.
- Trader B risks 10% of the account on each trade.

Now suppose they hit a run of 10 losing trades in a row. That sounds extreme, but it isn't (more on that below). After the streak:

- Trader A has $0.99^{10} \approx 0.904$ of their starting capital, a drawdown of about 9.6%.
- Trader B has $0.90^{10} \approx 0.349$ of their starting capital, a drawdown of about 65%.

Trader A needs a gain of about 10.6% to get back to where they started. Trader B needs about **187%**. Same signals, same market, same skill. One of them is having a bad month; the other is effectively out of business.

This asymmetry is the core reason sizing matters: **losses and gains are not symmetric in percentage terms.** Losing 50% requires a 100% gain to recover. The deeper the hole, the harder it becomes to climb out, and the more likely it is that you (or your investors) quit before you do.

## Losing streaks are more common than intuition says

Suppose a strategy loses 45% of its trades, independently. What's the chance of seeing at least one streak of 10 or more consecutive losses somewhere in 500 trades? Most people guess "basically zero". A direct calculation gives about 9%. For a streak of 8 or more, it's about 37%.

A strategy you plan to trade for years *will* hit streaks that feel impossible while they're happening. Sizing has to be chosen for that reality, not for the average case.

## Fixed-fractional sizing: the basic recipe

The most common starting framework is **fixed-fractional risk**: decide what fraction of your account you're willing to lose if a trade hits its exit point, then work backwards to the position size.

$$
\text{shares} = \frac{\text{risk fraction} \times \text{equity}}{\text{entry price} - \text{stop price}}
$$

Hypothetical example: you have a \$50,000 account and risk 1\% per trade, so \$500. You want to buy a stock at \$40 and your planned exit if you're wrong is \$38, so you lose \$2 per share. Position size is \$500 / \$2 = 250 shares, which is \$10,000 of stock.

Notice what this does. A trade with a wide stop gets a small position; a trade with a tight stop gets a bigger one. The *dollar risk* stays constant even though the setups differ. You're sizing by risk, not by conviction or by round numbers.

Also notice that the percentage risked scales with the account. After losses you bet less; after gains you bet more. That's what keeps a 10-trade losing streak at roughly a 10% drawdown instead of something catastrophic.

## Volatility targeting: sizing for portfolios

Systematic traders often size by **volatility** instead of by stop distance. The idea is the same: equalise risk, not dollars.

If asset X moves about 1% a day and asset Y moves about 3% a day, putting \$10,000 in each doesn't give you balanced exposure. Y will dominate your PnL. Volatility targeting sizes each position inversely to its volatility, so a 3%-a-day asset gets a third of the notional of a 1%-a-day asset.

At the portfolio level, many funds pick a target annual volatility (say a hypothetical 10%) and scale all positions up or down so the whole book's estimated volatility hits that target. When markets get calmer they hold more; when markets get wilder they hold less. It's a mechanical rule that stops you from accidentally taking huge risk in turbulent periods.

## Why entries get too much attention

Entries are visible and satisfying. You can point at a chart and say "I bought there." Sizing is boring: a formula applied the same way every time. But consider the maths from the previous article in this series: a small edge per trade only shows up over hundreds of trades. **Your job is to make sure you're still around for those hundreds of trades.** A mediocre entry with good sizing survives; a brilliant entry with reckless sizing eventually meets the losing streak that ends it.

There's also a subtler point. Returns compound, and compounding punishes volatility. A strategy that goes +50% then −50% doesn't break even. It ends at $1.5 \times 0.5 = 0.75$, a 25% loss. Oversizing turns a positive-average strategy into one that shrinks over time. The Kelly criterion, covered next, makes this precise: there is a bet size beyond which *more* size gives you *less* long-run growth.

## Practical guidelines

A few rules that follow from all this, useful whatever strategy you run:

- **Decide your risk per trade before thinking about the trade.** Common hypothetical ranges for individual traders are 0.25% to 2% of equity per idea. The exact number matters less than having one.
- **Account for correlation.** Five "separate" 1% risks in five highly correlated stocks are really closer to one 5% risk. Size the *combined* exposure.
- **Size down when uncertain.** If your estimate of edge is shaky (new strategy, regime change, little data), bet smaller. Uncertainty about edge is itself a reason to cut size.
- **Never size to make back losses.** Increasing size after a drawdown to "get back to even" is exactly backwards and is how accounts blow up.

## Takeaways

- Two traders with identical entries can end up in completely different places because of sizing alone.
- Drawdowns are asymmetric: a 65% loss needs a roughly 187% gain to recover.
- Long losing streaks are normal over hundreds of trades; size for them.
- Fixed-fractional risk (size = risk budget ÷ stop distance) and volatility targeting both equalise *risk* rather than dollars.
- Sizing keeps you in the game long enough for your edge to show up. Entries only matter if you survive.
