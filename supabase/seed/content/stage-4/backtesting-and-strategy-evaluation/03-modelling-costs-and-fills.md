---
title: "Modelling Transaction Costs and Fills"
order: 3
est_minutes: 34
---

## Theory

A backtest without costs answers a question nobody asked. Every trade pays something: a fee to the broker, the bid-ask spread to a market maker, and, if the trade is large, an adverse move in price caused by the trade itself. For strategies that trade often, these costs are not a rounding error; they are usually the difference between a profitable strategy and a losing one. Market Microstructure (Stage 2) described where these costs come from. This lesson turns them into numbers you can put in a backtest.

### Step 1: Measure how much you trade — turnover

Costs are paid on trades, not on positions. So first measure trading. Let $w_t$ be the portfolio weight (position as a fraction of capital) held on day $t$. The amount traded that day is the change in weight:

$$\text{turnover}_t = \sum_i |w_{i,t} - w_{i,t-1}|$$

summed over assets $i$. Numbers first: going from flat (0) to fully long (1) is turnover 1. Flipping from fully long (+1) to fully short (−1) is turnover 2: you sell your whole position, then sell the same amount again. A strategy that flips every day has daily turnover 2 and annual turnover about 504, meaning it trades 504 times its capital each year.

If each unit of turnover costs $c$ (as a fraction, e.g. 5 basis points is $c = 0.0005$; a **basis point**, bp, is 0.01%), the daily cost is $c \times \text{turnover}_t$, and the net return is:

$$R^{\text{net}}_t = R^{\text{gross}}_t - c \cdot \text{turnover}_t$$

This one line is the backbone of cost modelling in a vectorized backtest. Everything else in this lesson is about choosing $c$ well.

### Step 2: Explicit costs — commissions and fees

**Explicit costs** are the ones on your invoice: broker commissions, exchange fees, clearing fees, and taxes such as stamp duty or financial transaction taxes in some countries. For a large institution trading liquid US equities, commissions might be 0.1 to 1 bp of the traded value; for futures, a fixed fee per contract. Retail brokers often advertise "zero commission" but are paid through the spread instead (payment for order flow). Explicit costs are the easiest part: they're known in advance, so model them exactly.

### Step 3: The spread — the cost of immediacy

If you want to trade *now*, you buy at the **ask** and sell at the **bid**. The **mid price** (average of bid and ask) is the usual reference "fair" price. A buy at the ask pays half the spread above mid; a sell at the bid pays half the spread below it. So a round trip (buy then sell) costs one full spread.

Numbers: a stock quoted 99.98 bid, 100.02 ask has a spread of 0.04, which is 4 bp of the 100 mid. Each one-way trade costs about 2 bp. In the turnover formula above, $c = 0.0002$ for this component.

A backtest that uses closing (mid or last-trade) prices and assumes you trade at them for free is quietly assuming a zero spread. For large-cap stocks the half-spread may be 1 to 3 bp; for small caps, 20 bp or more; for some corporate bonds, far more. Always use a spread appropriate to each asset and period (spreads widen dramatically in crises).

### Step 4: Market impact — your own footprint

**Market impact** is the price move caused by your own trading. If you buy a large quantity, you consume the available sellers at the best price and have to pay up to find more. Others may also notice the buying and move their quotes. Impact grows with the size of your trade relative to the market's normal trading volume.

A widely used rule of thumb among execution desks is the **square-root law**: the average impact cost, as a fraction of price, is roughly

$$\text{impact} \approx k \,\sigma \sqrt{\frac{Q}{V}}$$

where $\sigma$ is the asset's daily volatility, $Q$ the number of shares you trade, $V$ the average daily volume (ADV), and $k$ a constant of order 1 estimated from a firm's own trades. Numbers: a stock with 2% daily volatility, trading 1% of daily volume, with $k = 1$: impact $\approx 0.02 \times \sqrt{0.01} = 0.002$, i.e. 20 bp. Trading 4% of ADV doubles that to 40 bp (square root of 4 is 2).

Two consequences for backtests. First, impact is **nonlinear**: doubling the trade size increases the *cost per share* by about 41% (square root of 2), and the *total* cost by about 2.8 times. Second, impact depends on **how much capital you run**, which a simple percentage-return backtest ignores. The same strategy can be excellent at 10 million and useless at 1 billion.

![Impact cost rising with the square root of trade size as a share of daily volume, for two volatility levels](/diagrams/stage-4/backtesting-and-strategy-evaluation/03-square-root-impact.svg)

### Step 5: Capacity

