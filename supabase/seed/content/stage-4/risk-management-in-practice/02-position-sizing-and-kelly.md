---
title: "Position Sizing and the Kelly Criterion"
order: 2
est_minutes: 35
---

## Theory

Having an edge is only half of making money. The other half is **position sizing**: how much of your capital to put on each bet. Bet too little and your edge barely compounds. Bet too much and you will go broke even though every single bet is in your favor. This lesson derives the classic answer, the **Kelly criterion**, and then explains why real desks bet only a fraction of it and size positions by volatility instead.

### Step 1: A biased coin

You are offered a coin that lands heads 55% of the time. You bet a fraction $f$ of your current wealth on heads, at even money: win and your bet is paid 1-for-1, lose and you lose the bet. You can play 1,000 times. What $f$ should you pick?

Every bet has positive expected value: per unit staked you expect $0.55 - 0.45 = 0.10$. So the question is purely about sizing.

### Step 2: Why "maximize expected wealth" fails

The naive answer is to maximize expected wealth. After one bet, expected wealth is $W(1 + 0.10f)$, which increases in $f$ — so bet everything, $f = 1$. After 1,000 bets, expected wealth is $1.1^{1000}$ times your start, a gigantic number.

But look at what actually happens with $f = 1$: the first time you lose, your wealth is zero and you can never bet again. The probability of winning 1,000 flips in a row is $0.55^{1000}$, effectively zero. The huge expected value comes from one astronomically unlikely path; on every realistic path you are broke. Expected wealth is the wrong target when bets compound.

### Step 3: Compounding means multiplying, so use logs

With fraction $f$, each win multiplies wealth by $(1 + f)$ and each loss by $(1 - f)$. After $n$ bets with $k$ wins:

$$W_n = W_0 (1 + f)^{k} (1 - f)^{n - k}$$

Take logs and divide by $n$:

$$\frac{1}{n}\ln\frac{W_n}{W_0} = \frac{k}{n}\ln(1 + f) + \frac{n - k}{n}\ln(1 - f)$$

By the law of large numbers, $k/n \to p$ (here 0.55). So the long-run **growth rate per bet** is

$$g(f) = p\ln(1 + f) + q\ln(1 - f), \qquad q = 1 - p$$

and wealth grows like $W_0 e^{g(f) n}$. Over many bets, whoever has the highest $g$ ends up with more money than everyone else with probability approaching 1. That is the property that makes $g$ the right thing to maximize.

### Step 4: Maximize the growth rate

Differentiate and set to zero:

$$g'(f) = \frac{p}{1 + f} - \frac{q}{1 - f} = 0 \quad\Longrightarrow\quad f^* = p - q$$

For the 55% coin, $f^* = 0.55 - 0.45 = 0.10$: bet 10% of current wealth each time. The growth rate there is $g(0.10) \approx 0.00501$ per bet, so over 1,000 bets typical wealth grows by a factor of about $e^{5.01} \approx 150$.

If a win pays $b$ per unit staked instead of 1 (odds of $b$-to-1), the same calculation gives

$$f^* = p - \frac{q}{b}$$

In words: **Kelly fraction = edge / odds**. The edge is $bp - q$ (expected profit per unit staked), and dividing by $b$ gives $f^* = (bp - q)/b$.

### Step 5: The shape of the growth curve

The function $g(f)$ is concave with its peak at $f^*$, but it is not symmetric. For the 55% coin:

| $f$ | $g(f)$ per bet |
|---|---|
| 0.05 (half Kelly) | +0.00375 |
| 0.10 (Kelly) | +0.00501 |
| 0.20 (double Kelly) | −0.00014 |
| 0.30 (triple Kelly) | −0.01620 |

Half Kelly keeps about 75% of the maximum growth. Double Kelly has *zero* (slightly negative) growth: you have an edge on every bet, and yet your wealth goes nowhere, or shrinks. Beyond that, you are almost sure to lose nearly everything. Over-betting is far more costly than under-betting. Example 1 checks this by simulation.

![Growth rate vs fraction bet on a 55% coin: peaks at Kelly 0.10, zero at double Kelly, deeply negative at triple Kelly](/diagrams/stage-4/risk-management-in-practice/02-kelly-growth-curve.svg)

### Step 6: The continuous version — for a trading strategy

Traders rarely bet on coins. Suppose instead you hold a fraction $f$ of wealth in a strategy with expected return $\mu$ and volatility $\sigma$, and the rest earns the risk-free rate $r$ (if $f > 1$ you borrow at $r$). Using the log-return result from Geometric Brownian Motion (log growth = drift minus half the variance):

