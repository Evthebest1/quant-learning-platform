---
title: "Hypothesis Testing Fundamentals"
order: 4
est_minutes: 30
---

## Theory

Every quant eventually has to answer some version of the same question for a boss, an investment committee, or their own risk manager: "Is this edge real, or did we just get lucky?" Hypothesis testing is the formal machinery for answering that question with a number instead of a shrug. It's the single most important statistical tool in this course for filtering signal from noise in a backtest, and it's also one of the most widely misused — so we'll build it carefully.

The framework starts with two competing statements. The **null hypothesis**, $H_0$, is the boring, skeptical default: typically "there is no effect" — in trading terms, "this strategy's true mean return is zero" or "these two portfolios have the same true expected return." The **alternative hypothesis**, $H_1$ (or $H_A$), is what you suspect might actually be true: "this strategy's true mean return is not zero" (or, if you have a directional prior, "is greater than zero"). Crucially, you never *prove* $H_1$; the entire logic of the test is designed to see whether the data gives you enough reason to *reject* $H_0$. This asymmetry — innocent until proven guilty, applied to trading strategies — is intentional and important: it puts the burden of proof on the strategy to demonstrate an edge, not on skepticism to disprove one.

To decide whether to reject $H_0$, you compute a **test statistic** that measures how far your observed data is from what $H_0$ predicts, scaled by the uncertainty in that measurement. For a test on a mean, the most common test statistic is:

$$
t = \frac{\bar{x} - \mu_0}{SE} = \frac{\bar{x} - \mu_0}{s/\sqrt{n}}
$$

where $\mu_0$ is the value $H_0$ claims (often zero, for "no edge"), $\bar{x}$ is your sample mean, and $SE$ is the standard error from Lesson 2. This statistic answers: "in standard-error units, how far is my observed average from what the null hypothesis predicted?" A $t$ of 0.3 says "barely further than you'd expect from noise alone." A $t$ of 4.5 says "this is a lot further than noise alone would typically produce."

That "typically" is formalized by the **p-value**: the probability of observing a test statistic at least as extreme as the one you got, *if the null hypothesis were actually true*. A small p-value means: "if there really were no edge, data this extreme would be rare" — which is evidence against $H_0$. A p-value of 0.02 means that if the strategy truly had zero average edge, you'd see a sample mean this far from zero (in either direction, for a two-sided test) only about 2% of the time by pure chance. That's a fairly compelling — though not conclusive — reason to doubt $H_0$.

Before running the test, you pick a **significance level**, $\alpha$, conventionally 0.05 (5%) — the threshold p-value below which you'll declare the result "statistically significant" and reject $H_0$. This threshold is a policy choice, not a law of nature, and it directly encodes a tolerance for a specific kind of mistake. There are two ways a hypothesis test can go wrong, and you need both firmly in your head before you ever act on a p-value:

- **Type I error**: rejecting $H_0$ when it's actually true — concluding a strategy has an edge when it really doesn't. The probability of this, by construction, is $\alpha$.
- **Type II error**: failing to reject $H_0$ when it's actually false — missing a real edge because your data wasn't strong enough to detect it. Its probability is denoted $\beta$, and $1-\beta$ is called the **power** of the test — the probability of correctly detecting a real effect when one exists.

There's an unavoidable tension between these two errors: tightening $\alpha$ (say, from 0.05 to 0.01) makes Type I errors rarer but, all else equal, makes Type II errors more common, because you're demanding stronger evidence before rejecting $H_0$. In a trading context, think about which error is more expensive for your situation. If you're a systematic fund vetting hundreds of candidate signals before allocating real capital, a Type I error (funding a fake edge) is very costly — you'd lean toward a stricter $\alpha$. If you're doing early-stage research and don't want to prematurely discard a promising idea, a Type II error (discarding a real edge too early) might be the one you're more worried about.

Now, the trap that catches almost everyone once they start p-hacking, whether they mean to or not: if you test 20 different signals against the same historical data, purely by chance you'd expect roughly one of them to show a p-value below 0.05 *even if none of them have any real edge* — that's what "5% significance level" literally means, applied across repeated tests. This is **multiple comparisons bias**, and it is arguably the single most dangerous statistical pitfall in quantitative finance, because backtesting naturally invites testing dozens or hundreds of parameter combinations, lookback windows, and signal variants. A p-value of 0.03 on a strategy that was the best-performing out of 200 variants you tried is not the same evidence as a p-value of 0.03 on the *one* strategy you hypothesized and tested. Corrections exist (the Bonferroni correction simply divides your target $\alpha$ by the number of tests performed, for instance), but the deeper lesson is cultural: always ask "how many things were tried before this one was chosen?" before trusting any single p-value from a backtesting process.

