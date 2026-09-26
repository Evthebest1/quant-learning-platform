---
title: "The Lognormal Distribution and Asset Prices"
order: 7
est_minutes: 28
---

## Theory

Lesson 6 built the normal distribution and leaned on it heavily — but if you think carefully about what it means to model a *price* as normal, you run into an immediate problem: a normal random variable can be negative, and a stock price cannot. This isn't a minor technicality; it's the reason the standard workhorse model for asset prices is not "prices are normal" but "log prices are normal" — the **lognormal distribution**. We'll work through exactly why, and exactly what gets distorted along the way, before you touch option pricing.

**Step 1: Why "prices are normal" breaks immediately.** A normal distribution puts positive probability on every real number, including negative ones — no matter how small $\sigma$ is, there's always some tiny sliver of probability below zero. A negative stock price is nonsensical; it simply cannot happen. So modeling $S_T$ (the price at some future time) directly as normal is a model that assigns positive probability to an impossible event. That's a real defect, not a rounding error, and it forces us to look for a different building block.

**Step 2: The fix — model the log of the price instead.** Here's the key move: instead of modeling the price $S$ directly, model $\ln S$ (its natural logarithm) as normal. Since $\ln S$ can range over all real numbers as $S$ ranges over all *positive* numbers, and $S = e^{\ln S}$ is automatically always positive no matter what value $\ln S$ takes, this sidesteps the negative-price problem entirely and exactly. Formally: a random variable $S$ is **lognormal** if $\ln S$ is normally distributed. If $\ln S \sim N(\mu, \sigma^2)$, we write $S\sim\text{Lognormal}(\mu,\sigma^2)$. Note carefully: $\mu$ and $\sigma^2$ here are the mean and variance of $\ln S$, **not** of $S$ itself — a distinction that trips people up constantly and that you should never gloss over. The PDF of $S$ (for $s>0$) is
$$f(s) = \frac{1}{s\sigma\sqrt{2\pi}}\exp\left(-\frac{(\ln s - \mu)^2}{2\sigma^2}\right),$$
which is manifestly zero for $s\le0$ — the lognormal automatically respects the constraint that prices can't go negative, which the normal does not.

**Step 3: Why this isn't an arbitrary trick — it comes straight from how prices actually move.** It would be a cheap move to just declare "let's model logs instead" with no justification, so build the real one. Consider a stock price evolving *multiplicatively* rather than additively: from time 0 to time $T$, suppose the price is buffeted by many small, roughly independent multiplicative shocks, $S_T = S_0 \prod_{i=1}^n (1+r_i)$ for small per-period returns $r_i$. A product like this is awkward to analyze directly with the CLT from Lesson 6, which is built for *sums*. But take the log of both sides, and the product turns into a sum (a basic logarithm property): $\ln S_T = \ln S_0 + \sum_i \ln(1+r_i) \approx \ln S_0 + \sum_i r_i$ for small $r_i$. Now the CLT applies directly to this *sum of log-returns*, suggesting $\ln S_T$ (not $S_T$ itself) should be approximately normal — which is precisely the definition of $S_T$ being lognormal from Step 2. This is the actual theoretical justification, not an arbitrary convention: prices move multiplicatively (a five-dollar move means something very different for a ten-dollar stock than for a five-hundred-dollar stock), so it's the *log* of price, equivalently the *continuously compounded return*, that behaves additively and inherits the CLT's pull toward normality.

**Step 4: Two ways to measure a return, and why one of them is special.** Step 3 leaned on log-returns adding up cleanly, so it's worth making the distinction with simple returns explicit. There are two natural ways to describe how much a price moved: the **simple return**, $R = (S_T - S_0)/S_0$ (the ordinary percentage change you'd quote a client), and the **log return**, $r = \ln(S_T/S_0)$. Log returns are **time-additive**: the log return over two consecutive periods is exactly the sum of the two individual log returns, $\ln(S_2/S_0) = \ln(S_1/S_0) + \ln(S_2/S_1)$, with no approximation needed. Try the same check with simple returns and it fails — simple returns compound *multiplicatively*, not additively (a $+10\%$ period followed by a $+10\%$ period gives a $+21\%$ total, not $+20\%$). This additivity is exactly why log returns are the natural building block for the sum-based CLT argument in Step 3, and why quant models almost universally work in log-return space internally even when the final reported numbers are converted back to simple returns for client-facing reporting.