$$g(f) = r + f(\mu - r) - \tfrac{1}{2}f^2\sigma^2$$

Set the derivative to zero:

$$f^* = \frac{\mu - r}{\sigma^2}$$

A simple number: excess return 6%, volatility 20%. Then $f^* = 0.06/0.04 = 1.5$ — Kelly says hold 150% of your wealth in the strategy, borrowing the extra 50%. Plugging back in, the maximum growth rate is

$$g(f^*) = r + \frac{(\mu - r)^2}{2\sigma^2} = r + \frac{S^2}{2}$$

where $S = (\mu - r)/\sigma$ is the Sharpe ratio (from Sharpe Ratio and Performance Metrics). Maximum achievable growth depends only on the Sharpe ratio. Also note $f^* = S/\sigma$: for a fixed Sharpe, Kelly leverage is inversely proportional to volatility.

### Step 7: Fractional Kelly — what practitioners actually do

Full Kelly is almost never used in practice, for two reasons.

**It is violently volatile.** Full Kelly wealth routinely suffers drawdowns of 50% or more. In the continuous model, betting a fraction $c$ of Kelly ($f = cf^*$) gives excess growth $c(2 - c)$ times the maximum, and volatility $c$ times the Kelly volatility. At half Kelly ($c = 0.5$): 75% of the growth, half the volatility. That trade is so good that most practitioners take it.

**You don't know $\mu$.** Kelly assumes you know your edge exactly. In reality $\mu$ is estimated with huge error (recall how noisy mean estimates are from the Estimating Covariance lesson — means are even worse). If you overestimate your edge by a factor of 2, you end up betting double Kelly, where growth is zero. Betting a quarter to a half of *estimated* Kelly is insurance against your own optimism.

### Step 8: Volatility targeting

Most systematic funds size positions with **volatility targeting**: choose a target annual volatility (say 10%) and scale each position so its forecast volatility matches:

$$w = \frac{\sigma_{\text{target}}}{\hat{\sigma}}$$

where $\hat{\sigma}$ is a forecast, typically an EWMA estimate. If an asset's forecast vol is 25%, the weight is $0.10/0.25 = 0.4$; if its vol doubles to 50%, the weight halves to 0.2.

This connects to Kelly: from Step 6, $f^* = S/\sigma$, so if you believe the Sharpe ratio stays roughly constant while volatility changes, Kelly also says to scale positions by $1/\sigma$. Volatility targeting is Kelly-style sizing without having to estimate $\mu$ — the part you know least. It keeps the risk budget stable over time and automatically cuts exposure when markets get turbulent.

## Examples

### Example 1: Simulating Kelly on the 55% coin

Simulate 10,000 players, each making 1,000 even-money bets on the 55% coin, at four different fractions:

```python
import numpy as np

rng = np.random.default_rng(7)
p, n_bets, n_paths = 0.55, 1000, 10000
wins = rng.random((n_paths, n_bets)) < p          # True = win the bet

for f in [0.05, 0.10, 0.20, 0.30]:
    growth = np.where(wins, 1 + f, 1 - f)          # wealth multiplier per bet
    wealth = growth.prod(axis=1)                   # final wealth, starting at 1
    g = p * np.log(1 + f) + (1 - p) * np.log(1 - f)
    print(f"f={f:.2f}  g={g:+.5f}  median={np.median(wealth):10.2f}  "
          f"P(end<1)={np.mean(wealth < 1):.3f}")
```

```
f=0.05  g=+0.00375  median=     42.63  P(end<1)=0.010
f=0.10  g=+0.00501  median=    149.66  P(end<1)=0.064
f=0.20  g=-0.00014  median=      0.87  P(end<1)=0.513
f=0.30  g=-0.01620  median=      0.00  P(end<1)=0.951
```

The medians match $e^{1000 g}$: about 42.5 at half Kelly and about 150 at Kelly. At double Kelly, the median player ends *below* where they started and half the players lose money, despite a 10% edge on every flip. At triple Kelly, 95% of players lose money. Half Kelly gives up some growth but loses money in only 1% of cases, versus 6.4% at full Kelly.

### Example 2: Kelly with uneven odds

A bet wins with probability 0.4 and pays 2-to-1 ($b = 2$), otherwise loses the stake. Edge per unit: $2(0.4) - 0.6 = 0.2$. Kelly fraction: $f^* = 0.4 - 0.6/2 = 0.1$, i.e. 10% of wealth. Even though you lose 60% of the time, the payout makes this a good bet — but only at a modest size.

