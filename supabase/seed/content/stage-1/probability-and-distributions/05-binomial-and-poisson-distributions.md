---
title: "The Binomial and Poisson Distributions"
order: 5
est_minutes: 28
---

## Theory

You now have the general machinery — random variables, expectation, variance. This lesson introduces the first two named, reusable probability models you'll actually deploy over and over: the binomial and the Poisson. Both describe counting problems, but they answer subtly different questions, and knowing which one fits a given desk problem is a practical skill in itself.

**The Bernoulli trial.** Everything starts from the simplest possible random variable: a single trial with two outcomes, success (1) with probability $p$ and failure (0) with probability $1-p$. This is a **Bernoulli random variable**, with $E[X] = p$ and $\text{Var}(X) = p(1-p)$ — both derivable in two lines directly from the definitions in Lessons 3 and 4. A signal firing or not, a coin flip, an order filling or not: all Bernoulli trials.

**The binomial distribution.** Now run $n$ *independent* Bernoulli trials, each with the same success probability $p$, and count the total number of successes $X$. $X$ is **binomial**, written $X \sim \text{Binomial}(n,p)$, with PMF:
$$P(X=k) = \binom{n}{k} p^k (1-p)^{n-k}, \qquad k = 0, 1, \ldots, n,$$
where $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ counts the number of ways to choose which $k$ of the $n$ trials are successes. By linearity of expectation (summing $n$ Bernoulli means) and independence (which makes variances additive — recall Lesson 4's cross-covariance term vanishes when $\text{Cov}=0$):
$$E[X] = np, \qquad \text{Var}(X) = np(1-p).$$
The binomial is the right model whenever you have a **fixed, known number of trials**, each independent, each with the same success probability, and you want the distribution of the *count* of successes. Number of profitable trades out of the next 50, number of limit orders that fill out of 200 sent, number of defaults out of a pool of 100 loans (under a simplifying independence assumption) — all binomial setups, at least as first-pass models.

**The Poisson distribution.** Now imagine events happening at a constant average rate $\lambda$ over some interval (of time, of price movement, of volume), where events occur independently of each other and the interval can, in principle, be sliced arbitrarily finely (so no two events happen at literally the same instant). The count of events $X$ in that interval is **Poisson**, $X \sim \text{Poisson}(\lambda)$, with PMF:
$$P(X=k) = \frac{e^{-\lambda}\lambda^k}{k!}, \qquad k = 0,1,2,\ldots$$
Remarkably, for a Poisson variable:
$$E[X] = \lambda, \qquad \text{Var}(X) = \lambda.$$
Mean equals variance — a distinctive, checkable fingerprint of Poisson-like behavior in real data (and a diagnostic quants actually use: if observed variance is much larger than the observed mean count, the "events are independent at constant rate" assumption is probably violated — a phenomenon called overdispersion, often caused by clustering, e.g., news-driven bursts of order flow rather than steady background flow).

The Poisson is the natural model for **counting rare, independent arrivals over a continuum** where you don't have a fixed number of "trials" to speak of: number of trade executions in a minute, number of large block orders in a session, number of defaults in a bond portfolio over a year when default events are rare and roughly independent, number of extreme price jumps per month. This is exactly why Poisson processes are the standard building block for order-arrival models in market microstructure — the assumption that orders arrive "randomly, independently, at some average rate" is the Poisson process, dressed in trading clothes.

**Poisson as a limit of binomial.** These two distributions are not unrelated cousins — the Poisson is literally the limit of the binomial as $n \to \infty$ and $p \to 0$ with $np = \lambda$ held fixed. Intuitively: chop your fixed interval into an enormous number of vanishingly small sub-intervals, each with a tiny probability $p$ of containing an event (rare), and the number of "successes" (sub-intervals with an event) converges to Poisson$(\lambda)$. This is why the Poisson gives an excellent, and much more computationally convenient, approximation to a binomial when $n$ is large and $p$ is small — precisely the regime of rare defaults in a large loan pool, or rare large-loss days in a long history: instead of grinding through binomial coefficients with huge $n$, you approximate with a simple Poisson parameterized only by $\lambda = np$.

**Sums of independent binomials/Poissons.** Both families are closed under summation in useful ways: if $X_1 \sim \text{Binomial}(n_1,p)$ and $X_2\sim\text{Binomial}(n_2,p)$ are independent with the *same* $p$, then $X_1+X_2 \sim \text{Binomial}(n_1+n_2,p)$. Similarly, independent Poissons add: $X_1\sim\text{Poisson}(\lambda_1)$, $X_2\sim\text{Poisson}(\lambda_2)$ independent gives $X_1+X_2\sim\text{Poisson}(\lambda_1+\lambda_2)$. This additivity is exactly why you can model total order arrivals across multiple independent venues by simply summing their individual Poisson rates — a very practical piece of market-microstructure modeling that requires zero new machinery beyond what's in this lesson.

**Why this matters for risk and strategy evaluation.** The binomial is the backbone of **win-rate analysis**: if your strategy has a true per-trade win probability $p$, the number of winners out of your next $n$ trades is binomial, and its standard deviation, $\sqrt{np(1-p)}$, tells you exactly how much your *observed* win rate over a finite sample should be expected to bounce around the true $p$ purely from randomness — a number every trader evaluating a strategy's live performance against its backtest needs to internalize (and a direct preview of Lesson 10's central theme). The Poisson, meanwhile, is the standard tool for modeling **rare, discrete risk events**: default counts, large-loss days, circuit-breaker triggers. When a risk manager says "we expect 2-3 VaR breaches this year under a well-calibrated model," they are implicitly invoking a Poisson (or binomial-approaching-Poisson) framework, and deviations from that expected count — too many or suspiciously too few breaches — are exactly how model risk gets flagged in practice.

