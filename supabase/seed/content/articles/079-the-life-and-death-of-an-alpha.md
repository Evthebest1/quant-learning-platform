---
title: "The Life and Death of an Alpha"
topic_tag: "research"
---

Every trading signal has a biography. It is born as a hunch, grows up in a backtest, earns money for a while in production, and then slowly (or suddenly) stops working. Beginners tend to think of an alpha as a discovery, like a law of physics that stays true forever. Professionals think of it as a perishable good with a shelf life. Understanding that lifecycle changes how you research, how much you trust a backtest, and how you plan your pipeline of future ideas.

This article walks through the five stages of an alpha's life with hypothetical numbers, so you can see where value is created and where it leaks away.

## Stage 1: The idea

Most alphas start with an observation about behaviour or market structure. Examples: "Analysts are slow to revise forecasts after a surprise," "Index rebalances force predictable buying," or "Small stocks react late to news about their large suppliers." A good idea has a *reason* to exist: someone is making a systematic mistake, or someone is paying you to take a risk they do not want, or a constraint forces someone to trade at a bad price.

That reason matters for the rest of the lifecycle. An alpha that exists because of a structural constraint (a pension fund that must sell bonds when they are downgraded) tends to decay slowly, because the constraint does not go away when you discover it. An alpha that exists purely because nobody has noticed a pattern yet tends to decay fast, because the next person who notices it competes it away.

At this stage the idea costs nothing, and that is exactly why you should generate many of them. Most will die. A healthy researcher might write down fifty ideas to find five worth testing and one worth trading.

## Stage 2: Research and backtest

The idea becomes a precise signal: a formula computed from data that was available at the time, mapped to a prediction about future returns. The workhorse measure here is the **information coefficient (IC)**, the correlation between your signal today and the realized returns over your forecast horizon.

Suppose our hypothetical signal shows an average monthly IC of 0.05 across 500 stocks. That sounds tiny, but spread over hundreds of independent bets per month it can support a respectable strategy. The backtest might show a gross Sharpe ratio of 1.5.

Here is the uncomfortable truth: the backtest number is the *best* this alpha will ever look. It was chosen from the versions that worked, on data you have already seen, with no competition from the version of you that trades it tomorrow. The modules on Backtesting & Strategy Evaluation cover the mechanics of biases; the lifecycle view simply says to expect the live number to be lower before you ever go live. A common rule of thumb among practitioners is to haircut backtested Sharpe ratios by a third to a half.

## Stage 3: Launch and the implementation gap

On day one of live trading, two things happen immediately.

First, **costs become real**. In the backtest you may have assumed 5 basis points per trade. In production you pay the spread, you move the price against yourself, and your fills arrive late. If the strategy's gross alpha is 6% per year at 4% volatility (Sharpe 1.5), and realistic costs are 1.6% per year, the net Sharpe falls to

$$\frac{6 - 1.6}{4} = 1.1$$

That drop happened without the alpha decaying at all. It is just the difference between a clean simulation and the messy world.

Second, **capacity binds**. The more capital you push through the signal, the more your own trades move prices. A signal that makes 6% on \$10 million might make 3\% on \$100 million. The alpha did not change, but its usefulness to you did.

## Stage 4: Decay

Now the clock starts. Decay comes from three sources:

1. **Competition.** Other funds find the same effect, often from the same academic paper or the same data vendor. Their trades push prices toward fair value earlier, leaving less for you.
2. **Regime change.** The behaviour behind the signal changes. Maybe analysts adopt better tools, or a market moves from floor trading to electronic trading.
3. **It was never real.** Some fraction of the "decay" in any alpha is just the backtest's overfitting being revealed. The signal was a lucky pattern, and the live period is the first honest test.

A convenient way to model decay is a half-life. Say our IC starts at 0.05 and has a half-life of 18 months. Then:

| Months live | IC |
|---|---|
| 0 | 0.050 |
| 12 | 0.031 |
| 18 | 0.025 |
| 36 | 0.0125 |

The formula is $IC_t = 0.05 \times 0.5^{t/18}$. After three years the signal has a quarter of its original strength. Since costs do not decay, at some point the net return crosses zero even though the signal is still, technically, "working" in a gross sense. That crossing point is the real death of the alpha.

Half-lives vary enormously. Fast intraday signals built on order-book patterns can decay in months. Slow, risk-based premia like value or momentum have survived decades, although with long painful drawdowns. The more the alpha depends on being first, the shorter its life.

## Stage 5: Death and retirement

The hardest decision in the lifecycle is when to stop. Alphas rarely die cleanly. They go through bad stretches that look like decay but turn out to be noise, and they decay in ways that look like normal bad luck.

A practical approach is to decide the retirement rule *before* launch. For example: "If the rolling 24-month IC falls below 0.015, or the live Sharpe over 18 months is more than two standard errors below the backtested Sharpe, cut the allocation in half and review." Writing it down in advance protects you from two emotional traps: refusing to let go of a signal you are proud of, and panicking out of a good signal during a normal drawdown.

Retirement is not always total. Many dead alphas get recycled: a decayed stand-alone signal can still add a little value as one input among many in a combined model, or it can be re-engineered on a slower horizon where competition is thinner.

## What the lifecycle means for how you work

If alphas are perishable, then a quant researcher is not someone who finds "the" strategy. They are someone who runs a production line. The pipeline has to keep refilling, because the signals in production are all shrinking at the same time.

That has concrete consequences:

- **Diversify across alphas, not just across stocks.** Ten signals with independent decay paths are far more robust than one great one.
- **Track live versus backtest for every signal.** The gap tells you how optimistic your research process is, and that number is worth knowing about yourself.
- **Favour ideas with a reason.** An effect grounded in a constraint or a risk premium usually lives longer than one grounded only in a pattern.
- **Budget research time for replacement.** If your book's average half-life is 18 months, you need to replace roughly a third of your alpha every year just to stand still.

## Takeaways

- An alpha is a perishable asset: it is born, tested, launched, decays, and eventually dies.
- The backtest is the high point. Expect live performance to be lower from costs, capacity, and overfitting before any real decay begins.
- Decay can be modelled with a half-life; since costs do not decay, the net alpha dies before the gross signal does.
- Alphas with a structural or risk-based reason tend to live longer than pure pattern-finding.
- Set retirement rules before launch, and treat research as a pipeline that must keep refilling.
