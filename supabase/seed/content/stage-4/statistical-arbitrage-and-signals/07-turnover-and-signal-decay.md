---
title: "Turnover and Signal Decay"
order: 7
est_minutes: 32
---

## Theory

A signal that predicts returns is not yet a strategy that makes money. Every time the signal changes, the portfolio must trade, and trading costs money: the bid-ask spread, market impact and commissions (the Market Microstructure module). Fast signals predict well but change constantly; slow signals barely trade but predict less. This lesson puts numbers on that trade-off: how fast a signal changes, how much trading it causes, and how to decide how often — and how aggressively — to trade it.

### Step 1: Turnover

**Turnover** measures how much of the portfolio you trade per period. With portfolio weights $w_{i,t}$ (as fractions of the gross book, so $\sum_i |w_{i,t}| = 1$):

$$\text{TO}_t = \sum_i \big|w_{i,t} - w_{i,t-1}\big|$$

A turnover of 0.40 per day means you trade 40% of your gross book every day. If your book is \$100M gross, that is \$40M of buying and selling daily.

Conventions differ: some desks report *one-sided* turnover (half this number — just the buys, or just the sells). Always check which one a number uses. We use the two-sided version above, because cost is charged on every dollar traded.

Costs then follow directly: if trading costs $c$ per dollar traded (e.g. 10 basis points, $c = 0.001$), the daily cost drag is $c \times \text{TO}$.

### Step 2: Signal persistence and half-life

Turnover comes from the signal changing. Measure that with the signal's **autocorrelation**: the cross-sectional correlation between today's scores and yesterday's,

$$\rho_1 = \operatorname{corr}_i\big(z_{i,t},\ z_{i,t-1}\big)$$

averaged over dates. Close to 1 means today's ranking looks like yesterday's. If the signal behaves like an AR(1) process — the discrete OU process from Stochastic Processes — its **half-life** is

$$h = \frac{\ln 0.5}{\ln \rho_1}$$

the time for the signal's "memory" to halve. Rough typical values: short-term reversal, a few days; momentum and many analyst-based signals, a few months; value, a year or more.

### Step 3: From autocorrelation to turnover

For a portfolio with weights proportional to a normally distributed z-score, there is a neat result. The change $z_t - z_{t-1}$ is normal with variance $2(1 - \rho_1)$, and the average absolute value of a normal variable is proportional to its standard deviation. Since the gross book is the average absolute weight, the turnover per rebalance is

$$\text{TO} \approx \sqrt{2(1 - \rho)}$$

where $\rho$ is the signal's autocorrelation *between rebalances*. A number: $\rho_1 = 0.933$ (a 10-day half-life) gives $\sqrt{2 \times 0.067} \approx 0.37$ per day. And a signal with $\rho = 0.99$ still turns over about 14% of the book per rebalance: turnover grows like the *square root* of $1 - \rho$, so even very persistent signals trade a lot.

![Daily turnover vs rebalance interval for a 10-day half-life signal, falling from 0.364 daily to 0.061 at 20 days](/diagrams/stage-4/statistical-arbitrage-and-signals/07-turnover-vs-rebalance-interval.svg)

### Step 4: Alpha decay and the cost of waiting

Lesson 5 measured **decay**: how the IC falls when you use a stale signal. Two forces now pull against each other:

- **Trade often**: you always hold positions based on fresh information (high IC), but turnover and costs are high.
- **Trade rarely**: costs fall, but between rebalances your positions reflect an ageing signal whose IC has decayed.

If you rebalance every $H$ days, the signal's autocorrelation between rebalances is $\rho_1^H$, so turnover per rebalance is $\sqrt{2(1 - \rho_1^H)}$ and turnover *per day* is that divided by $H$. Per-day turnover falls roughly like $1/\sqrt{H}$ for small $H$ and like $1/H$ once $H$ is well beyond the half-life. Meanwhile, the average IC over the holding period falls as $H$ grows past the half-life. The best $H$ is usually of the same order as the half-life.

### Step 5: Net alpha and the break-even cost

Put gross alpha and costs on the same basis (per day, on the gross book):

$$\alpha_{\text{net}} = \alpha_{\text{gross}} - c \times \text{TO}$$

The **break-even cost** is the cost level at which net alpha hits zero:

$$c^* = \frac{\alpha_{\text{gross}}}{\text{TO}}$$

A signal earning 8 basis points a day with 40% daily turnover breaks even at $c^* = 8/0.4 = 20$ basis points per dollar traded. If your realistic cost is 10, you keep half your alpha; at 20, nothing. This single ratio — alpha per unit of turnover — is how desks triage signals: fast signals need very cheap execution.