**Step 5: The part everyone gets wrong — mean and variance of the lognormal itself.** Given $\ln S \sim N(\mu,\sigma^2)$, what's $E[S]$? The naive guess is $e^{\mu}$ — just exponentiate the mean of the log. That guess is wrong, and it's worth seeing why using the tool from Lesson 3: exponentiation, $\exp(\cdot)$, is a *convex* function, so Jensen's inequality tells you $E[e^X] > e^{E[X]}$ for any non-degenerate random variable $X$ (here $X=\ln S$). The correct formulas are:
$$E[S] = e^{\mu + \sigma^2/2}, \qquad \text{Var}(S) = \left(e^{\sigma^2}-1\right)e^{2\mu+\sigma^2}.$$
There's an extra $e^{\sigma^2/2}$ "convexity correction" term riding on top of the naive guess, and it grows larger as $\sigma$ grows. Concretely: suppose a stock's expected log-return over a year is exactly zero, with log-return volatility of 0.20 (twenty percent). The expected *price relative* $E[S_T/S_0]$ is **not** $e^0=1$ (i.e., not "expected to be flat") — it's $e^{0+0.20^2/2}=e^{0.02}\approx1.0202$, a positive expected simple return of roughly two percent, purely from this convexity effect, even with zero expected log-return. This single fact is a very common source of confusion in practice: "the median outcome is flat" and "the expected outcome is flat" are different statements once you're in lognormal-price land, and the gap between them grows with volatility.

**Step 6: Median vs. mean, and why the gap has a direction.** Step 5 showed the mean sits above the naive $e^\mu$ guess. What about the median? The median of the underlying normal $\ln S$ is simply $\mu$ (normal distributions are symmetric, so mean and median coincide there), and since $\exp$ is a monotonic (always-increasing) function, it preserves medians under transformation, even though it does *not* preserve means the way Step 5 showed. So the median of $S$ is exactly $e^\mu$. Combine this with Step 5's result, $E[S]=e^{\mu+\sigma^2/2} > e^\mu = \text{median}$: the mean of a lognormal always exceeds its median. That inequality has a name — the distribution is **right-skewed**, with a long right tail of large positive outcomes pulling the mean up above the "typical" middle value.

![Lognormal density for a price relative, right-skewed with a long right tail, with the median marked slightly left of the mean](/diagrams/stage-1/probability-and-distributions/07-lognormal-mean-vs-median.svg)

Using Example 1's own numbers ($\ln(S_T/S_0)\sim N(0.06, 0.25^2)$), the median sits at 1.062 while the mean sits further right at 1.096 — the gap between the dashed lines is exactly the convexity correction from Step 5. This directly reflects a structural feature of how prices actually behave: a stock can only fall to zero (bounded downside in percentage terms — a 100% loss is the floor) but can rise without bound (unbounded upside), and the lognormal model captures this asymmetry precisely, unlike the symmetric normal.

**Step 7: Why all of this matters the moment you touch option pricing.** The Black-Scholes option pricing model's core assumption is exactly the object built in Steps 1 through 6: the underlying's price follows a lognormal distribution at any future date (equivalently, its log-return is normally distributed, equivalently, the price follows geometric Brownian motion). Every input you'll later learn to plug into a Black-Scholes formula, and every "$d_1$, $d_2$" term that will initially look like arbitrary algebra, is a direct consequence of computing option payoff expectations (LOTUS, from Lesson 3) under this specific lognormal distributional assumption for $S_T$. Getting comfortable with lognormal mean/median/variance arithmetic *now* means Black-Scholes will feel like a natural continuation later, rather than a formula memorized without understanding where it comes from.

**Step 8: The honest caveat, which sets up Lesson 8.** The lognormal model, like the normal model it's built from, is an approximation that real markets violate in measurable, important ways — actual log-returns show fatter tails than a normal distribution predicts, and volatility itself is not constant over time (it clusters), both of which mean real terminal price distributions have heavier tails than a pure lognormal model implies. This is precisely why implied volatility varies by strike (the "volatility smile") in real option markets — a market-observed admission that the pure lognormal/Black-Scholes assumption isn't quite right, and market prices bake in a correction. We use the lognormal model constantly because it's tractable, intuitive, and a very good first approximation — not because it's exactly true.

## Examples

