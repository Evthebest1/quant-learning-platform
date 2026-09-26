---
title: "Storing Financial Time Series"
order: 6
est_minutes: 32
---

## Theory

Once data is clean, you have to put it somewhere. A research team reads the same prices thousands of times, so the storage format decides whether a backtest loads in one second or ten minutes, and whether yesterday's numbers are still the same numbers today. This lesson covers the shape of the data (long versus wide), file formats (CSV versus Parquet), how columnar storage and partitioning make reads fast, and just enough SQL to query a time-series table.

### Step 1: Two shapes for the same data — long and wide

Take closing prices for three stocks over two days. There are two natural layouts.

**Wide format**: one row per date, one column per ticker.

| date | AAA | BBB | CCC |
|---|---|---|---|
| 2024-01-02 | 10.0 | 50.0 | 20.0 |
| 2024-01-03 | 10.5 | 49.0 | 20.2 |

**Long format** (also called **tidy** format): one row per observation, with the identifying variables as columns.

| date | ticker | close |
|---|---|---|
| 2024-01-02 | AAA | 10.0 |
| 2024-01-02 | BBB | 50.0 |
| ... | ... | ... |

The tidy principle: each variable is a column, each observation is a row. Long format has three advantages for storage. It handles a **changing universe** naturally — a stock that lists in 2020 simply has no rows before 2020, instead of a column full of NaN. It handles **many fields** easily: add columns for open, volume, adjusted close. And it matches how databases store data.

Wide format is what you want for **computation**: vectorised operations across stocks at each date (a covariance matrix, cross-sectional means) and the matrix algebra from Linear Algebra Essentials all expect a date-by-asset matrix.

The standard workflow: **store long, compute wide**. In pandas, `pivot` goes from long to wide and `melt` goes back.

### Step 2: CSV — universal and fragile

A **CSV** (comma-separated values) file is plain text. Everyone can read it, which is its whole appeal. Its problems for serious work:

- **No types.** Dates are stored as text and come back as strings unless you tell the reader to parse them. Tickers like "TRUE" or "NA" can be misread as booleans or missing values. Leading zeros in identifiers such as CUSIPs can be lost.
- **Size and speed.** Numbers written as text take more bytes than binary, and parsing text is slow. A few GB of CSV can take minutes to load.
- **Row-oriented.** To read one column you must scan every character of every row.
- **Precision and formatting.** Floats may be rounded when written, and different writers use different date and decimal formats.

CSV is fine for small exchanges of data and for inspection. It is a poor primary store.

### Step 3: Columnar storage and Parquet

Most research queries read **few columns of many rows**: "all closes for all stocks from 2010 to 2024". A **row-oriented** format stores each record contiguously (date, ticker, open, high, low, close, volume, then the next record). A **column-oriented** (columnar) format stores each column contiguously: all dates, then all tickers, then all closes.

Columnar storage wins for analytics for two reasons:

1. **Column pruning**: a query for `close` only reads the `close` column from disk, skipping the others. With 7 columns, that is roughly 7 times less data read.
2. **Compression**: a column holds values of one type that often repeat or change slowly (the same ticker thousands of times, dates in order, prices that differ little from row to row). Encodings such as dictionary encoding (store each distinct ticker once and refer to it by a small integer) and run-length encoding (store "AAA repeated 5,000 times" as one entry) compress such columns dramatically.

**Parquet** is the standard open columnar file format. It stores the schema with the data, so types — datetimes, integers, floats, strings — survive a round trip exactly. Files are split into chunks called row groups, each with per-column min/max statistics, so a reader can skip whole chunks whose date range cannot match a filter. In pandas the calls are `df.to_parquet("prices.parquet")` and `pd.read_parquet("prices.parquet", columns=["date", "close"])`, which require an engine such as `pyarrow` to be installed. Other formats you will meet: HDF5, Feather/Arrow, and specialised time-series databases, which many banks and funds use for tick data.

![Reading one column: a row-oriented CSV scans all 15 cells, columnar Parquet reads only the 3 close cells](/diagrams/stage-5/financial-data-engineering/06-row-vs-columnar.svg)

### Step 4: Partitioning

Even Parquet slows down if everything lives in one giant file. **Partitioning** splits a dataset into directories by a key, typically date:

```
prices/year=2023/month=12/part-0.parquet
prices/year=2024/month=01/part-0.parquet
```

A query for January 2024 only opens files under `year=2024/month=01`; the rest of the dataset is never touched. This is called **partition pruning**.

