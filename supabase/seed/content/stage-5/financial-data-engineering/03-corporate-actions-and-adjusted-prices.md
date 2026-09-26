---
title: "Corporate Actions and Adjusted Prices"
order: 3
est_minutes: 32
---

## Theory

Download the raw closing prices of almost any long-lived stock and compute daily returns, and you will find days where the stock "lost" 50% or 75% with no news at all. Those are not crashes. They are **corporate actions**: events a company initiates that change its share count or pay cash to shareholders, and so change the quoted price without changing what a shareholder owns. If you feed raw prices into a backtest, the backtest will trade on these fake moves. This lesson shows how to remove them.

### Step 1: Stock splits — same pie, more slices

In a **2-for-1 split**, every share becomes two shares. A shareholder with 100 shares at 200 (worth 20,000) now has 200 shares at about 100 (still worth 20,000). Companies split to keep the share price in a convenient range. A **reverse split** does the opposite: 1-for-10 turns ten shares into one.

Define the **split ratio** $k$ as new shares per old share: $k = 2$ for a 2-for-1 split, $k = 0.1$ for a 1-for-10 reverse split. The price falls by a factor of about $k$ on the **ex-date**, the first day the stock trades on the new share basis.

The raw return that day looks like $100/200 - 1 = -50\%$. The shareholder's true return is about zero.

### Step 2: Cash dividends — value leaves the company

A **cash dividend** of $D$ per share transfers cash from the company to shareholders. Four dates matter; for price data only one does: the **ex-dividend date**. Anyone who buys on or after the ex-date does not receive the dividend, so the price falls by roughly $D$ at the open of that day.

Example: the stock closes at 104 the day before the ex-date and pays a 1.50 dividend. If nothing else happens, it opens around 102.50. A raw-price return says $-1.44\%$. The shareholder's true return is zero: they lost 1.50 in share price and gained 1.50 in cash.

Dividends are smaller than splits but they are persistent. A stock yielding 3% a year that you measure on raw prices will understate its return by about 3% every year. Over 20 years that compounds into a large error, and it distorts comparisons between high-yield and low-yield stocks (think value versus growth).

### Step 3: The goal — a series whose returns are true shareholder returns

We want an **adjusted price** series $\tilde P_t$ such that the simple return $\tilde P_t/\tilde P_{t-1} - 1$ equals the **total return** of holding the stock: price change, plus dividends received, accounting for splits.

The one-day total return from $t-1$ to $t$, when day $t$ is an ex-date with split ratio $k_t$ and dividend $D_t$ (per new share), is

$$R_t = \frac{k_t P_t + D_t}{P_{t-1}} - 1$$

The logic: one old share becomes $k_t$ new shares, each worth $P_t$; any dividend is received in cash. On a normal day $k_t = 1$ and $D_t = 0$, and this is the ordinary return. (For simplicity we treat the dividend as paid per share held at the ex-date and ignore the rare case of both events on the same day.)

### Step 4: Back-adjustment — rescale the past, keep today's price

The industry-standard approach is **back-adjustment**: leave the most recent prices untouched, and multiply every price *before* each ex-date by a factor that removes the jump.

For a split with ratio $k$, the factor for all earlier prices is $1/k$. After a 2-for-1 split, pre-split prices are halved, so 200 becomes 100, lined up with the new basis.

For a dividend $D$ on ex-date $t$, the factor for all earlier prices is

$$f = 1 - \frac{D}{P_{t-1}}$$

where $P_{t-1}$ is the raw close on the day before the ex-date. With $D = 1.50$ and $P_{t-1} = 104$, $f = 1 - 1.50/104 \approx 0.985577$. Scaling 104 by $f$ gives 102.50, so the adjusted series shows no drop on the ex-date. This is a **multiplicative** adjustment: it preserves percentage returns everywhere else, which is what you want for return-based research.

When there are several events, factors multiply. The **cumulative adjustment factor** on date $s$ is the product of the event factors of every ex-date strictly after $s$:

$$\tilde P_s = P_s \prod_{t > s} f_t$$

and on and after the last event, the factor is 1.

![Raw close shows a fake âˆ’49.5% drop at a 2-for-1 split; the back-adjusted series shows the true, smooth returns](/diagrams/stage-5/financial-data-engineering/03-raw-vs-adjusted.svg)

