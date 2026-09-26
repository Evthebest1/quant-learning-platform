---
title: "Duration: A Bond's Rate Sensitivity"
order: 3
est_minutes: 32
---

## Theory

In the options module, delta answered the desk's most common question: "if the stock moves by 1, how much does my position move?" Fixed income has the same question with a different input: "if yields move by one basis point, how much does my bond move?" The answer is **duration**, the single most-used risk number in rates. This lesson builds it in three layers: Macaulay duration (a time), modified duration (a percentage sensitivity) and DV01 (a currency amount).

### Step 1: The question, with numbers

Take the 3-year, 5% annual-coupon bond from Lesson 1, priced at a 6% annual yield: $P = 97.3270$. Push the yield up 10 bp to 6.1% and reprice. The new price is 97.0651, a fall of 0.2619. We'd like a number that predicts this without repricing: a *slope* of price with respect to yield. In calculus terms that's $dP/dy$, and duration is a scaled version of it.

### Step 2: Macaulay duration is the average time you wait for your money

Start with intuition rather than derivatives. The bond pays 5, 5 and 105. In present-value terms those are worth 4.7170, 4.4500 and 88.1600, which is 4.85%, 4.57% and 90.58% of the price. Now ask: *on average, when do I get my money back, weighting each date by how much value arrives then?*

$$
D_{\text{mac}} = \sum_{t} t \cdot \frac{PV(CF_t)}{P} = 1(0.0485) + 2(0.0457) + 3(0.9058) = 2.8573 \text{ years}
$$

That's **Macaulay duration**: a PV-weighted average time to the cash flows. Three things follow straight away:

- A **zero-coupon bond** has all its value at maturity, so its Macaulay duration *equals its maturity*.
- A coupon bond gets some value back early, so its duration is *less than* its maturity.
- Higher coupons pull value earlier, which means lower duration. Longer maturities push value later, which means higher duration.

### Step 3: Why "average waiting time" measures rate sensitivity

A cash flow at time $t$ is discounted by $(1+y)^{-t}$. The further away it is, the more a change in $y$ compounds against it: a 1 bp rise barely touches a payment due next month but noticeably cuts one due in 20 years. A bond's overall sensitivity is therefore the value-weighted average of how far away its cash flows are, and that's exactly Macaulay duration. Differentiate the price formula (annual compounding) to confirm it:

$$
\frac{dP}{dy} = \sum_t \frac{-t \cdot CF_t}{(1+y)^{t+1}} = -\frac{1}{1+y} \sum_t t \cdot PV(CF_t) = -\frac{D_{\text{mac}} \cdot P}{1+y}
$$

### Step 4: Modified duration is the percentage price change per unit of yield

Divide both sides by $P$ and name the result. **Modified duration** is:

$$
D_{\text{mod}} = -\frac{1}{P}\frac{dP}{dy} = \frac{D_{\text{mac}}}{1+y/k}
$$

Here $k$ is the number of compounding periods per year (1 for annual, 2 for semi-annual). For our bond: $D_{\text{mod}} = 2.8573/1.06 = 2.6956$.

It gives the key approximation:

$$
\frac{\Delta P}{P} \approx -D_{\text{mod}} \, \Delta y
$$

In words: *a bond with modified duration 2.70 loses about 2.70% of its value for every 1 percentage-point (100 bp) rise in yields.* Check it on our 10 bp move: $-2.6956 \times 97.3270 \times 0.001 = -0.2624$, against the true change of $-0.2619$. It's very close, and the small gap is curvature, which is the next lesson.

