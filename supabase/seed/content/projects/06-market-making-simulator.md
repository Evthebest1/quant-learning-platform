---
title: "Market-Making Simulator"
slug: "market-making-simulator"
order: 6
description: "Build a limit order book and an Avellaneda–Stoikov quoting engine, then measure how inventory skewing trades a little expected PnL for much less risk."
tools_tags: ["numpy", "pandas", "order-book", "inventory-risk", "monte-carlo", "avellaneda-stoikov"]
milestones:
  - "Limit order book with price-time priority passes the matching and VWAP tests"
  - "Mid-price simulator and exponential fill-intensity model implemented"
  - "Symmetric quoter simulated for one session with a full event log"
  - "PnL decomposition into spread capture plus inventory PnL reconciles to 1e-9"
  - "Avellaneda–Stoikov reservation price and optimal spread implemented and unit-checked"
  - "1,000-path Monte Carlo comparing symmetric vs inventory-skewing quoters"
  - "Parameter sweep over risk aversion with a PnL-vs-risk frontier plot"
  - "Short write-up explaining the trade-off you measured"
---

## Goal

A market maker earns the spread and pays for it with inventory risk. In this project you build both halves of that business in code. First, a small **limit order book** that matches orders the way an exchange does. Second, a **quoting engine** that decides where to post its bid and ask, gets filled randomly by incoming market orders, and accumulates inventory and cash.

The central experiment: run two quoters on identical market paths. One centres its quotes on the mid (symmetric). The other centres them on the Avellaneda–Stoikov **reservation price**, which shades quotes against current inventory. You will measure, with a Monte Carlo over 1,000 sessions, that skewing gives up a small amount of expected PnL in exchange for roughly halving the standard deviation of PnL. That single chart is the whole economics of market making.

This project puts into practice lesson 3 (Inventory Risk), lesson 4 (Quoting and Skewing: The Avellaneda–Stoikov Model) and lesson 7 (Market-Making PnL Decomposition) in the Market-Making Mechanics module, and lesson 2 (The Order Book: Bids, Asks, and Depth) in the Market Microstructure module. Notation matches those lessons: mid $s$, inventory $q$, risk aversion $\gamma$, volatility $\sigma$, time left $\tau = T - t$, reservation price $r$, quote distance $\delta$, and fill intensity $\lambda(\delta) = A e^{-k\delta}$.

## Requirements

1. **Order book.** Implement a `LimitOrderBook` class supporting `add_limit(side, price, qty)`, `cancel(order_id)` and `market_order(side, qty)`. Matching must follow price-time priority: better price first, then earlier arrival at the same price.
2. **Book test.** With resting asks of 100 at 100.10, 100 at 100.20 and 200 at 100.30, a market buy for 150 must return fills of 100 at 100.10 and 50 at 100.20, with a volume-weighted average price of 100.1333 (to 4 decimals). Afterwards the best ask is 100.20 with 50 remaining.
3. **Book invariant.** After every event in a random stream of at least 5,000 adds, cancels and market orders, the book is never crossed: best bid is strictly below best ask whenever both sides are non-empty. Assert this in code.
4. **Mid-price process.** Simulate the mid as a symmetric random walk with steps of $\pm\sigma\sqrt{dt}$, with defaults $s_0 = 100$, $\sigma = 2$, $T = 1$, $dt = 0.005$ (200 steps).
5. **Fill model.** A quote at distance $\delta$ from the mid is hit during a step with probability $1 - e^{-\lambda(\delta)\,dt}$, where $\lambda(\delta) = A e^{-k\delta}$, $A = 140$, $k = 1.5$. Check: at $\delta = 0.845$ you should get $\lambda \approx 39.4$ fills per unit time.
6. **Avellaneda–Stoikov formulas.** Implement $r = s - q\gamma\sigma^2\tau$ and total spread $\gamma\sigma^2\tau + \frac{2}{\gamma}\ln(1 + \gamma/k)$. Unit checks with $\gamma = 0.1$, $\sigma = 2$, $k = 1.5$: at $s = 100$, $q = 3$, $\tau = 1$ the reservation price is 98.8; the spread is 1.6908 at $\tau = 1$ and 1.2908 at $\tau = 0$ (close to the risk-neutral limit $2/k = 1.3333$).
7. **Two strategies, same randomness.** Both quoters use the same spread formula. The symmetric quoter centres on $s$; the inventory quoter centres on $r$. Use the same random seed per path for both so differences come from the strategy, not luck.
8. **PnL accounting.** Terminal PnL is $\text{cash}_T + q_T s_T$. Also compute spread capture $\sum_i s_i L_i (m_i - P_i)$ (where $s_i = +1$ for a buy, $-1$ for a sell) and inventory PnL $\sum_t q_t \Delta S_t$. Their sum must equal terminal PnL to within 1e-9 on every path.
9. **Monte Carlo result.** Over 1,000 paths with the defaults above, report mean and standard deviation of terminal PnL and of terminal inventory for each strategy. Sanity range from a reference run: inventory quoter PnL about 57 with standard deviation about 6.4 and terminal-inventory standard deviation about 2.9; symmetric quoter PnL about 61 with standard deviation about 12.5 and terminal-inventory standard deviation about 7.8. Your numbers should land within roughly 10\% of these; the qualitative result (similar mean, about half the risk) must hold.
10. **Deliverables.** A histogram of terminal PnL for both strategies on one axis, a plot of one path's inventory over time for each, and a table of the results.

## Suggested approach

