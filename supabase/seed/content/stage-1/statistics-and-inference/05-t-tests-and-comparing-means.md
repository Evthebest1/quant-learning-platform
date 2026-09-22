---
title: "t-Tests and Comparing Means"
order: 5
est_minutes: 30
---

## Theory

In the last lesson we used a $t$-statistic somewhat informally and leaned on the normal distribution's 1.96 cutoff for a 95% two-sided test. That shortcut is fine once you have a lot of data, but it quietly sweeps a real problem under the rug: when you compute $t = (\bar{x} - \mu_0)/(s/\sqrt{n})$, you're using the *sample* standard deviation $s$ as a stand-in for the unknown true standard deviation $\sigma$. That substitution adds extra uncertainty, especially with small samples — and financial track records are very often small samples (a new strategy might have six months of live data, a fund manager might have three years of monthly returns, an event study might have thirty comparable historical events). The **t-distribution**, developed by William Gosset (publishing as "Student") specifically to handle this problem, is a normal-distribution's slightly heavier-tailed cousin — it accounts for the added uncertainty from estimating $\sigma$ with a finite sample, and it converges to the normal distribution as sample size grows large (by $n$ around 30-60 the difference is usually small, though with meaningfully skewed or fat-tailed data you often want more).

The t-distribution's shape depends on its **degrees of freedom (df)**, roughly "how much independent information you have left after estimating the parameters you needed to estimate." For a one-sample test of the mean, $df = n - 1$ — you lose one degree of freedom because computing $s$ required first computing $\bar{x}$ from the same data. Lower df means fatter tails (more uncertainty, so you need a larger $|t|$ to reach the same significance level); as $df \to \infty$, the t-distribution becomes indistinguishable from the standard normal.

This lesson's real payoff is comparing two things — the question that comes up constantly on a desk: is Strategy A's average return actually different from Strategy B's? Did a new execution algorithm reduce slippage compared to the old one? Did a stock's volatility change after an earnings event? There are three common setups, and picking the right one matters:

**One-sample t-test**: compares a single sample's mean to a fixed value (often zero) — this is exactly what you did in the previous lesson.

$$
t = \frac{\bar{x} - \mu_0}{s/\sqrt{n}}, \quad df = n-1
$$

**Two-sample (independent) t-test**: compares the means of two *separate*, independent groups — for example, the daily returns of Strategy A versus the daily returns of an unrelated Strategy B, or returns of small-cap stocks versus large-cap stocks over the same period, treated as two distinct samples. The test statistic (using the version that allows unequal variances, known as Welch's t-test — generally the safer default choice) is:

$$
t = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{\dfrac{s_1^2}{n_1} + \dfrac{s_2^2}{n_2}}}
$$

The intuition is identical to before: numerator is the observed difference, denominator is the standard error of that difference (combining the uncertainty from both samples). The degrees of freedom for Welch's version follow a slightly messy formula (the Welch-Satterthwaite equation) that software computes for you — the point to internalize is just that df ends up somewhere between the smaller of $n_1-1, n_2-1$ and $n_1+n_2-2$.

**Paired t-test**: used when your two sets of observations are naturally linked — the *same* trading days, the *same* stocks, the *same* portfolio, just measured under two different conditions. For example, comparing a stock's returns before vs. after adding a hedge overlay, on the *same* set of trading days. Here you don't treat this as two independent samples; instead you compute the difference $d_i = x_{1i} - x_{2i}$ for each paired observation and run a one-sample t-test on those differences against zero:

$$
t = \frac{\bar{d} - 0}{s_d/\sqrt{n}}, \quad df = n-1
$$

The paired design is often far more statistically powerful than treating the same data as two independent samples, because it removes the noise that's *common* to both conditions (overall market moves on those specific days, for instance) and isolates just the effect of interest. This distinction is not academic pedantry — it's one of the most common practical mistakes in evaluating trading strategy variants. If you're comparing "the same strategy with parameter set A" versus "the same strategy with parameter set B" run over the identical historical days, that's paired data, and treating it as two independent samples wastes statistical power and can even lead to the wrong conclusion about significance.

A quick but important caveat: all t-tests carry assumptions. They assume (approximate) normality of the underlying data, or at least of the sampling distribution of the mean (leaning on the CLT for larger $n$), and — critically for the independent two-sample test — independence both within and across the two groups. Financial return series routinely violate independence via autocorrelation, exactly as flagged in Lesson 2. A t-test run naively on autocorrelated daily returns (e.g., testing whether a slow-moving macro signal has a nonzero mean, when the signal itself barely changes day to day) will overstate significance, because the *effective* sample size is smaller than the raw count of days. When you suspect meaningful autocorrelation, either work with a coarser sampling frequency that's closer to independent (e.g., monthly rather than daily), use methods explicitly designed for correlated data (like the Newey-West standard error, which you'll encounter again in the regression lessons), or at minimum treat any resulting p-value as optimistic and demand a larger margin before trusting it.

