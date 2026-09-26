---
title: "Credit Default Swaps"
order: 9
est_minutes: 32
---

## Theory

Lesson 8 showed how to get a default probability out of a bond's spread. But a bond mixes two risks: interest-rate risk *and* credit risk. What if you want to trade only the credit risk, bet on a company's default without buying its bonds, or insure bonds you already own? The instrument built for that is the **credit default swap (CDS)**. It's the purest credit product there is, and pricing it is a direct application of the hazard-rate model you already know.

Rates and hazard rates in this lesson are **continuously compounded**, as in Lesson 8.

### Step 1: A CDS is insurance on a company's debt

Two parties agree on a **reference entity** (say, a company called Northwind Corp), a **notional** (say 10 million) and a maturity (typically 5 years).

- The **protection buyer** pays a regular fee, the **CDS spread** or premium, quoted in basis points per year on the notional. At 120 bp on 10 million, that's 120,000 a year, usually paid quarterly (30,000 each quarter).
- The **protection seller** promises that if Northwind defaults before maturity, she pays the buyer the loss: $(1 - R) \times$ notional, where $R$ is the recovery rate set by an industry auction after the default. If $R = 0.35$, the seller pays 6.5 million.

If no default happens, the buyer paid premiums and got nothing back, just like home insurance in a year your house didn't burn down. If default happens, premiums stop and the seller pays up.

![A concept diagram of a CDS: the protection buyer sends small quarterly premium arrows to the protection seller, until a default event marked on the timeline triggers one large protection payment arrow flowing back from seller to buyer](/diagrams/stage-3/rates-credit-and-fixed-income/09-cds-structure.svg)

One important difference from home insurance: you **don't need to own the bonds** to buy protection. So a CDS can be used for hedging *or* as a pure bet that a company's credit will get worse.

### Step 2: Two legs, like a swap

As with the interest rate swap in Lesson 6, a CDS is priced by valuing each leg and setting them equal.

- **Premium leg** (paid by the buyer): spread $s$ times notional, paid while the company survives.
- **Protection leg** (paid by the seller): $(1 - R)$ times notional, paid once, at default, if default happens before $T$.

Each leg's value is a sum of payments weighted by *two* factors: the discount factor, and the probability that the payment actually happens (survival for premiums, default for protection).

### Step 3: Value the premium leg with a risky annuity

Take a simple version first: the premium is paid continuously, the risk-free rate is $r$ and the hazard rate is $\lambda$. A payment rate of $s$ at time $t$ is only made if the company has survived ($e^{-\lambda t}$), and it's discounted by $e^{-rt}$. Adding up (integrating) over the life of the contract:

$$
PV_{\text{premium}} = s \int_0^T e^{-rt}e^{-\lambda t}\,dt = s \cdot \frac{1 - e^{-(r+\lambda)T}}{r + \lambda} = s \cdot \text{RPV01}
$$

The quantity $\text{RPV01}$ is the **risky annuity**: the value of receiving 1 per year for as long as the company survives. It's the credit version of the swap annuity factor $A_n$ from Lesson 6. With $r = 0.03$, $\lambda = 0.02$ and $T = 5$:

$$
\text{RPV01} = \frac{1 - e^{-0.25}}{0.05} = 4.4240
$$

### Step 4: Value the protection leg

In each small interval $dt$, default happens with probability $\lambda e^{-\lambda t}\,dt$ (survive to $t$, then default in the next instant). The payout is $1 - R$, discounted to today:

$$
PV_{\text{protection}} = (1 - R)\int_0^T \lambda e^{-\lambda t} e^{-rt}\,dt = (1 - R)\,\lambda \cdot \text{RPV01}
$$

The same integral appears again, multiplied by $\lambda$. With $R = 0.4$: $PV_{\text{protection}} = 0.6 \times 0.02 \times 4.4240 = 0.053088$ per unit of notional.

### Step 5: The fair spread is exactly the credit triangle

At inception the spread is set so the two legs are equal:

$$
s \cdot \text{RPV01} = (1 - R)\,\lambda \cdot \text{RPV01} \quad\Rightarrow\quad s = \lambda\,(1 - R)
$$

The RPV01 cancels, and the credit triangle from Lesson 8 becomes **exact** in this set-up. For our numbers, $s = 0.02 \times 0.6 = 0.012$, or 120 bp. The interest rate $r$ drops out completely: CDS spreads are almost pure credit.

Real contracts pay quarterly, with **accrued premium** owed up to the default date. That's close to continuous but not identical. Check numerically:

```python
import numpy as np

r, lam, R, T = 0.03, 0.02, 0.40, 5.0     # continuous rates, constant hazard

# Premium leg: 0.25 paid quarterly while the name survives,
# plus accrued premium on default (half a period on average)
pay = np.arange(0.25, T + 1e-9, 0.25)
surv = np.exp(-lam * pay)
disc = np.exp(-r * pay)
surv_prev = np.exp(-lam * (pay - 0.25))
rpv01 = np.sum(0.25 * disc * surv) + np.sum(0.125 * disc * (surv_prev - surv))

# Protection leg: (1 - R) paid at default, integrated on a fine grid
dt = 1 / 365
t = np.arange(dt, T + 1e-9, dt)
default_prob = np.exp(-lam * (t - dt)) - np.exp(-lam * t)
protection = (1 - R) * np.sum(np.exp(-r * t) * default_prob)

print(f"RPV01 (quarterly) = {rpv01:.6f}")
print(f"protection leg    = {protection:.6f}")
print(f"fair spread       = {protection / rpv01 * 1e4:.2f} bp")
print(f"credit triangle   = {lam * (1 - R) * 1e4:.2f} bp")
```

```
RPV01 (quarterly) = 4.407411
protection leg    = 0.053086
fair spread       = 120.45 bp
credit triangle   = 120.00 bp
```

The realistic payment schedule moves the fair spread by less than half a basis point. The triangle is an excellent working approximation.

### Step 6: Marking a CDS to market

Once traded, the contract spread $s_0$ is fixed, but the market spread $s$ moves every day. Seen from the protection buyer's side:

$$
V_{\text{buyer}} \approx (s - s_0) \times \text{RPV01}(s) \times N
$$

Here $\text{RPV01}(s)$ is computed from the *current* hazard rate $\lambda = s/(1-R)$. The logic is the same as Lesson 6's swap: you pay $s_0$ for protection that now costs $s$, and that saving, earned for as long as the company survives, is your value. If spreads widen, protection buyers make money *before any default happens*. Most CDS P&L comes from spread moves, not from defaults.

The sensitivity to a 1 bp spread change is **CS01** $\approx \text{RPV01} \times N \times 0.0001$. For 10 million at RPV01 4.4240 it's about 4,424 per bp. That's close to the swap DV01 of Lesson 6, because both are "notional × annuity."

### Step 7: Standard coupons and upfront payments

Since 2009, CDS contracts trade with **fixed standard coupons**: in practice 100 bp for investment-grade names and 500 bp for high-yield (European contracts also use 25 bp and 1,000 bp for the tightest and most distressed names). The market quote is still a spread, but it gets converted into an **upfront payment** that makes up the difference:

$$
\text{Upfront (paid by buyer)} \approx (s - c) \times \text{RPV01} \times N
$$

If Northwind's fair spread is 120 bp and the coupon is 100 bp, the buyer pays only 100 bp running. They must also pay $(0.012 - 0.01) \times 4.4240 \times 10{,}000{,}000 \approx 88{,}480$ upfront. If $s < c$, the upfront is negative, and the *seller* pays the buyer. Standard coupons make contracts identical and interchangeable. That's what allows central clearing and offsetting trades.

### Step 8: How CDS are used, and why they're controversial

- **Hedging:** a bank with a big loan to Northwind buys protection, reducing its exposure without selling the loan and damaging the client relationship.
- **Directional credit views:** a hedge fund that thinks Northwind is in trouble buys protection. It profits if the spread widens, and more if Northwind defaults. Selling protection is a way to be "long credit" without funding a bond purchase.
- **Index trading:** CDX (North America) and iTraxx (Europe) indices bundle 100+ names. They're the most liquid credit instruments in the world and a standard macro hedge.
- **Basis trades:** the **CDS–bond basis** is the CDS spread minus the bond's spread over the swap curve. In theory it's near zero: a bond plus protection should earn about the risk-free rate. A negative basis means buying the bond and buying protection locks in extra spread. It's a popular trade, but it can blow up when funding dries up, as it did in 2008.

CDS became infamous in 2008. AIG had sold enormous amounts of protection on mortgage securities without holding capital against it, and when spreads blew out, the mark-to-market and collateral calls (Step 6) sank it *before* most of the underlying defaults happened. That's a direct lesson in why CS01 and collateral matter as much as default probability.

## Examples

**Example 1: Implied default risk from a CDS quote.**
Northwind's 5-year CDS trades at 120 bp, with $R = 0.4$. The implied hazard is $\lambda = 0.012/0.6 = 0.02$, so the 5-year implied default probability is $1 - e^{-0.1} = 9.52\%$. *Why this matters on a desk:* CDS quotes are the market's cleanest real-time read of default risk. Risk managers watch them for counterparties just as closely as for investments.

