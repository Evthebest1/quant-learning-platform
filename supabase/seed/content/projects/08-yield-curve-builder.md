---
title: "Yield Curve Builder"
slug: "yield-curve-builder"
order: 8
description: "Bootstrap a full discount curve from money-market deposits, coupon bonds and swaps, compare interpolation methods, and catch a bad input with a forward-curve sanity check."
tools_tags: ["numpy", "scipy", "bootstrapping", "discount-factors", "forward-curve", "interpolation"]
milestones:
  - "Bootstrap discount factors from money-market deposits (ACT/360 simple interest)"
  - "Bootstrap discount factors from a strip of annual-coupon bonds, years 1-4"
  - "Extend the curve to 10 years with par-swap bootstrapping"
  - "Build the annual-compounding zero-rate curve and the 1-year forward curve"
  - "Implement linear-zero, flat-forward (log-DF) and cubic-spline interpolation and compare them at an off-grid maturity"
  - "Reprice every input instrument off the finished curve to within 1e-6"
  - "Detect a corrupted input price via a forward-curve sanity check"
---

## Goal

Build the same curve a rates desk builds every morning before it can price anything: a full set of discount factors, stitched together from three different instrument types that trade at different maturities — short-dated money-market deposits, mid-curve coupon bonds, and long-dated swaps. Bootstrapping only works because each new instrument's equation has exactly one new unknown once you already know the shorter maturities, so you build the curve maturity by maturity, always standing on what you found in the previous step.

Once the curve exists you'll use it the way a desk does: to read off forward rates, to reprice every input and confirm you get back exactly what you started with, to fill in maturities nobody quotes with an interpolation rule, and to catch bad data before it corrupts everything downstream — a single stale price can turn into a negative forward rate that a 30-second sanity check will always catch.

Background lessons: "Bond Pricing and Yield to Maturity", "Spot Rates, Forward Rates and the Yield Curve", "Bootstrapping the Yield Curve" and "Pricing Interest Rate Swaps" in Rates, Credit & Fixed Income (Stage 3); "Duration" and "Convexity" in the same module, useful background for the stretch goals.

## Requirements

1. **Deposits (money market, ACT/360 simple interest).** Given three deposits, `(tau, rate)`: $(30/360, 2.50\%)$, $(90/360, 2.65\%)$, $(180/360, 2.75\%)$, compute $DF = 1/(1 + r\tau)$ for each.
   - Sanity check: $DF(1M) \approx 0.997921$, $DF(3M) \approx 0.993419$, $DF(6M) \approx 0.986436$.
