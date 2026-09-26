---
title: "Poisson Processes and Jumps"
order: 8
est_minutes: 30
---

## Theory

Every process so far — Brownian motion, GBM, OU — has continuous paths: prices glide, they never leap. Real markets leap. A stock can gap 15% overnight on earnings, a currency can move 20% in minutes when a central bank abandons a peg, and on 19 October 1987 the S&P 500 fell about 20% in a single day — under GBM with typical volatility, a move of more than 20 standard deviations that should essentially never happen. To model sudden events we need a second building block alongside Brownian motion: the **Poisson process**, which counts random events that arrive at unpredictable moments.

### Step 1: Counting events

A **counting process** $N_t$ records how many events have happened by time $t$. It starts at $N_0 = 0$, only takes whole-number values, and only ever steps *up* by 1. Examples: the number of trades in a stock since the open, the number of defaults in a loan book this year, the number of market-moving news shocks this quarter. Its path is a staircase — flat, then a jump of 1, flat again.

### Step 2: The Poisson process — events that arrive "at random"

The Poisson process formalizes "events arrive independently at a constant average rate." It has one parameter, the **intensity** (or rate) $\lambda$, meaning the average number of events per unit time. Its defining properties mirror Brownian motion's:

1. $N_0 = 0$.
2. **Independent increments:** counts in non-overlapping time intervals are independent.
3. **Rare, single events:** in a tiny interval $dt$, the probability of one event is about $\lambda\,dt$, and the probability of two or more is negligible.

If a stock has on average 3 major news-driven jumps per year, then $\lambda = 3$, and on any given trading day the chance of a jump is about $3/252 \approx 0.012$.

### Step 3: How many events in a period? The Poisson distribution

From those properties it follows that the number of events in a period of length $t$ has a **Poisson distribution** with mean $\lambda t$:

$$P(N_t = k) = e^{-\lambda t}\,\frac{(\lambda t)^k}{k!}, \qquad k = 0, 1, 2, \dots$$

Let's compute with $\lambda = 3$ jumps per year over $t = 1$ year (so $\lambda t = 3$):

- $P(N = 0) = e^{-3} \approx 0.0498$ — about a 5% chance of a jump-free year.
- $P(N = 1) = 3e^{-3} \approx 0.1494$.
- $P(N = 2) = \tfrac{9}{2}e^{-3} \approx 0.2240$.

A striking fact: both the mean *and* the variance of a Poisson count equal $\lambda t$. If you observe counts whose variance is much larger than their mean (common with trades, which cluster), the constant-rate Poisson model is too simple — a clue that the intensity itself varies.

### Step 4: How long until the next event? The exponential waiting time

Flip the question: instead of "how many events by time $t$," ask "how long until the next one?" The waiting time $\tau$ exceeds $t$ exactly when there are zero events in $[0, t]$:

$$P(\tau > t) = P(N_t = 0) = e^{-\lambda t}.$$

That's the **exponential distribution** with mean $1/\lambda$. If market orders arrive at $\lambda = 12$ per minute, the average gap between orders is $1/12$ minute = 5 seconds, and the probability of waiting more than 10 seconds ($t = 1/6$ minute) is $e^{-2} \approx 0.135$.

The exponential distribution is **memoryless**: if you've already waited 10 seconds, the chance of waiting 5 more is the same as the chance of waiting 5 seconds from scratch. The process has no sense of being "due" for an event. It's the jump-world version of the Markov property from Lesson 2.

### Step 5: Jumps of random size — the compound Poisson process

Counting events isn't enough; we care how big each jump is. Let each event bring a random jump $Y_i$ (for a stock, a log return like $-0.10$ for a 10% gap down), independent of everything else. The total jump contribution by time $t$ is

$$J_t = \sum_{i=1}^{N_t} Y_i,$$

a **compound Poisson process**. Its mean and variance follow from conditioning on how many jumps occurred:

$$E[J_t] = \lambda t\,E[Y], \qquad \text{Var}(J_t) = \lambda t\,E[Y^2].$$

With $\lambda = 3$ and every jump exactly $Y = -0.05$: expected total jump $3 \times (-0.05) = -0.15$ per year, variance $3 \times 0.0025 = 0.0075$.

### Step 6: Jump-diffusion — Brownian motion plus jumps

Robert Merton's **jump-diffusion** model (1976) combines both building blocks. The log return of the stock over time $T$ is

$$\ln\frac{S_T}{S_0} = (\text{drift})\,T + \sigma W_T + \sum_{i=1}^{N_T} Y_i,$$

with $N_T$ Poisson with rate $\lambda$ and jump sizes $Y_i \sim \mathcal{N}(\mu_J, \delta^2)$. So: GBM's continuous wiggle, plus occasional sudden gaps.

