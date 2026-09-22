---
title: "Descriptive Statistics and Summarizing Data"
order: 1
est_minutes: 25
---

## Theory

Before you can test whether a trading signal has any edge, you need a vocabulary for describing what a pile of numbers actually looks like. That's what descriptive statistics gives you: a compact set of numbers that summarize a larger dataset without you having to stare at every row. It sounds basic, and it is — but every quant who has ever been burned by a strategy that looked great "on average" learned the hard way that the average is only ever part of the story.

Start with location. The **mean** of a dataset $x_1, x_2, \dots, x_n$ is

$$
\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i
$$

It's the balance point of the data — mathematically, the value that minimizes the sum of squared distances to every point. That property (minimizing squared error) is why it shows up everywhere in regression later in this course. But the mean has a well-known weakness: it's sensitive to outliers. One day where a stock gaps 40% on an acquisition rumor can drag a "typical daily return" figure far from what any ordinary day actually looks like.

The **median** — the middle value when data is sorted — doesn't care about the magnitude of extreme values, only their rank. If your daily P&L series has one freak day of +\$50,000 in a sea of days between -$500 and +$800, the mean will scream "great trader," the median will tell you the truth about a typical day. On a desk, when someone quotes you a fund's "average return," your first instinct should be to ask for the median too, and for the shape of the distribution around it.

That shape is captured by **spread**, and here's where it gets directly relevant to risk. **Variance** measures the average squared deviation from the mean:

$$
s^2 = \frac{1}{n-1}\sum_{i=1}^{n} (x_i - \bar{x})^2
$$

Note the $n-1$ instead of $n$ — this is Bessel's correction, which corrects for the fact that when you estimate the mean from the same sample, you use up one "degree of freedom," and dividing by $n$ would systematically underestimate the true population variance. This matters more than it sounds: with small samples (and in trading, a strategy's live track record is often a small sample), that correction changes your risk estimate meaningfully.

The **standard deviation** $s = \sqrt{s^2}$ is just the square root, which puts the spread back into the same units as the original data (dollars, percent returns, basis points) rather than squared units. In trading this is volatility — arguably the single most quoted statistic in the industry. When someone says "this strategy runs at 12% annualized vol," they're quoting a standard deviation of returns, scaled by $\sqrt{252}$ trading days.

Beyond location and spread, distributions have shape. **Skewness** measures asymmetry — a right-skewed (positively skewed) return distribution has a long tail of rare big gains, while a left-skewed one has a long tail of rare big losses. This matters enormously in trading: a strategy that "wins small, loses big" (negative skew — think short-volatility strategies) can look fantastic on a Sharpe ratio for years and then blow up. **Kurtosis** measures tail thickness relative to a normal distribution — "fat tails" mean extreme moves happen more often than a bell curve would predict, which is basically the default assumption you should have about financial returns until proven otherwise.

Quantiles generalize the median: the $p$-th percentile is the value below which $p\%$ of the data falls. In risk management, quantiles are the language of **Value at Risk (VaR)**: "the 5th percentile of the daily P&L distribution is -\$120,000" means on 5% of days, historically, you'd have lost at least that much. The **interquartile range** (75th percentile minus 25th percentile) gives you a spread measure that, like the median, is robust to outliers — useful for flagging data errors or genuinely unusual trading days without an outlier hijacking your whole analysis.

Finally, always visualize before you trust a single number. A histogram or box plot can reveal bimodality, fat tails, or a handful of contaminated data points (bad ticks, stock splits not adjusted for, halted trading days) that would otherwise quietly corrupt your mean and variance. This is not optional bookkeeping — it's the first line of defense against building a beautiful statistical argument on top of garbage inputs. The entire discipline of statistical inference that follows in this course — confidence intervals, hypothesis tests, regression — inherits whatever sins are baked into these summary numbers. Get the descriptive stage right, or nothing downstream is trustworthy.

## Examples

**Example 1: Daily returns of a small-cap stock.**
Suppose over 10 trading days a stock has daily returns (in %): 1.2, -0.5, 0.8, 2.1, -1.0, 0.3, -0.2, 15.0, 0.6, -0.4 (that 15.0% day was an earnings surprise).

