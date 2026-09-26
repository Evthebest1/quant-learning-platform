---
title: "Simulating Price Paths with Monte Carlo"
order: 9
est_minutes: 35
---

## Theory

This lesson ties the module together. You have models (GBM, OU, jump-diffusion), you know how to step them forward (exact solutions and Euler–Maruyama), and you know from Lesson 2 that fair prices are expectations. **Monte Carlo simulation** combines all three: simulate thousands of possible futures, compute what you care about on each, and average. It's how banks price exotic derivatives, how risk teams estimate Value-at-Risk, and how you'll stress-test your own strategies. The idea is simple; doing it well is a craft.

### Step 1: The core idea — an average of simulations estimates an expectation

Suppose you want $E[X]$ for some random quantity $X$, but no formula is available. Draw $N$ independent samples $X_1, \dots, X_N$ from $X$'s distribution and average them:

$$\hat{\mu}_N = \frac{1}{N}\sum_{i=1}^{N} X_i.$$

The Law of Large Numbers (Stage 1) guarantees $\hat{\mu}_N \to E[X]$ as $N$ grows. That's all Monte Carlo is: replacing an expectation you can't compute with an average you can.

A tiny example: what's the expected payoff of a call struck at 100 if $S_T$ is equally likely to be 90, 100, or 120? You could just compute $\tfrac13(0 + 0 + 20) \approx 6.67$. Monte Carlo would instead draw many values of $S_T$ at random and average the payoffs, converging to the same 6.67. For three outcomes that's silly; for a payoff that depends on 252 daily prices along a path, it's the only practical option.

### Step 2: What to simulate for pricing — the risk-neutral recipe

Lesson 2 previewed the fundamental theorem of asset pricing: the fair price of a derivative is its **expected payoff under the risk-neutral measure, discounted at the risk-free rate**. For GBM, "risk-neutral" means one concrete change: **replace the drift $\mu$ with the risk-free rate $r$**. The volatility $\sigma$ stays the same.

$$\text{price} = e^{-rT}\,E^{\mathbb{Q}}[\text{payoff}], \qquad S_T = S_0\exp\!\Big(\big(r - \tfrac12\sigma^2\big)T + \sigma\sqrt{T}\,Z\Big).$$

Why not use the "real" drift $\mu$? Because the price has to be consistent with hedging: an option can be replicated with stock and cash (Stage 2), and the replication cost doesn't depend on anyone's view of $\mu$. Using $\mu$ would give you a forecast of the average payoff, not a price. (Use $\mu$ when the question is about real-world risk, e.g. "how likely is a 20% loss this year?" — see Problem 6.)

### Step 3: The pricing algorithm, step by step

For a European payoff (depends only on $S_T$):

1. Draw $N$ standard normals $Z_1, \dots, Z_N$.
2. Turn each into a terminal price using the exact GBM solution (no time steps needed — Lesson 4).
3. Compute the payoff on each, e.g. $\max(S_T - K, 0)$.
4. Average the payoffs and multiply by $e^{-rT}$.

By hand with four draws, $S_0 = K = 100$, $r = 0.05$, $\sigma = 0.20$, $T = 1$ (so the exponent is $0.03 + 0.2Z$): $Z = 0.5$ gives $S_T = 100e^{0.13} \approx 113.88$, payoff 13.88. $Z = -1.0$ gives $100e^{-0.17} \approx 84.37$, payoff 0. Continue for the rest, average, discount. Four paths give a very rough answer; 100,000 give a good one.

### Step 4: How accurate is it? The standard error

The Monte Carlo estimate is itself random — rerun with a different seed and you get a slightly different number. The Central Limit Theorem tells you how much it wobbles. If $s$ is the sample standard deviation of the discounted payoffs,

$$\text{SE} = \frac{s}{\sqrt{N}}, \qquad \text{95\% confidence interval} \approx \hat{\mu}_N \pm 1.96\,\text{SE}.$$

The crucial feature is the $\sqrt{N}$. To halve the error you need **four times** as many paths; to gain one more decimal place, a hundred times as many.

![The running Monte Carlo price estimate for a European call, with a shaded 95% confidence band that starts wide and narrows sharply as the number of paths grows on a log scale, converging on the flat Black-Scholes reference line](/diagrams/stage-3/stochastic-processes/09-monte-carlo-convergence.svg)

