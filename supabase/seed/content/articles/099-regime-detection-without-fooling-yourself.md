---
title: "Regime Detection Without Fooling Yourself"
topic_tag: "ai-ml"
---

Anyone who has watched markets for a few years notices that they have moods. There are long, calm stretches where prices drift upward and volatility is low, and there are sudden turbulent periods where correlations spike, everything falls together, and strategies that worked for years stop working. The idea of regime detection is to identify which mood the market is in and adapt: trade differently, size positions differently, or switch models entirely. It is an appealing idea, and machine learning offers many tools for it. It is also one of the easiest places to build something that looks brilliant in hindsight and adds nothing in real time.

## What a regime is

A regime is a period during which the statistical behavior of markets is roughly stable: similar volatility, similar correlations, similar relationships between signals and returns. Common examples include:

- **Volatility regimes**: calm versus stressed markets.
- **Trend regimes**: markets that persist in one direction versus markets that chop back and forth.
- **Macro regimes**: rising versus falling inflation, tightening versus easing monetary policy.
- **Correlation regimes**: periods when diversification works versus periods when all risky assets move together.

The key point is that regimes are not directly observable. Nobody announces that the market has entered a stressed regime. You have to infer it from data, and your inference will always be uncertain and somewhat delayed.

## Common tools

**Rules and thresholds.** The simplest approach: call the market stressed when a volatility index or realized volatility is above some level, or when price is below its 200-day moving average. These are transparent and hard to overfit badly, which is a real strength.

**Hidden Markov models (HMMs).** An HMM assumes the market switches between a small number of hidden states, each with its own return distribution, and that switching follows fixed probabilities. For example, a hypothetical two-state model might estimate:

- Calm state: annualized volatility around 12%, with a 98% daily probability of staying calm.
- Stressed state: annualized volatility around 35%, with a 95% daily probability of staying stressed.

These persistence probabilities imply an average stay of about 50 trading days in the calm state and about 20 in the stressed state, since the expected duration is one divided by the probability of leaving. Each day, the model outputs a probability of being in each state given the data so far.

**Clustering.** Group periods by features such as volatility, correlation, and trend strength using k-means or Gaussian mixtures, then label each cluster as a regime.

**Change-point detection.** Statistical tests that flag when the distribution of a series appears to have shifted.

## The hindsight trap

Here is where most regime work goes wrong. Many methods, including the standard way of fitting an HMM, can produce two very different outputs:

- **Filtered probabilities**: the probability of each regime at time t using only data up to time t.
- **Smoothed probabilities**: the probability of each regime at time t using the entire dataset, including data after t.

Smoothed estimates are much cleaner. They switch regimes crisply, right at the start of each crisis, because they have seen the crash that followed. If you backtest a strategy using smoothed regime labels, you are using future information, and results will look spectacular. Only filtered probabilities, from a model fitted only on data available at the time, are a fair test.

The same problem affects clustering fitted on the full sample, thresholds chosen after looking at the whole history, and even the choice of how many regimes to use. If you picked "three regimes" because three made the 2008 and 2020 crashes stand out neatly, that choice was informed by the future.

## Detection lag

Even an honest real-time model faces a fundamental delay. To distinguish a stressed regime from a calm regime having a few bad days, the model needs evidence, which means several days of large moves. By the time it is confident, a meaningful part of the damage may already be done.

This creates an uncomfortable trade-off:

- A **sensitive** model detects stress quickly but also triggers on many false alarms, causing you to de-risk unnecessarily and miss rebounds.
- A **conservative** model avoids false alarms but switches late, often near the bottom, and then switches back late as well.

Neither setting is free. It is common for a regime-switching overlay to look excellent with smoothed labels and roughly break even with real-time filtered labels once switching costs and whipsaws are included.

## Where regime models can help

None of this means regime detection is useless. It tends to work best when used modestly:

- **Risk scaling rather than prediction.** Volatility is persistent: high-volatility days tend to be followed by more high-volatility days. Scaling position sizes down when recent volatility is high is one of the more robust uses, because it relies on this persistence rather than on predicting direction.
- **Conditioning model weights.** Instead of hard switches, use regime probabilities as inputs or as soft weights that blend models. Gradual adjustments avoid the whipsaw cost of flipping between strategies.
- **Diagnosis.** Understanding which regimes a strategy made and lost money in is valuable even if you never trade on the regime signal. It tells you what the strategy is really exposed to.
- **Stress testing.** Regime models can generate realistic crisis scenarios for risk management.

## A disciplined workflow

1. Define regimes using a small number of economically meaningful features.
2. Fit the model in a walk-forward way: at each point, use only past data.
3. Use filtered, never smoothed, probabilities in backtests.
4. Include realistic delays between detection and action, and include transaction costs of switching.
5. Compare against simple baselines like a volatility threshold. If the ML model does not clearly beat the simple rule in real time, use the simple rule.
6. Prefer gradual position scaling over binary switching.

## Takeaways

- Regimes are unobservable and must be inferred with uncertainty and delay.
- Smoothed regime estimates use future data; only walk-forward filtered estimates are fair to backtest.
- Every detector trades off speed against false alarms, and both cost money.
- Volatility-based risk scaling is among the more robust uses of regime ideas.
- Always compare sophisticated regime models against simple, transparent threshold rules.