### Example 3: Kelly leverage for a real strategy

A market-neutral strategy has a Sharpe ratio of 0.8 and runs at 10% volatility. Kelly leverage: $f^* = S/\sigma = 0.8/0.10 = 8$. Full Kelly says run the strategy at 8 times its current size — about 80% annualized volatility. Half Kelly would still be 4 times.

No sane fund does this. The Sharpe of 0.8 is an estimate that may be too high; returns have fat tails that the normal-based formula ignores (Lesson 6); and leverage brings margin calls and forced selling (Lesson 7). In practice, Kelly is used as an *upper bound* — "never above this" — and actual sizing comes from volatility targets and limits.

## Problems

**Problem 1.** A coin lands heads with probability 0.6 and bets pay even money. Find the Kelly fraction and the growth rate per bet at that fraction.

**Problem 2.** A bet wins with probability 0.3 and pays 3-to-1. What is the Kelly fraction? Would Kelly bet at all if the bet paid 2-to-1 instead?

**Problem 3.** A strategy has expected return 9%, volatility 15%, and the risk-free rate is 3%. Find the Kelly fraction, the half-Kelly fraction, and the expected log growth rate at each.

**Problem 4.** The true excess return of a strategy is 4% with volatility 20%, but you estimate the excess return as 8% and bet estimated Kelly. What fraction do you bet, and what is your true excess growth rate $g - r$? Compare with the true Kelly growth.

**Problem 5.** Using the continuous model, show that betting exactly twice the Kelly fraction gives a growth rate equal to $r$ — no better than holding cash.

**Problem 6.** A volatility-targeting fund aims for 10% annual volatility on each position. Asset A has forecast volatility 25%, asset B has 8%. What weights does it assign? What happens to A's weight if A's forecast volatility jumps to 50%?

## Solutions

**Solution 1.** $f^* = p - q = 0.6 - 0.4 = 0.2$. Growth rate: $g = 0.6\ln(1.2) + 0.4\ln(0.8) = 0.6(0.18232) + 0.4(-0.22314) = 0.10939 - 0.08926 \approx 0.0201$ per bet. After 100 bets, typical wealth is about $e^{2.01} \approx 7.5$ times the starting amount.

**Solution 2.** $f^* = p - q/b = 0.3 - 0.7/3 \approx 0.3 - 0.2333 = 0.0667$, about 6.7% of wealth. At 2-to-1: edge $= 2(0.3) - 0.7 = -0.1 < 0$, and $f^* = 0.3 - 0.35 = -0.05$. A negative Kelly fraction means the bet has negative expected value — don't take it.

**Solution 3.** $f^* = (0.09 - 0.03)/0.15^2 = 0.06/0.0225 \approx 2.667$. Half Kelly: $1.333$. Growth at full Kelly: $r + (\mu - r)^2/(2\sigma^2) = 0.03 + 0.0036/0.045 = 0.03 + 0.08 = 0.11$. At half Kelly the excess growth is $0.75 \times 0.08 = 0.06$, so $g = 0.09$. Half Kelly keeps 9% of the 11% growth while halving the volatility (from 40% to 20%).

**Solution 4.** Estimated Kelly: $0.08/0.04 = 2$. True Kelly is $0.04/0.04 = 1$, so you are betting double. True excess growth: $f(\mu - r) - \tfrac{1}{2}f^2\sigma^2 = 2(0.04) - \tfrac{1}{2}(4)(0.04) = 0.08 - 0.08 = 0$. At the true Kelly fraction, excess growth would be $0.04^2/(2 \times 0.04) = 0.02$. Overestimating your edge by a factor of 2 wipes out all of the benefit from having an edge.

**Solution 5.** With $f = 2f^* = 2(\mu - r)/\sigma^2$:

$$g = r + \frac{2(\mu - r)^2}{\sigma^2} - \frac{1}{2}\cdot\frac{4(\mu - r)^2}{\sigma^4}\sigma^2 = r + \frac{2(\mu - r)^2}{\sigma^2} - \frac{2(\mu - r)^2}{\sigma^2} = r$$

Twice Kelly carries all the risk of a big leveraged position and earns exactly the risk-free growth rate.

**Solution 6.** $w_A = 0.10/0.25 = 0.4$ and $w_B = 0.10/0.08 = 1.25$ (B is levered because it is a calm asset). If A's volatility jumps to 50%, $w_A = 0.10/0.50 = 0.2$: the fund halves A's position, keeping A's risk contribution at 10%. This mechanically cuts exposure in turbulent markets — the opposite of what a fixed-notional investor experiences.
