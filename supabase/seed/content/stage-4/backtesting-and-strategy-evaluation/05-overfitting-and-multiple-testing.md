---
title: "Overfitting and Multiple Testing"
order: 5
est_minutes: 36
---

## Theory

Suppose you test 1,000 trading strategies that have no edge at all, and keep the best. It will look excellent. Nothing in its own backtest reveals that it was chosen from 999 others. This is the central problem of quantitative research: **the more ideas you test, the better your best result looks, whether or not any of them work.** This lesson quantifies the effect and shows the standard defences: counting your trials, raising the bar accordingly, and protecting a holdout.

### Step 1: Overfitting and data snooping

**Overfitting** means a model or rule has fitted the noise of a particular sample rather than a real, repeatable pattern. It performs well in-sample and poorly on new data. Fitting and Diagnosing Models (Time Series Analysis) showed this for regressions: extra parameters always improve in-sample fit.

In strategy research, overfitting often happens without any fitting in the formal sense. **Data snooping** (also called data mining or p-hacking) is when you repeatedly test variations on the same data and keep what works: another lookback, another threshold, another universe, another stop-loss, excluding a bad year "because it was unusual". Each decision is harmless on its own. Together they are a search, and the winner of a search is biased upward.

### Step 2: One strategy with no edge — how good can it look?

Start with a single zero-edge strategy. Lesson 4 showed that its estimated annual Sharpe over $T$ years has a standard error of about $1/\sqrt{T}$. So over 2 years, a strategy with a true Sharpe of zero produces an estimate that's roughly normal with mean 0 and standard deviation $1/\sqrt{2} \approx 0.71$. There's a 16% chance (one standard deviation) that it shows a Sharpe above 0.71 from luck alone, and about a 2.3% chance (two standard deviations) it shows above 1.41.

One strategy tested honestly: modest risk of fooling yourself. The problem is that nobody tests just one.

### Step 3: The best of $N$ — expected maximum Sharpe

Now test $N$ independent zero-edge strategies and keep the best. Each estimated Sharpe is (approximately) $Z_i/\sqrt{T}$, where the $Z_i$ are independent standard normals. The best one is $\max_i Z_i / \sqrt{T}$. The expected maximum of $N$ standard normals grows slowly but steadily with $N$. A good approximation, using the standard normal quantile function $\Phi^{-1}$ and the Euler-Mascheroni constant $\gamma \approx 0.5772$, is:

$$\mathbb{E}\left[\max_{i \le N} Z_i\right] \approx (1-\gamma)\,\Phi^{-1}\!\left(1 - \frac{1}{N}\right) + \gamma\,\Phi^{-1}\!\left(1 - \frac{1}{N e}\right)$$

The intuition: the best of $N$ draws typically lands near the level that only a fraction $1/N$ of draws exceed. Some values: about 1.57 for $N = 10$, 2.53 for $N = 100$, 3.25 for $N = 1{,}000$. So the expected best annual Sharpe among $N$ zero-edge strategies is

$$\text{SR}_{\max} \approx \frac{\mathbb{E}[\max Z]}{\sqrt{T}}$$

With 2 years of data: about 1.1 for 10 trials, 1.8 for 100 trials, 2.3 for 1,000 trials. With 10 years: about 0.5, 0.8 and 1.0. A researcher who tried 1,000 variations over a 10-year backtest should *expect* to find a Sharpe of 1.0 from pure noise. Example 1 checks this by simulation.

Two things break the "independent" assumption in practice. Variations of one idea (lookback 20 versus 21) are highly correlated, so 1,000 correlated variations behave like fewer independent trials; the effective number of trials is smaller than the raw count. On the other hand, researchers routinely under-count: every idea they looked at and discarded, including in their head, is a trial.

![Expected best Sharpe of N zero-edge strategies rising with N, much higher with 2 years of data than with 10](/diagrams/stage-4/backtesting-and-strategy-evaluation/05-expected-max-sharpe.svg)

### Step 4: What happens out-of-sample

The best in-sample strategy was selected partly for luck. On fresh data, luck doesn't repeat, so its performance falls back toward its true value, which, for a zero-edge strategy, is zero. This is **regression to the mean**, and it's the reason why so many strategies "stop working" the day they go live. They never worked; they were selected.

The practical rule: **the out-of-sample Sharpe of your best backtest is typically lower than its in-sample Sharpe, and the gap grows with the number of trials.** Many desks apply a rule-of-thumb haircut of 30% to 50% to backtested Sharpe ratios; a quantitative version is the next step.

### Step 5: The deflated Sharpe ratio — the intuition

The question to ask is not "is my Sharpe above zero?" but "is my Sharpe above what the best of my $N$ trials would show by luck?" The **deflated Sharpe ratio** (DSR) formalises this. In its simplest form:

1. Compute the benchmark $\text{SR}_0$: the expected maximum Sharpe of $N$ zero-edge trials over your sample length, from Step 3.
2. Compute a z-score for how far your observed Sharpe sits above that benchmark, in standard errors:

$$z = \frac{\widehat{\text{SR}} - \text{SR}_0}{\text{SE}(\widehat{\text{SR}})}$$

