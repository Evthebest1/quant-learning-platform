---
title: "Trading Journal Analyzer"
slug: "trading-journal-analyzer"
order: 9
description: "Ingest a trade log, compute the core performance stats, and detect behavioral patterns like revenge trading and holding losers too long."
tools_tags: ["pandas", "numpy", "scipy", "performance-metrics", "behavioral-finance", "drawdown"]
milestones:
  - "Ingest a synthetic trade log into a clean DataFrame with derived PnL, holding-time and inter-trade-gap columns"
  - "Compute win rate, payoff ratio, expectancy and the cumulative equity curve"
  - "Compute maximum drawdown and a one-sample t-test on mean trade PnL"
  - "Detect the disposition effect: test whether losers are held longer than winners"
  - "Detect revenge trading: test for position-size inflation immediately after a loss"
  - "Detect revenge trading: test for faster re-entry immediately after a loss"
  - "Flag individual revenge trades and report what share of post-loss trades qualify"
  - "Build an equity-curve/drawdown chart, a PnL histogram split by outcome, and a behavioral-flags summary table"
---

## Goal

A trading journal is only useful if you compute the same numbers a fund's risk desk would compute on a trader's book: win rate, payoff ratio, expectancy, drawdown, and whether the mean result is even statistically different from zero. This project builds that analysis, then goes further into something a desk cares about just as much — *how* a trader traded, not just the P&L. Two specific, well-documented biases get their own detector: the **disposition effect** (holding losing trades longer than winning ones, hoping they come back) and **revenge trading** (increasing size and trading faster immediately after a loss, chasing it back).

Because you generate the synthetic journal yourself with both biases deliberately built in at a known strength, you can verify your detectors actually detect something before ever pointing them at a real journal — the same "build the answer, then recover it" pattern as the other projects in this stage.

Background lessons: "Sharpe Ratio and Performance Metrics" in Portfolio Theory & Risk (Stage 3); "Drawdowns and Stop-Losses" and "Position Sizing and the Kelly Criterion" in Risk Management in Practice (Stage 4); "Paper Trading and Small Live Trading: Measuring Yourself Honestly" in Building Your Track Record (Stage 7); "t-Tests and Comparing Means" and "Descriptive Statistics and Summarizing Data" in Statistics & Inference (Stage 1).

## Requirements

Generate the journal with `np.random.default_rng(42)`, calling the generator functions in the exact order given in the starter code (the sanity-check numbers below assume that exact call order), with $n = 400$ trades.

1. **Ingest.** Build a DataFrame with one row per trade: `pnl` (dollars), `is_loss` (`pnl < 0`), `hold_hours` (time the position was open), `qty` (position size), `time_since_prev` (hours since the previous trade closed), and `prev_loss` (whether the *previous* trade was a loser).
2. **Core stats.** Compute win rate, average win, average loss, payoff ratio (average win $/$ absolute average loss), expectancy per trade ($\text{win rate} \times \text{avg win} + (1-\text{win rate}) \times \text{avg loss}$), total PnL, and the cumulative equity curve.
   - Sanity check: win rate about 0.573, average win about \$243.62, average loss about -\$212.93, payoff ratio about 1.144, expectancy about \$48.44 per trade, total PnL about \$19,378.
3. **Drawdown and significance.** Compute maximum drawdown in dollars from the equity curve (running peak minus equity, per Drawdowns and Stop-Losses), and a one-sample t-test of whether mean trade PnL differs from zero (`scipy.stats.ttest_1samp`).
   - Sanity check: max drawdown about \$2,546, t-statistic about 3.39 ($p \approx 0.0008$) — the mean PnL is statistically distinguishable from zero on this sample, though per the Paper and Small Live Trading lesson, 400 trades is still a short record for judging a true edge.
4. **Disposition effect.** Compare average `hold_hours` for losing trades versus winning trades with a two-sample Welch t-test (`scipy.stats.ttest_ind(..., equal_var=False)`).
   - Sanity check: average holding time about 4.29 hours for winners and about 8.27 hours for losers (a ratio of about 1.93x), t-statistic about 10.5, $p < 0.0001$ — clear evidence of holding losers longer.
5. **Revenge trading: size.** Compare average `qty` on trades that immediately follow a loss (`prev_loss == True`) versus trades that follow a win.
   - Sanity check: average size about 127.5 after a loss versus about 99.6 after a win (about 1.28x), t-statistic about 11.7, $p < 0.0001$.
6. **Revenge trading: speed.** Compare average `time_since_prev` after a loss versus after a win.
   - Sanity check: about 3.20 hours after a loss versus about 6.23 hours after a win — trades fire nearly twice as fast right after a loss, t-statistic about -5.1, $p < 0.0001$.
7. **Flag individual trades.** Flag any post-loss trade whose size exceeds $1.3\times$ the baseline size (100) as an individual "revenge trade" candidate, and report what fraction of post-loss trades are flagged.
   - Sanity check: about 46.5% of post-loss trades are flagged.
8. **Deliverables.** One figure with the equity curve and drawdown underneath it, a PnL histogram split by win/loss, and a small summary table with the three behavioral tests' statistics and p-values.
9. A final notebook cell runs every check above as `assert` statements (with a reasonable tolerance, e.g. $\pm 10\%$) and prints "all checks passed".

