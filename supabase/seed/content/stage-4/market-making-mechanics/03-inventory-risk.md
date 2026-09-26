---
title: "Inventory Risk"
order: 3
est_minutes: 30
---

## Theory

Lesson 2 explained the spread with information alone. Now switch information off and look at the other big cost: **inventory**. A market maker's position is not chosen; it is whatever the customers left behind. This lesson quantifies how much that accidental position can hurt, how the damage grows with size and time, and why that forces a market maker to actively manage its inventory rather than just collect spreads.

### Step 1: Inventory is a side effect of doing the job

Your **inventory** $q$ is your current position: $q = +500$ means you are long 500 shares, $q = -500$ short 500. Each time a customer sells to you, $q$ goes up; each time one buys from you, $q$ goes down. If buyers and sellers arrived in perfectly alternating order, $q$ would hover around zero. They do not. Customer orders arrive randomly, so over any stretch of time you will typically have bought more than you sold, or the reverse.

While you hold $q$ shares, every move in the price hits your PnL. If the mid moves by $\Delta S$, your inventory gains or loses

$$\text{inventory PnL} = q \, \Delta S$$

With $q = 2{,}000$ and a 5-cent drop, that is $-100$, a \$100 loss — the spread income from 20,000 shares at a half-cent each.

### Step 2: How big is the risk? Variance of holding a position

Model the mid as a random walk (Stage 3, Stochastic Processes, "Brownian Motion"): over a time interval $\tau$ its change has mean zero and standard deviation $\sigma\sqrt{\tau}$, where $\sigma$ is the price volatility per unit of time in price units. If you hold a fixed $q$ over that interval:

$$\operatorname{Var}(q\,\Delta S) = q^2 \sigma^2 \tau, \qquad \operatorname{sd}(q\,\Delta S) = |q|\,\sigma\sqrt{\tau}$$

A concrete number. A \$50 stock with 2\% daily volatility has $\sigma = 1.00$ per share per square-root day. A trading day is 390 minutes, so per square-root minute $\sigma = 1/\sqrt{390} \approx 0.0506$. Holding 2,000 shares for 10 minutes:

$$\operatorname{sd} = 2{,}000 \times 0.0506 \times \sqrt{10} \approx 320$$

A standard deviation of about \$320. The spread you earned buying those 2,000 shares at a one-cent half-spread was \$20. One ten-minute holding period carries sixteen times more risk than the revenue that created it.

### Step 3: The two dials — size and holding time

The formula has two levers, and they behave differently:

- **Size enters squared.** Double the inventory and the variance quadruples (standard deviation doubles). Large inventory is disproportionately dangerous.
- **Time enters linearly in variance.** Hold twice as long and the variance doubles (standard deviation grows by $\sqrt{2}$).

So the damage depends on how much you hold *and* how long you hold it. Market makers speak of **holding time** or **inventory half-life**: how long, on average, before a position is worked off. A high-frequency equity market maker might aim for holding times of seconds to minutes; a corporate-bond desk might hold positions for days, which is why bond spreads are far wider than stock spreads.

### Step 4: Random fills make inventory drift like a random walk

If each fill is a buy or sell of one lot $L$ with equal probability, then after $n$ fills the inventory is a random walk with variance $nL^2$. Its typical size is about

$$E|q_n| \approx L\sqrt{\frac{2n}{\pi}}$$

(the mean absolute value of a normal with standard deviation $L\sqrt{n}$). After 390 fills of 100 shares — one fill a minute for a day — that is roughly $100 \times \sqrt{780/\pi} \approx 1{,}576$ shares. Nobody decided to be long 1,500 shares; the random order of customer arrivals did it.

Now combine Steps 2 and 4. If inventory after fill $t$ has variance $tL^2$ and is held for one period with price variance $\sigma^2$, the variance of the whole day's inventory PnL is

$$\operatorname{Var} = \sigma^2 L^2 \sum_{t=1}^{n} t = \sigma^2 L^2 \frac{n(n+1)}{2}$$

![Several simulated inventory paths wandering like random walks, spreading out with the square root of the number of fills](/diagrams/stage-4/market-making-mechanics/03-inventory-random-walk.svg)

### Step 5: The bad news — uncontrolled inventory never diversifies

