---
title: "Bootstrapping the Yield Curve"
order: 5
est_minutes: 30
---

## Theory

Lesson 2 assumed you already had a spot curve: someone handed you $z_1, z_2, z_3$. In real markets nobody does. There are very few liquid zero-coupon bonds, and what trades is mostly *coupon* bonds (and swaps, next lesson). **Bootstrapping** gets the spot curve out of those coupon-bond prices, one maturity at a time. Every morning, every rates desk in the world runs some version of it before it can price anything.

### Step 1: The problem in one sentence

You observe market prices of coupon bonds, and you want the discount factors $DF_1, DF_2, \ldots$ that price all of them exactly. From Lesson 2, every bond satisfies:

$$
P = \sum_{t=1}^{n} CF_t \cdot DF_t
$$

Each bond gives one equation. The unknowns are discount factors. The trick is to order the bonds so that each new equation has only **one** new unknown.

### Step 2: Our market

Four annual-coupon bonds, face 100, one for each maturity:

| Maturity | Coupon | Price |
|---|---|---|
| 1 year | 2.0% | 99.20 |
| 2 years | 3.0% | 99.60 |
| 3 years | 4.0% | 100.90 |
| 4 years | 4.5% | 101.30 |

### Step 3: The first rung, a bond with one cash flow

The 1-year bond pays only 102 at year 1 (coupon plus face). Its equation has one unknown:

$$
99.20 = 102 \cdot DF_1 \quad\Rightarrow\quad DF_1 = \frac{99.20}{102} = 0.972549
$$

The 1-year zero rate (annual compounding) is $z_1 = 1/DF_1 - 1 = 2.8226\%$.

### Step 4: The second rung, reusing what you just found

The 2-year bond pays 3 at year 1 and 103 at year 2:

$$
99.60 = 3 \cdot DF_1 + 103 \cdot DF_2
$$

$DF_1$ is already known, so this has only one unknown. The year-1 coupon is worth $3 \times 0.972549 = 2.917647$. Whatever is left of the price must be the PV of the final cash flow:

$$
DF_2 = \frac{99.60 - 2.917647}{103} = 0.938664, \qquad z_2 = DF_2^{-1/2} - 1 = 3.2155\%
$$

That's the whole algorithm: **strip off the PV of the cash flows you can already value, and whatever remains pins down the next discount factor.** The name comes from "pulling yourself up by your own bootstraps": each step stands on the previous one.

### Step 5: The general recursion

For an annual bond maturing at $n$ with coupon $C$ (in currency per 100 face) and price $P_n$:

$$
DF_n = \frac{P_n - C\sum_{t=1}^{n-1} DF_t}{C + 100}
$$

In code it takes a few lines:

```python
import numpy as np

# Annual-coupon bonds, face 100: (maturity in years, coupon rate, market price)
bonds = [(1, 0.020, 99.20),
         (2, 0.030, 99.60),
         (3, 0.040, 100.90),
         (4, 0.045, 101.30)]

dfs = []
for n, c, price in bonds:
    coupon = 100 * c
    pv_known = coupon * sum(dfs)          # earlier coupons, already-solved DFs
    df_n = (price - pv_known) / (coupon + 100)
    dfs.append(df_n)

dfs = np.array(dfs)
t = np.arange(1, len(dfs) + 1)
zeros = dfs ** (-1 / t) - 1               # annual-compounding zero rates
fwds = dfs[:-1] / dfs[1:] - 1             # 1-year forwards f(t-1, t)
for ti, d, z in zip(t, dfs, zeros):
    print(f"t={ti}  DF={d:.6f}  zero={z:.4%}")
print("forwards:", np.round(fwds, 6))
```

```
t=1  DF=0.972549  zero=2.8226%
t=2  DF=0.938664  zero=3.2155%
t=3  DF=0.896684  zero=3.7019%
t=4  DF=0.848464  zero=4.1938%
forwards: [0.0361   0.046816 0.056833]
```

The one-year forwards (Lesson 2) come for free: 3.61%, 4.68% and 5.68% for years 2, 3 and 4. As expected for an upward-sloping zero curve, they sit above the zero rates.

### Step 6: Sanity checks you should always run

- **Discount factors must decrease with maturity.** If $DF_3 > DF_2$, the market would be paying you to wait longer, which means a negative forward rate or (much more often) a bad input price. That's the first thing a curve-building system flags.

![A bar chart of the four bootstrapped discount factors, steadily decreasing from year 1 to year 4, with the corresponding zero-rate curve rising steadily on a second axis](/diagrams/stage-3/rates-credit-and-fixed-income/05-bootstrapped-discount-factors.svg)
- **Reprice the inputs.** Put each bond's cash flows through the finished curve. They must come back to exactly their market prices, because that's how the curve was built.
- **Look at the forwards, not just the zeros.** Zero curves look smooth even when something is wrong. Forwards amplify errors, so one bad price produces an obvious zig-zag in the forward curve.

### Step 7: Real-world messiness

Three complications, which you should know exist rather than master now:

1. **Gaps.** Markets don't give you one bond per year. If you have 2-year and 5-year bonds but nothing in between, you need an **interpolation** rule for the missing discount factors: linear in zero rates, linear in log-discount factors (which means flat forwards), or a spline. The choice changes the forward curve, so desks argue about it seriously.
2. **Too many bonds.** In government markets there can be several bonds per maturity, with slightly inconsistent prices. Instead of exact bootstrapping, desks *fit* a smooth curve by least squares (Nelson–Siegel or splines). The bonds that sit above or below the fitted curve are the "rich" and "cheap" candidates for relative-value trades.
3. **Different instruments per segment.** Modern curves use money-market or overnight rates at the very short end, futures in the middle and swaps at the long end, all bootstrapped together with the same logic.

### Step 8: Par-yield bootstrapping

Curves are often quoted as **par yields**: the coupon rate at which a bond of each maturity would price at exactly 100. A par bond with coupon $s_n$ satisfies $100 = 100 s_n \sum_{t\le n} DF_t + 100\, DF_n$, so:

$$
DF_n = \frac{1 - s_n \sum_{t=1}^{n-1} DF_t}{1 + s_n}
$$

With par yields of 3%, 3.5% and 4%, this gives $DF_1 = 0.970874$, $DF_2 = 0.933352$ and $DF_3 = 0.888299$, so zero rates of 3%, 3.5088% and 4.0272%. On an upward-sloping curve the zeros sit slightly *above* the par yields, and the gap widens with maturity. The same par-yield formula comes back directly in swap pricing next lesson.

## Examples

**Example 1: Bootstrapping by hand to the third rung.**
Continue the table from Step 2. The 3-year bond pays 4, 4, 104 and costs 100.90. Known coupons are worth $4 \times (0.972549 + 0.938664) = 7.644851$. So $DF_3 = (100.90 - 7.644851)/104 = 0.896684$ and $z_3 = 0.896684^{-1/3} - 1 = 3.7019\%$. *Why this matters on a desk:* when a curve looks odd, a strategist often redoes a rung by hand like this to find which input price is off.

**Example 2: Using the curve to price an off-the-run bond.**
A less liquid 3-year, 5% annual bond trades at 103.30. On the bootstrapped curve its fair value is $5(0.972549) + 5(0.938664) + 105(0.896684) = 4.8627 + 4.6933 + 94.1518 = 103.7079$. It trades about 0.41 below fair value, which is *cheap* relative to the curve. *Why this matters on a desk:* the gap might be a real opportunity, or it might be fair compensation for illiquidity. The curve doesn't tell you which, but it tells you where to look.

**Example 3: Par yields to zeros.**
Given 1-year and 2-year par yields of 2% and 2.8% (annual), $DF_1 = 1/1.02 = 0.980392$ and $DF_2 = (1 - 0.028 \times 0.980392)/1.028 = 0.946059$, so $z_2 = 0.946059^{-1/2} - 1 = 2.8113\%$. That's slightly above the 2.8% par yield, as Step 8 predicts. *Why this matters on a desk:* data vendors publish par curves, and pricing needs zeros, so this conversion happens constantly.

## Problems

**Problem 1.** You observe: a 1-year zero-coupon bond at 97.50, a 2-year 4% annual-coupon bond at 100.40, and a 3-year 5% annual-coupon bond at 101.80 (face 100). Bootstrap $DF_1, DF_2, DF_3$.

**Problem 2.** Convert the discount factors from Problem 1 into annual-compounding zero rates.

**Problem 3.** From Problem 1's curve, compute the one-year forward rates $f_{1,2}$ and $f_{2,3}$.

**Problem 4.** Price a 3-year, 3% annual-coupon bond off Problem 1's curve.

**Problem 5.** A junior analyst bootstraps a curve and finds $DF_4 = 0.861$ and $DF_5 = 0.867$. What does this imply, and what should she check first?

## Solutions

**Solution 1.** $DF_1 = 97.50/100 = 0.975000$. For the 2-year bond: $100.40 = 4(0.975) + 104\,DF_2$, so $DF_2 = (100.40 - 3.90)/104 = 0.927885$. For the 3-year: $101.80 = 5(0.975 + 0.927885) + 105\,DF_3 = 9.514423 + 105\,DF_3$, so $DF_3 = 92.285577/105 = 0.878910$.

**Solution 2.** $z_1 = 1/0.975 - 1 = 2.5641\%$. $z_2 = 0.927885^{-1/2} - 1 = 3.8133\%$. $z_3 = 0.878910^{-1/3} - 1 = 4.3963\%$.

**Solution 3.** $f_{1,2} = DF_1/DF_2 - 1 = 0.975/0.927885 - 1 = 5.0777\%$. $f_{2,3} = DF_2/DF_3 - 1 = 0.927885/0.878910 - 1 = 5.5722\%$. The forwards are much higher than the zeros, which shows the curve is steep between years 1 and 2.

**Solution 4.** $P = 3(0.975) + 3(0.927885) + 103(0.878910) = 2.9250 + 2.7837 + 90.5277 = 96.2364$.

**Solution 5.** A discount factor that *rises* with maturity means 1 paid in 5 years is worth more today than 1 paid in 4 years. That implies a negative forward rate between years 4 and 5: $0.861/0.867 - 1 \approx -0.69\%$. Negative forwards have occurred (in the euro area in the 2010s), but a sudden one in the middle of an otherwise positive curve almost always means bad data. She should first check the 5-year input price (stale quote, clean vs dirty price mix-up, wrong coupon or wrong maturity). Then she should reprice all inputs off the curve to confirm they match.