![Two price paths built from the same Brownian noise: a pure-diffusion path stays smooth, while the diffusion-plus-jump path is identical until a sudden vertical gap down, then runs parallel below it](/diagrams/stage-3/stochastic-processes/08-jump-vs-diffusion-paths.svg)

The two paths are built from identical day-to-day noise; the only difference is the one gap. No amount of continuous rebalancing bridges that gap — a point Step 7 develops.

Since the pieces are independent, variances add:

$$\text{Var}\Big(\ln\frac{S_T}{S_0}\Big) = \sigma^2 T + \lambda T\,(\mu_J^2 + \delta^2).$$

The drift also needs a correction (called the **compensator**) so that the expected return still equals $\mu$: since jumps change the expected price on their own, the continuous drift is reduced by $\lambda k$, where $k = E[e^{Y}] - 1$ is the average percentage jump. That's the same idea as turning the biased walk into a martingale in Lesson 2 — subtract off the predictable part.

### Step 7: Why jumps matter — fat tails, crashes, and the skew

The crucial difference isn't the variance — you can match any variance with plain GBM — it's *where* the risk sits. A jump-diffusion puts a lot of probability on rare, large moves, and those are exactly what a normal distribution underweights. Returns get **fat tails** (high kurtosis): most days are calm, a few are violent.

![Overlaid histograms of daily log returns on a log-density scale: the pure-diffusion distribution is a narrow bell with no mass past ±5%, while the jump-diffusion distribution has the same peak but a long, thick left tail well past −10%](/diagrams/stage-3/stochastic-processes/08-fat-tails-histogram.svg)

Same volatility, same peak — but only the jump model puts real probability out where crashes live.

Two consequences you've seen hints of in Stage 2:

1. **Jumps can't be delta-hedged.** Delta hedging (Lesson 5, Step 8) works because Brownian moves are small and continuous, so you can rebalance as the price moves. A gap jumps straight past your rebalancing points. A market maker who is short options carries jump risk that no amount of stock trading removes.
2. **The volatility skew.** Because equity crashes are more common than GBM predicts, out-of-the-money puts trade at higher implied volatilities than at-the-money options. Jump-diffusion models with negative average jumps ($\mu_J < 0$) reproduce this skew naturally; plain Black–Scholes cannot.

Poisson processes are also the workhorse of **market microstructure** (order arrivals, fills, cancellations) and **credit** (a default is the first jump of a Poisson process whose intensity is the "hazard rate").

## Examples

**Example 1: Jump counts over a year.**
A biotech stock has on average $\lambda = 3$ large news jumps per year. Find the probability of at least two jumps next year.

$$P(N \ge 2) = 1 - P(N=0) - P(N=1) = 1 - e^{-3} - 3e^{-3} = 1 - 4e^{-3} \approx 1 - 0.1991 = 0.8009.$$

An 80% chance of at least two gap events — something an options trader on this name has to price in.

**Example 2: Order arrivals in a limit order book.**
Market orders in a stock arrive as a Poisson process at 12 per minute. A market maker wants to know (a) the expected wait for the next order, (b) the chance of no order in the next 10 seconds, and (c) the chance of at least 3 orders in the next 10 seconds.

(a) $1/\lambda = 1/12$ minute $= 5$ seconds.

(b) In 10 seconds, $\lambda t = 12 \times \tfrac16 = 2$. $P(N = 0) = e^{-2} \approx 0.1353$.

(c) $P(N \ge 3) = 1 - e^{-2}(1 + 2 + \tfrac{4}{2}) = 1 - 5e^{-2} \approx 0.3233$.

*Why this matters on a desk:* a market maker sizes quotes and inventory limits based on how quickly orders arrive; the Poisson model is the first-cut answer.

**Example 3: Same volatility, very different tails.**
Compare a jump-diffusion ($\sigma = 0.15$, $\lambda = 1$ per year, $\mu_J = -0.10$, $\delta = 0.05$) with a pure diffusion having the *same* total annual volatility. Total variance: $0.0225 + 1 \times (0.01 + 0.0025) = 0.035$, so total vol $\sqrt{0.035} \approx 0.1871$. How often does each produce a daily log return below $-5\%$?