### Step 5: What adjusted prices are and are not

Adjusted prices are a *return-preserving* series. Their level is not a price anyone ever traded at. Three consequences:

1. **Adjusted history changes.** Every new dividend rescales all earlier prices. If you store adjusted prices and re-download next month, the old numbers will differ. Store raw prices plus a table of corporate actions, and compute adjustments on demand (Lesson 6 and Lesson 7).
2. **Price-level features break.** A rule like "buy stocks under 5" or a feature like "distance from the 52-week high in currency units" must use raw prices (or be scale-free). Using adjusted prices from 2010 would make a stock look like it traded at 3 when it really traded at 30.
3. **Volume must be adjusted inversely for splits.** After a 2-for-1 split, twice as many shares trade for the same economic activity. Pre-split volume should be multiplied by $k$ to be comparable. (Dollar volume needs no split adjustment.)

A **total return index** is the same information presented forward: start at 1 (or 100) and compound the daily total returns $R_t$:

$$\text{TRI}_t = \text{TRI}_{t-1} (1 + R_t)$$

It is the growth of one unit invested with dividends reinvested. Index providers publish both **price return** and **total return** versions of the same index; the gap between them over decades is large.

### Step 6: Other corporate actions

Splits and cash dividends cover most days, but not all:

- **Special dividends** — large one-off payments — use the same dividend formula.
- **Spin-offs**: the company distributes shares of a subsidiary. The parent's price drops by the value of the spun-off shares; treat that value like a dividend in the factor.
- **Mergers and delistings**: a stock may stop trading, with holders receiving cash or other shares. The final return (including a delisting return, which can be very negative for bankruptcies) must be recorded, or your data has **survivorship bias** — only the winners remain.
- **Rights issues** and **stock dividends** have their own adjustment formulas, built on the same principle: what does one old share turn into?

Data vendors differ in how they handle these edge cases, which is one reason two sources can give different adjusted histories for the same stock. When a desk switches vendors, reconciling adjusted returns is a standard first task.

## Examples

### Example 1: Back-adjusting a series with a split and a dividend

Six days of raw closes. A 2-for-1 split goes ex on the third day, and a 1.50 dividend goes ex on the fifth day.

```python
import pandas as pd

dates = pd.date_range("2024-06-03", periods=6, freq="B")
px = pd.DataFrame({"close": [200.0, 204.0, 103.0, 104.0, 102.5, 104.0]}, index=dates)
px["split"] = [1, 1, 2, 1, 1, 1]          # 2-for-1 split, ex-date 3rd day
px["div"] = [0, 0, 0, 0, 1.5, 0]          # 1.50 cash dividend, ex-date 5th day

prev = px["close"].shift(1)
# Per-event factor applied to every price BEFORE the ex-date
event = (1 / px["split"]) * (1 - px["div"] / prev).fillna(1)
# Cumulative factor: product of all events strictly after each date
factor = event[::-1].cumprod()[::-1].shift(-1).fillna(1)
px["adj_close"] = px["close"] * factor

px["raw_ret"] = px["close"].pct_change()
px["adj_ret"] = px["adj_close"].pct_change()
px["tr_ret"] = (px["close"] * px["split"] + px["div"]) / prev - 1
print(px[["close", "adj_close", "raw_ret", "adj_ret", "tr_ret"]].round(4))
```

Output:

```
            close  adj_close  raw_ret  adj_ret  tr_ret
2024-06-03  200.0    98.5577      NaN      NaN     NaN
2024-06-04  204.0   100.5288   0.0200   0.0200  0.0200
2024-06-05  103.0   101.5144  -0.4951   0.0098  0.0098
2024-06-06  104.0   102.5000   0.0097   0.0097  0.0097
2024-06-07  102.5   102.5000  -0.0144   0.0000  0.0000
2024-06-10  104.0   104.0000   0.0146   0.0146  0.0146
```

The raw return on the split day is $-49.5\%$, and on the dividend day $-1.4\%$: both fake. The adjusted returns match the total-return formula from Step 3 on every day. The two most recent prices are unchanged, as back-adjustment promises. The first price is scaled by $0.5 \times 0.985577$, giving 98.5577.