3. The probability $\Phi(z)$ is the (approximate) probability that your strategy's true Sharpe beats the luck benchmark.

Numbers: observed Sharpe 1.8 over 2 years. Against zero, $z = 1.8\sqrt{2} \approx 2.55$ and $\Phi(z) \approx 0.995$: looks very convincing. But if you tried 10 variations, $\text{SR}_0 \approx 1.11$, so $z = (1.8 - 1.11)\sqrt{2} \approx 0.98$ and $\Phi(z) \approx 0.84$. Not convincing at all. The full published version also adjusts the standard error for skewness and kurtosis (fat tails widen it) and estimates the effective number of independent trials, but the core idea is exactly this: **raise the bar by the amount of searching you did.**

### Step 6: Bonferroni and friends

A classical statistics fix for testing $N$ hypotheses: if you want a 5% chance of *any* false discovery across all $N$ tests, test each one at level $0.05/N$. This is the **Bonferroni correction**. For a one-sided test, the z threshold rises from 1.645 at $N = 1$ to about 3.29 at $N = 100$. Since the Sharpe's z-statistic is roughly $\widehat{\text{SR}}\sqrt{T}$, the Sharpe needed over 5 years goes from $1.645/\sqrt{5} \approx 0.74$ to $3.29/\sqrt{5} \approx 1.47$.

Bonferroni is conservative (it treats the trials as if they could all be false positives independently), and with correlated strategies it over-penalises. Gentler alternatives control the *proportion* of false discoveries rather than the chance of any (the Benjamini-Hochberg procedure is the standard one). Academic finance has argued for raising the usual t-statistic hurdle for new factors from 2 to about 3 for exactly this reason: thousands of factors have been tested on the same data.

### Step 7: The holdout — and why you only get to use it once

The most robust defence is simple: before you start, lock away a portion of the data (commonly the most recent 20% to 30%, or a separate market). Do all your research on the rest. When you have one final candidate, test it on the **holdout** once.

The rule that makes it work: **once you've looked at the holdout, it's no longer a holdout.** If the result disappoints and you tweak the strategy and test again, you've started snooping the holdout, and its protection decays with every look. Serious teams enforce this procedurally: the holdout is controlled by someone other than the researcher, and every test on it is logged.

### Step 8: Habits that keep you honest