```python
import numpy as np

rng = np.random.default_rng(8)
n_days, dt = 1_000_000, 1 / 252
sigma, lam, muJ, dJ = 0.15, 1.0, -0.10, 0.05   # diffusion vol, jumps/yr, jump mean, jump sd

# jump-diffusion daily log returns (drift ignored: it is tiny over one day)
n_jumps = rng.poisson(lam * dt, size=n_days)
jumps = rng.normal(muJ * n_jumps, dJ * np.sqrt(n_jumps))    # sum of n_jumps normal jumps
r_jd = sigma * np.sqrt(dt) * rng.standard_normal(n_days) + jumps

# pure diffusion with the SAME total variance
total_vol = np.sqrt(sigma**2 + lam * (muJ**2 + dJ**2))
r_gbm = total_vol * np.sqrt(dt) * rng.standard_normal(n_days)

print(round(total_vol, 4))
print(round(r_jd.std() * np.sqrt(252), 4), round(r_gbm.std() * np.sqrt(252), 4))
print(np.mean(r_jd < -0.05), np.mean(r_gbm < -0.05))   # frequency of a -5% day
```

Output:

```
0.1871
0.1881 0.1871
0.003362 9e-06
```

Both models have an annualized volatility of about 18.7%. But a $-5\%$ day happens on about 0.34% of days (roughly once a year) under the jump model, versus 9 times in a million simulated days under pure diffusion — a gap of more than two orders of magnitude. For the diffusion, $-5\%$ is a 4.2-standard-deviation event (theoretical probability about $1.1 \times 10^{-5}$). A risk model calibrated only to volatility would call this crash nearly impossible. The jump model says it's a normal part of life.

## Problems

**Problem 1.** A credit portfolio experiences defaults as a Poisson process with $\lambda = 0.5$ per year. What is the probability of no defaults in the next 2 years? Of exactly 2 defaults in the next 2 years?

**Problem 2.** Trades in a futures contract arrive at 30 per minute. What is the expected time between trades, in seconds? What is the probability of waiting more than 5 seconds for the next trade?

**Problem 3.** Continuing Problem 2: you've already waited 10 seconds with no trade. What's the probability you'll wait at least 5 more? Explain why.

**Problem 4.** A stock suffers gap-downs as a Poisson process with $\lambda = 2$ per year, each a log return of exactly $-0.08$. Find the mean and standard deviation of the total jump contribution to the log return over one year.

**Problem 5.** A jump-diffusion has $\sigma = 0.20$, $\lambda = 0.5$ per year, and jump sizes $Y \sim \mathcal{N}(-0.15, 0.1^2)$. Compute the total annual variance and total volatility of the log return. What fraction of the variance comes from jumps?

**Problem 6.** An options market maker is short out-of-the-money puts on a stock and is perfectly delta-hedged. Explain, using the difference between Brownian moves and Poisson jumps, why they can still lose a lot of money overnight, and why this risk is one reason OTM puts carry a higher implied volatility.

## Solutions

**Solution 1.** Over 2 years, $\lambda t = 1$. $P(N = 0) = e^{-1} \approx 0.3679$. $P(N = 2) = e^{-1}\,\frac{1^2}{2!} = \tfrac12 e^{-1} \approx 0.1839$.

**Solution 2.** $\lambda = 30$ per minute $= 0.5$ per second, so the expected gap is $1/0.5 = 2$ seconds. $P(\tau > 5) = e^{-0.5 \times 5} = e^{-2.5} \approx 0.0821$.

**Solution 3.** Still $e^{-2.5} \approx 0.0821$. The exponential waiting time is memoryless: because events in the future are independent of the past (independent increments), having waited 10 seconds tells you nothing about the next 5. The market isn't "due" a trade.

**Solution 4.** Mean: $\lambda t\,E[Y] = 2 \times (-0.08) = -0.16$. Variance: $\lambda t\,E[Y^2] = 2 \times 0.0064 = 0.0128$, so the SD is $\sqrt{0.0128} \approx 0.113$. Notice how large the SD is relative to the mean: in some years there are no gaps at all, in others three or four.

**Solution 5.** Variance $= \sigma^2 + \lambda(\mu_J^2 + \delta^2) = 0.04 + 0.5(0.0225 + 0.01) = 0.04 + 0.01625 = 0.05625$. Total volatility $= \sqrt{0.05625} \approx 0.2372$. Jump share: $0.01625/0.05625 \approx 0.289$, so about 29% of the variance comes from jumps.

**Solution 6.** Delta hedging neutralizes *small* moves and relies on rebalancing as the price moves continuously. A Brownian path lets you adjust your hedge a little at a time. A Poisson jump — say, a 15% gap down on overnight news — happens all at once, with no chance to rebalance in between. For a short OTM put, delta is small before the gap but becomes large once the put is suddenly in the money, and the loss on the put is far bigger than the gain on the small stock hedge. That loss is the second-order (gamma) and jump risk that a delta hedge can't cover. Since sellers of OTM puts are exposed to exactly this crash risk, they demand a higher premium, which shows up as a higher implied volatility for low strikes — the equity volatility skew.
