---
title: "Building a Data Pipeline"
order: 7
est_minutes: 32
---

## Theory

So far this module has covered individual skills: knowing your data types, building bars, adjusting for corporate actions, joining point-in-time, cleaning, and storing. A **data pipeline** chains them into an automated process that runs every day without a human touching it. On a real desk, the pipeline is what stands between "the vendor sent a file at 22:00" and "the strategy has correct positions at 09:30". This lesson covers the stages of a pipeline, the property that makes it safe to rerun (idempotency), the checks that catch bad data before it reaches money, and where to find data when you are starting out.

### Step 1: The four stages — ingest, validate, store, serve

Think of a pipeline as four stages, each with one job:

1. **Ingest**: fetch raw data from a source (a vendor API, an FTP file, an exchange feed, a web page) and save it **exactly as received**, stamped with when it was fetched. No cleaning yet. This raw copy is your evidence of what the vendor actually sent.
2. **Validate**: run automated checks on the new batch. Does it have the expected columns and types? Are keys unique? Are prices positive? Is today's row count close to yesterday's? A batch that fails hard checks is **quarantined**, not loaded.
3. **Store**: transform validated data into the clean, standard form (UTC timestamps, permanent IDs, long format) and write it to the research store, typically partitioned Parquet or a database table.
4. **Serve**: give downstream users — research notebooks, backtests, live strategies — a stable interface, such as a function `get_prices(tickers, start, end, adjusted=True)` or a SQL view, so nobody reads raw files directly.

The separation matters because each stage fails differently. Ingestion fails when a vendor is late or an API changes. Validation catches bad content. Storage fails on disk or schema problems. Serving fails when users ask for something that does not exist. When stages are separate, a failure in one is visible and fixable without guessing where it came from.

![Pipeline stages ingest, validate, store, serve, with hard failures quarantined and soft failures alerting a human](/diagrams/stage-5/financial-data-engineering/07-pipeline-stages.svg)

### Step 2: Idempotency — rerunning must be safe

A process is **idempotent** if running it twice has the same effect as running it once. For a data pipeline, this means: if the job for 2024-03-01 runs again (because it crashed halfway, or the vendor re-sent corrected data), the store ends up with exactly one correct copy of 2024-03-01, not two copies and not a half-written mess.

Why it matters: pipelines *will* be rerun. Jobs time out, machines reboot, vendors publish corrections the next morning, and someone will backfill a year of history after fixing a bug. A non-idempotent pipeline that simply appends rows will create duplicates on every rerun, and duplicates silently double-count returns and volumes.

Three standard techniques:

- **Upsert on a natural key**: define the key that identifies a row, e.g. (date, perm_id). When loading, insert rows whose key is new and *replace* rows whose key already exists. A database primary key (Lesson 6) enforces this.
- **Overwrite by partition**: if storage is partitioned by date, the job for one date rewrites that whole partition. Rerunning simply rewrites it again with the same content.
- **Atomic writes**: write the new file to a temporary name, then rename it into place in one step. Readers see either the old version or the new one, never a half-written file.

### Step 3: Data quality checks

Validation checks fall into a few families. It helps to separate **hard** checks (fail the batch) from **soft** checks (load it but raise an alert for a human).

- **Schema**: expected columns exist with expected types. Hard.
- **Uniqueness**: no duplicate keys. Hard.
- **Validity**: prices positive; high at least as large as open, close and low; bid at most ask; volume non-negative. Hard for impossible values.
- **Completeness**: number of securities today versus a trailing average; fraction of missing fields. Soft if slightly off, hard if the file is half empty.
- **Freshness**: the newest timestamp is today's date, not a re-sent copy of yesterday's file. Hard — a stale file that passes every other check is one of the most dangerous failures, because everything looks normal.
- **Statistical**: returns beyond a large multiple of each stock's recent volatility, or a cross-sectional average return wildly out of line with the index. Soft: these may be real (a takeover, a crash), so a human decides.
- **Cross-source reconciliation**: compare closes against a second vendor and flag differences above a few basis points. Soft, but very effective at catching vendor errors.

Every check should log its result, so that when a strategy misbehaves you can see whether its input data raised any flags that day.

### Step 4: Scheduling, lineage and backfills