It's also essential to separate **statistical significance** from **practical/economic significance**. With enough data, even a genuinely tiny effect — a mean return of 0.001% per day — can become statistically significant (p < 0.05), because the standard error shrinks enough with a huge sample to detect even a minuscule true effect. But 0.001% per day, after transaction costs and slippage, is worthless to trade. Conversely, a promising-looking 0.5% average edge on only 20 data points might not be statistically significant at all, simply because you don't have enough data yet to be confident it's not noise — but it might be worth investigating further with more data rather than discarding outright. Statistical significance answers "is this probably not zero"; it says nothing about "is this big enough to matter after costs." Both questions need answering before capital moves.

Finally, note the tight relationship with the previous lesson: a two-sided hypothesis test of $H_0: \mu = 0$ at significance level $\alpha = 0.05$ will reject $H_0$ exactly when the 95% confidence interval for $\mu$ does *not* contain zero. Confidence intervals and hypothesis tests are two views of the same underlying inference — the interval shows you the plausible range of values, and the test asks a specific yes/no question about one particular value in that range.

## Examples

**Example 1: Testing whether a signal's average return is significantly different from zero.**
A signal has $n = 225$ daily returns, sample mean $\bar{x} = 0.05\%$, sample standard deviation $s = 0.6\%$. Test $H_0: \mu = 0$ against $H_1: \mu \neq 0$ at $\alpha = 0.05$.

$$
SE = \frac{0.6\%}{\sqrt{225}} = \frac{0.6\%}{15} = 0.04\%
$$
$$
t = \frac{0.05\% - 0}{0.04\%} = 1.25
$$

For a two-sided test, a $t$-statistic of 1.25 corresponds to a p-value of roughly 0.21 (well above 0.05) — you fail to reject $H_0$.

*Why this matters on a desk*: despite a positive average return, this signal's edge is statistically indistinguishable from zero given this sample size — it's not yet evidence of a real, tradeable effect.

**Example 2: A stronger result with more data.**
Same signal, same $\bar{x} = 0.05\%$ and $s = 0.6\%$, but now $n = 3{,}600$ days (a much longer track record).

$$
SE = \frac{0.6\%}{\sqrt{3600}} = \frac{0.6\%}{60} = 0.01\%
$$
$$
t = \frac{0.05\%}{0.01\%} = 5.0
$$

A $t$-statistic of 5.0 is far out in the tail of a normal or t-distribution; the two-sided p-value is minuscule (well under 0.001). You'd reject $H_0$ with high confidence.

*Why this matters on a desk*: identical point estimate, vastly different conclusion — purely because of sample size. This is the practical payoff of Lesson 2's lesson about standard errors shrinking with $\sqrt{n}$, applied directly to a go/no-go trading decision.

**Example 3: Multiple comparisons in signal research.**
A research team backtests 100 candidate momentum signals on the same dataset, none of which have any true edge (unbeknownst to the team). At $\alpha = 0.05$, you'd statistically expect about $100 \times 0.05 = 5$ of them to show "statistically significant" results purely by chance.

*Why this matters on a desk*: if the team reports "we found 4 significant signals out of 100 tested," that's actually completely consistent with pure noise — fewer than the ~5 you'd expect by chance alone. Any serious systematic research process needs either a multiple-comparisons correction (e.g., requiring $p < 0.05/100 = 0.0005$ per signal) or, better, genuine out-of-sample validation on fresh data the signals weren't selected using.

## Problems

