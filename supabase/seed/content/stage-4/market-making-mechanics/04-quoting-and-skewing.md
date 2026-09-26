---
title: "Quoting and Skewing: The Avellaneda–Stoikov Model"
order: 4
est_minutes: 35
---

## Theory

Lesson 3 ended with a list of ways to control inventory. The first and cheapest is **skewing**: moving your quotes so that customer flow itself pulls your position back to zero. This lesson answers the two questions every quoting engine must answer continuously — *where* to centre the quotes, and *how wide* to make them — using the Avellaneda–Stoikov model (2008), the standard starting point for quantitative market making. We build it intuition-first; the full derivation uses stochastic control and is not needed to use the results.

### Step 1: Your price is not the market's price

Suppose the mid is 100 and you are long 3 units you did not want. Ask yourself: at what price would you be *indifferent* between holding them and not? Less than 100. Holding inventory is risky (Lesson 3), and a risk-averse trader values a risky position below its expected value. You would happily sell slightly below 100 to get rid of it.

That personal valuation is the **reservation price**, $r$. When you are flat, $r$ equals the mid. When you are long, $r$ is below the mid; when short, above. The idea is simple but powerful: **centre your quotes on your reservation price, not on the mid.** Then when you are long, both your bid and ask sit lower. Your low ask attracts buyers (you sell inventory), your low bid repels sellers (you buy less). Inventory drifts back to zero on its own.

### Step 2: How far below the mid? The reservation price formula

How much you shade depends on how much risk the inventory carries. From Lesson 3, holding $q$ units for a remaining time $\tau$ with price volatility $\sigma$ has variance $q^2\sigma^2\tau$. A trader with **risk aversion** $\gamma$ (how much expected PnL they would give up per unit of variance) penalises that variance. Working out the indifference price gives

$$r = s - q\,\gamma\,\sigma^2\,\tau$$

where $s$ is the mid and $\tau = T - t$ is the time left until the end of the trading horizon $T$ (say, the close).

Read it term by term:

- **$q$**: the more you hold, the more you shade. Linear in inventory.
- **$\gamma$**: a more risk-averse desk shades harder.
- **$\sigma^2$**: in volatile markets the same position is scarier, so shade more.
- **$\tau$**: early in the day you have a long time in which inventory can hurt you, so shade more; near the close there is less time left.

Numbers: $s = 100$, $q = 3$, $\gamma = 0.1$, $\sigma = 2$ (per unit time), $\tau = 1$. Then $\gamma\sigma^2\tau = 0.1 \times 4 \times 1 = 0.4$ and

$$r = 100 - 3 \times 0.4 = 98.8$$

Each unit of inventory moves your centre by 0.4.

### Step 3: How wide? Modelling how often you get filled

Width is a trade-off. Quote far from the mid and each fill earns a lot, but fills are rare. Quote close and you get filled constantly for a small amount each. To optimise, we need a model of fill frequency.

Let $\delta$ be the distance of your quote from the mid. Assume market orders reach your quote at a rate

$$\lambda(\delta) = A\,e^{-k\delta}$$

$A$ is the rate you would get quoting right at the mid, and $k$ measures how fast fills die off as you move away. With $A = 140$ and $k = 1.5$, quoting 0.85 away gives $\lambda \approx 140 \times e^{-1.275} \approx 39$ fills per unit time, while quoting 0.2 further out cuts the rate by a factor $e^{-0.3} \approx 0.74$. On a desk, $A$ and $k$ are estimated from your own historical fill data: bucket quotes by distance from mid and count fills per second in each bucket.

### Step 4: The optimal spread

Maximising expected utility with these fill rates gives a total spread (ask minus bid) of

$$\delta^a + \delta^b = \gamma\,\sigma^2\,\tau + \frac{2}{\gamma}\ln\!\left(1 + \frac{\gamma}{k}\right)$$

Two pieces, two stories:

- **$\gamma\sigma^2\tau$ — the risk piece.** Every fill creates inventory, and inventory is risky, so you charge for it. More volatility or more time left means wider quotes.
- **$\frac{2}{\gamma}\ln(1 + \gamma/k)$ — the competition piece.** This depends on $k$, how sensitive fills are to price. If the order flow is very price-sensitive (large $k$, lots of competition), this term is small: you must quote tight or get nothing. As $\gamma \to 0$ it tends to $2/k$, the spread a risk-neutral market maker would choose purely to maximise expected spread income.

With $\gamma = 0.1$, $\sigma = 2$, $\tau = 1$, $k = 1.5$:

$$0.4 + 20\ln(1.0667) \approx 0.4 + 1.2908 = 1.6908$$

so each side sits about 0.8454 from the reservation price.

### Step 5: Put it together — the quotes

The quotes are symmetric around the reservation price, not the mid:

$$\text{bid} = r - \tfrac{1}{2}(\delta^a + \delta^b), \qquad \text{ask} = r + \tfrac{1}{2}(\delta^a + \delta^b)$$

With $q = 3$ and $r = 98.8$: bid $\approx 97.955$, ask $\approx 99.645$. The mid is 100, so the ask is *below* the mid. The market maker is so keen to shed inventory that it offers to sell for less than the current fair price. That looks strange but is rational: it is paying a little now to remove a risk that would, in expectation, cost more.

The distance of the midpoint of your quotes from the market mid is called the **skew**. Here the skew is $r - s = -1.2$. Real quoting engines often simplify the model to exactly this: a base half-spread, plus a skew of so many ticks per unit of inventory.

![Bid and ask centred on the reservation price: shifted up when short, symmetric around the mid when flat, shifted down when long](/diagrams/stage-4/market-making-mechanics/04-quotes-vs-inventory.svg)

### Step 6: What the model gets right and what it leaves out

In simulation (Example 2), skewing cuts the spread of outcomes roughly in half at the cost of a small drop in average PnL — a much better risk-adjusted result. That qualitative result survives in every more realistic version.

What it leaves out, and what desks add:

- **Adverse selection.** Fills here carry no information. Real quoting engines also shift quotes in response to order-flow signals (Lesson 5).
- **The $\tau$ term.** Taken literally, skew vanishes at the close. Most practitioners replace $\tau$ with a fixed horizon (how long it typically takes to work off inventory), which also matches infinite-horizon versions of the model.
- **Tick size and queues.** Prices come in discrete ticks and fills depend on queue position (Lesson 8), not only distance from mid.
- **Inventory limits.** Beyond a hard limit, desks stop quoting the side that adds risk.

Treat Avellaneda–Stoikov as the grammar of quoting: centre on a risk-adjusted price, and set the width by trading off fill rate against risk. Every production model is a richer sentence in that grammar.

## Examples

### Example 1: Short inventory

Same parameters as the Theory ($\gamma = 0.1$, $\sigma = 2$, $\tau = 1$, $k = 1.5$, mid 100) but you are short 2 units: $q = -2$. Then $r = 100 + 2 \times 0.4 = 100.8$, and with the same half-width 0.8454, bid $\approx 99.955$ and ask $\approx 101.645$. Your bid is now close to the mid (you want to buy back), your ask is far above it (you do not want to sell more).

### Example 2: Symmetric versus skewed quoting, simulated

Both strategies use the optimal width from Step 4. The symmetric strategy centres on the mid; the skewed one centres on the reservation price. The mid follows a random walk; fills arrive with probability $\lambda(\delta)\,dt$ each step.

```python
import numpy as np

S0, T, sigma, dt = 100.0, 1.0, 2.0, 0.005
gamma, k, A = 0.1, 1.5, 140.0
n_steps, n_paths = int(T / dt), 1000

def run(skew, seed=1):
    rng = np.random.default_rng(seed)
    pnl, q_end = np.zeros(n_paths), np.zeros(n_paths)
    for i in range(n_paths):
        S, q, cash = S0, 0, 0.0
        for n in range(n_steps):
            tau = T - n * dt
            half = 0.5 * gamma * sigma**2 * tau + np.log(1 + gamma / k) / gamma
            r = S - q * gamma * sigma**2 * tau if skew else S   # reservation price
            bid, ask = r - half, r + half
            if rng.random() < A * np.exp(-k * (S - bid)) * dt:  # our bid is hit
                q += 1; cash -= bid
            if rng.random() < A * np.exp(-k * (ask - S)) * dt:  # our ask is lifted
                q -= 1; cash += ask
            S += sigma * np.sqrt(dt) * rng.choice([-1, 1])
        pnl[i], q_end[i] = cash + q * S, q
    return pnl, q_end

for name, skew in [("symmetric", False), ("skewed   ", True)]:
    pnl, q = run(skew)
    print(f"{name}  mean PnL={pnl.mean():6.2f}  std PnL={pnl.std():5.2f}  std final q={q.std():.2f}")
```

```
symmetric  mean PnL= 68.35  std PnL=13.21  std final q=8.51
skewed     mean PnL= 64.95  std PnL= 6.67  std final q=3.01
```