## Suggested approach

1. **Generate the journal exactly as specified.** The starter code's `make_journal()` function is already complete — read it carefully so you understand *why* the biases show up (losers held 1.8x longer; ~45% of post-loss trades get a 1.6x size bump and a much shorter gap) before you try to detect them.
2. **Core stats as small, separate functions.** `win_rate`, `payoff_ratio`, `expectancy`, `equity_curve`, `max_drawdown` — each one or two lines, each independently testable against the requirement-2/3 numbers.
3. **Two-sample tests as one helper.** Write `compare_groups(a, b)` returning `(mean_a, mean_b, t_stat, p_value)` via `scipy.stats.ttest_ind(a, b, equal_var=False)`, and call it three times: holding time by outcome, size by previous outcome, gap by previous outcome. Don't rewrite the same test three times.
4. **Flagging.** A one-line boolean mask (`qty > 1.3 * base_qty`) restricted to rows where `prev_loss` is true; report `.mean()` for the share.
5. **Plots.** `matplotlib` subplots: top panel cumulative PnL with the running peak overlaid, bottom panel the drawdown series (negative, shaded). A second figure with two overlapping histograms (winners, losers) of `pnl`.
6. **Write it up.** Two or three sentences: which biases showed up, how strong the effect was in plain language ("losers held about twice as long as winners"), and what a trader should change given the finding.
7. **Test cell.** Collect every check into one cell of asserts, with a tolerance band since the underlying data is stochastic even though the seed is fixed.

## Stretch goals

- Add a rolling 20-trade Sharpe ratio and plot it alongside the equity curve to see whether behavior (and results) drift over time.
- Build a "degradation table" in the spirit of the Paper and Small Live Trading lesson: split the journal into an early half and a late half, and compare win rate, payoff ratio and the size-after-loss ratio between the two.
- Add a Kelly-criterion position-sizing check (Position Sizing and the Kelly Criterion): given the measured win rate and payoff ratio, compute the Kelly-optimal risk fraction and compare it to the actual average risk taken per trade.
- Detect a third bias: "doubling down" — check whether trade size increases with the *number of consecutive prior losses*, not just the most recent one.
- Ingest a *real* trade export (e.g. a CSV from a paper-trading platform) instead of the synthetic journal, and re-run the same pipeline unchanged.

## Tools & libraries

- `pandas` for the trade-log DataFrame and all group comparisons.
- `numpy` for the synthetic data generation and the equity-curve/drawdown arithmetic.
- `scipy.stats` for `ttest_1samp` and `ttest_ind`.
- `matplotlib` for the equity-curve/drawdown chart and the PnL histogram.

## Resources & data

No external data is needed: the synthetic journal has both biases built in at a known strength so you can verify your detectors before trusting them on anything real. If you want to try the pipeline on your own paper-trading or small live-trading history, export it to the same columns (`pnl`, `hold_hours`, `qty`, `time_since_prev`, `prev_loss`) and run the same functions unchanged.

## Starter code

```python
import numpy as np
import pandas as pd
from scipy import stats

def make_journal(n=400, seed=42):
    rng = np.random.default_rng(seed)
    base_qty = 100

    pnl = rng.normal(50, 300, size=n)
    is_loss = pnl < 0

    base_hold = rng.lognormal(mean=np.log(4), sigma=0.5, size=n)
    hold_hours = np.where(is_loss, base_hold * 1.8, base_hold)  # disposition effect

    prev_loss = np.roll(is_loss, 1)
    prev_loss[0] = False
    is_revenge = prev_loss & (rng.random(n) < 0.45)

    qty = np.where(is_revenge, base_qty * 1.6, base_qty).astype(float)
    qty *= rng.normal(1, 0.05, size=n)

    gap_baseline = rng.exponential(6.0, size=n)
    gap_revenge = rng.exponential(0.5, size=n)
    time_since_prev = np.where(is_revenge, gap_revenge, gap_baseline)
    time_since_prev[0] = np.nan

    return pd.DataFrame({
        "pnl": pnl, "is_loss": is_loss, "hold_hours": hold_hours,
        "qty": qty, "time_since_prev": time_since_prev, "prev_loss": prev_loss,
    })

df = make_journal()

def core_stats(df):
    # TODO: win_rate, avg_win, avg_loss, payoff_ratio, expectancy, total_pnl
    raise NotImplementedError

def equity_and_drawdown(df):
    equity = df["pnl"].cumsum()
    # TODO: peak = running max of equity; drawdown = peak - equity; return equity, drawdown
    raise NotImplementedError

def compare_groups(a, b):
    """Return (mean_a, mean_b, t_stat, p_value) via Welch's t-test."""
    # TODO: stats.ttest_ind(a, b, equal_var=False)
    raise NotImplementedError

def flag_revenge_trades(df, size_mult=1.3, base_qty=100):
    # TODO: df["prev_loss"] & (df["qty"] > size_mult * base_qty)
    raise NotImplementedError

print("n trades:", len(df))
print("win rate (expect ~0.573):", round((df["pnl"] > 0).mean(), 3))
print("avg hold, winners vs losers (expect ~4.3 vs ~8.3):",
      round(df.loc[~df.is_loss, "hold_hours"].mean(), 2),
      round(df.loc[df.is_loss, "hold_hours"].mean(), 2))
```
