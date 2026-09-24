---
title: "Labels Matter More Than Models"
topic_tag: "ai-ml"
---

Most ML tutorials treat the label as given. The image is a cat, the email is spam, the house sold for a particular price. In trading, nobody hands you the label. You have to decide what "the right answer" is for each moment in time, and that decision often matters more than whether you use a random forest, a boosted model, or a neural network. Get the label wrong and the best model in the world will learn the wrong thing very accurately. This article walks through why the obvious labels are flawed and how triple-barrier thinking fixes much of the problem.

## The naive label: fixed-horizon returns

The most common starting point is: "label each day +1 if the price is higher in 10 days, −1 if it is lower." It is simple and easy to compute. It also has three serious problems.

**It ignores the path.** Suppose you buy at 100 and ten days later the price is 101. The label says +1, a winner. But on day 4 the price touched 94. In real trading you would probably have been stopped out, or at least your risk manager would have been on the phone. The label rewards a trade you would never have survived.

**It ignores volatility.** A 1% move in a sleepy utility stock in a calm month is meaningful. A 1% move in a volatile small-cap during a sell-off is noise. A fixed threshold, or no threshold at all, treats these as equivalent, so many of your labels are essentially coin flips.

**It creates tiny, meaningless labels.** If the return after 10 days is +0.02%, is that really a "+1"? The model is being asked to distinguish noise from noise, and it will learn noise.

## Triple-barrier labelling

The triple-barrier method, popularized in the financial ML literature and covered in the "Labeling Financial Data" lesson, replaces the fixed horizon with three exit conditions that mirror how a trade is actually managed:

1. **An upper barrier** (profit-take): if the price rises by a set amount, the trade ends as a win.
2. **A lower barrier** (stop-loss): if the price falls by a set amount, the trade ends as a loss.
3. **A vertical barrier** (time limit): if neither is hit within a maximum holding period, the trade ends there.

The label is determined by which barrier is touched first.

Here is a hypothetical example. You enter at 100 with an upper barrier at 102, a lower barrier at 99, and a 10-day limit.

- Day 3: price dips to 99.20. Close to the stop, but not touched.
- Day 6: price reaches 102.30. The upper barrier is hit first.

The label is +1, recorded at day 6. If instead the price had touched 99 on day 3, the label would be −1 regardless of what happened afterward. If neither barrier had been touched by day 10, you would label by the sign of the day-10 return, or assign 0 to mean "no meaningful move," depending on your design.

Notice that the label now depends on the path, just like real profit and loss does.

## Scale the barriers to volatility

The barriers should not be fixed percentages. Instead, set them as multiples of recent volatility. If a stock's recent daily volatility is 2%, a barrier two volatilities away sits at 4%; for a stock with 0.5% daily volatility, the same rule puts it at 1%. This makes labels comparable across assets and across calm and turbulent periods. A "+1" then means roughly the same thing everywhere: the price moved meaningfully in your favor relative to its usual noise.

You also get to choose asymmetric barriers. A trend-following strategy might use a wide profit-take and a tight stop. A mean-reversion strategy might do the reverse. The label should reflect the trade you intend to run, not an abstract notion of "up."

## Labels shape everything downstream

Changing the label changes the problem in ways that ripple through the whole pipeline.

**Class balance.** Wide barriers with a short time limit produce many timeouts. Narrow barriers produce many wins and losses. If 80% of your labels are one class, a model can look accurate by always predicting that class.

**Overlap.** A trade that lasts eight days shares information with the trades started on each of the previous seven days. The label end times tell you exactly how much overlap exists, which you need for purging during cross-validation and for weighting samples so that heavily overlapping periods do not dominate training.

**Evaluation.** Accuracy on triple-barrier labels maps more directly to trading outcomes than accuracy on fixed-horizon signs, because each label corresponds to a trade with a defined exit.

**Meta-labelling.** Once you have trade-shaped labels, you can train a second model whose job is not to predict direction but to predict whether a primary signal's trade will hit its profit-take. This lets a simple, interpretable rule decide the side and an ML model decide whether and how much to bet. The "Meta-Labeling" lesson develops this idea.

## Other labelling choices to consider

Triple barriers are not the only option. Depending on the problem, you might use:

- **Risk-adjusted forward returns**, such as the forward return divided by recent volatility, for regression rather than classification.
- **Cross-sectional ranks**, labelling each stock by whether it beat the median stock over the next month. This removes the market's overall direction, which is usually not what a stock-selection model should try to predict.
- **Trend-scanning labels**, which pick the horizon over which a trend is most statistically significant.

The principle is the same in every case: the label should encode the decision you will actually make and the outcome you will actually experience.

## A quick checklist

Before training anything, ask of your labels:

- Would I have been able to hold this trade to the point where the label is decided?
- Is the threshold for "success" scaled to how noisy this asset is right now?
- How many labels are near-zero noise, and should they be dropped or given a neutral class?
- Do I know each label's start and end time so I can purge overlapping samples?
- Does a correct prediction of this label translate into money after costs?

Spend a day on these questions before spending a week on model tuning. It is the most leveraged time in the project.

## Takeaways

- In trading you design the label, and a poorly designed label makes any model useless.
- Fixed-horizon labels ignore the price path, ignore volatility, and create many noise labels.
- Triple-barrier labels (profit-take, stop-loss, time limit) mirror how trades are actually managed.
- Scale barriers to recent volatility so labels mean the same thing across assets and regimes.
- Track label start and end times; you need them for purging, sample weighting, and meta-labelling.
