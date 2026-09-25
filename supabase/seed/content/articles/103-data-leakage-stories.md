---
title: "Data Leakage Stories"
topic_tag: "ai-ml"
---

Data leakage is when information that would not be available at prediction time sneaks into a model's training or evaluation. The model is not cheating on purpose; it is doing exactly what it was built to do, finding whatever in the inputs predicts the target. If the future is in the inputs, it will find the future. Leakage is dangerous because it is silent: no error message, no crash, just a validation score that is better than reality. Rules about leakage are easy to agree with and hard to apply, so this article uses stories instead. Each one is hypothetical but typical, and each ends with the check that would have caught it.

## Story 1: The shuffled split

A student builds a model to predict whether a stock's return over the next 20 trading days will be positive. They compute the label every day, build features, and use standard 5-fold cross-validation with shuffled rows, exactly as the tutorial showed. Validation accuracy: 58%. For a 20-day direction model, that would be extraordinary.

The problem is overlap. The label on Monday covers the next 20 days; the label on Tuesday covers 19 of the same days. Neighbouring rows have nearly identical labels and nearly identical features. With random shuffling, for almost every test row, its neighbours from the day before and the day after sit in the training set. The model is not predicting the future; it is recognizing near-duplicates of rows it has already seen with their answers.

Rerun with a time-ordered split and a 20-day gap between training and test data, and accuracy falls to 50.5%.

**The check:** in time series, never shuffle rows across time. Split by date, and leave an embargo at least as long as the label horizon.

## Story 2: The helpful scaler

A researcher standardizes every feature by subtracting its mean and dividing by its standard deviation, then splits the data into training and test periods. It looks like harmless preprocessing.

But the mean and standard deviation were computed over the full dataset, including the test period. Suppose a volatility feature averaged 15 in the training years and 30 in the test years, which contained a crisis. After full-sample scaling, the training data's values are shifted and scaled using knowledge that volatility is about to double. For some features, like one that measures "how unusual is today's level," this leaks a strong hint about the future regime into every past row.

The effect is often small for each feature, but models with hundreds of features can combine many small leaks into a big one.

**The check:** fit every preprocessing step (scaling, imputation, feature selection, dimensionality reduction) on the training window only, then apply it unchanged to the test window. Pipelines that bundle preprocessing with the model make this automatic.

## Story 3: The cheap stocks that always went up

A value-style model uses price level as one of its features, reasoning that low-priced stocks behave differently. It is trained on a clean dataset of split-adjusted historical prices. One striking finding: stocks that traded at low prices years ago did remarkably well afterward.

Here is the leak. Split adjustment rewrites history. If a stock traded at \$40 and later did a 4-for-1 split, the adjusted history shows it at \$10. Companies usually split *after* their shares have risen a lot. So in adjusted data, "looked cheap in the past" is partly a marker for "later rose enough to split." The feature was carrying information about the future through the adjustment itself.

Adjusted prices are correct for computing returns. They are wrong for any feature that depends on the price *level* at the time.

**The check:** for level-based features, use the price as it was actually quoted on that date. Ask of every feature: would this exact number have been on my screen then?

## Story 4: The feature that was secretly the label

A team builds a model to predict next-day volatility. One feature, "realized volatility (20-day)," comes from a shared feature library. The model is unexpectedly accurate.

A closer look reveals the library computed the 20-day window *centered* on each date, ten days back and ten days forward, because it was originally written for a descriptive chart, not a prediction task. The feature contained ten days of the future, including the day being predicted.

Centered windows, forward-filled values, and smoothing filters that look both ways appear in many plotting and analysis tools. They are fine for charts and fatal for models.

**The check:** for every feature, find the exact code that computes it and confirm that each window ends at or before the decision time. A fast empirical test: shift all features one extra period into the past and retrain. A real model degrades gently. A leaky model collapses.

## Story 5: Tuning on the test set, one step at a time

A careful researcher does everything right: time-based splits, embargoes, training-only preprocessing, point-in-time data. They evaluate on a test period, see a Sharpe of 0.4, and adjust the feature set. Rerun: 0.6. Adjust the model depth: 0.7. Change the target horizon: 0.9. Forty iterations later, the test Sharpe is 1.3.

No single step leaked anything. But each decision was made by looking at the test results, so the test set gradually became part of training. The 1.3 is an in-sample number wearing an out-of-sample label. This is leakage through the researcher rather than through the data.

**The check:** keep a final holdout period that is not used for any decision, and evaluate on it once. Log how many times you looked at every other evaluation set, and expect results to shrink in proportion.

## Story 6: The duplicated records

A model trained on news-based features scores well in validation. On inspection, many news stories appear several times: the original, a slightly edited update, and syndicated copies from different outlets, published over a few days. Random splitting placed copies of the same story in both training and test sets, so the model had effectively seen the test answers.

**The check:** deduplicate near-identical records, and split by time so that all versions of an event fall on the same side.

## A general pattern

Look back at the stories and one question would have caught every leak: **at the exact moment the prediction is made, would this exact input have existed, with this exact value?** Overlapping labels, full-sample scaling, adjusted price levels, centered windows, repeated test peeking, and duplicated records are all failures to ask it carefully enough.

Two cheap habits go a long way. First, treat any result that is surprisingly good as a bug until proven otherwise; in finance, a big jump in accuracy is far more often a leak than a discovery. Second, rebuild the evaluation to mirror live trading as closely as possible: the model should see data in time order, with realistic delays, fitted only on the past.

## Takeaways

- Leakage silently gives the model information it would not have at prediction time, inflating every metric.
- Shuffled splits with overlapping labels turned a 50.5% model into a 58% one in the example; split by time with an embargo.
- Fit all preprocessing on training data only; beware adjusted prices and centered windows in feature code.
- Repeatedly tuning on a test set leaks through the researcher; keep a holdout you use once.
- Ask of every input: would this exact value have existed at decision time? Treat surprisingly good results as bugs first.
