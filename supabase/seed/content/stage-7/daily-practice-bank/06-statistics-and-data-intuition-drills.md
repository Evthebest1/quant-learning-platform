---
title: "Statistics and Data Intuition Drills"
order: 6
est_minutes: 25
---

## Theory

Quant researchers spend their days deciding whether a pattern in data is real. Interviews test the same instinct with quick questions: "How precise is this estimate? Is this result surprising? What's wrong with this comparison?" This drill set reviews six rules of thumb from Statistics & Inference and Portfolio Theory & Risk, then practises them.

### Step 1: Standard error shrinks with the square root of $n$

The average of $n$ independent observations with standard deviation $\sigma$ has **standard error**

$$\text{SE} = \frac{\sigma}{\sqrt{n}}.$$

To halve the error you need four times the data. Daily stock returns are very noisy (a standard deviation of 1–2% a day) compared with their mean (a few hundredths of a percent a day), which is why expected returns are so hard to estimate.

### Step 2: The 68–95–99.7 rule and tail sizes

For a normal distribution, about 68% of outcomes fall within 1 standard deviation of the mean, 95% within 2, and 99.7% within 3. Beyond that the normal tail thins extremely fast: a move of 5 or more standard deviations in one direction has probability around $3 \times 10^{-7}$. Real returns have **fat tails** — extreme moves happen far more often than the normal predicts — so a "5-sigma day" is a sign the model is wrong, not that you witnessed a miracle.

### Step 3: Variance of a sum includes the covariance

For two random variables,

$$\text{Var}(aX + bY) = a^2\sigma_X^2 + b^2\sigma_Y^2 + 2ab\,\rho\,\sigma_X\sigma_Y,$$

where $\rho$ is their **correlation** (between −1 and 1). Lower correlation means more diversification. For $n$ equally weighted assets that each have volatility $\sigma$ and pairwise correlation $\rho$, portfolio variance is $\sigma^2\left(\rho + \frac{1 - \rho}{n}\right)$, which never falls below $\rho\sigma^2$ no matter how many assets you add.

### Step 4: Regression to the mean

When a measured value is partly skill and partly luck, extreme observations are usually followed by less extreme ones, because the luck doesn't repeat. If standardized scores (**z-scores**: distance from the mean in standard deviations) in two periods have correlation $\rho$, the best forecast for next period is $\rho$ times this period's z-score. Last year's top fund manager is typically still above average this year, but much less so.

### Step 5: Beware aggregated comparisons (Simpson's paradox)

**Simpson's paradox**: a comparison can point one way inside every subgroup and the opposite way when the subgroups are combined. It happens when the groups being compared have different mixes of subgroups. Always ask whether an overall comparison hides a composition difference.

### Step 6: Beta, correlation and $R^2$

The **beta** of a stock relative to the market is $\beta = \rho \,\sigma_{\text{stock}} / \sigma_{\text{market}}$ (see CAPM and Beta). The fraction of the stock's variance explained by the market is $R^2 = \rho^2$. The rest is **idiosyncratic** (stock-specific) variance: $\sigma_{\text{stock}}^2 - \beta^2\sigma_{\text{market}}^2$.

### Step 7: Ask how the data was selected

Before trusting any pattern, ask what data you *didn't* see. **Survivorship bias**: a database of today's listed companies omits the ones that went bankrupt, so historical returns look better than any investor could have earned. **Selection on the outcome**: studying only successful traders to find "what they did right" ignores the many who did the same things and failed. **Correlation versus causation**: two series can move together because both follow a third variable (ice-cream sales and sunburns both rise in summer). A good first question for any surprising statistic is: "How did this sample end up in front of me?"

## Examples

### Example 1: Means are hard, volatilities are easy

One year (250 days) of returns with daily standard deviation 2%. The standard error of the mean is $2\% / \sqrt{250} \approx 0.126\%$ per day — larger than a typical true mean of a few hundredths of a percent, so the mean is barely estimable. For normal data, the standard error of the sample standard deviation is about $\sigma / \sqrt{2n} = 2\% / \sqrt{500} \approx 0.089\%$, only about 4.5% of the 2% being estimated. A year of data pins down volatility well and says almost nothing about the mean.

### Example 2: Diversification has a floor

Twenty stocks each with 30% volatility and pairwise correlation 0.3, equally weighted. Variance: $0.09 \times (0.3 + 0.7/20) = 0.09 \times 0.335 = 0.03015$. Volatility: $\sqrt{0.03015} \approx 17.4\%$. With infinitely many such stocks: $\sqrt{0.09 \times 0.3} \approx 16.4\%$.