- **Log every trial**: every variation, parameter set and universe. The count $N$ is needed to deflate results.
- **Write down the hypothesis first**: an economic reason why the edge should exist (who's on the other side, and why would they keep losing?). A strategy with a story is less likely to be a pure data artefact.
- **Prefer fewer parameters** and round values (a 20-day lookback, not 17).
- **Demand robustness** (Lesson 7): a real effect doesn't vanish when a parameter moves slightly.

## Examples

### Example 1: The best of 1,000 random strategies

We simulate 1,000 strategies whose true Sharpe is exactly zero, over 2 years in-sample and the following 2 years out-of-sample.

```python
import numpy as np

rng = np.random.default_rng(5)
n_strats, n_days = 1000, 504                  # 1,000 strategies, 2 years each
ins = rng.normal(0.0, 0.01, size=(n_days, n_strats))   # true Sharpe is exactly 0
oos = rng.normal(0.0, 0.01, size=(n_days, n_strats))   # the following 2 years

def ann_sharpe(x):
    return np.sqrt(252) * x.mean(axis=0) / x.std(axis=0, ddof=1)

sr_in, sr_out = ann_sharpe(ins), ann_sharpe(oos)
winners = sr_in > 1
print(f"best in-sample Sharpe: {sr_in.max():.2f}")
print(f"strategies with in-sample Sharpe > 1: {winners.sum()}")
print(f"their average in-sample Sharpe:  {sr_in[winners].mean():.2f}")
print(f"their average out-of-sample Sharpe: {sr_out[winners].mean():.2f}")
```

```
best in-sample Sharpe: 2.30
strategies with in-sample Sharpe > 1: 82
their average in-sample Sharpe:  1.30
their average out-of-sample Sharpe: 0.06
```

The best of 1,000 noise strategies shows a Sharpe of 2.30, matching the Step 3 prediction for $N = 1{,}000$ and $T = 2$. 82 strategies clear a Sharpe of 1, about what theory predicts: $P(Z > \sqrt{2}) \approx 7.9\%$ of 1,000. Out-of-sample, the "winners" average 0.06: essentially zero, their true value.

![Scatter of in-sample vs out-of-sample Sharpe for 1,000 zero-edge strategies: the in-sample winners average about zero afterwards](/diagrams/stage-4/backtesting-and-strategy-evaluation/05-in-vs-out-of-sample.svg)

### Example 2: The expected-maximum formula in code

```python
import numpy as np
from scipy.stats import norm

def expected_max_sharpe(n_trials, years):
    """Approximate expected best annual Sharpe among n_trials zero-skill strategies."""
    g = 0.5772156649                         # Euler-Mascheroni constant
    z = (1 - g) * norm.ppf(1 - 1 / n_trials) + g * norm.ppf(1 - 1 / (n_trials * np.e))
    return z / np.sqrt(years)                # SE of annual Sharpe is about 1/sqrt(years)

for n in [10, 100, 1000, 10000]:
    print(f"N={n:>5}: 2 years -> {expected_max_sharpe(n, 2):.2f}, "
          f"10 years -> {expected_max_sharpe(n, 10):.2f}")
```

```
N=   10: 2 years -> 1.11, 10 years -> 0.50
N=  100: 2 years -> 1.79, 10 years -> 0.80
N= 1000: 2 years -> 2.30, 10 years -> 1.03
N=10000: 2 years -> 2.73, 10 years -> 1.22
```

Each tenfold increase in trials adds roughly 0.5 to the "luck Sharpe" over 2 years, and about 0.2 over 10 years. Longer histories help, but even 10 years of data can't protect a researcher who tries 10,000 things.

### Example 3: Deflating a pitch

A researcher reports a Sharpe of 1.5 over 5 years. Standard error: $1/\sqrt{5} \approx 0.447$.

- Tested against zero: $z = 1.5/0.447 \approx 3.35$, $\Phi(z) \approx 0.9996$.
- They admit trying about 20 variations. $\mathbb{E}[\max Z_{20}] \approx 1.90$, so $\text{SR}_0 \approx 1.90/\sqrt{5} \approx 0.85$. Then $z = (1.5 - 0.85)/0.447 \approx 1.45$ and $\Phi(z) \approx 0.93$.
- If the true count is closer to 200 (they didn't log the early exploration), $\mathbb{E}[\max Z_{200}] \approx 2.77$, $\text{SR}_0 \approx 1.24$, $z \approx 0.59$, $\Phi(z) \approx 0.72$.

The same Sharpe goes from "near certain" to "somewhat better than a coin flip" depending on how many trials sat behind it. This is why an allocator's first question is "how many things did you try?"

## Problems

**Problem 1.** A researcher tests 20 independent zero-edge strategies over 5 years. Given $\mathbb{E}[\max Z_{20}] \approx 1.90$, what is the expected best annual Sharpe? What would it be with 20 years of data?

**Problem 2.** You test 50 strategies and want at most a 5% chance of any false positive, using a one-sided Bonferroni correction. The one-sided z threshold at level $0.001$ is about 3.09. What annual Sharpe must a strategy show over 3 years to pass? Over 12 years?

**Problem 3.** A strategy shows a Sharpe of 1.2 over 4 years after 100 trials ($\mathbb{E}[\max Z_{100}] \approx 2.53$). Compute $\text{SR}_0$, the deflated z-score and the approximate probability that the true Sharpe exceeds the luck benchmark. (Use $\Phi(-0.13) \approx 0.45$.)

**Problem 4.** A team tests 300 variations of a trend-following rule that differ only in lookback (days 10 through 309). Explain why treating this as $N = 300$ independent trials overstates the multiple-testing penalty, and why treating it as $N = 1$ understates it.

**Problem 5.** A researcher's strategy fails on the holdout. They notice it failed because of one sector, exclude that sector, and rerun on the holdout: now it passes. What is wrong, and what should they do instead?

## Solutions

**Solution 1.** $\text{SR}_{\max} \approx 1.90/\sqrt{5} \approx 0.85$. With 20 years: $1.90/\sqrt{20} \approx 0.42$. Longer histories shrink the luck Sharpe with the square root of time.

**Solution 2.** Test level $0.05/50 = 0.001$, threshold $z \approx 3.09$. Since $z \approx \widehat{\text{SR}}\sqrt{T}$, the Sharpe needed is $3.09/\sqrt{T}$. Over 3 years: $3.09/1.732 \approx 1.78$. Over 12 years: $3.09/3.464 \approx 0.89$.

**Solution 3.** $\text{SR}_0 \approx 2.53/\sqrt{4} = 1.265$. Standard error $1/\sqrt{4} = 0.5$. $z = (1.2 - 1.265)/0.5 = -0.13$. Probability $\Phi(-0.13) \approx 0.45$. The strategy is *below* what the best of 100 noise strategies would typically show: there's no evidence of skill at all, despite a Sharpe of 1.2.

**Solution 4.** Neighbouring lookbacks (say 50 and 51 days) produce almost identical positions and returns, so their Sharpe estimates are highly correlated. The maximum of 300 highly correlated draws is much smaller than the maximum of 300 independent ones, so $N = 300$ over-penalises. But the lookbacks still span very different strategies (10 days versus 300 days behave differently), so the search did explore several genuinely distinct options: picking the best one still inflates the result, so $N = 1$ under-penalises. The right answer is an *effective* number of independent trials somewhere in between, which can be estimated by clustering the strategies' return series by correlation.

**Solution 5.** Looking at the holdout, diagnosing the failure and modifying the strategy in response uses the holdout for research. The second holdout test is contaminated: the modification was chosen because it fixes the holdout's specific failure, so passing proves nothing. Instead, they should record the holdout result as a failure. If they believe excluding the sector is justified for economic reasons, they must treat it as a new hypothesis, re-develop on the training data, and validate it on genuinely new data: a different market, a later period (paper trading), or a fresh holdout that hasn't been looked at.
