---
title: "Options Pricer"
slug: "options-pricer"
order: 1
description: "Build a European and American options pricer with Black-Scholes, a binomial tree, a full Greeks calculator and an implied-volatility solver."
tools_tags: ["numpy", "scipy", "black-scholes", "binomial-tree", "greeks", "implied-volatility"]
milestones:
  - "Implement Black-Scholes call/put pricing and verify put-call parity"
  - "Add analytic Greeks (delta, gamma, vega, theta, rho) for calls and puts"
  - "Cross-check every analytic Greek against a finite-difference bump"
  - "Build a Cox-Ross-Rubinstein binomial tree for European options"
  - "Show the binomial price converges to Black-Scholes as the step count grows"
  - "Extend the tree to American exercise and price an American put"
  - "Write an implied-volatility solver that recovers the input volatility"
  - "Plot price and Greeks against spot and time to expiry, and write up findings"
---

## Goal

Build a small, well-tested options pricing library from scratch. By the end you will have a function that takes the five pricing inputs (spot $S$, strike $K$, time to expiry $T$ in years, risk-free rate $r$, volatility $\sigma$) and returns a price and every first-order Greek, a binomial tree that handles early exercise, and a solver that runs the whole thing backwards to extract implied volatility from a market price.

This is the classic first quant project for a reason: it forces you to connect the formula you memorised to code that has to be exactly right. Every number your pricer produces can be checked against a known answer, so there is nowhere for a bug to hide.

Background lessons: "The Black-Scholes Model: Intuition First" and "Delta: Sensitivity to the Underlying", "Gamma: The Rate of Change of Delta", "Theta, Vega, and Rho: The Other Greeks" in the Options, Greeks and Volatility module (Stage 2); "Put-Call Parity" in No-Arbitrage and Pricing Logic (Stage 2); "Implied Volatility and the Volatility Surface" (Stage 2); "The Binomial and Poisson Distributions" in Probability and Distributions (Stage 1); "Newton's Method and Root-Finding" in Optimization Methods (Stage 3).

## Requirements

Unless stated otherwise, the reference inputs are $S = 100$, $K = 100$, $T = 1$, $r = 0.05$, $\sigma = 0.20$, no dividends.

1. `bs_price(S, K, T, r, sigma, kind)` returns the Black-Scholes price for `kind` in `{"call", "put"}`, using $C = S\,N(d_1) - K e^{-rT} N(d_2)$ with $d_1 = \frac{\ln(S/K) + (r + \sigma^2/2)T}{\sigma\sqrt{T}}$ and $d_2 = d_1 - \sigma\sqrt{T}$.
   - Sanity check: the reference call is about 10.4506 and the reference put about 5.5735.
2. Put-call parity holds to machine precision: $C - P = S - K e^{-rT}$ (about 4.8771 for the reference inputs), for at least 20 random input sets.
3. `bs_greeks(...)` returns delta, gamma, vega, theta and rho for both calls and puts. Reference values for the call:
   - delta about 0.6368 (put: about -0.3632)
   - gamma about 0.01876
   - vega about 37.52 per 1.00 change in $\sigma$, i.e. about 0.375 per volatility point
   - theta about -6.414 per year (about -0.0176 per calendar day); put theta about -1.658 per year
   - rho about 53.23 per 1.00 change in $r$ (put: about -41.89)
4. Every analytic Greek matches a central finite-difference estimate (bump size around $10^{-4}$) to at least 4 decimal places.
5. `binomial_price(S, K, T, r, sigma, N, kind, american)` implements the Cox-Ross-Rubinstein tree with $u = e^{\sigma\sqrt{\Delta t}}$, $d = 1/u$ and risk-neutral probability $q = \frac{e^{r\Delta t} - d}{u - d}$.
   - Sanity checks for the reference call: $N = 1$ gives about 12.162, $N = 2$ about 9.541, $N = 50$ about 10.411, $N = 500$ about 10.447 (within 0.005 of Black-Scholes).
6. With `american=True`:
   - The American put with $N = 500$ is about 6.089, strictly above the European put (5.57). The gap is the early-exercise premium.
   - The American call on a non-dividend stock equals the European call (early exercise is never optimal), so your tree should return the same number either way.
7. `implied_vol(price, S, K, T, r, kind)` returns the $\sigma$ that reproduces a given price, using bisection, Brent's method (`scipy.optimize.brentq`) or Newton's method with vega.
   - Feeding in the reference call price must recover $\sigma = 0.20$ to 4 decimals. A call price of 12.00 with the other reference inputs implies $\sigma$ of about 0.2411.
   - The solver must raise a clear error for a price below intrinsic value or above $S$ (no volatility can produce it).