![The true price-vs-yield curve for the 3-year 5% bond next to duration's straight-line guess, touching at 6% and hugging the curve closely nearby but drifting away toward the edges of the chart](/diagrams/stage-3/rates-credit-and-fixed-income/03-duration-tangent-line.svg)

That drift at the edges is exactly the gap Lesson 4 puts a number on.

Watch the compounding: with semi-annual yields you divide by $1 + y/2$, not $1+y$. Using the wrong $k$ gives a subtly wrong hedge.

### Step 5: DV01 is duration in money

Traders rarely think in "percent per 100 bp." They think in money per basis point. **DV01** (dollar value of an 01, also called PV01 or BPV) is the price change for a 1 bp move in yield:

$$
\text{DV01} = D_{\text{mod}} \times P \times 0.0001
$$

For our bond, per 100 of face: $2.6956 \times 97.3270 \times 0.0001 = 0.026236$. On 50 million of face that's $0.026236/100 \times 50{,}000{,}000 \approx 13{,}118$ per basis point. By convention DV01 is quoted as a positive number, and a long bond position loses DV01 when yields rise.

DV01 adds up across positions (it's a currency amount), which makes it the natural unit for risk limits: "your book may carry at most 250,000 of DV01."

### Step 6: Some typical sizes

At a 4% annual yield:

- a 5-year zero has $D_{\text{mac}} = 5$ and $D_{\text{mod}} = 5/1.04 = 4.81$
- a 10-year zero has $D_{\text{mod}} = 9.62$
- a 30-year 4% par bond has $D_{\text{mac}} = 17.98$ and $D_{\text{mod}} = 17.29$

That last one loses roughly 17% of its value if yields rise 1 percentage point. Long bonds aren't "safe" in price terms, even when the issuer is.

### Step 7: Hedging with duration

Here's the desk application. Say you're long a bond with DV01 $A$ per 100 face, and you want to neutralise small parallel yield moves using a second bond with DV01 $B$. Sell enough of the hedge bond that the DV01s cancel:

$$
\text{Hedge face} = \text{Position face} \times \frac{A}{B}
$$

This is the rates version of a delta hedge. Its limitations are also like delta's. It only works for *small* moves (because of convexity), and it assumes both yields move by the same amount (a **parallel shift**). If the curve steepens, a 10-year hedged with a 5-year can still lose money. Desks handle that with **key-rate DV01s**: separate sensitivities to each point of the curve.

### Step 8: What goes wrong if you ignore duration

A portfolio manager who thinks "government bonds are safe" and loads up on 30-year zeros (duration about 30) has a position that loses roughly 30% of its value if long yields rise 1 percentage point. That's roughly what happened to holders of long bonds in 2022, and it was the mechanism behind several bank failures in 2023: banks held long-duration bonds funded with short-term deposits. Credit risk was zero. Duration risk was enormous.

## Examples

**Example 1: Duration of a semi-annual bond in Python.**
A 10-year, 4% semi-annual bond yields 5% (semi-annual compounding).

```python
import numpy as np

def duration_stats(face, coupon_rate, y, years, freq=1):
    n = years * freq
    j = np.arange(1, n + 1)
    cf = np.full(n, face * coupon_rate / freq)
    cf[-1] += face
    pv = cf / (1 + y / freq) ** j
    price = pv.sum()
    t = j / freq                                  # times in years
    d_mac = np.sum(t * pv) / price
    d_mod = d_mac / (1 + y / freq)
    dv01 = d_mod * price * 0.0001
    return price, d_mac, d_mod, dv01

# 10-year, 4% semi-annual coupon, 5% semi-annual yield
p, dmac, dmod, dv01 = duration_stats(100, 0.04, 0.05, 10, freq=2)
print(f"price={p:.4f}  D_mac={dmac:.4f}  D_mod={dmod:.4f}  DV01={dv01:.6f}")
```

```
price=92.2054  D_mac=8.2556  D_mod=8.0542  DV01=0.074264
```

Note that $D_{\text{mod}} = 8.2556/1.025$, which divides by $1 + y/2$. *Why this matters on a desk:* every risk system does this calculation for every bond, every night. Knowing what's inside lets you spot when the system is using the wrong convention.

**Example 2: Estimating a P&L move.**
You hold 20 million face of the bond from Example 1. Yields jump 15 bp after a strong jobs report. The DV01 per 100 face is 0.074264, so the position DV01 is $0.074264/100 \times 20{,}000{,}000 = 14{,}853$. Estimated loss $\approx 15 \times 14{,}853 = 222{,}795$. *Why this matters on a desk:* this "DV01 times the move" arithmetic is how traders explain their daily P&L in seconds, before the official risk report arrives.

**Example 3: A DV01-neutral hedge.**
You're long 10 million face of the 10-year bond above (DV01 0.074264 per 100). You hedge with a 5-year, 3% semi-annual bond yielding 4%, which has price 95.5087, $D_{\text{mod}} = 4.5795$ and DV01 0.043738 per 100. Hedge face $= 10{,}000{,}000 \times 0.074264/0.043738 \approx 16{,}979{,}286$. You sell about 17 million face of the 5-year: more face than the bond you hold, because each unit of it carries less rate risk. *Why this matters on a desk:* this is exactly how a market maker who just bought a 10-year from a client hedges it before finding a buyer. They sell a more liquid bond in a DV01-matched amount.

## Problems

**Problem 1.** A 2-year, 8% annual-coupon bond yields 6% (annual compounding). Compute its price, Macaulay duration, modified duration and DV01 per 100 face.

**Problem 2.** A 5-year, 6% semi-annual bond trades at par (yield 6%, semi-annual). Its Macaulay duration is 4.3931 years. Compute its modified duration and its DV01 per 100 face.

**Problem 3.** Without calculating, rank these by modified duration from lowest to highest, and explain: (a) a 10-year zero, (b) a 10-year 8% coupon bond, (c) a 10-year 2% coupon bond. All yield 4%.

**Problem 4.** A bond portfolio has market value 104 (per 100 face) and modified duration 7.2. Estimate the price change per 100 face if yields rise by 50 bp.

**Problem 5.** A trader is long 25 million face of a bond with DV01 0.0850 per 100 face. The hedge instrument has DV01 0.0425 per 100 face. How much face of the hedge should she sell? Name one risk the hedge does *not* remove.

## Solutions

**Solution 1.** Cash flows 8 and 108. PVs: $8/1.06 = 7.5472$ and $108/1.06^2 = 96.1196$, so $P = 103.6668$. $D_{\text{mac}} = (1 \times 7.5472 + 2 \times 96.1196)/103.6668 = 1.9272$ years. $D_{\text{mod}} = 1.9272/1.06 = 1.8181$. DV01 $= 1.8181 \times 103.6668 \times 0.0001 = 0.018848$ per 100 face.

**Solution 2.** Semi-annual, so divide by $1 + 0.06/2 = 1.03$: $D_{\text{mod}} = 4.3931/1.03 = 4.2651$. Price is 100, so DV01 $= 4.2651 \times 100 \times 0.0001 = 0.042651$ per 100 face.

**Solution 3.** Lowest to highest: (b) 8% coupon, then (c) 2% coupon, then (a) the zero. All three mature at 10 years. The zero has all its value at year 10 ($D_{\text{mac}} = 10$, $D_{\text{mod}} = 10/1.04 = 9.62$). A coupon bond receives value earlier, which lowers the average waiting time. The bigger the coupon, the more value arrives early, so the 8% bond has the lowest duration.

**Solution 4.** $\Delta P \approx -D_{\text{mod}} \times P \times \Delta y = -7.2 \times 104 \times 0.005 = -3.744$. So the price falls about 3.74 per 100 face, to roughly 100.26. (Convexity would make the true loss slightly smaller.)

**Solution 5.** Hedge face $= 25{,}000{,}000 \times 0.0850/0.0425 = 50{,}000{,}000$. Sell 50 million face. The hedge removes exposure to a *parallel* shift of yields but not **curve risk**: if the two yields move by different amounts (a steepening or flattening), the DV01s no longer offset. It also doesn't hedge convexity for large moves, or any spread risk between the two issuers.
