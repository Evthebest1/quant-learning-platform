---
title: "What a Market Maker Does"
order: 1
est_minutes: 28
---

## Theory

In Stage 2 (Market Microstructure, "Market Makers and Liquidity") you met the market maker as a character: the trader who always stands ready to buy and sell. This module opens the hood. By the end you should be able to write down, line by line, where a market maker's money comes from, where it goes, and why the business works at all. This first lesson sets up the vocabulary and the basic economics; every later lesson zooms into one line of the profit-and-loss statement.

### Step 1: The job — two prices, all day

A **market maker** continuously shows two prices for the same instrument:

- a **bid**: the price at which it will buy,
- an **ask** (or offer): the price at which it will sell.

The ask is above the bid. The gap between them is the **spread**, and the average of the two is the **mid** price. A market maker quoting 49.99 bid and 50.01 ask has a spread of 0.02 and a mid of 50.00. Half the spread, 0.01 here, is the **half-spread**.

Market makers usually post these prices as resting limit orders in the order book, so they are **liquidity makers**. The people who trade against them with market orders (or aggressive limit orders) are **liquidity takers**. The taker wants to trade *right now*; the maker is paid for being there when they do.

Who does this in real life? High-frequency trading firms in equities and futures, bank desks in bonds and FX, specialist options market makers on options exchanges, and "designated market makers" who agree to quoting obligations on some exchanges in return for benefits such as better fees.

### Step 2: The round trip — buy low, sell high, many times

Picture the simplest possible day. A seller arrives and hits your bid: you buy 100 shares at 49.99. A minute later a buyer arrives and lifts your ask: you sell 100 shares at 50.01. You end up flat (no shares) with 100 × 0.02 = \$2 more cash than you started with. This buy-then-sell pair is a **round trip**, and a round trip earns the full spread.

A more useful way to count, because fills do not arrive in neat pairs, is *per share traded*, measured against the mid at the moment of the fill. Buying at 49.99 when the mid is 50.00 is 0.01 better than mid. Selling at 50.01 is also 0.01 better than mid. So every share you trade passively earns one half-spread relative to mid. In symbols, for a fill of $L$ shares at price $P$ with mid $m$ and side $s$ ($s = +1$ if you bought, $s = -1$ if you sold):

$$\text{edge} = s \, L \, (m - P)$$

For a buy at the bid, $m - P$ is the half-spread and $s = +1$; for a sell at the ask, $m - P$ is minus the half-spread and $s = -1$. Either way the edge is positive. This quantity, summed over all fills, is called **spread capture**, and Lesson 7 builds the full profit decomposition around it.

### Step 3: The economics of one share

Spread capture is the gross revenue. It is not the profit. A realistic per-share waterfall for a market maker in a liquid US stock looks like this (all numbers per share):

| Line | Amount |
|---|---|
| Half-spread earned vs mid | +0.0050 |
| Exchange rebate for providing liquidity | +0.0020 |
| Adverse selection (price moves against you after fills) | −0.0040 |
| Clearing and other fees | −0.0005 |
| **Net** | **+0.0025** |

Two lines need a definition. A **rebate** is a payment many exchanges make to liquidity makers (the takers pay a fee, part of which goes to the maker); this is called the **maker-taker** fee model. **Adverse selection** is the tendency for the price to move against you right after you trade: people who sell to you are, on average, slightly more likely to be selling *because* the price is about to fall. Lesson 2 derives this effect from first principles and Lesson 5 shows how desks measure it.

The striking thing about the table: adverse selection eats most of the gross spread. The net margin is a quarter of a cent per share.

![Per-share waterfall: half-spread plus rebate, minus a large adverse-selection loss and fees, leaves 0.25 cents net](/diagrams/stage-4/market-making-mechanics/01-per-share-waterfall.svg)

### Step 4: Tiny margin, enormous volume

A quarter of a cent sounds like nothing. The business works because of volume. If the firm trades 50 million shares a day across all the stocks it quotes:

$$50{,}000{,}000 \times 0.0025 = 125{,}000$$

That is about \$125,000 a day, or roughly \$31 million over 250 trading days, before paying for people, servers, data feeds and exchange connectivity. Those fixed costs are large, which is why market making is dominated by a small number of firms with big volume: the per-share margin is a commodity, and scale is what turns it into a business.

This also tells you what a market maker cares about. Revenue per share times number of shares. Anything that lifts the per-share margin a fraction of a cent (better pricing, less adverse selection, cheaper fees) or lifts volume without hurting the margin is worth serious engineering effort.

### Step 5: Why the spread is not zero

If market making were riskless, competition would squeeze the spread to zero. Economists classically split the spread into three costs that it has to cover:

1. **Order-processing costs**: fees, technology, clearing. Roughly fixed per share.
2. **Inventory costs**: when fills do not balance, you end up holding a position you did not choose. Prices move, and that position can lose far more than the spread earned. This is Lesson 3.
3. **Adverse-selection costs**: some counterparties know more than you. You lose to them on average, and the spread charged to everyone else has to pay for it. This is Lesson 2.

In liquid, competitive markets the spread settles near the sum of these three. When any of them rises (volatility up, so inventory is riskier; news pending, so informed traders are more likely), spreads widen. That is not market makers being greedy; it is the price of risk going up.

### Step 6: What "providing liquidity" really means

**Liquidity** is the ability to trade quickly, in size, without moving the price much. A market maker supplies it by absorbing temporary imbalances: when there are more sellers than buyers for a few minutes, the market maker buys and holds the difference until buyers show up. It is a warehouse for risk, and the spread is the storage fee.

Two consequences matter for a quant. First, a market maker's position is a *side effect* of customer flow, not a bet, so the whole craft is managing risk it did not choose: quoting (Lesson 4), filtering bad flow (Lesson 5), and hedging (Lesson 6). Second, because the warehouse can refuse deliveries — widen or pull quotes — liquidity is not guaranteed. It tends to vanish exactly when volatility spikes, which is when everyone wants it.

## Examples

### Example 1: A balanced day

A market maker quotes a stock at 20.00 bid and 20.04 ask all day. It buys 30,000 shares at the bid and sells 30,000 at the ask, ending flat. Gross spread capture is

$$30{,}000 \times (20.04 - 20.00) = 1{,}200$$

or \$1,200. Per share traded (60,000 shares in total) that is 0.02, exactly the half-spread. On a flat day, spread capture is the whole story before fees and adverse selection.

### Example 2: An unbalanced day

Same quotes, but sellers are more aggressive: the market maker buys 40,000 at 20.00 and sells only 25,000 at 20.04, ending long 15,000 shares. The mid was 20.02 during trading, and the stock closes at 19.90.

Cash: $-40{,}000 \times 20.00 + 25{,}000 \times 20.04 = -800{,}000 + 501{,}000 = -299{,}000$. Inventory marked at the close: $15{,}000 \times 19.90 = 298{,}500$. Total PnL $= -500$, a \$500 loss.

Split it: spread capture is $65{,}000 \times 0.02 = 1{,}300$, since every one of the 65,000 shares traded was 0.02 better than mid. The leftover inventory lost $15{,}000 \times (19.90 - 20.02) = -1{,}800$. And $1{,}300 - 1{,}800 = -500$. A few cents of adverse price move on a large leftover position wiped out a whole day of spread.

### Example 3: A toy market maker in code

The simulation below quotes 0.02 either side of a randomly moving fair value. Each step, one customer arrives and buys or sells one share with equal probability (no information, no adverse selection).

```python
import numpy as np

rng = np.random.default_rng(7)
n_trades = 10_000
half_spread = 0.02           # quote mid - 0.02 / mid + 0.02
mid = 100.0
cash, inventory, volume = 0.0, 0, 0

for _ in range(n_trades):
    mid += rng.normal(0, 0.01)            # fair value drifts randomly
    if rng.random() < 0.5:                # customer sells to us at our bid
        cash -= mid - half_spread
        inventory += 1
    else:                                 # customer buys from us at our ask
        cash += mid + half_spread
        inventory -= 1
    volume += 1

pnl = cash + inventory * mid              # mark leftover inventory at mid
print(f"shares traded : {volume}")
print(f"final position: {inventory}")
print(f"total PnL     : {pnl:.2f}")
print(f"PnL per share : {pnl / volume:.4f}")
```

