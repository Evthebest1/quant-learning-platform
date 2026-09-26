---
title: "Risk of an Options Book"
order: 4
est_minutes: 35
---

## Theory

A stock position is linear: double the move, double the P&L. An options book is not. Its P&L depends on the underlying's price in a curved way, on implied volatility, on time, and on the interaction between all three. The VaR and position limits from Lesson 1 were built for linear risk and can badly misjudge an options book. This lesson shows how options desks are actually controlled: Greek limits, full-revaluation scenario grids, and special attention to the moments near expiry when Greeks misbehave. It builds directly on the Greeks from Stage 2.

### Step 1: The Taylor expansion of an option book

From Stage 2, the change in value of an option position over a short time, for a move $\Delta S$ in spot and $\Delta\sigma$ in implied volatility, is approximately

$$\Delta V \approx \Delta \cdot \Delta S + \tfrac{1}{2}\Gamma(\Delta S)^2 + \nu\,\Delta\sigma + \Theta\,\Delta t$$

(here the first $\Delta$ is the Greek delta, and $\nu$ is vega). Each Greek adds up across positions in the same underlying, so the book has a single delta, gamma, vega and theta per underlying. This expansion is the basis of Greek limits — and its failures are the reason we need more than Greek limits.

### Step 2: Greek limits

Options desks usually have a limit on each Greek, expressed in money so that different underlyings can be compared:

- **Dollar delta** $= \Delta \cdot S$: the equivalent stock position. Most desks hedge delta close to zero daily (Hedging an Option Position), so this limit mostly catches failures to hedge.
- **Dollar gamma**: the P&L from the gamma term for a 1% move in spot, $\tfrac{1}{2}\Gamma (0.01 S)^2$. It measures how fast the delta hedge goes stale. Short gamma means you lose on big moves in either direction.
- **Vega**: P&L per one vol point (0.01 change in implied volatility). This is typically the biggest risk of an options desk.
- **Theta**: P&L per day from the passage of time. Not usually limited, but watched: a short-options book earns theta as payment for being short gamma and vega.

A key subtlety is **vega bucketing**. Vega of a 1-month option and vega of a 2-year option are not the same risk: short-dated implied vols move much more than long-dated ones, and they don't always move together. A book long 1-month vega and short 2-year vega can show net vega of zero while carrying a large bet on the shape of the volatility term structure. Desks therefore limit vega per expiry bucket (and often per strike bucket, to control skew risk from The Volatility Smile and Skew), not just in total.

### Step 3: Why Greeks aren't enough

Greeks are derivatives — local, first- or second-order information. They describe what happens for *small* moves. For large moves, three things go wrong:

1. The gamma term is only the second-order approximation; higher-order terms matter for big moves.
2. Greeks themselves change as spot and vol move. A short out-of-the-money put has small gamma today, but after a 15% crash it is at the money with large gamma.
3. Spot and vol moves are correlated. In equities, big drops usually come with big vol spikes (the skew exists for this reason). The worst scenario is a *combination*, and Greeks examined one at a time don't capture it.

A short-gamma book can look almost riskless on its Greeks — delta hedged to zero, modest vega — and still lose many times its expected daily P&L on a large move.

### Step 4: Scenario grids — full revaluation

The standard fix is a **scenario grid** (also called a **spot-vol ladder** or **risk matrix**). You choose a set of spot shifts (say −15% to +15%) and a set of implied-volatility levels, then **fully revalue** every option in the book at each combination with the pricing model. No Taylor approximation: every cell is the true model P&L if that scenario happened right now.

The grid gives the risk manager two things:

- **The shape** of the book's risk. A short-options book shows a "frown" of losses away from the center; a long-options book shows a "smile" of gains.
- **The worst cell**, which becomes a limit: "no cell in the grid may show a loss larger than \$X." This is the key options-desk limit, because it captures large-move and cross effects that no single Greek sees.

Example 2 builds a grid for a short straddle.

### Step 5: Reading the grid

When you read a grid, check three things:

1. **Where the worst cells are.** For a short-options book, they are in the corners — large spot move plus higher vol.
2. **Which corners are realistic.** For equity indices, spot down together with vol up is the realistic crash scenario; spot up with vol up is less common (though it happens for single stocks, for example around takeovers). Risk managers focus on the plausible corners but don't ignore the others.
3. **How fast losses grow toward the edges.** Losses that accelerate toward the edge of the grid mean the true tail (beyond the grid) is worse still. A book whose worst cell sits at the edge of the grid needs a wider grid.

### Step 6: Gamma near expiry

Gamma for an at-the-money option is roughly

$$\Gamma \approx \frac{\phi(0)}{S\sigma\sqrt{T}}$$

