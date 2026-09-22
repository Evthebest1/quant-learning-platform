---
title: "Confidence Intervals"
order: 3
est_minutes: 25
---

## Theory

A point estimate — "this strategy's mean daily return is 0.08%" — is a single number pretending to carry no uncertainty. But you already know from the last lesson that any sample mean comes with a standard error attached, and that standard error implies a *range* of plausible values for the true underlying parameter. A confidence interval turns that vague "there's uncertainty here" into a precise, quotable range. It's one of the most useful tools you'll carry from this course onto a real desk, because "the strategy's edge is 8 basis points a day" and "the strategy's edge is somewhere between -2 and 18 basis points a day, with 95% confidence" are dramatically different claims, even though they might come from the exact same backtest.

The general recipe for a confidence interval around a mean is:

$$
\bar{x} \pm (\text{critical value}) \times SE
$$

where $SE = s/\sqrt{n}$ as established in the previous lesson, and the critical value comes from either the normal distribution (when $n$ is large or $\sigma$ is known) or the **t-distribution** (when $n$ is small and you're using the sample standard deviation $s$ as a stand-in for the unknown $\sigma$ — the subject of the next lesson in more depth). For now, treat the 95% confidence critical value from a normal distribution as approximately $z^* = 1.96$; for a 90% interval it's about $1.645$, and for 99% it's about $2.576$. These numbers come from the fact that, for a standard normal distribution, 95% of the probability mass lies within $\pm 1.96$ standard deviations of the mean.

So a 95% confidence interval for the mean is:

$$
\bar{x} \pm 1.96 \times \frac{s}{\sqrt{n}}
$$

Now, the interpretation — and this is where almost everyone gets it wrong the first time, so read carefully. A 95% confidence interval does **not** mean "there's a 95% probability the true mean lies in this specific interval." Once you've computed the interval from your one sample, the true mean either is or isn't in it — there's no probability left to speak of for that particular interval; it's a fixed range, and the true parameter is a fixed (if unknown) number. The correct interpretation is about the *procedure*: if you repeated this sampling-and-interval-construction process many times, about 95% of the intervals you'd construct would contain the true population mean. It's a statement about the long-run reliability of the method, not a probability statement about one realized interval. This distinction feels pedantic until you're explaining a backtest result to a PM who wants to say "there's a 95% chance the true edge is between X and Y" — that's not quite what the math says, and being loose with this language is a classic tell of someone who learned the formula without the concept.

Width matters as much as the interval itself. A wide interval is an honest admission that you don't know much; a narrow one says your estimate is precise. Interval width shrinks with more data (through the $\sqrt{n}$ in the standard error) and grows with more variability in the underlying data ($s$) and with a higher confidence level (a 99% interval is wider than a 90% interval, because to be more sure you've captured the truth, you have to cast a wider net). There's a direct tradeoff between confidence and precision: you can always be *more* confident by giving a *wider*, less useful range. "The true mean return is somewhere between -50% and +50%" can be stated with near-100% confidence and is completely useless.

In trading, confidence intervals are the antidote to "eyeballing" a backtest. Suppose a strategy shows a mean daily return of 0.05% over 250 days with a standard deviation of 0.9%. The standard error is $0.9/\sqrt{250} \approx 0.057\%$, and the 95% confidence interval is roughly $0.05\% \pm 1.96 \times 0.057\% \approx 0.05\% \pm 0.112\%$, i.e., from about -0.06% to +0.16%. That interval straddles zero — meaning the data is consistent with the strategy having genuinely zero average edge, even though the point estimate happens to be positive. This single observation — "does the confidence interval contain zero?" — is one of the fastest sanity checks you can run on any claimed trading edge, and it previews the logic of hypothesis testing in the next lesson (a confidence interval that excludes zero at the 95% level corresponds closely to rejecting the null hypothesis of "no edge" at the 5% significance level — the two tools are two sides of the same coin).

