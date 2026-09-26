---
title: "TWAP and VWAP: Scheduling an Order Through the Day"
order: 2
est_minutes: 28
---

## Theory

Lesson 1 showed that trading a large order all at once is expensive (impact) and trading it too slowly is risky (timing and opportunity cost). The simplest practical answer is to cut the order into pieces and spread them through the day according to a fixed plan. The two most widely used plans are TWAP and VWAP. They are "dumb" algorithms in the sense that they don't react to prices, but they are the workhorses of every broker's algorithm menu, and understanding them precisely is the base for everything smarter.

### Step 1: Parent orders, child orders, and schedules

Some vocabulary first. The order the portfolio manager sends ("buy 200,000 shares today") is the **parent order**. The algorithm breaks it into many small **child orders** that actually go to the market. A **schedule** is the plan that says how many shares the algorithm should have traded by each point in time.

Why slice at all? Recall the order book from Market Microstructure: only a few thousand shares sit at the best prices at any moment. A 200,000-share market order would walk deep into the book. Slicing lets the book refill between child orders, so each piece trades close to the current best price.

### Step 2: TWAP — equal pieces in equal time

The simplest schedule is **TWAP** (time-weighted average price): split the order evenly over time. With a 200,000-share order and 13 half-hour buckets in a 6.5-hour US trading day, TWAP trades $200{,}000/13 \approx 15{,}385$ shares per bucket.

The name comes from the benchmark it targets: the TWAP of the market is the plain average of prices sampled at equal time intervals. If you trade equal amounts at equal intervals, your average price tracks that average.

TWAP is easy to explain and easy to check. Its weakness: it ignores the fact that the market is much busier at some times of day than others. Trading 15,385 shares in a quiet lunchtime bucket is a much bigger share of that bucket's volume than trading the same amount right after the open.

### Step 3: The intraday volume curve

Volume is not spread evenly over the day. For most stock markets it follows a **U-shape** (sometimes called a "smile" or, with the big closing spike, a "J"): heavy at the open as overnight news is priced in, light around lunch, and heavy again into the close, with the biggest single chunk in the final minutes and the **closing auction** (the single-price auction that sets the official close, used by index funds and many institutions).

Desks estimate this **volume profile** by averaging, over the last 20 to 60 days, the fraction of each day's volume that traded in each bucket. A typical profile might put 12% of volume in the first half hour, 4.5% in each lunchtime half hour, and 19% in the last half hour. The profile is a *forecast* of today's shape, not a guarantee.

### Step 4: VWAP — the benchmark

The **VWAP** (volume-weighted average price) of the market over a period is the average trade price, where each trade counts in proportion to its size. If trade $i$ happened at price $p_i$ for $v_i$ shares:

$$\text{VWAP} = \frac{\sum_i p_i v_i}{\sum_i v_i}$$

A quick number: 1,000 shares at 100 and 3,000 shares at 104 give a VWAP of $(100{,}000 + 312{,}000)/4{,}000 = 103$, closer to 104 because more volume traded there.

VWAP is popular as a benchmark because it answers a natural question: "Did I trade at a price that was typical for today?" If your average price beats the day's VWAP, you did better than the average participant (weighted by volume).

### Step 5: VWAP — the algorithm

A **VWAP algorithm** tries to make your average price equal the market's VWAP over the order's time window. The trick: trade in proportion to the market's volume. If 12% of the day's volume trades in the first half hour, put 12% of your order there. Your fills are then weighted across the day the same way the market's are, and your average price tracks the market's VWAP.

In formula form: if $f_k$ is the forecast fraction of volume in bucket $k$ and $Q$ is the order size, the VWAP schedule trades

$$q_k = f_k \, Q$$

in bucket $k$. Compared with TWAP, it trades more at the open and close and less at lunch. Because it trades more when the book is busiest, each bucket's child orders are a steadier fraction of the local volume, which usually means lower impact than TWAP for the same order.

If the order starts mid-day, the algorithm renormalizes over the remaining buckets: divide each remaining $f_k$ by their sum.

### Step 6: Tracking error — you never hit VWAP exactly

Two things make your price differ from the market VWAP. First, the volume forecast is wrong on any given day (a news event can triple afternoon volume). Second, *within* each bucket you still have to choose when and how to trade — cross the spread, or post a limit order and wait. Real VWAP algorithms use the profile as an outline and then trade opportunistically inside each bucket, often posting passively to save the spread and crossing only when they fall behind schedule.

