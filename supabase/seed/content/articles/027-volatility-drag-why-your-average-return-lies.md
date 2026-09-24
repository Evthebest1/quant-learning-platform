---
title: "Volatility Drag: Why Your Average Return Lies"
topic_tag: "math-stats"
---

A fund reports that its average annual return over the last decade was 8%. You invest, hold for ten years, and your money grew at something closer to 6% a year. Nobody lied about the numbers. The gap comes from a basic fact about compounding: the average of your returns is not the rate at which your money grows. The difference is called **volatility drag**, and it is one of the most useful ideas in all of quant finance because it connects risk directly to wealth.

## The coin-flip that loses money

Start with the simplest case. You own an asset that, each year, either goes up 50% or down 50%, with equal probability. The average return is

$$
\frac{+50\% + (-50\%)}{2} = 0\%.
$$

So on average, nothing happens. Now actually compound it. Start with \$100. A good year takes you to \$150. A bad year then takes you to \$75. The order doesn't matter: down first gives \$50, then up gives \$75. After one up and one down, you have lost 25% of your money, even though the "average return" was zero.

The growth rate that actually describes your wealth is the **geometric mean** return:

$$
g = \big( (1 + r_1)(1 + r_2) \cdots (1 + r_n) \big)^{1/n} - 1.
$$

For our coin flip, $g = \sqrt{1.5 \times 0.5} - 1 = \sqrt{0.75} - 1 \approx -0.134$, a loss of about 13.4% per year. The **arithmetic mean** (the simple average) is 0%. The geometric mean is what you live through.

## Why losses hurt more than gains help

The asymmetry is the whole story. A 50% loss needs a 100% gain to get back to even. A 20% loss needs a 25% gain. A 10% loss needs about an 11.1% gain. Every time returns swing around, the down moves eat a bit more than the up moves give back, because the percentage gain is computed on a smaller base.

The bigger the swings, the bigger the leak. If the asset went up 5% or down 5% each year instead, the geometric mean would be $\sqrt{1.05 \times 0.95} - 1 \approx -0.00125$, a drag of only 0.125% a year. Volatility drag grows with the *square* of volatility: double the swings, roughly quadruple the drag.

## The formula every quant knows

For returns that are not too extreme, there is a clean approximation linking the two means:

$$
g \approx \mu - \frac{\sigma^2}{2},
$$

where $\mu$ is the arithmetic mean return and $\sigma$ is the standard deviation (volatility) of returns, both per period.

Take an illustrative investment with $\mu = 0.08$ and $\sigma = 0.20$ per year. Then

$$
g \approx 0.08 - \frac{0.20^2}{2} = 0.08 - 0.02 = 0.06.
$$

The average year returns 8%, but wealth compounds at about 6%. A simulation of 200,000 hypothetical 30-year paths with normally distributed annual returns (mean 8%, volatility 20%) gives a median compounded growth rate of about 6.1%, right on the approximation.

Over 30 years that 2-point gap is enormous. \$100,000 compounding at 8\% becomes about \$1,006,000. At 6% it becomes about \$574,000. The "average return" overstates your typical ending wealth by more than \$400,000.

If you have seen the lessons on stochastic processes, this is the same $-\tfrac{1}{2}\sigma^2$ term that shows up in geometric Brownian motion. It is not a coincidence: it is exactly the correction you get when you move from simple returns to log returns (a topic with its own article).

## Where volatility drag bites in practice

**Leverage.** Leverage multiplies the mean linearly but the variance quadratically. With leverage $L$, the approximate growth rate becomes

$$
g_L \approx L\mu - \frac{(L\sigma)^2}{2}.
$$

Using the same hypothetical asset ($\mu = 0.08$, $\sigma = 0.20$) and ignoring borrowing costs:

- $L = 1$: $0.08 - 0.02 = 0.06$
- $L = 2$: $0.16 - 0.08 = 0.08$
- $L = 3$: $0.24 - 0.18 = 0.06$

Tripling leverage triples the expected annual return but produces the *same* long-run growth as no leverage at all, with far worse drawdowns along the way. Push further and growth turns negative. This is why leveraged ETFs that reset daily can lose money over long periods even when the underlying index ends up flat or higher.

**Comparing strategies.** Two strategies with the same average monthly return are not equally good if one is much more volatile. The volatile one compounds slower. When you evaluate a backtest, look at the compounded growth (or log returns), not just the average return.

**Reporting.** Marketing materials sometimes quote arithmetic averages because they are higher. When you see "average annual return," ask whether it is arithmetic or compounded (often labelled CAGR, compound annual growth rate). The CAGR is the geometric mean.

## Which average should you use?

Both have a job.

- The **arithmetic mean** is the right estimate of *next period's expected return*. If you want to know what to expect from one year of this investment, it is 8%.
- The **geometric mean** describes *compounded growth over many periods*. If you want to know what happens to money you leave invested, it is about 6%.

Confusing the two is the mistake. A trader who sizes positions based on the arithmetic mean alone will systematically take too much risk, because they never see the drag that high volatility imposes on their compounded wealth. This is also the core intuition behind the Kelly criterion covered in risk-management lessons: there is a position size beyond which adding more risk *reduces* long-run growth.

## A quick check you can do yourself

Take any return series, say five years of monthly returns for an index. Compute:

1. The average monthly return, $\mu$.
2. The standard deviation of monthly returns, $\sigma$.
3. The actual compounded monthly growth, $g$, using the product formula above.

You will find $\mu - g$ is close to $\sigma^2 / 2$. If the returns have fat tails or big crashes, the gap will be somewhat larger than the formula predicts, because large losses cause more drag than a normal distribution assumes.

## Takeaways

- The arithmetic mean return overstates how fast wealth actually grows; the geometric mean (CAGR) is what you experience.
- The gap is approximately $\sigma^2/2$: volatility drag grows with the square of volatility.
- A +50% / −50% sequence averages 0% but loses 25% of your money.
- Leverage raises the mean linearly and the drag quadratically, so beyond a point more leverage lowers long-run growth.
- Use the arithmetic mean to forecast one period; use the geometric mean to describe compounded growth.