### Step 6: Trading smarter than "rebalance to target"

Rebalancing fully to the new target every day is rarely optimal. Three standard refinements:

- **No-trade bands (buffering).** Only trade a stock if its target weight has moved by more than a threshold. Small changes are mostly noise and cost the same per dollar as big ones.
- **Partial adjustment.** Move only a fraction $\lambda$ of the way to the target each day: $w_t = w_{t-1} + \lambda\,(w^{\text{target}}_t - w_{t-1})$. This smooths the path of positions and cuts turnover, at the cost of lagging the signal. After $n$ days of an unchanged target, you have covered a fraction $1 - (1 - \lambda)^n$ of the distance.
- **Blend fast and slow signals.** A composite (Lesson 6) that mixes a fast signal with slower ones has a longer half-life than the fast signal alone, so the fast signal is traded partly "for free" alongside the slow ones.

The fully rigorous version — optimizing expected alpha minus costs, with alpha decay built in — is a multi-period optimization problem; the Execution Algorithms module covers the cost side in depth. The heuristics above capture most of the benefit.

### Step 7: Capacity

Costs grow with size. Market impact per dollar traded rises as you trade a larger share of a stock's daily volume. So a signal with high turnover not only pays more per dollar of alpha, it also stops working at a smaller fund size. A reversal signal might support tens of millions of dollars; a slow value signal, billions. When desks say a strategy has "limited capacity", they usually mean its turnover is high relative to the liquidity of what it trades.

## Examples

### Example 1: Half-life and turnover of a simulated signal

500 stocks, 1,000 days. Each stock's signal follows an AR(1) with persistence chosen for a 10-day half-life. Weights are proportional to the signal and scaled to a gross book of 1. We then compare rebalancing daily with rebalancing every 5, 10 and 20 days.

```python
import numpy as np

rng = np.random.default_rng(21)
T, N = 1000, 500
phi = 0.5 ** (1 / 10)                     # daily persistence for a 10-day half-life
sig = np.zeros((T, N))
sig[0] = rng.normal(size=N)
for t in range(1, T):
    sig[t] = phi * sig[t-1] + np.sqrt(1 - phi**2) * rng.normal(size=N)

ac1 = np.mean([np.corrcoef(sig[t], sig[t-1])[0, 1] for t in range(1, T)])
half_life = np.log(0.5) / np.log(ac1)
print(f"phi = {phi:.4f}, measured lag-1 autocorr = {ac1:.4f}, half-life = {half_life:.1f} days")

w = sig / np.abs(sig).sum(axis=1, keepdims=True)   # weights prop. to signal, gross = 1
daily_turnover = np.abs(np.diff(w, axis=0)).sum(axis=1).mean()
print(f"avg daily turnover (fraction of gross) = {daily_turnover:.3f}")

for h in [1, 5, 10, 20]:                           # rebalance only every h days
    held = w[::h]
    per_rebal = np.abs(np.diff(held, axis=0)).sum(axis=1).mean()
    print(f"rebalance every {h:>2} days: turnover per rebalance = {per_rebal:.3f}, per day = {per_rebal / h:.3f}")
```

```
phi = 0.9330, measured lag-1 autocorr = 0.9339, half-life = 10.1 days
avg daily turnover (fraction of gross) = 0.364
rebalance every  1 days: turnover per rebalance = 0.364, per day = 0.364
rebalance every  5 days: turnover per rebalance = 0.761, per day = 0.152
rebalance every 10 days: turnover per rebalance = 0.993, per day = 0.099
rebalance every 20 days: turnover per rebalance = 1.215, per day = 0.061
```

Compare with Step 3's formula $\sqrt{2(1 - \phi^H)}$: $H = 1$ gives 0.366; $H = 5$ gives $\sqrt{2(1 - 0.707)} \approx 0.765$; $H = 10$ gives $\sqrt{2 \times 0.5} = 1.0$; $H = 20$ gives $\sqrt{2 \times 0.75} \approx 1.22$. The simulation matches. Rebalancing weekly instead of daily cuts per-day turnover — and so costs — by 58%, while the positions are at most 4 days stale on a signal with a 10-day half-life. That is usually a good deal.

### Example 2: Fast signal vs slow signal after costs