Finally, always report an **effect size** alongside your test statistic and p-value — the actual magnitude of the difference (e.g., "Strategy A outperforms Strategy B by 0.03% per day, 95% CI: 0.01% to 0.05%"), not just whether it's statistically significant. As emphasized in the last lesson, statistical significance tells you the effect probably isn't exactly zero; it says nothing about whether the effect is large enough, after transaction costs and capacity constraints, to matter. A rigorous comparison of two strategies on a desk always pairs the hypothesis test's yes/no verdict with the actual size and confidence interval of the difference.

## Examples

**Example 1: One-sample t-test with small data (a new live strategy).**
A strategy has just 25 days of live trading, $\bar{x} = 0.20\%$, $s = 0.5\%$. Test $H_0: \mu = 0$.

$$
SE = \frac{0.5\%}{\sqrt{25}} = \frac{0.5\%}{5} = 0.10\%, \qquad t = \frac{0.20\%}{0.10\%} = 2.0, \quad df = 24
$$

Looking up (or recalling) the t-distribution with 24 df, the two-sided critical value at $\alpha=0.05$ is about 2.064 — slightly larger than the normal distribution's 1.96, reflecting the extra uncertainty from a small sample. Since $2.0 < 2.064$, this narrowly fails to reject $H_0$ at the 5% level.

*Why this matters on a desk*: with a small sample, you need a slightly larger t-statistic than the "1.96 rule of thumb" to declare significance — using the normal cutoff here would have (incorrectly) suggested significance when the more accurate t-distribution says it's a close call that doesn't quite clear the bar.

**Example 2: Two independent samples — comparing two managers.**
Manager A: $n_1=60$ months, $\bar{x}_1 = 0.9\%$/month, $s_1 = 2.0\%$. Manager B: $n_2=60$ months (different, unrelated fund), $\bar{x}_2 = 0.5\%$/month, $s_2 = 3.0\%$.

$$
SE_{\text{diff}} = \sqrt{\frac{2.0^2}{60} + \frac{3.0^2}{60}} = \sqrt{\frac{4}{60} + \frac{9}{60}} = \sqrt{\frac{13}{60}} \approx \sqrt{0.2167} \approx 0.4655
$$
$$
t = \frac{0.9 - 0.5}{0.4655} \approx \frac{0.4}{0.4655} \approx 0.859
$$

With roughly 100+ df (Welch's formula would put it somewhat lower given B's larger variance, but still comfortably above 30), a t of 0.86 is far from the ~1.98 needed for significance at 5% — fail to reject; can't statistically distinguish these two managers' average returns given this much noise.

*Why this matters on a desk*: Manager A's higher average return could easily be noise given how volatile both managers' returns are — this is exactly the kind of comparison that looks meaningful in a one-page pitch deck but doesn't survive a proper test.

**Example 3: Paired t-test — same days, hedge overlay on vs. off.**
A trader backtests adding an options collar to an existing equity position, run over the same 40 trading days as the unhedged position, and looks at the *difference* in daily P&L (hedged minus unhedged) for each day. Suppose $\bar{d} = -0.02\%$ (hedge costs a bit on average, as expected) with $s_d = 0.05\%$.

$$
SE = \frac{0.05\%}{\sqrt{40}} \approx \frac{0.05\%}{6.32} \approx 0.0079\%, \qquad t = \frac{-0.02\%}{0.0079\%} \approx -2.53, \quad df=39
$$

With $df=39$, the critical value at $\alpha=0.05$ two-sided is about 2.02. Since $|-2.53| > 2.02$, reject $H_0$: the hedge overlay produces a statistically significant average cost.

*Why this matters on a desk*: this confirms the hedge has a real, measurable average drag — useful for deciding whether the reduction in tail risk it provides is worth that quantified cost, a classic risk-management tradeoff made concrete with numbers instead of intuition.

## Problems

**Problem 1.** A one-sample t-test uses $n=16$, $\bar{x}=0.30\%$, $s=0.6\%$. Compute the t-statistic and state the degrees of freedom.

**Problem 2.** Why does a t-distribution with low degrees of freedom require a larger $|t|$ to reach the same significance level (e.g., 5%) compared to the standard normal distribution? Explain the intuition.

**Problem 3.** Two independent samples: Fund X has $n_1=50$, $\bar{x}_1=1.2\%$, $s_1=2.5\%$ (monthly). Fund Y has $n_2=45$, $\bar{x}_2=0.4\%$, $s_2=1.8\%$ (monthly). Compute the standard error of the difference in means and the t-statistic for testing whether the two funds' true mean returns differ.