Notice how much of the narrowing happens in the first couple of decades on the log axis — Monte Carlo is robust and general, but it converges slowly. Always report the standard error alongside the price — a Monte Carlo number without one is not a result.

### Step 5: Simulating full paths

Many payoffs depend on the whole path, not just $S_T$: an **Asian option** pays based on the average price, a **barrier option** switches on or off if a level is touched, a **lookback** depends on the maximum. For those, you simulate the price at every monitoring date.

![One highlighted simulated price path alongside several faint alternative paths, with its running average traced as a second line that ends well above its own dropping terminal price](/diagrams/stage-3/stochastic-processes/09-path-simulation-averaging.svg)

The highlighted path ends low, but its running average sits well above the terminal price — an Asian payoff on this path would look nothing like a European one, which is why the simulation needs every point along the way, not just the endpoint.

For GBM on a grid with step $\Delta t$, each step's log-return is exactly

$$\ln\frac{S_{t+\Delta t}}{S_t} = \big(r - \tfrac12\sigma^2\big)\Delta t + \sigma\sqrt{\Delta t}\,Z,$$

with a fresh $Z$ each step. So a path is a **cumulative sum of normal log-increments, exponentiated** — the scaled random walk of Lesson 1 in its final form. In numpy this is one line with `np.cumsum`, and you can generate every path at once as a matrix (rows = paths, columns = time steps). For models without exact solutions (Heston, CIR), you'd use Euler–Maruyama at this step instead, and accept discretization error (Lesson 6).

### Step 6: Variance reduction — getting more accuracy for free

Since error falls only like $1/\sqrt{N}$, the other lever is to reduce $s$, the spread of the payoffs. Techniques that do this are called **variance reduction**. The simplest is **antithetic variates**: for every draw $Z$, also use $-Z$, and average the two payoffs. Because $Z$ and $-Z$ push the price in opposite directions, a high payoff tends to be paired with a low one, and their average is much less variable than two independent draws. It costs nothing to implement and often cuts the standard error substantially. (Others — control variates, importance sampling, quasi-random numbers — follow the same philosophy and appear in later stages.)

### Step 7: Good habits

- **Fix your seed** (`np.random.default_rng(seed)`) so results are reproducible and bugs can be tracked down.
- **Validate on a case with a known answer.** Before pricing an exotic, price a vanilla European call and check it against Black–Scholes. If that's off, nothing else can be trusted.
- **Vectorize.** Generate all random numbers as arrays; loops over paths in Python are slow.
- **Watch the monitoring frequency.** A simulated path only "sees" the grid points; continuous-barrier probabilities will be underestimated (Lesson 3, Problem 5).

## Examples

**Example 1: Pricing a European call and checking against Black–Scholes.**
$S_0 = 100$, $K = 100$, $r = 0.05$, $\sigma = 0.20$, $T = 1$, with 100,000 paths.

```python
import numpy as np
from math import exp, log, sqrt
from statistics import NormalDist

S0, K, r, sigma, T = 100.0, 100.0, 0.05, 0.20, 1.0
N = 100_000
rng = np.random.default_rng(42)

Z = rng.standard_normal(N)
ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)  # risk-neutral: drift r
payoff = np.maximum(ST - K, 0.0)
disc = np.exp(-r * T) * payoff

price = disc.mean()
se = disc.std(ddof=1) / np.sqrt(N)
print(round(price, 4), round(se, 4))
print(round(price - 1.96 * se, 4), round(price + 1.96 * se, 4))

# Black-Scholes for comparison
Nc = NormalDist().cdf
d1 = (log(S0 / K) + (r + 0.5 * sigma**2) * T) / (sigma * sqrt(T))
d2 = d1 - sigma * sqrt(T)
print(round(S0 * Nc(d1) - K * exp(-r * T) * Nc(d2), 4))
```

Output:

```
10.4205 0.0468
10.3289 10.5122
10.4506
```

The Monte Carlo price 10.4205 has a standard error of 0.0468, and its 95% interval $[10.33, 10.51]$ contains the Black–Scholes value 10.4506. The estimate is off by 0.03, which is well within the expected noise. Validation passed — now the same code can be trusted on payoffs with no formula.

**Example 2: An Asian option, which needs full paths.**
An Asian call pays $\max(\bar{S} - K, 0)$, where $\bar{S}$ is the average of the 252 daily prices over the year. Same parameters as Example 1, 50,000 paths. The European call is priced on the same paths for comparison.