### Step 7: The problems with VWAP as a benchmark

VWAP is simple and widely quoted, but it is a weak ruler, and every quant should know why:

- **It contains your own trades.** If your order is a large share of the day's volume, the VWAP is mostly *your* price. If your order is 40% of volume, then $\text{VWAP} = 0.4\,\bar p + 0.6\,V_{\text{others}}$, so your slippage against VWAP is only 60% of your slippage against everyone else. At 100% of volume, you match VWAP perfectly no matter how badly you traded.
- **It ignores delay and trend.** VWAP is measured over the window you traded in. If the price rose 2% between the decision and the start of trading, VWAP doesn't see it. If you are buying in a rising market, VWAP rises along with your impact, so a trader who pushes the price up all day can still "beat VWAP".
- **It can be gamed.** A broker judged on VWAP has an incentive to keep your order to a mechanical volume-following schedule even when the right move is to trade faster (for example, when an urgent order is falling behind a rising price). It can also help a trader hide poor timing decisions, since the benchmark moves with them.

This is why modern desks judge urgent orders against arrival price (implementation shortfall, Lesson 1) and use VWAP mainly for orders where the manager genuinely wants "a typical price for today", such as slow, non-urgent rebalancing trades.

## Examples

### Example 1: Building TWAP and VWAP schedules

A 200,000-share order to be traded over the full day, using a 20-day average volume profile in 30-minute buckets:

```python
import numpy as np
import pandas as pd

# Historical average share of daily volume in each 30-minute bucket (9:30-16:00)
buckets = ["09:30", "10:00", "10:30", "11:00", "11:30", "12:00", "12:30",
           "13:00", "13:30", "14:00", "14:30", "15:00", "15:30"]
raw = np.array([12, 9, 7, 6, 5, 4.5, 4.5, 5, 5.5, 6, 7, 9.5, 19])
profile = raw / raw.sum()

order = 200_000
sched = pd.DataFrame({"bucket": buckets, "vol_share": profile})
sched["twap"] = order / len(buckets)
sched["vwap"] = order * sched["vol_share"]
sched["vwap_cum_pct"] = 100 * sched["vwap"].cumsum() / order
print(sched.round({"vol_share": 3, "twap": 0, "vwap": 0, "vwap_cum_pct": 1})
      .to_string(index=False))
```

```
bucket  vol_share    twap    vwap  vwap_cum_pct
 09:30      0.120 15385.0 24000.0          12.0
 10:00      0.090 15385.0 18000.0          21.0
 10:30      0.070 15385.0 14000.0          28.0
 11:00      0.060 15385.0 12000.0          34.0
 11:30      0.050 15385.0 10000.0          39.0
 12:00      0.045 15385.0  9000.0          43.5
 12:30      0.045 15385.0  9000.0          48.0
 13:00      0.050 15385.0 10000.0          53.0
 13:30      0.055 15385.0 11000.0          58.5
 14:00      0.060 15385.0 12000.0          64.5
 14:30      0.070 15385.0 14000.0          71.5
 15:00      0.095 15385.0 19000.0          81.0
 15:30      0.190 15385.0 38000.0         100.0
```

The VWAP schedule trades 38,000 shares in the last half hour and only 9,000 at lunch; TWAP trades the same 15,385 in both. At lunch TWAP would be trading about 1.7 times as much as the market's typical pace would justify, which is where it pays extra impact.

*Why this matters on a desk:* the cumulative column is what the trader watches. If at 12:30 the algorithm has done 35% instead of 48%, it is behind schedule and must catch up, usually by crossing the spread more often.

![Half-hourly schedule for 200,000 shares: flat TWAP line vs U-shaped VWAP bars heavy at the open and close](/diagrams/stage-4/execution-algorithms/02-twap-vs-vwap-schedule.svg)

### Example 2: Computing VWAP and slippage against it

The market prints these trades during your order's window: 2,000 shares at 100.00, 3,000 at 100.10, 1,000 at 100.20, and 4,000 at 99.90.

$$\text{VWAP} = \frac{200{,}000 + 300{,}300 + 100{,}200 + 399{,}600}{10{,}000} = \frac{1{,}000{,}300}{10{,}000} = 100.03$$