**Problem 4.** A researcher has 30 paired observations comparing a stock's intraday volatility on days with and without a scheduled economic release (same 30 dates, so each date contributes one "with release" and one "without release" observation from a matched historical control). Explain why a paired t-test is more appropriate here than treating the two sets of 30 observations as independent samples.

**Problem 5 (finance-flavored).** A quant runs a paired t-test comparing 90 days of a strategy's returns with a proposed tweak (higher position size on high-conviction signals) versus the same 90 days without the tweak, and finds $\bar{d} = 0.04\%$/day, $s_d = 0.15\%$. Compute the t-statistic and, using the rough rule that $df=89$ has a two-sided 5% critical value close to 1.99, determine whether the tweak's effect is statistically significant. Then discuss briefly what else you'd want to know before adopting the tweak.

**Problem 6 (harder, finance-flavored).** A junior analyst tests whether a slow-moving macro signal (updated monthly but used to generate a daily trading overlay, so its value barely changes across consecutive days within a month) has a nonzero mean effect on daily returns, using a one-sample t-test on 500 daily observations and finds a highly significant result. Explain why this significance might be misleading, connecting your answer to the concept of degrees of freedom and independence.

## Solutions

**Solution 1.**
$SE = 0.6\%/\sqrt{16} = 0.6\%/4 = 0.15\%$.
$t = 0.30\%/0.15\% = 2.0$. Degrees of freedom $= n - 1 = 15$.

**Solution 2.**
With low degrees of freedom, you have relatively little data to estimate the true standard deviation $\sigma$, so your estimate $s$ is itself quite uncertain — it could be meaningfully too high or too low just by chance. The t-distribution builds in this extra layer of uncertainty by having fatter tails than the normal distribution (more probability mass further from zero), which means extreme-looking t-statistics are less surprising / more likely to occur by chance alone with small samples. To compensate, you need a larger observed $|t|$ before you're willing to say "this is unlikely to have happened just from sampling noise." As $df$ grows, $s$ becomes a more reliable estimate of $\sigma$, the extra uncertainty shrinks, and the t-distribution converges to the standard normal.

**Solution 3.**
$$
SE_{\text{diff}} = \sqrt{\frac{2.5^2}{50} + \frac{1.8^2}{45}} = \sqrt{\frac{6.25}{50} + \frac{3.24}{45}} = \sqrt{0.125 + 0.072} = \sqrt{0.197} \approx 0.4438
$$
$$
t = \frac{1.2 - 0.4}{0.4438} = \frac{0.8}{0.4438} \approx 1.80
$$
With roughly 80-90 effective degrees of freedom (Welch's formula would give something in that range here), the 5% two-sided critical value is close to 1.99, so $t \approx 1.80$ falls just short of significance at the conventional 5% level — a close call, suggestive but not conclusive evidence that Fund X's true mean return exceeds Fund Y's.

**Solution 4.**
The paired design links each "with release" observation to a specific "without release" observation on a matched or corresponding date, meaning the two observations in each pair share common underlying conditions (overall market volatility regime around that time, for instance) that would otherwise add noise to an independent-samples comparison. By looking at the within-pair difference for each date, the paired t-test cancels out that shared variability and isolates the effect of the economic release itself, which typically yields a smaller standard error and a more powerful (more sensitive) test than treating the two sets of 30 observations as if they came from unrelated, independent samples.

**Solution 5.**
$SE = 0.15\%/\sqrt{90} \approx 0.15\%/9.487 \approx 0.0158\%$.
$t = 0.04\%/0.0158\% \approx 2.53$.
Since $2.53 > 1.99$, this is statistically significant at the 5% level — the tweak appears to add a real, measurable average benefit over these 90 days.
Before adopting the tweak, you'd still want to check: whether 90 days is representative of a range of market regimes (or just one favorable stretch), whether the increased position sizing on high-conviction signals adds meaningfully more risk/drawdown potential that isn't captured in the average return alone, whether transaction costs from larger positions eat into the 0.04%/day edge, and ideally an out-of-sample test on fresh data not used to design or select the tweak in the first place.

**Solution 6.**
Because the macro signal updates only monthly but is used to generate a "daily" trading overlay, consecutive days within the same month are essentially using near-identical signal values and are driven by the same underlying monthly data point — they are far from independent observations, even though there are technically 500 rows of daily data. Treating this as 500 independent observations dramatically understates the true standard error (as covered in Lesson 2's autocorrelation discussion) because the *effective* number of independent observations is closer to the number of distinct months in the sample (roughly 500/21 ≈ 24 months, if there are about 21 trading days per month) rather than 500. With a properly adjusted degrees of freedom / effective sample size around 23-24 instead of 499, the true standard error would be roughly $\sqrt{500/24} \approx 4.6$ times larger, which could easily turn a "highly significant" naive result into a statistically inconclusive one. The lesson: always ask whether your "n" observations are truly independent draws before trusting a t-test's degrees of freedom and resulting p-value at face value.
