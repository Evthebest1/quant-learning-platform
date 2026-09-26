---
title: "Market Impact Models: Temporary, Permanent, and the Square-Root Law"
order: 5
est_minutes: 32
---

## Theory

Every lesson so far has used market impact as an input: Lesson 1 counted it as a cost, Lesson 4 assumed it was linear in the trading rate. This lesson opens the box. How much does a large order actually move the price? Does the move go away afterwards? How do desks estimate it from data? The answers are some of the most robust empirical facts in finance, and they feed directly into pre-trade cost estimates and strategy capacity.

### Step 1: What we are measuring

A large order worked over time as many child orders is called a **metaorder** (the parent order from Lesson 2, seen from the market's point of view). Its **impact** is the price move it causes, measured from the arrival price in the direction of the trade:

$$I = s \cdot \frac{P_{\text{after}} - P_{\text{arrival}}}{P_{\text{arrival}}}$$

with $s = +1$ for a buy and $-1$ for a sell, so positive impact means the price moved against you. Impact is usually quoted in bps.

The difficulty is that the price moves for many reasons besides your order. Impact is a *signal buried in noise*, and that shapes everything about how it is estimated (Step 6).

### Step 2: Temporary versus permanent impact

Picture the mid-price during and after a large buy metaorder. It rises while you are buying, peaks roughly when you finish, and then partially falls back over the following minutes to hours. That picture has two parts:

- **Temporary impact**: the part that reverts. It comes from consuming liquidity. You ate through the resting sell orders; after you stop, market makers and other sellers replenish the book, and the price relaxes. It is a cost of *demanding immediacy*.
- **Permanent impact**: the part that stays. Other traders see persistent buying and infer that someone may know something. They revise their view of fair value upward. It is an *information* effect.

A number: a buy metaorder pushes the price up 40 bps by the time it finishes. An hour later the price has settled 25 bps above arrival. Then about 25 bps was permanent and about 15 bps was temporary. Empirical studies commonly find that a substantial fraction of peak impact remains long after the metaorder ends, often in the region of half to two-thirds, though it varies widely with the stock and with how informed the trader actually was.

The Almgren-Chriss model (Lesson 4) used exactly this split: temporary impact $\eta v$, depending on the trading *rate*, and permanent impact $\gamma$ per share, depending on the total *quantity*.

![Price path during and after a buy: impact peaks at 40 bps when buying ends, then reverts to a permanent 25 bps](/diagrams/stage-4/execution-algorithms/05-temporary-vs-permanent.svg)

### Step 3: Linear models and why they are only a start

The simplest assumption is linear: impact proportional to size. Kyle's classic model of informed trading (a market maker facing traders who may be informed) produces exactly this, with a coefficient often called **Kyle's lambda**, the price move per share of net order flow. Linear permanent impact also has a nice theoretical property: it rules out "round-trip" arbitrage where you buy and sell in a clever pattern to push the price and profit from your own impact.

But when researchers measured real metaorders across many markets, they found that impact is *not* linear in size.

### Step 4: The square-root law

The most consistent finding in the empirical impact literature is the **square-root law**. The peak impact of a metaorder of $Q$ shares is approximately

$$I(Q) \approx Y \, \sigma_d \sqrt{\frac{Q}{V_d}}$$

where $\sigma_d$ is the stock's daily volatility, $V_d$ its average daily volume (ADV), and $Y$ a coefficient of order 1 (typically somewhere around 0.5 to 1, calibrated per market and per desk).

Build intuition with numbers, taking $\sigma_d = 2\%$ and $Y = 0.8$:

- An order of 1% of ADV: $0.8 \times 0.02 \times \sqrt{0.01} = 0.0016$, or 16 bps.
- An order of 4% of ADV: four times larger, but $\sqrt 4 = 2$, so 32 bps — only double.

Four things to notice:

1. **Concave.** Impact per share grows like the square root of size, so the first shares are relatively expensive and later ones less so per share. But the *total* cost is impact times quantity, which grows like $Q^{3/2}$. A 10 times larger order costs about $10^{1.5} \approx 32$ times as much in total.
2. **Scale-free.** What matters is $Q/V_d$, the order as a fraction of normal volume, not the raw number of shares. 100,000 shares is huge in one stock and invisible in another.
3. **Proportional to volatility.** A stock that normally moves 3% a day will move three times more from the same relative order than a stock that moves 1%.
4. **Weak dependence on speed.** To a first approximation, the peak impact depends on the total size, not much on how fast it was executed (within typical execution horizons). This is surprising, and it is one reason why linear-in-rate models like the basic Almgren-Chriss setup are an approximation.

![Square-root impact vs a linear model: 4 times the order size only doubles impact, from 16 to 32 bps](/diagrams/stage-4/execution-algorithms/05-square-root-law.svg)

### Step 5: From peak impact to average cost

The square-root law describes where the price is at the *end* of the metaorder. You didn't buy every share at that peak: early shares were bought when impact was still small. If the price path grows like the square root of shares executed so far, the average price paid is

$$\frac{1}{Q}\int_0^Q Y \sigma_d \sqrt{\frac{q}{V_d}} \, dq = \frac{2}{3} \, Y \sigma_d \sqrt{\frac{Q}{V_d}}$$

So the average execution cost from impact is roughly two-thirds of the peak impact. Many desks skip this step and calibrate $Y$ directly to average cost; that works as long as you are consistent about which one your coefficient means.

### Step 6: Estimating impact from your own trades

A desk estimates impact by collecting thousands of its own metaorders, each with size, the stock's ADV and volatility, and the price move from arrival to completion. It then fits a model like $I = Y \sigma_d (Q/V_d)^\delta$ and checks whether the exponent $\delta$ comes out near 0.5.

Three practical difficulties:

- **Noise dominates.** For a single order, the unrelated price move over a few hours is often several times bigger than the impact. You need many orders, and $R^2$ values are low even when the model is right.
- **Alpha contamination.** You trade because you expect the price to move in your favour. If your signals work, the price would have moved your way *anyway*, and you'll mistake that for impact (overestimating it). If you trade contrarian, the reverse happens. Careful desks control for the signal, or use orders whose timing was not driven by short-term predictions (for example, index rebalances).
- **Selection bias.** Orders that were cancelled when the price ran away drop out of the data, and those are precisely the ones with large moves.

### Step 7: Decay and transient impact

Temporary impact doesn't vanish instantly; it decays over time. **Propagator** models (sometimes called transient impact models) write the price as the sum of the impacts of all past trades, each fading with a decay kernel $G$:

$$P_t = P_0 + \sum_{s < t} G(t - s)\, f(v_s) + \text{noise}$$

where $f(v_s)$ is the immediate impact of trading at time $s$. With exponential decay (as in the Obizhaeva-Wang model of a limit order book that refills at a steady rate), the impact of a trade halves every fixed time interval. Empirically, decay is often slower, closer to a power law.

The practical consequence: if you trade again before the last trade's impact has decayed, the new trade starts from a worse price. Spreading child orders out gives the book time to refill. This is the microscopic reason that fast trading is expensive and the justification for the time slicing in TWAP, VWAP and POV.

### Step 8: How the desk uses all this

The impact model is the core of the pre-trade cost estimate (Lesson 7): given a proposed order, it predicts the cost in bps, which then feeds algorithm choice and urgency (Lesson 4). Portfolio managers use the same model to decide position sizes and to estimate **strategy capacity** — the size beyond which the $Q^{3/2}$ total cost eats all the alpha (Lesson 1, Problem 5).

## Examples

### Example 1: The square-root law in a table

```python
import numpy as np

sigma_d = 0.02          # daily volatility (2%)
Y = 0.8                 # impact coefficient (order 1, calibrated per market)

def sqrt_impact_bps(q_over_adv):
    return 1e4 * Y * sigma_d * np.sqrt(q_over_adv)

for frac in [0.001, 0.01, 0.05, 0.10, 0.25]:
    print(f"order = {frac:>5.1%} of ADV -> impact {sqrt_impact_bps(frac):6.1f} bps")
```

```
order =  0.1% of ADV -> impact    5.1 bps
order =  1.0% of ADV -> impact   16.0 bps
order =  5.0% of ADV -> impact   35.8 bps
order = 10.0% of ADV -> impact   50.6 bps
order = 25.0% of ADV -> impact   80.0 bps
```

Going from 0.1% to 10% of ADV multiplies the order by 100 but the impact by only 10. In total dollar cost, though, the 10% order costs $100 \times 10 = 1{,}000$ times more.

### Example 2: A pre-trade estimate in dollars

A fund wants to buy 500,000 shares of a \$40 stock with ADV of 5,000,000 and daily volatility 1.5\%, and the desk uses $Y = 1$. Peak impact:

$$I = 1 \times 0.015 \times \sqrt{0.1} \approx 0.004743 \approx 47.4 \text{ bps}$$

Average impact cost is about two-thirds of that, $\approx 31.6$ bps. On a notional of 20,000,000 dollars, the expected impact cost is about $0.0031623 \times 20{,}000{,}000 \approx 63{,}246$ dollars, before spread and fees.

### Example 3: Recovering the law from noisy data

We simulate 3,000 metaorders whose true impact follows the square-root law with $Y = 0.8$, add realistic price noise (0.4% standard deviation per order, much bigger than the impact of a 1% order, which is 0.16% for a 2% volatility stock), and try to estimate $Y$ and the exponent $\delta$.

```python
import numpy as np

rng = np.random.default_rng(11)
n = 3000
frac = 10 ** rng.uniform(-3, -0.7, n)          # order sizes: 0.1% to 20% of ADV
sigma_d = rng.uniform(0.01, 0.03, n)           # each stock's daily vol
impact = 0.8 * sigma_d * np.sqrt(frac)         # true model: Y = 0.8, delta = 0.5
measured = impact + rng.normal(0, 0.004, n)    # plus everything else the price did

# Grid over delta; for each, the best Y is a no-intercept least-squares slope
best = None
for delta in np.arange(0.20, 0.81, 0.01):
    z = sigma_d * frac**delta
    Y = z @ measured / (z @ z)
    sse = np.sum((measured - Y * z) ** 2)
    if best is None or sse < best[0]:
        best = (sse, delta, Y)
print(f"estimated delta = {best[1]:.2f}, Y = {best[2]:.2f}")
print(f"R^2 = {1 - best[0] / np.sum((measured - measured.mean())**2):.2f}")
```

```
estimated delta = 0.53, Y = 0.89
R^2 = 0.22
```

Even with 3,000 orders and a perfectly specified model, the estimates are off (0.53 instead of 0.5, 0.89 instead of 0.8) and the model explains only 22% of the variance. Real data also has alpha contamination and selection bias on top. This is why impact estimates come with wide error bars, and why desks pool data across many stocks by normalizing with $\sigma_d$ and ADV — exactly what the square-root law's scale-free form allows.

## Problems

**Problem 1.** A stock has daily volatility 2.5%. Using $Y = 0.7$, estimate the peak impact of an order for 4% of ADV.

**Problem 2.** Under the square-root law, by what factor does the impact *per share* change when an order is doubled? By what factor does the *total* impact cost change?

**Problem 3.** You must buy 200,000 shares. Stock A has ADV 10,000,000 and daily volatility 1%. Stock B has ADV 1,000,000 and daily volatility 3%. Using $Y = 1$, compute the peak impact in each and the ratio.

**Problem 4.** A buy metaorder ends with peak impact of 40 bps. Assume 60% of the peak is permanent and the temporary part decays exponentially with a half-life of 20 minutes. What is the remaining impact one hour after the order finishes?

**Problem 5.** A quant regresses the price move during each of their orders on order size and finds a large impact coefficient. Their orders are driven by a momentum signal that correctly predicts short-term moves. Is the estimate likely too high or too low? Why?

**Problem 6.** Show that if the price path during execution is $I(q) = c\sqrt{q}$ after $q$ shares, the average impact paid over an order of $Q$ shares is two-thirds of the final impact $I(Q)$.

## Solutions

**Solution 1.** $I = 0.7 \times 0.025 \times \sqrt{0.04} = 0.7 \times 0.025 \times 0.2 = 0.0035$, i.e. 35 bps.

**Solution 2.** Per-share impact scales with $\sqrt Q$, so doubling multiplies it by $\sqrt 2 \approx 1.41$. Total cost is impact times quantity, scaling with $Q^{3/2}$: doubling multiplies it by $2^{1.5} \approx 2.83$.

**Solution 3.** A: $Q/V_d = 0.02$, so $I = 0.01 \times \sqrt{0.02} \approx 0.001414$, about 14.1 bps. B: $Q/V_d = 0.2$, so $I = 0.03 \times \sqrt{0.2} \approx 0.013416$, about 134.2 bps. Ratio about 9.5: three times the volatility times $\sqrt{10} \approx 3.16$ from the ten-times-smaller ADV. The same share count is a completely different trade in the two stocks.

**Solution 4.** Permanent: $0.6 \times 40 = 24$ bps. Temporary: 16 bps, which after 60 minutes (three half-lives) is $16 \times (1/2)^3 = 2$ bps. Total: 26 bps.

**Solution 5.** Too high. The momentum signal means the price tends to keep moving in the trade's direction whether or not the quant trades. The regression attributes that predicted move to the order, because larger orders are often placed on stronger signals. The measured "impact" is part impact, part alpha. The fix is to control for the signal's forecast in the regression, or to estimate impact on trades whose timing and size are unrelated to short-term predictions.

**Solution 6.** Average impact $= \frac1Q \int_0^Q c\sqrt q \, dq = \frac1Q \cdot c \cdot \frac23 Q^{3/2} = \frac23 c \sqrt Q = \frac23 I(Q)$.
