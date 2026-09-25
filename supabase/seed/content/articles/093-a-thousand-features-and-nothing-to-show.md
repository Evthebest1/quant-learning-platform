---
title: "A Thousand Features and Nothing to Show"
topic_tag: "ai-ml"
---

A common first project goes like this. You download price and volume data, then generate every technical indicator you can think of: moving averages over 5, 10, 20, 50 and 200 days, RSI at six lookbacks, volatility ratios, momentum at every horizon, lagged versions of all of the above, and pairwise ratios between them. Before long you have a thousand features. You feed them to a gradient-boosted model, the backtest looks excellent, and you start to wonder why nobody else has done this. Then it fails out of sample. This article explains why that outcome is close to guaranteed, and what to do instead.

## Random features look like signals

Start with a thought experiment you can actually run. Generate 1,000 strategies whose daily returns are pure random noise with zero true mean. Simulate five years of daily data for each. Then compute each strategy's annualized Sharpe ratio and pick the best one.

When you do this, the best of the 1,000 typically shows a Sharpe ratio around 1.4. Across repeated simulations it usually lands roughly between 1.3 and 1.8. None of these strategies has any edge. The winner is simply the luckiest draw from a large pool.

The same logic applies to features. If you test 1,000 useless features for a statistically significant relationship with returns at the usual 5% threshold, you should expect about 50 of them to pass. In one run of the simulation above, 48 of the random strategies had a t-statistic beyond 1.96. They are false discoveries, and they look exactly like real ones.

The number of things you tried is part of the result. A Sharpe of 1.4 from the first idea you tested means something very different from a Sharpe of 1.4 that was the best of 1,000.

## Models do the searching for you

With a thousand features, you might not even be choosing among them consciously. A tree ensemble evaluates thousands of candidate splits across all features at every node. A neural network adjusts weights on all inputs simultaneously. The model is running a massive search for patterns, and in a low signal-to-noise environment, most patterns it finds in the training data are noise.

This is overfitting in its purest form: the model fits the training period very well because it has enough flexibility to describe that particular sequence of random fluctuations. Out of sample, those fluctuations do not repeat, and performance collapses toward zero or below (below, because transaction costs are real even when the signal is not).

Three features of financial data make this worse than in other domains:

- **Weak true signal.** When the real pattern is faint, noise dominates what the model learns.
- **Highly correlated features.** A 10-day and a 12-day moving average carry almost the same information. You do not have 1,000 independent ideas; you have perhaps 20 ideas with 50 variations each, which lets the model fine-tune its fit to noise by picking whichever variant happened to work best.
- **Short histories.** More features with the same number of independent observations means fewer observations per parameter.

## Signs you are overfitting

You rarely get a clean warning, but these are strong hints:

- In-sample performance is dramatically better than out-of-sample, for example a training Sharpe of 3 and a test Sharpe of 0.3.
- Results are fragile: shifting a lookback from 20 to 22 days, or the start date by a month, changes the answer materially.
- The most important features have no story. "The ratio of the 37-day RSI to the 11-day volume z-score" is not an economic idea.
- Performance is concentrated in a few short periods rather than spread across time.
- You have lost count of how many versions you tried.

## What to do instead

**Start from hypotheses, not from a feature factory.** Write down why a feature might predict returns before you test it. Momentum has a behavioral story (slow reaction to information) and a long empirical record. A feature with a reason is much less likely to be a statistical accident.

**Group and compress.** Instead of 50 momentum variants, build one or two momentum features. Averaging similar features reduces noise; principal components or simple clustering can collapse redundant groups.

**Regularize hard.** Ridge and lasso penalties, shallow trees, few boosting rounds, and strong minimum-leaf-size settings all limit how much the model can bend to fit noise. In finance, you almost always want more regularization than default settings provide.

**Validate honestly.** Use time-ordered splits with purging and an embargo so overlapping labels do not leak between training and test sets. Keep a final holdout period that you touch once, at the end.

**Count your trials.** Keep a research log of every variant you tested. When you evaluate the winner, compare its Sharpe not against zero but against what the best of that many random tries would produce. Methods like the deflated Sharpe ratio formalize this adjustment.

**Check stability.** A real signal should work, perhaps less well, across neighbouring parameter values, across sub-periods, and across related markets. A spike of performance at one exact setting surrounded by nothing is a red flag.

## A realistic target

A well-built feature set for a return model might have somewhere between 10 and 50 carefully chosen inputs, each with a rationale, grouped into families such as value, momentum, quality, volatility, and liquidity. That is less exciting than a thousand-column dataframe, but it has a chance of working next year. The "Feature Importance" lesson shows how to check which of those features the model actually relies on, and whether that reliance survives out of sample.

The deeper lesson is about the research process itself. Every additional thing you try raises the bar for what counts as a real discovery. The researcher with ten thoughtful features and an honest test is ahead of the one with a thousand features and a beautiful backtest.

## Takeaways

- Among 1,000 random zero-edge strategies over five years, the best one typically shows a Sharpe near 1.4 by luck alone.
- At a 5% significance level, about 5% of useless features will look significant.
- Correlated feature variants let models fine-tune to noise; compress them into a few families.
- Prefer hypothesis-driven features, strong regularization, and purged time-ordered validation.
- Track how many variants you tried, and judge results against that number.
