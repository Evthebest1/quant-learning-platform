---
title: "Types of Financial Data"
order: 1
est_minutes: 30
---

## Theory

Every model in the previous four stages assumed you already had clean numbers: a return series, a covariance matrix, a yield curve. In practice, a large share of a quant's working week goes into getting those numbers. Before you can clean or store data, you need a map of what kinds of financial data exist, how often each one updates, and what each costs. That map is this lesson.

### Step 1: Prices — the data everyone starts with

The simplest dataset is one number per instrument per day: the **closing price**. Most free sources give you slightly more, a daily **OHLCV bar**:

- **Open**: the first traded price of the day.
- **High** and **Low**: the highest and lowest traded prices.
- **Close**: the last price, usually from the closing auction on an exchange.
- **Volume**: the total number of shares (or contracts) traded.

One stock over 20 years is about 5,000 rows of five numbers — small enough for a spreadsheet. A universe of 3,000 US stocks over the same period is about 15 million rows, still easy for pandas on a laptop. This is why daily data is where most research begins: it is cheap, compact, and good enough for strategies that hold positions for days or weeks.

The catch is that a daily bar throws away almost everything that happened during the day. You know the stock closed at 100, but not whether you could have actually bought at 100, how wide the spread was, or how much it moved in the last ten minutes.

### Step 2: Quotes and trades — what actually happens intraday

Recall the limit order book from Market Microstructure in Stage 2. Two separate event streams come out of it:

- **Quotes**: every change to the best bid or best ask (and their sizes). This is sometimes called **top-of-book** or **level 1** data. A single liquid stock can generate hundreds of thousands of quote updates per day.
- **Trades** (also called **prints** or the **tape**): every executed transaction, with a timestamp, price, and size.

Collectively, event-by-event data like this is called **tick data**. Going one level deeper, **depth-of-book** or **level 2/3** data records every order at every price level — every add, cancel, and modify. That is what high-frequency market makers consume.

From quotes you get two quantities you cannot get from daily bars:

$$\text{mid} = \frac{\text{bid} + \text{ask}}{2}, \qquad \text{spread (bps)} = \frac{\text{ask} - \text{bid}}{\text{mid}} \times 10^4$$

A **basis point** (bp) is one hundredth of a percent. A 2 bp spread on a 100 stock is 0.02 in price. For a strategy that trades often, the spread is a direct cost on every round trip, so a researcher who ignores it is optimising a fantasy.

From trades you can compute the **VWAP** (volume-weighted average price):

$$\text{VWAP} = \frac{\sum_i p_i q_i}{\sum_i q_i}$$

where $p_i$ is the price and $q_i$ the size of trade $i$. Execution desks benchmark their fills against VWAP all day long; you will meet it again in Execution Algorithms.

![Bid and ask stepping over 2.5 seconds with trades as dots sized by volume, including 500 shares printed at the bid](/diagrams/stage-5/financial-data-engineering/01-quotes-and-trades.svg)

### Step 3: Fundamentals — the accounting view

**Fundamental data** comes from company financial statements: revenue, earnings, book value, debt, cash flow. Ratios built from it — price-to-earnings, book-to-market, return on equity — are the raw material for the factor models from Portfolio Theory and Risk.

Two features make fundamentals tricky. First, they are **low frequency**: most companies report quarterly, so a figure stays unchanged for about 63 trading days. Second, they arrive **late and get revised**. The quarter ending 31 March is typically reported weeks later, and a number can be restated months after that. The question "what did the market know on date $t$?" is not trivial, and Lesson 4 is entirely about answering it correctly.

### Step 4: Reference data — the plumbing nobody notices until it breaks

**Reference data** describes instruments rather than prices: which exchange a stock trades on, its currency, sector classification, lot size, tick size, trading calendar, the expiry and strike of an option, the coupon schedule of a bond. It also includes **corporate actions** (splits, dividends, mergers, covered in Lesson 3) and **identifiers** (tickers and permanent IDs, covered in Lesson 4).

Reference data is dull, and it is the most common source of silent bugs. If your system thinks a futures contract has a multiplier of 50 when it is really 5, every P&L number is off by a factor of ten. Firms have whole teams, often called a **security master** team, whose only job is to keep this data right.

### Step 5: Alternative data — everything else

