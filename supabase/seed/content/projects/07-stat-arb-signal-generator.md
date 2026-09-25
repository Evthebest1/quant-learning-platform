---
title: "Stat-Arb Signal Generator"
slug: "stat-arb-signal-generator"
order: 7
description: "Build a small factor-signal research pipeline: construct z-scored value and momentum characteristics, then test them with the information coefficient, quantile spreads, turnover and decay."
tools_tags: ["numpy", "pandas", "scipy", "information-coefficient", "factor-construction", "signal-decay"]
milestones:
  - "Build a static value characteristic and a dynamic momentum characteristic on a synthetic stock panel and z-score both cross-sectionally"
  - "Combine them into a single composite signal, re-standardized each day"
  - "Compute the information coefficient (Pearson and rank) for value, momentum and the composite"
  - "Check each signal's IC t-statistic against the no-skill benchmark of 1/sqrt(N)"
  - "Build quintile portfolios on the composite and confirm the Q5-Q1 spread is roughly monotone"
  - "Measure each signal's IC decay profile across a few forward horizons"
  - "Measure daily turnover from each signal's z-score and check it against the sqrt(2(1-rho)) approximation"
  - "Compare the fast (momentum) and slow (value) signal on IC, decay and turnover, and explain the trade-off"
---

## Goal

Every stat-arb desk runs the same pipeline before a single dollar trades: turn a raw characteristic into a clean, comparable signal, then measure — honestly, before costs — whether it actually predicts returns. In this project you build both halves on synthetic data where you control the truth: a **value**-style characteristic that is static and a **momentum**-style characteristic that decays, combined into one composite signal, then tested with the four standard diagnostics a desk uses to triage a new signal: information coefficient (IC), quantile spreads, decay, and turnover.

Because you generate the data yourself with known "true" predictive power baked in, you can check your pipeline against a known answer at every step, the same way the options pricer project checks against Black-Scholes. This also lets you reproduce, on your own numbers, the two central lessons of stat arb: a small IC is normal (0.02-0.05, not 0.5), and combining weakly-correlated signals raises the combined IC above either signal alone.

Background lessons: "Building and Normalizing Signals", "Classic Factor Signals", "Evaluating Signals: IC and Decay", "Combining Signals", "Turnover and Signal Decay" and "From Signal to Portfolio" in the Statistical Arbitrage & Signals module (Stage 4); "Regression I: Simple Linear Regression" and "Correlation vs. Causation in Markets" in Statistics & Inference (Stage 1); "The Ornstein-Uhlenbeck Process" (for AR(1) persistence) in Stochastic Processes (Stage 3).

## Requirements

Use `np.random.default_rng(7)` throughout, a universe of $N = 200$ stocks and $T = 500$ trading days, unless stated otherwise.

1. **Value characteristic.** Draw `value_raw = rng.normal(size=N)` once and z-score it (`value_z`, mean 0, std 1 across the 200 stocks). It does not change over time — a real value characteristic (book-to-price, say) moves slowly enough to treat as static over a 500-day window.
2. **Momentum characteristic.** Build `mom` as a per-stock AR(1) process with $\phi = 0.5^{1/5}$ (a 5-day half-life): `mom[0] = rng.normal(size=N)`, then `mom[t] = phi*mom[t-1] + sqrt(1-phi**2)*rng.normal(size=N)` for $t = 1, \ldots, T-1$. Z-score every row cross-sectionally to get `mom_z`.
   - Sanity check: the measured average lag-1 cross-sectional autocorrelation of `mom_z` should be close to $\phi \approx 0.8706$ (within about 0.02).
3. **Forward returns.** Generate `fwd_ret[t,i] = 0.02 * (0.04*value_z[i] + 0.03*mom_z[t,i] + sqrt(1 - 0.04**2 - 0.03**2)*eps[t,i])` with `eps = rng.normal(size=(T,N))`, so value has a true IC of about 0.04 and momentum a true IC of about 0.03.
   - Sanity check: the measured mean IC (Pearson, `sig.corrwith(ret, axis=1)`, averaged over the 500 days) should be about 0.042 for value and about 0.032 for momentum.