## Examples

**Example 1 — Binomial win-rate calculation.**
A strategy has a true win probability of $p=0.55$ per trade. Over the next $n=20$ trades, what's the probability of getting exactly 15 or more wins?
$P(X\ge15) = \sum_{k=15}^{20}\binom{20}{k}(0.55)^k(0.45)^{20-k}$. Computing term by term (values rounded): $k=15$: $\binom{20}{15}=15504$, term $\approx15504\times(0.55)^{15}(0.45)^5\approx0.0365$; summing $k=15$ through $20$ gives $P(X\ge15)\approx0.055$ (about 5.5%).
*Why this matters on a desk*: even with a genuinely favorable 55% win-rate edge, getting 15+ wins out of 20 by chance alone is fairly unusual (~5.5%) — a trader seeing this streak might overestimate how much better than 55% their "hot hand" really is, when it's well within the noise of a binomial with this $n$.

**Example 2 — Poisson model for order arrivals.**
Large block orders arrive at a venue at an average rate of $\lambda=3$ per hour. What's the probability of seeing exactly 5 block orders in the next hour, and the probability of seeing none?
$P(X=5)=\dfrac{e^{-3}3^5}{5!}=\dfrac{e^{-3}\times243}{120}\approx\dfrac{0.0498\times243}{120}\approx\dfrac{12.10}{120}\approx0.1008$.
$P(X=0)=e^{-3}\approx0.0498$.
*Why this matters on a desk*: a market maker sizing quote refresh frequency or inventory buffers around block-order risk uses exactly this kind of calculation to decide how often to expect a "big" arrival worth widening spreads for.

**Example 3 — Poisson approximation to binomial for rare defaults.**
A loan portfolio has $n=500$ independent loans, each with default probability $p=0.004$ over the next year. Approximate the probability of at least 2 defaults using Poisson$(\lambda=np=2)$.
$P(X\ge2) = 1-P(X=0)-P(X=1) = 1-e^{-2}-2e^{-2} = 1-3e^{-2}\approx1-3(0.1353)=1-0.4060=0.5940$.
*Why this matters on a desk*: credit portfolio managers use exactly this Poisson-approximation shortcut (rather than grinding through $\binom{500}{k}(0.004)^k(0.996)^{500-k}$ by hand) to get fast, accurate estimates of tail default counts for capital and reserve calculations.

## Problems

**Problem 1.** A strategy wins each trade independently with probability $p=0.6$. Over $n=10$ trades, find $E[X]$ and $\text{Var}(X)$ for the number of wins, and compute $P(X=10)$ (all ten win).

**Problem 2.** An execution algo sends 8 independent child orders, each with an 80% chance of filling. Find the probability that exactly 6 fill.

**Problem 3.** A trading desk observes an average of 4 major news-driven volatility spikes per month, modeled as Poisson. Find the probability of 0 spikes in a given month and the probability of more than 2 spikes.

**Problem 4.** Two independent trading venues each see Poisson-distributed large-order arrivals with rates $\lambda_A=2$/hour and $\lambda_B=3.5$/hour. Using the additivity property, find the probability that the combined order flow across both venues is exactly 4 in an hour.

