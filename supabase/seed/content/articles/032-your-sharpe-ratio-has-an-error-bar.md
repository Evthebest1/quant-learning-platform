---
title: "Your Sharpe Ratio Has an Error Bar"
topic_tag: "math-stats"
---

The Sharpe ratio is the first number anyone asks about a strategy. "What's the Sharpe?" A backtest with a Sharpe of 1.5 sounds better than one with 1.0, and a live track record with a Sharpe of 2 sounds like a winner. But a Sharpe ratio computed from data is an **estimate**, and like every estimate it comes with uncertainty. That uncertainty is usually much larger than people expect.

## The quantity being estimated

The Sharpe ratio is expected excess return divided by volatility:

$$
SR = \frac{\mu - r_f}{\sigma}.
$$

You never observe $\mu$ or $\sigma$ directly. You observe a sample of returns and compute their average and standard deviation. The resulting $\widehat{SR}$ is a noisy estimate of the true $SR$, and the noise comes mostly from the average return. Volatility can be estimated fairly precisely from a few months of daily data. The mean return cannot, even with years of data.

## The standard error

For returns that are independent and roughly normal, a widely used approximation (due to Andrew Lo) for the standard error of the Sharpe ratio, measured per period over $n$ periods, is

$$
\text{SE}(\widehat{SR}) \approx \sqrt{\frac{1 + \tfrac{1}{2}SR^2}{n}}.
$$

When you use daily data, the per-day Sharpe is tiny (an annual Sharpe of 1 is about $1/\sqrt{252} \approx 0.063$ per day), so the $\tfrac{1}{2}SR^2$ term is negligible. Annualizing then gives a very handy rule of thumb:

$$
\text{SE}(\widehat{SR}_{\text{annual}}) \approx \frac{1}{\sqrt{T}},
$$

where $T$ is the length of the track record in years.

That's the whole result. The precision of a Sharpe ratio depends almost entirely on **how many years** of data you have, not on how many trades or data points.

## A worked number

Suppose a hypothetical strategy has a true annual Sharpe of 1.0, and you observe three years of daily returns.

$$
\text{SE} \approx \frac{1}{\sqrt{3}} \approx 0.58.
$$

A rough 95% confidence interval is $1.0 \pm 1.96 \times 0.58$, or about −0.13 to 2.13. So three years of a genuinely good strategy are consistent with anything from "loses money" to "exceptional."

A simulation of 20,000 hypothetical three-year daily track records, each from a strategy with a true Sharpe of exactly 1.0, gives:

- Standard deviation of the estimated Sharpe: about 0.58, matching the formula.
- Middle 90% of estimates: roughly 0.03 to 1.96.
- About 4% of the time, the observed Sharpe was *negative*.
- About 4% of the time, it was *above 2*.

Same strategy, same true quality. One run looks like a failure, another looks like a star.

## How long until you know?

Turn the question around. To be reasonably confident a strategy's Sharpe is above zero, you want the estimate to be about two standard errors above zero:

$$
SR \times \sqrt{T} \ge 2 \quad\Longrightarrow\quad T \ge \frac{4}{SR^2}.
$$

- True Sharpe 2.0: about 1 year.
- True Sharpe 1.0: about 4 years.
- True Sharpe 0.5: about 16 years.

A Sharpe of 0.5 is a respectable long-run number for many investment strategies, and you need well over a decade of data just to be confident it is positive. This is why investors are skeptical of short track records, and why high-Sharpe, high-frequency strategies can be validated quickly while slow macro strategies essentially never can be with statistical certainty.

## Why sampling more often doesn't help

A common instinct is: "I'll use minute data instead of daily, and get millions of data points." For the Sharpe ratio, this barely helps. The error in the mean return depends on the total time span, not on how finely you slice it. Chop three years into more pieces, and each piece has proportionally less mean and the same total uncertainty. Higher frequency improves your estimate of *volatility*, which was already the precise part.

What does help is a strategy that makes *many independent bets* in a given period, like a market maker or a cross-sectional strategy trading hundreds of stocks. Those strategies have high Sharpe ratios in the first place, and $T \ge 4/SR^2$ becomes short.

## Things that make the error bar even wider

The $1/\sqrt{T}$ rule assumes independent, normal returns. Real strategies often break both assumptions:

- **Fat tails and negative skew.** Strategies that sell insurance (short options, carry trades) produce steady gains with occasional large losses. The standard error in Lo's full formula grows with skewness and kurtosis, and a three-year sample may not contain a single crash, making the estimate look better and more certain than it is.
- **Autocorrelation.** If returns are smoothed or trend over days (common with illiquid assets or monthly-marked portfolios), the naive annualization overstates the Sharpe and understates its error.
- **Selection.** If this Sharpe is the best of many strategies you tried, it is biased upward on top of being noisy. The winner's curse article covers that.

## How to use this in practice

1. Always report a Sharpe with its track-record length, and mentally attach $\pm 1/\sqrt{T}$.
2. Don't rank strategies on Sharpe differences smaller than the error bar. A 1.4 versus 1.2 over two years is not a meaningful difference.
3. Be extra suspicious of a high Sharpe from a short sample of a strategy with negative skew.
4. For backtests, the backtesting and strategy evaluation module covers corrections like the deflated Sharpe ratio, which adjust for both noise and the number of variations tested.

## Takeaways

- A measured Sharpe ratio is an estimate; with daily data its annualized standard error is roughly $1/\sqrt{\text{years}}$.
- Three years of a true Sharpe 1.0 strategy gives a 95% range of roughly −0.1 to 2.1.
- Confidence that a Sharpe is positive needs about $4/SR^2$ years: 4 years for SR 1, 16 for SR 0.5.
- Sampling at higher frequency does not shrink the error; only a longer time span or more independent bets does.
- Fat tails, autocorrelation, and selection all make the true uncertainty larger than the simple formula.