4. **Composite signal.** Average `value_z` and `mom_z` with equal weight each day, then re-z-score cross-sectionally.
   - Sanity check: the composite's mean IC should be about 0.052 — *higher* than either component alone. This is the diversification benefit from Combining Signals: value and momentum are close to uncorrelated day to day, so blending them adds information rather than just averaging it away.
5. **IC t-statistic.** For each of the three signals compute $t = \overline{\text{IC}}/s_{\text{IC}} \times \sqrt{T}$. All three should be large (roughly 13, 10 and 17 for value, momentum and composite) because this is clean simulated data with only one signal tested — flag in a comment that real desks demand $t > 3$ precisely because real signals never look this clean.
6. **Quintile spread.** Rank stocks into quintiles by the composite signal each day (`pct=True` ranks), and compute the average next-day return of the top quintile minus the bottom quintile.
   - Sanity check: the average daily Q5-Q1 spread should be about 0.003 (0.3% per day). Also print the five quintile means and confirm they are roughly increasing from Q1 to Q5 (monotonicity).
7. **Decay.** For $h = 0, 1, 2, 3$, compute $\text{IC}(h) = \text{corr}_i(z_{i,t}, r_{i,t+h})$ for value and momentum (align `sig.iloc[:T-h]` against `ret.iloc[h:]`).
   - Sanity check: value's IC should stay roughly flat near 0.042 at every $h$ (a static characteristic does not decay). Momentum's IC should fall roughly geometrically, from about 0.032 at $h=0$ toward about 0.019 by $h=3$, with a ratio between consecutive values near $\phi \approx 0.87$.
8. **Turnover.** With weights proportional to each signal's z-score, scaled so the gross book sums to 1 each day, compute average daily turnover $\text{TO} = \sum_i |w_{i,t} - w_{i,t-1}|$.
   - Sanity check: value's turnover should be essentially 0 (the signal never changes). Momentum's should be about 0.50 per day, close to the Turnover and Signal Decay formula $\sqrt{2(1-\phi)} \approx 0.509$. The composite's should be about 0.35 — lower than momentum alone, because half its weight sits on the non-trading value component.
9. **Fast vs. slow.** Using the fundamental law $\text{IR} \approx \text{IC}\sqrt{\text{BR}}$ with breadth $\text{BR} = N \times 252$ (naively treating every stock-day as an independent bet), compute the implied IR for value and momentum, and separately compute each signal's break-even trading cost $c^* = \alpha_{\text{gross}}/\text{TO}$ using $\alpha_{\text{gross}} \approx \text{IC} \times 0.02$ (typical daily return scale from Step 3) as a rough proxy for gross alpha per day. Comment on which signal can tolerate higher trading costs.
10. A final notebook cell runs every check above as `assert` statements (with a reasonable tolerance, e.g. $\pm 15\%$ on the stochastic sanity-check numbers) and prints "all checks passed".

## Suggested approach

1. **Build the panel first.** Write the value and momentum construction as their own functions so you can re-run with a different seed later and see the numbers move. Print the autocorrelation check from requirement 2 before doing anything else — if it's wrong, everything downstream is wrong too.
2. **IC as one function.** Write `ic_stats(signal_df, ret_df)` returning mean IC, mean rank IC, IC std and t-stat, using `pandas.DataFrame.corrwith(axis=1)` the way the IC and Decay lesson does. Reuse it for value, momentum and the composite.
3. **Quintiles.** `signal_df.rank(axis=1, pct=True)` gives a 0-1 rank per stock per day; bucket at 0.2 intervals and take `ret_df[mask].mean(axis=1)`.
4. **Decay.** This is the same `ic_stats` function, just called on shifted slices of the return DataFrame. Don't regenerate data for each horizon — reuse the same `fwd_ret` panel.
5. **Turnover.** Normalize each day's z-scores by the sum of absolute values (`sig.div(sig.abs().sum(axis=1), axis=0)`), then `w.diff().abs().sum(axis=1).mean()`.
6. **Compare and write up.** Put value, momentum and composite side by side in one small results table (mean IC, IC t-stat, turnover, break-even cost) and write two sentences on what each number tells you about how to trade that signal.
7. **Test cell.** Collect every check into one cell of asserts, with a tolerance band since this is a stochastic simulation.

