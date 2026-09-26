---
title: "Pricing Interest Rate Swaps"
order: 6
est_minutes: 32
---

## Theory

In Stage 2 you met the interest rate swap as a contract: one side pays a fixed rate, the other pays a floating rate, on the same notional. Now you have the tools to *price* one. Swaps are the largest derivatives market in the world by notional, with hundreds of trillions outstanding. A swap desk's core job comes down to one number, the **par swap rate**, and one risk measure, the swap's DV01. Both come straight from the discount factors you built in Lessons 2 and 5.

### Step 1: The contract, with concrete numbers

A 5-year swap on a notional of 10 million, with annual payments, works like this:

- The **fixed leg** pays a rate $K$ on 10 million every year: $10{,}000{,}000 \times K$ per year for 5 years.
- The **floating leg** pays each year's floating rate (set at the start of the year, paid at the end) on the same 10 million.

The notional is never exchanged. It's only used to size the payments. The side paying fixed is the **payer** (they gain if rates rise, because they locked in a low fixed rate while receiving a rising floating one). The side receiving fixed is the **receiver**. Floating rates today are overnight benchmarks such as SOFR (USD) or €STR (EUR), which replaced LIBOR. The pricing logic below doesn't depend on which index is used.

We'll use this annual-compounding curve throughout:

| $t$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Zero rate | 3.00% | 3.50% | 4.00% | 4.25% | 4.50% |
| $DF_t$ | 0.970874 | 0.933511 | 0.888996 | 0.846634 | 0.802451 |

### Step 2: Value the fixed leg, which is just an annuity

The fixed leg is a known stream of equal payments, so its value is the Stage 2 annuity idea with a different discount factor for each date:

$$
PV_{\text{fixed}} = N \cdot K \cdot \sum_{t=1}^{n} DF_t = N \cdot K \cdot A_n
$$