**Example 2: Profit from spread widening, before any default.**
A hedge fund buys 10 million of 5-year protection on Northwind at 120 bp. Bad earnings push the spread to 250 bp. The new hazard is $\lambda = 0.025/0.6 = 0.041667$, and with $r = 0.03$ the new RPV01 is $(1 - e^{-(0.071667)(5)})/0.071667 = 4.2022$. Mark-to-market $\approx (0.025 - 0.012) \times 4.2022 \times 10{,}000{,}000 \approx 546{,}290$. (For simplicity this treats the contract as still having exactly 5 years left.) *Why this matters on a desk:* the fund can take this profit by unwinding the trade today. Northwind never needs to default.

**Example 3: Settlement on default.**
Northwind defaults. The recovery auction sets the final price of its bonds at 35 (per 100). The protection seller pays $(1 - 0.35) \times 10{,}000{,}000 = 6{,}500{,}000$ to the buyer, and the buyer pays any premium accrued since the last quarterly date. If the buyer also held 10 million of Northwind bonds, now worth 3.5 million, the CDS payment exactly restores them to 10 million. *Why this matters on a desk:* the auction mechanism is what makes CDS settlement clean. Everyone uses the same recovery number rather than arguing over bond prices.

## Problems

**Problem 1.** A 5-year CDS trades at 300 bp with an assumed recovery of 40%. Find the implied hazard rate and the implied probability of default within one year.

**Problem 2.** For the name in Problem 1, the CDS has a standard coupon of 500 bp, the risk-free rate is 4% (continuous) and the notional is 10 million. Using the continuous RPV01 formula, compute the RPV01 and the upfront payment. Who pays whom?

**Problem 3.** A dealer sold 20 million of 5-year protection at 300 bp. The spread tightens to 200 bp ($R = 0.4$, $r = 0.04$). Estimate the dealer's mark-to-market gain or loss, treating the contract as having exactly 5 years left.

**Problem 4.** An investor holds 5 million of a company's bonds and 5 million of CDS protection on the same company. The company defaults, and the auction recovery is 25. What does the investor's position look like after settlement? What risk remained in the position *before* default?

**Problem 5.** A company's 5-year bond trades at a spread of 150 bp over the swap curve, while its 5-year CDS trades at 110 bp. Compute the basis, describe the trade that tries to profit from it, and name two risks of that trade.

## Solutions

**Solution 1.** $\lambda = 0.03/0.6 = 0.05$ (5% per year). One-year default probability $= 1 - e^{-0.05} = 0.048771$, about 4.88%.

**Solution 2.** $\text{RPV01} = (1 - e^{-(0.04 + 0.05)(5)})/(0.09) = (1 - e^{-0.45})/0.09 = 4.0264$. Upfront $= (0.03 - 0.05) \times 4.0264 \times 10{,}000{,}000 \approx -805{,}271$. The value is negative, so the **seller pays the buyer** about 805,271 upfront. The buyer will pay a 500 bp running coupon, which is above the fair 300 bp, and the upfront compensates them for overpaying.

**Solution 3.** The new hazard is $\lambda = 0.02/0.6 = 0.033333$, and $\text{RPV01} = (1 - e^{-(0.073333)(5)})/0.073333 = 4.1858$. The protection *seller* receives 300 bp on a contract that would now only pay 200 bp, so they gain. MTM $\approx (0.03 - 0.02) \times 4.1858 \times 20{,}000{,}000 \approx 837{,}162$ in the dealer's favour.

**Solution 4.** The bonds are now worth $0.25 \times 5{,}000{,}000 = 1{,}250{,}000$. The CDS pays $(1 - 0.25) \times 5{,}000{,}000 = 3{,}750{,}000$. The total is 5,000,000, so the investor is made whole on the principal, minus any premium paid over the life and any accrued premium at settlement. Before default, the position was hedged against *default*, but not perfectly against **spread moves** (bond spreads and CDS spreads don't always move one-for-one, which is basis risk). It also still carried **interest-rate risk** from the bond's fixed coupons, and **counterparty risk** (the protection seller might not pay).

**Solution 5.** Basis $= 110 - 150 = -40$ bp (a negative basis). The trade: buy the bond (earning 150 bp over swaps, usually with an asset swap to remove rate risk) and buy CDS protection (paying 110 bp). Default risk is roughly hedged, and the trade earns about 40 bp a year. Risks: (1) **funding risk:** the bond is usually bought with borrowed money, and if funding costs rise or lenders pull back (as in 2008) the carry disappears and the basis can get *more* negative, forcing painful mark-to-market losses. (2) **Mismatch at default:** the recovery and payout of the bond vs the CDS may not line up exactly, for example if the bond was bought above par or the CDS doesn't cover that specific bond. Counterparty risk on the CDS is a third.