![Portfolio volatility versus number of stocks: falls steeply from 30% and flattens toward a 16.4% floor, at 17.4% with 20 stocks](/diagrams/stage-7/daily-practice-bank/06-diversification-floor.svg)

Most of the diversification benefit arrives with the first 20 stocks.

### Example 3: Regressing a hot hand

A trader's annual P&L z-score was +2.5 last year. If yearly z-scores have correlation 0.4, the forecast for this year is $0.4 \times 2.5 = 1.0$ — still good, but a manager who allocates capital as if +2.5 will repeat will be disappointed.

## Problems

**Problem 1.** You have 400 daily returns with sample standard deviation 1% and sample mean 0.08%. Compute the standard error of the mean, the t-statistic for "the true mean is zero", and an approximate 95% confidence interval.

**Problem 2.** A portfolio holds 50% in stock A (volatility 20%) and 50% in stock B (volatility 30%), with correlation 0.6. Compute the portfolio's volatility.

**Problem 3.** Fund managers' annual return z-scores have year-to-year correlation 0.3. A manager was 2 standard deviations above average last year. What is your best forecast of their z-score this year, and why?

**Problem 4.** Strategy A wins on 60 of 100 days in calm markets and 90 of 300 days in volatile markets. Strategy B wins on 170 of 300 calm days and 25 of 100 volatile days. Compute each strategy's win rate in each regime and overall. Which is better, and what's going on?

**Problem 5.** Under a normal model, the probability of a daily move at least 5 standard deviations below the mean is about $2.87 \times 10^{-7}$. With 252 trading days per year, how often would you expect such a day? What does it mean when such days happen every few years?

**Problem 6.** A stock has volatility 30%, the market has volatility 15%, and their correlation is 0.5. Compute the stock's beta, the $R^2$ of a regression of the stock on the market, and the stock's idiosyncratic volatility.

## Solutions

**Solution 1.** $\text{SE} = 1\% / \sqrt{400} = 1\%/20 = 0.05\%$. $t = 0.08 / 0.05 = 1.6$ — below the usual significance threshold of about 2. 95% interval: $0.08\% \pm 2 \times 0.05\%$ (more precisely $\pm 1.96 \times 0.05\% = \pm 0.098\%$), i.e. about $-0.02\%$ to $0.18\%$ per day, which includes zero.

**Solution 2.** Variance: $0.25 \times 0.04 + 0.25 \times 0.09 + 2 \times 0.25 \times 0.6 \times 0.2 \times 0.3 = 0.01 + 0.0225 + 0.018 = 0.0505$. Volatility: $\sqrt{0.0505} \approx 22.5\%$ — below the 25% average of the two volatilities, because the correlation is less than 1.

**Solution 3.** Forecast: $0.3 \times 2 = 0.6$ standard deviations above average. With correlation 0.3, most of last year's outperformance is not expected to persist — much of it was luck, which doesn't repeat. Chasing last year's winners overestimates their future performance.

**Solution 4.** A: calm $60/100 = 60\%$, volatile $90/300 = 30\%$, overall $150/400 = 37.5\%$. B: calm $170/300 \approx 56.7\%$, volatile $25/100 = 25\%$, overall $195/400 = 48.75\%$.

![Bar chart of win rates: A beats B in calm (60% vs 56.7%) and volatile (30% vs 25%) regimes, but B beats A overall (48.75% vs 37.5%)](/diagrams/stage-7/daily-practice-bank/06-simpsons-paradox.svg)

A is better in *both* regimes, yet B looks better overall. This is Simpson's paradox: B's days are mostly calm (where everyone wins more), while A's are mostly volatile. Compare within regimes — A is the better strategy.

**Solution 5.** Expected frequency: once every $1 / (2.87 \times 10^{-7}) \approx 3.5$ million trading days, i.e. about $3.5 \times 10^6 / 252 \approx 13{,}800$ years. If such days occur every few years, the normal model badly underestimates tail risk: returns have fat tails. Risk models that assume normality (like a simple parametric VaR) will be too optimistic about extreme losses (see Expected Shortfall and Stress Testing).

**Solution 6.** Beta: $0.5 \times 0.30 / 0.15 = 1.0$. $R^2 = 0.5^2 = 0.25$ — the market explains only a quarter of the stock's variance. Idiosyncratic variance: $0.09 - 1.0^2 \times 0.0225 = 0.0675$, so idiosyncratic volatility $\sqrt{0.0675} \approx 26.0\%$. Beta of 1 doesn't mean the stock moves one-for-one with the market every day; most of its risk is stock-specific.