The sum $A_n = \sum_{t=1}^n DF_t$ is called the **annuity factor** (also the PV01 or "level", because it's the value of receiving 1 per year). For 5 years: $A_5 = 4.442466$.

### Step 3: Value the floating leg with a replication trick

The floating payments aren't known today, which looks like a problem. It isn't, thanks to a neat no-arbitrage argument. Imagine you **deposit** $N$ today at the floating rate and roll it over each year. Each year you collect the floating interest, and at the end you get back $N$. So:

$$
N \text{ today} = \text{(all the floating interest payments)} + N \text{ at time } n
$$

Rearranging, the value today of just the floating interest payments is:

$$
PV_{\text{float}} = N - N \cdot DF_n = N\,(1 - DF_n)
$$

For our 5-year swap: $10{,}000{,}000 \times (1 - 0.802451) = 1{,}975{,}490$ (rounded). You never had to forecast a single floating rate. That's the power of replication.

An equivalent way to see it: each floating payment has the value of the *forward rate* for its period (Lesson 2), paid at the period's end. So $PV_{\text{float}} = N\sum_t f_{t-1,t}\,DF_t$. The sum telescopes to $N(1-DF_n)$, because $f_{t-1,t}\,DF_t = DF_{t-1} - DF_t$.

### Step 4: The par swap rate sets the two legs equal

A newly traded swap is set up so that neither side pays anything upfront. Its value is zero. The fixed rate that makes that true is the **par swap rate** $S_n$:

$$
N \cdot S_n \cdot A_n = N(1 - DF_n) \quad\Rightarrow\quad S_n = \frac{1 - DF_n}{\sum_{t=1}^{n} DF_t}
$$

For 5 years: $S_5 = (1 - 0.802451)/4.442466 = 4.4468\%$. Check the legs: $10{,}000{,}000 \times 0.044468 \times 4.442466 \approx 1{,}975{,}490$, which matches the floating leg.

This is the **same formula as the par yield** in Lesson 5, Step 8. A par swap rate is the coupon of a par bond priced off the swap curve. That's why swap curves and bond curves can be bootstrapped from each other.

### Step 5: The swap rate is an average of forwards

Use the forward form of the floating leg from Step 3:

$$
S_n = \frac{\sum_t f_{t-1,t}\,DF_t}{\sum_t DF_t}
$$

The swap rate is a **discount-factor-weighted average of the forward rates** over its life. Our one-year forwards are 3.00%, 4.00%, 5.01%, 5.00% and 5.51%, and their weighted average is exactly the 4.4468% swap rate.

![A bar chart of the five one-year forward rates spanning the swap's life, with a dashed horizontal line at the 4.4468% par swap rate sitting roughly through their middle](/diagrams/stage-3/rates-credit-and-fixed-income/06-swap-rate-as-forward-average.svg)

This gives the intuition for what a swap does: paying fixed swaps an uncertain path of future floating rates for their average as priced today.

### Step 6: Valuing a swap after rates move

Once a swap is traded its fixed rate $K$ is locked, but the market par rate changes every day. Seen from the receiver's side (receive fixed, pay floating):

$$
V_{\text{receiver}} = N(K - S_n)\,A_n, \qquad V_{\text{payer}} = N(S_n - K)\,A_n
$$

The intuition: you hold a fixed rate $K$, while a fresh swap today would pay $S_n$. The difference, earned on the notional every year, is worth $(K - S_n)$ times the annuity. If you receive 4.20% and the market is now 3.97%, you're collecting 23 bp a year more than a new swap would give you, and that's worth something.

### Step 7: Swap DV01

From Step 6, a 1 bp change in the par rate changes the swap's value by about:

$$
\text{DV01}_{\text{swap}} \approx N \cdot A_n \cdot 0.0001
$$

For our 5-year swap on 10 million: $10{,}000{,}000 \times 4.442466 \times 0.0001 = 4{,}442$ per basis point. The receiver gains when rates fall, like a bondholder. **Receiving fixed on a swap is economically close to owning a bond funded at the floating rate.** That's why bond portfolio managers use swaps to add or remove duration without buying or selling bonds, and why a bond desk might hedge a new corporate bond by paying fixed on a swap.

### Step 8: How swaps are used

- **Corporates** with floating-rate bank loans pay fixed on a swap to lock in their borrowing cost.
- **Pension funds and insurers** with long liabilities receive fixed on 30-year swaps to add duration.
- **Banks** hedge the gap between fixed-rate mortgages and floating-rate deposits.
- **Macro traders** express views ("the market is underpricing cuts") by receiving or paying swaps at specific maturities.

A detail you'll meet later: since 2008, desks discount with an OIS (overnight) curve and project floating rates with a separate curve when the two differ. The one-curve framework here is the right foundation, and the multi-curve version keeps the same structure.

## Examples

**Example 1: The full par swap curve in Python.**

```python
import numpy as np

zeros = np.array([0.030, 0.035, 0.040, 0.0425, 0.045])   # annual compounding
t = np.arange(1, 6)
df = (1 + zeros) ** (-t)
fwd = np.concatenate(([1.0], df[:-1])) / df - 1          # 1y forwards f(t-1,t)

for n in range(1, 6):
    annuity = df[:n].sum()
    par = (1 - df[n - 1]) / annuity
    print(f"{n}y  DF={df[n-1]:.6f}  fwd={fwd[n-1]:.4%}  annuity={annuity:.6f}  par swap={par:.4%}")
```

```
1y  DF=0.970874  fwd=3.0000%  annuity=0.970874  par swap=3.0000%
2y  DF=0.933511  fwd=4.0024%  annuity=1.904384  par swap=3.4914%
3y  DF=0.888996  fwd=5.0073%  annuity=2.793381  par swap=3.9738%
4y  DF=0.846634  fwd=5.0036%  annuity=3.640015  par swap=4.2133%
5y  DF=0.802451  fwd=5.5060%  annuity=4.442466  par swap=4.4468%
```

Each par swap rate sits slightly below the zero rate of the same maturity: the swap pays throughout its life, so the lower short rates pull its average down. *Why this matters on a desk:* this table, updated in real time, is the swap desk's price screen.

**Example 2: Marking an existing swap to market.**
A year ago you entered a swap to receive 4.20% fixed on 10 million. It now has 3 years left, and today's 3-year par rate is 3.9738% with $A_3 = 2.793381$. Value $= 10{,}000{,}000 \times (0.042 - 0.039738) \times 2.793381 \approx 63{,}186$. The swap is worth about 63,186 to you. *Why this matters on a desk:* every swap on the book is marked like this every day, and the change in these values is the desk's P&L.

**Example 3: Sizing a swap hedge.**
A portfolio manager has a bond portfolio with DV01 of 22,000 and wants to cut it to about 0. She pays fixed on a 5-year swap (paying fixed has negative DV01, the opposite of holding bonds). Required notional $\approx 22{,}000/(4.442466 \times 0.0001) \approx 49.5$ million. *Why this matters on a desk:* this is the standard way to shed interest-rate risk fast while keeping the bonds (and their credit exposure) in place.

## Problems

**Problem 1.** Discount factors (annual) are $DF_1 = 0.970$, $DF_2 = 0.935$, $DF_3 = 0.895$ and $DF_4 = 0.852$. Compute the 1-, 2-, 3- and 4-year par swap rates.

**Problem 2.** Using Problem 1's curve, a client pays fixed at 3.50% on a 4-year swap with notional 50 million, entered today. What is the swap worth to the client, and what is its DV01?

**Problem 3.** Explain in your own words why the value of the floating leg is $N(1-DF_n)$ even though nobody knows future floating rates.

**Problem 4.** In year 1 of the swap in Problem 2, the floating rate for the first period is the 1-year rate implied by $DF_1$. Compute the fixed payment, the floating payment and the net cash flow to the client at the end of year 1.

**Problem 5.** A pension fund must pay out fixed pensions for 30 years. Should it pay fixed or receive fixed on a 30-year swap to hedge? Explain in terms of what happens to the value of its liabilities when rates fall.

## Solutions

**Solution 1.** The annuities are 0.970, 1.905, 2.800 and 3.652. $S_1 = (1 - 0.970)/0.970 = 3.0928\%$. $S_2 = (1 - 0.935)/1.905 = 3.4121\%$. $S_3 = (1 - 0.895)/2.800 = 3.7500\%$. $S_4 = (1 - 0.852)/3.652 = 4.0526\%$.

**Solution 2.** The client pays 3.50% while the market par rate is 4.0526%, so they've locked in a below-market fixed rate, which is valuable to a payer. $V_{\text{payer}} = 50{,}000{,}000 \times (0.040526 - 0.035) \times 3.652$. Exactly: $50{,}000{,}000 \times [(1 - 0.852) - 0.035 \times 3.652] = 50{,}000{,}000 \times 0.02018 = 1{,}009{,}000$. DV01 $\approx 50{,}000{,}000 \times 3.652 \times 0.0001 = 18{,}260$ per bp. (An off-market swap like this would normally involve an upfront payment from the client to the dealer of about 1,009,000.)

**Solution 3.** Depositing $N$ today and rolling it at the floating rate each period produces exactly the floating interest payments plus the return of $N$ at maturity. That strategy costs $N$ today. So "floating payments + $N$ at maturity" is worth $N$, and the floating payments alone are worth $N$ minus the PV of $N$ at maturity, $N - N\,DF_n$. The rates are uncertain, but the *strategy* that generates them has a known cost, and no-arbitrage says equal cash flows must have equal prices.

**Solution 4.** The 1-year rate is $1/0.970 - 1 = 3.0928\%$. Fixed paid by the client: $50{,}000{,}000 \times 0.035 = 1{,}750{,}000$. Floating received: $50{,}000{,}000 \times 0.030928 \approx 1{,}546{,}392$. Net: the client pays about 203,608 in year 1. That's negative carry at first, and the client expects to make it back in later years when the forwards exceed 3.5%. Only the *net* amount changes hands. The notional never does.

**Solution 5.** The pension fund's liabilities are like a short position in a long bond: when rates fall, the present value of its promised payments rises, hurting it. It needs an asset that also gains when rates fall, so it should **receive fixed**. A receiver swap gains value when rates drop (Step 7), which offsets the rise in liabilities. This "liability-driven investing" is one of the biggest sources of demand for long-dated receiver swaps, and it's why 30-year swap rates sometimes trade unusually low.