You bought at an average of \$100.05. Slippage against VWAP for a buy is $10^4 \times (100.05 - 100.03)/100.03 \approx 2.00$ bps of cost.

### Example 3: Why a large order "matches" VWAP for free

Suppose everyone else's trades today average $V_{\text{others}} = 30.00$, and you bought 25% of the day's total volume at an average of 30.03, i.e. 10 bps worse than everyone else. The market VWAP includes you:

$$\text{VWAP} = 0.25 \times 30.03 + 0.75 \times 30.00 = 30.0075$$

Your slippage against VWAP is $30.03 - 30.0075 = 0.0225$, about 7.50 bps instead of 10 bps. In general, if your share of volume is $f$, your measured slippage is $(1 - f)$ times your true slippage against other traders. The bigger your order, the more flattering VWAP becomes.

## Problems

**Problem 1.** A 117,000-share order is to be executed with TWAP over a 6.5-hour day in 5-minute slices. How many slices are there, and how many shares go in each?

**Problem 2.** The market prints 500 shares at 50.00, 1,500 at 50.04, 1,000 at 49.98 and 2,000 at 50.10 during your window. Compute the VWAP. You *sold* at an average of \$50.02. Is that a cost or a gain relative to VWAP, and how many bps?

**Problem 3.** Using the volume profile in Example 1, a VWAP order is started at 12:00 (the 12:00 bucket is the first one it trades in). What fraction of the order is scheduled for the 15:30 bucket?

**Problem 4.** Show that if your order is a fraction $f$ of the total volume in the window, your price is $\bar p$, and the average price of everyone else's trades is $V_o$, then $\bar p - \text{VWAP} = (1 - f)(\bar p - V_o)$. What happens as $f \to 1$?

**Problem 5.** A manager decides at 9:00 to buy a stock at \$40.00. The order reaches the desk at 11:00 with the stock at \$40.40, and a VWAP algorithm trades it from 11:00 to the close at an average of \$40.52, while the market's VWAP over that window is \$40.50. Compute the cost against VWAP and against the decision price, in bps. Which number better reflects what the fund lost?

**Problem 6.** Why is the last half hour's share of volume so large, and what risk does a VWAP algorithm run by putting a large fraction of the order there?

## Solutions

**Solution 1.** 6.5 hours is 390 minutes, so there are $390/5 = 78$ slices of $117{,}000/78 = 1{,}500$ shares each.

**Solution 2.** Numerator: $25{,}000 + 75{,}060 + 49{,}980 + 100{,}200 = 250{,}240$. Volume 5,000. VWAP $= 50.048$. As a seller you want a *high* price; you got 50.02, below VWAP, so it is a cost of $10^4 \times (50.048 - 50.02)/50.048 \approx 5.59$ bps.

**Solution 3.** Buckets from 12:00 onward hold $4.5 + 4.5 + 5 + 5.5 + 6 + 7 + 9.5 + 19 = 61$ percent of daily volume. Renormalizing, the 15:30 bucket gets $19/61 \approx 31.1\%$ of the order. Late-starting VWAP orders become heavily concentrated at the close.

**Solution 4.** Total volume is $V$; you traded $fV$ at $\bar p$ and others traded $(1-f)V$ at $V_o$, so $\text{VWAP} = f\bar p + (1-f)V_o$. Then $\bar p - \text{VWAP} = \bar p - f\bar p - (1-f)V_o = (1-f)(\bar p - V_o)$. As $f \to 1$, the measured slippage goes to zero regardless of how much you moved the price. VWAP stops measuring anything once you *are* the market.

**Solution 5.** Against VWAP: $10^4 \times (40.52 - 40.50)/40.50 \approx 4.94$ bps. Against the decision price: $10^4 \times (40.52 - 40.00)/40.00 = 130$ bps. The fund's real loss relative to its paper portfolio is the 130 bps; 100 bps of it is delay cost that VWAP cannot see, and the rest is drift plus impact during the window. The VWAP number makes the desk look good while the fund lost a lot.

**Solution 6.** The close is when many institutions must trade: index funds match the official closing price used to value their benchmarks, mutual funds price at the close, and the closing auction concentrates a large amount of liquidity at a single price. So volume spikes. The risk for a VWAP algorithm is concentration: if a fifth or more of the order is scheduled at the end, any surprise (a thin day, a price spike into the close, an imbalance in the auction) hits a large chunk at once, and there is no time left to recover if the algorithm is behind schedule.
