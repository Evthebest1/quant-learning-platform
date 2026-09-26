---
title: "Itô's Lemma, Intuitively"
order: 5
est_minutes: 35
---

## Theory

In Lesson 4 we used a mysterious $-\tfrac12\sigma^2$ in the GBM solution and promised to explain it. Here it is. The explanation is **Itô's lemma** — the chain rule for functions of random processes. It's the single most-used tool in continuous-time finance: it's how Black–Scholes was derived, how you find the dynamics of an option price, and where the Greek "gamma" gets its economic meaning. The goal of this lesson is intuition and fluent use, not a rigorous proof.

### Step 1: The ordinary chain rule, as a Taylor expansion

In ordinary calculus, if $x$ changes by a small amount $\Delta x$, a smooth function $f(x)$ changes by (Taylor expansion)

$$\Delta f = f'(x)\,\Delta x + \tfrac12 f''(x)\,(\Delta x)^2 + \cdots$$

For a smooth path, $\Delta x$ is proportional to $\Delta t$, so $(\Delta x)^2$ is proportional to $(\Delta t)^2$. As $\Delta t \to 0$, that second-order term vanishes much faster than the first, so we drop it and get the familiar chain rule $df = f'(x)\,dx$.

### Step 2: Why that fails for Brownian motion

Lesson 3 showed that a Brownian increment $\Delta W$ is of size $\sqrt{\Delta t}$, not $\Delta t$. So $(\Delta W)^2$ is of size $\Delta t$ — **the same order as the first-order drift terms**. It doesn't vanish. In fact, Lesson 3's quadratic variation result says the squared increments add up to exactly the elapsed time. The shorthand is

$$(dW_t)^2 = dt.$$

A tiny concrete case makes this vivid. Let $f(W) = W^2$ and suppose right now $W = 0$. The ordinary chain rule says $df = 2W\,dW = 0$ — no change. But the actual change is $(0 + \Delta W)^2 - 0 = (\Delta W)^2$, which is *always* non-negative and has mean $\Delta t$. The ordinary chain rule misses a systematic upward push. Itô's lemma is the chain rule with that push put back in.

### Step 3: The multiplication table

When expanding, you'll get products of $dt$ and $dW$. Keep only terms of order $dt$:

| product | value | why |
|---|---|---|
| $dt \cdot dt$ | $0$ | size $(dt)^2$, negligible |
| $dt \cdot dW$ | $0$ | size $(dt)^{3/2}$, negligible |
| $dW \cdot dW$ | $dt$ | quadratic variation |

That table is the entire "new rule." Everything else is Taylor expansion.

### Step 4: Itô's lemma for a function of Brownian motion

Apply Taylor to $f(W_t)$ and use the table:

$$df = f'(W)\,dW + \tfrac12 f''(W)\,(dW)^2 = f'(W)\,dW + \tfrac12 f''(W)\,dt.$$