**Capacity** is the amount of capital a strategy can run before costs (mostly impact) eat its edge. A rough way to estimate it: for each trade, compute $Q/V$ at a given capital level, compute the impact cost, and find the capital at which net expected return drops to zero (or to some minimum acceptable Sharpe). Strategies in small, illiquid stocks or with high turnover have small capacity; slow strategies in index futures have very large capacity. Funds often close a strategy to new money precisely because they've hit capacity.

### Step 6: Fill assumptions

Beyond *how much* a trade costs is whether it happens at all, and at what price. Common assumptions, from most optimistic to most conservative:

- **Fill at the signal's own close.** Usually lookahead (Lesson 2): you used the close to decide.
- **Fill at the next open or next close.** Standard for daily strategies. Add half the spread plus impact.
- **Fill at a volume-weighted average price (VWAP)** over the next day, which is how many institutions actually execute large orders.
- **Limit orders fill only if the price trades through your limit**, not merely touches it, since you may be at the back of the queue. Assuming a limit order fills whenever the price touches it is one of the classic ways high-frequency backtests overstate profits: you get filled exactly when the price is about to move against you (called **adverse selection**) and miss the trades where it moves your way.

Also check that the trade is feasible: was the stock borrowable for a short sale (and at what borrowing fee)? Was there enough volume? Was the market open (holidays, trading halts)?

### Step 7: The breakeven cost

A clean summary number: the **breakeven cost** is the cost per unit of turnover at which the strategy's net return is exactly zero:

$$c^{*} = \frac{\overline{R^{\text{gross}}}}{\overline{\text{turnover}}}$$

It tells you how much edge each trade carries. If $c^{*}$ is 3 bp and your realistic all-in cost is 5 bp, the strategy is dead no matter how pretty the gross equity curve is. If $c^{*}$ is 50 bp, costs are a detail. Desks compute this first, before arguing about anything else.

### Step 8: A practical recipe

For a first-pass daily backtest:

1. Compute turnover per day from the shifted positions.
2. Charge half the typical spread plus explicit fees per unit of turnover, asset by asset if possible.
3. For large capital, add a square-root impact term that depends on trade size relative to ADV.
4. Report gross and net results side by side, the breakeven cost, and net performance at 2 times your cost estimate. If the strategy only survives at your most optimistic assumption, it doesn't survive.

## Examples

### Example 1: How costs erode a fast strategy

A synthetic series has a small short-term autocorrelation (each day's return carries 5% of the previous day's). A rule bets that yesterday's direction repeats. It trades a lot.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(3)
n = 2520
# a series with a little short-term predictability (AR(1) coefficient 0.05)
eps = rng.normal(0, 0.01, n)
r = np.zeros(n)
for t in range(1, n):
    r[t] = 0.05 * r[t - 1] + eps[t]
rets = pd.Series(r)

pos = np.sign(rets).shift(1).fillna(0.0)   # bet that yesterday's direction repeats
turnover = pos.diff().abs().fillna(pos.abs())
gross = pos * rets

def sharpe(x):
    return np.sqrt(252) * x.mean() / x.std()

print(f"average daily turnover: {turnover.mean():.3f}")
for bps in [0, 1, 2, 5]:
    net = gross - turnover * bps / 1e4
    print(f"cost {bps} bps: annual return {252 * net.mean():+.4f}, Sharpe {sharpe(net):+.2f}")
