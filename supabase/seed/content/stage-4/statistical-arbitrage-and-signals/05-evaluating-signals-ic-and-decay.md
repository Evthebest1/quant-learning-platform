---
title: "Evaluating Signals: IC and Decay"
order: 5
est_minutes: 35
---

## Theory

You have a clean, z-scored signal. Does it predict anything? A full backtest with costs and constraints (the Backtesting module) is the final word, but it bundles many choices together. Before that, desks measure a signal's raw predictive power directly with a small set of statistics: the **information coefficient**, its t-statistic, **quantile spreads**, and **decay**. These are fast, comparable across signals, and they answer the first question: is there anything here at all?

### Step 1: The information coefficient (IC)

On one date $t$, you have a signal value $z_{i,t}$ for each of $N$ stocks, and later you observe each stock's return over the next period, $r_{i,t+1}$. The **information coefficient** for that date is simply the cross-sectional correlation between the two:

$$\text{IC}_t = \operatorname{corr}_i\big(z_{i,t},\ r_{i,t+1}\big)$$

"Cross-sectional" means the correlation is computed across the $N$ stocks on that one date. So you get one IC per date — a time series of ICs. IC = +1 would mean the signal perfectly orders next period's returns; 0 means no relation; negative means the signal points the wrong way.

### Step 2: How big is a good IC?

Tiny. In liquid equity markets, a signal with an average IC of 0.02 to 0.05 is useful; above 0.10 is rare and deserves suspicion (look for a bug or look-ahead). An IC of 0.05 means the signal explains $0.05^2 = 0.0025$ — a quarter of one percent — of the cross-sectional variance of returns. The remaining 99.75% is noise. That is normal: remember from Lesson 1 that stat arb lives on tiny edges applied many times.

A useful benchmark: if the signal had *no* skill, each date's IC would still wobble around zero with standard deviation about $1/\sqrt{N}$. With $N = 500$ stocks that is about 0.045. So a single date's IC of 0.05 is meaningless; only the *average over many dates* can tell skill from luck.

### Step 3: Rank IC

The ordinary (Pearson) correlation can be dominated by a few extreme returns — a stock that jumps 80% on a takeover. The **rank IC** (Spearman correlation) replaces both signal and returns with their ranks before correlating, so it measures whether the *ordering* is right, and no single stock can dominate. Desks usually report both; if they differ a lot, a few outliers are driving the result.

For small $N$ without ties, the rank IC has a closed form: with $d_i$ the difference between stock $i$'s signal rank and return rank,

$$\rho_s = 1 - \frac{6\sum_i d_i^2}{N(N^2 - 1)}$$

### Step 4: Is the average IC real? The IC t-statistic

Given $T$ periods of ICs with mean $\overline{\text{IC}}$ and standard deviation $s_{\text{IC}}$, treat them as roughly independent draws and ask whether the mean is significantly above zero:

$$t = \frac{\overline{\text{IC}}}{s_{\text{IC}}}\sqrt{T}$$

The ratio $\overline{\text{IC}}/s_{\text{IC}}$ on its own is called the **IC information ratio** (ICIR): it is how consistently the signal works, per period.

Two important adjustments:

- **Overlapping returns.** If you compute 20-day forward returns every day, consecutive ICs share 19 days of the same returns and are heavily correlated. The formula above then overstates $t$ by a large factor. Use non-overlapping periods, or a correction for autocorrelation.
- **Multiple testing.** If you tried 50 signals and report the best, a t-stat of 2 is what luck alone tends to produce. Many practitioners demand $t > 3$ for a new signal, and more if many variants were tried (the Backtesting module covers this in depth).

### Step 5: From IC to Sharpe — the fundamental law

How does a small IC turn into a strategy? The **fundamental law of active management** (Grinold) gives the approximation

$$\text{IR} \approx \text{IC} \times \sqrt{\text{BR}}$$

where IR is the **information ratio** (annual active return divided by active risk; for a market-neutral book, essentially the Sharpe ratio) and BR is the **breadth**: the number of *independent* bets per year. It is Lesson 1's $\sqrt{N}$ result in new clothes: IC plays the role of per-bet edge, breadth the number of bets.

A number: IC = 0.05 on 500 stocks rebalanced monthly gives BR $= 500 \times 12 = 6000$, so IR $\approx 0.05 \times \sqrt{6000} \approx 3.9$. Real strategies built this way deliver far less, because (1) bets are *not* independent — stocks share sectors and factors, so the true breadth is much smaller than the count; (2) constraints (no shorting in some names, position limits) stop you from trading the signal fully — the extended law multiplies by a **transfer coefficient** $\text{TC} \le 1$; and (3) trading costs. Treat the law as a way to *compare* designs, not as a forecast.