Skewing gives up about 5% of mean PnL but halves its standard deviation, and the ending inventory is much tighter around zero. Mean divided by standard deviation goes from about 5.2 to about 9.7. A desk that sizes by risk can run the skewed strategy nearly twice as large for the same risk budget, which more than makes up for the lower mean.

![Overlaid PnL histograms: skewed quoting gives up a little mean for about half the standard deviation of symmetric quoting](/diagrams/stage-4/market-making-mechanics/04-skew-pnl-distribution.svg)

### Example 3: Reading a skew parameter

A quoting engine uses the simplified rule: half-spread 2 ticks, skew 0.5 ticks per 1,000 shares of inventory, against inventory. The mid is 25.000 with a tick of 0.01. Inventory is long 4,000 shares. The skew is $-0.5 \times 4 = -2$ ticks, so the quote centre is 24.98. Quotes: bid 24.96, ask 25.00. The ask sits right at the mid; the engine is effectively offering to sell at fair value to get flat.

## Problems

**Problem 1.** Mid 50, inventory $q = -2$, $\gamma = 0.05$, $\sigma = 1$, $\tau = 0.5$, $k = 2$. Compute the reservation price, the optimal total spread, and the bid and ask.

**Problem 2.** Show that as $\gamma \to 0$ the Avellaneda–Stoikov quotes become symmetric around the mid with half-spread $1/k$. Interpret.

**Problem 3.** With $k = 1.5$, by what percentage does your fill rate on one side fall if you move that quote 0.2 further from the mid?

**Problem 4.** In Example 2, compute mean PnL divided by standard deviation of PnL for both strategies. If a risk manager caps the standard deviation of daily PnL at 20, how many independent copies of each strategy could the desk run, and what total mean PnL would each achieve?

**Problem 5.** In the finite-horizon model the skew per unit of inventory, $\gamma\sigma^2\tau$, goes to zero at the close. Explain why that happens inside the model, and why it is a poor rule for a real desk that must carry any leftover inventory overnight.

## Solutions

**Solution 1.** $\gamma\sigma^2\tau = 0.05 \times 1 \times 0.5 = 0.025$. Reservation price: $r = 50 - (-2)(0.025) = 50.05$. Spread: $0.025 + \frac{2}{0.05}\ln(1 + 0.05/2) = 0.025 + 40\ln(1.025) \approx 0.025 + 0.9877 = 1.0127$. Half-spread $\approx 0.5064$. Bid $\approx 50.05 - 0.5064 = 49.5436$, ask $\approx 50.5564$. Being short, the quotes are shifted up to encourage buying back.

**Solution 2.** The reservation price shift $q\gamma\sigma^2\tau \to 0$, so $r \to s$ and quotes centre on the mid. The spread's risk term $\gamma\sigma^2\tau \to 0$, and $\frac{2}{\gamma}\ln(1 + \gamma/k) \to \frac{2}{\gamma}\cdot\frac{\gamma}{k} = \frac{2}{k}$ using $\ln(1+x) \approx x$ for small $x$. So each side sits $1/k$ from the mid. A risk-neutral market maker ignores inventory entirely and just maximises expected spread per unit time: $\delta \cdot Ae^{-k\delta}$ is maximised at $\delta = 1/k$.

**Solution 3.** The rate is multiplied by $e^{-k \times 0.2} = e^{-0.3} \approx 0.741$, a drop of about 25.9%.

**Solution 4.** Symmetric: $68.35/13.21 \approx 5.17$. Skewed: $64.95/6.67 \approx 9.74$. Independent copies add variance, so $m$ copies have standard deviation $\sqrt{m}$ times one copy. Symmetric: $13.21\sqrt{m} \le 20$ gives $m \le 2.29$, so 2 copies, mean $2 \times 68.35 = 136.70$. Skewed: $6.67\sqrt{m} \le 20$ gives $m \le 8.99$, so 8 copies, mean $8 \times 64.95 = 519.60$. Under a risk budget the skewed strategy earns almost four times as much.

**Solution 5.** In the model, all inventory is marked at the mid at time $T$ with no further risk or cost, so with no time left there is nothing to fear and no reason to shade. Reality is the opposite: inventory held past the close is exposed to an overnight gap (Lesson 3, Step 6), and liquidating it at the close costs spread and impact. A real desk usually wants *more* aggressive skew into the close, which is why practitioners replace $\tau$ with a fixed horizon or add an explicit end-of-day inventory penalty.