where $\phi(0) \approx 0.399$ is the standard normal density at zero. As time to expiry $T$ shrinks, gamma grows like $1/\sqrt{T}$. An option with one day left has $\sqrt{63} \approx 7.9$ times the gamma of the same at-the-money option with three months left. Delta flips from near 0 to near 1 over a tiny range of prices, so the hedge needs constant adjustment, and a short position in these options can lose quickly on a small move.

![At-the-money gamma rising slowly then exploding in the last days before expiry, about 7.9 times larger with one day left](/diagrams/stage-4/risk-management-in-practice/04-gamma-near-expiry.svg)

### Step 7: Pin risk

At expiry, an option is either exercised (if in the money) or expires worthless. If the stock closes very near the strike, you do not know which will happen — particularly for a short option, where the *buyer* decides. This is **pin risk**.

Concretely: you are short 1,000 call contracts (each on 100 shares) with strike \$50, and the stock closes at \$50.02. If the holders exercise, you are assigned and end up short 100,000 shares. If they don't, you have no position. You find out after the market closes, often going into a weekend. Whatever you guess, you might be wrong, and on Monday you are either unexpectedly short 100,000 shares or you have hedged a position you don't have. A \$2 move at the open is then a \$200,000 surprise.

Desks manage pin risk by reducing large open positions near the strike before expiry, and risk managers watch "expiring positions near the strike" as a separate report.

### Step 8: Other options-specific risks

A few more that options risk managers track:

- **Skew and smile risk**: the shape of the volatility surface changing, captured by vega limits by strike bucket.
- **Vol of vol**: exotic products (Exotic and Structured Products) can be sensitive to how volatile volatility itself is.
- **Jump-to-default**: a short put on a single stock can lose almost the full strike if the company collapses; the scenario grid must include a "stock goes to zero" scenario.
- **Correlation**: basket and dispersion trades depend on correlations between underlyings (and Lesson 6 explains why correlations misbehave in crises).

## Examples

### Example 1: Greeks of a short straddle

A desk sells 100 straddles (each: one at-the-money call plus one put on one unit of stock) with spot \$100, strike 100, three months to expiry, implied vol 20\%, zero rates. Using Black–Scholes from Stage 2, $d_1 = \tfrac{1}{2}\sigma\sqrt{T} = 0.05$, so for the book:

- Delta: $-100 \times (2N(0.05) - 1) \approx -3.99$ — nearly delta neutral.
- Gamma: $-100 \times 2\phi(0.05)/(S\sigma\sqrt{T}) = -100 \times 2 \times 0.3984/10 \approx -7.97$.
- Vega: about $-39.8$ per vol point.
- Theta: about $+4.37$ per calendar day.

Taylor estimate for a +10 move in spot: $-3.99(10) + \tfrac{1}{2}(-7.97)(100) \approx -438$. For −10: $+39.9 - 398.5 \approx -359$. The full revaluation in Example 2 gives −393 and −345 — the Taylor estimate is in the right area but misses the true loss by more than 10% on the upside, and it would get worse for bigger moves or with a vol shift at the same time.

### Example 2: A spot × vol scenario grid

Fully revalue the same book on a grid of spots and implied vols, reporting P&L relative to today:

```python
import numpy as np
from scipy.stats import norm

def bs(S, K, T, vol, kind):
    d1 = (np.log(S / K) + 0.5 * vol**2 * T) / (vol * np.sqrt(T))   # r = 0
    d2 = d1 - vol * np.sqrt(T)
    if kind == "call":
        return S * norm.cdf(d1) - K * norm.cdf(d2)
    return K * norm.cdf(-d2) - S * norm.cdf(-d1)

S0, K, T, vol0, qty = 100.0, 100.0, 0.25, 0.20, -100   # short 100 straddles

def book(S, vol):
    return qty * (bs(S, K, T, vol, "call") + bs(S, K, T, vol, "put"))

base = book(S0, vol0)
print(f"premium received = {-base:.2f}")
spots = [85, 90, 95, 100, 105, 110, 115]
vols = [0.15, 0.20, 0.30, 0.40]
print("vol spot:" + "".join(f"{s:>8}" for s in spots))
for v in vols:
    row = [book(s, v) - base for s in spots]
    print(f"{v:>8.2f} " + "".join(f"{x:8.0f}" for x in row))
```

```
premium received = 797.55
vol spot:      85      90      95     100     105     110     115
    0.15     -710    -254      83     199      59    -279    -722
    0.20     -743    -345     -80       0    -115    -393    -781
    0.30     -898    -607    -436    -398    -492    -702   -1007
    0.40    -1135    -920    -806    -796    -884   -1061   -1315
```