```
shares traded : 10000
final position: -34
total PnL     : 234.83
PnL per share : 0.0235
```

Spread capture alone is exactly $10{,}000 \times 0.02 = 200$. The extra 34.83 is inventory PnL: the random position the market maker happened to hold while fair value wandered. Here it was lucky; on another seed it would be unlucky. With uninformed customers that noise averages to zero, which is why the per-share figure sits near the half-spread. Real flow is not uninformed, which is the subject of the next lesson.

## Problems

**Problem 1.** A market maker quotes 75.10 bid and 75.14 ask. Over a session it buys 12,000 shares at the bid and sells 12,000 at the ask. What is its gross spread capture? What is it per share traded?

**Problem 2.** A market maker's per-share economics are: half-spread 0.010, rebate 0.0025, adverse selection 0.008, fees 0.001. It trades 2 million shares a day. What is its daily net revenue, and its annual revenue over 250 trading days?

**Problem 3.** Quoting 30.00 bid and 30.06 ask (mid 30.03), a market maker sells 8,000 shares at the ask and buys 3,000 at the bid, then the stock closes at 30.20. Compute total PnL directly from cash and closing inventory, then split it into spread capture and inventory PnL.

**Problem 4.** A market maker's adverse-selection cost rises from 0.004 to 0.006 per share with everything else in the Step 3 table unchanged. By how much must it widen its half-spread to keep the same net margin? Why might it lose volume if it does?

**Problem 5.** In Example 3, total PnL per share was 0.0235 while the half-spread was 0.02. Explain where the difference comes from, and what you would expect the average PnL per share to be over many different random seeds.

## Solutions

**Solution 1.** Every round trip earns 75.14 − 75.10 = 0.04, and there are 12,000 round trips: $12{,}000 \times 0.04 = 480$, so \$480. Per share traded (24,000 shares) that is 0.02, the half-spread.

**Solution 2.** Net per share: $0.010 + 0.0025 - 0.008 - 0.001 = 0.0035$. Daily: $2{,}000{,}000 \times 0.0035 = 7{,}000$, so \$7,000. Annual: $7{,}000 \times 250 = 1{,}750{,}000$, about \$1.75 million, before fixed costs.

**Solution 3.** Cash: $8{,}000 \times 30.06 - 3{,}000 \times 30.00 = 240{,}480 - 90{,}000 = 150{,}480$. Position: short 5,000 shares, worth $-5{,}000 \times 30.20 = -151{,}000$ at the close. Total PnL: $150{,}480 - 151{,}000 = -520$, a \$520 loss.

Spread capture: all 11,000 shares traded 0.03 better than mid, so $11{,}000 \times 0.03 = 330$. Inventory PnL: short 5,000 while the price rose from 30.03 to 30.20, so $-5{,}000 \times 0.17 = -850$. Check: $330 - 850 = -520$.

**Solution 4.** The net margin falls by 0.002, so the half-spread must rise by 0.002 (from 0.005 to 0.007) to compensate. The risk is that competitors who have *not* seen their adverse selection rise (or who filter toxic flow better) keep quoting the tighter price; takers go to them, and our market maker's volume falls. This is why reducing adverse selection is usually worth more than widening.

**Solution 5.** Spread capture is exactly 0.02 per share. The rest comes from inventory PnL: the market maker held a random position (it ended short 34 shares, and was long or short various amounts along the way) while the mid moved randomly, and on this seed those moves happened to help. Because customers here have no information, trade direction is independent of future price moves, so inventory PnL has mean zero. Averaged over many seeds, PnL per share would converge to the half-spread, 0.02.
