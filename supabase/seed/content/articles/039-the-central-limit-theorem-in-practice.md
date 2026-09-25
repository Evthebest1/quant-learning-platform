---
title: "The Central Limit Theorem in Practice"
topic_tag: "math-stats"
---

The central limit theorem (CLT) is the reason a huge amount of statistics works at all: average enough random draws together, and the average starts to look normally distributed, no matter how strange the underlying distribution was. Confidence intervals on a backtest's Sharpe ratio, t-tests on a signal's mean return, and the whole habit of quoting a mean plus or minus two standard errors all lean on it. The theorem is true. The catch is "enough": for calm, symmetric data that can mean a dozen observations, and for the skewed, fat-tailed data that markets actually produce, it can mean hundreds. This article works through both cases with real numbers.

## What the theorem actually says

Take any distribution with a finite mean $\mu$ and standard deviation $\sigma$, and draw $n$ independent samples from it. As $n$ grows, the distribution of the sample mean approaches a normal distribution centered at $\mu$ with standard deviation $\sigma/\sqrt{n}$, regardless of the shape of the original distribution. That last clause is the whole point: you do not need the underlying data to be normal, only well-behaved enough to have a finite variance.

What the theorem does not promise is a speed limit. It says convergence happens, not how many observations it takes. That gap between "eventually true" and "true enough to use tomorrow" is where a lot of practical statistics goes wrong.

## When convergence is fast

For distributions that are already close to symmetric with thin tails, the theorem kicks in almost immediately. The classic illustration is rolling a fair die: a single roll is uniform across 1 through 6, about as far from a bell curve as a bounded distribution gets. Sum ten rolls, though, and the result is already close to normal in shape. Uniform, binomial, and other symmetric, thin-tailed distributions typically look convincingly normal by the time you average 10 to 30 draws. This is why textbook exercises about coin flips and dice make the CLT look instant: those distributions have nothing extreme to average away.

## Why skew and fat tails slow it down

Daily financial returns are not dice rolls. A stylized but realistic model: on a typical day a stock returns something close to normal with a small positive drift, but on roughly 1 in 100 days it instead takes a sharp, sizeable loss, for example an earnings miss or a sudden de-risking event. Simulating two million days of a distribution built this way, mixing a calm regime 99% of the time with an occasional sharp-loss day 1% of the time, gives a single-day skewness of about $-1.17$ and excess kurtosis of about $6.6$: a strong negative skew and tails far fatter than a normal distribution's, which is a reasonable caricature of real single-stock daily returns.

The CLT still applies to this distribution; it has a finite variance. But its skewness fades slowly. A useful rule of thumb, confirmed by simulation here, is that the skewness of an $n$-day average shrinks roughly as the single-day skewness divided by $\sqrt{n}$:

$$
\text{skew of } n\text{-day mean} \approx \frac{\text{skew}_1}{\sqrt{n}}
$$

Starting from a single-day skew of $-1.17$, simulating 200,000 independent samples at each horizon gives:

| Horizon | $n$ | skewness of the mean |
|---|---|---|
| One week | 5 | $-0.53$ |
| One month | 20 | $-0.26$ |
| One quarter | 60 | $-0.15$ |
| One year | 250 | $-0.08$ |

The rule of thumb matches these almost exactly, for example $-1.17/\sqrt{20} \approx -0.26$. Even after a full trading year of averaging, the skewness has not vanished, it has just shrunk to a quarter of a normal distribution's typical noise level. The bulk of the distribution normalizes fast; the asymmetry lingers.

## Where it actually bites: the tail

The bulk of a distribution converging is not the same as the tail converging, and the tail is usually what a trader cares about. Using the same simulation, compare the 1st percentile of the $n$-day average (the loss level exceeded roughly one time in a hundred) to what a normal approximation with the same mean and standard deviation would predict:

| Horizon | $n$ | normal approximation | actual (simulated) |
|---|---|---|---|
| One week | 5 | $-1.18\%$ | $-1.48\%$ |
| One month | 20 | $-0.59\%$ | $-0.65\%$ |
| One year | 250 | $-0.166\%$ | $-0.173\%$ |

At a one-week horizon, the normal approximation understates the 1st-percentile loss by about a quarter: the true left tail is noticeably fatter than the CLT-based estimate. By one year of averaging the gap has mostly closed, but it never fully disappears, because the underlying single-day distribution never stops being skewed.

There is a formal version of this: the Berry–Esseen theorem bounds the largest possible gap between the true cumulative distribution of the $n$-day mean and a normal one, roughly as

$$
\text{max gap} \le \frac{C \cdot \rho}{\sigma^3 \sqrt{n}}
$$

where $\rho$ is the average cubed absolute deviation of a single draw and $C$ is a constant around 0.5. Plugging in this article's mixture distribution gives a worst-case bound of about 7 percentage points even after a full trading year of averaging, far looser than the roughly 0.01-percentage-point gap the simulation actually shows. Berry–Esseen is a guarantee, not a forecast: it is almost always far more pessimistic than reality, but it correctly identifies the two things that slow convergence down, higher skew and fatter tails in the original distribution, and it correctly says the error shrinks only as $1/\sqrt{n}$, not faster.

## What this means in practice

A few consequences follow directly:

- **Short-horizon inference is the most fragile.** A t-test on a week or a month of daily returns is leaning on a CLT approximation that is still visibly wrong in the tail, exactly where risk decisions get made.
- **Longer horizons help, slowly.** Doubling the sample size only shrinks the gap by a factor of $\sqrt{2} \approx 1.41$, not by half. Getting from "noticeably wrong" to "close enough" for skewed data can take a full year of daily observations, not a month.
- **Bootstrapping sidesteps the question.** Resampling the actual historical returns, rather than assuming normality, keeps whatever skew and fat tails are really there instead of averaging them away prematurely. This is one reason resampling-based methods show up so often when the Backtesting and Strategy Evaluation module talks about confidence intervals on strategy metrics.
- **Check skew and kurtosis before trusting a normal-based confidence interval.** If a return series has single-digit excess kurtosis or a skew much different from zero, treat any p-value or confidence interval built on the CLT as an approximation with a known direction of error, not an exact number.

## Takeaways

- The CLT guarantees the sample mean approaches normality as $n$ grows, for any distribution with finite variance, but it does not guarantee a speed.
- Symmetric, thin-tailed distributions like dice rolls look normal after just 10 to 30 draws.
- A realistic skewed, fat-tailed daily-return distribution (skew about $-1.17$, excess kurtosis about $6.6$) still has meaningfully skewed monthly and even yearly averages.
- The left tail converges slower than the bulk: at a one-week horizon a normal approximation understated the true 1st-percentile loss by roughly a quarter in this article's simulation.
- The Berry–Esseen bound formalizes this: the gap between the true and normal distribution shrinks only as $1/\sqrt{n}$, scaled by how skewed and fat-tailed the original data is.
- When in doubt with skewed short-horizon data, bootstrap from the actual historical sample rather than trusting a normal approximation.
