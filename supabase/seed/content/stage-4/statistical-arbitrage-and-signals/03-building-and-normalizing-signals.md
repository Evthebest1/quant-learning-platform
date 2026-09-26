---
title: "Building and Normalizing Signals"
order: 3
est_minutes: 30
---

## Theory

A pair gives you one spread to trade. Most stat-arb books instead trade hundreds or thousands of stocks at once, ranked by a **signal**. Before a signal can be tested, combined with others, or turned into positions, it must be cleaned and put on a common scale. This step sounds like housekeeping, but a surprising share of real-world signal bugs live here: one outlier dominating a portfolio, a signal secretly using tomorrow's data, a sign flipped the wrong way. This lesson is the checklist.

### Step 1: What a signal is

A **signal** (also called an **alpha**, **score** or **factor**) is a number assigned to each asset on each date, designed so that higher numbers predict higher future returns *relative to other assets*. Examples: a stock's earnings divided by its price, its return over the past year, the z-score of a pair spread.

Raw signals come in wildly different units. Earnings yield is a fraction like 0.06; past-year return might be 0.35; analyst revisions might be a count like 3. You cannot add them, compare them, or decide how much to trade on them until they are on the same scale.

**Sign convention.** Always orient a signal so that *higher means buy*. If low price-to-earnings means cheap, use earnings-to-price instead (or minus P/E). A signal with the wrong sign is the single most common bug in a new strategy.

### Step 2: Cross-sectional vs time-series

There are two ways to ask "is this number high?".

- **Cross-sectional**: compare each asset with *the other assets on the same date*. "Of the 500 stocks today, which are cheapest?" The output always has winners and losers, which makes it natural for **long-short, market-neutral** books: buy the top, short the bottom.
- **Time-series**: compare each asset with *its own past*. "Is gold's carry high relative to gold's history?" The output can say "everything is attractive today" or "nothing is". This is natural for **directional** strategies in futures, currencies and macro, where each asset is traded long or short on its own merits.

Same raw data, different questions, different portfolios. Everything below applies to both; only the "comparison set" changes.

### Step 3: The z-score

The standard way to put a signal on a common scale is the **z-score**: subtract the mean and divide by the standard deviation. Cross-sectionally, on date $t$ with raw values $x_{1,t},\dots,x_{N,t}$:

$$z_{i,t} = \frac{x_{i,t} - \bar{x}_t}{s_t}$$

where $\bar{x}_t$ and $s_t$ are the mean and standard deviation across the $N$ assets on that date. After this, every signal has mean 0 and standard deviation 1 on every date, whatever its original units. A z-score of +1.5 always means "1.5 standard deviations more attractive than average".

For a time-series z-score, $\bar{x}$ and $s$ come from the asset's own trailing history (say, the last 36 months) — and crucially, *only* past data.

### Step 4: Outliers wreck z-scores

Suppose eight stocks have raw signal values 0.8, 1.1, −0.4, 0.2, **9.5**, −1.3, 0.5, −0.9. That 9.5 might be a data error, or a genuine but extreme case (a company whose earnings jumped because it sold a division). Either way, it drags the mean up to 1.19 and inflates the standard deviation to about 3.46. The result: the outlier gets z = 2.40, and *all seven other stocks get negative z-scores*, squashed into a narrow band. A portfolio built on this would be mostly one big long position plus seven similar-sized shorts. The signal's ordering information among the other seven is almost gone.

Two standard fixes follow.

### Step 5: Winsorizing