8. Inputs are validated: $T \le 0$, $\sigma \le 0$, or negative prices raise a `ValueError` rather than returning `nan`.
9. A final notebook cell runs every check above as `assert` statements and prints "all checks passed".

## Suggested approach

1. **Closed-form prices.** Write `d1_d2()` as its own helper, then `bs_price()`. Use `scipy.stats.norm.cdf` for $N(\cdot)$. Check the two reference prices before going further.
2. **Parity test.** Draw random $(S, K, T, r, \sigma)$ with numpy, price calls and puts, and assert parity. If it fails, your put formula is wrong, not the parity.
3. **Analytic Greeks.** Derive (or look up in the Greeks lessons) delta, gamma, vega, theta and rho. Return a dictionary so the output is self-describing. Watch the units: decide once whether vega is per 1.00 or per 0.01, and whether theta is per year or per day, and write the choice in the docstring.
4. **Finite-difference cross-check.** Write a generic `bump(f, arg, h)` that re-prices with one input shifted up and down. Compare against step 3. This is how desks catch Greek bugs in practice.
5. **Binomial tree (European).** Build terminal stock prices as a numpy array, apply the payoff, then roll back one step at a time with discounting. Vectorise each layer instead of looping over nodes.
6. **Convergence study.** Price the reference call for $N$ from 1 to 500 and plot the error against Black-Scholes. You should see an oscillating pattern that shrinks roughly like $1/N$. Note the odd/even zig-zag.
7. **American exercise.** At each backward step, replace the continuation value with $\max(\text{continuation}, \text{intrinsic})$. Price the American put and confirm the American call equals the European one.
8. **Implied volatility.** Wrap `bs_price` in a function of $\sigma$ alone and root-find on $[10^{-4}, 5]$. Add the input checks from requirement 7.
9. **Visualise.** Plot call price, delta and gamma against spot from 50 to 150 for three expiries (0.1, 0.5, 1 year). Gamma should spike near the strike as expiry approaches: explain why in a markdown cell.
10. **Test cell.** Collect every check into one cell of asserts.

## Stretch goals

- Add a continuous dividend yield $q$ to both Black-Scholes and the tree, and show that an American call can now carry an early-exercise premium.
- Add second-order Greeks: vanna and volga, again cross-checked by finite differences.
- Price the reference call with Monte Carlo under geometric Brownian motion and plot the standard error shrinking like $1/\sqrt{n}$ (see "Simulating Price Paths with Monte Carlo" in Stochastic Processes, Stage 3).
- Build a synthetic volatility smile: generate market prices from a $\sigma$ that depends on strike, invert them with your solver, and plot implied volatility against $K$.
- Delta-hedge a simulated short call daily and plot the hedging P&L distribution (see "Hedging an Option Position").

## Tools & libraries

- `numpy` for vectorised trees and random test inputs
- `scipy.stats.norm` for the normal CDF and PDF
- `scipy.optimize.brentq` for implied volatility
- `matplotlib` for price, Greek and convergence plots

## Resources & data

No market data is needed: every input is a parameter you choose. For realism, pick parameters typical of a large-cap stock (spot around 100, volatility 15% to 40%, rates 0% to 5%). If you want real option quotes for the stretch smile exercise, copy a handful of strikes and prices by hand from any free exchange or broker quote page into a small Python list; do not rely on network access from the notebook.

## Starter code

```python
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq

def d1_d2(S, K, T, r, sigma):
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return d1, d1 - sigma * np.sqrt(T)

def bs_price(S, K, T, r, sigma, kind="call"):
    d1, d2 = d1_d2(S, K, T, r, sigma)
    if kind == "call":
        return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    # TODO: put price (then verify put-call parity)
    raise NotImplementedError

def bs_greeks(S, K, T, r, sigma, kind="call"):
    # TODO: return {"delta": ..., "gamma": ..., "vega": ..., "theta": ..., "rho": ...}
    raise NotImplementedError

def binomial_price(S, K, T, r, sigma, N, kind="call", american=False):
    dt = T / N
    u = np.exp(sigma * np.sqrt(dt)); d = 1 / u
    q = (np.exp(r * dt) - d) / (u - d)
    # TODO: terminal prices, payoff, backward induction (+ early exercise)
    raise NotImplementedError

def implied_vol(price, S, K, T, r, kind="call"):
    # TODO: validate price bounds, then root-find
    return brentq(lambda s: bs_price(S, K, T, r, s, kind) - price, 1e-4, 5.0)

print(round(bs_price(100, 100, 1, 0.05, 0.20), 4))            # expect 10.4506
print(round(implied_vol(10.4506, 100, 100, 1, 0.05), 4))       # expect 0.2
```
