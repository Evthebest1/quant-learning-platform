---
title: "Volatility Surface Builder"
slug: "volatility-surface-builder"
order: 10
description: "Invert a grid of option prices into implied volatilities across strikes and expiries, check the surface for calendar and butterfly arbitrage, and interpolate to an off-grid point."
tools_tags: ["numpy", "scipy", "implied-volatility", "volatility-surface", "arbitrage-free", "interpolation"]
milestones:
  - "Generate a synthetic option-price grid from a known, skewed, term-structured volatility surface"
  - "Invert every price back to implied volatility with a root-finder and verify round-trip recovery"
  - "Confirm the recovered smile slopes downward in strike (equity skew) at every expiry"
  - "Check calendar-arbitrage: total variance is non-decreasing in time to expiry at fixed strike"
  - "Check butterfly-arbitrage: call prices are convex in strike at each expiry"
  - "Interpolate the total-variance surface to an off-grid strike and expiry"
  - "Corrupt one quote on purpose and confirm the butterfly check catches it"
---

## Goal

Build the object an options desk actually trades against: not a single number, but a whole **volatility surface** — implied volatility as a function of both strike and time to expiry. You'll generate a synthetic grid of option prices from a known, realistic surface (downward equity skew, term structure that flattens with maturity), invert every price back to implied volatility with the same kind of root-finder as the options pricer project, and then run the two checks every desk runs before trusting a surface: no calendar arbitrage (variance can't fall as you look further out in time) and no butterfly arbitrage (the price can't be a concave function of strike, or you could build a risk-free profit from a butterfly spread). Finally you'll interpolate the surface to a strike and expiry nobody quotes, the way a desk prices an odd-lot option.

Because you build the "true" surface yourself, you can check every step against a known answer, and you can deliberately corrupt one input to prove your arbitrage checks actually fire — this is exactly the workflow a real vol desk uses to catch a stale or fat-fingered quote before it poisons the whole surface.

Background lessons: "Implied Volatility and the Volatility Surface" and "Volatility Smile and Skew" in Options, Greeks & Volatility (Stage 2); "The Black-Scholes Model: Intuition First" in the same module; "Newton's Method and Root-Finding" in Optimization Methods (Stage 3); "Put-Call Parity" in No-Arbitrage & Pricing Logic (Stage 2).

## Requirements

Use $S = 100$, $r = 0.03$, strikes $K \in \{80, 85, 90, 95, 100, 105, 110, 115, 120\}$ (evenly spaced, which matters for the butterfly check) and expiries $T \in \{0.25, 0.5, 1.0\}$ years throughout.

1. **True surface.** Define $\sigma(K, T) = \text{base}(T) - \text{slope}(T)\cdot k + 0.10\,k^2$ where $k = \ln(K/S)$ is log-moneyness, $\text{base}(T) = 0.20 + 0.03\sqrt{T}$ (mild upward term structure), and $\text{slope}(T) = 0.30, 0.22, 0.15$ for $T = 0.25, 0.5, 1.0$ (skew flattens with maturity, as in real equity markets). This gives a downward-sloping, convex smile at every expiry.
   - Sanity check: at $T=0.5$, the vols across the 9 strikes run from about 27.5% ($K=80$) down to about 18.4% ($K=120$), passing through about 22.1% at-the-money — comparable in shape to the skew table in the Volatility Smile and Skew lesson.
2. **Price grid.** For each $(K, T)$, price a put if $K \le S$ and a call if $K > S$ (the liquid, quoted side in real markets) using Black-Scholes with the true $\sigma(K,T)$.
3. **Implied-volatility inversion.** Recover $\sigma$ from every price with `scipy.optimize.brentq` (reuse the pattern from the Options Pricer project's `implied_vol`).
   - Sanity check: every recovered $\sigma$ matches the true input to within $10^{-6}$ (this is a closed-loop check — if it fails, the bug is in your solver or your pricer, not the data).
4. **Skew shape.** Confirm that, at each expiry, implied volatility is monotonically decreasing in strike (equity-style skew, not a symmetric smile).
5. **Calendar-arbitrage check.** At the at-the-money strike ($K=100$), compute total variance $w(T) = \sigma(K,T)^2 \cdot T$ for each expiry and confirm it is strictly increasing in $T$ — the "no calendar arbitrage" condition (if $w$ ever fell as $T$ grew, you could buy the cheaper-total-variance far option and sell the near one for a static-arbitrage profit).
   - Sanity check: $w \approx 0.01156$ at $T=0.25$, $\approx 0.02447$ at $T=0.5$, $\approx 0.05290$ at $T=1.0$.
6. **Butterfly-arbitrage check.** At each expiry, compute the call price at every strike and take the discrete second difference across the (evenly spaced) strike grid: `np.diff(prices, 2)`. Every value must be $\ge 0$ — a call price that is concave in strike implies a butterfly spread (long 1 low-strike call, short 2 mid-strike calls, long 1 high-strike call) has negative cost but a non-negative payoff, i.e. free money.
   - Sanity check: with the true surface, every second difference at $T=0.5$ is positive (values roughly 0.31 to 0.65, decreasing at the wings).
7. **Interpolation.** Interpolate the *total-variance* surface (not implied volatility directly — this is the standard practitioner choice, since variance is closer to linear in the missing dimensions) with `scipy.interpolate.RectBivariateSpline` on the $(T, K)$ grid, then recover $\sigma_{\text{interp}} = \sqrt{w_{\text{interp}}/T}$.
   - Sanity check: at $K=102, T=0.75$, interpolated $\sigma \approx 0.2223$, close to the true model value of about $0.2230$.
8. **Corrupt a quote.** Replace the $T=0.5$, $K=105$ implied volatility with an implausible 5% (versus about 21% for its neighbors) and confirm your butterfly check (requirement 6) now flags a violation — negative second differences on both sides of the corrupted strike.
9. A final notebook cell runs every check above as `assert` statements and prints "all checks passed".

## Suggested approach

1. **Build the true surface as a pure function first**, `true_iv(K, T)`, and print the whole $3 \times 9$ grid before doing anything else. Eyeball it: does it look like a skew (Volatility Smile and Skew, Step 1)?
2. **Reuse your options-pricer code.** `bs_price` and `implied_vol` (with `brentq`) should be nearly copy-paste from that project. If you haven't built that project yet, write the minimal versions here first.
3. **Round-trip before anything else.** Price every grid point, then immediately re-invert it, and assert you get the true vol back. This isolates solver bugs from everything that comes later.
4. **Calendar check is one line per strike**: `sigma**2 * T` across the three expiries, `np.diff(...) > 0`.
5. **Butterfly check needs equal strike spacing.** `np.diff(prices, 2)` implicitly assumes a uniform grid; that's why the strikes above are evenly spaced by 5. If you ever use an uneven grid, you'd need the proper unequal-spacing finite-difference formula instead.
6. **Interpolate variance, not vol.** Build the total-variance grid `sigma**2 * T` (shape `(3, 9)`), fit `RectBivariateSpline(Ts, Ks, W)`, query it, then divide by $T$ and take the square root to get back to volatility units.
7. **Break something on purpose.** Copy the surface, overwrite one entry with an implausible value, and rerun only the butterfly check on the corrupted array. Confirm it fires where you'd expect (around the corrupted strike) and nowhere else.
8. **Plot it.** A 3D surface plot or a set of overlaid smile curves (one line per expiry) makes the skew and its flattening with maturity obvious at a glance.
9. **Test cell.** Collect every check into one cell of asserts.

## Stretch goals

- Compute the 25-delta risk reversal (25-delta put IV minus 25-delta call IV) at each expiry from your surface and show it shrinks with maturity, matching the flattening skew.
- Fit a simple parametric smile (e.g. a quadratic or SVI-style form) to each expiry's implied vols by least squares instead of just reading off the grid, and compare its butterfly behavior to the raw grid's.
- Add a Breeden-Litzenberger step: numerically differentiate the call-price curve twice with respect to strike to recover the implied risk-neutral density at one expiry, and check it integrates to (approximately) 1.
- Feed your surface into the Options Pricer project's Greeks calculator, using each option's *own* implied volatility rather than one flat number, and show how much delta and gamma differ from the flat-vol version at the wings.
- Download a real, small options chain (by hand, a dozen strikes at one expiry) and run the same inversion and butterfly check on real market data.

## Tools & libraries

- `numpy` for the price/vol grids and the discrete second-difference arbitrage checks.
- `scipy.stats.norm` for the Black-Scholes CDF, `scipy.optimize.brentq` for implied-volatility inversion, `scipy.interpolate.RectBivariateSpline` for the 2D interpolation.
- `matplotlib` for the smile curves and (optionally) a 3D surface plot.

## Resources & data

No external data is needed: you define the true surface, so every downstream number has a known-correct answer to check against. The Volatility Smile and Skew lesson's Example 1 skew table (same $S=100$ shape) is a useful independent sanity check on whether your generated smile looks realistic.

## Starter code

```python
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
from scipy.interpolate import RectBivariateSpline

S, r = 100.0, 0.03
Ks = np.array([80, 85, 90, 95, 100, 105, 110, 115, 120], dtype=float)
Ts = np.array([0.25, 0.5, 1.0])

def base(T): return 0.20 + 0.03 * np.sqrt(T)
def slope(T): return {0.25: 0.30, 0.5: 0.22, 1.0: 0.15}[T]
CURV = 0.10

def true_iv(K, T):
    k = np.log(K / S)
    return base(T) - slope(T) * k + CURV * k**2

def d1_d2(S, K, T, r, sigma):
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return d1, d1 - sigma * np.sqrt(T)

def bs_price(S, K, T, r, sigma, kind):
    d1, d2 = d1_d2(S, K, T, r, sigma)
    if kind == "call":
        return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

def implied_vol(price, S, K, T, r, kind):
    return brentq(lambda s: bs_price(S, K, T, r, s, kind) - price, 1e-4, 5.0)

# build the true grid and price it
true_surf = np.array([[true_iv(K, T) for K in Ks] for T in Ts])

def build_price_grid(true_surf, Ks, Ts):
    # TODO: kind = "put" if K <= S else "call"; price with bs_price(S, K, T, r, sigma, kind)
    raise NotImplementedError

def recover_iv_grid(price_grid, Ks, Ts):
    # TODO: implied_vol(price, S, K, T, r, kind) for every (K, T), same kind rule as above
    raise NotImplementedError

def calendar_check(true_surf, Ks, Ts, K_atm=100.0):
    j = list(Ks).index(K_atm)
    # TODO: w = true_surf[:, j]**2 * Ts ; return w, np.all(np.diff(w) > 0)
    raise NotImplementedError

def butterfly_check(true_surf, Ks, Ts, T):
    i = list(Ts).index(T)
    prices = [bs_price(S, K, T, r, true_surf[i, j], "call") for j, K in enumerate(Ks)]
    second_diff = np.diff(prices, 2)
    return second_diff, bool(np.all(second_diff >= -1e-8))

def interp_variance(true_surf, Ks, Ts, K_q, T_q):
    W = true_surf**2 * Ts[:, None]
    spline = RectBivariateSpline(Ts, Ks, W, kx=2, ky=2)
    w_q = spline(T_q, K_q)[0, 0]
    return np.sqrt(w_q / T_q)

sd, ok = butterfly_check(true_surf, Ks, Ts, 0.5)
print("butterfly OK at T=0.5 (expect True):", ok)
print("interpolated IV at K=102,T=0.75 (expect ~0.222):", round(interp_variance(true_surf, Ks, Ts, 102.0, 0.75), 4))
```
