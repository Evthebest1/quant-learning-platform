---
title: "Options Market Making"
order: 6
est_minutes: 35
---

## Theory

Everything so far was about a single stock. Options market makers do the same job — two-sided quotes, earn the edge, manage inventory — but their inventory is not "number of shares". It is a bundle of Greeks: delta, gamma, vega, theta. This lesson rebuilds the market-making picture in that language. It relies on Stage 2, Options, Greeks & Volatility, especially "Delta", "Gamma", "Implied Volatility and the Vol Surface", and "Hedging an Option Position".

### Step 1: Options are quoted in volatility, not in price

A stock market maker thinks in prices. An options market maker thinks in **implied volatility**: the volatility that, plugged into Black–Scholes, gives the option's price (Stage 2). The reason is that implied vol is comparable across strikes and expiries, while prices are not; an option costing 4.00 and one costing 0.40 can be equally cheap in vol terms.

So the desk first decides a **fair vol** for each option (from its volatility surface model), then quotes a **vol bid** and **vol ask** around it, and only then converts to prices. The conversion uses **vega**, the change in option price per one-point (0.01) change in vol.

Numbers: a 3-month at-the-money call with $S = K = 100$, zero rates, fair vol 20%. Black–Scholes gives a price of about 3.988, and vega is about 0.199 per vol point. Quoting 19.5% / 20.5% vol gives prices of about 3.888 / 4.087. The half-width of half a vol point is worth about 0.1 in price. Because a listed equity option contract covers 100 shares, that is roughly \$10 of edge per contract.

### Step 2: The first thing you do after a fill — delta hedge

Suppose a customer buys 10 of these calls from you. You are now short calls. Their **delta**, $\Delta = N(d_1)$, is about 0.52: for each 1.00 the stock rises, each call gains about 0.52 and your short position loses that. Your total exposure is like being short $10 \times 100 \times 0.52 = 520$ shares.

An options market maker has no view on direction, so within seconds of the fill it buys about 520 shares of stock. Now small stock moves roughly cancel. This is **delta hedging** (Stage 2, "Hedging an Option Position"), and it turns the position from a directional bet into a bet on something else. That "something else" is the core of the business.

### Step 3: What's left after delta hedging — gamma and theta

Delta changes as the stock moves; the rate is **gamma**, $\Gamma$. A delta-hedged *short* option position loses on big moves in either direction and gains a little each day from **theta** (time decay). Over a short interval $dt$ with stock move $\Delta S$, the PnL of a delta-hedged short option is approximately

$$\text{PnL} \approx \tfrac{1}{2}\,\Gamma\,\left(\sigma_{\text{imp}}^2 S^2\,dt - (\Delta S)^2\right)$$

The first term is the theta you collect, set by the vol you sold at. The second is the gamma loss, set by how much the stock actually moved. You break even when $|\Delta S| = \sigma_{\text{imp}} S \sqrt{dt}$.

Our call has $\Gamma \approx 0.0398$. With $dt = 1/252$ (one trading day), the theta collected per option is about $\frac{1}{2}(0.0398)(0.04)(10{,}000)/252 \approx 0.0316$, and the breakeven daily move is $0.20 \times 100/\sqrt{252} \approx 1.26$. If the stock moves 2.00 that day, gamma loss is $\frac{1}{2}(0.0398)(4) \approx 0.0797$ and the day's net is about $-0.048$ per option.

Over the option's life this adds up to a clean statement: **a delta-hedged short option makes money if realized volatility is below the implied vol you sold, and loses if it is above.** The options market maker's inventory risk is therefore *volatility* risk.

![Daily PnL of a delta-hedged short option vs the stock move: small moves earn theta, moves beyond Â±1.26 lose](/diagrams/stage-4/market-making-mechanics/06-short-gamma-daily-pnl.svg)

### Step 4: The edge and the vol bet, separated

Your total PnL on the trade has two pieces:

1. **Edge**: the difference between the vol you traded at and fair vol, times vega. Selling at 21% when fair is 20% locks in about $1 \times 0.199 = 0.199$ per option. This is the options version of spread capture (Lesson 1).
2. **Vol inventory PnL**: roughly vega times (fair implied vol minus realized vol) in points, for a position held to expiry. If realized comes in at 15%, the short position gains about $5 \times 0.199 \approx 1.0$; at 25% it loses about 1.0.

