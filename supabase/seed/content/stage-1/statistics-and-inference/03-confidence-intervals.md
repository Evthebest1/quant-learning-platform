---
title: "Confidence Intervals"
order: 3
est_minutes: 25
---

## Theory

**Step 1: why a single number is never enough.** A point estimate — "this strategy's mean daily return is 0.08%" — is a single number pretending to carry no uncertainty. But the last lesson established that any sample mean comes with a standard error attached, and a standard error implies a *range* of plausible values for the true underlying parameter, not just one. A confidence interval turns that vague "there's uncertainty here" into a precise, quotable range. "The strategy's edge is 8 basis points a day" and "the strategy's edge is somewhere between -2 and 18 basis points a day, with 95% confidence" are dramatically different claims — even though they can come from the exact same backtest.

**Step 2: the basic shape of every confidence interval, built with round numbers first.** Before the formula, here's the idea in words: take your best guess (the sample mean), and add and subtract a "margin of error" that reflects how uncertain you are. If your best guess is 10 and your margin of error is 3, your interval is 7 to 13. That's the entire structure. The only question left is how to compute the margin of error, and the answer is: it's a multiple of the standard error from the last lesson, where the multiple depends on how confident you want to be.

**Step 3: the general recipe.** Formally:

$$
\bar{x} \pm (\text{critical value}) \times SE
$$

where $SE = s/\sqrt{n}$, exactly as built up in the previous lesson. The "critical value" is a number that comes from either the normal distribution (when $n$ is large or $\sigma$ is known) or the **t-distribution** (when $n$ is small and you're using the sample standard deviation $s$ as a stand-in for the unknown $\sigma$ — covered in detail two lessons from now). For now, treat these as three memorizable numbers for a normal-distribution critical value: about $1.645$ for 90% confidence, about $1.96$ for 95% confidence, and about $2.576$ for 99% confidence. These come from a specific fact about the normal distribution: 95% of its probability mass sits within $\pm 1.96$ standard deviations of the center, 90% within $\pm 1.645$, and so on — the critical value is simply the number of standard errors you need to travel from the center to capture that much probability.

**Step 4: constructing an actual interval, one step at a time.** Suppose a strategy shows a mean daily return of 0.05% over 250 days with a standard deviation of 0.9%.

**Step 4a — compute the standard error:** $SE = 0.9\%/\sqrt{250} \approx 0.057\%$.
**Step 4b — pick a confidence level and its critical value:** we'll use 95%, so $z^* = 1.96$.
**Step 4c — multiply to get the margin of error:** $1.96 \times 0.057\% \approx 0.112\%$.
**Step 4d — add and subtract from the point estimate:** $0.05\% \pm 0.112\%$, giving an interval of roughly $(-0.06\%, 0.16\%)$.

That interval straddles zero — meaning the data is consistent with the strategy having genuinely zero average edge, even though the point estimate happens to be positive. This single check — does the confidence interval contain zero? — is one of the fastest sanity checks you can run on any claimed trading edge, and it previews the entire logic of hypothesis testing, the subject of the next lesson.

**Step 5: what "95% confidence" actually means — and the trap almost everyone falls into first.** Read this part slowly, because it's where nearly everyone gets it wrong the first time. A 95% confidence interval does **not** mean "there's a 95% probability the true mean lies in this specific interval you just computed." Once you've calculated the interval from your one sample, the true mean either is or isn't inside it — there's no probability left to assign, because the true mean is a fixed (if unknown) number and your interval is now a fixed range too; nothing about either one is still random. The correct interpretation is about the *procedure*, not this one result: if you repeated the sampling-and-interval-construction process many times — drawing a fresh sample each time and building a new interval — about 95% of those intervals would contain the true population mean. It's a statement about the long-run reliability of the method, not a probability statement about one realized interval. Why bother with this distinction? Because being loose with this language is a classic tell of someone who learned the formula without the concept — and it matters the moment you're explaining a backtest result to a PM who wants to say "there's a 95% chance the true edge is between X and Y." That's not quite what the math says.

**Step 6: what makes an interval wide or narrow — three levers, one at a time.** A wide interval is an honest admission that you don't know much; a narrow one says your estimate is precise. Three things control the width, and it's worth seeing each in isolation:
- **More data narrows it.** Because $SE$ shrinks with $\sqrt{n}$ (Lesson 2), a bigger sample produces a narrower interval for the same underlying variability.
- **More underlying variability widens it.** A higher $s$ feeds directly into a higher $SE$, and a higher $SE$ widens the interval — noisier data means less precise conclusions, all else equal.
- **Demanding more confidence widens it.** A 99% interval is wider than a 90% interval computed from identical data, because to be more sure you've captured the truth, you have to cast a wider net. There's a hard tradeoff here: you can always be *more* confident by giving a *wider*, less useful range. "The true mean return is somewhere between -50% and +50%" can be stated with near-100% confidence and is completely useless — confidence without precision tells you nothing.

**Step 7: beyond the mean — the same logic, different parameters.** Everything above generalizes. You can build confidence intervals around proportions (the true win rate of a strategy), around differences in means (is Strategy A's return meaningfully different from Strategy B's?), and — later in this course — around regression coefficients like a hedge ratio or a factor loading. The mechanics shift slightly (the standard error formula differs by parameter, and small samples require the t-distribution instead of the normal), but the underlying logic — point estimate, plus or minus a margin driven by uncertainty — stays completely general. Import this habit into how you evaluate any statistic someone hands you on a desk: never trust a number without asking how uncertain it is.

**Step 8: what a confidence interval can't fix.** One last, practical warning, foreshadowing the causal issues covered later in this course: a confidence interval quantifies *sampling* uncertainty — the noise from having only a finite sample — and nothing else. It says nothing about other sources of error: a biased backtest (survivorship bias, look-ahead bias, overfitting to historical data via excessive parameter tuning), a broken data feed, or a market regime that's fundamentally changed since your sample was collected. A tight, statistically pristine confidence interval built on bad or unrepresentative data is precise and wrong — arguably more dangerous than an honest, wide interval, because it invites false confidence.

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

95% CI: $0.06\% \pm 1.96 \times 0.0253\% \approx 0.06\% \pm 0.0495\%$, i.e., roughly $(0.0105\%, 0.1095\%)$. The chart below puts both examples side by side: same point estimate, but the longer track record's interval no longer touches zero.

![Two confidence intervals for the same 0.06% point estimate: the n=400 interval spans zero, the narrower n=1,000 interval does not](/diagrams/stage-1/statistics-and-inference/03-confidence-interval-narrowing.svg)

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