Choosing the key: partition on the column you filter by most often. For daily cross-sectional research, partition by date (year or month). For tick data where research usually looks at one symbol at a time, partitioning by symbol and then date is common. Avoid partitions that are too small — millions of tiny files are slow to list and open. A rule of thumb is files in the tens to hundreds of megabytes.

Partitioning also helps **updates**: rewriting one day's data means rewriting one partition, not the whole dataset. That property is central to the idempotent pipelines of Lesson 7.

### Step 5: SQL basics for time series

**SQL** is the language of relational databases. A table of prices in long format is a natural relational table with a **primary key** of (ticker, date): the database will refuse a second row with the same key, which enforces "one price per stock per day" for free.

The queries you will write most:

- **Filter** a date range: `WHERE date BETWEEN '2024-01-01' AND '2024-03-31'`.
- **Aggregate** per group: `GROUP BY ticker` with `COUNT`, `MIN`, `MAX`, `AVG`.
- **Window functions** for time-series logic: `LAG(close) OVER (PARTITION BY ticker ORDER BY date)` returns the previous row's close within each ticker, which gives returns directly in SQL. `PARTITION BY` here means "restart for each ticker" (not the storage partitioning of Step 4).

Use an **index** on (ticker, date) so that lookups by ticker and date range do not scan the whole table. For analytics-heavy work, columnar databases apply the ideas from Step 3 inside a SQL engine.

Dates should be stored as a proper date or timestamp type, or as ISO-8601 text (`YYYY-MM-DD`), which sorts correctly as a string. Never store dates as `MM/DD/YYYY` text: string sorting then puts December 2023 after January 2024.

### Step 6: Raw, derived, and immutable

A final design principle: separate **raw** data (exactly as received from the vendor, never edited) from **derived** data (cleaned, adjusted, feature tables). Raw data is append-only and immutable; derived data can always be rebuilt from raw plus code. This connects back to Lesson 3: store raw prices and corporate actions, and derive adjusted prices, because adjusted history changes with every new event. When something looks wrong in a backtest, you can always go back to what the vendor actually sent.

## Examples

### Example 1: Long to wide and back, and a CSV round trip

```python
import io
import pandas as pd

long = pd.DataFrame({
    "date": pd.to_datetime(["2024-01-02"] * 3 + ["2024-01-03"] * 3),
    "ticker": ["AAA", "BBB", "CCC"] * 2,
    "close": [10.0, 50.0, 20.0, 10.5, 49.0, 20.2],
})
wide = long.pivot(index="date", columns="ticker", values="close")
print(wide)
back = wide.reset_index().melt(id_vars="date", var_name="ticker", value_name="close")
print(len(back), "rows back in long format")

buf = io.StringIO()
long.to_csv(buf, index=False)
buf.seek(0)
reread = pd.read_csv(buf)
print("date is datetime after CSV?", pd.api.types.is_datetime64_any_dtype(reread["date"]))
buf.seek(0)
fixed = pd.read_csv(buf, parse_dates=["date"])
print("with parse_dates?", pd.api.types.is_datetime64_any_dtype(fixed["date"]))
```

Output:

```
ticker       AAA   BBB   CCC
date                        
2024-01-02  10.0  50.0  20.0
2024-01-03  10.5  49.0  20.2
6 rows back in long format
date is datetime after CSV? False
with parse_dates? True
```

`pivot` produces the date-by-ticker matrix; `melt` reverses it. The CSV round trip silently turns the datetime column into text — every downstream date comparison would then be string comparison. You must remember `parse_dates` every time you read the file, which is the kind of discipline that fails eventually. A Parquet file stores the column type, so the date comes back as a datetime automatically.

### Example 2: SQL on a price table

Python's standard library includes `sqlite3`, a small embedded SQL database, which is enough to practise.

```python
import sqlite3
import pandas as pd

long = pd.DataFrame({
    "date": ["2024-01-02", "2024-01-02", "2024-01-03", "2024-01-03", "2024-01-04", "2024-01-04"],
    "ticker": ["AAA", "BBB", "AAA", "BBB", "AAA", "BBB"],
    "close": [10.0, 50.0, 10.5, 49.0, 10.2, 49.5],
})
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE prices (date TEXT, ticker TEXT, close REAL, PRIMARY KEY (ticker, date))")
long.to_sql("prices", con, if_exists="append", index=False)

q = """
SELECT ticker, COUNT(*) AS n, MIN(close) AS lo, MAX(close) AS hi
FROM prices
WHERE date BETWEEN '2024-01-02' AND '2024-01-03'
GROUP BY ticker
ORDER BY ticker
"""
print(pd.read_sql_query(q, con))

q2 = """
SELECT date, ticker, close,
       close / LAG(close) OVER (PARTITION BY ticker ORDER BY date) - 1 AS ret
FROM prices
WHERE ticker = 'AAA'
ORDER BY date
"""
print(pd.read_sql_query(q2, con).round(4))
```