| | Fast (reversal-like) | Slow (value-like) |
|---|---|---|
| Gross alpha per day | 8 bp | 3 bp |
| Daily turnover | 40% | 5% |
| Cost at 10 bp | $0.4 \times 10 = 4$ bp | $0.05 \times 10 = 0.5$ bp |
| Net alpha per day | 4 bp | 2.5 bp |
| Break-even cost | 20 bp | 60 bp |

At 10 basis points of cost, the fast signal still wins: 4 vs 2.5 basis points a day, roughly 10.1% vs 6.3% a year (×252). At 20 basis points — a larger fund, or less liquid stocks — the fast signal nets zero while the slow one still makes 2 basis points a day. Same signals, different winner, depending only on execution cost. This is why a strategy's best signal mix depends on its size.

![Net alpha vs trading cost: the fast signal breaks even at 20 bp and the slow one at 60 bp, crossing at 14.3 bp](/diagrams/stage-4/statistical-arbitrage-and-signals/07-net-alpha-vs-cost.svg)

### Example 3: Partial adjustment

A stock's target weight jumps from 0 to 1% and then stays there. With $\lambda = 0.3$, the held weight goes 0.30%, 0.51%, 0.657%, … — after $n$ days it is $1 - 0.7^n$ of the target. Half the distance is covered when $0.7^n = 0.5$, i.e. $n = \ln 0.5/\ln 0.7 \approx 1.94$ days. If instead the target flips back to 0 after one day (a noisy blip), the stock only ever reached 0.3% rather than 1%, so the round trip cost 30% as much. Partial adjustment automatically trades noise less than persistent signal changes.

## Problems

**Problem 1.** A signal has a daily lag-1 autocorrelation of 0.97. What is its half-life?

**Problem 2.** For the signal in Problem 1 (weights proportional to z-score), estimate the turnover per rebalance and per day for daily rebalancing and for rebalancing every 5 days.

**Problem 3.** A signal earns gross alpha of 6 basis points per day on the gross book with 30% daily turnover. What is its break-even cost? What is the net alpha per day at a cost of 12 basis points?

**Problem 4.** A strategy earns 15% a year gross, with annual turnover of 25 times the gross book. Compute the net annual return at a cost of 10 basis points per dollar traded, and at 40 basis points.

**Problem 5.** With partial adjustment at $\lambda = 0.2$ and a target that stays fixed, what fraction of the distance to the target is covered after 5 days?

**Problem 6.** A signal's IC half-life is 2 days, but your fund's size means you can only rebalance weekly without excessive market impact. Explain what happens to the signal's usefulness, and suggest two ways to still extract value from it.

## Solutions

**Solution 1.** $h = \ln 0.5/\ln 0.97 = -0.6931/-0.03046 \approx 22.8$ days.

**Solution 2.** Daily: $\sqrt{2(1 - 0.97)} = \sqrt{0.06} \approx 0.245$ per day. Every 5 days: $\rho = 0.97^5 \approx 0.8587$, turnover per rebalance $\sqrt{2 \times 0.1413} = \sqrt{0.2825} \approx 0.532$, per day $0.532/5 \approx 0.106$. Weekly rebalancing cuts daily turnover by about 57%.

**Solution 3.** Break-even $c^* = 6/0.30 = 20$ basis points. At 12 basis points, cost is $0.30 \times 12 = 3.6$ basis points a day, so net alpha is $6 - 3.6 = 2.4$ basis points a day.

**Solution 4.** Annual cost $= 25 \times c$. At 10 basis points ($0.001$): $25 \times 0.001 = 0.025$, i.e. 2.5% a year, so net is $15\% - 2.5\% = 12.5\%$. At 40 basis points: $25 \times 0.004 = 0.10$, i.e. 10% a year, so net is 5%. Quadrupling costs cuts the net return by 60% (from 12.5% to 5%).

**Solution 5.** $1 - (1 - 0.2)^5 = 1 - 0.8^5 = 1 - 0.32768 \approx 0.672$, so about 67% of the distance.

**Solution 6.** With a 2-day half-life, by the time a weekly rebalance happens the signal has typically lost most of its information: after 5 days its IC is about $0.5^{5/2} \approx 0.18$ of its initial value, and averaged over the holding week the positions reflect stale information. Most of the signal's alpha is gone before you can act on it. Ways to still use it: (1) blend it into a composite with slower signals so it tilts which trades you make at each rebalance rather than driving its own trades, and use it to *time* trades you were going to make anyway (e.g. delay buying a stock the fast signal says will dip); (2) use it in execution — when working large orders from slower signals over several days, trade more aggressively when the fast signal agrees and less when it disagrees. Both extract value without paying for the signal's own turnover.