Spread income grows linearly with the number of fills: $n L h$ for half-spread $h$. The standard deviation above grows like $\sigma L\, n/\sqrt{2}$ — *also* linearly in $n$. Their ratio settles at about

$$\frac{\text{spread income}}{\text{sd of inventory PnL}} \to \frac{\sqrt{2}\,h}{\sigma}$$

That is the killer fact. With uncontrolled inventory, trading more does not make your result more predictable; risk scales exactly as fast as revenue. Compare Lesson 1's promise that tiny margins add up over huge volume: that only works if each chunk of PnL is roughly independent of the next, which requires inventory to be pulled back to zero regularly. If you flatten the position every few fills, each episode's risk is small and independent, and the total standard deviation grows only like $\sqrt{n}$ — the diversification logic from Stage 3 (Portfolio Theory & Risk, "Diversification") applied across time.

### Step 6: What market makers do about it

There are four levers, and the rest of the module develops them:

1. **Skew quotes.** When long, lower both bid and ask so that you are more likely to sell and less likely to buy. This steers inventory back to zero using customer flow, at the cost of some spread. Lesson 4 derives the optimal amount.
2. **Hedge.** Offset the position in a correlated instrument — an index future against a basket of stocks, an ETF against its components, the underlying stock against an option (Lesson 6). If the hedge has correlation $\rho$ with your inventory and you size it optimally (the minimum-variance hedge), the leftover standard deviation shrinks by a factor $\sqrt{1-\rho^2}$. With $\rho = 0.9$, about 44% of the risk remains, not zero. Hedging trades usually cross the spread, which costs money (Lesson 7).
3. **Limit size.** Hard inventory limits: stop quoting on one side when $|q|$ exceeds a threshold.
4. **Widen when risky.** Since risk is $\sigma^2$, a spike in volatility makes the same inventory far more dangerous. Spreads widen and quoted sizes shrink when volatility jumps; that is inventory risk being priced in real time.

A final warning: the random-walk formula understates risk around **jumps** — earnings, news, the overnight gap. Most market makers flatten or heavily hedge inventory before scheduled events and at the close, because $\sigma\sqrt{\tau}$ says nothing about a 10% overnight gap.

## Examples

### Example 1: The size-time trade-off

A desk can either hold 4,000 shares for 5 minutes or 2,000 shares for 20 minutes, with $\sigma = 0.05$ per square-root minute. Variances:

$$4{,}000^2 (0.05)^2 (5) = 200{,}000, \qquad 2{,}000^2 (0.05)^2 (20) = 200{,}000$$

Identical risk (standard deviation about \$447). Halving the size lets you hold four times as long for the same risk. Desks use exactly this arithmetic to set limits that are consistent across fast and slow products.

### Example 2: A day with no inventory control

Simulate 20,000 days. Each minute a customer buys or sells 100 shares at random against quotes one cent either side of mid; the mid moves with standard deviation 0.02 per minute. The market maker never manages inventory.

```python
import numpy as np

rng = np.random.default_rng(11)
n_paths, n_min = 20_000, 390          # one trading day, one fill per minute
lot, half_spread, sigma = 100, 0.01, 0.02   # sigma: mid move std per minute

fills = rng.choice([-1, 1], size=(n_paths, n_min)) * lot   # +lot = we bought
inventory = np.cumsum(fills, axis=1)                         # position after each fill
dS = rng.normal(0, sigma, size=(n_paths, n_min))             # mid move over next minute

spread_pnl = n_min * lot * half_spread                       # same on every path
inventory_pnl = (inventory * dS).sum(axis=1)

theory_var = sigma**2 * lot**2 * n_min * (n_min + 1) / 2
print(f"spread PnL (every path) : {spread_pnl:.2f}")
print(f"inventory PnL std (sim) : {inventory_pnl.std():.2f}")
print(f"inventory PnL std (thy) : {np.sqrt(theory_var):.2f}")
print(f"typical |end inventory| : {np.abs(inventory[:, -1]).mean():.0f} shares")
print(f"P(total PnL < 0)        : {(spread_pnl + inventory_pnl < 0).mean():.3f}")
```

```
spread PnL (every path) : 390.00
inventory PnL std (sim) : 546.22
inventory PnL std (thy) : 552.25
typical |end inventory| : 1566 shares
P(total PnL < 0)        : 0.179
```

