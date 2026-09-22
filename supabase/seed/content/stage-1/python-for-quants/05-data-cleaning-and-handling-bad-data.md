---
title: "Data Cleaning and Handling Missing or Bad Data"
order: 5
est_minutes: 25
---

## Theory

Every quant who has worked with real market data has a story about a bad print that blew up a backtest — a \$0.01 tick from a data vendor glitch, a stock split that wasn't adjusted for, a missing day that shifted an entire return series by one row. Clean, textbook data like we've used in the last four lessons doesn't exist in the wild. This lesson is about the unglamorous but essential skill of noticing when your data is lying to you, and fixing it before it corrupts every calculation downstream.

The first thing to understand is `NaN` (Not a Number), pandas' representation of missing data. You've already seen it appear naturally from `.pct_change()` and `.rolling()`. It also shows up when you load a CSV with blank cells, when you merge two datasets that don't perfectly overlap, or when a vendor simply didn't have a quote for a given day. The danger with `NaN` is that it's contagious: almost any arithmetic involving `NaN` produces `NaN`, and by default most pandas aggregations (`.mean()`, `.sum()`) silently *skip* `NaN` values rather than erroring — which is convenient until it quietly changes what your numbers mean without telling you.

```python
import pandas as pd
import numpy as np

prices = pd.Series([100.0, np.nan, 102.5, 103.0, np.nan, 105.2])
print(prices.isna())          # boolean mask of where NaN lives
print(prices.isna().sum())    # count of missing values -> 2
```

`.isna()` is your first diagnostic tool — always check how much of your data is missing before deciding what to do about it. There are three broad strategies, and picking the wrong one for the situation is a classic beginner mistake:

**Drop it.** `prices.dropna()` removes rows with missing values entirely. This is safe when missing data is rare and random, but dangerous for time series — dropping a row silently shifts the index gap, so a 3-day rolling window computed *after* dropping will quietly span more calendar days than you think.

**Forward-fill it.** `prices.ffill()` carries the last known value forward — appropriate when a missing quote genuinely means "the price didn't change" (e.g., a market holiday for one exchange while others traded), or when you're aligning trading calendars across different assets. Never forward-fill a return series, though — a repeated price would incorrectly imply a zero return on the filled day when really you just have no information.

**Interpolate it.** `prices.interpolate()` linearly estimates missing values between known points — reasonable for smoothly-varying series (like an index level) but risky for prices that can gap discontinuously; interpolation invents a smooth path that never actually existed in the market.

```python
print(prices.ffill())
print(prices.interpolate())
```

Choosing between these isn't mechanical — it's a judgment call about *why* the data is missing, and you should always be able to explain that judgment call to a colleague reviewing your code.

Beyond missing data, you'll constantly face **wrong-type data** — numbers stored as text because a CSV had a stray currency symbol or comma, like `"\$1,234.50"` instead of `1234.50`. Loading this naively gives you an `object` dtype column that looks numeric but silently fails on arithmetic:

```python
raw = pd.Series(["$1,234.50", "$987.10", "$1,502.00"])
cleaned = raw.str.replace("[$,]", "", regex=True).astype(float)
print(cleaned)
# 0    1234.5
# 1     987.1
# 2    1502.0
# dtype: float64
```

`.str` gives you access to vectorized string methods on a Series, and `.astype(float)` performs the actual type conversion once the text is numeric-clean. Always check `df.dtypes` after loading a new dataset — a price column showing up as `object` instead of `float64` is an immediate red flag that something needs cleaning before you trust any downstream math.

Then there's **outlier and bad-print detection** — values that are numerically valid but economically implausible, like a stock printing at \$0.01 for one tick due to a data error, or a return of +500% that's actually a stock split that wasn't properly adjusted. A common, robust technique is flagging returns that are extreme relative to the series' own recent volatility:

```python
returns = pd.Series([0.01, -0.02, 0.015, 4.80, -0.01, 0.02])  # one obviously bad print
median_ret = returns.median()
mad = (returns - median_ret).abs().median()  # median absolute deviation
robust_z = (returns - median_ret) / mad
suspect = returns[robust_z.abs() > 5]
print(suspect)
```

Using the median and median absolute deviation (MAD) instead of mean and standard deviation matters here: the mean and std are themselves distorted by the very outlier you're trying to detect, whereas median-based statistics are far more resistant to a single bad print skewing the whole calculation.

Finally, **duplicates**. Real feeds sometimes deliver the same row twice — a re-sent trade confirmation, a duplicated end-of-day snapshot. `df.duplicated()` flags them, and `df.drop_duplicates()` removes them; for time-indexed data, check for duplicate index values specifically with `df.index.duplicated()`, since a duplicated date can silently double-count a day's volume or badly break a `.resample()` call.

The overarching discipline this lesson teaches: never trust a new dataset blindly. Check shape, check dtypes, check for `NaN`, check for duplicates, sanity-check a few extreme values against what you'd expect — every single time, before you build anything on top of it. This five-minute habit is what separates a robust research pipeline from one that produces a beautiful, confidently wrong backtest result.

## Examples