```python
import numpy as np

S0, K, r, sigma, T = 100.0, 100.0, 0.05, 0.20, 1.0
n_paths, n_steps = 50_000, 252
dt = T / n_steps
rng = np.random.default_rng(7)

# build whole paths: cumulative sum of exact log-increments
Z = rng.standard_normal((n_paths, n_steps))
log_inc = (r - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z
S = S0 * np.exp(np.cumsum(log_inc, axis=1))     # shape (n_paths, n_steps)

disc = np.exp(-r * T)
asian = disc * np.maximum(S.mean(axis=1) - K, 0.0)  # average-price call
euro = disc * np.maximum(S[:, -1] - K, 0.0)         # ordinary call, same paths

for name, x in [("asian", asian), ("european", euro)]:
    print(name, round(x.mean(), 4), round(x.std(ddof=1) / np.sqrt(n_paths), 4))
```

Output:

```
asian 5.7714 0.0357
european 10.3682 0.0652
```

The Asian call is worth about 5.77, little more than half the European's 10.37. Averaging smooths the path, so the average price is much less volatile than the final price — and lower volatility means a cheaper option. That's exactly why Asian options are popular with commodity consumers (an airline hedging a year of fuel purchases cares about the average price, and doesn't want to pay for volatility it isn't exposed to).

**Example 3: Antithetic variates.**
Price the European call again using 50,000 draws of $Z$, each paired with $-Z$ — the same 100,000 payoff evaluations as Example 1.

```python
import numpy as np

S0, K, r, sigma, T = 100.0, 100.0, 0.05, 0.20, 1.0
rng = np.random.default_rng(42)
disc = np.exp(-r * T)

def call_payoff(Z):
    ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)
    return disc * np.maximum(ST - K, 0.0)

Z = rng.standard_normal(50_000)
pairs = 0.5 * (call_payoff(Z) + call_payoff(-Z))   # antithetic: average each Z with -Z

print(round(pairs.mean(), 4), round(pairs.std(ddof=1) / np.sqrt(len(pairs)), 4))
```

Output:

```
10.4673 0.0331
```

Same computational budget, but the standard error fell from 0.0468 to 0.0331 — about 29% lower. Getting that improvement by brute force would have required roughly $(0.0468/0.0331)^2 \approx 2$ times as many paths.

## Problems

**Problem 1.** By hand, estimate the price of a European call with $S_0 = K = 100$, $r = 0.05$, $\sigma = 0.20$, $T = 1$ from four draws $Z = 0.5,\ -1.0,\ 1.2,\ -0.3$. (Each $S_T = 100\,e^{0.03 + 0.2Z}$.) Compare with the Black–Scholes value 10.4506 and comment.

**Problem 2.** A Monte Carlo run with $N = 10{,}000$ paths gives discounted payoffs with sample standard deviation $s = 14.7$. What is the standard error? How many paths would you need for a standard error of 0.01?

**Problem 3.** A colleague prices an option by simulating GBM with the stock's expected return $\mu = 0.12$ instead of $r = 0.05$ "because that's what the stock will really do." Explain what their number represents and why it's not the option's price.

**Problem 4.** Using 200,000 draws (seed 1) and the parameters of Example 1, price the European call, the European put, and a **digital call** that pays 1 if $S_T > K$. Check put-call parity, $C - P = S_0 - Ke^{-rT}$, and compare the digital with its exact value $e^{-rT}N(d_2) \approx 0.5323$.

**Problem 5.** In Example 2, why is it essential to simulate the whole path for the Asian option, while the European option could be priced from $S_T$ alone? What would happen to the Asian price if you only averaged monthly (12 points) instead of daily?

**Problem 6.** A portfolio manager holds a stock following GBM with real-world drift $\mu = 0.08$ and $\sigma = 0.20$, $S_0 = 100$. Using 20,000 daily-step paths (seed 3), estimate the probability that the stock closes below 80 on at least one day during the year, and the probability it ends the year below 80. Why is the first much larger?

## Solutions

**Solution 1.** Terminal prices: $100e^{0.13} \approx 113.88$, $100e^{-0.17} \approx 84.37$, $100e^{0.27} \approx 131.00$, $100e^{-0.03} \approx 97.04$. Payoffs: 13.88, 0, 31.00, 0. Average $\approx 11.22$; discounted: $e^{-0.05} \times 11.22 \approx 10.67$. That's close to 10.45 by luck — with only four paths, the standard error is roughly $15/\sqrt{4} \approx 7.5$, so the estimate could easily have been 3 or 18. Four paths show the mechanics, not the answer.