Read it row by row. Along the 0.20 row (vol unchanged), losses grow roughly quadratically in the spot move — the short gamma. Down the 100 column (spot unchanged), each 10 vol points costs about 398, matching the vega of −39.8 per point. The worst cell is spot 115 with vol 40%: a loss of 1,315, well over the 797.55 of premium collected. The only profitable cells are those where vol *falls* and spot barely moves. That is the business of selling options: small, steady gains in quiet markets, large losses in the corners.

![Short straddle P&L vs spot: full revaluation, the delta-gamma estimate that overstates big-move losses, and a vol-up scenario](/diagrams/stage-4/risk-management-in-practice/04-short-straddle-full-vs-taylor.svg)

### Example 3: Pin risk in numbers

A desk is short 500 call contracts (100 shares each) struck at \$80, expiring Friday. The stock closes Friday at \$80.05. The desk had been hedging with a delta near 0.5, so it holds 25,000 shares long. Two outcomes:

- All calls are exercised: the desk delivers 50,000 shares, and ends up short $50{,}000 - 25{,}000 = 25{,}000$ shares.
- No calls are exercised: the desk is left long 25,000 shares.

Either way it holds 25,000 shares of unintended exposure, in an unknown direction, over the weekend. A \$3 gap on Monday is a \$75,000 swing either way. Closing or rolling the position on Thursday or Friday, before the close, removes this risk for the cost of some spread.

## Problems

**Problem 1.** A book in one stock has gamma of −2,000 (shares per \$1 move) and is delta hedged. The stock trades at \$50. Estimate the gamma P&L for a 5% move and for a 10% move. What does the comparison tell you?

**Problem 2.** A book has +\$10,000 vega per vol point in 1-month options and −\$10,000 per vol point in 1-year options. What is its net vega? One day, 1-month implied vol rises 5 points and 1-year implied vol rises 2 points. What is the P&L?

**Problem 3.** Using the grid in Example 2, suppose the desk's scenario limit is a maximum loss of 1,000 in any cell. Is it breached? If the desk reduces the number of straddles to fix it, how many straddles can it hold at most? (Assume P&L scales linearly with the number of straddles.)

**Problem 4.** An at-the-money option has three months to expiry. Using $\Gamma \propto 1/\sqrt{T}$, by what factor is gamma larger when only one week (5 trading days out of 252) remains?

**Problem 5.** Explain why a desk that is delta neutral and vega neutral in total can still lose a lot of money in a market crash. Name at least two risks it may still carry.

## Solutions

**Solution 1.** The gamma P&L is $\tfrac{1}{2}\Gamma(\Delta S)^2$. A 5% move is \$2.50: $\tfrac{1}{2}(-2000)(6.25) = -6{,}250$, i.e. a loss of \$6,250. A 10% move is \$5: $\tfrac{1}{2}(-2000)(25) = -25{,}000$, i.e. \$25,000. Doubling the move quadruples the loss — the defining feature of short gamma, and the reason a linear (delta-only) VaR model, which sees almost no risk in a delta-hedged book, understates the risk of a short-options book in big moves.

**Solution 2.** Net vega is $10{,}000 - 10{,}000 = 0$. P&L: $10{,}000 \times 5 - 10{,}000 \times 2 = 50{,}000 - 20{,}000 = 30{,}000$, a gain of \$30,000. Zero net vega hid a bet on the term structure: the book gains when short-dated vol rises more than long-dated vol (common in sell-offs) and loses in the reverse. This is why vega is limited by expiry bucket.

**Solution 3.** The worst cell is −1,315, so the 1,000 limit is breached. Per straddle the worst loss is $1315/100 = 13.15$. The maximum number is $1000/13.15 \approx 76.0$, so at most 76 straddles (76 gives a worst cell of about 999). The desk must buy back 24 straddles.

**Solution 4.** The ratio is $\sqrt{T_{\text{old}}/T_{\text{new}}} = \sqrt{0.25/(5/252)} = \sqrt{0.25 \times 50.4} = \sqrt{12.6} \approx 3.55$. Gamma is about 3.5 times larger with one week left.

**Solution 5.** Net delta and net vega are sums of first-order sensitivities; they say nothing about large moves or about what's inside the totals. The book can still carry: (a) **negative gamma**, so a large move in either direction loses money quadratically, even from a delta-neutral start; (b) **term-structure or skew risk**, since zero total vega can hide long vega in one expiry or strike and short vega in another, and crashes reshape the surface (short-dated and downside vols spike most); (c) **cross effects**, since spot and vol move together in a crash and the combined loss is larger than each alone; and (d) **jump or default risk** in single names. A scenario grid with full revaluation, plus bucketed vega limits, catches most of these.