**Example 1 — diagnosing and forward-filling a gappy price series**

```python
import pandas as pd
import numpy as np

dates = pd.date_range("2024-01-02", periods=7, freq="B")
prices = pd.Series([50.0, np.nan, 50.8, np.nan, np.nan, 52.1, 52.5], index=dates)

print(f"Missing: {prices.isna().sum()} of {len(prices)}")
filled = prices.ffill()
print(filled)
```
```
Missing: 3 of 7
2024-01-02    50.0
2024-01-03    50.0
2024-01-04    50.8
2024-01-05    50.8
2024-01-08    50.8
2024-01-09    52.1
2024-01-10    52.5
Freq: B, dtype: float64
```
*Why this matters on a desk:* forward-filling a thinly-traded name's price so it aligns with a liquid benchmark's calendar is routine before computing any joint statistic like correlation or beta.

**Example 2 — cleaning a messy currency-formatted trade log column**

```python
import pandas as pd

trades = pd.DataFrame({
    "ticker": ["AAPL", "MSFT", "NVDA"],
    "notional": ["$51,550.00", "$83,040.00", "$17,762.50"],
})
trades["notional"] = trades["notional"].str.replace("[$,]", "", regex=True).astype(float)
print(trades)
print(trades["notional"].sum())
```
```
  ticker  notional
0   AAPL   51550.0
1   MSFT   83040.0
2   NVDA   17762.5
152352.5
```
*Why this matters on a desk:* trade logs exported from broker platforms almost always come formatted for human readability, not for math — this cleanup step has to happen before any aggregation.

**Example 3 — flagging a bad print with robust z-scores**

```python
import pandas as pd

returns = pd.Series([0.011, -0.018, 0.009, -0.021, 3.950, 0.014, -0.006])
median_ret = returns.median()
mad = (returns - median_ret).abs().median()
robust_z = (returns - median_ret) / mad

suspect = returns[robust_z.abs() > 5]
print(suspect)
```
```
4    3.95
dtype: float64
```
*Why this matters on a desk:* this is exactly the kind of check a data-quality pipeline runs overnight before a strategy is allowed to trade on the next day's fresh data.

## Problems

**Problem 1.** Given `prices = pd.Series([100.0, 101.2, np.nan, np.nan, 103.5, 104.0, np.nan], index=pd.date_range("2024-03-01", periods=7, freq="B"))`, report how many values are missing, then produce a cleaned version using `.interpolate()`. Print both the raw and interpolated series.

**Problem 2.** Given a DataFrame `df` with a `"volume"` column loaded from a CSV as text with thousands separators, e.g. `pd.Series(["1,200,000", "980,500", "1,505,000", "None", "1,100,250"])`, clean it into a proper numeric column, treating `"None"` as missing (hint: replace `"None"` with `np.nan` before converting). Report the resulting dtype and the count of missing values after cleaning.

**Problem 3.** Given `returns = pd.Series([0.01, -0.02, 0.015, -0.008, 0.012, -0.500, 0.009])` (one entry is an obviously bad -50% print, likely a bad tick), write code using the median/MAD approach from Theory to detect and print the suspect value(s), using a threshold of `robust_z.abs() > 4`.

**Problem 4.** Given a DataFrame `df` indexed by date with a `"close"` column that has three duplicated index dates (simulate this: build 8 business days of prices, then use `pd.concat` to append 2 duplicate rows), detect the duplicate dates using `df.index.duplicated()`, print them, and produce a cleaned DataFrame with duplicates removed (keeping the first occurrence).

**Problem 5.** Write a function `clean_price_series(prices, max_missing_pct=0.2)` that takes a pandas Series of prices, checks what fraction is missing, raises a `ValueError` with a clear message if more than `max_missing_pct` of the data is missing, and otherwise returns the series with `.ffill()` applied. Test it on a series with 10% missing (should return cleaned data) and one with 40% missing (should raise).

**Problem 6.** Given a DataFrame `df` with columns `"ticker"`, `"price"`, and a known valid price range per ticker (e.g. `{"AAPL": (150, 250), "MSFT": (350, 450)}`), write a function `flag_bad_prints(df, valid_ranges)` that returns the subset of rows where the price falls outside the valid range for that ticker. Test it on a small DataFrame containing at least one clearly bad print (e.g. AAPL at \$2.50).

## Solutions

**Solution 1.**
```python
import pandas as pd
import numpy as np

dates = pd.date_range("2024-03-01", periods=7, freq="B")
prices = pd.Series([100.0, 101.2, np.nan, np.nan, 103.5, 104.0, np.nan], index=dates)

print(f"Missing: {prices.isna().sum()}")
interpolated = prices.interpolate()
print(prices)
print(interpolated)
```
```
Missing: 3
2024-03-01    100.0
2024-03-04    101.2
2024-03-05      NaN
2024-03-06      NaN
2024-03-07    103.5
2024-03-08    104.0
2024-03-11      NaN
Freq: B, dtype: float64
2024-03-01    100.000000
2024-03-04    101.200000
2024-03-05    101.966667
2024-03-06    102.733333
2024-03-07    103.500000
2024-03-08    104.000000
2024-03-11    104.000000
Freq: B, dtype: float64
```
`.interpolate()` fills the interior gaps with a straight line between the two known endpoints (101.2 and 103.5), but note the trailing `NaN` stays `NaN` by default — there's no later value to interpolate toward, so pandas correctly refuses to guess; you'd need `.ffill()` afterward to also handle a trailing gap.

