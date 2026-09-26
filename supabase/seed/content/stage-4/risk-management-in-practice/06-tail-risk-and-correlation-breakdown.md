---
title: "Tail Risk and Correlation Breakdown"
order: 6
est_minutes: 32
---

## Theory

Most risk models are calibrated on ordinary days, because most days are ordinary. But the losses that matter come from extraordinary days, and on those days two assumptions fail at the same time: returns are far more extreme than a normal distribution allows, and assets that normally move independently start moving together. This lesson quantifies both failures and explains what desks do about them. It builds on Expected Shortfall and Stress Testing, where you saw *how* to measure tails; here the focus is on *why* the tails are so much worse than models suggest.

### Step 1: What the normal distribution predicts

Suppose a stock index has daily volatility of 1% and daily returns are normal. A drop of 5% is then a 5-standard-deviation event. The probability of a normal variable falling below −5 standard deviations is about $2.87 \times 10^{-7}$. With 252 trading days a year, that is one such day every

$$\frac{1}{2.87 \times 10^{-7} \times 252} \approx 13{,}800 \text{ years}$$

Real stock indices have experienced multiple days of 5+ standard-deviation drops within a single decade, and at least one day in the late 1980s when a major index fell over 20% — more than 20 standard deviations. Under the normal model, that should essentially never happen in the lifetime of the universe. The model isn't slightly wrong in the tails; it is wrong by orders of magnitude.

### Step 2: Fat tails, measured

A distribution has **fat tails** (or is **leptokurtic**) if extreme values are more likely than under a normal distribution with the same variance. The standard summary is **kurtosis**, $E[(X - \mu)^4]/\sigma^4$, which equals 3 for a normal; daily equity returns typically show kurtosis well above that.

A convenient fat-tailed model is the **Student-t distribution** with $\nu$ degrees of freedom. Small $\nu$ means fatter tails; as $\nu \to \infty$ it becomes normal. With $\nu = 3$ and scaled to have variance 1, it looks very similar to a normal in the middle, but in the tails it is completely different: a move beyond 4 standard deviations is about 90 times more likely than under the normal (Example 1).

The practical consequence: fat tails matter *more* the further out you go. At the 99% level, the t-distribution's quantile is only modestly larger than the normal's; at 99.9% it is almost twice as large. A risk measure that looks deep into the tail — such as Expected Shortfall at 97.5% or 99% — is far more sensitive to the choice of distribution than a 95% VaR.

![Tail probability vs move size on a log scale: a Student-t with the same variance is 5, 97 and 5,650 times more likely at 3, 4 and 5 standard deviations](/diagrams/stage-4/risk-management-in-practice/06-normal-vs-fat-tails.svg)

### Step 3: Where fat tails come from

Three mechanisms you've already met produce fat tails:

1. **Volatility clustering** (Volatility Clustering and GARCH). Returns look roughly normal *given* today's volatility, but volatility itself varies. Mixing calm periods (small moves) with turbulent ones (large moves) produces a combined distribution with fat tails.
2. **Jumps** (Poisson Processes and Jumps). Earnings surprises, defaults, central bank announcements and currency peg breaks move prices in a single step.
3. **Feedback**. Losses trigger margin calls and stop-losses, which trigger forced selling, which causes more losses (Lessons 5 and 7). Markets amplify their own shocks.

### Step 4: Correlations rise in a crisis

The Diversification lesson ended with a warning: correlations are not constants. In normal markets, the average pairwise correlation between large stocks might be 0.2–0.3. In a sell-off, it jumps. Why?

- **A common factor dominates.** On a normal day, stock-specific news (earnings, products) drives most of each stock's move. In a crisis, one factor — fear, or the scramble for cash — drives everything, and idiosyncratic noise becomes a small part of each move.
- **Forced sellers sell what they can, not what they want.** A fund facing margin calls sells its most liquid holdings across all asset classes, pushing unrelated assets down together.
- **Hidden common exposures.** Assets that looked unrelated turn out to share an exposure, such as the credit cycle or risk appetite. A "diversified" book of high-yield bonds, emerging-market currencies and equities is, in a crisis, one bet on risk appetite.

The folk version, "correlations go to one in a crisis," exaggerates, but the direction is right, and it is exactly the direction that hurts.

### Step 5: Why full-sample estimates miss this

Suppose 95% of days are calm with correlation 0.2 and daily vol 1%, and 5% of days are crisis days with correlation 0.8 and daily vol 3%. The full-sample correlation is a blend, dominated by the calm days in number but boosted by the large crisis moves — Example 2 gets about 0.38. That number describes neither regime. A risk model using it overstates correlation on calm days and badly understates it on the days that matter.

