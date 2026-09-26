---
title: "Cleaning Data and Handling Outliers"
order: 5
est_minutes: 34
---

## Theory

Raw market data is dirty. Feeds glitch, vendors mis-key numbers, exchanges close for holidays you forgot, and illiquid instruments simply do not trade. The dangerous part is that dirty data rarely crashes your code — it quietly produces a return of $+900\%$ that dominates a regression, or a volatility estimate that is half the truth. This lesson is a checklist of the common failures, how to detect them, and how to fix them without introducing new bias.

### Step 1: Bad ticks — prints that never really happened

A **bad tick** is a price that is clearly wrong: a misplaced decimal (10.03 instead of 100.3), a trade reported at a stale or erroneous price, or a quote with bid above ask. A single bad tick creates *two* huge returns (down and back up), which can dominate means, variances and correlations.

The naive filter "remove returns larger than 20%" fails both ways: real crashes and takeover jumps are large, and a subtle bad tick may be only 3% off. A better idea is to compare each price with a **robust local reference**:

1. Compute a **rolling median** of the price over a short window centred on each point. The median ignores a single outlier, unlike the mean.
2. Measure each price's relative deviation from that median.
3. Flag prices whose deviation exceeds a threshold, which should scale with the instrument's normal volatility (for example, several times a rolling median absolute deviation).

The key signature of a bad tick is a jump that *immediately reverses*. A genuine news move tends to persist: the next prices stay near the new level. A centred median catches exactly this difference. (For real-time use you cannot centre the window, because you do not have the future yet; live systems use trailing windows or wait for a few confirming ticks.)

What to do with a flagged value: **set it to missing** (NaN) rather than deleting the row or replacing it with a guess, and record the fact in a log. Then deal with it as missing data.

![A bad tick at 10.03 far below the rolling median, and after masking, a stale run of four identical prints](/diagrams/stage-5/financial-data-engineering/05-bad-tick-and-stale-run.svg)

### Step 2: Missing data — know why it is missing

A value can be missing for very different reasons, and each needs a different treatment:

- **No trade occurred** (illiquid stock, thin trading hours). The "price" is really the last trade, which may be stale.
- **Market closed** (holiday in one country but not another). There is simply no observation for that day in that market.
- **Feed or vendor gap**. The market traded; your data did not arrive. Re-fetch rather than fill.
- **The security did not exist yet or had stopped trading**. Before listing or after delisting, NaN is the *correct* value. Filling it creates fake prices.

Always count missing values per security and per date before modelling. A date where 40% of stocks are missing is usually a feed problem, not a market event.

### Step 3: Forward-fill and its dangers

The most common fix for missing prices is **forward-fill**: carry the last known price forward (`ffill` in pandas). For marking a portfolio's value, this is often reasonable — the last price is the best available mark.

For *returns*, forward-fill is subtle. Suppose a stock trades at 20.4, has no data for four days, then trades at 23.1. Forward-fill gives prices 20.4, 20.4, 20.4, 20.4, 20.4, 23.1. The returns are 0, 0, 0, 0, then $+13.2\%$ in one day. The total is right, but:

- **Volatility is distorted**: four artificial zero returns and one huge one. The total variance is roughly preserved (the catch-up day carries it all), but its shape is fake: too many quiet days and too-large jumps, which inflates kurtosis and makes short-window volatility estimates swing wildly.
- **Correlations are biased toward zero**: the stock appears not to move on days when the market moved.
- **Autocorrelation is fake**: stale prices "catch up" to the market later, producing spurious lagged correlation with other assets. A strategy can appear to predict the stale stock using yesterday's market move — a profit you could never capture, because the stale price was not tradable.

Rules of thumb: cap forward-fill with a limit (`ffill(limit=2)`), so long gaps stay missing; never forward-fill past a delisting; and track a **staleness** flag so downstream code knows which prices are real.

### Step 4: Stale prices — the gap you cannot see

A **stale price** is one that repeats because nothing traded, even though the data has no NaN. Illiquid bonds, small-cap stocks and some OTC instruments can show the same price for days. Detect it by measuring the **run length** of consecutive zero price changes. A run of 1 or 2 is normal (prices round to a tick); a run of 10 is almost certainly no trading.

Stale prices matter for risk as much as for signals. A fund holding illiquid assets marked at stale prices shows artificially low volatility and low correlation to markets — that smoothing is a known way that reported Sharpe ratios of illiquid funds look better than the true economics.

### Step 5: Time zones and calendars

Financial data comes from exchanges all over the world, and every timestamp needs a **time zone**. Store timestamps in **UTC** internally and convert to local time only for display or for exchange-specific logic. Pandas makes this explicit: `tz_localize` attaches a time zone to a naive timestamp, and `tz_convert` changes it.

