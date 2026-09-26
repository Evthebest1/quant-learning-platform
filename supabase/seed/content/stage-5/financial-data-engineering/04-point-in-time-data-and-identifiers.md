---
title: "Point-in-Time Data and Security Identifiers"
order: 4
est_minutes: 34
---

## Theory

A backtest asks a counterfactual question: "If I had run this strategy in 2015, what would have happened?" To answer honestly, every decision in the simulation must use only what was knowable at that moment. Data that records *when* each fact became known is called **point-in-time** (PIT) data. This lesson covers the two places where PIT errors hide most often: identifying which company a record belongs to, and knowing when a number was published.

### Step 1: Tickers are not identities

A **ticker** is the short symbol a stock trades under on an exchange. It feels like a unique ID, but it is not:

- Companies **change tickers** after rebrands or mergers. Research keyed on the new ticker can miss years of history filed under the old one.
- Tickers get **reused**. When a company is delisted, its symbol can later be assigned to a completely unrelated company. Join on ticker alone and you can silently splice two companies' price histories together.
- The same ticker can mean different things on **different exchanges**.

If you build a universe from "today's tickers" and look them up in history, you also get **survivorship bias**: you only see companies that exist today, and all the ones that went bankrupt or were acquired vanish from your backtest. Returns look better than they really were.

![Timeline of ticker FBX: first on permanent ID 1001 until it becomes MTX, later reassigned to a new company 1002](/diagrams/stage-5/financial-data-engineering/04-ticker-reuse.svg)

### Step 2: Identifier systems

Because tickers are unstable, the industry uses several layers of identifiers:

- **CUSIP**: a 9-character code used for North American securities, assigned to a specific security issue.
- **ISIN** (International Securities Identification Number): a 12-character global code — a 2-letter country prefix, a 9-character national code (for US securities, the CUSIP), and a check digit.
- **SEDOL**: a 7-character code widely used for UK and some international listings.
- **FIGI**: an open identifier for financial instruments, including specific listings on specific exchanges.
- **Permanent IDs**: many data vendors assign their own internal ID that never changes and is never reused, for the life of a security (a well-known academic database calls these PERMNOs).

Even CUSIPs and ISINs can change after certain corporate events, so the robust practice is: key all internal data on a permanent ID, and keep a **security master** table that maps external identifiers to the permanent ID *with validity dates*.

### Step 3: The security master as a time-versioned table

A security master row looks like: permanent ID, identifier value (ticker, CUSIP, ...), valid-from date, valid-to date. To resolve a ticker you must also say *on what date*:

"Which security was ticker FBX on 2021-03-01?" may have a different answer from "Which security was FBX on 2024-03-01?"

This is the pattern of **as-of lookups**: find the row whose validity interval contains the query date. Every join between vendor data (usually keyed on ticker or ISIN) and your internal data should go through this mapping, dated at the record's own date.

### Step 4: Reporting lags — period date versus knowledge date

Every fundamental figure has at least two dates:

- The **period end**: the last day of the quarter the number describes, e.g. 31 March.
- The **report date** (or **announcement date**, **filing date**): the day the number became public, typically a few weeks later.

A strategy on 15 April cannot know Q1 earnings if they are released on 2 May. But a naive join that matches prices to fundamentals by period end hands the strategy those earnings two weeks early. Earnings announcements move prices, so this leak is exactly the information the strategy should not have: backtest returns get inflated by knowledge nobody had. This is **lookahead bias**, which you met in Backtesting and Strategy Evaluation, arriving through the data instead of the code.

**Revisions** add a third date. Companies restate figures; economic data such as GDP is revised repeatedly. A PIT database keeps every **vintage**: the value as first reported, and each revision with its own knowledge date. A non-PIT database overwrites old values with the latest ones, so the backtest sees corrected numbers that were not available at the time.

When the exact report date is unknown, a conservative fallback is a fixed **reporting lag**: assume quarterly numbers are usable only, say, 90 days after period end. Crude, but it errs on the safe side.