Plug the regimes into a 50/50 two-asset portfolio. Calm: volatility $0.01\sqrt{0.5(1 + 0.2)} \approx 0.77\%$ a day. Crisis: $0.03\sqrt{0.5(1 + 0.8)} \approx 2.85\%$ a day — 3.7 times higher. The volatility tripled, and the loss of diversification added roughly another 22% on top.

### Step 6: Historical stress episodes, described generically

Risk managers keep a library of historical scenarios and re-run the current book through each one. The main archetypes:

- **Equity crash**: a one-day collapse of 20% or more in a major index, with implied vols tripling. Tests every short-volatility and long-equity position.
- **Credit crisis**: credit spreads widening several-fold over months, interbank lending freezing, and securities once treated as safe becoming unsellable. Tests credit, liquidity and funding all at once.
- **Leveraged convergence-trade unwind**: a sovereign default triggers a flight to the most liquid government bonds, and spreads that "should" converge instead widen sharply. A highly leveraged fund built on those trades loses most of its capital in weeks, forcing a coordinated rescue by its lenders.
- **Dash for cash**: in a sudden panic, investors sell everything, including assets that normally rise in a sell-off, like long-dated government bonds and gold. Traditional hedges fail for days.
- **Currency peg break**: a central bank abandons a fixed exchange rate and the currency moves 15–30% within minutes. Positions assumed to have near-zero volatility show enormous losses.

What they share: the moves were far outside the range of normal-day models, correlations changed, and liquidity disappeared at the same time.

### Step 7: What desks do about tail risk

- **Measure tails directly**: Expected Shortfall rather than VaR alone, and **stressed VaR** — VaR computed using data from the worst historical period rather than the recent past.
- **Stress correlations separately**: re-run risk with a crisis correlation matrix (for example, all equity correlations raised to 0.7–0.8) regardless of what recent data says.
- **Run historical and hypothetical scenarios** against the current book, with limits on the worst scenario loss.
- **Limit short optionality**: positions that earn steady small gains and occasionally lose big (short options, short credit protection, carry trades) get extra scrutiny and scenario limits.
- **Buy tail protection**: some funds hold out-of-the-money index puts or long-volatility positions as insurance, accepting a steady cost in calm markets.

## Examples

### Example 1: Normal versus fat-tailed frequencies

Draw a million samples from a standard normal and from a Student-t with 3 degrees of freedom rescaled to unit variance, and count extreme moves:

```python
import numpy as np

rng = np.random.default_rng(5)
n = 1_000_000
normal = rng.standard_normal(n)
nu = 3
student = rng.standard_t(nu, n) / np.sqrt(nu / (nu - 2))  # rescaled to variance 1

for k in [3, 4, 5]:
    print(f"|x|>{k}:  normal={np.mean(np.abs(normal) > k):.6f}  "
          f"t(3)={np.mean(np.abs(student) > k):.6f}")
```

```
|x|>3:  normal=0.002696  t(3)=0.014037
|x|>4:  normal=0.000067  t(3)=0.006226
|x|>5:  normal=0.000000  t(3)=0.003274
```

Both have variance 1. Beyond 3 standard deviations, the t-distribution produces about 5 times as many events; beyond 4, about 90 times; beyond 5, the normal produced none in a million draws (its true probability is about $5.7 \times 10^{-7}$) while the t produced over 3,000. The variance, which is all a normal-based model uses, does not distinguish them.

### Example 2: Correlation that depends on the regime

Simulate two assets over 5,000 days where 5% of days are crisis days with higher volatility and higher correlation:

```python
import numpy as np

rng = np.random.default_rng(8)
days = 5000
crisis = rng.random(days) < 0.05                   # 5% of days are "crisis" days
rho = np.where(crisis, 0.8, 0.2)
vol = np.where(crisis, 0.03, 0.01)
z_common = rng.standard_normal(days)
z_a, z_b = rng.standard_normal(days), rng.standard_normal(days)
a = vol * (np.sqrt(rho) * z_common + np.sqrt(1 - rho) * z_a)
b = vol * (np.sqrt(rho) * z_common + np.sqrt(1 - rho) * z_b)

print(f"full-sample corr = {np.corrcoef(a, b)[0, 1]:.2f}")
print(f"calm-day corr    = {np.corrcoef(a[~crisis], b[~crisis])[0, 1]:.2f}")
print(f"crisis-day corr  = {np.corrcoef(a[crisis], b[crisis])[0, 1]:.2f}")
```

```
full-sample corr = 0.38
calm-day corr    = 0.20
crisis-day corr  = 0.80
```

The full-sample correlation of 0.38 is what a naive risk model would use. On the crisis days, which produce the big losses, the true correlation is 0.80. Also note that the regime mixing on its own gives each asset fat tails, even though returns are normal within each regime — the mechanism from Step 3.

![Scatter of daily returns: a tight calm cloud with correlation 0.20 and scattered crisis days with correlation 0.80](/diagrams/stage-4/risk-management-in-practice/06-calm-vs-crisis-correlation.svg)