**Problem 1.** A sample of $n=64$ daily returns has $\bar{x} = 0.15\%$ and $s = 0.8\%$. Test $H_0: \mu = 0$ vs. $H_1: \mu \neq 0$ by computing the t-statistic. (You don't need to look up an exact p-value — just compute $t$ and state whether $|t| > 1.96$, the rough two-sided 5% cutoff for reasonably large samples.)

**Problem 2.** Explain in your own words the difference between a Type I error and a Type II error, using a trading-strategy example for each.

**Problem 3.** A test yields a p-value of 0.04. Explain precisely what this p-value does and does not tell you (careful: don't say "there's a 4% chance the null hypothesis is true").

**Problem 4.** A researcher tests 50 independent trading signals, each truly having zero edge, at $\alpha = 0.05$. Approximately how many would you expect to show a "statistically significant" result purely by chance? What does this imply about interpreting a claim like "we found 3 significant signals out of 50 tested"?

**Problem 5 (finance-flavored).** A fund reports a strategy with $n = 1{,}000{,}000$ simulated high-frequency trade returns, mean return per trade of 0.0002% and standard deviation 0.01%, yielding a p-value far below 0.001 when testing against zero. A skeptical allocator says "statistically significant doesn't mean it's worth trading." Explain what additional information/analysis you'd want before deciding whether this is a fundable strategy.

**Problem 6 (harder, finance-flavored).** Explain, using the connection between confidence intervals and hypothesis tests, why a 95% confidence interval for a strategy's mean return of $(-0.01\%, 0.09\%)$ implies that a two-sided test of $H_0: \mu = 0$ at $\alpha = 0.05$ would fail to reject $H_0$, without needing to separately compute a t-statistic or p-value.

## Solutions

**Solution 1.**
$SE = 0.8\%/\sqrt{64} = 0.8\%/8 = 0.10\%$.
$t = (0.15\% - 0)/0.10\% = 1.5$.
Since $|1.5| < 1.96$, this does not clear the rough 5% two-sided significance threshold — you would fail to reject $H_0$; the data is consistent with a true mean return of zero.

**Solution 2.**
A Type I error is rejecting $H_0$ when it's actually true — for example, concluding a strategy has a real edge and allocating capital to it, when in truth its long-run expected return is zero (or negative) and the backtest result was just noise. A Type II error is failing to reject $H_0$ when it's actually false — for example, backtesting a strategy that does have a genuine, small edge, but not having enough data or a strong enough signal to detect it statistically, so you discard a strategy that would have been profitable.

**Solution 3.**
A p-value of 0.04 means: if the null hypothesis were true (e.g., if the strategy truly had zero average edge), the probability of observing a result at least as extreme as what was actually observed, purely due to sampling variability, would be 4%. It does NOT mean there's a 4% chance the null hypothesis itself is true, and it does NOT mean there's a 96% chance the alternative hypothesis is true. The p-value is a statement about the probability of the data given the null hypothesis, not a statement about the probability of a hypothesis given the data — these are different things and conflating them is one of the most common statistical errors.

**Solution 4.**
Expected number of false positives $\approx 50 \times 0.05 = 2.5$, so you'd expect roughly 2 to 3 "significant" results purely from chance even if every single signal is worthless. This means a claim of "3 significant signals out of 50 tested" is essentially indistinguishable from what pure noise would produce and provides very weak evidence that any of those 3 signals has a genuine edge. To have confidence in such findings, you'd want either a stricter significance threshold that accounts for the 50 tests performed (a multiple-comparisons correction) or, more robustly, to validate the "significant" signals on a completely fresh, out-of-sample dataset that wasn't used in the original search.

**Solution 5.**
Statistical significance here (an extremely small p-value) simply reflects that with $n=1{,}000{,}000$ observations, even a tiny true effect will register as "not zero" with overwhelming confidence — this is expected given the earlier lesson that standard errors shrink with $\sqrt{n}$. The relevant question the allocator should ask is one of economic/practical significance: is a mean return of 0.0002% per trade large enough to survive real-world transaction costs, bid-ask spreads, slippage, exchange fees, and any latency/execution friction? You'd want the net-of-cost expected return per trade, an estimate of realistic execution costs at the intended trading size, and an understanding of how much capital can be deployed before market impact erodes the edge (capacity) — none of which the p-value or the raw statistical test addresses at all.

**Solution 6.**
A two-sided hypothesis test of $H_0: \mu = 0$ at significance level $\alpha=0.05$ is equivalent to checking whether zero falls inside the 95% confidence interval for $\mu$: if zero is inside the interval, the data is consistent with $\mu = 0$ at that confidence level, and you fail to reject $H_0$; if zero falls outside the interval, you would reject $H_0$. Since the interval $(-0.01\%, 0.09\%)$ contains zero, this directly tells you that a two-sided test at $\alpha = 0.05$ would fail to reject $H_0: \mu = 0$ — the confidence interval and the hypothesis test are two representations of the same underlying inference, so no separate t-statistic or p-value calculation is needed to reach this conclusion.