breakeven = gross.mean() / turnover.mean() * 1e4
print(f"breakeven cost: {breakeven:.2f} bps per unit traded")
```

```
average daily turnover: 0.946
cost 0 bps: annual return +0.1364, Sharpe +0.86
cost 1 bps: annual return +0.1125, Sharpe +0.71
cost 2 bps: annual return +0.0887, Sharpe +0.56
cost 5 bps: annual return +0.0171, Sharpe +0.11
breakeven cost: 5.72 bps per unit traded
```

Before costs this looks like a respectable Sharpe of 0.86. The position flips about half the time, and each flip is 2 units of turnover, so average turnover is close to 1 per day, about 240 times capital per year. Every basis point of cost removes about 2.4% of annual return. At 5 bp, a realistic all-in cost for many stocks, almost nothing is left; the breakeven is 5.72 bp. On a desk this strategy would be rejected unless it could be executed for well under 3 bp.

![Net annual return falling linearly with cost per unit of turnover, crossing zero at the 5.72 bp breakeven](/diagrams/stage-4/backtesting-and-strategy-evaluation/03-cost-erosion-breakeven.svg)

### Example 2: Square-root impact and capacity

A strategy trades a mid-cap stock with daily volatility 2.5% and average daily volume of 20 million worth of shares. Each rebalance trades 10% of the strategy's capital in this stock. Using $k = 1$:

- At 10 million capital, each trade is 1 million, so $Q/V = 0.05$: impact $\approx 0.025 \times \sqrt{0.05} \approx 0.0056$, i.e. 56 bp.
- At 1 million capital, each trade is 0.1 million, so $Q/V = 0.005$: impact $\approx 0.025 \times \sqrt{0.005} \approx 0.00177$, i.e. about 18 bp.

Scaling capital by 10 raises the impact cost per trade by about $\sqrt{10} \approx 3.16$ times. If the strategy's gross edge is 30 bp per trade, it works at 1 million and loses money at 10 million. That's a capacity limit.

### Example 3: Round trips and turnover

A weekly strategy holds a portfolio of 50 stocks equally weighted (2% each). Each week it replaces 10 of them. Selling 10 positions of 2% and buying 10 new positions of 2% is turnover $10 \times 0.02 + 10 \times 0.02 = 0.4$ per week, about $0.4 \times 52 = 20.8$ per year. At an all-in cost of 10 bp per unit of turnover, annual cost drag is $20.8 \times 0.001 = 0.0208$, about 2.1% a year. If the strategy's gross expected return is 6% a year, costs eat about a third of it.

## Problems

**Problem 1.** A portfolio's weights in two assets go from $(0.5, 0.5)$ to $(0.8, -0.2)$. Compute the turnover. At 4 bp per unit of turnover, what is the cost as a fraction of capital?

**Problem 2.** A stock is quoted 49.95 bid and 50.05 ask. What is the spread in basis points of mid? What does a round trip cost, in bp, ignoring impact and fees?

**Problem 3.** A strategy has average daily gross return 0.0004 and average daily turnover 0.5. Compute the breakeven cost in bp. If realistic costs are 3 bp, what is the expected net annual return (252 days)?

**Problem 4.** Using the square-root law with $k = 1$, a stock has daily volatility 1.5% and ADV of 50 million. Compute the impact cost in bp for a trade of 0.5 million and for a trade of 2 million. By what factor does the *total* cost in money increase?

**Problem 5.** A high-frequency backtest assumes a buy limit order at 100.00 fills whenever the market's best ask touches 100.00. Explain two reasons this is optimistic.

**Problem 6.** Explain why reporting only percentage returns hides capacity problems, and describe what extra information you'd need to estimate a strategy's capacity.

## Solutions

**Solution 1.** Turnover $= |0.8 - 0.5| + |-0.2 - 0.5| = 0.3 + 0.7 = 1.0$. Cost $= 1.0 \times 0.0004 = 0.0004$, i.e. 0.04% of capital (4 bp).

**Solution 2.** Mid is 50.00, spread 0.10, which is $0.10/50 = 0.002$, i.e. 20 bp. A round trip buys at the ask and sells at the bid, costing the full spread: 20 bp (10 bp each way).

**Solution 3.** Breakeven $c^{*} = 0.0004/0.5 = 0.0008$, i.e. 8 bp. At 3 bp, daily cost is $0.5 \times 0.0003 = 0.00015$, so net daily return is $0.0004 - 0.00015 = 0.00025$, about $252 \times 0.00025 = 0.063$, or 6.3% a year (versus 10.08% gross).

**Solution 4.** $Q/V = 0.01$ for 0.5 million: impact $= 0.015 \times 0.1 = 0.0015$, i.e. 15 bp. $Q/V = 0.04$ for 2 million: impact $= 0.015 \times 0.2 = 0.003$, i.e. 30 bp. Total cost in money: $0.5 \times 0.0015 = 0.00075$ million (750) versus $2 \times 0.003 = 0.006$ million (6,000), an 8 times increase for a 4 times larger trade, because both the size and the per-unit cost grow.

**Solution 5.** (i) Queue position: at a given price, orders fill in time priority. When the ask merely touches 100.00, the orders ahead of yours may absorb all the selling, so you don't fill. A safer rule is to require the price to trade *through* your limit. (ii) Adverse selection: you tend to be filled exactly when someone is eager to sell to you, often because the price is about to fall further, and not filled when the price moves up. So the real fills are both fewer and worse on average than "touch" fills. Also acceptable: latency (your order may arrive after the touch has gone).

**Solution 6.** Percentage returns are the same whether you run 1 million or 1 billion in the backtest, because the simulation assumes your trades don't move prices. But impact depends on trade size relative to market volume, so real returns fall as capital grows. To estimate capacity you need, per asset and date: average daily volume (and ideally intraday volume patterns), volatility, spreads, the trade sizes implied by a given capital level, and an impact model (such as the square-root law with a $k$ calibrated to real executions). Then compute net returns as a function of capital and find where they fall below an acceptable level.