Mean: sum = 1.2 - 0.5 + 0.8 + 2.1 - 1.0 + 0.3 - 0.2 + 15.0 + 0.6 - 0.4 = 17.9, so $\bar{x} = 17.9/10 = 1.79\%$.

Median: sort the values: -1.0, -0.5, -0.4, -0.2, 0.3, 0.6, 0.8, 1.2, 2.1, 15.0. With 10 values, median is the average of the 5th and 6th: $(0.3 + 0.6)/2 = 0.45\%$.

*Why this matters on a desk*: the mean (1.79%) makes this stock look like it's on a tear; the median (0.45%) shows that a "typical" day was much more modest, and the entire average was hijacked by one earnings gap. If you were pitching this as a systematic long signal, quoting the mean alone would be misleading — always show both.

**Example 2: Volatility comparison for position sizing.**
Two signals both have a mean daily return of 0.10%. Signal A has a standard deviation of 0.5%; Signal B has a standard deviation of 2.0%.

Annualized volatility: $\sigma_{\text{annual}} = \sigma_{\text{daily}} \times \sqrt{252}$.
Signal A: $0.5\% \times \sqrt{252} \approx 0.5\% \times 15.87 \approx 7.9\%$.
Signal B: $2.0\% \times \sqrt{252} \approx 31.7\%$.

*Why this matters on a desk*: identical average returns but a 4x difference in volatility means wildly different Sharpe ratios (roughly 4x apart, since Sharpe is return divided by volatility) and wildly different position sizes to hit the same target risk budget. Never quote average return without volatility next to it.

**Example 3: Skew in a covered-call strategy.**
A covered-call overlay collects small option premiums most months but occasionally caps large upside moves. Suppose monthly returns over two years (24 months) show a mean of 0.8%, a median of 1.1%, with most months clustered between 0.5% and 1.5%, but three months capped near -0.2% (relatively) when the stock ripped and the calls got assigned away, cutting off the tail. Here mean < median, indicating **negative skew** even though the strategy "wins" (positive return) most months.

*Why this matters on a desk*: a negatively skewed strategy can post a long string of small, steady, positive months, building investor confidence, right up until it doesn't. Skew tells you about tail risk that a mean/variance summary alone hides — critical context before sizing or leveraging such a strategy.

## Problems

**Problem 1.** A trader records the following 8 daily P&L figures (in \$): 200, -150, 300, 50, -400, 100, 250, -50. Compute the mean and the median.

**Problem 2.** Using the same 8 values from Problem 1, compute the sample variance and sample standard deviation (use $n-1$ in the denominator).

**Problem 3.** A fund reports monthly returns for the past 6 months (in %): 2.0, 1.5, -3.0, 2.5, 1.8, -0.5. Find the sample mean, sample standard deviation, and comment on whether the mean alone gives an investor a complete picture.

**Problem 4.** A dataset of 20 daily returns has a mean of 0.05% and you're told the 5th percentile (i.e., the value below which the worst 5% of days fall) is -3.2%. Explain in one or two sentences what this number tells a risk manager, and why it's more informative than the standard deviation alone for tail risk.

**Problem 5 (finance-flavored).** Two competing signals, A and B, are backtested over the same 100 days. Signal A: mean daily return 0.08%, standard deviation 0.9%. Signal B: mean daily return 0.05%, standard deviation 0.3%. Annualize both the mean return (multiply by 252) and the volatility (multiply by $\sqrt{252}$) for each signal, then compute each signal's annualized Sharpe ratio (assume a zero risk-free rate, Sharpe = annualized mean / annualized volatility). Which looks better on a risk-adjusted basis?

**Problem 6 (harder, finance-flavored).** A strategy has 250 daily returns with mean 0.04% and median 0.09%, and a small number of days with sharp negative returns around -5%. Based only on this description (no need to compute anything), what does the relationship between the mean and median suggest about the skew of this strategy's returns, and what practical risk does that imply for someone allocating capital to it?