### Example 3: VaR under normal versus t tails

For a unit-variance return, compare quantiles of the normal with the rescaled t(3) (quantile of t(3) divided by $\sqrt{3}$):

| Level | Normal | Rescaled t(3) | Ratio |
|---|---|---|---|
| 99% | 2.326 | 2.622 | 1.13 |
| 99.9% | 3.090 | 5.897 | 1.91 |

At 99%, the fat-tailed VaR is only 13% bigger — easy to miss in a backtest. At 99.9%, it is nearly double. This is why a model that passes a 99% VaR backtest can still badly misjudge the rare events that threaten the firm.

## Problems

**Problem 1.** An index has daily volatility of 1%. Assuming normal returns, what is the probability of a daily loss larger than 4%? How often, in years, should it happen? (Use $P(Z < -4) \approx 3.17 \times 10^{-5}$ and 252 trading days a year.)

**Problem 2.** An equal-weighted portfolio holds 20 stocks, each with 30% annual volatility. Using the formula from the Diversification lesson, compute portfolio volatility when average correlation is 0.3 (calm) and 0.7 (crisis). Then recompute the crisis case if each stock's volatility also doubles to 60%.

**Problem 3.** A risk model estimates correlations using the past five years of daily data, a period that included no crisis. Explain why the model will likely understate losses in the next crisis, even if its estimates are statistically accurate for the data it saw.

**Problem 4.** A strategy sells out-of-the-money index puts. It has made money in 58 of the last 60 months with a Sharpe ratio above 2. Explain why its historical Sharpe ratio and 99% VaR are poor guides to its risk, and suggest two better risk measures for it.

**Problem 5.** Using the regime numbers from Step 5 (calm: vol 1%, correlation 0.2; crisis: vol 3%, correlation 0.8), compute the daily volatility of a portfolio that is long asset A and short asset B in equal amounts, in each regime. Is the long-short portfolio a better or worse hedge in a crisis?

## Solutions

**Solution 1.** A 4% loss is a −4 standard deviation move, probability about $3.17 \times 10^{-5}$ per day. Expected waiting time: $1/(3.17 \times 10^{-5}) \approx 31{,}550$ days, which is $31{,}550/252 \approx 125$ years. In reality, major indices have produced 4% down days several times in a single bad year.

**Solution 2.** With $\sigma^2 = 0.09$ and $N = 20$: the diversifiable part is $0.09/20 = 0.0045$. Calm: $0.0045 + 0.95(0.3)(0.09) = 0.0045 + 0.02565 = 0.03015$, so $\sigma_p \approx 0.1736$, about 17.4%. Crisis correlation: $0.0045 + 0.95(0.7)(0.09) = 0.06435$, so $\sigma_p \approx 0.2537$, about 25.4%. With volatility also doubled, every term scales by 4 and portfolio volatility doubles to about 50.7%. The portfolio's risk nearly triples from the calm case, partly from higher volatility and partly from lost diversification.

**Solution 3.** The estimates describe the regime they came from: calm-period correlations and volatilities. Crises have higher correlations, higher volatilities and fatter tails (Example 2). A model fit to calm data gives accurate numbers for calm days and too-low numbers for crisis days — and crisis days produce most of the large losses. Statistical accuracy on the sample is not the issue; the sample is unrepresentative of the tail. That is why desks add stressed VaR (calibrated to a crisis period) and correlation stress tests.

**Solution 4.** Selling puts earns a small premium most months and loses heavily in a crash. A 60-month sample without a crash only sees the premium, so the Sharpe ratio looks excellent and the measured volatility looks low. A 99% VaR from that data sees no losses of crash size either. The risk is concentrated in rare events that may simply be absent from the sample. Better measures: (a) a scenario loss — revalue the position after an index drop of 20% with implied vol tripling (using the grid approach of Lesson 4); (b) Expected Shortfall computed from a fat-tailed model or a stressed historical period; (c) the maximum loss relative to the premium earned — how many months of income one bad month wipes out.

**Solution 5.** For weights $+0.5$ and $-0.5$ with equal vols, variance is $0.25\sigma^2 + 0.25\sigma^2 - 2(0.25)\rho\sigma^2 = 0.5\sigma^2(1 - \rho)$. Calm: $0.01\sqrt{0.5 \times 0.8} \approx 0.0063$, about 0.63% a day. Crisis: $0.03\sqrt{0.5 \times 0.2} \approx 0.0095$, about 0.95% a day. The long-short book's volatility rises only about 50%, compared with 3.7 times for the long-only portfolio in Step 5, because higher correlation makes the two legs offset better. Correlation breakdown hurts long-only diversification but helps a hedge — as long as the hedge relationship itself holds up, which in real crises is not guaranteed (Lesson 5's crowding example is a case where it doesn't).
