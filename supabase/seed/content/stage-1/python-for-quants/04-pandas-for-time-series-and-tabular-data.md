---
title: "Pandas for Time Series and Tabular Data"
order: 4
est_minutes: 30
---

## Theory

**Why pandas, when NumPy already exists.** NumPy gave you fast, uniform arrays — but real market data is rarely a clean, single-typed grid. It's a table: dates down the side, tickers across the top, prices and volumes filling it in, and crucially, *labels* attached to every row and column that you need to keep track of. NumPy arrays don't know or care what date row 3 belongs to; pandas is built specifically to fix that.

**Two objects, introduced one at a time.** Pandas has two core objects. A **Series** is a labeled, one-dimensional array — think of it as a single column, where every value has an attached label (usually a date). A **DataFrame** is a labeled, two-dimensional table — think a full spreadsheet, where both rows and columns carry labels. Start with the Series, since a DataFrame is really just several Series bundled together.

```python
import pandas as pd

dates = pd.date_range("2024-01-02", periods=5, freq="B")  # business days
closes = pd.Series([100.0, 101.5, 99.8, 102.3, 103.1], index=dates)
print(closes)
```
```
2024-01-02    100.0
2024-01-03    101.5
2024-01-04     99.8
2024-01-05    102.3
2024-01-08    103.1
Freq: B, dtype: float64
```

That attached `index` — the column of dates on the left — is the entire point of a Series. Why does it matter? Because pandas uses it to **align** data automatically whenever you combine two Series: it matches values up by their actual date labels, not by their raw position in the list. This quietly prevents a whole class of bug that's easy to hit with plain NumPy arrays, where day 3 of one array can silently end up lined up against day 5 of another with nothing to warn you.

**From price to return: `.shift()`, introduced before the shortcut.** Arithmetic on a Series works exactly like NumPy — it's vectorized — but the index rides along. To compute a return, you first need "yesterday's price, lined up against today's row." That's what `.shift(1)` does: it moves every value forward by one position, so that when you then divide, each row is comparing today against the value that used to be one row above it.

```python
returns = closes / closes.shift(1) - 1
print(returns)
```
```
2024-01-02         NaN
2024-01-03    0.015000
2024-01-04   -0.016749
2024-01-05    0.025050
2024-01-08    0.007820
Freq: B, dtype: float64
```