The trick in the `factor` line: reversing the series, taking a cumulative product, and reversing back gives, for each date, the product of the event factors on that date and after it. Shifting by one then gives "strictly after".

### Example 2: The cost of ignoring dividends

A stock's price goes from 50 to 50 over 10 years (zero price return) while paying a dividend yield of 4% a year, reinvested. The total return index grows by roughly $1.04^{10} \approx 1.48$, a 48% gain. A backtest on raw prices would record 0% — and would systematically rank high-dividend stocks as worse than they are.

### Example 3: Reverse split by hand

A stock closes at 0.80, then executes a 1-for-10 reverse split ($k = 0.1$) and closes at 8.20 on the ex-date. Raw return: $8.20/0.80 - 1 = 925\%$. Total return: $(0.1 \times 8.20)/0.80 - 1 = 0.82/0.80 - 1 = 2.5\%$. Back-adjustment factor for earlier prices: $1/k = 10$, so 0.80 becomes 8.00, and the adjusted return is $8.20/8.00 - 1 = 2.5\%$. A momentum strategy on raw prices would have "discovered" a 925% winner.

## Problems

**Problem 1.** A stock closes at 90, then goes ex on a 3-for-1 split and closes at 30.60. Compute the raw return and the true total return.

**Problem 2.** A stock closes at 80 the day before its ex-dividend date. The dividend is 2.00. What back-adjustment factor applies to earlier prices? If the ex-date close is 78.40, what is the total return that day?

**Problem 3.** Adjusted prices are computed with two events after date $s$: a dividend factor of 0.99 and a 2-for-1 split. If the raw price on date $s$ is 150, what is the adjusted price?

**Problem 4.** Your team stores daily *adjusted* closes in a database and appends new days each night. Six months later, a colleague's backtest gives different results from yours on the same historical period. Give the most likely cause and the fix.

**Problem 5.** A screen selects "stocks with price below 10" using back-adjusted prices over 2005–2024. Explain the bias this introduces.

**Problem 6.** Pre-split daily volume was 2 million shares. The stock then does a 4-for-1 split. What split-adjusted volume should be shown for the pre-split days, and why do dollar volumes need no adjustment?

## Solutions

**Solution 1.** Raw return: $30.60/90 - 1 = -66\%$. Total return with $k = 3$: $3 \times 30.60/90 - 1 = 91.80/90 - 1 = 2\%$.

**Solution 2.** Factor $f = 1 - 2.00/80 = 0.975$. Total return $= (78.40 + 2.00)/80 - 1 = 80.40/80 - 1 = 0.5\%$. Check via adjustment: the previous close becomes $80 \times 0.975 = 78.00$, and $78.40/78.00 - 1 \approx 0.51\%$ — close but not identical. The factor method measures the ex-date move against the ex-dividend value $80 - 2 = 78$, while the direct formula measures price plus cash against 80. The two agree exactly only when the ex-date move is zero (as in Example 1); otherwise the gap is second order and both conventions are in common use.

**Solution 3.** Split factor $1/2 = 0.5$. Cumulative factor $0.99 \times 0.5 = 0.495$. Adjusted price $150 \times 0.495 = 74.25$.

**Solution 4.** Each new dividend or split rescales all prior adjusted prices. Rows stored before the event were adjusted only for events known at that time; rows fetched after are adjusted for later events too. The stored table mixes different adjustment bases, and two people who downloaded at different times see different histories. Fix: store raw prices and a corporate-actions table, and compute adjusted prices (or returns) on demand from those; or store daily total returns, which never change after the fact.

**Solution 5.** Back-adjusted prices in early years are scaled down by all later dividends and splits. A stock that traded at 60 in 2005 and later split 8-for-1 appears at about 7.50 in 2005 in adjusted terms, so the screen would include it even though it never traded below 10. Worse, the stocks most scaled down are the ones that later split — typically those that went up a lot — so the screen quietly picks future winners: lookahead bias. Use raw prices for price-level rules.

**Solution 6.** Multiply pre-split volume by $k = 4$: 8 million shares, which puts it on the same share basis as post-split volume. Dollar volume is price times shares; the split multiplies shares by 4 and divides price by 4, so the product is unchanged.