**Solution 2.** $\text{SE} = 14.7/\sqrt{10{,}000} = 14.7/100 = 0.147$. For $\text{SE} = 0.01$: $N = (14.7/0.01)^2 = 1470^2 = 2{,}160{,}900$ paths — over 200 times more, for about 15 times more accuracy. That's the $\sqrt{N}$ law, and the reason variance reduction matters.

**Solution 3.** With $\mu$ they're estimating the discounted *real-world expected payoff* — a forecast of how much the option pays on average, not its fair price. An option can be replicated by dynamically trading the stock and borrowing (Stage 2, and the delta-hedging argument in Lesson 5); the cost of that replication depends on $\sigma$ and $r$ but not on $\mu$. If the market price differed from the replication cost, there'd be an arbitrage. Pricing under the risk-neutral measure (drift $r$) gives exactly the replication cost. Using $\mu = 0.12$ would overprice the call, since a higher drift raises the expected payoff.

**Solution 4.**

```python
import numpy as np

S0, K, r, sigma, T, N = 100.0, 100.0, 0.05, 0.20, 1.0, 200_000
rng = np.random.default_rng(1)
Z = rng.standard_normal(N)
ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)
disc = np.exp(-r * T)

call = disc * np.maximum(ST - K, 0.0)
put = disc * np.maximum(K - ST, 0.0)
digital = disc * (ST > K)

print(round(call.mean(), 4), round(put.mean(), 4))
print(round(call.mean() - put.mean(), 4), round(S0 - K * disc, 4))  # put-call parity check
print(round(digital.mean(), 4))
```

Output:

```
10.3993 5.5769
4.8224 4.8771
0.5319
```

$C - P = 4.8224$ versus the exact $S_0 - Ke^{-rT} = 4.8771$. The difference, 0.055, is Monte Carlo noise: on the simulated paths, $C - P$ is exactly the sample average of $e^{-rT}(S_T - K)$, so the gap is just the error in the sample mean of $e^{-rT}S_T$ versus its true value $S_0$ (the SD of $e^{-rT}S_T$ is about 20.2, so its SE is $20.2/\sqrt{200{,}000} \approx 0.045$, and the gap is about 1.2 standard errors). The digital estimate 0.5319 matches the exact 0.5323 closely. (A practical trick follows from this: using the known $E[e^{-rT}S_T] = S_0$ to correct the estimate is a **control variate**.)

**Solution 5.** The Asian payoff depends on the average of all 252 prices, so you need every price along the path; $S_T$ alone doesn't determine it. The European payoff depends only on $S_T$, and since GBM's $S_T$ can be sampled exactly in one draw, simulating the path is unnecessary. With monthly averaging, the average is taken over fewer, more spread-out points, so it's a bit more volatile than a daily average (in particular it gives more weight to the later, more uncertain prices). The Asian price would therefore be *higher* — averaging the 12 month-end prices on the same seed-7 paths gives about 6.14, versus 5.77 for daily — though still well below the European price. The monitoring schedule is part of the contract, and the simulation must match it exactly.

**Solution 6.**

```python
import numpy as np

S0, mu, sigma, T = 100.0, 0.08, 0.20, 1.0
n_paths, n_steps = 20_000, 252
dt = T / n_steps
rng = np.random.default_rng(3)

Z = rng.standard_normal((n_paths, n_steps))
log_inc = (mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z   # real-world drift mu
S = S0 * np.exp(np.cumsum(log_inc, axis=1))

print(round(np.mean(S.min(axis=1) < 80), 4))   # touched 80 at some close during the year
print(round(np.mean(S[:, -1] < 80), 4))         # below 80 at year end
```

Output:

```
0.1719
0.0796
```

About a 17% chance of a daily close below 80 at some point in the year, versus about 8% of finishing below 80. (The exact year-end value is $N\big((\ln 0.8 - 0.06)/0.2\big) \approx 0.0784$.) The first is roughly double for the same reason as the reflection principle in Lesson 3: many paths dip below 80 and recover. For a portfolio manager with a stop-loss or a risk limit at 80, the path probability — not the terminal one — is what matters, and only path simulation (or a barrier formula) captures it. Note we used the real-world drift $\mu$ here, because this is a question about actual risk, not a price.