**Alternative data** is any dataset that is not prices, quotes, or filed financials but might predict them. Examples: credit-card transaction panels, satellite images of car parks or oil tanks, shipping and flight tracking, web traffic, app downloads, job postings, and text from news or earnings-call transcripts.

The appeal is simple: if everyone uses the same price and fundamental data, edges from it get competed away. A dataset few people have may still contain unpriced information. The costs are equally clear. Alternative data is often expensive (six figures a year is common), has a short history (a few years, which makes backtests statistically weak — recall the standard-error argument from Backtesting and Strategy Evaluation), covers only part of the universe, and needs heavy processing before it becomes a number you can put in a regression. Legal and compliance review is also mandatory: data that contains personal information or was obtained improperly is a real regulatory risk.

### Step 6: The frequency–cost–effort tradeoff

Put the categories side by side:

| Data | Typical frequency | Rows per stock per year | Relative cost | Main use |
|---|---|---|---|---|
| Daily OHLCV | 1 per day | about 250 | free to cheap | medium/long-horizon signals, risk |
| Minute bars | 390 per day (US) | about 100,000 | cheap to moderate | intraday research, execution |
| Trades and quotes | event-driven | tens of millions | expensive | microstructure, HFT, cost models |
| Fundamentals | quarterly | 4 (plus revisions) | moderate | factor models |
| Alternative | varies | varies | often very expensive | niche signals |

More granular data is not automatically better. It costs more to buy, far more to store and clean, and it only pays off if your strategy's horizon needs it. A monthly-rebalanced value strategy gains nothing from tick data. A market maker cannot survive without it. The first question on any desk is not "what data can we get?" but "what horizon are we trading, and what is the coarsest data that still answers our question?"

A practical rule: always know the **timestamp semantics** of every field. Is a daily close stamped at 16:00 local time, at midnight UTC, or just a date with no time at all? Is a fundamental figure stamped with the quarter it describes or the day it was published? Most data disasters in this module come back to a timestamp that meant something other than what the researcher assumed.

## Examples

### Example 1: From quotes to mid and spread, and from trades to a bar

A tiny slice of a quote and trade feed:

```python
import pandas as pd

quotes = pd.DataFrame({
    "time": pd.to_datetime(["2024-03-01 09:30:00.10", "2024-03-01 09:30:00.45",
                            "2024-03-01 09:30:01.20", "2024-03-01 09:30:02.05"]),
    "bid": [100.00, 100.01, 100.02, 100.01],
    "ask": [100.02, 100.03, 100.03, 100.04],
})
trades = pd.DataFrame({
    "time": pd.to_datetime(["2024-03-01 09:30:00.30", "2024-03-01 09:30:00.90",
                            "2024-03-01 09:30:01.50", "2024-03-01 09:30:02.40"]),
    "price": [100.02, 100.01, 100.03, 100.04],
    "size": [200, 500, 100, 300],
})

quotes["mid"] = (quotes["bid"] + quotes["ask"]) / 2
quotes["spread_bps"] = (quotes["ask"] - quotes["bid"]) / quotes["mid"] * 1e4
print(quotes[["bid", "ask", "mid", "spread_bps"]].round(3))

bar = {
    "open": trades["price"].iloc[0],
    "high": trades["price"].max(),
    "low": trades["price"].min(),
    "close": trades["price"].iloc[-1],
    "volume": trades["size"].sum(),
    "vwap": (trades["price"] * trades["size"]).sum() / trades["size"].sum(),
}
print({k: round(float(v), 4) for k, v in bar.items()})
```

Output:

```
      bid     ask      mid  spread_bps
0  100.00  100.02  100.010       2.000
1  100.01  100.03  100.020       2.000
2  100.02  100.03  100.025       1.000
3  100.01  100.04  100.025       2.999
{'open': 100.02, 'high': 100.04, 'low': 100.01, 'close': 100.04, 'volume': 1100.0, 'vwap': 100.0218}
```

The four trades collapse into one OHLCV bar plus VWAP. Notice what is lost: the bar cannot tell you the spread was 1 to 3 bp, or that the 500-share trade happened at the bid (a seller crossing the spread). That information lives only in the tick data.

### Example 2: Sizing a storage budget

