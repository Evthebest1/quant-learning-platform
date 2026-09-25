---
title: "Why Most Backtests Lie"
topic_tag: "research"
---

A backtest is a simulation of what a strategy would have done in the past. It is the main tool of quant research, and it is also the main way quants fool themselves. Not because anyone is dishonest, but because there are several quiet ways for information from the future, or from luck, to leak into the result. The output always looks like a clean equity curve. Nothing on the chart tells you it is contaminated.

This article covers the three biggest liars: lookahead bias, survivorship bias, and data snooping. Each one comes with a small worked example so you can see how large the distortion can be.

## Lie 1: Lookahead bias

Lookahead bias happens when your simulated decision at time $t$ uses information that was not available until after $t$. It is the most common bug in beginner backtests, and it tends to produce results that are too good to be true, which is the best clue you will get.

Typical sources:

- **Using the close to trade at the close.** Your signal is computed from today's closing price, and you assume you bought at that same closing price. In reality you only know the close once the market has closed. You need to trade at the next open, or at tomorrow's close.
- **Report dates.** A company's annual earnings for the year ending December 31 might not be published until late February. If your database stamps the number with December 31, a backtest will "know" earnings seven weeks early.
- **Full-sample normalisation.** You standardise a feature by subtracting the mean and dividing by the standard deviation of the *whole* dataset, including future years. Every past signal value now carries a little information about the future distribution.
- **Revised data.** Economic numbers like GDP get revised months later. The backtest uses the final figure; the trader at the time saw the first estimate.

A quick sanity test: shift your signal by one extra day and rerun. If a daily strategy's Sharpe collapses from 3.0 to 0.4 because of a one-day lag, it was almost certainly feeding on same-day information it could not have had.

## Lie 2: Survivorship bias

Survivorship bias happens when your universe only includes assets that survived to today. If you download "the current members of the S&P 500" and backtest them over 20 years, you have excluded every company that went bankrupt, got delisted, or shrank out of the index. The past universe was not the same as today's list.

Here is how big that gets. Suppose that over some period, 90% of stocks survived and returned 9% on average, while the 10% that were delisted lost 60% on average before disappearing. The true average return across the universe you could actually have held was

$$0.9 \times 9\% + 0.1 \times (-60\%) = 8.1\% - 6\% = 2.1\%$$

A survivors-only dataset reports 9%. The bias is almost 7 percentage points per year, just from forgetting the losers.

It gets worse for strategies that deliberately buy cheap or distressed stocks, because those are exactly the names most likely to vanish. A "buy the most beaten-down stocks" strategy tested on survivors is a strategy that magically avoided every stock that went to zero. The same issue appears with hedge fund databases (dead funds stop reporting), with crypto (dead coins drop off exchange lists), and with mutual funds (poor funds are merged away).

The fix is a **point-in-time universe**: for every date, the list of assets that existed and were tradable on that date, including the ones that later died, along with their final delisting returns.

## Lie 3: Data snooping

Data snooping is the subtlest liar, because each individual backtest can be perfectly clean. The problem is how many you ran.

Imagine you test 100 variations of a strategy (different lookback windows, thresholds, holding periods) on 5 years of data, and in truth *none* of them has any edge. Because of random noise, their measured Sharpe ratios will be scattered around zero. With 5 years of data, the standard error of an annual Sharpe ratio is roughly $1/\sqrt{5} \approx 0.45$. The best of 100 pure-noise strategies will have an expected Sharpe of about 1.1.

So a researcher who tries 100 things and reports the winner will "discover" a Sharpe-1.1 strategy with no edge whatsoever. Nothing about that backtest is buggy. The lie is in the selection.

Snooping also happens across people and time. If a thousand researchers each test one idea on the same historical data, the published winners are selected just as surely as if one person had tested a thousand. This is part of why many anomalies from academic papers shrink substantially after publication.

Defences, which the Backtesting & Strategy Evaluation module develops in more depth:

- **Count your trials** and adjust your bar upwards as the count rises (see the deflated Sharpe ratio).
- **Hold out data** that you do not touch until the end, and only touch it once.
- **Require a reason.** A strategy with an economic story, fixed before looking at results, is less likely to be a snooped artefact than one found by grid search.
- **Prefer smooth parameter regions.** If a 20-day lookback works but 18 and 22 days do not, you found noise. Real effects usually degrade gradually as you move parameters.

## The smaller liars

Three more deserve a mention:

- **Unrealistic costs.** Assuming zero spread, zero market impact, or trading at the mid-price. A strategy with 2,000% annual turnover (the whole book traded about every two and a half weeks) and 10 basis points of cost per unit traded loses 2% a year to costs alone.
- **Ignoring constraints.** Shorting stocks that could not be borrowed, or trading size that exceeded the daily volume.
- **Wrong timestamps across sources.** Mixing data from different time zones or vendors so that a "9:30" price in one source is really the 9:35 price.

## A pre-flight checklist

Before believing any backtest, including your own, ask:

1. At each decision point, could I have known every input? What is the exact timestamp of each?
2. Does my universe include dead assets, with their delisting returns?
3. How many variants did I try before this one, and did I record them?
4. What happens with realistic costs doubled?
5. What happens with the signal lagged one more period?
6. Does performance survive in subperiods, or is it concentrated in one lucky year?

If a result survives all six, it has earned a bit of trust. Not certainty, but enough to spend more time on.

## Takeaways

- A backtest can be free of code bugs and still be badly wrong.
- Lookahead bias uses information from the future; test for it by adding an extra lag and watching for a collapse.
- Survivorship bias drops dead assets; in the example, it inflated a 2.1% return to 9%.
- Data snooping comes from selection: the best of 100 no-edge strategies over 5 years has an expected Sharpe around 1.1.
- Count trials, keep a clean holdout, demand an economic reason, and stress-test costs.