What it tells you clearly: **breadth is as valuable as skill**. Doubling IC and quadrupling breadth have the same effect on IR.

### Step 6: Quantile spreads — look at the shape

A correlation is one number and can hide a lot. So also sort stocks into **quantiles** by signal each period (quintiles: five buckets of 20%), and compute each bucket's average next-period return. Then check:

- **Spread**: top minus bottom quintile (Q5 − Q1) — roughly the return of a simple long-short portfolio.
- **Monotonicity**: do returns rise steadily from Q1 to Q5? If only Q1 is different (say, a few distressed stocks crash), the "signal" is really an avoid-list for the short side, and should be used that way.

### Step 7: Decay — how long does the information last?

Compute the IC not only against next period's return, but against the return $h$ periods later:

$$\text{IC}(h) = \operatorname{corr}_i\big(z_{i,t},\ r_{i,t+1+h}\big), \quad h = 0, 1, 2, \dots$$

Plotting IC$(h)$ against $h$ is a **decay profile**. If IC falls roughly geometrically, $\text{IC}(h) \approx \text{IC}(0)\,\lambda^h$, the signal's **half-life** is $\ln 0.5/\ln\lambda$ — the same formula as for a mean-reverting spread.

Why this matters: a fast-decaying signal must be traded quickly (and so pays high costs); a slow one can be traded patiently. Reversal might decay in days; value in years. Lesson 7 turns this into a trading decision.

![IC decaying with lag: a fast signal with half-life 1 period and a slow one with half-life 6.6 periods](/diagrams/stage-4/statistical-arbitrage-and-signals/05-ic-decay-profile.svg)

## Examples

### Example 1: Measuring IC on simulated data

500 stocks, 120 months. We build next-month returns so that the true correlation with the signal is 0.05, then measure what an analyst would see.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(11)
T, N, true_ic = 120, 500, 0.05                 # 10 years of monthly data, 500 stocks
signal = rng.normal(size=(T, N))
noise = rng.normal(size=(T, N))
fwd_ret = 0.08 * (true_ic * signal + np.sqrt(1 - true_ic**2) * noise)  # next-month returns

sig = pd.DataFrame(signal)
ret = pd.DataFrame(fwd_ret)
ic = sig.corrwith(ret, axis=1)                                  # Pearson IC per month
rank_ic = sig.rank(axis=1).corrwith(ret.rank(axis=1), axis=1)   # Spearman (rank) IC

t_stat = ic.mean() / ic.std() * np.sqrt(T)
print(f"mean IC      = {ic.mean():.4f}")
print(f"mean rank IC = {rank_ic.mean():.4f}")
print(f"IC std       = {ic.std():.4f}")
print(f"IC t-stat    = {t_stat:.2f}")
print(f"months with IC > 0: {(ic > 0).mean():.0%}")