**Daylight saving time** (DST) is the classic trap. The US and Europe switch on different dates, so for a few weeks each spring and autumn, the gap between New York and London is 4 hours instead of 5. Hard-coding "New York close = 21:00 London" is wrong during those weeks.

**Trading calendars** matter too. Each exchange has its own holidays and half-days. When you align two markets on a common date index, one will have gaps the other does not. Two common choices:

- **Intersection**: keep only dates both markets traded. Clean for correlation work, but you drop data.
- **Union with NaN**: keep all dates and handle missing values explicitly. Never forward-fill across a holiday into a return calculation without thinking — it is exactly the stale-price problem from Step 3.

Also watch for **asynchronous closes**: Tokyo closes many hours before New York. A "same-day" correlation between daily closes of Japanese and US stocks mixes information from different moments; US news after the Tokyo close shows up in Japanese prices the *next* day. This makes cross-market daily correlations look lower than they are and creates apparent lead-lag effects.

![New York close in London time during 2024: 21:00 normally, 20:00 between the US and UK clock changes](/diagrams/stage-5/financial-data-engineering/05-dst-ny-close-london.svg)

### Step 6: A cleaning workflow

A reasonable order: (1) parse timestamps and put them in UTC; (2) drop exact duplicate records; (3) check structural rules (bid below ask, high at least open and close, positive prices); (4) flag bad ticks with a robust filter and set them to NaN; (5) reindex onto the correct exchange calendar; (6) fill small gaps with capped forward-fill, flagging every filled value; (7) log every change. The log matters: when a backtest result looks too good, the first question is "what did cleaning do to this stock?"

## Examples

### Example 1: Finding a bad tick and a stale run

```python
import numpy as np
import pandas as pd

p = pd.Series([100.0, 100.2, 100.1, 10.03, 100.3, 100.4, 100.4, 100.4, 100.4, 100.4, 100.6],
              index=pd.date_range("2024-01-02", periods=11, freq="B"))

med = p.rolling(5, center=True, min_periods=3).median()
dev = (p / med - 1).abs()
bad = dev > 0.10
print("bad ticks:", list(p.index[bad].strftime("%m-%d")))

clean = p.mask(bad)
same = clean.diff().eq(0)
run = same.groupby((~same).cumsum()).cumsum()
print("stale run length:", run.tolist())
```

Output:

```
bad ticks: ['01-05']
stale run length: [0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 0]
```

The misplaced-decimal print 10.03 on 5 January is about 90% below the local median of 100.2 and is flagged; all other prices are well within 10% of it. After masking it to NaN, the run-length counter shows the price repeated 100.4 on four consecutive days after its first appearance — a candidate stale stretch. The `groupby((~same).cumsum())` trick starts a new group each time the price changes, and the inner `cumsum` counts repeats within the group.

### Example 2: Forward-fill with and without a cap

```python
import numpy as np
import pandas as pd

p = pd.Series([20.0, 20.4, np.nan, np.nan, np.nan, np.nan, 23.1],
              index=pd.date_range("2024-05-06", periods=7, freq="B"))
naive = p.ffill()
capped = p.ffill(limit=2)
print(pd.DataFrame({"raw": p, "ffill": naive, "ffill_limit2": capped,
                    "ret_naive": naive.pct_change(fill_method=None).round(4)}))
```

Output:

```
             raw  ffill  ffill_limit2  ret_naive
2024-05-06  20.0   20.0          20.0        NaN
2024-05-07  20.4   20.4          20.4     0.0200
2024-05-08   NaN   20.4          20.4     0.0000
2024-05-09   NaN   20.4          20.4     0.0000
2024-05-10   NaN   20.4           NaN     0.0000
2024-05-13   NaN   20.4           NaN     0.0000
2024-05-14  23.1   23.1          23.1     0.1324
```

The naive fill turns a four-day gap into four zero returns and one $+13.2\%$ return. The capped fill keeps the last two days of the gap missing, so any volatility or correlation estimate that drops NaN pairs will not count invented zeros. (Passing `fill_method=None` stops `pct_change` from doing its own silent forward-fill.)

### Example 3: DST and the New York close

```python
import pandas as pd

close_ny = pd.Timestamp("2024-03-15 16:00").tz_localize("America/New_York")
close_ldn = pd.Timestamp("2024-03-15 16:30").tz_localize("Europe/London")
print(close_ny.tz_convert("UTC"), close_ldn.tz_convert("UTC"))
for d in ["2024-03-01", "2024-03-15", "2024-04-05"]:
    ny = pd.Timestamp(f"{d} 16:00").tz_localize("America/New_York")
    print(d, "NY close in London time:", ny.tz_convert("Europe/London").strftime("%H:%M"))
```

Output:

```
2024-03-15 20:00:00+00:00 2024-03-15 16:30:00+00:00
2024-03-01 NY close in London time: 21:00
2024-03-15 NY close in London time: 20:00
2024-04-05 NY close in London time: 21:00
```

