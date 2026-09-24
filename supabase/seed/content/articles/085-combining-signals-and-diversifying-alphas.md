---
title: "Combining Signals and Diversifying Alphas"
topic_tag: "research"
---

A single good trading signal is fragile. It can decay, get crowded, or go through a two-year drought that makes you doubt it ever worked. Professional quant funds rarely run one signal. They run dozens or hundreds, combined into a single forecast. The reason is simple arithmetic: several weak, independent edges combined are worth much more than any one of them. But the arithmetic has a catch, and the catch is correlation.

## The core formula

Suppose you have $N$ signals, each of which, traded alone, delivers the same Sharpe ratio $s$. Suppose every pair of them has the same return correlation $\rho$. If you combine them with equal risk weights, the Sharpe ratio of the combination is

$$SR_{combo} = s \sqrt{\frac{N}{1 + (N-1)\rho}}$$

The average return adds up linearly, but the risk adds up more slowly when the signals do not move together. That gap is where the benefit comes from.

Let us plug in numbers. Ten signals, each with Sharpe 0.5:

| Average correlation $\rho$ | Combined Sharpe |
|---|---|
| 0.0 | 1.58 |
| 0.3 | 0.82 |
| 0.6 | 0.63 |
| 1.0 | 0.50 |

With independent signals, ten mediocre edges become a strong strategy: Sharpe 1.58, more than three times any component. With perfectly correlated signals, you have simply built the same strategy ten times: Sharpe 0.5.

The middle rows are the realistic ones, and they are sobering. At a correlation of 0.3, ten signals only give you 0.82. This is why researchers obsess over whether a new signal is actually *new*.

## Why your signals are more correlated than you think

When you brainstorm ten signals, they often share hidden ingredients:

- **Same underlying factor.** A price-to-earnings signal, a price-to-book signal, and a price-to-sales signal are all mostly "value." They might have pairwise correlations of 0.6 or more.
- **Same data.** Three signals built from analyst estimates (revisions, surprise, dispersion) all respond when analysts collectively change their minds.
- **Same horizon and universe.** Two unrelated short-term signals trading the same liquid large-caps may both be exposed to the same bursts of market-wide volatility.
- **Same crowd.** If everyone trades a signal, its returns become correlated with every other crowded signal during deleveraging episodes, exactly when you need diversification most.

So before celebrating a new signal, check its correlation with everything you already have. A useful rule: the value of a new signal to your book depends less on its stand-alone Sharpe and more on the part of it that is not explained by your existing signals.

## Marginal value: the question that matters

Here is a concrete way to see it. You run an existing combined book with Sharpe 1.0. A colleague offers you a new signal with a stand-alone Sharpe of 0.8. Is it worth adding?

It depends on correlation. Regress the new signal's returns on your existing book's returns. The part left over, the **residual**, is the genuinely new information. If the new signal is 0.9 correlated with your book, its residual is small and adding it barely moves the needle; you may actually lose after accounting for extra complexity and turnover. If it is uncorrelated, even a stand-alone Sharpe of 0.4 can meaningfully lift the combination.

For two uncorrelated components, Sharpe ratios combine like the sides of a right triangle, when optimally weighted:

$$SR_{combo} = \sqrt{SR_1^2 + SR_2^2}$$

So adding an uncorrelated 0.4 signal to a 1.0 book gives $\sqrt{1.0^2 + 0.4^2} = \sqrt{1.16} \approx 1.08$. Adding a new 0.8 signal that is highly correlated with the book might give less than that. A weak but different signal can beat a strong but similar one.

## Ways to combine

There are several ways to turn many signals into one forecast, from simple to complex:

1. **Equal weight.** Standardise each signal (convert to z-scores so they are on the same scale) and average them. Crude, but hard to overfit, and surprisingly hard to beat.
2. **Inverse-volatility or risk parity.** Weight each signal so it contributes equal risk. Useful when some signals are much noisier than others.
3. **Weights proportional to historical performance.** Give more weight to signals with higher past IC or Sharpe. Sensible, but past performance estimates are noisy, so the weights end up partly fitting noise.
4. **Optimised weights.** Solve for the weights that maximised the historical Sharpe of the combination, using the correlation matrix. In theory optimal; in practice, the optimiser loves exploiting small, unreliable estimation errors, producing extreme weights that disappoint out of sample.

A practical middle path is to start from equal weights and move only modestly towards optimised weights, a form of **shrinkage**. The Optimization Methods and Portfolio Theory & Risk modules cover the mechanics; the research instinct is that simpler combinations usually hold up better.

## Combine forecasts, not portfolios

There is a subtle but important choice: do you combine the signals into one forecast and then build one portfolio, or build a portfolio for each signal and add the portfolios together?

Combining forecasts first is usually better. Imagine signal A wants to buy stock X and signal B wants to sell it. If you run separate portfolios, you buy X in one, sell it in the other, and pay transaction costs twice to end up flat. If you combine forecasts first, the two views net out before any trading happens, and you never trade X at all. With many signals, this internal netting can cut turnover dramatically.

## Diversify along several dimensions

Correlation between signals is lowest when they differ along several axes at once:

- **Data source:** prices, fundamentals, analyst data, alternative data.
- **Horizon:** a one-day reversal signal and a six-month momentum signal behave very differently.
- **Mechanism:** a risk premium, a behavioural bias, and a structural flow are unlikely to fail at the same time.
- **Asset class or region:** the same idea in equities and in futures can have low correlation.

When you plan your research agenda, think of it as filling in gaps in a grid, not just finding the next best idea.

## Takeaways

- Combining $N$ signals with Sharpe $s$ and average correlation $\rho$ gives $s\sqrt{N/(1+(N-1)\rho)}$.
- Ten 0.5-Sharpe signals give 1.58 if independent, but only 0.82 at a correlation of 0.3.
- Judge a new signal by its residual, uncorrelated contribution, not its stand-alone Sharpe.
- Simple combinations (equal weight, shrinkage) usually beat fully optimised weights out of sample.
- Combine forecasts before building portfolios to net out opposing trades and save costs.