# quintile spread: average next-month return of top 20% minus bottom 20% by signal
q = sig.rank(axis=1, pct=True)
top = ret[q > 0.8].mean(axis=1)
bot = ret[q <= 0.2].mean(axis=1)
print(f"avg monthly Q5 - Q1 spread = {(top - bot).mean():.4f}")
```

```
mean IC      = 0.0421
mean rank IC = 0.0394
IC std       = 0.0445
IC t-stat    = 10.36
months with IC > 0: 82%
avg monthly Q5 - Q1 spread = 0.0100
```

Read it line by line. The measured mean IC, 0.042, is below the true 0.05: with 120 months the standard error of the mean is $0.0445/\sqrt{120} \approx 0.004$, so this is about two standard errors of bad luck — even ten years of data pins down an IC only roughly. The IC's standard deviation, 0.0445, matches the no-skill benchmark $1/\sqrt{500} \approx 0.0447$: at this skill level, each month's IC is almost pure noise, and the signal still *loses* in 18% of months. The t-stat of 10.4 is huge because we tested only one signal on clean simulated data; real signals rarely look this good. Finally, the long-short quintile spread earns 1.00% a month.

Check the fundamental law: monthly ICIR $= 0.0421/0.0445 \approx 0.946$, annualized $\times\sqrt{12} \approx 3.28$; and $\text{IC}\sqrt{\text{BR}} = 0.0421 \times \sqrt{6000} \approx 3.26$. They agree — here the bets really are independent, which is exactly what real markets don't give you.

![120 monthly IC bars around a mean of 0.042, negative in 18% of months](/diagrams/stage-4/statistical-arbitrage-and-signals/05-monthly-ic-series.svg)

### Example 2: Skill vs breadth

Manager A picks among 20 stocks and rebalances quarterly with IC = 0.10. Manager B trades 2,000 stocks monthly with IC = 0.02.

- A: BR $= 20 \times 4 = 80$, IR $\approx 0.10 \times \sqrt{80} \approx 0.89$.
- B: BR $= 2000 \times 12 = 24000$, IR $\approx 0.02 \times \sqrt{24000} \approx 3.10$.

B's per-stock skill is five times weaker, but its breadth is 300 times larger. This is the business logic of systematic stat arb in one calculation (with the caveat that B's 24,000 bets are far from independent in reality).

### Example 3: IC t-stat by hand

A signal has monthly mean IC 0.03, IC standard deviation 0.10, over 60 months. ICIR $= 0.3$ per month, and $t = 0.3 \times \sqrt{60} \approx 0.3 \times 7.746 \approx 2.32$. Annualized ICIR is about $0.3 \times \sqrt{12} \approx 1.04$. Significant at the usual 5% level if this was the only signal tested; not convincing if it was the best of dozens.

## Problems

**Problem 1.** Five stocks have signal values A: 1.2, B: −0.3, C: 0.5, D: −1.0, E: 0.1, and next-period returns A: 2%, B: −1%, C: −0.5%, D: 0.5%, E: 1%. Compute the rank IC.

**Problem 2.** A signal's monthly ICs over 48 months have mean 0.025 and standard deviation 0.08. Compute the ICIR and t-statistic. Would you trade it if it were the best of 50 signals you tested?

**Problem 3.** Your signal has IC = 0.04. Using the fundamental law, how much breadth do you need for an IR of 1.5? If your universe is 300 stocks, roughly how often must you rebalance (assuming independent bets)?

**Problem 4.** On one date, with $N = 1000$ stocks, your signal's IC is 0.05. How many standard deviations is that from zero under the no-skill hypothesis? What can you conclude?

**Problem 5.** A signal's average monthly quintile returns (Q1 lowest signal to Q5 highest) are 0.2%, 0.9%, 0.1%, 0.8%, 1.0%. Compute the Q5 − Q1 spread and comment on what the pattern suggests.

**Problem 6.** A signal's IC against next month's return is 0.05, against the month after 0.03, and against the month after that 0.018. Assuming geometric decay, what is the decay factor per month and the half-life?

## Solutions

**Solution 1.** Signal ranks (1 = lowest): D 1, B 2, E 3, C 4, A 5. Return ranks: B 1 (−1%), C 2 (−0.5%), D 3 (0.5%), E 4 (1%), A 5 (2%). Differences $d$ (signal rank minus return rank): A $0$, B $1$, C $2$, D $-2$, E $-1$. Sum of squares: $0 + 1 + 4 + 4 + 1 = 10$. Rank IC $= 1 - 6 \times 10/(5 \times 24) = 1 - 60/120 = 0.5$.

**Solution 2.** ICIR $= 0.025/0.08 = 0.3125$. $t = 0.3125 \times \sqrt{48} \approx 0.3125 \times 6.928 \approx 2.17$. On its own that clears the 1.96 bar at 5%. As the best of 50, it does not: among 50 useless signals you would expect roughly 2 or 3 to show $|t| > 1.96$ by chance, so the best of 50 having $t \approx 2.2$ is exactly what luck produces. You'd want $t$ well above 3, or confirmation on new data.

**Solution 3.** $1.5 = 0.04\sqrt{\text{BR}}$ gives $\sqrt{\text{BR}} = 37.5$, so $\text{BR} \approx 1406$ independent bets a year. With 300 stocks, that needs about $1406/300 \approx 4.7$ rebalances a year of fully independent bets — quarterly (1,200) is not quite enough, monthly (3,600) is plenty. In reality bets are correlated, so you'd want considerably more than this minimum.

**Solution 4.** The no-skill standard deviation is $1/\sqrt{1000} \approx 0.0316$, so 0.05 is about $0.05/0.0316 \approx 1.6$ standard deviations: not significant. One date tells you almost nothing; you need the average over many dates.

**Solution 5.** Q5 − Q1 $= 1.0\% - 0.2\% = 0.8\%$ per month, which looks attractive. But the pattern is not monotone: Q2 (0.9%) beats Q4 (0.8%) and Q3 is the worst (0.1%). The middle buckets jump around, suggesting that most of the apparent spread is noise, or that the signal only has information at one extreme. Before trading, check its t-stat, check a longer sample, and look at whether the effect is concentrated in Q1 (avoid-list) or Q5.

**Solution 6.** Ratios: $0.03/0.05 = 0.6$ and $0.018/0.03 = 0.6$, so $\lambda = 0.6$ per month. Half-life $= \ln 0.5/\ln 0.6 = -0.6931/-0.5108 \approx 1.36$ months. The signal's information is mostly gone after three or four months, so it should be rebalanced at least monthly.