Confidence intervals aren't limited to means. You can build them around proportions (e.g., the true win rate of a strategy), around differences in means (e.g., is Strategy A's return meaningfully different from Strategy B's?), and — as you'll see in later lessons — around regression coefficients like a hedge ratio or a factor loading. The mechanics change slightly (the standard error formula differs by parameter, and small-sample cases require the t-distribution instead of the normal), but the underlying logic — point estimate, plus or minus a margin driven by uncertainty — is completely general, and it's the single most important habit to import into how you evaluate any statistic someone hands you on a desk: never trust a number without asking how uncertain it is.

One last practical warning, foreshadowing the causal issues covered later in this course: a confidence interval quantifies *sampling* uncertainty — the noise from having a finite sample — but it says nothing about other sources of error, like a biased backtest (survivorship bias, look-ahead bias, overfitting to historical data via excessive parameter tuning), a broken data feed, or a market regime that's fundamentally changed since your sample was collected. A tight, statistically pristine confidence interval built on bad or unrepresentative data is precise and wrong — which is arguably more dangerous than an honest, wide interval, because it invites false confidence.

## Examples

**Example 1: Confidence interval for a strategy's average daily return.**
A signal has $n = 400$ trading days, sample mean return $\bar{x} = 0.06\%$, sample standard deviation $s = 0.8\%$.

$$
SE = \frac{0.8\%}{\sqrt{400}} = \frac{0.8\%}{20} = 0.04\%
$$

95% CI: $0.06\% \pm 1.96 \times 0.04\% = 0.06\% \pm 0.0784\%$, i.e., roughly $(-0.018\%, 0.138\%)$.

*Why this matters on a desk*: the interval includes zero, so despite a positive point estimate, you cannot rule out that this signal has no true average edge — this is not yet a fundable strategy on the strength of this data alone.

**Example 2: Narrowing the interval with a longer track record.**
Same signal as Example 1, but now with 4 years of data instead of roughly 1.6 years: $n = 1{,}000$, same $\bar{x} = 0.06\%$ and $s = 0.8\%$.

$$
SE = \frac{0.8\%}{\sqrt{1000}} \approx \frac{0.8\%}{31.62} \approx 0.0253\%
$$

95% CI: $0.06\% \pm 1.96 \times 0.0253\% \approx 0.06\% \pm 0.0495\%$, i.e., roughly $(0.0105\%, 0.1095\%)$.

*Why this matters on a desk*: with more than double the data, the interval no longer contains zero — the same point estimate now represents statistically distinguishable evidence of a real (if modest) edge. This is exactly why quants push for longer out-of-sample track records before committing serious capital.

**Example 3: Confidence interval for a win rate.**
A discretionary trader claims a 62% win rate over their last 80 trades. $\hat{p} = 0.62$, $n = 80$.

$$
SE = \sqrt{\frac{0.62 \times 0.38}{80}} = \sqrt{\frac{0.2356}{80}} = \sqrt{0.002945} \approx 0.0543
$$

95% CI: $0.62 \pm 1.96 \times 0.0543 \approx 0.62 \pm 0.1064$, i.e., roughly $(51.4\%, 72.6\%)$.

*Why this matters on a desk*: an 80-trade sample is small enough that the trader's "true" long-run win rate could plausibly be just above 50% (barely better than a coin flip) or as high as nearly 73%. Before increasing this trader's allocation, you'd want a much larger sample to narrow this range.

## Problems

**Problem 1.** A sample of 100 daily returns has $\bar{x} = 0.12\%$ and $s = 0.6\%$. Construct a 95% confidence interval for the true mean daily return (use $z^* = 1.96$).

**Problem 2.** Using the same data as Problem 1, construct a 90% confidence interval (use $z^* = 1.645$) and compare its width to the 95% interval from Problem 1.

**Problem 3.** A pollster samples 500 retail investors and finds 45% say they plan to increase their equity allocation next quarter. Construct a 95% confidence interval for the true proportion.

**Problem 4.** Explain why a 99% confidence interval is always wider than a 95% confidence interval computed from the exact same data, in terms of the tradeoff between confidence and precision.

**Problem 5 (finance-flavored).** A quant computes a 95% confidence interval for a strategy's mean monthly return as $(0.3\%, 2.1\%)$ based on 48 months of data. A colleague says "great, there's a 95% chance the true monthly return is between 0.3% and 2.1%." Explain what is technically incorrect about this statement and give the correct interpretation.