**Solution 2.**
```python
import pandas as pd
import numpy as np

volume_raw = pd.Series(["1,200,000", "980,500", "1,505,000", "None", "1,100,250"])
volume_clean = volume_raw.replace("None", np.nan).str.replace(",", "", regex=False).astype(float)

print(volume_clean.dtype)
print(volume_clean.isna().sum())
print(volume_clean)
```
```
float64
1
0    1200000.0
1     980500.0
2    1505000.0
3          NaN
4    1100250.0
dtype: float64
```
Handling the `"None"` sentinel *before* stripping commas matters — `.replace("None", np.nan)` swaps the sentinel string for a real missing-value marker first, so the subsequent `.str.replace(",", "")` and `.astype(float)` don't have to deal with a non-numeric leftover string.

**Solution 3.**
```python
import pandas as pd

returns = pd.Series([0.01, -0.02, 0.015, -0.008, 0.012, -0.500, 0.009])
median_ret = returns.median()
mad = (returns - median_ret).abs().median()
robust_z = (returns - median_ret) / mad

suspect = returns[robust_z.abs() > 4]
print(suspect)
```
```
1   -0.02
5   -0.50
dtype: float64
```
The median and MAD are barely moved by the single -50% outlier (unlike mean/std, which the outlier would drag heavily), so the resulting z-score for that entry clears the threshold easily — though here the -2% return also clears it, since the MAD of this mostly-calm series is tiny enough that even a modest move looks extreme by comparison; a fixed z-score cutoff is a useful filter, not a guarantee it only catches the print you had in mind.

**Solution 4.**
```python
import pandas as pd

dates = pd.date_range("2024-05-01", periods=8, freq="B")
df = pd.DataFrame({"close": [100, 101, 102, 101.5, 103, 104, 103.5, 105]}, index=dates)

duplicated_rows = df.iloc[[2, 5]]  # simulate a re-sent snapshot
df_with_dupes = pd.concat([df, duplicated_rows])

dupe_mask = df_with_dupes.index.duplicated()
print(df_with_dupes.index[dupe_mask])

df_clean = df_with_dupes[~df_with_dupes.index.duplicated(keep="first")]
print(len(df_with_dupes), "->", len(df_clean))
```
```
DatetimeIndex(['2024-05-03', '2024-05-08'], dtype='datetime64[us]', freq=None)
10 -> 8
```
`df.index.duplicated()` marks every occurrence after the first as `True`; negating that mask with `~` and using `keep="first"` explicitly keeps only the earliest copy of each duplicated date, which is the standard convention when a feed re-sends a snapshot.

**Solution 5.**
```python
import pandas as pd
import numpy as np

def clean_price_series(prices, max_missing_pct=0.2):
    missing_pct = prices.isna().mean()
    if missing_pct > max_missing_pct:
        raise ValueError(
            f"Too much missing data: {missing_pct:.1%} exceeds limit of {max_missing_pct:.1%}"
        )
    return prices.ffill()

mostly_ok = pd.Series([100, np.nan, 102, 103, 104, 105, 106, 107, 108, 109])
too_gappy = pd.Series([100, np.nan, np.nan, np.nan, np.nan, 105, 106, 107, 108, 109])

print(clean_price_series(mostly_ok))
try:
    clean_price_series(too_gappy)
except ValueError as e:
    print(f"Rejected: {e}")
```
```
0    100.0
1    100.0
2    102.0
...
Rejected: Too much missing data: 40.0% exceeds limit of 20.0%
```
This function encodes a data-quality gate as reusable logic: instead of eyeballing every new series, downstream code can call `clean_price_series` and trust that either it gets usable data back or it gets a clear, explicit failure — much safer than silently forward-filling a series that's mostly missing.

**Solution 6.**
```python
import pandas as pd

def flag_bad_prints(df, valid_ranges):
    def is_bad(row):
        low, high = valid_ranges.get(row["ticker"], (float("-inf"), float("inf")))
        return not (low <= row["price"] <= high)
    mask = df.apply(is_bad, axis=1)
    return df[mask]

df = pd.DataFrame({
    "ticker": ["AAPL", "MSFT", "AAPL", "MSFT"],
    "price": [195.0, 410.0, 2.50, 405.5],
})
valid_ranges = {"AAPL": (150, 250), "MSFT": (350, 450)}

bad_prints = flag_bad_prints(df, valid_ranges)
print(bad_prints)
```
```
  ticker  price
2   AAPL    2.5
```
`df.apply(is_bad, axis=1)` runs the check row-by-row because the valid range depends on which ticker that row belongs to — this is one of the few places a row-wise `.apply()` is the clearest option, since the sane price range genuinely differs per ticker and can't be expressed as a single vectorized comparison across the whole column.