**Example 1 — Converting log-return statistics to price-level statistics.**
A stock has annual log-return $\ln(S_T/S_0)\sim N(0.06, 0.25^2)$ (6% expected log-return, 25% log-return volatility). Compute $E[S_T/S_0]$ and the median of $S_T/S_0$.
$E[S_T/S_0] = e^{0.06+0.25^2/2} = e^{0.06+0.03125}=e^{0.09125}\approx1.0955$.
Median $= e^{0.06}\approx1.0618$.
*Why this matters on a desk*: the expected simple return (~9.55%) is noticeably higher than what the "typical" (median) outcome of ~6.18% suggests — quoting only the mean to a client without mentioning the median can overstate what a "normal" year actually looks like.

**Example 2 — Log-return additivity across periods.**
A stock has a log return of $+3\%$ in Q1 and $-1.5\%$ in Q2. Find the total log return over the two quarters combined, and convert to a simple return.
Log-return additivity: total log return $= 0.03 + (-0.015) = 0.015$, i.e., 1.5%.
Simple return $= e^{0.015}-1\approx0.01511$, about 1.511%.
*Why this matters on a desk*: this is exactly why a desk building a multi-period P&L attribution works in log-return space and only converts to simple returns at the very end for reporting — log returns just add, simple returns require multiplying gross factors.

**Example 3 — Lognormal option-relevant probability.**
A stock at $S_0=50$ has log-returns over the next year modeled as $N(0.04, 0.30^2)$. What's the probability the stock finishes above 65 (i.e., $S_T/S_0 > 1.30$)?
Need $P(\ln(S_T/S_0) > \ln(1.30))$. $\ln(1.30)\approx0.2624$.
$z = (0.2624 - 0.04)/0.30 = 0.2224/0.30\approx0.7413$.
$P(Z>0.7413)\approx0.2292$, about 22.9%.
*Why this matters on a desk*: this exact calculation — converting a price threshold into a log-return threshold, then a z-score, then a normal tail probability — is the mechanical core of computing the probability of finishing in-the-money on a European option, one step short of the full Black-Scholes premium formula.

## Problems

**Problem 1.** A stock's log-return over one year is modeled as $N(0.05, 0.20^2)$. Find $E[S_T/S_0]$ and the median of $S_T/S_0$, and state which is larger and by roughly how much (in percentage points of return).

**Problem 2.** A stock has a log return of $+2\%$ in January and $+1\%$ in February. What is the combined log return over the two months, and what is the equivalent combined simple return?

**Problem 3.** A stock at $S_0 = 100$ has annual log-returns modeled as $N(0.02, 0.35^2)$. Find the probability the stock finishes below \$70 in one year.