In 2024 the US moved its clocks forward on 10 March and the UK on 31 March. Between those dates, the New York close was 20:00 in London, not the usual 21:00. Any job scheduled "at 21:00 London to capture the US close" would have run an hour late for three weeks — harmless — but a job scheduled at 20:30 London to trade *before* the US close would have fired *after* it during those weeks. Storing everything in UTC and computing local times with a proper time zone library avoids this whole class of bug.

## Problems

**Problem 1.** A price series reads 50.1, 50.3, 5.02, 50.2, 50.4. Using a centred 3-point rolling median, compute the median at the third point and the relative deviation of 5.02 from it. Would a 10% threshold flag it?

**Problem 2.** A stock has 60 trading days of data; on 12 of them the price was forward-filled because no trade occurred. Explain qualitatively how this affects (a) the estimated daily volatility, (b) the estimated correlation with the market, and (c) the apparent correlation between the stock's return today and the market's return yesterday.

**Problem 3.** A stock is delisted on 2023-08-15 after bankruptcy. Your daily price table has NaN for it after that date, and a colleague runs `df.ffill()` on the whole table. What goes wrong in a backtest?

**Problem 4.** A price series has the values 7.10, 7.10, 7.10, 7.15, 7.15, 7.15, 7.15, 7.15, 7.20. What is the maximum run of consecutive zero changes? At what threshold would you start to suspect staleness for (a) a large-cap stock, (b) a corporate bond?

**Problem 5.** You compute the daily correlation between the Nikkei (Tokyo close) and the S&P 500 (New York close) and get 0.15. A colleague finds that yesterday's S&P return correlates 0.45 with today's Nikkei return and proposes a trading strategy. What is going on, and is there a strategy?

**Problem 6.** Your UK equity data has a date index. You want to join it to US data. On 2024-05-27 the US market was closed (Memorial Day) but the UK was open. Describe what happens to the US return series under (a) an intersection of dates, (b) a union of dates with forward-fill of US prices.

## Solutions

**Solution 1.** The window at the third point is (50.3, 5.02, 50.2); sorted, (5.02, 50.2, 50.3), so the median is 50.2. Relative deviation $|5.02/50.2 - 1| = 0.9$, i.e. 90%. Far above 10%: flagged. The neighbours are not flagged: 50.3 sits in the window (50.1, 50.3, 5.02) with median 50.1, and 50.2 in (5.02, 50.2, 50.4) with median 50.2, both deviations well under 1%.

**Solution 2.** (a) Twelve of the daily returns are artificially zero and the moves pile up on the next traded day. The sum of squared returns is roughly preserved, so the full-sample volatility is roughly right on average, but it is noisier and the return distribution shows fake fat tails; a short rolling window that happens to cover the stale days will understate risk badly. (b) On filled days the stock shows no reaction to market moves, so contemporaneous correlation is biased toward zero. (c) The stock catches up with the market on the next trading day, so its return today correlates with the market's return yesterday: a spurious lead-lag relationship caused by stale prices.

**Solution 3.** Forward-fill carries the last pre-delisting price forward forever. The backtest thinks the stock still exists at a constant price: positions in it show zero return instead of the real loss (often near 100% for bankruptcy), and the stock can even be bought after it stopped trading. This is a form of survivorship bias. Correct handling: keep NaN after delisting, record a delisting return, and force positions to close at the delisting.

**Solution 4.** Changes: 0, 0, +0.05, 0, 0, 0, 0, +0.05. The longest run of zeros is 4 (the four repeats of 7.15 after its first print). (a) For a large-cap stock that trades thousands of times a day, even 2 identical daily closes in a row is unusual; a run of 3 or more deserves a look. (b) Many corporate bonds trade only occasionally, so runs of 5–10 days may be normal, and the useful check is whether the price is a real trade or a model mark; thresholds must be set per asset class, based on typical trading frequency.

**Solution 5.** Asynchronous closes. Tokyo closes before New York opens, so US news during the New York session appears in the Nikkei on the next Tokyo day. The contemporaneous correlation is understated, and the lagged correlation reflects information flowing through time zones. It is only tradable if you can trade Japanese exposure after the US close at a price that has not yet absorbed the news — but Nikkei futures trade nearly around the clock and adjust immediately, so the Tokyo cash open already reflects the US move. The 0.45 is mostly an artefact of the sampling clock, not a free lunch.

**Solution 6.** (a) Intersection removes 2024-05-27 entirely. The UK return on 2024-05-28 is computed from the 2024-05-24 close (the last common date), so it spans two UK trading days, while the US return also spans from 24 to 28 May: the pair is consistent. (b) Union with forward-fill gives the US a price on 27 May equal to the 24 May close, so the US return on 27 May is exactly zero while the UK moved; on 28 May the US return contains everything since 24 May. This creates a fake zero day and a stale-price lag effect, biasing correlations and betas.
