---
title: "Fat Tails: Why the Normal Distribution Lies About Risk"
topic_tag: "math-stats"
---

Almost every introductory finance model assumes returns follow a normal distribution: the familiar bell curve. It is convenient, it has clean formulas, and for everyday moves it fits reasonably well. The problem is at the edges. Real markets produce extreme days far more often than the bell curve allows. That property is called having **fat tails**, and ignoring it is how careful-looking risk models blow up.

## What the bell curve predicts

A normal distribution is fully described by its mean and its standard deviation $\sigma$. Once you know those, the probability of any move is fixed. A useful way to talk about moves is in "sigmas": a 3-sigma day is a move three standard deviations from the mean.

Under a normal distribution:

- A move beyond 3 sigma (in either direction) has probability about 0.27%. With roughly 252 trading days per year, that is about 0.68 such days per year, or one every year and a half.
- A move beyond 5 sigma has probability about $5.7 \times 10^{-7}$. That works out to roughly one day every 6,900 years.
- A move beyond 10 sigma is so unlikely that it should never have happened in the history of the universe.

Now compare with reality. Stock indices, currencies, and commodities have all had multiple 5-sigma days within a single trader's career, and several famous crashes were well beyond 10 sigma when measured against the volatility that preceded them. Either the universe is very unlucky, or the model is wrong. It is the model.

## A fat-tailed alternative

A simple fat-tailed distribution is the **Student-t distribution**. It looks like a bell curve in the middle, but its tails decay much more slowly. It has a parameter called degrees of freedom, $\nu$; smaller $\nu$ means fatter tails. Values between 3 and 5 are often used for daily returns.

To compare fairly, scale a t-distribution with $\nu = 3$ so that it has the same standard deviation as the normal. Then compute how often each produces extreme moves (probabilities are for a move of that size in either direction, per day):

| Move size | Normal | Student-t, $\nu = 3$ | Ratio |
|---|---|---|---|
| Beyond 3 sigma | 0.27% | 1.38% | about 5x |
| Beyond 5 sigma | 0.000057% | 0.32% | about 5,600x |
| Beyond 10 sigma | effectively 0 | 0.042% | astronomically more |

Same volatility, radically different tail risk. Under the t-distribution, a 5-sigma day happens roughly once every 1.2 years instead of once every 6,900 years. A 10-sigma day happens about once a decade.

The key lesson: **standard deviation does not describe the tails.** Two return series can have identical volatility and very different chances of a catastrophic day.

## Measuring fatness: kurtosis

The standard statistic for tail fatness is **kurtosis**, the average fourth power of standardized returns:

$$
\text{kurtosis} = \mathbb{E}\left[\left(\frac{r - \mu}{\sigma}\right)^4\right].
$$

A normal distribution has kurtosis 3. People usually report **excess kurtosis**, which is kurtosis minus 3, so the normal has 0. Daily equity index returns commonly show excess kurtosis in the single digits or higher. The fourth power means a handful of extreme days dominate the calculation, which is exactly the point: kurtosis is a measure of how much the extremes matter.

A warning: sample kurtosis is itself very noisy. One crash day added to a data set can double it. Treat it as a flag ("tails are fat here"), not a precise number.

## Why fat tails happen

Several mechanisms push markets away from the bell curve:

- **Volatility changes over time.** Calm periods and turbulent periods alternate. Even if each day were normal given its current volatility, mixing low-volatility and high-volatility days produces a fat-tailed overall distribution. This is the idea behind GARCH models in the time-series lessons.
- **Feedback loops.** Falling prices trigger margin calls, stop-losses, and forced selling, which push prices down further.
- **Liquidity evaporates.** In stress, market makers widen spreads or step away, so each sell order moves the price more (see the market microstructure module).
- **Jumps.** Earnings, central bank decisions, defaults, and other news arrive in discrete chunks, not smoothly.

## Where it matters for traders

**Value at Risk (VaR).** A 99% one-day VaR computed with a normal distribution uses the 2.33-sigma quantile. That number can be roughly right in normal times, because the 99% level is not that far into the tail. The damage is in what VaR does not tell you: how bad losses are *beyond* the threshold. Under fat tails, the average loss on the worst 1% of days (expected shortfall) is much larger than a normal model implies.

**Short-option and carry strategies.** Selling insurance-like payoffs collects small, steady profits and occasionally takes a large loss. A normal model will call the large loss nearly impossible and make the strategy look far safer than it is. Its Sharpe ratio will look excellent right up until the tail event.

**Position sizing.** If you size so that a "5-sigma day" costs you 10% of your capital, you are assuming that day comes once in thousands of years. With realistic tails it may come every year or two.

**Stress tests.** Because historical tails are fatter than models, good risk management includes scenario analysis: "what if this position moves the way the worst historical day did?" rather than relying only on a distribution.

## Practical habits

1. Always look at a histogram of returns and a QQ-plot against the normal. Fat tails show up immediately as points curving away at both ends.
2. Report excess kurtosis and the worst few days alongside volatility.
3. When a model says an event is a once-in-a-millennium occurrence and it happens, update the model, not your belief about luck.
4. Prefer risk measures that look past the threshold, like expected shortfall, and complement them with historical stress scenarios.

## Takeaways

- The normal distribution fits the middle of return distributions well but badly underestimates extreme moves.
- With equal volatility, a Student-t with 3 degrees of freedom makes a 5-sigma day thousands of times more likely than the normal does.
- Volatility does not describe tail risk; kurtosis and historical worst days do, imperfectly.
- Changing volatility, feedback loops, liquidity withdrawal, and news jumps all fatten tails.
- Size positions and stress-test assuming extremes happen far more often than the bell curve says.