**Problem 5 (brainteaser).** A quant fund runs 100 independent micro-strategies, each of which has a 2% chance in any given month of hitting a "kill-switch" drawdown threshold purely from noise (i.e., even when working exactly as designed). Using a Poisson approximation, estimate the probability that at least 3 of the 100 strategies hit their kill-switch in a given month, and comment on what this implies for how alarmed a risk manager should be if they observe exactly 3 kill-switch events in one month.

**Problem 6 (finance-flavored, harder).** A market maker believes their true fill rate on posted limit orders is $p=0.30$ per order. Out of the last $n=50$ orders, only 9 filled (an 18% observed rate). Compute $E[X]$ and $\sigma_X = \sqrt{np(1-p)}$ under the assumed true $p=0.30$, and use these to judge (via a rough "how many standard deviations away" check) whether observing 9 fills out of 50 is surprising enough to cast doubt on the assumed $p=0.30$.

## Solutions

**Solution 1.**
$E[X] = np = 10(0.6) = 6$. $\text{Var}(X) = np(1-p) = 10(0.6)(0.4) = 2.4$.
$P(X=10) = \binom{10}{10}(0.6)^{10}(0.4)^0 = (0.6)^{10} \approx 0.00605$ — about 0.6%, a good reminder of how quickly probabilities of "everything goes right" collapse even with a solidly favorable per-trial edge.

**Solution 2.**
$X\sim\text{Binomial}(8,0.8)$. $P(X=6)=\binom{8}{6}(0.8)^6(0.2)^2 = 28\times0.262144\times0.04\approx28\times0.010486\approx0.2936$.
About 29.4% chance exactly 6 of the 8 child orders fill.

**Solution 3.**
$X\sim\text{Poisson}(4)$.
$P(X=0)=e^{-4}\approx0.0183$.
$P(X>2)=1-P(X=0)-P(X=1)-P(X=2)$.
$P(X=1)=4e^{-4}\approx0.0733$. $P(X=2)=\dfrac{16e^{-4}}{2}=8e^{-4}\approx0.1465$.
$P(X>2)=1-0.0183-0.0733-0.1465=1-0.2381=0.7619$, about 76.2%.

**Solution 4.**
By Poisson additivity, combined flow $\sim\text{Poisson}(\lambda_A+\lambda_B)=\text{Poisson}(5.5)$.
$P(X=4)=\dfrac{e^{-5.5}(5.5)^4}{4!}=\dfrac{e^{-5.5}\times915.0625}{24}$.
$e^{-5.5}\approx0.004087$. Numerator $\approx0.004087\times915.06\approx3.740$. Divide by 24: $\approx0.1558$, about 15.6%.

**Solution 5.**
Model $X\sim\text{Binomial}(100,0.02)$, approximated by $\text{Poisson}(\lambda=np=2)$.
$P(X\ge3)=1-P(0)-P(1)-P(2)$.
$P(0)=e^{-2}\approx0.1353$, $P(1)=2e^{-2}\approx0.2707$, $P(2)=2e^{-2}\approx0.2707$.
$P(X\ge3)=1-0.1353-0.2707-0.2707=1-0.6767=0.3233$, about 32.3%.
Since observing at least 3 kill-switches happens roughly 1 in 3 months purely by chance even when every strategy is behaving exactly as designed, a risk manager seeing exactly 3 events in a month should **not** treat this as strong evidence that something is systematically broken — it's well within the range of ordinary statistical noise for this setup. This is a direct, practical illustration of why raw event counts need a probability model behind them before anyone reacts to them.

**Solution 6.**
Under $p=0.30$: $E[X]=np=50(0.30)=15$. $\sigma_X=\sqrt{50(0.30)(0.70)}=\sqrt{10.5}\approx3.24$.
Observed $X=9$ is $(15-9)/3.24\approx1.85$ standard deviations below the assumed mean.
A deviation of about 1.85 standard deviations is noticeable but not extreme (roughly consistent with something in the single-digit percentage range of probability for a deviation this large or larger, in the ballpark of a two-sided 5-10% type threshold under a normal approximation, which Lesson 6 will make precise). It's suggestive that the true fill rate might be lower than 30%, but on its own, with only 50 orders, it isn't a slam-dunk statistical rejection — exactly the kind of judgment call that motivates wanting more data before concluding the fill-rate assumption is wrong, foreshadowing the sample-size themes of Lesson 10.
