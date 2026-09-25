---
title: "Trees vs Linear Models for Returns"
topic_tag: "ai-ml"
---

If you look at machine learning competitions on tabular data, gradient-boosted trees win again and again. So it is natural to assume they are the default choice for predicting asset returns too. Sometimes they are. But in finance, a plain regularized linear model is a surprisingly tough opponent, and choosing between them is less about which algorithm is "better" and more about what your data can support. This article compares the two families honestly, drawing on the "Regularized Linear Models for Returns" and "Tree Ensembles for Returns" lessons.

## What each model assumes

A **linear model** predicts the return as a weighted sum of features:

$$
\hat{r} = w_1 x_1 + w_2 x_2 + \dots + w_k x_k
$$

Each feature has one weight, and its effect is the same everywhere: a one-unit increase in momentum always adds the same amount to the forecast, whatever the other features say. Ridge and lasso add a penalty that shrinks weights toward zero, which limits overfitting.

A **tree ensemble** (random forest or gradient boosting) builds many decision trees, each splitting the data on questions like "is momentum above 0.4?" and "is volatility below 25%?" The final prediction is an average or sum over trees. Trees can capture two things linear models cannot, unless you engineer them by hand:

- **Non-linearity**: the effect of a feature can change with its level, for example momentum helping in the middle of its range but reversing at extremes.
- **Interactions**: the effect of one feature can depend on another, for example value working in large caps but not small caps.

## Why flexibility is a double-edged sword

In a low-noise problem, flexibility is almost pure upside: the model finds real structure that a linear model misses. In return prediction, most of the variation in the target is noise. A flexible model has more ways to explain that noise, so it needs more data to separate real structure from coincidence.

A useful way to think about it: every extra degree of freedom must be paid for with data. A linear model with 20 features has 20 weights to estimate. A boosted ensemble of 500 trees with depth 4 has thousands of split points and leaf values. If the true relationship is close to linear and weak, the tree ensemble will spend its extra capacity fitting noise, and out of sample it will often do no better, and sometimes worse, than ridge regression.

If you simulate a setting where returns depend weakly and linearly on two out of twenty features, with lots of noise, you typically see the tree model post a much higher in-sample fit and a lower out-of-sample fit than a ridge model. In one such hypothetical run, with 4,000 training rows, a boosted model with 300 trees of depth 4 explained more than half of the variance in training and scored a negative R-squared on the test set, meaning it forecast worse than simply predicting the average. Ridge sat near zero on both, which is roughly what the true, faint relationship allows. The trees did not find anything the linear model missed; there was nothing extra to find.

## When trees do earn their place

Trees tend to win when these conditions hold:

- **You have lots of data.** Large cross-sections, many years, or high-frequency data give the model enough examples to learn non-linear shapes reliably.
- **There are real interactions.** Conditioning effects are common in finance: a signal may only work when liquidity is high, or in certain volatility regimes, or for certain sectors.
- **Features are messy.** Trees are insensitive to monotone transformations and outliers in the inputs, since they only care about the ordering of values. Linear models need careful scaling, winsorizing, and transformation.
- **Missing data is common.** Many tree implementations handle missing values natively.

A reasonable pattern in practice is that trees give a modest improvement on large, rich datasets, and linear models are as good or better on smaller or noisier ones.

## Practical differences beyond accuracy

**Stability.** Linear model weights usually change smoothly as you add new data. Tree ensembles can reshuffle their splits significantly from one retrain to the next, producing forecasts that jump around. For a strategy that trades on forecast changes, instability means turnover, and turnover means costs.

**Extrapolation.** A linear model extends its trend beyond the training range, which can be dangerous if a feature reaches an unprecedented level. A tree model flattens out at the edge of its training data, predicting whatever it saw at the extremes. Neither behavior is automatically right, but you should know which one you are getting when markets move into unfamiliar territory.

**Interpretability.** A linear model's weights can be read directly: "a one standard deviation increase in value adds 5 basis points to the forecast." Tree ensembles need tools like permutation importance or SHAP values to explain, and those explanations are approximations. For more on why this matters to portfolio managers, see the article on explainability.

**Tuning burden.** Ridge has one main hyperparameter. Boosting has many: learning rate, depth, number of trees, subsampling, leaf sizes. Every hyperparameter you tune is another opportunity to overfit your validation set.

## A sensible workflow

1. **Build a strong linear baseline first.** Carefully transformed features, cross-sectional ranking or standardization, and a ridge or lasso penalty chosen by time-ordered cross-validation.
2. **Try a heavily regularized tree model.** Shallow depth (2 to 4), small learning rate, large minimum leaf size, and early stopping based on a purged validation fold.
3. **Compare out of sample and after costs.** Look at the information coefficient over time, turnover, and performance by sub-period, not just a single headline number.
4. **Inspect what the trees learned.** If the improvement comes from a clear, stable interaction you can explain, consider adding that interaction explicitly to the linear model. You may get most of the benefit with far less complexity.
5. **Consider blending.** An average of the linear and tree forecasts is often more robust than either alone, because their errors are not perfectly correlated.

## The bigger point

The choice between trees and linear models is really a question about your data's signal-to-noise ratio and size. Algorithms that dominate benchmark leaderboards were tuned on problems where the target is mostly predictable. Returns are mostly not. Default to the simplest model that captures the structure you can justify, and make the complex model prove it adds something real out of sample.

## Takeaways

- Linear models assume constant, additive effects; trees capture non-linearity and interactions.
- In noisy return data, extra flexibility often fits noise rather than structure.
- Trees tend to help with large datasets, real conditional effects, messy features, and missing data.
- Linear models are more stable, easier to explain, and have fewer hyperparameters to overfit.
- Build a linear baseline first, then make the tree model beat it out of sample and after costs.
