---
title: "Bond Pricing and Yield to Maturity"
order: 1
est_minutes: 30
---

## Theory

In Stage 2 you priced a bond by discounting each coupon and the final face value at one market rate and adding them up. This module turns that one calculation into the working toolkit of a rates desk. We start by running the calculation *backwards*: given the price a bond trades at, what single rate is the market implying? That rate is the **yield to maturity**, and it's the number every bond trader quotes, compares and argues about.

### Step 1: Prices are quoted per 100 of face value

Bonds come in many sizes (1,000, 100,000, 1 million of face value), so desks quote prices as a percentage of face value. A price of "97.25" means you pay 97.25 for every 100 of face value. A bond with 5 million of face value at 97.25 costs $0.9725 \times 5{,}000{,}000 = 4{,}862{,}500$.

From here on, assume face value is 100 unless stated otherwise. It makes every price read directly as a percentage.

### Step 2: Price from a yield, with a concrete bond

Take a 3-year bond that pays a 5% coupon once a year, so its cash flows are 5, 5 and 105 (the final coupon plus the face value). Suppose the market wants a 6% annual return on bonds like this. Discount each cash flow at 6%, compounded annually:

$$
P = \frac{5}{1.06} + \frac{5}{1.06^2} + \frac{105}{1.06^3} = 4.7170 + 4.4500 + 88.1600 = 97.3270
$$

The bond pays 5% but the market wants 6%, so buyers only pay about 97.33 per 100 and make up the missing return by receiving 100 back at maturity. This is the discount bond from Stage 2, seen again.

In general, for a bond with face value $F$, annual coupon $c F$, $n$ years to maturity and a yield $y$ compounded annually:

$$
P = \sum_{t=1}^{n} \frac{cF}{(1+y)^t} + \frac{F}{(1+y)^n}
$$

### Step 3: Compounding frequency matters

Most government and corporate bonds in the US and UK pay coupons **semi-annually**: a 5% bond pays 2.5 every six months. The matching yield convention is also semi-annual. A quoted yield of 6% means 3% per six-month period. With $k$ payments per year and $N = nk$ periods in total:

$$
P = \sum_{j=1}^{N} \frac{cF/k}{(1+y/k)^j} + \frac{F}{(1+y/k)^N}
$$

The same 3-year 5% bond, paying semi-annually and priced at a 6% semi-annual yield, comes out at 97.2914 rather than 97.3270. The two numbers differ because "6%" means slightly different things under the two conventions. **Always state the compounding convention next to a yield.** Two traders comparing an annual-compounding yield with a semi-annual one will disagree about the price even when they agree on the bond. (Euro government bonds typically pay annually and quote annual yields. US Treasuries use semi-annual.)

### Step 4: Yield to maturity is the single rate that reproduces the price

Now run Step 2 backwards. The market gives you the *price*, and you want the rate. The **yield to maturity (YTM)** is the one constant rate $y$ that makes the discounted cash flows equal the observed market price:

$$
P_{\text{market}} = \sum_{t=1}^{n} \frac{CF_t}{(1+y)^t}
$$

If you've met internal rate of return in corporate finance, YTM is exactly the bond's IRR. Its meaning: if you buy at this price, hold to maturity, receive every payment, *and* reinvest every coupon at the same rate $y$, your annualised return is $y$. That reinvestment assumption is important. In reality coupons get reinvested at whatever rates exist later, so YTM is a convenient summary of the price rather than a guaranteed return.

### Step 5: There's no formula for YTM, so solve numerically

For a zero-coupon bond (one payment only), you can invert directly: $P = F/(1+y)^n$ gives $y = (F/P)^{1/n} - 1$. Once there are several coupons, the equation is a polynomial in $1/(1+y)$ with no clean closed form. So we solve it numerically: guess $y$, compute the price, and adjust until the price matches.

That's easy to do reliably because price is a **strictly decreasing** function of yield (every term shrinks as $y$ rises). A root-finder like bisection or Brent's method can't miss. Here is the method on a 4-year, 3% annual-coupon bond trading at 95:

```python
import numpy as np
from scipy.optimize import brentq

def bond_price(face, coupon_rate, y, years, freq=1):
    """Price from a single yield y, compounded `freq` times per year."""
    n = years * freq
    t = np.arange(1, n + 1)                      # period numbers 1..n
    cf = np.full(n, face * coupon_rate / freq)   # coupons
    cf[-1] += face                               # face value at maturity
    return np.sum(cf / (1 + y / freq) ** t)

# 4-year, 3% annual-coupon bond trading at 95
ytm = brentq(lambda y: bond_price(100, 0.03, y, 4) - 95, -0.5, 1.0)
print(f"YTM = {ytm:.6f}")
print(f"check price = {bond_price(100, 0.03, ytm, 4):.6f}")
```

```
YTM = 0.043901
check price = 95.000000
```

The yield is about 4.39%, well above the 3% coupon, because the buyer also collects a 5-point gain as the price moves from 95 up to 100 at maturity.

### Step 6: Three rules you can check by eye

Try the 3-year 5% annual bond from Step 2 at different yields. It prices at 102.7751 when the yield is 4%, exactly 100 at 5%, and 97.3270 at 6%. This gives three rules:

- **Coupon = yield** → price = 100 (a **par bond**).
- **Coupon > yield** → price above 100 (a **premium bond**).
- **Coupon < yield** → price below 100 (a **discount bond**).

![A downward-sloping, gently curved price-vs-yield line for the 3-year 5% bond, with three marked points: 102.78 at 4% yield (premium), 100 at 5% (par), and 97.33 at 6% (discount), shaded above and below the par line](/diagrams/stage-3/rates-credit-and-fixed-income/01-price-vs-yield-curve.svg)

Also notice that the price is curved in the yield, not linear. The drop from 4% to 5% (2.78 points) is bigger than the drop from 5% to 6% (2.67 points). That curvature is called *convexity*, and it gets its own lesson.

### Step 7: Clean price, dirty price, and accrued interest

One practical detail trips up everyone in their first week. Bonds trade between coupon dates. Suppose you buy a bond halfway through a coupon period. At the next coupon date you receive the full coupon, even though the seller held the bond for the first half of the period. To be fair, you pay the seller **accrued interest**: the share of the next coupon that has built up so far.

$$
\text{AI} = \text{coupon per period} \times \frac{\text{days since last coupon}}{\text{days in the coupon period}}
$$

Screens quote the **clean price**, which excludes accrued interest. You actually pay the **dirty price** (also called the full or invoice price):

$$
\text{Dirty} = \text{Clean} + \text{AI}
$$

Desks quote clean prices because the dirty price jumps down by a full coupon every payment date, and that would make charts look like a saw blade even when nothing economic changed. The PV formula in Step 2 always gives the *dirty* price, because it counts the whole next coupon.

### Step 8: How a rates desk uses this

A trader seldom asks "what is this bond worth?" in isolation. Price and YTM are two ways of writing the same number, and yield is the one that allows comparisons. A 7-year bond at 96.10 and a 9-year bond at 103.40 can't be compared by price. Their yields (say 4.62% and 4.71%) can be compared immediately. Relative-value traders buy the bond whose yield looks too high compared with its neighbours and sell the one that looks too low. Because yields are the working unit, the next lessons measure everything in **basis points** (1 bp = 0.01% = 0.0001).

## Examples

**Example 1: Pricing a semi-annual bond.**
A 5-year bond pays a 4% coupon semi-annually (2 per period, 10 periods). The market yield is 5%, semi-annual compounding, so 2.5% per period.

$$
P = \sum_{j=1}^{10} \frac{2}{1.025^j} + \frac{100}{1.025^{10}} = 95.6240
$$

The coupon (4%) is below the yield (5%), so the bond trades at a discount, as rule two of Step 6 predicts. *Why this matters on a desk:* mixing up per-period and annual rates is the classic junior error. Discounting at $1.05^j$ over 10 half-years would treat 5% as a *six-month* rate and give a price far too low.