## Solutions

**Solution 1.**
Sum = 200 - 150 + 300 + 50 - 400 + 100 + 250 - 50 = 300.
Mean = $300 / 8 = 37.5$.
Sorted values: -400, -150, -50, 50, 100, 200, 250, 300.
With 8 values, median = average of 4th and 5th sorted values = $(50 + 100)/2 = 75$.

**Solution 2.**
Mean $\bar{x} = 37.5$ (from Solution 1). Deviations from mean and squares:
200 - 37.5 = 162.5 → 26,406.25
-150 - 37.5 = -187.5 → 35,156.25
300 - 37.5 = 262.5 → 68,906.25
50 - 37.5 = 12.5 → 156.25
-400 - 37.5 = -437.5 → 191,406.25
100 - 37.5 = 62.5 → 3,906.25
250 - 37.5 = 212.5 → 45,156.25
-50 - 37.5 = -87.5 → 7,656.25

Sum of squared deviations = 26,406.25 + 35,156.25 + 68,906.25 + 156.25 + 191,406.25 + 3,906.25 + 45,156.25 + 7,656.25 = 378,750.
Sample variance $s^2 = 378,750 / (8-1) = 378,750/7 \approx 54,107.14$.
Sample standard deviation $s = \sqrt{54,107.14} \approx 232.6$.

**Solution 3.**
Sum = 2.0 + 1.5 - 3.0 + 2.5 + 1.8 - 0.5 = 4.3.
Mean = $4.3/6 \approx 0.717\%$.
Deviations: 2.0-0.717=1.283, 1.5-0.717=0.783, -3.0-0.717=-3.717, 2.5-0.717=1.783, 1.8-0.717=1.083, -0.5-0.717=-1.217.
Squares: 1.646, 0.613, 13.816, 3.179, 1.173, 1.481. Sum ≈ 21.908.
Sample variance = $21.908/5 \approx 4.382$. Sample standard deviation ≈ $2.09\%$.
Comment: a mean of 0.72% with a standard deviation of over 2% (roughly 3x the mean) tells you returns are highly variable month to month; one -3.0% month single-handedly drags the number down. An investor seeing only "0.72% average monthly return" without this volatility context would badly underestimate how bumpy the ride actually is.

**Solution 4.**
This is a Value-at-Risk-style statement: on the worst 5% of days in this dataset, the return was -3.2% or worse. It's more informative than the standard deviation alone because standard deviation treats gains and losses symmetrically and assumes (implicitly, if you convert it to a normal-distribution VaR) a bell-shaped tail. The empirical 5th percentile captures whatever the actual shape of the left tail is — including fat tails or skew — without assuming any particular distribution shape.

**Solution 5.**
Signal A: annualized mean = $0.08\% \times 252 = 20.16\%$. Annualized volatility = $0.9\% \times \sqrt{252} \approx 0.9\% \times 15.87 \approx 14.28\%$. Sharpe = $20.16/14.28 \approx 1.41$.
Signal B: annualized mean = $0.05\% \times 252 = 12.6\%$. Annualized volatility = $0.3\% \times 15.87 \approx 4.76\%$. Sharpe = $12.6/4.76 \approx 2.65$.
Even though Signal A has a higher raw annualized return (20.16% vs 12.6%), Signal B has the much better risk-adjusted return (Sharpe ≈ 2.65 vs 1.41), because its volatility is so much lower. On a desk, Signal B would generally be preferred — it can be leveraged up to match A's volatility while still producing a higher expected return per unit of risk.

**Solution 6.**
Mean (0.04%) is noticeably below the median (0.09%), which means a small number of large negative values are pulling the mean down below the "typical" day. This is the signature of **negative skew** — the strategy makes small, steady gains most days but is exposed to occasional sharp drawdowns. Practically, this means naive metrics like the mean return or even the Sharpe ratio (which only uses mean and standard deviation) can overstate how safe the strategy looks; an allocator should specifically examine tail risk (worst-day, worst-week losses, or a stress-tested drawdown) before sizing a position, rather than trusting the average return in isolation.