The second piece is typically much larger than the first. Just like a stock market maker whose inventory PnL swamps the spread (Lesson 3), an options market maker lives or dies by how it manages Greek inventory, not by the edge per trade.

### Step 5: Managing Greek inventory — aggregate, hedge, skew

A real options book has thousands of positions across strikes and expiries. The desk aggregates them into a few risk numbers:

- **Net delta**: hedged continuously with stock or futures.
- **Net gamma**: short gamma means losses on big moves; it can only be hedged with *other options*, not with stock.
- **Net vega**: exposure to implied vol levels, usually broken down by expiry (**term structure**) and by strike (**skew**, Stage 2, "Volatility Smile and Skew").

The key tool for gamma and vega is the same as Lesson 4's: **skew the quotes**. If the book is short vega in 3-month options, the desk raises its vol bid and ask in that expiry: customers who want to sell vol now find a better price, and those who want to buy find a worse one. Flow gradually rebalances the book. It is Avellaneda–Stoikov in vol space: reservation vol instead of reservation price.

When skewing is not enough, the desk trades other options to offset (buying vega in a liquid expiry to cover a short in an illiquid one) and accepts the residual term-structure or skew risk. A book with zero net vega — say short 1-month vega and long 3-month vega — can still lose badly if short-dated vol rises while long-dated vol falls.

### Step 6: What's different from stock market making

- **Many instruments, few risk factors.** A single underlying may have hundreds of listed options. The desk quotes all of them off one vol surface, so a fill in one option moves the quotes on all related options.
- **Adverse selection comes through vol and direction.** Informed option traders often know about coming moves (buying calls before takeovers) or coming vol (buying options before announcements). Markouts (Lesson 5) are computed both on price and on implied vol.
- **Hedging is costly and discrete.** Delta hedges cross the stock spread, and you cannot rebalance continuously; the gap between continuous theory and discrete practice is a real, measurable cost (Lesson 7).
- **Event risk is bigger.** An earnings gap hits a short-gamma book with the full $(\Delta S)^2$ term at once, far outside any daily breakeven. Desks price vol for event days separately.

## Examples

### Example 1: From vol quote to price quote

A put has fair vol 30%, vega 0.12 per vol point and a fair price of 2.40. The desk quotes 29.25% / 30.75%. Price bid $\approx 2.40 - 0.75 \times 0.12 = 2.31$, price ask $\approx 2.40 + 0.75 \times 0.12 = 2.49$. The price spread 0.18 is 1.5 vol points times vega. (The linear conversion is an approximation that works well for small vol changes.)

### Example 2: Delta-hedged short call, simulated under different realized vols

The desk sells an at-the-money 3-month call at 21% vol when fair is 20%, delta hedges daily at 20% vol, and holds to expiry. We simulate 5,000 stock paths for three realized volatilities.

```python
import numpy as np
from scipy.stats import norm

def bs_call(S, K, T, vol):
    d1 = (np.log(S / K) + 0.5 * vol**2 * T) / (vol * np.sqrt(T))
    return S * norm.cdf(d1) - K * norm.cdf(d1 - vol * np.sqrt(T)), norm.cdf(d1)

S0, K, T, n_steps, n_paths = 100.0, 100.0, 0.25, 63, 5000
mid_vol, sell_vol = 0.20, 0.21    # fair implied vol, and the vol we sell at (our edge)
dt = T / n_steps

def short_call_hedged(real_vol, seed=0):
    rng = np.random.default_rng(seed)
    S = np.full(n_paths, S0)
    premium, delta = bs_call(S, K, T, sell_vol)[0], bs_call(S, K, T, mid_vol)[1]
    cash = premium - delta * S                    # sell call, buy delta shares
    for i in range(1, n_steps + 1):
        S = S * np.exp(-0.5 * real_vol**2 * dt + real_vol * np.sqrt(dt) * rng.standard_normal(n_paths))
        tau = T - i * dt
        new_delta = bs_call(S, K, tau, mid_vol)[1] if tau > 1e-12 else (S > K).astype(float)
        cash -= (new_delta - delta) * S            # rebalance the hedge
        delta = new_delta
    return cash + delta * S - np.maximum(S - K, 0)  # unwind hedge, pay option payoff

edge = bs_call(S0, K, T, sell_vol)[0] - bs_call(S0, K, T, mid_vol)[0]
print(f"edge at trade time (1 vol point): {edge:.4f}")
for rv in [0.15, 0.20, 0.25]:
    pnl = short_call_hedged(rv)
    print(f"realized vol {rv:.2f}: mean PnL={pnl.mean():+.4f}  std={pnl.std():.4f}")
```