The market maker earns a guaranteed \$390 of spread, but inventory noise has a standard deviation of about \$550, and roughly 18% of days lose money *even though no customer has any information*. The simulated standard deviation matches the Step 4 formula, and the typical ending inventory is close to the predicted 1,576 shares.

![Histogram of 20,000 simulated daily PnLs: a steady spread income of 390 dollars swamped by inventory noise, with 18% losing days](/diagrams/stage-4/market-making-mechanics/03-daily-pnl-histogram.svg)

### Example 3: Hedging with a correlated instrument

An ETF market maker is long 10,000 shares of an ETF whose price moves with a daily standard deviation of 0.80 per share. Unhedged daily risk: $10{,}000 \times 0.80 = 8{,}000$. It hedges with an index future whose daily moves have correlation 0.9 with the ETF, sized at the minimum-variance hedge ratio. Residual risk:

$$8{,}000 \times \sqrt{1 - 0.9^2} = 8{,}000 \times \sqrt{0.19} \approx 3{,}487$$

The hedge removed about 56% of the standard deviation, not all of it. The leftover is **basis risk**: the ETF and the future do not move one-for-one.

## Problems

**Problem 1.** A market maker holds 5,000 shares for 25 minutes. The mid has standard deviation 0.03 per square-root minute. What is the standard deviation of its inventory PnL over that period?

**Problem 2.** A desk doubles its typical inventory but halves its typical holding time. By what factor does the variance of its inventory PnL change? The standard deviation?

**Problem 3.** Customer fills of 200 shares arrive as independent coin flips (buy or sell). Estimate the typical absolute inventory after 100 fills if the market maker does nothing to control it.

**Problem 4.** Using Step 5, compute the ratio of spread income to the standard deviation of inventory PnL for Example 2's numbers (half-spread 0.01, $\sigma = 0.02$, 390 fills). What would the ratio be if the day were 10 times longer? What does this tell you?

**Problem 5.** A stock market maker is long 3,000 shares of a stock with daily standard deviation 1.20 per share. It can hedge with a sector ETF correlated 0.6 with the stock. What fraction of the standard deviation does the optimal hedge remove? Is hedging with the ETF worth much here?

## Solutions

**Solution 1.** $\operatorname{sd} = |q|\sigma\sqrt{\tau} = 5{,}000 \times 0.03 \times \sqrt{25} = 5{,}000 \times 0.03 \times 5 = 750$, so \$750.

**Solution 2.** Variance is $q^2\sigma^2\tau$. Doubling $q$ multiplies it by 4; halving $\tau$ multiplies it by 0.5. Net factor: 2. The standard deviation rises by $\sqrt{2} \approx 1.41$. Size matters more than time because it enters squared.

**Solution 3.** $E|q_n| \approx L\sqrt{2n/\pi} = 200\sqrt{200/\pi} \approx 200 \times 7.979 \approx 1{,}596$ shares.

**Solution 4.** Spread income is 390. The standard deviation is $\sigma L \sqrt{n(n+1)/2} = 0.02 \times 100 \times \sqrt{76{,}245} \approx 552.25$. Ratio: $390/552.25 \approx 0.706$. For a day 10 times longer ($n = 3{,}900$), income is 3,900 and the standard deviation is $2\sqrt{3{,}900 \times 3{,}901/2} \approx 5{,}516.1$; ratio $\approx 0.707$. The limit $\sqrt{2}h/\sigma = \sqrt{2}(0.01)/0.02 \approx 0.707$ is already reached. Trading more does not improve the risk-reward at all when inventory is uncontrolled: you must actively bring inventory back to zero (skew, hedge, limit) to let volume diversify the risk away.

**Solution 5.** The remaining fraction is $\sqrt{1 - 0.36} = 0.8$, so the hedge removes only 20% of the standard deviation (unhedged $3{,}000 \times 1.20 = 3{,}600$; hedged about 2,880). Since the hedge itself costs spread and fees, a correlation of 0.6 is often not worth it for short holding periods; skewing quotes in the stock itself may be cheaper. Hedges shine when correlation is very high, such as an ETF against its underlying basket or a future against its underlying index.
