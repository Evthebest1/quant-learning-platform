---
title: "Explainability and Why PMs Demand It"
topic_tag: "ai-ml"
---

Picture presenting a new model to a portfolio manager. The backtest is strong, the out-of-sample numbers hold up, and the first question is not "what is the Sharpe?" It is "what is it actually doing?" If your answer is "it is a gradient-boosted ensemble over 400 features," the conversation is probably over. This is not technophobia. A PM is responsible for the losses, and nobody can responsibly risk money on something they cannot reason about when it goes wrong. This article explains why explainability matters so much in trading, the main tools for getting it, and how to use them honestly.

## Why "it works" is not enough

**To know when to turn it off.** Every strategy has losing months. When a model loses money, the PM needs to decide: normal noise, or broken? If you know the model is mostly a short-term reversal bet, you can check whether reversal strategies in general are suffering, which points to a market-wide cause, not a bug. A black box leaves you with only the P&L, and P&L alone takes a long time to tell noise from failure.

**To know the risks.** A model's positions carry exposures to the market, to sectors, to known factors like momentum or value. A PM needs to know if a new model will quietly double the firm's existing momentum exposure. That is a risk question, and it cannot be answered without looking inside.

**To judge whether it will last.** A model that exploits a plausible mechanism (liquidity provision, slow reaction to news) is more likely to keep working than one that exploits a pattern nobody can explain. Explainability is how you find out which you have.

**To catch bugs and leaks.** If the most important feature turns out to be something that should be irrelevant, like a row index or a date field, you have almost certainly found a data leak, not an edge.

**To pay for it fairly.** If a complex model's returns are mostly a well-known factor that can be bought cheaply, the model is not worth its complexity or its researcher's bonus.

## Tool 1: Factor regression on the model's returns

The simplest and often most useful explanation is not about features at all. Regress the model's portfolio returns on a set of known factor returns: the market, size, value, momentum, short-term reversal, and so on.

Worked example: a new model earned 12% last year. Over the same period the momentum factor returned 10%, and the regression shows the model's momentum beta is 0.8, with small loadings on everything else. Then about

$$0.8 \times 10\% = 8\%$$

of the model's return is explained by momentum. The unexplained part, the alpha, is roughly $12\% - 8\% = 4\%$.

That changes the conversation. The model is "mostly momentum plus a 4% edge," not "a 12% edge." If the firm already runs momentum, most of this model's return is a duplicate. The 4% residual is the real contribution, and it is what the model should be judged on. This analysis needs no access to the model's internals, which makes it the first thing to run on any strategy.

## Tool 2: Permutation importance

To ask which inputs matter, take a held-out dataset, shuffle one feature's values randomly (breaking its link to the target while keeping its distribution), and measure how much performance drops.

Suppose the model's out-of-sample information coefficient (IC) is 0.040.

| Feature shuffled | IC after shuffle | Drop |
|---|---|---|
| 5-day reversal | 0.031 | 0.009 |
| Analyst revision | 0.039 | 0.001 |
| Volume shock A | 0.038 | 0.002 |
| Volume shock B | 0.038 | 0.002 |

The reversal feature is clearly doing heavy lifting. The analyst feature barely matters. But look at the two volume features. Each seems minor. Suppose, though, that they are near-duplicates: two slightly different measures of the same thing. When one is shuffled, the model leans on the other, so each looks unimportant alone. Shuffling both together might drop the IC to 0.028, a drop of 0.012, making "volume shocks" the most important concept in the model.

This is the main trap of importance measures: **correlated features split credit between them.** Group related features and permute them together to get a truthful picture.

## Tool 3: Attribution for individual predictions

Sometimes the question is local: why does the model want to short this stock today? Methods based on Shapley values from game theory split a single prediction into contributions from each feature, relative to an average prediction. For example: "average prediction is zero; this stock gets −0.8% because reversal contributes −0.5%, volume shock −0.4%, and sector momentum +0.1%."

These attributions are useful for sanity checks and for traders who want to understand a large position before putting it on. They share the correlated-feature problem, and they explain what the model does, not whether the model is right.

## Tool 4: Partial dependence

Plot the model's average prediction as one feature varies while others are held at typical values. This reveals the *shape* of the relationship. If predicted return rises smoothly with past reversal, that matches an economic story. If it zigzags wildly, with sharp jumps at arbitrary thresholds, the model is likely fitting noise in that feature. Smooth, monotonic relationships are easier to trust and to explain.

## Using explainability honestly

Explanations can mislead as easily as they inform.

- **Explaining is not validating.** A clean story for a model does not make it profitable. Explanations complement out-of-sample testing; they never replace it.
- **Beware stories fitted after the fact.** Humans can rationalize almost any pattern. The strongest explanations are the ones you wrote down *before* the model found them.
- **Importance is not causation.** A feature can be important because it proxies for something else. Treat importance as a lead to investigate, not a conclusion.
- **Watch importance over time.** If the top features change completely between retraining windows, the model does not have a stable explanation, which is itself important information.

## The trade-off, stated plainly

Simpler models are easier to explain; complex models sometimes predict better. In trading, the bar for complexity is high because the signal is weak and the cost of not understanding a loss is large. A useful rule: a complex model must beat a simple, explainable baseline out of sample by enough to justify its opacity, *and* you should be able to explain the majority of its behaviour with the tools above. If you cannot, the PM who says no is usually right.

## Takeaways

- PMs demand explainability to diagnose losses, manage risk exposures, judge durability, catch leaks, and value the model fairly.
- Start with a factor regression: in the example, 8% of a 12% return was momentum, leaving 4% of real alpha.
- Permutation importance shows which features matter, but correlated features split credit; permute groups together.
- Shapley-style attributions and partial dependence explain individual predictions and relationship shapes.
- An explanation is not a validation; a complex model must clearly beat a simple, explainable baseline to earn its place.