![Price dates between the Q1 period end on 31 March and the report on 2 May: joining on period end leaks EPS before it was known](/diagrams/stage-5/financial-data-engineering/04-period-end-vs-report-date.svg)

### Step 5: As-of joins

The operation that combines a daily price table with a sparse, irregular fundamentals table is the **as-of join**: for each price row at time $t$, take the most recent fundamentals row whose knowledge date is $\le t$.

In pandas this is `pd.merge_asof`. The rules to remember:

1. Both tables must be **sorted** by their join key.
2. The default direction is `"backward"`: take the last right-row at or before the left-row's time. That is what PIT requires. Never use `"forward"` or `"nearest"` for knowledge-dated data — both can pick a future row.
3. Use `by="perm_id"` (or similar) to match within each security.
4. Join on the **knowledge date**, not the period date.
5. Decide whether equality is allowed. If the report date is a day and prices are daily closes, earnings released *after* the close on day $t$ should not be usable at the close of $t$. Either shift report dates to the next trading day, or pass `allow_exact_matches=False`.

A `tolerance` argument can cap how stale a match can be, so a company that stops reporting does not carry a two-year-old number forward forever.

### Step 6: What this means on a desk

PIT discipline is unglamorous, and it separates real alpha from backtest alpha. A common experience in quant research: a signal built on fundamentals looks excellent, then collapses when switched from a current-snapshot database to a PIT one. Many firms pay heavily for PIT versions of fundamental and index-membership data for exactly this reason. Index membership is itself PIT data: "the S&P 500 constituents in 2010" is a different list from today's, and using today's list is survivorship bias.

## Examples

### Example 1: Joining earnings on the wrong date

Prices on four dates, and two quarters of EPS (earnings per share) with their period ends and report dates.

```python
import pandas as pd

prices = pd.DataFrame({
    "date": pd.to_datetime(["2024-03-28", "2024-04-15", "2024-04-30", "2024-05-10"]),
    "close": [50.0, 51.0, 49.5, 55.0],
})
fundamentals = pd.DataFrame({
    "period_end": pd.to_datetime(["2023-12-31", "2024-03-31"]),
    "report_date": pd.to_datetime(["2024-02-08", "2024-05-02"]),
    "eps": [1.10, 1.45],
})

# WRONG: joins on the quarter the numbers describe
wrong = pd.merge_asof(prices, fundamentals.sort_values("period_end"),
                      left_on="date", right_on="period_end")
# RIGHT: joins on the day the numbers became public
right = pd.merge_asof(prices, fundamentals.sort_values("report_date"),
                      left_on="date", right_on="report_date")
out = prices.assign(eps_wrong=wrong["eps"], eps_right=right["eps"])
print(out)
```

Output:

```
        date  close  eps_wrong  eps_right
0 2024-03-28   50.0       1.10       1.10
1 2024-04-15   51.0       1.45       1.10
2 2024-04-30   49.5       1.45       1.10
3 2024-05-10   55.0       1.45       1.45
```

On 15 and 30 April the wrong join already "knows" the Q1 EPS of 1.45, which was published on 2 May. Notice the price jumped from 49.5 to 55.0 after the release. A strategy that bought on 30 April because EPS rose from 1.10 to 1.45 would capture that jump in the backtest — and could never have done so in reality.

### Example 2: Resolving a reused ticker

Company 1001 traded as FBX until it renamed itself MTX in June 2022. In January 2023 an unrelated company, 1002, listed under the now-free symbol FBX.

