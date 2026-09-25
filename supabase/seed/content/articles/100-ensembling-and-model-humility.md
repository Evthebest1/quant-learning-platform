---
title: "Ensembling and Model Humility"
topic_tag: "ai-ml"
---

In most machine learning competitions, the winning entry is not one brilliant model. It is an average of many decent ones. The same idea is even more valuable in trading, for a reason that has nothing to do with leaderboards: in finance you should never trust a single model very much. Ensembling is the practical form of that humility. It reduces the damage any one model's mistakes can do, and it gives you a free measure of how uncertain your prediction is. This article shows why averaging works, how much it helps, and where it stops helping.

## Why averaging reduces error

Every model's prediction contains two parts: the part that tracks the truth and the part that is noise specific to that model (its particular training sample, random seed, hyperparameters, and quirks). When you average several models, the shared truth stays, while model-specific noise partly cancels.

How much it cancels depends on how correlated the models' errors are. If you average $N$ predictions, each with error variance $\sigma^2$ and pairwise error correlation $\rho$, the variance of the average's error is

$$\sigma^2 \left( \rho + \frac{1 - \rho}{N} \right)$$

Two extreme cases make the formula intuitive:

- If $\rho = 1$, the models make identical errors and averaging does nothing: the variance stays $\sigma^2$.
- If $\rho = 0$, errors are independent and the variance falls to $\sigma^2 / N$.

A realistic case: 10 models with error correlation 0.5. The variance becomes $\sigma^2 (0.5 + 0.05) = 0.55\,\sigma^2$, a 45% reduction. Add a thousand more models and you only get to $0.5\,\sigma^2$. **The correlated part of the error is a floor that no amount of averaging removes.** That is the central lesson: diversity between models matters more than the number of models.

## A worked example with information coefficients

Suppose you have three return-prediction models, each with an information coefficient (IC, the correlation between prediction and realized return) of 0.03. How good is their equal-weighted average?

If each model's predictions are scaled to the same variance, and the pairwise correlation between the models' predictions is $\rho$, the IC of the average is

$$\text{IC}_{\text{avg}} = \frac{3 \times 0.03}{\sqrt{3 + 6\rho}}$$

The numerator adds up three ICs; the denominator is the standard deviation of the sum of three correlated predictions (3 variances plus 6 covariance terms).

- If the models are similar, with $\rho = 0.6$: $\text{IC}_{\text{avg}} = 0.09 / \sqrt{6.6} \approx 0.035$.
- If they are different, with $\rho = 0.2$: $\text{IC}_{\text{avg}} = 0.09 / \sqrt{4.2} \approx 0.044$.

Same three individual ICs. The diverse ensemble is roughly 25% better than the similar one, and nearly 50% better than any single model. In a field where an IC of 0.03 versus 0.045 can be the difference between a marginal strategy and a solid one, that is a big deal.

## Where diversity comes from

Averaging five copies of the same model trained with different random seeds helps a little: it smooths out randomness in training. Real diversity comes from bigger differences:

- **Different model families.** A regularized linear model and a gradient-boosted tree make different kinds of mistakes.
- **Different feature sets.** One model on price-based features, one on fundamentals, one on text-derived features.
- **Different training windows.** A model fitted on the last 2 years and one fitted on the last 10 disagree most when conditions change, which is when you most want a second opinion.
- **Different targets.** Models predicting 1-day, 5-day, and 20-day returns capture different horizons of the same underlying effect.
- **Bagging.** Training the same model on many resampled versions of the data (random forests are built this way) produces diversity cheaply, although in time series the resampling must respect time order and overlapping labels.

## Equal weights are hard to beat

The obvious next step is to learn the best weights for combining the models: give more weight to the model with the best historical IC. In practice this often disappoints. The historical ICs are estimated with a lot of noise, so "optimal" weights mostly chase whichever model got lucky in the sample. Equal weights, or weights shrunk heavily toward equal, are frequently better out of sample.

This is a recurring theme in finance: when estimates are noisy, simple and stable beats clever and fitted. A good rule is to start with equal weights and require strong, stable evidence across many walk-forward folds before deviating.

## Disagreement as a risk signal

An ensemble gives you something a single model cannot: a measure of its own uncertainty. When all models agree that a stock will outperform, the prediction is more trustworthy than when half say up and half say down, even if the averages are the same.

You can use disagreement directly:

- **Size by agreement.** Scale positions down when the spread of model predictions is wide.
- **Flag regime changes.** A sudden rise in average disagreement across the whole universe often means market conditions have moved outside what the models were trained on.
- **Diagnose problems.** If one model starts disagreeing with all the others, check its data feed before trusting it.

## Model humility beyond ensembles

Ensembling is one expression of a broader attitude. A few others:

- **Shrink predictions toward zero.** Raw model outputs are usually too confident. Multiplying forecasts by a factor below one, calibrated out of sample, often improves the portfolio built from them.
- **Cap any single model's influence** on the portfolio, however good its backtest.
- **Keep a simple baseline in the mix.** A plain linear model or a well-known factor acts as an anchor. If your complex model cannot beat the baseline out of sample, the baseline wins.
- **Remember what ensembles cannot fix.** If every model shares the same leaked feature or the same survivorship-biased universe, averaging them preserves the bias perfectly. Shared data problems are the ultimate correlated error.

## Takeaways

- Averaging models cancels their individual noise, but only the uncorrelated part: error variance falls to $\sigma^2(\rho + (1-\rho)/N)$.
- In the example, three models with IC 0.03 combined to about 0.035 when similar and 0.044 when diverse.
- Diversity (different families, features, windows, targets) matters more than model count.
- Equal weights often beat fitted weights because historical performance is estimated with noise.
- Ensemble disagreement is a useful uncertainty signal for sizing and for spotting broken inputs.