## Stretch goals

- Add a third, faster characteristic (1-day AR(1) with a 1-day half-life, mimicking short-term reversal) and show its turnover is far higher relative to its IC — a much lower break-even cost than momentum.
- Rebalance the momentum signal only every 5 and 10 days (rather than daily) and reproduce the per-day turnover reduction from the Turnover and Signal Decay lesson.
- Replace the naive equal-weight composite with an IC-weighted combination (weight each signal by its own IC, per Combining Signals) and check whether the combined IC improves further.
- Build a proper market-neutral long-short portfolio from the composite (equal dollars long and short, e.g. top vs. bottom quintile) and compute its realized daily Sharpe ratio.

## Tools & libraries

- `numpy` for the panel simulation and the AR(1) recursion.
- `pandas` for `corrwith`, `rank` and all the cross-sectional bookkeeping.
- `scipy.stats` only if you want a closed-form p-value on the IC t-statistic (optional; the t-statistic formula above is enough).

## Resources & data

No external data is needed: the whole point of this project is that you know the ground truth, so you can check your pipeline against it before ever pointing it at real prices. The Statistical Arbitrage & Signals module lessons contain every formula used here, with worked numbers you can reuse as unit tests.

## Starter code

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
N, T = 200, 500
ic_v, ic_m = 0.04, 0.03
phi = 0.5 ** (1 / 5)   # 5-day half-life for the momentum characteristic

value_raw = rng.normal(size=N)
value_z = (value_raw - value_raw.mean()) / value_raw.std()

mom = np.zeros((T, N))
mom[0] = rng.normal(size=N)
for t in range(1, T):
    mom[t] = phi * mom[t - 1] + np.sqrt(1 - phi**2) * rng.normal(size=N)
mom_z = (mom - mom.mean(axis=1, keepdims=True)) / mom.std(axis=1, keepdims=True)

eps = rng.normal(size=(T, N))
fwd_ret = 0.02 * (ic_v * value_z[None, :] + ic_m * mom_z
                   + np.sqrt(1 - ic_v**2 - ic_m**2) * eps)

ret = pd.DataFrame(fwd_ret)
value_df = pd.DataFrame(np.tile(value_z, (T, 1)))
mom_df = pd.DataFrame(mom_z)

def zscore_rows(arr):
    return (arr - arr.mean(axis=1, keepdims=True)) / arr.std(axis=1, keepdims=True)

def composite_signal(value_z, mom_z, T):
    # TODO: 0.5*value_z + 0.5*mom_z each day, then zscore_rows(...)
    raise NotImplementedError

def ic_stats(sig_df, ret_df):
    """Return (mean_ic, mean_rank_ic, ic_std, t_stat)."""
    # TODO: sig_df.corrwith(ret_df, axis=1) for Pearson IC,
    # sig_df.rank(axis=1).corrwith(ret_df.rank(axis=1), axis=1) for rank IC
    raise NotImplementedError

def quintile_spread(sig_df, ret_df):
    """Return (q1..q5 mean returns, Q5-Q1 spread) averaged over all days."""
    q = sig_df.rank(axis=1, pct=True)
    # TODO: bucket at 0.2 intervals, average ret_df[mask].mean(axis=1) per bucket
    raise NotImplementedError

def daily_turnover(sig_df):
    w = sig_df.div(sig_df.abs().sum(axis=1), axis=0)
    return w.diff().abs().sum(axis=1).mean()

print("value IC (expect ~0.042):", value_df.corrwith(ret, axis=1).mean())
print("momentum turnover/day (expect ~0.50):", daily_turnover(mom_df))
print("value turnover/day (expect ~0.0):", daily_turnover(value_df))
```