**Problem 4.** Two independent stocks each have log-returns over the next year modeled as $N(0.03, 0.25^2)$. Using log-return additivity is NOT valid here (that's for the same asset over time, not two different assets) — instead, explain briefly why you cannot simply add these two stocks' expected simple returns together the way you would add their expected log-returns, and what you would need to do instead to get the expected simple return of an equally-weighted portfolio of the two.

**Problem 5 (brainteaser).** A trader says: "My model has this stock's log-return next year as $N(0, 0.40^2)$ — zero expected log-return, so I expect the stock to be flat." A colleague objects. Using the lognormal mean formula, compute the expected simple return $E[S_T/S_0]-1$ implied by this model, and explain precisely why the trader's "expect it to be flat" intuition is misleading given the stated volatility.

**Problem 6 (finance-flavored, harder).** A quant is comparing two ways of estimating a stock's expected annual return: (a) compute the arithmetic mean of the stock's past 5 annual simple returns, and (b) compute the arithmetic mean of the stock's past 5 annual log-returns and convert via $e^{\bar{r}}-1$. Given annual simple returns of $+40\%, -30\%, +20\%, +10\%, -10\%$ over five years, compute both estimates and explain, referencing Jensen's inequality (Lesson 3) and this lesson's mean/median discussion, why they differ and which one is a better estimate of the return you'd expect on a randomly chosen single future year versus the annualized long-run growth rate of the investment.

## Solutions

**Solution 1.**
$E[S_T/S_0] = e^{0.05 + 0.20^2/2} = e^{0.05+0.02}=e^{0.07}\approx1.0725$, i.e., expected simple return $\approx7.25\%$.
Median $= e^{0.05}\approx1.0513$, i.e., median simple return $\approx5.13\%$.
The mean return (7.25%) exceeds the median return (5.13%) by about 2.1 percentage points — exactly the $\sigma^2/2 = 0.02 = 2\%$ convexity gap (approximately, since the exact gap in return-space isn't precisely $\sigma^2/2$ but is very close to it for these values) predicted by the mean-exceeds-median property of lognormal distributions.

**Solution 2.**
Combined log return $= 0.02+0.01=0.03$, i.e., 3%.
Equivalent simple return $= e^{0.03}-1\approx0.03045$, about 3.045% (slightly above the naive sum of simple returns you'd get by just adding percentages, illustrating why log returns are additive but simple returns are not).

**Solution 3.**
Need $P(S_T<70) = P(\ln(S_T/S_0) < \ln(0.70))$. $\ln(0.70)\approx-0.3567$.
$z = (-0.3567-0.02)/0.35 = -0.3767/0.35\approx-1.0763$.
$P(Z<-1.0763)\approx0.1409$, about 14.1% chance of finishing below \$70.

**Solution 4.**
The issue is exactly Jensen's inequality / the lognormal mean formula from this lesson: expected log-returns add cleanly across *time* for the *same* asset because log-return is literally defined as a sum of continuously compounded growth, but expected *simple* returns of a *portfolio* of different assets combine as a probability-weighted average of the underlying simple returns (by linearity of expectation applied directly to simple returns, which IS valid — $E[0.5R_1+0.5R_2]=0.5E[R_1]+0.5E[R_2]$), NOT by adding log-returns and converting once at the end, because $\ln(0.5S_1/S_0^{(1)} + 0.5S_2/S_0^{(2)})$ is not the same as $0.5\ln(S_1/S_0^{(1)})+0.5\ln(S_2/S_0^{(2)})$ — the log of a sum is not the sum of logs. Practically: to get the portfolio's expected simple return, first convert each asset's expected log-return to an expected simple return individually using the lognormal mean formula ($E[S/S_0]=e^{\mu+\sigma^2/2}$ for each), THEN take the weighted average of those simple-return expectations — you cannot shortcut through log-return space for a multi-asset combination the way you can for a single asset across time.

**Solution 5.**
$E[S_T/S_0] = e^{0+0.40^2/2}=e^{0.08}\approx1.0833$, implying an expected simple return of about **+8.33%**, not 0%.
The trader's intuition conflates "zero expected log-return" with "expect the price to be flat," but these are different claims: zero expected log-return means the *median* outcome is flat ($e^0=1$), while the *mean* (expected value) of the price relative is pulled upward by the convexity term $e^{\sigma^2/2}$, which grows with volatility. With $\sigma=0.40$ (a large volatility), this convexity effect is substantial (+8.33 percentage points), driven entirely by the fact that a lognormal distribution's right tail (large gains, unbounded above) contributes more to the mean than its left tail (bounded at a 100% loss) can pull it down. The colleague is right to object: "expected log-return is zero" and "expect the stock to be flat" are not the same statement once you translate into the price level the trader actually cares about.

**Solution 6.**
(a) Arithmetic mean of simple returns: $(0.40 - 0.30 + 0.20 + 0.10 - 0.10)/5 = 0.30/5 = 0.06$, i.e., 6%.
(b) Convert each simple return to a log return: $\ln(1.40)\approx0.3365$, $\ln(0.70)\approx-0.3567$, $\ln(1.20)\approx0.1823$, $\ln(1.10)\approx0.0953$, $\ln(0.90)\approx-0.1054$.
Sum $\approx0.3365-0.3567+0.1823+0.0953-0.1054=0.1520$. Mean log return $=0.1520/5=0.0304$.
Convert back: $e^{0.0304}-1\approx0.0309$, about 3.09%.
The two estimates differ (6% vs. ~3.09%) precisely because of Jensen's inequality: the arithmetic mean of simple returns is systematically pulled upward relative to the (geometric-mean-based) log-return estimate whenever returns are volatile, since large percentage gains and losses are not symmetric in their effect on compounded wealth (a -30% year followed by a +40% year does not average out to a "+5% typical year" in terms of actual compounding — you'd need roughly +42.9% to fully recover from -30%). The arithmetic mean of simple returns (6%) is the right estimate of the *expected return in a single, randomly chosen future year* (unbiased in expectation-of-simple-return terms), while the geometric/log-based estimate (~3.09%) better reflects the actual **compound annual growth rate** you'd realize by holding the investment across all five years — the number relevant for questions like "how much wealth did \$100 actually turn into," which is a materially different question from "what's the expected return of one year in isolation."
