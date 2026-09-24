---
title: "Turning a Hypothesis into a Testable Signal"
topic_tag: "research"
---

"Companies that beat earnings keep going up" is a hypothesis. It is not yet something a computer can test. Before you can backtest anything, you have to turn a vague belief about the world into a precise, unambiguous recipe: which assets, which data, computed when, predicting what, over which horizon. This translation step is where a lot of research quietly goes wrong, because every ambiguity you leave open becomes a knob you will later be tempted to turn.

This article walks through the translation using one running example: post-earnings announcement drift.

## Step 1: State the hypothesis and its mechanism

Write one sentence for the effect and one for why it should exist.

- **Effect:** Stocks whose quarterly earnings come in well above expectations tend to outperform over the following weeks; stocks that miss tend to underperform.
- **Mechanism:** Investors underreact to earnings news. Analysts revise their forecasts gradually, and some investors only notice later, so the price adjusts over weeks rather than instantly.

The mechanism is not decoration. It tells you what else should be true if the story is right, which gives you extra tests later. If underreaction is the cause, the drift should be stronger in stocks that get less attention (smaller firms, fewer analysts) and weaker in heavily followed ones. That is a prediction you can check.

## Step 2: Define the universe

Which assets does this apply to, on each date? Be specific:

- US-listed common stocks (no ETFs, no preferred shares)
- Market capitalisation above a minimum, say the largest 1,500 stocks, measured *on the date*
- Stocks with at least one analyst estimate before the announcement

Each filter should have a reason. The size filter exists because tiny stocks are expensive to trade, and a result that only works in untradeable names is not useful. The analyst filter exists because the signal needs an expectation to compare against.

## Step 3: Define the signal formula

Now turn "well above expectations" into a number. A standard choice is **standardised unexpected earnings (SUE)**:

$$SUE = \frac{\text{actual EPS} - \text{expected EPS}}{\text{std. dev. of past surprises}}$$

Worked example: a company reports earnings per share of 1.20 against an analyst consensus of 1.05. Its past surprises have had a standard deviation of 0.10. Then

$$SUE = \frac{1.20 - 1.05}{0.10} = 1.5$$

The standardisation matters. A 15-cent surprise means a lot for a company whose earnings are usually predictable to within a few cents, and very little for one whose earnings swing wildly. Dividing by the typical surprise size makes signals comparable across companies.

Choices you must pin down here: consensus measured how long before the announcement? Past surprises over how many quarters? What if there are fewer than four past quarters? Make each decision once, write it down, and do not revisit it after seeing results.

## Step 4: Define timing precisely

This is where lookahead bias sneaks in. For each stock:

- **Signal time:** when exactly is the earnings number public? Many companies report after the market close. If a company reports at 4:05 pm on Tuesday, the earliest you can trade is Wednesday's open.
- **Entry:** Wednesday's open (or, more conservatively, Wednesday's close).
- **Horizon:** the prediction is about returns from entry to, say, 60 trading days later.

Write it as a rule: "Signal available at announcement timestamp; enter at the first open after that timestamp; measure returns over the following 60 trading days." A test that enters at Tuesday's close has used information the market did not have yet.

## Step 5: State the prediction as a testable quantity

Your hypothesis predicts a relationship between SUE and future returns. Choose how you will measure it before you run anything. Two common choices:

1. **Quantile spread.** Each month, sort stocks with recent announcements into five buckets by SUE. The prediction: the top bucket's average 60-day return exceeds the bottom bucket's, and the buckets are roughly ordered in between.
2. **Information coefficient (IC).** The cross-sectional rank correlation between SUE and subsequent returns, computed each month. The prediction: the average IC is positive.

The monotonic pattern across buckets is important. If only the top bucket does well and the other four are jumbled, the effect may be driven by a few outliers rather than the mechanism you described.

## Step 6: Set the pass criteria in advance

Decide what result would make you believe the hypothesis, and what would make you drop it. For example: "Average monthly IC above 0.02 with a t-statistic above 3, and positive in at least two of three subperiods."

Why a t-statistic of 3 instead of the textbook 2? Because the field has tested thousands of ideas, and a higher bar reduces the chance you are looking at luck. Let us check what our hypothetical result would give. Suppose over 120 months the IC averages 0.03 with a month-to-month standard deviation of 0.10. The t-statistic is

$$t = \frac{0.03}{0.10 / \sqrt{120}} \approx 3.3$$

That clears the bar, but not by a lot. Notice how much the standard deviation matters: the IC averages only 0.03, and individual months swing between strongly positive and negative. With only 60 months of data, the same numbers give $t \approx 2.3$, which would fail. More history is often the most powerful thing you can add.

## Step 7: List the mechanism checks

Finally, write the secondary predictions from Step 1 as explicit tests:

- Drift is larger among smaller firms and those with fewer analysts.
- Drift is concentrated in the first few weeks, not uniform over 60 days.
- The effect is not explained away by known factors like momentum.

If the main result passes but these fail, be suspicious: you may have found a pattern that works for a different reason than you think, which makes it harder to know when it will stop working.

## The research spec

Put all seven steps on one page, before any backtest. This is your research spec. It turns open-ended exploration into a test with a verdict. It also caps the number of hidden trials: every ambiguity you resolved in writing is one fewer knob you can twist to make results look better. The Statistical Arbitrage & Signals and Backtesting & Strategy Evaluation modules cover the mechanics of each step; the spec is the discipline that ties them together.

## Takeaways

- A hypothesis becomes testable only when universe, formula, timing, horizon, and metric are all pinned down.
- Write the mechanism: it generates secondary predictions that confirm or undermine the story.
- Timing rules are where lookahead bias hides; define signal-available time and entry time explicitly.
- Standardising (like SUE) makes a signal comparable across assets.
- Set pass criteria, including a demanding t-statistic, before running the test.
