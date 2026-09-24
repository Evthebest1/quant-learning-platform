---
title: "Expected Value vs. Variance of a Strategy"
topic_tag: "trading"
---

When people compare strategies, they usually look first at average return. That's natural, since average return is what you're trying to earn. But a strategy is really described by at least two numbers: **what it earns on average (expected value) and how much the results scatter around that average (variance, or its square root, volatility).** Looking at only the first is one of the most expensive mistakes in trading. This article explains why the second number matters just as much, and how professionals combine the two.

## Two strategies, one choice

Consider two hypothetical strategies, both measured in annual terms:

- **Strategy A:** expected return 10%, volatility 10%.
- **Strategy B:** expected return 15%, volatility 40%.

On average return alone, B wins easily. But look at what those numbers mean over time.

## Variance eats compound growth

You don't earn the average return; you earn the *compound* return. And compounding punishes volatility. A good approximation for the long-run compound growth rate is:

$$
g \approx \mu - \frac{\sigma^2}{2}
$$

where $\mu$ is the average (arithmetic) return and $\sigma$ is volatility. The $\sigma^2 / 2$ term is called **volatility drag**.

Apply it:

- Strategy A: $0.10 - 0.10^2 / 2 = 0.095$, so about 9.5% a year compounded.
- Strategy B: $0.15 - 0.40^2 / 2 = 0.07$, so about 7% a year compounded.

The strategy with the higher *average* return grows *more slowly* over time. The drag from 40% volatility is 8 percentage points a year, more than wiping out B's 5-point advantage in average return.

The intuition is the +50%/−50% example: a gain of 50% followed by a loss of 50% leaves you at $1.5 \times 0.5 = 0.75$, down 25%, even though the average return was zero. The bigger the swings, the bigger this effect.

## Risk-adjusted return: the Sharpe ratio

Because expected return and volatility both matter, traders combine them. The standard measure is the **Sharpe ratio**:

$$
\text{Sharpe} = \frac{\mu - r_f}{\sigma}
$$

where $r_f$ is the risk-free rate. It measures how much excess return you earn per unit of volatility. To keep the numbers simple, ignore the risk-free rate for these hypothetical strategies:

- Strategy A: $10 / 10 = 1.0$.
- Strategy B: $15 / 40 = 0.375$.

A is a far better strategy *per unit of risk*. And here's the key insight: **with a high-Sharpe strategy, you can always add leverage to get more return.** Lever Strategy A 1.5x and you get (ignoring financing costs) 15% expected return with 15% volatility. That's the same average return as B with less than half the volatility, and a compound growth rate of about $0.15 - 0.15^2 / 2 \approx 13.9\%$ versus B's 7%.

This is why professional allocators care so much about Sharpe: return can be scaled up or down with leverage, but return *per unit of risk* can't be manufactured.

## What a Sharpe ratio feels like

If annual returns are roughly normally distributed, the Sharpe ratio tells you directly how often you'll have a losing year. The probability of a negative year is about $\Phi(-\text{Sharpe})$, where $\Phi$ is the standard normal cumulative distribution function:

| Annual Sharpe | Chance of a losing year |
|---|---|
| 0.5 | about 31% |
| 1.0 | about 16% |
| 2.0 | about 2.3% |

A Sharpe of 0.5 is a respectable number for many long-term strategies, yet it means losing money in nearly one year out of three. If you don't expect that, you'll abandon a perfectly good strategy during a normal bad year.

## Variance also hides the edge

Volatility has a second cost: it makes your edge hard to *see*. The t-statistic of a strategy's average return after $T$ years is approximately:

$$
t \approx \text{Sharpe} \times \sqrt{T}
$$

To reach $t = 2$, a common rough threshold for "probably not luck":

- A Sharpe 1.0 strategy needs about $(2 / 1)^2 = 4$ years of track record.
- A Sharpe 0.5 strategy needs about $(2 / 0.5)^2 = 16$ years.

A low-Sharpe strategy might be genuinely good and you may still never be able to prove it with the data you have. High variance relative to mean makes both the investor's job and the researcher's job harder.

## Beyond mean and variance

Mean and variance are the starting point, not the whole picture. Two strategies with identical means and volatilities can still be very different:

- **Skew.** One strategy might make small steady gains with rare large losses (negative skew); another the opposite (positive skew). Sharpe can't tell them apart, but they feel completely different to run and have very different risk of ruin.
- **Fat tails.** Real returns have more extreme days than a normal distribution predicts, so a Sharpe-based "chance of a losing year" is a floor on bad outcomes, not a ceiling.
- **Drawdown.** How deep and how long the worst losing stretch is. Investors react to drawdowns, not to standard deviations.
- **Correlation with everything else.** A modest-Sharpe strategy that makes money when your other strategies lose can be worth more to a portfolio than a high-Sharpe one that loses at the same time.

The portfolio theory and risk modules go deeper into these. The habit to build now: whenever you see an average return, immediately ask "and how much does it vary?"

## Takeaways

- A strategy has at least two key numbers: expected return and volatility. Looking at only the first is misleading.
- Compound growth is roughly $\mu - \sigma^2/2$. High volatility can make a higher-average strategy grow more slowly.
- The Sharpe ratio measures return per unit of risk. Higher Sharpe strategies can be levered to match any target return.
- A Sharpe of 0.5 still means a losing year roughly one time in three. Know what normal pain looks like before you start.
- Low Sharpe also means you need many years of data to tell your edge from luck.
