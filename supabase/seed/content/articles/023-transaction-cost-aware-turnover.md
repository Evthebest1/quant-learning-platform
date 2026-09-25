---
title: "Transaction-Cost-Aware Turnover"
topic_tag: "trading"
---

Every signal wants you to trade. A forecast changes a little, the ideal portfolio changes a little, and a naive system rebalances to the new target every time. On paper, that captures every scrap of edge. In practice, each of those small trades pays spread, fees and impact, and the scraps are often smaller than the cost of collecting them. The fix is not a better signal. It is a better rule for when to trade and how much. This article covers how to measure turnover, how to turn it into a cost number, and the practical tools that stop a strategy from trading itself to death.

## Measuring turnover

**Turnover** measures how much of your portfolio you trade over a period. A common definition is the total value traded (buys plus sells, or one side only, so always check which) divided by the portfolio's value. Here we use one-way turnover: the value you buy, as a fraction of capital.

If you run a \$1 million portfolio and buy \$200,000 of new positions today (funded by selling \$200,000 of old ones), daily one-way turnover is 20%. Over 250 trading days, that is:

$$
0.20 \times 250 = 50
$$

meaning you turn over the whole portfolio 50 times a year.

The link to costs is direct. If each unit of turnover costs $c$ (spread, fees and impact, expressed as a fraction of the value traded), the annual cost drag is:

$$
\text{drag} = \text{annual turnover} \times c
$$

With a hypothetical all-in cost of 10 basis points (0.1%) per unit traded:

$$
50 \times 0.001 = 0.05
$$

That is 5% a year of drag. If the strategy's gross return is 8%, you keep 3%. More than half the edge went to the market.

## The frequency trade-off

The obvious response is to trade less often. But slower trading has its own cost: your positions are stale. Signals decay, and if you only act on them weekly or monthly, you capture less of what they predict. So there is a trade-off, and the best frequency is rarely the fastest or the slowest.

Here is a hypothetical comparison for one signal, all with 10 bps cost per unit traded:

| Rebalance | Turnover per period | Annual turnover | Cost drag | Gross return | Net return |
|---|---|---|---|---|---|
| Daily | 20% | 50× | 5.0% | 8.0% | 3.0% |
| Weekly | 50% | 26× | 2.6% | 7.0% | 4.4% |
| Monthly | 90% | 10.8× | 1.1% | 5.0% | 3.9% |

Two details are worth noticing. First, weekly turnover is not five times daily turnover. Over a week, many small daily changes cancel out (a position you would have increased Monday and cut Thursday nets to almost nothing), so less trading is needed to reach the same target. That **netting** is a large part of why slowing down helps. Second, gross return falls as you slow down, because the signal decays. The best net result sits in the middle.

The numbers are invented, but the shape is typical. The right frequency depends on how fast your signal decays relative to how expensive your trades are. A fast-decaying signal on a cheap-to-trade instrument can justify daily trading. A slow signal on an illiquid instrument should almost never trade quickly.

## Trade only when the edge beats the cost

Rebalancing on a schedule is a blunt tool. A sharper rule works trade by trade: **only trade when the expected gain from trading exceeds its cost**.

Suppose your model says a small position increase has an expected alpha of 12 basis points over its expected life. It costs 10 bps to enter and another 10 bps to exit later, 20 bps in total. The trade has negative expected value, even though the signal says "buy." Skip it.

This leads directly to two practical techniques.

### No-trade bands

Instead of trading to the exact target weight, define a band around it. If your target in a stock is 5% of capital and the band is plus or minus 1%, you do nothing while your actual weight is between 4% and 6%. Only when it drifts outside do you trade, and usually only back to the edge of the band, not the center.

This kills most of the tiny, noisy trades that cost more than they earn. Wider bands mean less turnover but more tracking error against the ideal portfolio. Setting the band width is a direct cost-benefit decision: it should widen when trading costs rise and narrow when the signal is strong and fast-moving.

### Partial adjustment

Another approach is to trade only a fraction of the way toward the target each period. If you are at 2% and the target is 6%, a partial-adjustment rule with a 25% speed would buy 1% today, bringing you to 3%, and reassess tomorrow.

This works because signals are noisy. Today's target includes some noise that will reverse tomorrow. Moving part of the way means you act on the persistent part of the signal and avoid chasing the noise. It also spreads a large change over several days, which reduces market impact because impact grows faster than trade size.

## Optimizing with costs inside the model

The most systematic approach is to put costs directly into portfolio construction. Instead of choosing weights to maximize expected return minus a risk penalty, you maximize expected return minus a risk penalty minus a cost penalty on the change from current holdings. The optimizer then naturally holds positions a bit longer, skips small trades, and prefers to trade liquid names over illiquid ones.

A useful habit when you build any strategy: report returns both gross and net, and report annual turnover next to them. A strategy with a Sharpe ratio of 2 gross and 50× turnover is a very different animal from one with a Sharpe of 1.5 gross and 5× turnover. The second one is much more likely to survive contact with real markets.

## Common mistakes

- **Optimizing the signal with costs switched off.** A signal tuned without costs will be tuned for speed, and will look worse than a slower one once costs are added.
- **Using one flat cost for all instruments.** Small, illiquid names cost several times more to trade than large ones. A flat cost assumption flatters strategies that trade the illiquid tail.
- **Forgetting that costs scale with size.** Impact grows with trade size, so the optimal turnover falls as capital grows. What is optimal at \$100,000 is too fast at \$100 million.

## Takeaways

- Turnover is the fraction of the portfolio you trade per period; annual cost drag is roughly turnover times cost per unit traded.
- High turnover can quietly consume most of a strategy's gross return.
- Slowing down reduces turnover through netting but lets signals decay; the best frequency usually lies in between.
- Trade only when expected alpha exceeds the full round-trip cost.
- No-trade bands and partial adjustment are simple, effective ways to cut turnover without abandoning the signal.
- Always report gross return, net return and turnover together.