Check with $f(W) = W^2$ ($f' = 2W$, $f'' = 2$):

$$d(W_t^2) = 2W_t\,dW_t + dt.$$

The extra $dt$ is precisely the upward push from Step 2. Taking expectations (the $dW$ term has mean zero), $E[W_t^2]$ grows at rate 1, so $E[W_t^2] = t$ — which matches $\text{Var}(W_t) = t$ from Lesson 3. The lemma passes its first sanity check.

### Step 5: The general version

Most of the time $f$ depends on time too, and the process isn't plain $W$ but something like $dX_t = a\,dt + b\,dW_t$ (a drift $a$ and a volatility $b$, which may depend on $X_t$ and $t$). Taylor-expand $f(t, X)$: first order in $t$, first and second order in $X$. Using the table, $(dX)^2 = b^2 (dW)^2 = b^2\,dt$, and all other second-order terms vanish. The result:

$$df = \Big(\frac{\partial f}{\partial t} + a\,\frac{\partial f}{\partial x} + \tfrac12 b^2\,\frac{\partial^2 f}{\partial x^2}\Big)dt + b\,\frac{\partial f}{\partial x}\,dW_t.$$

Read it in three pieces:

- $\frac{\partial f}{\partial t}\,dt$: how $f$ changes just from the passage of time.
- $\frac{\partial f}{\partial x}\,dX$: the ordinary chain-rule part (both drift and noise pass through the slope).
- $\tfrac12 b^2 \frac{\partial^2 f}{\partial x^2}\,dt$: the **Itô term** — curvature times variance. This is the new piece.

### Step 6: Deriving the GBM solution

For GBM, $dS = \mu S\,dt + \sigma S\,dW$, so $a = \mu S$ and $b = \sigma S$. Take $f(S) = \ln S$: $f' = 1/S$, $f'' = -1/S^2$, and no time dependence. Plugging in:

$$d(\ln S) = \Big(\mu S \cdot \frac1S + \tfrac12 \sigma^2 S^2 \cdot \Big(-\frac{1}{S^2}\Big)\Big)dt + \sigma S \cdot \frac1S\,dW = \big(\mu - \tfrac12\sigma^2\big)dt + \sigma\,dW.$$

The right side has constant coefficients, so we can simply add it up from 0 to $T$: $\ln S_T - \ln S_0 = (\mu - \tfrac12\sigma^2)T + \sigma W_T$. Exponentiate and you have the Lesson 4 solution. The $-\tfrac12\sigma^2$ is the Itô term: $\ln$ is concave ($f'' < 0$), so volatility pushes its expected change *down*.

### Step 7: What the correction means in money — volatility drag

$\mu$ is the expected *arithmetic* return rate; $\mu - \tfrac12\sigma^2$ is the growth rate of the *typical* path (the rate at which the median compounds). The gap $\tfrac12\sigma^2$ is called **volatility drag**.

With $\mu = 0.10$ and $\sigma = 0.30$: typical growth $= 0.10 - 0.045 = 0.055$ per year. An asset whose average annual return is 10% only compounds at about 5.5% per year along a typical path. Cut the volatility to 0.15 and the drag drops to about 0.011, for a typical growth rate of 8.9%.

![Two funds with the same mean return μ=12% but different volatility: the typical-growth curve μ−½σ² falls away from the flat mean line as σ rises, with Fund A (σ=0.40) landing far below Fund B (σ=0.15)](/diagrams/stage-3/stochastic-processes/05-volatility-drag.svg)

The mean line never moves; the curve falls further below it as volatility rises. That's why diversification and risk control pay off for long-term compounding: reducing volatility raises the typical growth rate even if the average return is unchanged.

### Step 8: Itô's lemma and the Greeks

Apply the lemma to an option price $V(t, S)$ where $S$ follows GBM:

$$dV = \Big(\frac{\partial V}{\partial t} + \mu S \frac{\partial V}{\partial S} + \tfrac12\sigma^2 S^2 \frac{\partial^2 V}{\partial S^2}\Big)dt + \sigma S\,\frac{\partial V}{\partial S}\,dW.$$

You know these derivatives from Stage 2: $\partial V/\partial S$ is **delta**, $\partial^2 V/\partial S^2$ is **gamma**, $\partial V/\partial t$ is **theta**. So the Itô term is $\tfrac12 \sigma^2 S^2 \Gamma\,dt$ — the P&L that a long-gamma position earns just from the stock *moving*, in either direction. The random term depends only on delta, which is why holding delta shares of stock against the option cancels the randomness exactly. Setting the remaining riskless drift equal to the risk-free rate is the Black–Scholes derivation. Theta paying for gamma — the trade-off you met in Stage 2 — is this equation, read as a budget.

## Examples

**Example 1: The dynamics of $S^2$ and a moment formula.**
Let $S$ follow GBM. Find $d(S^2)$ and use it to compute $E[S_T^2]$.

With $f = S^2$: $f' = 2S$, $f'' = 2$. Itô:

$$d(S^2) = \big(\mu S \cdot 2S + \tfrac12\sigma^2 S^2 \cdot 2\big)dt + \sigma S \cdot 2S\,dW = (2\mu + \sigma^2)S^2\,dt + 2\sigma S^2\,dW.$$

So $S^2$ is itself a GBM with drift $2\mu + \sigma^2$ and $E[S_T^2] = S_0^2 e^{(2\mu + \sigma^2)T}$. With $S_0 = 100$, $\mu = 0.08$, $\sigma = 0.20$, $T = 1$: $E[S_T^2] = 10{,}000\,e^{0.20} \approx 12{,}214.03$. Then $\text{Var}(S_T) = 12{,}214.03 - 108.33^2 \approx 478.92$, SD $\approx 21.88$ — exactly the value Lesson 4 quoted. Note the $+\sigma^2$: squaring is convex, so the Itô term is positive this time.

**Example 2: Seeing the Itô term numerically.**
Integrating $d(W^2) = 2W\,dW + dt$ from 0 to $T$ says $W_T^2 = \sum 2W\,\Delta W + T$ (in the fine-grid limit, with $W$ evaluated at the *start* of each small step — that's the Itô convention). The ordinary chain rule would claim $W_T^2 = \sum 2W\,\Delta W$ with no $T$. Test it:

```python
import numpy as np

rng = np.random.default_rng(3)
T, n = 1.0, 1_000_000
dW = rng.normal(0.0, np.sqrt(T / n), size=n)
W = np.concatenate([[0.0], np.cumsum(dW)])   # W_0 = 0, ..., W_T

ito_sum = np.sum(2 * W[:-1] * dW)   # sum of 2 W dW, W taken at the START of each step
print(round(W[-1]**2, 4))           # W_T^2
print(round(ito_sum, 4))            # ordinary chain rule would predict this equals W_T^2
print(round(W[-1]**2 - ito_sum, 4)) # Ito says the gap is T = 1
```

Output:

```
0.3211
-0.6789
1.0
```

The ordinary chain rule is off by exactly $T = 1$; Itô's lemma accounts for it. The gap is just the sum of the squared increments — the quadratic variation.

**Example 3: A process with no drift — the exponential martingale.**
Let $Y_t = \exp(\sigma W_t - \tfrac12\sigma^2 t)$. Is $Y$ a martingale?

Here $f(t, w) = e^{\sigma w - \frac12\sigma^2 t}$, with $\partial f/\partial t = -\tfrac12\sigma^2 f$, $\partial f/\partial w = \sigma f$, $\partial^2 f/\partial w^2 = \sigma^2 f$. For plain $W$, $a = 0$, $b = 1$:

$$dY = \big(-\tfrac12\sigma^2 Y + 0 + \tfrac12\sigma^2 Y\big)dt + \sigma Y\,dW = \sigma Y\,dW.$$

The $dt$ term cancels: no drift, so $Y$ is a martingale with $E[Y_t] = Y_0 = 1$. This is the GBM of Lesson 4 with $\mu = 0$. The rule of thumb: **a process whose Itô expansion has no $dt$ term is a martingale.** Under the risk-neutral measure, discounted stock prices take exactly this form.

## Problems

**Problem 1.** Use Itô's lemma to find $d(W_t^3)$. Identify the drift and volatility terms.

**Problem 2.** Use Itô's lemma on $f(W) = W^4$ and take expectations to show $E[W_t^4] = 3t^2$. (Hint: you already know $E[W_s^2] = s$.)

**Problem 3.** Two funds each have an expected arithmetic return of $\mu = 0.12$ per year. Fund A has volatility 0.40; Fund B has volatility 0.15. Assuming GBM, compute the typical (median) growth rate $\mu - \tfrac12\sigma^2$ for each.

**Problem 4.** A stock follows GBM with drift $\mu$ and volatility $\sigma$. Let $Y_t = 1/S_t$ (for instance, the price of one dollar in euros if $S$ is the EUR price in dollars). Use Itô's lemma to find $dY$. What are $Y$'s drift and volatility?

**Problem 5.** A "2x daily leveraged" ETF delivers twice the stock's return every instant: $dL/L = 2\,dS/S$, with $S$ following GBM. Find $\ln(L_T/L_0)$ and compare it with $2\ln(S_T/S_0)$. How large is the difference over one year if $\sigma = 0.30$?

**Problem 6.** In Step 8, suppose a trader is long an option with gamma $\Gamma = 0.05$ on a stock at $S = 100$ with $\sigma = 0.20$. Compute the Itô term $\tfrac12\sigma^2 S^2 \Gamma$ per year and per trading day ($1/252$ year). Interpret it.

## Solutions

**Solution 1.** $f = W^3$, $f' = 3W^2$, $f'' = 6W$. Itô: $d(W^3) = 3W^2\,dW + \tfrac12(6W)\,dt = 3W_t\,dt + 3W_t^2\,dW_t$. Drift $3W_t$, volatility $3W_t^2$. Since the drift isn't zero, $W^3$ is not a martingale.

**Solution 2.** $f = W^4$, $f' = 4W^3$, $f'' = 12W^2$. So $d(W^4) = 4W^3\,dW + 6W^2\,dt$. Taking expectations, the $dW$ term contributes nothing, so $\frac{d}{dt}E[W_t^4] = 6E[W_t^2] = 6t$. Integrating from 0 (where $W_0^4 = 0$): $E[W_t^4] = \int_0^t 6s\,ds = 3t^2$. This matches the known fourth moment of a normal with variance $t$ (for $\mathcal{N}(0, v)$, the fourth moment is $3v^2$).

**Solution 3.** Fund A: $0.12 - \tfrac12(0.16) = 0.12 - 0.08 = 0.04$, so 4.0% per year. Fund B: $0.12 - \tfrac12(0.0225) = 0.12 - 0.01125 = 0.10875$, so about 10.9% per year. Same average return, but the typical investor in Fund B compounds wealth more than 2.5 times faster.

**Solution 4.** $f = 1/S$: $f' = -1/S^2$, $f'' = 2/S^3$. Itô with $a = \mu S$, $b = \sigma S$:

$$dY = \Big(\mu S\cdot\Big(-\frac{1}{S^2}\Big) + \tfrac12\sigma^2 S^2 \cdot \frac{2}{S^3}\Big)dt + \sigma S\cdot\Big(-\frac1{S^2}\Big)dW = (\sigma^2 - \mu)\,Y\,dt - \sigma Y\,dW.$$

So $Y$ is also GBM, with drift $\sigma^2 - \mu$ and volatility $\sigma$ (the minus sign on $dW$ just flips direction; the size is $\sigma$). Surprise: the drift is not simply $-\mu$ — there's an extra $+\sigma^2$ because $1/S$ is convex. In FX this is known as Siegel's paradox: both currencies can have positive expected returns against each other at the same time.

**Solution 5.** $L$ is GBM with drift $2\mu$ and volatility $2\sigma$. From Step 6, $\ln(L_T/L_0) = (2\mu - \tfrac12(2\sigma)^2)T + 2\sigma W_T = (2\mu - 2\sigma^2)T + 2\sigma W_T$. Meanwhile $2\ln(S_T/S_0) = (2\mu - \sigma^2)T + 2\sigma W_T$. The difference is $\ln(L_T/L_0) - 2\ln(S_T/S_0) = -\sigma^2 T$, whatever the path of $W$. With $\sigma = 0.30$ and $T = 1$ that's $-0.09$: $L_T/L_0 = e^{-0.09}(S_T/S_0)^2$, so the leveraged ETF ends about 8.6% ($1 - e^{-0.09} \approx 0.086$) below what "doubling the stock's log return" would give. This is leveraged-ETF decay, and it's pure volatility drag.

**Solution 6.** $\tfrac12 \times 0.04 \times 10{,}000 \times 0.05 = 10$ per year, or $10/252 \approx 0.0397$ per trading day. Interpretation: on average, the curvature of the option position earns about 4 cents a day from the stock's random movement alone — gamma P&L. In Black–Scholes, theta charges the holder almost exactly this amount (plus a financing adjustment), which is why owning gamma costs time decay.