Pipelines run on a **schedule** (for example, 30 minutes after each exchange's close), usually managed by a workflow scheduler that knows dependencies: "run the feature job only after prices and corporate actions for that date have both loaded".

**Lineage** means recording, for every derived number, which raw inputs and which version of the code produced it. When a researcher asks "why did this stock's momentum change yesterday?", lineage lets you answer precisely. Keeping code in version control and stamping each output with the code version is the minimal form.

A **backfill** is rerunning the pipeline for historical dates, for instance after adding a new field or fixing a cleaning bug. Backfills are where non-idempotent pipelines explode, and where point-in-time discipline (Lesson 4) matters: a backfill that fetches *today's* version of fundamentals for 2018 creates exactly the revision lookahead that PIT data exists to prevent.

### Step 5: Free data sources, in general terms

When learning, you will not have a six-figure data budget. Broad categories of free or low-cost sources:

- **Public web APIs and libraries** that return daily prices for stocks, ETFs and FX. Convenient, but coverage of delisted companies is often poor (survivorship bias), corporate-action adjustments may be undocumented, and terms of use can restrict how data is used.
- **Central banks and statistics agencies** publish interest rates, yield curves, inflation and macro series, often with vintages. High quality and well documented.
- **Regulatory filing systems** (for example, a securities regulator's public database of company filings) give fundamentals straight from the source, with filing timestamps that serve as knowledge dates.
- **Exchanges** publish some free end-of-day data, contract specifications, and calendars.
- **Academic data libraries** publish factor returns and research portfolios, useful as benchmarks.
- **Broker APIs** often include historical bars for account holders.

Whatever the source, apply the same checks: Does it include delisted securities? How are splits and dividends handled? What time zone are timestamps in? Can data be revised, and are old versions kept? Treat a free source as untrusted until your own validation says otherwise.

### Step 6: What a good pipeline buys you

A well-built pipeline is boring: it runs every night, fails loudly when something is wrong, and can be rerun without fear. That boredom is valuable. Research built on it is reproducible — rerunning a notebook next month gives the same numbers — and the gap between backtest and live trading shrinks, because both read the same data through the same serving layer. Many quant firms say most of the edge of a new team comes not from a clever model but from getting this infrastructure right early.

## Examples

### Example 1: A validator and an idempotent upsert

```python
import pandas as pd

def validate(df):
    issues = []
    if df.duplicated(["date", "ticker"]).any():
        issues.append("duplicate (date, ticker) keys")
    if df["close"].isna().any():
        issues.append("missing close")
    if (df["close"] <= 0).any():
        issues.append("non-positive close")
    if (df["high"] < df[["open", "close"]].max(axis=1)).any():
        issues.append("high below open/close")
    if (df["volume"] < 0).any():
        issues.append("negative volume")
    return issues

def upsert(store, batch):
    combined = pd.concat([store, batch], ignore_index=True)
    combined = combined.drop_duplicates(["date", "ticker"], keep="last")
    return combined.sort_values(["ticker", "date"]).reset_index(drop=True)

cols = ["date", "ticker", "open", "high", "close", "volume"]
batch = pd.DataFrame([
    ["2024-02-01", "AAA", 10.0, 10.4, 10.2, 5000],
    ["2024-02-01", "BBB", 50.0, 50.9, 50.5, 1200],
], columns=cols)
bad = pd.DataFrame([
    ["2024-02-02", "AAA", 10.2, 10.1, 10.3, 4000],
    ["2024-02-02", "AAA", 10.2, 10.5, 10.3, 4000],
], columns=cols)

print("batch issues:", validate(batch))
print("bad issues:", validate(bad))
store = batch.copy()           # first load
store = upsert(store, batch)   # re-run the same load
print("rows after loading twice:", len(store))
```

Output:

```
batch issues: []
bad issues: ['duplicate (date, ticker) keys', 'high below open/close']
rows after loading twice: 2
```

The good batch passes. The bad batch fails two hard checks: a duplicated key, and a high of 10.1 below the close of 10.3. Loading the good batch twice leaves 2 rows, not 4: the upsert keeps one row per key, preferring the newest (`keep="last"`), so a corrected re-send from the vendor would replace the old values. A plain `pd.concat` would have produced 4 rows and double-counted every volume.

### Example 2: Designing checks for a daily equity file

A vendor sends one file per day with about 3,000 US stocks. A reasonable check list:

1. Hard: columns (date, ticker, open, high, low, close, volume) present with numeric prices.
2. Hard: every row's date equals the expected trading date (freshness); no duplicate tickers.
3. Hard: all prices positive; low at most min(open, close) and high at least max(open, close).
4. Soft: row count within 2% of the trailing 20-day average (a new listing or delisting changes it slightly; 1,500 rows means a truncated file — make that hard).
5. Soft: any stock whose absolute return exceeds 8 times its trailing 60-day daily volatility goes to a review queue.
6. Soft: the equal-weighted average return is within 0.5 percentage points of the broad index return.

Hard failures stop downstream jobs, so strategies trade on yesterday's data rather than wrong data — a deliberate choice, because a stale-but-correct input usually costs less than a wrong one.

### Example 3: Why appending breaks on rerun

A job appends each day's 3,000 rows to a table without a key. On 2024-03-04 it crashes after writing 1,800 rows and is rerun, writing all 3,000. The table now has 4,800 rows for that date: 1,800 stocks appear twice. A backtest computing the average daily return weights those stocks double; a volume-based liquidity filter sees their volume doubled. Nothing errors. With a (date, ticker) primary key the rerun would either replace the partial rows (upsert) or be rejected loudly; with date partitioning, the rerun would overwrite the 2024-03-04 partition and leave exactly 3,000 rows.

## Problems

**Problem 1.** Define idempotency in one sentence and explain why "append new rows" is not idempotent while "overwrite the partition for the run date" is.

**Problem 2.** Classify each check as hard (reject the batch) or soft (alert only), and justify: (a) a stock's return is 45% today; (b) the file's newest date equals yesterday's date; (c) the `volume` column is missing; (d) 2 of 3,000 stocks have missing close; (e) the file has 2,950 rows versus a typical 3,000.

**Problem 3.** A vendor re-sends corrected closes for last Tuesday on Thursday morning. Describe how your pipeline should handle this so that research and backtests use the corrected data, and what you should record.

**Problem 4.** A free price API gives adjusted closes for all stocks currently listed. List three problems with using it directly for a 15-year cross-sectional backtest.

**Problem 5.** Your nightly feature job ran at 21:00 but the corporate-actions file for that day only arrived at 21:30, so a stock's split was not applied and its momentum feature showed a $-50\%$ return. What pipeline mechanism prevents this?

## Solutions

**Solution 1.** An operation is idempotent if applying it more than once gives the same result as applying it once. Appending adds rows every time it runs, so a second run creates duplicates. Overwriting the run date's partition replaces its content with the same content on a second run, so the final state is identical.

**Solution 2.** (a) Soft: large moves happen (takeovers, bankruptcies); send it for review, possibly checking a second source. (b) Hard: a stale file would make everything look normal while being a day old; freshness failures must stop the pipeline. (c) Hard: schema violation; downstream code will fail or silently misbehave. (d) Soft, usually: load the rest, mark those two as missing and investigate; if it were 500 stocks it would be hard. (e) Soft: a 1.7% shortfall could be delistings or a partial file; alert, and compare against known corporate actions. A threshold decides where soft becomes hard.

**Solution 3.** Ingest the corrected file as a new raw record (keeping the original too, with both fetch timestamps). Validate it, then upsert on (date, perm_id) — or overwrite Tuesday's partition — so the store holds the corrected values. Rerun dependent jobs (features, adjusted prices) for Tuesday and later dates that depend on it. Record the correction in lineage: what changed, when it was received. For point-in-time purposes, note that a live strategy on Tuesday and Wednesday used the uncorrected values; a PIT-faithful backtest may want to reproduce that.

**Solution 4.** (1) Survivorship bias: companies that were delisted, acquired or went bankrupt are missing, so returns are overstated. (2) Adjusted prices change as new events occur and the adjustment method may be undocumented, so results are not reproducible and price-level filters are distorted (Lesson 3). (3) No point-in-time information: no identifier history, ticker changes may split or merge histories, and there is no record of when data was published or revised. Also possible: unknown time zone conventions and terms-of-use restrictions.

**Solution 5.** Dependency-aware scheduling: the feature job for date $t$ should run only after all its inputs for date $t$ (prices *and* corporate actions) have loaded and passed validation, instead of at a fixed clock time. A freshness check on the corporate-actions input (its newest date must equal $t$) enforces this. A statistical soft check (a return beyond many standard deviations on a stock with no news) would also have flagged it.
