---
title: "What Edge Really Means"
topic_tag: "trading"
---

"Edge" is the most overused word in trading. People say a strategy "has edge" when it made money last month, when the chart looks good, or when they feel confident. None of those is edge. Edge has a precise meaning, and once you use it precisely, a lot of confused thinking goes away.

**Edge is the expected profit per trade (or per unit of risk), after all costs, measured over many repetitions.** It is a property of a *process*, not of any single trade. A single trade can win or lose for reasons that have nothing to do with whether your process is any good.

## Edge is an expectation, not an outcome

Think of a casino. The house edge in roulette is small, a few percent of each bet. On any given spin, the casino can lose, and it loses to some players every night. But across millions of spins, the expected value per bet is positive for the house, and the law of large numbers turns that small expectation into reliable profit.

Traders are in the same position, except they don't know their edge in advance. They have to estimate it from noisy results.

Here is the basic calculation. Suppose a strategy wins 55% of the time and loses 45% of the time, and wins and losses are both \$100 on average. The expected value per trade is:

$$
EV = 0.55 \times 100 - 0.45 \times 100 = 10
$$

So the edge is \$10 per trade, before costs.

Now a different strategy: it wins only 40% of the time, but its average win is \$200 and its average loss is \$100.

$$
EV = 0.40 \times 200 - 0.60 \times 100 = 20
$$

That strategy has *twice* the edge while losing more often than it wins. This is why win rate on its own tells you almost nothing. Edge is always win rate *and* payoff together.

## Costs are part of the definition

A strategy with \$10 of gross expectancy per trade that pays \$6 in spread, commissions and slippage per round trip has \$4 of edge, not \$10. If costs are \$11, it has negative edge, and trading it more often just loses money faster.

Beginners tend to measure edge on "mid prices" in a backtest and then subtract costs as an afterthought. Professionals treat costs as part of the signal: a forecast is only worth acting on if the expected gain exceeds the expected cost of trading on it. Later articles in this series go through each cost in detail. The point here is conceptual: **an edge that doesn't survive costs is not an edge.**

## The hard part: telling edge from luck

Suppose your trades have an average profit of \$10 and a standard deviation of \$100 per trade. That's a realistic ratio: individual outcomes are noisy compared with the average.

How many trades do you need before you can say the edge is real? The standard error of an average over $n$ trades is $\sigma / \sqrt{n}$. After 100 trades, that is $100 / \sqrt{100} = 10$. Your measured average of \$10 is only one standard error from zero. That's easily luck.

To get the average two standard errors away from zero (a rough threshold for "probably not noise"), you need:

$$
n = \left( \frac{2 \times 100}{10} \right)^2 = 400
$$

Four hundred trades just to be reasonably confident a \$10 edge exists, and that assumes the trades are independent and the market doesn't change underneath you. For a strategy that trades once a week, that's about eight years of data.

This is the core humility of quant trading: **most small edges are statistically invisible over short periods.** A great month proves nothing. A bad month doesn't disprove anything either.

## Where edge actually comes from

If markets were perfectly efficient, nobody would have edge after costs. Real edge comes from a small number of sources, and it helps to be able to name which one you're relying on:

- **Information.** You know or infer something before it's fully in the price. This is hard and usually short-lived.
- **Analysis.** Everyone has the same data, but you process it better, for example by combining many weak signals in a systematic way.
- **Risk transfer.** You get paid for holding a risk other people want to get rid of: providing liquidity, holding an unpopular asset, selling insurance. The edge is real, but it's compensation, and it comes with real losses at bad times.
- **Behavioural.** Other participants predictably overreact, underreact, or are forced to trade (index rebalances, margin calls, mandate constraints).
- **Structural and speed.** Lower costs, better execution, or faster infrastructure than the competition.

If you can't say which bucket your edge falls into, be suspicious. "The backtest says so" is not a source. A strategy with no economic story behind it is much more likely to be a pattern in noise, the overfitting problem you'll meet in the research modules.

## Edge decays

Edges get competed away. When a profitable pattern becomes known, more capital chases it, prices adjust earlier, and the expected profit shrinks. A good working assumption is that any edge you find is smaller in the future than it was in your backtest, both because of competition and because backtests flatter strategies.

That's why serious trading groups spend so much effort on *monitoring*: comparing live results with what the model expected and watching for the edge to fade. Edge isn't something you find once and own forever. It needs maintenance.

## Edge versus how much you bet

One last distinction that will come up again and again: **edge tells you whether to bet; sizing tells you how much.** A positive-expectancy strategy can still ruin you if you bet too large, because a run of losses can wipe you out before the expectation has time to show up. A tiny edge, sized sensibly and repeated thousands of times, can be a very good business.

The next few articles pick up exactly that thread: position sizing, the Kelly criterion, and risk of ruin.

## Takeaways

- Edge is expected profit per trade after all costs, averaged over many repetitions. It's a property of a process, not a trade.
- Win rate alone is meaningless. Edge combines how often you win with how much you win and lose.
- Small edges are statistically hard to detect: with a \$10 average and \$100 of noise per trade, you need roughly 400 trades to be moderately confident.
- Be able to name where your edge comes from: information, analysis, risk transfer, behaviour, or structure.
- Assume your live edge is smaller than your backtest edge, and assume it decays over time.