2. **Bonds (annual coupon, face 100).** Bootstrap the 1-4 year discount factors from this market, using the recursion $DF_n = (P_n - C\sum_{t<n} DF_t)/(C+100)$:

   | Maturity | Coupon | Price |
   |---|---|---|
   | 1 year | 2.0% | 99.20 |
   | 2 years | 3.0% | 99.60 |
   | 3 years | 4.0% | 100.90 |
   | 4 years | 4.5% | 101.30 |

   - Sanity check: $DF_1 \approx 0.972549$, $DF_2 \approx 0.938664$, $DF_3 \approx 0.896684$, $DF_4 \approx 0.848464$ (these are the exact numbers from the Bootstrapping the Yield Curve lesson — if yours don't match, the bug is in your recursion, not the data).
3. **Swaps (par, annual fixed leg), years 5-10.** Extend the curve with the par-swap recursion $DF_n = (1 - s_n\sum_{t<n}DF_t)/(1+s_n)$, continuing to sum over *all* integer years $t = 1, \ldots, n-1$ (including the bond-derived years 1-4), with par rates:

   | Year | 5 | 6 | 7 | 8 | 9 | 10 |
   |---|---|---|---|---|---|---|
   | Par rate | 4.60% | 4.85% | 5.05% | 5.20% | 5.30% | 5.35% |

   - Sanity check: $DF_5 \approx 0.795227$, $DF_{10} \approx 0.584608$.
4. **Zero and forward curves.** From the 10 discount factors, compute annual-compounding zero rates $z_t = DF_t^{-1/t} - 1$ and one-year forwards $f_{t-1,t} = DF_{t-1}/DF_t - 1$.
   - Sanity check: $z_{10} \approx 5.5148\%$; the forward from year 4 to year 5 is about $6.6945\%$. Assert that discount factors are strictly decreasing and every forward is positive (Step 6 of the Bootstrapping lesson).
5. **Interpolation.** Implement three ways to get the discount factor at an off-grid maturity, e.g. $t = 4.5$ years: (a) linear interpolation on zero rates, then $DF = (1+z)^{-t}$; (b) linear interpolation on $\log DF$ (equivalent to flat forward rates between grid points); (c) a cubic spline on the discount factors (`scipy.interpolate.CubicSpline`).
   - Sanity check: at $t=4.5$, $DF \approx 0.822378$ (linear-zero), $\approx 0.821414$ (flat-forward), $\approx 0.821703$ (spline) — a spread of only a few ten-thousandths in discount factor, but about 2-3 basis points in the implied zero rate. Small on a single point; the Bootstrapping lesson's Step 7 explains why desks still argue about which one to use (it changes the *forward* curve much more than the zero curve).
6. **Reprice check.** Push every input instrument's cash flows back through the finished curve (e.g. $P = \sum_t CF_t \cdot DF_t$ for the bonds, the par-swap identity for the swaps) and confirm each repriced value matches its market input to within $10^{-6}$. This is definitional — the curve was built to make this true — but it is the single most important bug-catching step, because a coding error in the recursion usually breaks it.
7. **Corrupted-curve sanity check.** Given the discount factors `[0.972549, 0.938664, 0.896684, 0.861, 0.867]` for years 1-5 (a deliberately bad year-4 input, per the Bootstrapping lesson's Problem 5), compute the forwards and confirm your code flags a negative forward (about $-0.69\%$ between years 4 and 5) rather than silently returning a valid-looking curve.
8. A final notebook cell runs every check above as `assert` statements and prints "all checks passed".

## Suggested approach

1. **Deposits first, in isolation.** This is one line of arithmetic per deposit; get the day-count convention right (ACT/360, i.e. divide days by 360, not 365) before moving on.
2. **Bond bootstrap.** Write it as a loop that accumulates `sum(dfs)` so far and solves for the next one, exactly as in the lesson. Check every discount factor against the sanity numbers in requirement 2 before touching the swaps — if this step is wrong, the swap curve will be wrong in a way that's hard to trace back.
3. **Swap bootstrap.** The only new idea versus the bond recursion is that the "coupon" is the par rate times 100 (fixed leg cash flow) and it's paid at every year, including years you've already solved. Keep one running list of discount factors indexed by integer year, starting from the bond years.
4. **Zeros and forwards.** Pure vectorized arithmetic once you have the discount factor array (`np.arange` for the year index).
5. **Interpolation.** Write each method as its own small function taking the year grid, a value grid (zeros, log-DFs, or DFs) and a query point, so you can call all three side by side on the same query and compare.
6. **Reprice.** Write one function that takes a bond or swap's cash-flow schedule and the discount-factor curve and returns a price; reuse it both to build the curve (implicitly) and to verify it (explicitly) in requirement 6.
7. **Break something on purpose.** Implement the sanity check from requirement 7 as a standalone function that takes any discount-factor array and returns the list of maturities where the forward is negative or the DF failed to decrease. Run it on both the correct curve (empty result) and the corrupted one (flags year 5).
8. **Test cell.** Collect every check into one cell of asserts.

## Stretch goals

- Add a stub-period complication: suppose you only have swap quotes at 5, 7 and 10 years (no 6, 8 or 9), so bootstrapping year 7 needs an *interpolated* DF at year 6 before you can solve for year 7 itself. Implement this "bootstrap with interpolation inside the recursion" and compare the result to the fully-quoted curve above.
- Compute modified duration and convexity (see the Duration and Convexity lessons) for each input bond off your curve, and check them against a finite-difference bump of the whole curve by 1 basis point.
- Fit a smooth curve by least squares (a simple cubic spline or Nelson-Siegel form) to a market with several overlapping, slightly inconsistent bond prices per maturity, and identify which bonds sit "rich" or "cheap" to the fitted curve.
- Build the curve from continuously-compounded rates instead of annual compounding and confirm forwards become a simple subtraction, per Spot Rates, Forward Rates and the Yield Curve, Step 5.

## Tools & libraries

- `numpy` for the discount-factor arrays and vectorized zero/forward calculations.
- `scipy.interpolate.CubicSpline` for the spline interpolation method.
- `matplotlib` for plotting the zero curve, the forward curve and the three interpolation methods overlaid.

## Resources & data

No external data is needed: every deposit, bond and swap rate here is a parameter you choose (or reuse from the lesson tables above, which lets you check your bootstrap step by step against a known-correct answer). If you want to try the pipeline on real quotes, copy a handful of Treasury or government-bond yields by hand from any free source into the same `(maturity, coupon, price)` format; do not rely on network access from the notebook.

## Starter code

```python
import numpy as np
from scipy.interpolate import CubicSpline

# --- deposits (money market, simple interest, ACT/360) ---
deposits = [(30 / 360, 0.0250), (90 / 360, 0.0265), (180 / 360, 0.0275)]

def deposit_df(tau, rate):
    return 1 / (1 + rate * tau)

for tau, rate in deposits:
    print(f"tau={tau:.4f}  DF={deposit_df(tau, rate):.6f}")

# --- bonds (annual coupon, face 100), years 1-4 ---
bonds = [(1, 0.020, 99.20), (2, 0.030, 99.60), (3, 0.040, 100.90), (4, 0.045, 101.30)]

def bootstrap_bonds(bonds):
    dfs = []
    for n, c, price in bonds:
        coupon = 100 * c
        pv_known = coupon * sum(dfs)
        df_n = (price - pv_known) / (coupon + 100)
        dfs.append(df_n)
    return dfs

bond_dfs = bootstrap_bonds(bonds)
print("bond DFs (expect ~[0.972549, 0.938664, 0.896684, 0.848464]):",
      [round(d, 6) for d in bond_dfs])

# --- swaps (par, annual fixed leg), years 5-10 ---
swap_rates = {5: 0.0460, 6: 0.0485, 7: 0.0505, 8: 0.0520, 9: 0.0530, 10: 0.0535}

def bootstrap_swaps(known_dfs, swap_rates):
    all_dfs = list(known_dfs)
    # TODO: for n in range(len(known_dfs) + 1, 11):
    #   s = swap_rates[n]
    #   df_n = (1 - s * sum(all_dfs)) / (1 + s)
    #   all_dfs.append(df_n)
    return all_dfs

full_dfs = np.array(bootstrap_swaps(bond_dfs, swap_rates))
years = np.arange(1, len(full_dfs) + 1)

def zeros_and_forwards(dfs, years):
    # TODO: zeros = dfs ** (-1 / years) - 1 ; forwards = dfs[:-1] / dfs[1:] - 1
    raise NotImplementedError

def interp_linear_zero(years, dfs, t):
    # TODO: z = np.interp(t, years, dfs ** (-1/years) - 1) ; return (1 + z) ** (-t)
    raise NotImplementedError

def interp_flat_forward(years, dfs, t):
    # TODO: linear interpolation on log(dfs), then exp(...)
    raise NotImplementedError

def interp_spline(years, dfs, t):
    return CubicSpline(years, dfs)(t)

def check_no_arbitrage(dfs):
    """Return list of (index, forward) for any decreasing-forward or rising-DF violation."""
    # TODO: fwds = dfs[:-1] / dfs[1:] - 1 ; flag where fwds < 0 or np.diff(dfs) >= 0
    raise NotImplementedError

print("spline DF(4.5) (expect ~0.8217):", round(float(interp_spline(years, full_dfs, 4.5)), 4))
```
