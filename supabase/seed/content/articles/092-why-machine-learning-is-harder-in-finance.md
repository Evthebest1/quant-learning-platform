---
title: "Why Machine Learning Is Harder in Finance"
topic_tag: "ai-ml"
---

If you have trained an image classifier, you have seen machine learning at its most generous. You feed a network thousands of labelled cat and dog photos, it reaches 98% accuracy, and it keeps that accuracy next month and next year because cats do not change what they look like. Then you point the same toolkit at stock returns and get 51% accuracy that quietly drops to 49% the moment you trade it. Nothing is broken in your code. The problem is that financial data is a fundamentally harsher environment for learning, and understanding why is the first step to doing ML in trading without fooling yourself. The "Machine Learning for Trading" module opens with this topic for a reason.

## The signal is tiny

In an image, almost all of the information in the pixels is relevant to the label. In markets, almost all of the movement in a price is noise with respect to anything you can predict.

A useful way to measure this is the information coefficient (IC): the correlation between your prediction and the realized return. A good daily or weekly equity signal might have an IC of 0.02 to 0.05. That sounds like nothing, and in a sense it is. An IC of $0.03$ means your forecast explains about $0.03^2 = 0.0009$ of the variance of returns, less than a tenth of one percent. If you convert it to "did I get the direction right," a correlation of 0.03 corresponds to being right roughly 51% of the time.

Why does anyone bother? Because a small edge applied many times adds up. A rough rule from active management, often called the fundamental law, says the risk-adjusted performance of a strategy scales like

$$
\text{IR} \approx \text{IC} \times \sqrt{\text{breadth}}
$$

where breadth is the number of independent bets per year. With an IC of 0.03 and 1,000 genuinely independent bets, you get an information ratio near 0.95, which would be a very respectable strategy. The catch is the word "independent." Most bets are correlated with each other, so real breadth is far smaller than the number of trades you place.

The practical consequence: in finance you are trying to learn a pattern whose strength is comparable to the random fluctuations in your estimate of it. A flexible model will happily learn the noise instead.

## The data keeps changing underneath you

Image models rely on an assumption that the training data and the future data come from the same distribution. Statisticians call this stationarity. Markets violate it constantly.

- **Participants adapt.** If a pattern is profitable and visible, other people find it and trade it away. Your edge has a half-life.
- **Regimes shift.** Interest-rate environments, volatility levels, market structure, and regulation change. A relationship between two variables in a calm, low-rate period can reverse in a crisis.
- **The market reacts to models.** A cat does not change its appearance because a classifier exists. Prices do change when enough capital trades on the same signal.

This is why a model's backtest is an estimate of how it would have done in a world that no longer exists. The best you can hope for is that the underlying mechanism (someone paying for liquidity, someone forced to sell, a slow reaction to information) persists even as the details change.

## You do not have much data, even when you have a lot

A dataset of ten years of daily prices for 3,000 stocks has about 7.5 million rows. That feels big. But the effective sample size is much smaller than it looks:

- **Cross-sectional correlation.** On a day when the whole market falls 3%, most of your 3,000 observations are telling you the same thing.
- **Time is the bottleneck.** You only get to observe one history. Ten years contains a handful of market regimes and maybe two or three genuine crises. You cannot collect more 2008s.
- **Overlapping labels.** If your target is the 20-day forward return and you compute it every day, consecutive labels share 19 of their 20 days. Adjacent rows are nearly duplicates.

Compare this to an image dataset where each photo is a genuinely new, independent draw. Deep networks with millions of parameters thrive there. In finance, a model with millions of parameters on a few thousand effectively independent observations is a memorization machine.

## Feedback is slow and noisy

When an image classifier makes a mistake, you know immediately and unambiguously. When a trading model makes a bad prediction, you often cannot tell whether the model is wrong or you were just unlucky. With a strategy whose true Sharpe ratio is 1, you can easily have a losing year. Distinguishing a broken model from a normal drawdown can take many months of live data, and by the time you are confident, you may have lost real money or given up on something that was working.

This affects research too. Every time you look at the test set and adjust, you leak information from it into your choices. With a weak signal and one history, you run out of honest test data quickly.

## What this means for how you work

None of this means ML is useless in trading. It means the priorities flip compared to what you learn in a standard ML course.

1. **Simplicity is a feature.** Regularized linear models and shallow tree ensembles often beat deep networks on tabular return prediction, because they have fewer ways to memorize noise.
2. **Validation is the main event.** Purged, time-ordered cross-validation, walk-forward testing, and a strict holdout matter more than your choice of algorithm. The "Purged Cross-Validation" lesson covers the mechanics.
3. **Economic priors are data.** A feature with a plausible reason to work (a risk premium, a behavioral bias, a structural flow) deserves more trust than one the model found on its own.
4. **Expect decay.** Build in monitoring from the start and assume every signal will weaken.
5. **Where the signal is stronger, ML shines.** Problems like short-horizon execution, fraud detection, or parsing text have better signal-to-noise and more data than predicting monthly returns. That is where complex models earn their keep.

The images-versus-markets contrast is worth remembering every time a new AI technique makes headlines. The question is never "is this model powerful?" It is "does my problem have enough signal and stable enough structure for that power to help rather than hurt?"

## Takeaways

- Financial prediction has extremely low signal-to-noise: a good signal might explain under 1% of return variance.
- Markets are non-stationary; edges decay because participants adapt and regimes change.
- Large row counts hide small effective sample sizes due to correlation and overlapping labels.
- Validation discipline and economic reasoning matter more than model sophistication.
- Use complex models where signal is strong and data is plentiful; stay humble everywhere else.