1. **Build the book first, in isolation.** Store each side as a dict from price to a `collections.deque` of `[order_id, qty]`. Best bid is the max key on the bid side, best ask the min on the ask side. A market order walks the opposite side level by level, partially filling the last order it touches. Write the requirement-2 test before the code.
2. **Fuzz the book.** Generate random adds around 100 (never allow a limit order to cross; treat a crossing limit as a market order plus a remainder, or reject it), random cancels of live IDs, and random market orders. Assert the invariant after every event.
3. **Write the pure formulas.** `reservation_price(s, q, gamma, sigma, tau)` and `optimal_spread(gamma, sigma, tau, k)` as plain functions. Check them against requirement 6 before touching any simulation.
4. **Write one session loop.** At each step: compute the quote centre and spread, derive bid and ask distances from the mid, draw two uniforms for bid and ask fills, update `q` and `cash`, then move the mid. Log every step into a list of dicts and turn it into a DataFrame at the end.
5. **Reconcile PnL.** From the log, compute spread capture and inventory PnL. Be careful about timing: inventory PnL uses the inventory held *after* this step's fills, multiplied by the *next* mid change. If the identity in requirement 8 does not hold exactly, your timing is off by one step.
6. **Run the Monte Carlo.** Loop over 1,000 seeds, run both strategies per seed, collect terminal PnL and $q_T$. With pure Python loops this takes a few seconds in the browser; vectorising across paths is optional.
7. **Sweep $\gamma$.** Repeat step 6 for $\gamma \in \{0.01, 0.05, 0.1, 0.5, 1\}$ and plot mean PnL against PnL standard deviation. This is your market maker's efficient frontier.
8. **Write it up.** Three short paragraphs: what skewing does mechanically, what the numbers show, and what the model leaves out (see stretch goals).

## Stretch goals

- **Adverse selection.** Make the mid drift in the direction of the last fill with some probability (informed flow). Show that spread capture stays positive while inventory PnL turns negative, as in lesson 2 (The Spread and Adverse Selection) of the Market-Making Mechanics module.
- **Inventory limits.** Stop quoting one side when $|q| \ge Q_{\max}$ and compare against pure skewing.
- **Put your quoter inside the book.** Replace the fill-probability model with a stream of noise-trader limit and market orders hitting your `LimitOrderBook`, so fills depend on queue position (lesson 8, Latency, Competition and Queue Position).
- **Fees and rebates.** Add a maker rebate and a taker fee and show how a rebate changes the optimal width.
- **Vectorise.** Simulate all 1,000 paths at once with numpy arrays of shape (paths, steps) and time the speed-up.

## Tools & libraries

- `numpy` for random draws, the Monte Carlo and vectorised maths.
- `pandas` for the per-step event log and summary tables.
- `collections.deque` (standard library) for FIFO queues at each price level.
- `matplotlib` for the PnL histograms, inventory paths and the frontier plot.

Everything runs in Pyodide with no extra installs.

## Resources & data

- No external data is needed: the mid-price process and the order flow are both synthetic, generated by your own code.
- Market-Making Mechanics module: lessons 3, 4 and 7 contain every formula used here, with worked numbers you can reuse as unit tests.
- Market Microstructure module: lesson 2 for order book mechanics and lesson 8 (Slippage, Market Impact, and Execution Cost) for walking the book.
- Original paper for further reading: Avellaneda and Stoikov (2008), "High-frequency trading in a limit order book", *Quantitative Finance*.

## Starter code

```python
import numpy as np
import pandas as pd
from collections import deque

class LimitOrderBook:
    def __init__(self):
        self.bids, self.asks = {}, {}      # price -> deque of [order_id, qty]
        self.next_id = 0

    def best_bid(self):
        return max(self.bids) if self.bids else None

    def best_ask(self):
        return min(self.asks) if self.asks else None

    def add_limit(self, side, price, qty):
        book = self.bids if side == "buy" else self.asks
        oid = self.next_id; self.next_id += 1
        book.setdefault(round(price, 2), deque()).append([oid, qty])
        return oid

    def market_order(self, side, qty):
        """Walk the opposite side. Return a list of (price, qty) fills."""
        fills = []
        # TODO: take from best ask (for a buy) or best bid (for a sell),
        # oldest order first; delete empty levels; stop when qty is filled.
        return fills

def reservation_price(s, q, gamma, sigma, tau):
    return s  # TODO: s - q * gamma * sigma**2 * tau

def optimal_spread(gamma, sigma, tau, k):
    return 0.0  # TODO: gamma*sigma**2*tau + (2/gamma)*np.log(1 + gamma/k)

def fill_prob(delta, A=140.0, k=1.5, dt=0.005):
    return 1 - np.exp(-A * np.exp(-k * delta) * dt)

# --- quick checks (these should pass once the TODOs are done) ---
lob = LimitOrderBook()
for px, q in [(100.10, 100), (100.20, 100), (100.30, 200)]:
    lob.add_limit("sell", px, q)
print("fills:", lob.market_order("buy", 150))           # want [(100.1, 100), (100.2, 50)]
print("r:", reservation_price(100, 3, 0.1, 2, 1))       # want 98.8
print("spread:", optimal_spread(0.1, 2, 1, 1.5))        # want 1.6908
print("fill prob at delta=0.845:", round(fill_prob(0.845), 4))

def simulate(strategy="inventory", gamma=0.1, sigma=2.0, k=1.5, A=140.0,
             T=1.0, dt=0.005, s0=100.0, seed=0):
    rng = np.random.default_rng(seed)
    s, q, cash, log = s0, 0, 0.0, []
    for i in range(int(round(T / dt))):
        tau = T - i * dt
        # TODO: centre = reservation price (inventory) or s (symmetric)
        # TODO: bid/ask = centre -/+ spread/2; draw fills with fill_prob
        # TODO: update q and cash, append a row to log, then move s
        s += sigma * np.sqrt(dt) * rng.choice([-1, 1])
    return pd.DataFrame(log), cash + q * s
```