```
edge at trade time (1 vol point): 0.1992
realized vol 0.15: mean PnL=+1.1920  std=0.4567
realized vol 0.20: mean PnL=+0.1958  std=0.4365
realized vol 0.25: mean PnL=-0.7999  std=0.6951
```

When realized vol equals fair vol, the average PnL is the edge, about 0.2. Five vol points either way adds or subtracts about $5 \times 0.199 \approx 1.0$, exactly as Step 4 predicted. Even at realized 20%, the standard deviation (about 0.44) is more than twice the edge: daily rather than continuous hedging leaves noise, so single trades are lottery tickets and the edge only shows up over many trades.

### Example 3: Aggregating a small book

A desk holds: long 200 contracts of a 1-month option with vega 0.08, short 150 contracts of a 3-month option with vega 0.16 (both on the same stock, contract multiplier 100). Net vega per vol point:

$$200 \times 100 \times 0.08 - 150 \times 100 \times 0.16 = 1{,}600 - 2{,}400 = -800$$

The book loses about \$800 for each one-point rise in implied vol if all expiries move together. But the long is in 1-month and the short in 3-month, so if 1-month vol rises 2 points while 3-month vol is unchanged, the book *gains* $1{,}600 \times 2 = 3{,}200$. Net vega hides term-structure risk; desks report vega by expiry bucket for this reason.

## Problems

**Problem 1.** An option has fair vol 24.5% and vega 0.25 per vol point. The desk quotes 24.0% / 25.0%. What is the price width of the quote, and the edge per contract (multiplier 100) on a fill at either side?

**Problem 2.** A customer sells you 50 put contracts with delta −0.40 each (multiplier 100). What stock trade delta-hedges your new position?

**Problem 3.** You are short a delta-hedged option with $\Gamma = 0.05$ on a stock at 50, sold at 30% implied vol. Using $dt = 1/252$, compute the theta you collect in one day, the breakeven daily move, and the net PnL if the stock moves 1.50.

**Problem 4.** In Example 2, estimate the mean PnL if realized vol were 18%. Explain your reasoning.

**Problem 5.** A book is long 200 contracts with vega 0.15 and short 300 contracts with vega 0.10 (multiplier 100). What is net vega? Give a scenario in which this "vega-flat" book loses money on a vol move.

## Solutions

**Solution 1.** One vol point wide, so the price width is $1 \times 0.25 = 0.25$. Each side is half a point from fair, so the edge is $0.5 \times 0.25 = 0.125$ per option, or \$12.50 per contract.

**Solution 2.** You are long 50 puts. Position delta: $50 \times 100 \times (-0.40) = -2{,}000$ shares-equivalent. To neutralise, buy 2,000 shares.

**Solution 3.** Theta collected: $\frac{1}{2}(0.05)(0.09)(2{,}500)/252 \approx 0.0223$ per option. Breakeven move: $0.30 \times 50/\sqrt{252} \approx 0.945$. Gamma loss on a 1.50 move: $\frac{1}{2}(0.05)(2.25) = 0.05625$. Net: $0.0223 - 0.0563 \approx -0.034$ per option. The move was bigger than breakeven, so the short-gamma position lost.

**Solution 4.** From Step 4, mean PnL $\approx$ edge $+$ vega $\times$ (fair vol $-$ realized vol) in points $\approx 0.199 + 0.199 \times 2 \approx 0.60$. The simulation's results at 15%, 20% and 25% sit almost exactly on this straight line, so linear interpolation is reliable here.

**Solution 5.** Net vega: $200 \times 100 \times 0.15 - 300 \times 100 \times 0.10 = 3{,}000 - 3{,}000 = 0$. It is flat only to a parallel shift of all vols. If the two positions are at different strikes or expiries — for example, long near-dated at-the-money options and short far-dated or out-of-the-money options — then a move where the vol of the short leg rises while the long leg's vol falls (a steepening of skew or term structure) loses on both legs at once.
