---
title: "Classic Factor Signals"
order: 4
est_minutes: 32
---

## Theory

Lesson 3 showed how to clean and scale a signal. This lesson is about *which* signals. A handful of ideas — momentum, reversal, value, quality and carry — have been studied for decades, work across many markets, and form the backbone of most systematic books. Every quant is expected to know them, how to compute them, why they might work, and how they blow up. They are also the "standard factors" a risk model strips out (Lesson 8), so even a desk that trades something exotic must know them.

### Step 1: From factor model to factor signal

In the Factor Models lesson of Portfolio Theory, a **factor** was a common driver of returns, like the market, that many assets are exposed to. A **factor signal** (or **style**) is the other side of the same coin: a characteristic you can measure for every asset, such that sorting assets on it produces a long-short portfolio with a persistent average return. Build the portfolio — long the top of the ranking, short the bottom — and its return series *is* a factor. So "value" is both a signal (each stock's cheapness score) and a factor (the return of cheap-minus-expensive).

### Step 2: Momentum — winners keep winning

**Idea.** Assets that have gone up over the past several months tend to keep outperforming for the next few months; losers keep underperforming.

**The standard recipe: "12-1" momentum.** Take each stock's return from 12 months ago to 1 month ago:

$$\text{MOM}_{i,t} = \frac{P_{i,t-21}}{P_{i,t-252}} - 1$$

using trading days (about 21 per month, 252 per year). The most recent month is deliberately **skipped**, because over horizons of a week to a month the effect goes the *other* way (Step 3). Including it would contaminate the signal with its opposite.

**Why might it work?** Investors underreact to gradual news, and trends feed on themselves as others pile in.

**How it fails.** Momentum crashes are violent. After a bear market, the "losers" the strategy is short are often beaten-down, high-beta stocks. When the market rebounds sharply, those losers jump the most. In spring 2009, momentum portfolios lost a large share of their value within a few months exactly this way.

### Step 3: Short-term reversal — losers bounce back

**Idea.** Over a few days to a month, stocks that fell tend to partly recover, and stocks that rose tend to give some back. Signal: minus the recent return, e.g. $-\left(P_{i,t}/P_{i,t-5} - 1\right)$ for a one-week version.

**Why?** Much of a short-term move is caused by temporary **order-flow pressure** — a big fund selling in a hurry — rather than news. Whoever supplies liquidity by buying earns the bounce (Lesson 1, liquidity provision).

**The catch.** Reversal signals change almost every day, so the portfolio turns over constantly. Gross returns look great; after trading costs, much of it evaporates (Lesson 7). Reversal is only profitable for traders with very low costs.

### Step 4: Value — cheap beats expensive

**Idea.** Stocks that are cheap relative to fundamentals tend to outperform stocks that are expensive.

**Signals.** Fundamentals divided by price, so that higher = cheaper = buy (Lesson 3's sign convention):

- **Book-to-price** (B/P): accounting equity per share over price.
- **Earnings yield** (E/P): earnings per share over price.
- **Cash-flow yield** or **sales-to-price**, and enterprise-value versions that account for debt.

Desks usually blend several to reduce noise in any one accounting number.

**Why?** Either investors overextrapolate (they overpay for glamorous growth stories and dump boring or troubled firms), or cheap firms really are riskier (distressed firms do worst in recessions), so the premium is compensation.

**How it fails.** Value can underperform for years. From roughly 2017 through 2020, cheap stocks lagged expensive growth stocks badly, a drawdown that closed several value-focused funds. And a raw value signal is sector-loaded: banks and energy look perpetually cheap, software perpetually expensive. Without neutralization (Lesson 8), a "value" book is partly just a sector bet.

### Step 5: Quality — good businesses are underpriced

**Idea.** Profitable, stable, conservatively financed companies tend to earn higher risk-adjusted returns than their price suggests.

**Signals** (all oriented so higher = better):

- **Profitability**: gross profits divided by total assets, or return on equity.
- **Low leverage**: minus debt-to-equity.
- **Earnings stability**: minus the volatility of earnings growth.
- **Low accruals**: earnings backed by cash rather than accounting estimates.

**Why?** Investors may underweight dull stability relative to exciting stories. Quality also tends to hold up in crises, so it often pairs well with value — cheap *and* good, rather than cheap because broken.

### Step 6: Carry — get paid to wait

**Idea.** **Carry** is the return an asset delivers if its price does *not* change. Assets with high carry tend to outperform those with low carry, across markets.

- **Currencies.** Hold a currency, earn its interest rate. Carry of long AUD/short JPY is roughly the Australian rate minus the Japanese rate. Through a forward contract, covered interest parity from Stage 2 builds exactly this difference into the forward price.
- **Commodity futures.** With spot price $S$ and futures price $F$ for delivery in time $T$, if the spot price stays put the futures price converges to $S$, so a long position earns carry of $(S - F)/F$ over the period. In **backwardation** ($F < S$) carry is positive; in **contango** ($F > S$) it is negative. This is the cost-of-carry logic of Stage 2 turned into a signal.
- **Bonds.** Yield plus "roll-down": as a bond ages, it slides down an upward-sloping yield curve to a lower yield and a higher price (Rates, Credit and Fixed Income).

**How it fails.** Carry is famous for "picking up pennies in front of a steamroller." High-yielding currencies tend to crash together when markets panic and investors flee to safety — as in late 2008, when carry trades lost years of gains in weeks.

### Step 7: Why do these persist — and should you expect them to?

These signals are public. Why haven't they been arbitraged away? Three answers, all partly true: they are **risk premia** (you are paid for bearing crash risk that most investors hate), they are **behavioural** (biases that don't vanish because a paper documents them), and they are **limited by capital** (exploiting them requires shorting, leverage, and sitting through multi-year drawdowns, which most money can't do).

The honest summary for a desk: these classic signals are real but modest and crowded. They are rarely the *edge* of a modern book; they are the **baseline** — building blocks to combine (Lesson 6), and exposures to measure and often neutralize (Lesson 8) so that the remaining P&L comes from genuinely new ideas.

## Examples

### Example 1: Computing momentum and reversal with pandas

Four simulated stocks, 300 trading days of prices. The `shift(k)` method moves a series down by `k` rows, so `prices.shift(21)` on a given date is the price 21 trading days earlier.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(3)
dates = pd.bdate_range("2020-01-01", periods=300)
rets = pd.DataFrame(rng.normal(0.0004, 0.02, size=(300, 4)),
                    index=dates, columns=["AAA", "BBB", "CCC", "DDD"])
prices = 100 * (1 + rets).cumprod()

# 12-1 momentum: return from t-252 to t-21 (skip the most recent month)
mom = prices.shift(21) / prices.shift(252) - 1
# short-term reversal: minus the last 5-day return
rev = -(prices / prices.shift(5) - 1)

print("12-1 momentum on last date:")
print(mom.iloc[-1].round(3))
print("reversal on last date:")
print(rev.iloc[-1].round(3))
```

```
12-1 momentum on last date:
AAA   -0.007
BBB    0.489
CCC    0.205
DDD    0.118
Name: 2021-02-23 00:00:00, dtype: float64
reversal on last date:
AAA    0.031
BBB    0.014
CCC   -0.011
DDD   -0.011
Name: 2021-02-23 00:00:00, dtype: float64
```

BBB is the momentum winner (up 48.9% over the 12-1 window) and AAA the loser, so momentum says long BBB, short AAA. The reversal signal points the other way for AAA: it fell 3.1% in the last week and should bounce, so reversal is long AAA while momentum is short it. In practice, a desk z-scores each signal across the universe (Lesson 3) before combining them. Note also that the first 252 rows of `mom` are `NaN`: you need a year of history before the signal exists — a real constraint for newly listed stocks.

### Example 2: Momentum vs reversal by hand

A stock traded at 50 twelve months ago, 65 one month ago, and 60 today.

- 12-1 momentum: $65/50 - 1 = 0.30$, a strong 30% winner.
- Last-month return: $60/65 - 1 \approx -0.077$, so a one-month reversal signal is $+0.077$: also a buy.

Both signals agree here: a long-term winner that just had a temporary dip. If the stock had instead *risen* to 70 in the last month, momentum would still say buy but reversal would say sell — which is exactly why 12-1 momentum skips the last month.

![Price path from 50 to 65 over the momentum window and down to 60 in the skipped last month that reversal uses](/diagrams/stage-4/statistical-arbitrage-and-signals/04-momentum-vs-reversal-windows.svg)

### Example 3: Carry in currencies and futures

**FX.** The US interest rate is 5% and the Japanese rate is 0.5%. Being long USD and short JPY earns carry of about $5 - 0.5 = 4.5$ percentage points per year, if the exchange rate does not move. A carry strategy goes long high-rate currencies and short low-rate ones.

**Futures.** Crude oil trades at 80 spot and 76 for delivery in one year (backwardation). If spot stays at 80, the futures price rises to 80 by delivery: carry $= (80 - 76)/76 \approx 0.0526$, about 5.3% for the year from holding the futures. A commodity carry strategy is long backwardated contracts and short contango ones.

## Problems

**Problem 1.** A stock's price was 40 twelve months ago, 52 one month ago, and 55 today. Compute its 12-1 momentum and its last-month return. Do momentum and one-month reversal agree?

**Problem 2.** Three stocks: A (price 50, earnings per share 4), B (price 120, EPS 3), C (price 30, EPS −1). Compute earnings yield E/P and rank them from cheapest to most expensive. How would a naive "buy low P/E" rule rank them?

**Problem 3.** Gold trades at 100 spot and 103 for delivery in six months. Compute the carry of a long futures position over the six months, and a simple annualized figure. Which side does a carry strategy take?

**Problem 4.** The Australian short rate is 4% and the Swiss short rate is 1% (annual). Estimate the carry of long AUD/short CHF over three months.

**Problem 5.** Explain why the momentum portfolio tends to crash right after a market bottom, referring to what it is long and short.

**Problem 6.** A raw book-to-price value signal on US stocks is long mostly banks and energy firms and short mostly software firms. In a year when software stocks rise 30% relative to banks and energy, the book loses money even though *within each sector* the cheap stocks beat the expensive ones. Explain what happened and what to do about it.

## Solutions

**Solution 1.** 12-1 momentum: $52/40 - 1 = 0.30$ (30%). Last-month return: $55/52 - 1 \approx 0.0577$ (about 5.8%). Momentum says buy (a 12-month winner). A one-month reversal signal is $-0.0577$, a mild sell (it just rallied). They disagree; in a combined model the stronger, more reliable signal would dominate, and skipping the last month keeps the momentum number itself clean.

**Solution 2.** E/P: A $= 4/50 = 0.080$, B $= 3/120 = 0.025$, C $= -1/30 \approx -0.033$. Cheapest to most expensive: A, B, C. P/E: A $= 12.5$, B $= 40$, C $= -30$. "Buy low P/E" ranks C (−30) as cheapest, then A, then B — putting the loss-making company at the top. E/P avoids this.

**Solution 3.** Carry $= (S - F)/F = (100 - 103)/103 \approx -0.0291$, about −2.9% over six months, roughly −5.8% annualized (doubling as a simple approximation). The market is in contango, so carry for a long is negative; a carry strategy would be **short** the gold future (or underweight it relative to higher-carry commodities).

**Solution 4.** Annual rate differential $4 - 1 = 3$ percentage points; over a quarter, about $3/4 = 0.75$ percentage points, i.e. roughly 0.75% of notional, earned if the exchange rate does not move.

**Solution 5.** In a bear market, the stocks that fell most over the past year are typically the riskiest, highest-beta names — and momentum is short them. The stocks it is long are the defensive names that fell least. When the market rebounds sharply, high-beta losers bounce the most and defensive winners lag. So momentum's short leg rallies hard while its long leg barely moves: the strategy has, in effect, become a large short-beta bet at exactly the wrong moment. Many desks now scale momentum down when its recent volatility spikes, or hedge its time-varying beta.

**Solution 6.** The raw signal mixed two bets: a **sector bet** (long banks and energy, short software, because those sectors are structurally cheap or expensive on book-to-price) and a **stock-picking bet** (cheap vs expensive *within* each sector). The stock-picking bet worked, but the sector bet lost more — software's 30% relative rally swamped it. Fix: **sector-neutralize** the signal, e.g. z-score book-to-price within each sector (or regress out sector dummies, Lesson 8), so the book is long cheap and short expensive stocks inside every sector, with no net sector tilt. Then only the intended bet remains.
