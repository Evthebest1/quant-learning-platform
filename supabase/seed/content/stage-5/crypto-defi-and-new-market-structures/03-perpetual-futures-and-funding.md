---
title: "Perpetual Futures, Funding Rates and the Basis Trade"
order: 3
est_minutes: 32
---

## Theory

The most traded instrument in crypto is not bitcoin itself but a derivative on it: the **perpetual future**, or **perp**. It is a futures contract that never expires. That sounds like a small change, but it forces a new mechanism, the **funding rate**, which in turn creates one of the most popular trades in crypto, the cash-and-carry basis trade. This lesson builds all three, then does the liquidation math that governs leveraged positions.

### Step 1: Recall the ordinary future

From Forwards and Futures in Stage 2 The Instrument Map: a future is an agreement to buy an asset at a fixed price on a fixed date. As expiry approaches, the future's price $F$ must converge to the spot price $S$, because on the last day the future *is* a claim on the spot asset. That convergence is what ties a dated future to spot.

The difference $F - S$ is the **basis**. By the cost-of-carry argument from Forward Pricing and Cost of Carry, before expiry $F \approx S(1 + r\tau)$ for a short time $\tau$ and financing rate $r$. If the future trades too rich, you buy spot, sell the future, hold to expiry and collect the difference.

### Step 2: Remove the expiry, and something else must anchor the price

A perpetual future has no expiry date. You can hold a long or short position indefinitely, with margin, and close it whenever you like. That is convenient: no rolling from one contract to the next. But without expiry, nothing forces the perp price to converge to spot. A crowd of bullish traders could bid the perp far above spot and it would stay there.

The fix is a periodic cash transfer between longs and shorts called **funding**:

- If the perp trades **above** the spot index, longs pay shorts.
- If the perp trades **below** the spot index, shorts pay longs.

Think of it as a rent charged to whichever side is more crowded. When the perp is rich, holding a long becomes expensive and holding a short earns income, so traders sell perps and buy spot until the premium shrinks. Funding is the rubber band that pulls the perp back to the index.

![Perp above index: longs pay shorts; perp below index: shorts pay longs](/diagrams/stage-5/crypto-defi-and-new-market-structures/03-funding-direction.svg)

### Step 3: The funding rate formula

Funding is exchanged at fixed intervals; eight hours is common, and some venues use one hour. At each interval, a position with notional value $N$ (contract size times mark price) pays or receives

$$\text{payment} = N \times F_{\text{rate}}$$

where a positive $F_{\text{rate}}$ means longs pay shorts. Venues differ in details, but most rates follow the same template. Define the **premium** as the perp's relative deviation from the spot index $I$, averaged over the interval:

$$\text{premium} = \frac{P_{\text{perp}} - I}{I}$$

Then

$$F_{\text{rate}} = \text{premium} + \text{clamp}\left(\text{interest} - \text{premium},\ -c,\ c\right)$$

where "interest" is a small fixed rate reflecting the difference between borrowing costs of the two currencies, and $\text{clamp}(u, -c, c)$ caps $u$ into the band $[-c, c]$. The effect: when the premium is small, the funding rate is just the fixed interest term (a baseline that longs pay); when the premium is large, the funding rate tracks the premium itself. Venues also cap the rate per interval.

A simple number: an 8-hour rate of 0.01% on a 1,000,000 notional long means the long pays 100 to the shorts every eight hours. With three payments a day, the annualized rate is $0.0001 \times 3 \times 365 = 0.1095$, about 11% a year. Small-looking numbers compound into large carry.

![Funding rate vs premium: flat at the 0.01% interest term for small premiums, tracking the premium beyond the clamp](/diagrams/stage-5/crypto-defi-and-new-market-structures/03-funding-vs-premium.svg)

### Step 4: The basis trade (cash and carry)

Funding creates a trade. When funding is persistently positive (usually because speculators want leveraged long exposure):

1. Buy 1 BTC of spot.
2. Short 1 BTC of perp.

The position is **delta neutral**: if BTC rises 10%, spot gains what the perp short loses. What remains is the funding income the short receives. This is the crypto version of the cash-and-carry trade, and it is also run with dated futures: if a quarterly future trades at 61,500 while spot is 60,000 with 90 days to expiry, buying spot and shorting the future locks in $1500/60000 = 2.5\%$ over 90 days, or $0.025 \times 365/90 \approx 10.1\%$ annualized (simple).

The difference: with a dated future the carry is locked in at trade time; with a perp the carry is **floating**. It is paid period by period and can turn negative. The risks of the basis trade are therefore:

- **Funding flips.** In a sell-off, the perp can trade below spot and shorts start paying.
- **Margin on the short leg.** The spot leg sits in custody; the perp short needs margin. A sharp rally creates losses on the short that must be covered immediately even though the spot leg gained the same amount. If margin runs out, the short is liquidated and the hedge disappears.
- **Venue risk.** Both legs usually sit on exchanges (Lesson 2).

### Step 5: Leverage and the liquidation price

On a perp you post **initial margin** $M = N/L$, where $L$ is the leverage. The venue requires your equity to stay above a **maintenance margin**, a fraction $m$ of the position's current notional. If equity falls below it, the liquidation engine closes your position.

Derive the liquidation price for a long of $Q$ contracts entered at price $P_0$ (a linear, stablecoin-margined contract, ignoring fees and funding). Initial margin: $Q P_0 / L$. At price $P$, equity is margin plus unrealized profit:

$$\text{equity}(P) = \frac{Q P_0}{L} + Q(P - P_0)$$

Liquidation happens where equity equals the maintenance requirement $m Q P$:

$$\frac{P_0}{L} + P - P_0 = m P \quad\Longrightarrow\quad P_{\text{liq}}^{\text{long}} = P_0\,\frac{1 - 1/L}{1 - m}$$

For a short, profit is $Q(P_0 - P)$, and the same steps give

$$P_{\text{liq}}^{\text{short}} = P_0\,\frac{1 + 1/L}{1 + m}$$

Intuition first: with 10x leverage your margin is 10% of notional, so a 10% adverse move wipes it out. The maintenance margin means you are liquidated slightly *before* that, at about a 9.5% move. At 100x, a half-percent wiggle, which is routine intraday noise, is enough.

![Adverse move to liquidation vs leverage: 9.55% at 10x, 4.52% at 20x and 0.50% at 100x, against a 4% typical daily move](/diagrams/stage-5/crypto-defi-and-new-market-structures/03-liquidation-distance.svg)

### Step 6: Why liquidations cluster

Liquidation is a forced market order. When many traders use high leverage in the same direction, their liquidation prices sit close together. A price move that liquidates the first group triggers forced selling, which pushes the price further and liquidates the next group. This is a **liquidation cascade**, and it is why crypto shows sudden wicks: sharp moves that partly reverse once forced flow is done. Venues keep an **insurance fund** to absorb losses when positions are closed at prices worse than bankruptcy (equity below zero); if the fund is exhausted, some venues use **auto-deleveraging**, forcibly closing profitable opposing positions. For a quant, funding rates and aggregate open interest are useful gauges of how crowded and how fragile the leveraged positioning is.

## Examples

### Example 1: Liquidation prices across leverage

Entry price 100, maintenance margin 0.5%:

```python
import numpy as np

P0, m = 100.0, 0.005                     # entry price, maintenance margin rate
L = np.array([2, 5, 10, 20, 50, 100])
long_liq = P0 * (1 - 1 / L) / (1 - m)
short_liq = P0 * (1 + 1 / L) / (1 + m)
for Li, a, b in zip(L, long_liq, short_liq):
    print(f"{Li:>3}x  long liq={a:7.3f} ({a/P0-1:+.2%})  short liq={b:7.3f} ({b/P0-1:+.2%})")
```

```
  2x  long liq= 50.251 (-49.75%)  short liq=149.254 (+49.25%)
  5x  long liq= 80.402 (-19.60%)  short liq=119.403 (+19.40%)
 10x  long liq= 90.452 (-9.55%)  short liq=109.453 (+9.45%)
 20x  long liq= 95.477 (-4.52%)  short liq=104.478 (+4.48%)
 50x  long liq= 98.492 (-1.51%)  short liq=101.493 (+1.49%)
100x  long liq= 99.497 (-0.50%)  short liq=100.498 (+0.50%)
```

The distance to liquidation is roughly $1/L - m$. If the asset has 4% daily volatility, a 20x position is liquidated by a little more than a one-standard-deviation daily move.

*Why this matters on a desk:* a basis trade's perp short at 10x leverage would be liquidated by a 9.5% rally, which happens in crypto. Basis desks run the short leg at low leverage (2 to 3x) and keep extra collateral ready.

### Example 2: Simulating a year of perp carry

Model 8-hour funding rates as independent draws with mean 0.01% and standard deviation 0.02% (a toy model; real funding is autocorrelated and regime-dependent), and collect them on a 1,000,000 short perp hedged with spot:

```python
import numpy as np

rng = np.random.default_rng(7)
n = 3 * 365                               # one year of 8-hour funding periods
funding = rng.normal(0.0001, 0.0002, n)   # per-period funding rates
notional = 1_000_000
pnl = notional * funding                  # short perp receives funding when rate > 0
print(f"mean rate per period: {funding.mean():.6f}")
print(f"periods paying the short: {(funding > 0).mean():.1%}")
print(f"total funding collected: {pnl.sum():,.0f}")
print(f"annualized carry: {pnl.sum() / notional:.2%}")
```

```
mean rate per period: 0.000084
periods paying the short: 68.0%
total funding collected: 92,143
annualized carry: 9.21%
```

Even with a third of periods paying the wrong way, the carry adds up to about 9% (the theoretical mean would be 10.95%; the sample mean came in slightly low). The real risks are the ones not in this model: a sustained negative-funding regime and margin calls on the short leg.

### Example 3: Computing a funding rate

Over an interval the perp averages 30,090 while the index averages 30,000. Interest term 0.01%, clamp band $c = 0.05\%$. Premium: $90/30000 = 0.003$, i.e. 0.3%. Then $\text{interest} - \text{premium} = 0.0001 - 0.003 = -0.0029$, clamped to $-0.0005$. Funding rate: $0.003 - 0.0005 = 0.0025$, i.e. 0.25% for the interval (before any venue cap). A long with 500,000 notional pays 1,250 for this single interval. Such a large premium signals a heavily crowded long side.

## Problems

**Problem 1.** An 8-hour funding rate of 0.03% persists for a week. What does a 2,000,000 notional long pay in total? What is the annualized rate if it persisted all year?

**Problem 2.** Derive the liquidation price of a short perp position with leverage $L$ and maintenance margin rate $m$, starting from the equity equation. Evaluate it for entry 2,000, $L = 25$, $m = 0.4\%$.

**Problem 3.** Spot ETH is 2,000 and a 60-day future trades at 2,030. Compute the simple annualized basis. If your financing cost for holding spot is 5% a year, is cash and carry attractive?

**Problem 4.** A trader runs a basis trade: long 10 BTC spot at 50,000 in custody, short 10 BTC perp on an exchange with 50,000 of margin posted and a maintenance margin rate of 0.5%. BTC rallies to 57,000. At what price was the short liquidated? What would the margin account's equity be at 57,000 without liquidation? Explain why the trade is in trouble even though it is "hedged".

**Problem 5.** The premium over an interval is $-0.2\%$ (perp below index), the interest term is 0.01%, and the clamp is $c = 0.05\%$. Compute the funding rate. Which side pays?

## Solutions

**Solution 1.** Per interval: $2000000 \times 0.0003 = 600$. A week has $7 \times 3 = 21$ intervals, so the long pays $21 \times 600 = 12600$. Annualized: $0.0003 \times 3 \times 365 = 0.3285$, about 32.9%, a very expensive cost of carry for a leveraged long.

**Solution 2.** For a short of $Q$ contracts at $P_0$: $\text{equity}(P) = Q P_0/L + Q(P_0 - P)$. Set equal to $m Q P$ and divide by $Q$: $P_0/L + P_0 - P = mP$, so $P(1 + m) = P_0(1 + 1/L)$ and $P_{\text{liq}} = P_0(1 + 1/L)/(1 + m)$. With the numbers: $2000 \times 1.04 / 1.004 = 2080/1.004 \approx 2071.71$, a rally of about 3.6%.

**Solution 3.** Basis $= 30/2000 = 0.015$ over 60 days. Annualized: $0.015 \times 365/60 \approx 0.09125$, about 9.1%. Net of 5% financing, about 4.1% a year of locked-in carry (before fees and ignoring margin costs on the short), so it is attractive if the counterparty and margin risks are acceptable.

**Solution 4.** The short's notional is $10 \times 50000 = 500000$ against 50,000 of margin, so $L = 10$. Its liquidation price is $50000 \times 1.1/1.005 \approx 54726$, a rally of under 9.5%, so the short is closed around there, well before 57,000. Without liquidation, the loss at 57,000 would be $10 \times 7000 = 70000$ and equity would be $50000 - 70000 = -20000$. The combined position is flat in P&L: the spot leg gained exactly what the short lost. But that gain sits in custody on a different venue and cannot meet the margin call instantly. Once the short is liquidated, the trader holds unhedged spot and has paid liquidation fees. Hedged in P&L is not the same as hedged in liquidity: the short leg needs low leverage or fast collateral top-ups to survive large moves.

**Solution 5.** $\text{interest} - \text{premium} = 0.0001 - (-0.002) = 0.0021$, clamped to $0.0005$. Funding rate: $-0.002 + 0.0005 = -0.0015$, i.e. $-0.15\%$ for the interval. Negative means shorts pay longs, which rewards traders for buying the cheap perp and pulls its price back up toward the index.