**Winsorizing** means clipping extreme values to a cap instead of deleting them. The cap can be a percentile (e.g. the 1st and 99th percentiles of that day's cross-section), or a robust distance from the centre. A robust choice uses the **median** and the **median absolute deviation** (MAD), since neither is moved by one outlier:

$$\text{MAD} = \operatorname{median}_i\,|x_i - \operatorname{median}(x)|$$

For normally distributed data, $1.4826 \times \text{MAD}$ estimates the standard deviation, so "clip at median ± 3 robust standard deviations" means

$$x_i^{\text{w}} = \min\big(\max(x_i,\ m - 3 \cdot 1.4826\,\text{MAD}),\ m + 3 \cdot 1.4826\,\text{MAD}\big)$$

with $m$ the median. Then z-score the winsorized values. You keep the information that the outlier is *high*, without letting it decide *how* high the whole portfolio's bet is.

### Step 6: Ranks

The bluntest and most robust fix is to throw away magnitudes entirely and keep only the **ordering**. Rank the $N$ assets from 1 (lowest) to $N$ (highest), then rescale ranks to mean 0 and standard deviation 1. Outliers now have no special influence: the most extreme stock simply gets the top rank.

A popular variant **Gaussianizes** the ranks: map rank $r$ to $\Phi^{-1}\!\big((r - 0.5)/N\big)$, where $\Phi^{-1}$ is the inverse standard normal CDF. This gives bell-shaped scores whose extremes are larger than the middle, like a z-score of well-behaved data.

The trade-off: ranks discard real information when the magnitude matters. A stock that is *far* cheaper than the rest gets the same score as one that is barely cheaper. Desks commonly winsorize first and z-score second, and use ranks for signals known to be noisy or heavy-tailed.

### Step 7: Point-in-time data and missing values

Two more rules that separate real signals from backtest fiction:

- **Point-in-time data.** A company's fourth-quarter earnings are not known on December 31; they are published weeks later, and often revised after that. A signal on date $t$ may only use data *as it was known on date* $t$. Using the quarter-end date or the revised number is **look-ahead bias**, and it can make a worthless signal look brilliant.
- **Missing values.** If a stock has no data for a signal, the usual choice is to set its z-score to 0 (neutral: no bet) rather than drop the stock from the universe, which would silently change the portfolio for other signals.

### Step 8: The standard pipeline

Put together, a desk's signal pipeline on each date is: compute raw values from point-in-time data → orient (higher = buy) → winsorize → z-score (or rank) → fill missing with 0. Everything after this — evaluation (Lesson 5), combination (Lesson 6), neutralization (Lesson 8) — assumes this has been done.

## Examples

### Example 1: Raw z vs winsorized z vs rank

The eight-stock example from Step 4, handled three ways.

```python
import numpy as np
import pandas as pd

raw = pd.Series([0.8, 1.1, -0.4, 0.2, 9.5, -1.3, 0.5, -0.9],
                index=list("ABCDEFGH"), name="raw")

def zscore(s):
    return (s - s.mean()) / s.std()

# robust winsorizing: clip at median +/- 3 robust standard deviations
med = raw.median()
mad = 1.4826 * (raw - med).abs().median()        # MAD scaled to match a std dev
wins = raw.clip(med - 3 * mad, med + 3 * mad)
rank = raw.rank()                                # 1 = lowest
rank_score = (rank - rank.mean()) / rank.std()   # ranks rescaled to z-like units

print(f"median = {med:.2f}, robust sd = {mad:.2f}, cap = {med + 3 * mad:.2f}")
out = pd.DataFrame({"raw": raw, "z_raw": zscore(raw),
                    "z_winsor": zscore(wins), "z_rank": rank_score})
print(out.round(2))
```

```
median = 0.35, robust sd = 1.11, cap = 3.69
   raw  z_raw  z_winsor  z_rank
A  0.8  -0.11      0.22    0.61
B  1.1  -0.03      0.41    1.02
C -0.4  -0.46     -0.56   -0.61
D  0.2  -0.29     -0.17   -0.20
E  9.5   2.40      2.09    1.43
F -1.3  -0.72     -1.14   -1.43
G  0.5  -0.20      0.03    0.20
H -0.9  -0.60     -0.88   -1.02
```

In the raw z column, A, B and G — which have *above-median* raw values — all get negative scores; the portfolio would short them. After winsorizing, E is capped at 3.69, and A, B, G flip to positive, matching their true position in the ordering. The rank column spreads everyone evenly: E is still top, but no longer dominant.

![Raw z-scores, winsorized z-scores and ranks for nine stocks: one outlier drags the raw scores of above-median stocks below zero](/diagrams/stage-4/statistical-arbitrage-and-signals/03-outlier-raw-vs-winsor-vs-rank.svg)

### Example 2: A cross-sectional z-score by hand

Five stocks have earnings yields (in percent) 12, 15, 9, 20, 14. The mean is $70/5 = 14$. Deviations: $-2, 1, -5, 6, 0$. Squared: $4, 1, 25, 36, 0$, summing to 66. Sample variance $66/4 = 16.5$, standard deviation $\sqrt{16.5} \approx 4.062$. z-scores:

$$-0.49,\quad 0.25,\quad -1.23,\quad 1.48,\quad 0.00$$

The 20% earnings-yield stock is the cheapest, at 1.48 standard deviations above average; the 9% stock is the most expensive.

### Example 3: Time-series z and Gaussianized ranks

**Time-series.** A commodity's annualized carry (the return from holding the futures if the spot price does not move — Lesson 4) is 3% today. Over the past 36 months its carry averaged 1% with standard deviation 1.5%. Its time-series z-score is $(3 - 1)/1.5 \approx 1.33$: unusually attractive *relative to its own history*, a buy signal for a directional strategy.

**Gaussianized rank.** In a universe of $N = 5$, the stock ranked 4th gets $\Phi^{-1}((4 - 0.5)/5) = \Phi^{-1}(0.7) \approx 0.524$. The top stock gets $\Phi^{-1}(0.9) \approx 1.282$, the middle one $\Phi^{-1}(0.5) = 0$.

## Problems

**Problem 1.** Four stocks have raw signal values 2, 4, 6, 8. Compute their cross-sectional z-scores using the sample standard deviation.

**Problem 2.** Raw values are 1, 2, 3, 4, 50. Compute the median, the MAD, and the robust standard deviation $1.4826 \times \text{MAD}$. Winsorize at median ± 3 robust standard deviations. What value does 50 become?

**Problem 3.** In a universe of $N = 10$ stocks, compute the Gaussianized rank score for the top-ranked and bottom-ranked stocks.

**Problem 4.** For each strategy, say whether a cross-sectional or a time-series z-score is more natural, and why: (a) a market-neutral book choosing longs and shorts among 1,000 US stocks; (b) deciding whether to be long or short crude-oil futures this month.

**Problem 5.** A junior analyst uses the price-to-earnings ratio P/E as a value signal, buying low P/E stocks. Two stocks have P/E of 8 and −25 (the second has negative earnings). Explain what goes wrong and propose a better raw signal.

**Problem 6.** Companies report quarterly earnings about 30 to 45 days after the quarter ends. A backtest computes an earnings-based signal on March 31 using first-quarter earnings. What is the bias, and how do you fix it?

## Solutions

**Solution 1.** Mean $= 5$. Deviations $-3, -1, 1, 3$; squares sum to $9 + 1 + 1 + 9 = 20$. Sample variance $20/3 \approx 6.667$, standard deviation $\approx 2.582$. z-scores: $-3/2.582 \approx -1.162$, $-0.387$, $0.387$, $1.162$.

**Solution 2.** Median $= 3$. Absolute deviations: $2, 1, 0, 1, 47$; sorted $0, 1, 1, 2, 47$, so MAD $= 1$. Robust standard deviation $= 1.4826$. Bounds: $3 \pm 3 \times 1.4826 = 3 \pm 4.448$, i.e. $[-1.448,\ 7.448]$. The value 50 becomes 7.448; the others are inside the bounds and unchanged.

**Solution 3.** Top: $\Phi^{-1}((10 - 0.5)/10) = \Phi^{-1}(0.95) \approx 1.645$. Bottom: $\Phi^{-1}(0.5/10) = \Phi^{-1}(0.05) \approx -1.645$.

**Solution 4.** (a) Cross-sectional. The book must be long some stocks and short others in equal measure; it only needs to know which stocks are more attractive *than each other* today, and a cross-sectional score delivers exactly that, with market-wide moves removed. (b) Time-series. There is one asset, so there is no cross-section to compare against; the question is whether oil's signal is high or low relative to its own history, which decides long vs short.

**Solution 5.** P/E is not monotone in "cheapness" once earnings can be zero or negative. As earnings approach zero from above, P/E explodes towards $+\infty$ (looking very expensive); just below zero it jumps to $-\infty$. The −25 stock has the *lowest* P/E, so the analyst's rule ranks a loss-making company as the cheapest stock in the universe. Use earnings yield E/P instead: it is continuous as earnings pass through zero, the 8-P/E stock has E/P $= 0.125$, and the loss-maker has E/P $= -0.04$, correctly ranked as expensive (or treat negative-earnings stocks separately).

**Solution 6.** Look-ahead bias: on March 31 the first-quarter earnings have not been published; they appear in April or May. The backtest trades on information nobody had. Fix: use a point-in-time database that stamps each number with the date it became public (and stores the originally reported value, not later revisions), and let the signal use a number only from its publication date onward — in practice, typically adding a lag of at least the reporting delay.
