---
title: "A Signal Is Not a Strategy"
topic_tag: "research"
---

Beginners often announce "I found a strategy" when what they have found is a signal: a number that, on average, predicts something about future returns. That is a real achievement and the hardest part to get. But between a signal and money in an account sits a long chain of decisions about timing, sizing, costs, risk, and execution. Plenty of genuinely predictive signals lose money once that chain is built. Knowing the difference will save you from celebrating too early, and it will make you much better at explaining your work to anyone who has run real capital.

## Definitions

A **signal** is a forecast. It maps information available now to an expectation about the future: "stocks in the top decile of this score outperform the bottom decile by 5 basis points the next day, on average." You evaluate it with statistics such as the information coefficient (the correlation between forecast and realized return), the spread between top and bottom groups, and how quickly its predictive power fades with horizon.

A **strategy** is a complete set of rules that turns forecasts into trades. It must answer at least:

- **What to hold:** which assets, long and short.
- **How much:** position sizes, leverage, limits per name and per sector.
- **When to trade:** rebalance frequency, entry and exit rules.
- **How to trade:** order types, execution schedule, where to route.
- **What it costs:** spreads, market impact, commissions, borrow fees, financing.
- **What can go wrong:** risk limits, drawdown rules, kill switches.

A signal is an ingredient. A strategy is a meal that someone has to cook, serve, and pay for.

## Worked example: the profitable signal that loses money

Take a hypothetical daily stock signal. Research shows that a portfolio long the top decile and short the bottom decile earns 5 basis points (0.05%) per day before costs, and the signal is statistically solid across ten years.

Naive strategy: rebalance fully every day. The signal changes a lot from day to day, so nearly the whole portfolio turns over daily. Suppose trading costs, mostly spread plus a little impact, are 3 basis points each way, so 6 basis points for a round trip.

Over a year of about 250 trading days:

- Gross return: $250 \times 0.05\% = 12.5\%$
- Costs: $250 \times 0.06\% = 15\%$
- Net: $12.5\% - 15\% = -2.5\%$

A perfectly real signal, a losing strategy.

Now redesign. Look at how the signal's predictive power builds over time. Suppose the top-minus-bottom spread is 12 basis points over the next five days. The effect fades, so five days of holding earns less than five times the one-day number (which would be 25), but it is more than twice what one day earns. Rebalance weekly instead:

- About 50 rebalances per year.
- Gross: $50 \times 0.12\% = 6\%$
- Costs: $50 \times 0.06\% = 3\%$
- Net: $6\% - 3\% = 3\%$

The signal did not change. The strategy captured less of the gross forecast but kept more of it after costs. That is the core trade-off of turning signals into strategies: **you are optimizing net return, not predictive accuracy.** In practice you would go further, trading only when the expected gain from moving a position exceeds its cost, and blending in yesterday's portfolio rather than jumping straight to the new target.

## Where else the gap opens up

**Sizing and risk.** A signal ranks stocks; it does not say how to size them. If the top decile is full of small, volatile companies from one sector, equal-weighting it gives you a sector bet with a bit of signal on top. A strategy has to neutralize exposures you did not intend (market, sector, size) and size positions so that no single name dominates the risk.

**Capacity.** A signal's statistics are the same whether you trade \$10,000 or \$1 billion. A strategy's are not. Market impact grows with trade size relative to daily volume, so the net return falls as capital rises. Many signals that work in small stocks are real but can only support a small amount of money.

**Feasibility.** Can you actually short the bottom decile? Hard-to-borrow stocks carry fees and can be recalled. Can you trade at the price the backtest assumed? A signal measured from closing prices, executed with orders sent after the close, is really measuring something you cannot capture.

**Decay and timing.** If the signal is based on information that arrives at 8am and most of its value is gone by 10am, the strategy's execution speed matters more than the signal's quality.

**Interaction with other signals.** In a real portfolio, a new signal is added next to existing ones. What matters is its marginal contribution. A strong signal that is highly correlated with what you already trade may add almost nothing.

## A practical checklist

When you have a promising signal, write down a one-page strategy sketch before you get excited:

1. Holding period implied by the signal's decay.
2. Expected turnover per year at that holding period.
3. Cost per round trip, estimated conservatively, then doubled as a stress test.
4. Net return after costs at your intended capital.
5. Exposures that need hedging and what the hedge costs.
6. Any constraints (borrow, liquidity, trading hours) that change the picture.

If the net number is still positive with doubled costs, you have a candidate strategy. If not, you still have a useful signal, possibly one that improves a slower strategy as a timing tool, or one that becomes profitable when combined with others.

## Why this matters for AI and ML work

Most machine learning tutorials for finance stop at a prediction metric: accuracy, AUC, or correlation. These are signal metrics. A model can raise accuracy from 51% to 52% by making more confident predictions on the most volatile, most expensive-to-trade names, and end up worse as a strategy. Whenever you train a model, evaluate it at least once through a simple cost-aware portfolio simulation, not just a score on a validation set. The loss function you trained on is not the one your account will experience.

## Takeaways

- A signal is a forecast; a strategy is the full set of rules for holding, sizing, timing, executing, and paying for trades.
- In the example, a signal earning 5 basis points per day lost 2.5% a year with daily rebalancing and earned 3% with weekly rebalancing.
- Optimize net return after costs, not predictive accuracy.
- Capacity, borrow, exposures, and execution speed can turn a real signal into an untradeable one.
- Always push ML predictions through a cost-aware simulation before calling them a strategy.