```python
import pandas as pd

master = pd.DataFrame({
    "perm_id": [1001, 1001, 1002],
    "ticker": ["FBX", "MTX", "FBX"],
    "valid_from": pd.to_datetime(["2015-01-01", "2022-06-09", "2023-01-17"]),
    "valid_to": pd.to_datetime(["2022-06-08", "2099-12-31", "2099-12-31"]),
})

def resolve(ticker, date):
    d = pd.Timestamp(date)
    hit = master[(master["ticker"] == ticker) & (master["valid_from"] <= d) & (d <= master["valid_to"])]
    return int(hit["perm_id"].iloc[0]) if len(hit) else None

print(resolve("FBX", "2021-03-01"), resolve("FBX", "2024-03-01"), resolve("MTX", "2021-03-01"))
```

Output:

```
1001 1002 None
```

"FBX" means company 1001 in 2021 and company 1002 in 2024. "MTX" did not exist in 2021, so an analyst who looks up today's ticker MTX in 2021 finds nothing and loses the company's early history. The far-future `valid_to` of 2099-12-31 is a common convention for "still valid".

### Example 3: Applying a conservative lag

You only have period-end dates. Apply a fixed lag of 45 calendar days for quarterly figures and 90 days for annual ones (annual reports take longer). A Q3 figure for the quarter ending 30 September becomes usable on 14 November; an annual figure for the year ending 31 December becomes usable on 31 March (30 March in a leap year). You will sometimes use a number a few weeks later than necessary, which costs a little signal — but you will never use one before it existed. Lateness is a small, known cost; lookahead is an unbounded, hidden one.

## Problems

**Problem 1.** An ISIN is US0378331005. What does the prefix tell you, and which part is the CUSIP?

**Problem 2.** A company's fiscal quarter ends 30 June and results are released on 29 July after the market close. Prices are daily closes. What is the first date whose close may use these results? How would you implement that with `merge_asof`?

**Problem 3.** A researcher builds a universe from "all companies currently in the index" and backtests from 2005. Name the bias and explain its direction (optimistic or pessimistic).

**Problem 4.** A GDP figure for Q1 is first released on 25 April as 2.0% annualised growth, and revised on 30 May to 1.3%. A macro strategy on 10 May uses 1.3%. What went wrong, and what data structure prevents it?

**Problem 5.** Explain why `merge_asof(..., direction="nearest")` is dangerous for joining report-dated fundamentals onto daily prices.

**Problem 6.** A stock stopped filing reports in 2019 but kept trading until 2021. Your as-of join gives it a 2019 book value in every row through 2021. What `merge_asof` argument limits this, and what value would you choose for quarterly data?

## Solutions

**Solution 1.** "US" is the country code (United States). The next 9 characters, 037833100, are the CUSIP. The final character, 5, is a check digit.

**Solution 2.** The release comes after the 29 July close, so the 29 July close cannot use it. The first usable close is 30 July (the next trading day). Implementation: shift each report date to the next trading day before joining (the knowledge date becomes 30 July), then use the default backward `merge_asof`; or keep the 29 July date and pass `allow_exact_matches=False`, which requires the report date to be strictly before the price date.

**Solution 3.** Survivorship bias. Companies in the index today are those that survived and usually grew; companies that went bankrupt, shrank out of the index, or were acquired are missing. The backtest therefore overstates returns: it is optimistic. Fix with PIT index membership.

**Solution 4.** The strategy used a revised value that was not known until 30 May; on 10 May only the first release, 2.0%, existed. This is lookahead via revisions. A vintage (PIT) table storing each value with its knowledge date — (Q1, 2.0%, known 25 April) and (Q1, 1.3%, known 30 May) — with an as-of join on the knowledge date returns 2.0% on 10 May.

**Solution 5.** "Nearest" picks the closest row in either direction. A price on 28 April with reports on 8 February and 2 May would match the 2 May report (4 days away rather than 80), handing the strategy numbers published in the future. Only `direction="backward"` is safe for knowledge-dated data.

**Solution 6.** The `tolerance` argument, e.g. `tolerance=pd.Timedelta(days=120)`. Quarterly figures should refresh roughly every 90 days, so about 120 days allows a late filing but turns a stale value into a missing value (NaN) once the company stops reporting, so you can drop or flag it.