**Example 2: Solving for YTM and comparing with current yield.**
The 4-year 3% annual bond at 95 from Step 5 has YTM 4.3901%. Its current yield (from Stage 2) is $3/95 = 0.0316$, or 3.16%. The gap is the pull-to-par gain: 5 points spread over 4 years, roughly 1.25 points per year, or about 1.32% on a price of 95. The crude estimate 3.16% + 1.32% ≈ 4.48% lands close to the true 4.39%. (It overshoots a little because it ignores compounding and the timing of the gain.) *Why this matters on a desk:* for bonds far from par, current yield is badly misleading. Only YTM captures the full return from price convergence.

**Example 3: Clean vs dirty price.**
A 6% semi-annual bond (coupon of 3 per period) is quoted at a clean price of 98.50. The last coupon was 60 days ago and the coupon period is 182 days. Accrued interest $= 3 \times 60/182 = 0.9890$. Dirty price $= 98.50 + 0.9890 = 99.4890$. On 10 million of face value, the buyer wires $0.994890 \times 10{,}000{,}000 = 9{,}948{,}901$ (rounded to the unit). *Why this matters on a desk:* a settlement team that wires the clean amount leaves about 98,901 unpaid, which is a failed trade.

## Problems

**Problem 1.** A 2-year bond pays a 6% annual coupon. Price it at a yield of 4% with annual compounding. Is it a premium or a discount bond, and why?

**Problem 2.** A 10-year bond pays a 5% coupon semi-annually, and its yield is 5% with semi-annual compounding. Without doing a long calculation, what is its price? Justify your answer.

**Problem 3.** A 3-year, 4% annual-coupon bond trades at 102. Use a root-finder (or trial and error) to find its YTM with annual compounding, to 4 decimal places.

**Problem 4.** A 2-year, 6% semi-annual-coupon bond trades at 98. (a) Find its YTM quoted with semi-annual compounding. (b) Convert it to an effective annual rate, $(1+y/2)^2 - 1$.

**Problem 5.** A 5-year zero-coupon bond and a 30-year zero-coupon bond (face 100 each) are both priced at a 4% annual yield. Compute each price. Then explain why the YTM of a zero doesn't depend on any reinvestment assumption, while a coupon bond's YTM does.

## Solutions

**Solution 1.** Cash flows are 6 and 106. $P = 6/1.04 + 106/1.04^2 = 5.7692 + 98.0030 = 103.7722$. It's a premium bond: the 6% coupon is higher than the 4% the market requires, so buyers pay more than 100 to lock in above-market coupons. They give back the extra 3.77 as the price falls to par at maturity.

**Solution 2.** Exactly 100. When the coupon rate equals the yield *under the same compounding convention*, each period's coupon is exactly the required return on 100. Discounting reproduces par every period. Numerically the sum gives 100.0000.

**Solution 3.** Find $y$ with $4/(1+y) + 4/(1+y)^2 + 104/(1+y)^3 = 102$. Using `brentq` on `bond_price(100, 0.04, y, 3) - 102` gives $y = 0.032890$, or YTM ≈ 3.2890%. Sanity check: the bond is at a premium, so the YTM must be below the 4% coupon, and it is.

**Solution 4.** (a) Solve $\sum_{j=1}^{4} 3/(1+y/2)^j + 100/(1+y/2)^4 = 98$. The root-finder gives $y = 0.070902$, about 7.0902% (semi-annual compounding). It's above the 6% coupon, consistent with a discount price. (b) Effective annual rate $= (1 + 0.070902/2)^2 - 1 = 0.072158$, or about 7.2158%. The effective rate is higher because interest compounds twice a year.

**Solution 5.** 5-year: $100/1.04^5 = 82.1927$. 30-year: $100/1.04^{30} = 30.8319$. A zero has only one cash flow, so there's nothing to reinvest. If you hold it to maturity you earn exactly the YTM, whatever rates do in between. A coupon bond's YTM assumes each coupon is reinvested at $y$ until maturity. If rates fall, the coupons get reinvested at lower rates and the realised return falls short of the quoted YTM. That's why zeros are the cleanest building blocks for the yield curve in the next lesson.