Output:

```
  ticker  n    lo    hi
0    AAA  2  10.0  10.5
1    BBB  2  49.0  50.0
         date ticker  close     ret
0  2024-01-02    AAA   10.0     NaN
1  2024-01-03    AAA   10.5  0.0500
2  2024-01-04    AAA   10.2 -0.0286
```

The first query filters a date range and aggregates per ticker. The second computes daily returns with the `LAG` window function: $10.5/10.0 - 1 = 0.05$ and $10.2/10.5 - 1 \approx -0.0286$. The first return is missing because there is no previous row, exactly like `pct_change` in pandas. Dates are stored as ISO text, so `BETWEEN` and `ORDER BY` work correctly. The primary key means a second insert of the same (ticker, date) pair would raise an error instead of creating a duplicate.

### Example 3: Estimating the gain from columnar reads

A table has 10 years of daily data for 3,000 stocks: $3000 \times 2520 \approx 7.6$ million rows, with 8 columns of 8 bytes each, about 480 MB uncompressed. A query needs only `date`, `ticker`, and `close`. A row-oriented file reads all 480 MB. A columnar file reads 3 of 8 columns, about 180 MB, before compression; the ticker column, dictionary-encoded, shrinks to a few bytes per row, and the sorted date column compresses very well, so the real read is smaller still. If the data is also partitioned by year and the query covers one year, only a tenth of that is touched: under 20 MB. The same query goes from reading 480 MB to under 20 MB without changing a line of analysis code.

## Problems

**Problem 1.** You have daily closes for 2,000 stocks over 15 years, but half the stocks listed only in the last 5 years. Estimate the number of cells in a wide table (dates by tickers) and the fraction of them that are NaN because of listing dates. Why does long format avoid this?

**Problem 2.** A CSV file of identifiers contains the CUSIP `037833100`. After reading it with default settings, a colleague finds it as the number 37833100. What happened, and how do you prevent it?

**Problem 3.** Write a SQL query that returns, for each ticker, the average close in March 2024 from a table `prices(date TEXT, ticker TEXT, close REAL)`, with dates stored as `YYYY-MM-DD`.

**Problem 4.** Your team's tick data is partitioned by date only. Most research looks at one symbol over many months. Why is this slow, and what partitioning would you propose?

**Problem 5.** Dates are stored as text in the format `MM/DD/YYYY`. A query `ORDER BY date` returns 01/05/2024 before 12/29/2023. Explain why, and give a fix.

## Solutions

**Solution 1.** About $15 \times 252 = 3780$ dates, so $3780 \times 2000 = 7.56$ million cells. The 1,000 recently listed stocks have no data for the first 10 years: $1000 \times 2520 = 2.52$ million NaN cells, one third of the table. Long format stores only rows that exist, about 5.04 million rows (one per actual observation), and a stock's entry into the universe is simply the date of its first row.

**Solution 2.** The CSV reader inferred the column type as integer and dropped the leading zero, corrupting the identifier (and a check digit or letters elsewhere could make other rows fail differently). Prevent it by specifying the type on read, for example `pd.read_csv(path, dtype={"cusip": str})`, or by using a typed format such as Parquet where the schema is stored with the data.

**Solution 3.**

```sql
SELECT ticker, AVG(close) AS avg_close
FROM prices
WHERE date BETWEEN '2024-03-01' AND '2024-03-31'
GROUP BY ticker
ORDER BY ticker;
```

ISO dates compare correctly as text, so the `BETWEEN` filter works.

**Solution 4.** A single-symbol query over many months must open one partition per day and read (or at least scan statistics of) every symbol's data in it, so most bytes read are for other symbols. Partition by symbol first and then by date (for example `symbol=XYZ/year=2024/month=03`), or sort data within each date partition by symbol so row-group statistics allow skipping. Choose the layout that matches the dominant query.

**Solution 5.** Text sorts character by character, so "01/05/2024" comes before "12/29/2023" because "0" is less than "1". The year, the most significant part, is at the end. Fix: store dates as a proper date type, or as ISO-8601 text `YYYY-MM-DD`, where string order equals chronological order.