Notice the first row is `NaN` ("Not a Number," pandas' marker for missing data) — there's no prior day for the very first row to divide against, so pandas correctly refuses to invent one. This is expected, not a bug, and it will come up constantly; we deal with `NaN` properly in the next lesson. In practice, you won't write the shift-and-divide by hand — pandas gives you a built-in shortcut, `pct_change()`, that does exactly this in one call, which you'll meet below.

**DataFrame: a dictionary of columns sharing one index.** A DataFrame is best understood as a dict-like collection of Series that all share the same index — literally, a set of named columns:

```python
data = pd.DataFrame({
    "close": [100.0, 101.5, 99.8, 102.3, 103.1],
    "volume": [1_200_000, 980_000, 1_500_000, 1_100_000, 1_050_000],
}, index=dates)
```

Accessing one column, `data["close"]`, hands you back a Series — exactly the object you already know how to work with. Adding a new column is just assignment, and this is where `pct_change()` earns its keep:

```python
data["return"] = data["close"].pct_change()
```

**Selecting rows: two accessors, and why they're easy to confuse.** Pandas gives you two ways to pull out rows, and almost everyone mixes them up at first, so it's worth learning the distinction deliberately rather than by trial and error.

- `.loc` selects by **label** — the actual index value, such as a specific date.
- `.iloc` selects by **integer position** — like ordinary list indexing, counting from 0, regardless of what the labels say.

```python
data.loc["2024-01-04"]        # the row labeled that date
data.iloc[2]                  # the third row, by position (same row here)
```

Where this gets genuinely tricky is slicing a range of rows, because the two accessors don't even agree on whether the endpoint is included:

```python
data.loc["2024-01-02":"2024-01-04"]   # label-based slice, INCLUDES the endpoint
data.iloc[0:2]                        # position-based slice, EXCLUDES the endpoint
```

Why the difference? `.loc` slicing is about "which rows, by label" — and a label range naturally includes both ends, the same way "pages 2 through 4" means page 4 is included. `.iloc` slicing behaves like ordinary Python list slicing, which always stops *before* the end index. What would go wrong if you mixed this up? An off-by-one error that silently includes or excludes one extra day — exactly the kind of bug that doesn't crash anything, just quietly shifts a result by one row. Get in the habit of asking yourself which accessor you're using every time you slice.

**Boolean masking, same idea as NumPy, now across whole rows.** Filtering rows works exactly like the array masking from Lesson 3, just applied to an entire row at once instead of a single value:

```python
big_volume_days = data[data["volume"] > 1_100_000]
```

**Two time-series-specific tools: resampling and rolling windows.** These are the two operations you'll reach for constantly once you're doing real time-series work, so it's worth understanding what each one is *for* before using it.

**Resampling** changes the frequency of your data — for example, collapsing daily rows into one row per week:

```python
weekly_close = data["close"].resample("W").last()
```

![Ten daily closes split into two weekly bars, each collapsed to its open (first), close (last), and high (max)](/diagrams/stage-1/python-for-quants/04-weekly-resample.svg)

Each week's five daily rows fold into one weekly value — `.last()` above keeps the close; `.agg(open="first", close="last", high="max")` (used in the Problems below) keeps all three at once, exactly as marked on the chart.

**Rolling windows** compute something over a moving slice of consecutive rows — the classic example is a moving average, where each row's value is the average of itself and the few rows before it:

```python
data["ma_3"] = data["close"].rolling(window=3).mean()
```

![A rolling 3-day window sliding across eight closing prices; the first two days have no output, then each point averages itself and the two before it](/diagrams/stage-1/python-for-quants/04-rolling-window-mechanics.svg)

The first two rows get `NaN`, because there aren't yet 3 rows of history to average over — exactly the same "not enough data yet" situation you saw with `.shift()`. From the third row onward, you get a proper trailing 3-day average, sliding one step at a time as shown above. `.rolling()` combined with `.mean()`, `.std()`, `.sum()`, or `.max()` covers a large fraction of real technical-indicator and risk-metric code: moving averages, rolling volatility, rolling drawdown, rolling Sharpe.

**Loading real data correctly, the first time.** You'll almost always start by reading a CSV of historical prices. Getting the load line right matters more than it looks:

```python
pd.read_csv("prices.csv", parse_dates=["date"], index_col="date")
```

`parse_dates=["date"]` tells pandas to convert that column from plain text into real datetime objects — without this, `.resample()` and date-based `.loc` slicing simply won't work, because pandas would just see ordinary strings instead of dates. `index_col="date"` then sets that column as the DataFrame's index, rather than leaving it as an ordinary column you'd have to reference separately every time. Getting this one line right at load time saves you from fighting string-formatted dates for the rest of your analysis.

**The mental model to leave with.** NumPy is "fast math on grids of numbers." Pandas is "fast math on *labeled* grids of numbers, with first-class support for time." Everything from here forward in this course builds on DataFrames as the default way you'll hold and manipulate market data.

## Examples

**Example 1 — loading-style DataFrame with returns and a moving average**

```python
import pandas as pd

dates = pd.date_range("2024-03-01", periods=8, freq="B")
df = pd.DataFrame({
    "close": [88.2, 89.1, 87.5, 90.0, 91.2, 90.8, 92.5, 93.1]
}, index=dates)

df["return"] = df["close"].pct_change()
df["ma_3"] = df["close"].rolling(3).mean()
print(df.round(3))
```
```
            close  return    ma_3
2024-03-01   88.2     NaN     NaN
2024-03-04   89.1   0.010     NaN
2024-03-05   87.5  -0.018  88.267
2024-03-06   90.0   0.029  88.867
2024-03-07   91.2   0.013  89.567
2024-03-08   90.8  -0.004  90.667
2024-03-11   92.5   0.019  91.500
2024-03-12   93.1   0.006  92.133
```
*Why this matters on a desk:* this three-column shape — price, return, moving average — is the skeleton of nearly every single-asset chart or report you'll build.

**Example 2 — filtering for high-volatility days with boolean masking**

```python
import pandas as pd

dates = pd.date_range("2024-01-02", periods=6, freq="B")
df = pd.DataFrame({"return": [0.01, -0.04, 0.02, -0.06, 0.005, -0.031]}, index=dates)

rough_days = df[df["return"].abs() > 0.03]
print(rough_days)
```
```
              return
2024-01-03  -0.040
2024-01-05  -0.060
2024-01-09  -0.031
```
*Why this matters on a desk:* pulling out the rows that breached a volatility threshold, with dates intact, is exactly how you'd populate a "notable moves" section of a daily risk report.

**Example 3 — .loc vs .iloc side by side**

```python
import pandas as pd

dates = pd.date_range("2024-06-03", periods=5, freq="B")
df = pd.DataFrame({"close": [150.0, 151.2, 149.8, 152.0, 153.5]}, index=dates)

print(df.loc["2024-06-04":"2024-06-06"])  # label slice, inclusive
print(df.iloc[1:3])                       # position slice, exclusive of end
```
```
              close
2024-06-04  151.2
2024-06-05  149.8
2024-06-06  152.0

              close
2024-06-04  151.2
2024-06-05  149.8
```
*Why this matters on a desk:* mixing these two up is one of the most common silent bugs in real analysis scripts — always know which one you're calling.

## Problems

**Problem 1.** Build a DataFrame from `dates = pd.date_range("2024-02-01", periods=6, freq="B")` and `closes = [64.0, 65.2, 63.8, 66.5, 67.0, 65.9]`, add a `"return"` column using `.pct_change()`, and print the row with the largest single-day return using `.idxmax()` on the return column.

**Problem 2.** Using the same closing prices, compute a 3-day rolling average column `"ma_3"` and a 3-day rolling standard deviation column `"vol_3"`. Print the full DataFrame rounded to 3 decimals.

**Problem 3.** Given `df` from Problem 1, select only the rows from the 2nd through the 4th trading day inclusive using `.iloc`, and separately using `.loc` with actual date labels, and confirm both give the same close prices.

**Problem 4.** Create a DataFrame with two columns, `"AAPL"` and `"MSFT"` closing prices, over 10 business days starting `"2024-04-01"` (make up reasonable prices). Compute each ticker's return column, then compute the correlation between the two return columns using `.corr()`.

**Problem 5.** Given a DataFrame `df` with a `"close"` column of daily prices over 15 business days (make up prices with a clear up-then-down pattern), compute a rolling 5-day maximum using `.rolling(5).max()`, then compute the current drawdown from that rolling max at each point as `df["close"] / df["rolling_max"] - 1`. Print the row with the worst drawdown.

**Problem 6.** Given a DataFrame `df` indexed by business-day dates with a `"close"` column over roughly one month, use `.resample("W").agg(...)` to build a weekly summary DataFrame with columns `"open"` (first close of the week), `"close"` (last close of the week), and `"high"` (max close of the week).

## Solutions

**Solution 1.**
```python
import pandas as pd

dates = pd.date_range("2024-02-01", periods=6, freq="B")
closes = [64.0, 65.2, 63.8, 66.5, 67.0, 65.9]
df = pd.DataFrame({"close": closes}, index=dates)
df["return"] = df["close"].pct_change()

best_day = df["return"].idxmax()
print(df.loc[[best_day]])
```
```
            close   return
2024-02-06   66.5  0.04232
```
`.idxmax()` returns the *index label* of the maximum value (unlike `.max()`, which returns the value itself) — exactly what you need when you want to know *which date* had the best return, not just what the return was.

**Solution 2.**
```python
import pandas as pd

dates = pd.date_range("2024-02-01", periods=6, freq="B")
closes = [64.0, 65.2, 63.8, 66.5, 67.0, 65.9]
df = pd.DataFrame({"close": closes}, index=dates)
df["ma_3"] = df["close"].rolling(3).mean()
df["vol_3"] = df["close"].rolling(3).std()
print(df.round(3))
```
```
            close    ma_3  vol_3
2024-02-01   64.0     NaN    NaN
2024-02-02   65.2     NaN    NaN
2024-02-05   63.8  64.333  0.757
2024-02-06   66.5  65.167  1.350
2024-02-07   67.0  65.767  1.721
2024-02-08   65.9  66.467  0.551
```
Both rolling calculations need at least 3 data points before they can produce a value, which is why the first two rows are `NaN` for both columns — this is expected, not a bug.

**Solution 3.**
```python
import pandas as pd

dates = pd.date_range("2024-02-01", periods=6, freq="B")
closes = [64.0, 65.2, 63.8, 66.5, 67.0, 65.9]
df = pd.DataFrame({"close": closes}, index=dates)

by_position = df.iloc[1:4]
by_label = df.loc[dates[1]:dates[3]]

print(by_position["close"].equals(by_label["close"]))
# True
```
`.iloc[1:4]` grabs positions 1, 2, 3 (position 4 excluded), while `.loc[dates[1]:dates[3]]` grabs everything from the label at position 1 through the label at position 3 *inclusive* — both land on the same three rows here because the end label happens to be at position 3, which is exactly the boundary case worth understanding rather than memorizing.

**Solution 4.**
```python
import pandas as pd

dates = pd.date_range("2024-04-01", periods=10, freq="B")
df = pd.DataFrame({
    "AAPL": [170, 171.5, 169.8, 172.3, 173.0, 171.2, 174.5, 175.1, 173.8, 176.0],
    "MSFT": [410, 412.5, 408.0, 415.2, 417.0, 413.5, 419.8, 421.0, 418.2, 422.5],
}, index=dates)

df["AAPL_ret"] = df["AAPL"].pct_change()
df["MSFT_ret"] = df["MSFT"].pct_change()

correlation = df["AAPL_ret"].corr(df["MSFT_ret"])
print(f"Correlation: {correlation:.3f}")
# Correlation: 0.980
```
`.corr()` called on one Series against another computes the Pearson correlation between the two aligned-by-date return series — this pairwise correlation is the building block behind full correlation matrices used in portfolio risk work.

**Solution 5.**
```python
import pandas as pd

dates = pd.date_range("2024-05-01", periods=15, freq="B")
closes = [100, 102, 105, 108, 110, 109, 106, 103, 101, 98, 100, 102, 99, 97, 95]
df = pd.DataFrame({"close": closes}, index=dates)

df["rolling_max"] = df["close"].rolling(5).max()
df["drawdown"] = df["close"] / df["rolling_max"] - 1

worst_day = df["drawdown"].idxmin()
print(df.loc[[worst_day]].round(4))
```
```
            close  rolling_max  drawdown
2024-05-14     98        109.0   -0.1009
```
The rolling max acts as a "high-water mark within the last 5 days," and dividing the current close by it gives a rolling drawdown — this is a simplified, windowed version of the running-peak drawdown you built manually with a loop back in Lesson 2, now expressed in two vectorized lines.

**Solution 6.**
```python
import pandas as pd

dates = pd.date_range("2024-07-01", periods=22, freq="B")
closes = [100 + i * 0.5 + (2 if i % 3 == 0 else -1) for i in range(22)]
df = pd.DataFrame({"close": closes}, index=dates)

weekly = df["close"].resample("W").agg(open="first", close="last", high="max")
print(weekly.round(2))
```
```
             open  close   high
2024-07-07  102.0  101.0  103.5
2024-07-14  101.5  106.5  106.5
2024-07-21  104.0  106.0  108.0
2024-07-28  109.5  108.5  111.0
2024-08-04  109.0  112.5  112.5
```
`.resample("W")` first groups the daily rows into weekly buckets, and `.agg(open="first", close="last", high="max")` then applies a different aggregation to each named output column from that same underlying data — this is exactly how daily bars get rolled up into weekly OHLC bars in practice.