A desk wants trades and quotes for 500 stocks, 5 years. Suppose each stock averages 300,000 quote updates and 40,000 trades per day, each record about 40 bytes uncompressed. Per day: $500 \times 340{,}000 \times 40 \approx 6.8 \times 10^9$ bytes, about 6.8 GB. Over $5 \times 252 = 1260$ days that is about 8.6 TB before compression. Daily bars for the same universe: $500 \times 1260 = 630{,}000$ rows, a few tens of megabytes. The ratio is roughly five orders of magnitude, which is why tick data needs dedicated storage (Lesson 6) and why most research starts at daily frequency.

### Example 3: Matching data to strategy

Three proposals land on a research lead's desk:

1. A quarterly-rebalanced quality factor (high return on equity, low debt). Needs point-in-time fundamentals plus daily prices for returns. Tick data is useless.
2. An intraday mean-reversion strategy holding positions for 5 to 30 minutes. Needs at least minute bars, and realistically quotes, because the spread will be a large fraction of each trade's expected profit.
3. A retail-sales nowcast using card-transaction data to predict earnings surprises. Needs the alternative dataset, point-in-time fundamentals (to measure the "surprise" against consensus), and daily prices. Its backtest will be short, so results must be treated with suspicion.

The right data is set by the horizon and the source of edge, not by what is most impressive to buy.

## Problems

**Problem 1.** A quote has bid 49.95 and ask 50.05. Compute the mid and the spread in basis points. A strategy does 10 round trips a day in this stock, crossing the full spread each time. What does each round trip cost in bp of notional, what is the total per day, and why does this matter more for short-horizon strategies?

**Problem 2.** Three trades print at 20.00 for 300 shares, 20.10 for 100 shares, and 19.95 for 600 shares. Compute the OHLC, volume, and VWAP of the bar.

**Problem 3.** Classify each item as price, quote/trade, fundamental, reference, or alternative data: (a) a company's trailing twelve-month revenue; (b) the contract multiplier of an equity index future; (c) a count of job postings scraped from company websites; (d) the best bid at 10:15:02.331; (e) a daily closing price.

**Problem 4.** A vendor offers a satellite-imagery dataset with 3 years of history at \$200,000 per year. A backtest on it shows a Sharpe ratio of 1.2. Using the rule of thumb that the standard error of an annualised Sharpe ratio is roughly $1/\sqrt{T}$ with $T$ in years, is the result statistically convincing? List two other risks of buying this data.

**Problem 5.** Your daily price file has a column `date` but no time. You also have a news-sentiment dataset stamped in UTC. Explain why you cannot safely join them without extra information, and what information you need.

## Solutions

**Solution 1.** Mid $= (49.95 + 50.05)/2 = 50.00$. Spread $= 0.10/50.00 \times 10^4 = 20$ bp. Each round trip (buy at the ask, sell at the bid) costs the full spread, 20 bp of the notional traded. Ten round trips a day cost 200 bp in total, measured against the notional of one round trip — for example 2,000 on a 100,000 position cycled ten times. A strategy that holds for weeks pays this rarely, relative to its expected move; a strategy that holds for minutes expects moves of only a few bp per trade, so a 20 bp cost can wipe out its whole edge.

**Solution 2.** Open 20.00 (first trade), high 20.10, low 19.95, close 19.95 (last trade). Volume $300 + 100 + 600 = 1000$. VWAP $= (20.00 \times 300 + 20.10 \times 100 + 19.95 \times 600)/1000 = (6000 + 2010 + 11970)/1000 = 19.98$.

**Solution 3.** (a) Fundamental. (b) Reference. (c) Alternative. (d) Quote (tick data). (e) Price (daily bar).

**Solution 4.** Standard error $\approx 1/\sqrt{3} \approx 0.58$, so an approximate 95% interval is $1.2 \pm 1.13$, roughly 0.07 to 2.33. It barely excludes zero, and that is before accounting for how many signals were tried on the data. Not convincing on its own. Other risks: coverage may be patchy (only some companies or regions); the data may be processed with hindsight (the vendor may have backfilled history using methods that did not exist at the time); other funds may buy the same data, so the edge decays; and legal/compliance issues around how it was collected.

**Solution 5.** A date without a time is ambiguous. If `date` means "the close of that day in New York", then a news item stamped 2024-03-01 22:00 UTC arrived after that close (17:00 New York time) and can only be traded on the next day's prices. If you join both on calendar date, you would let the strategy trade on news before it was published. You need the exact time zone and time of day that each price represents (for example, 16:00 America/New_York) and the time zone of the news stamps, so you can convert both to one clock and require news time to be strictly before the price time you trade at.