**Problem 6 (harder, finance-flavored).** Strategy A has $n=100$ days, $\bar{x}=0.10\%$, $s=1.0\%$. Strategy B has $n=400$ days, $\bar{x}=0.10\%$, $s=1.0\%$ (identical point estimate and sample standard deviation, but four times the data). Compute the 95% confidence interval for each and explain, using the concept of statistical significance vs. zero, why having more data can change your conclusion about a strategy even when the headline average return is unchanged.

## Solutions

**Solution 1.**
$SE = 0.6\%/\sqrt{100} = 0.6\%/10 = 0.06\%$.
95% CI: $0.12\% \pm 1.96 \times 0.06\% = 0.12\% \pm 0.1176\%$, i.e., approximately $(0.0024\%, 0.2376\%)$.

**Solution 2.**
90% CI: $0.12\% \pm 1.645 \times 0.06\% = 0.12\% \pm 0.0987\%$, i.e., approximately $(0.0213\%, 0.2187\%)$.
Width of 90% CI: $0.2187 - 0.0213 = 0.1974$ percentage points. Width of 95% CI (from Solution 1): $0.2376 - 0.0024 = 0.2352$ percentage points.
The 90% interval is narrower than the 95% interval, because demanding less confidence (90% instead of 95%) allows for a tighter range — you're accepting a slightly higher chance of missing the true value in exchange for a more precise-looking estimate.

**Solution 3.**
$\hat{p} = 0.45$, $n = 500$.
$SE = \sqrt{0.45 \times 0.55 / 500} = \sqrt{0.2475/500} = \sqrt{0.000495} \approx 0.02225$.
95% CI: $0.45 \pm 1.96 \times 0.02225 = 0.45 \pm 0.0436$, i.e., approximately $(40.6\%, 49.4\%)$.

**Solution 4.**
A 99% confidence interval must, by construction, cover the true value in 99 out of 100 repeated samples rather than 95 out of 100 — that's a stronger reliability guarantee. Making a "net" that catches the true value more often necessarily means casting a wider net, since with a fixed amount of data the estimate's precision is fixed; the only way to increase the probability that a range contains the true value, without collecting more data, is to make the range bigger. This is why the critical value $z^*$ for 99% ($\approx 2.576$) is larger than for 95% ($\approx 1.96$) — it directly multiplies the standard error to produce a wider margin.

**Solution 5.**
The technically incorrect part is treating "95% confidence" as a probability statement about this one already-computed interval. Once the interval $(0.3\%, 2.1\%)$ is calculated from the observed 48 months of data, the true mean monthly return is a fixed (though unknown) number — it either falls in that range or it doesn't; there's no remaining randomness to assign a 95% probability to. The correct interpretation: if this same sampling-and-interval-construction procedure were repeated many times (each time drawing a fresh 48-month sample and computing a new interval), approximately 95% of the resulting intervals would contain the true population mean. It's a statement about the reliability of the method over repeated use, not a probability about this specific interval.

**Solution 6.**
Strategy A: $SE = 1.0\%/\sqrt{100} = 0.10\%$. 95% CI: $0.10\% \pm 1.96 \times 0.10\% = 0.10\% \pm 0.196\%$, i.e., $(-0.096\%, 0.296\%)$ — this interval contains zero.
Strategy B: $SE = 1.0\%/\sqrt{400} = 0.05\%$. 95% CI: $0.10\% \pm 1.96 \times 0.05\% = 0.10\% \pm 0.098\%$, i.e., $(0.002\%, 0.198\%)$ — this interval does not contain zero (barely).
Even though both strategies report the exact same average daily return (0.10%) and the same variability ($s=1.0\%$), Strategy B's much larger sample size shrinks the standard error enough that the confidence interval no longer straddles zero. This means with Strategy A's data alone, you cannot statistically rule out that the true average return is zero (or even slightly negative) — the apparent edge could just be noise. With Strategy B's larger sample, the same point estimate becomes statistically distinguishable from zero. This illustrates why "how much data backs this number" is just as important a question as "what is the number," and why a promising-looking short backtest often needs to be extended before capital is committed.
