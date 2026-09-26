---
title: "Stochastic Differential Equations"
order: 6
est_minutes: 30
---

## Theory

You've now met one stochastic differential equation in detail — GBM, $dS = \mu S\,dt + \sigma S\,dW$ — and used Itô's lemma to solve it. This lesson steps back and looks at SDEs as a general language. Nearly every model a quant uses — for stocks, interest rates, volatility, spreads, credit — is written as an SDE. Once you can read one, identify its parts, and simulate it, you can work with any of them.

### Step 1: What an SDE says, in words

An **SDE** describes how a random quantity $X_t$ changes over the next instant:

$$dX_t = a(X_t, t)\,dt + b(X_t, t)\,dW_t.$$

- $a(X_t, t)$ is the **drift**: the expected rate of change per unit time, given where you are now.
- $b(X_t, t)$ is the **diffusion** (or volatility) coefficient: how much randomness is injected per unit of $\sqrt{\text{time}}$, given where you are now.
- $dW_t$ is a Brownian increment: mean 0, variance $dt$.

So over a short step $\Delta t$, the change in $X$ has mean about $a\,\Delta t$ and standard deviation about $|b|\sqrt{\Delta t}$. Both can depend on the current value of $X$ and on time. That dependence is what makes one model different from another.

### Step 2: What it means formally

Because Brownian paths have no derivative (Lesson 3), "$dX/dt$" doesn't exist, and an SDE is really shorthand for an integral equation:

$$X_t = X_0 + \int_0^t a(X_s, s)\,ds + \int_0^t b(X_s, s)\,dW_s.$$

The first integral is ordinary calculus. The second is an **Itô integral**: the limit of sums $\sum b(X_{t_i}, t_i)\,(W_{t_{i+1}} - W_{t_i})$ where $b$ is evaluated at the *start* of each small interval. That "start of the interval" convention is exactly what you saw numerically in Lesson 5, Example 2. Financially, it's natural: you choose your position (the $b$) *before* you see the market move (the $dW$) — no peeking into the future.

A useful consequence: the Itô integral has mean zero. Taking expectations of the equation above, $E[X_t] = X_0 + \int_0^t E[a(X_s,s)]\,ds$ — the noise term never shifts the average, only the drift does.

### Step 3: A small catalogue of models

Almost every model you'll meet is one of a handful of shapes. Here they are with what each $a$ and $b$ is trying to capture:

| Model | SDE | Behaviour | Used for |
|---|---|---|---|
| Arithmetic BM (Bachelier) | $dX = \mu\,dt + \sigma\,dW$ | constant dollar moves, can go negative | spreads, some rate models |
| Geometric BM | $dS = \mu S\,dt + \sigma S\,dW$ | constant *percentage* moves, stays positive | stocks, indices |
| Ornstein–Uhlenbeck | $dX = \theta(m - X)\,dt + \sigma\,dW$ | pulled back towards a level $m$ | spreads, rates (Vasicek) |
| CIR | $dr = \theta(m - r)\,dt + \sigma\sqrt{r}\,dW$ | pulled to $m$, noise shrinks near 0 | interest rates, variance |

Notice how each design choice is readable straight from the equation. In OU and CIR, the drift $\theta(m - X)$ is negative when $X$ is above $m$ and positive when below — a spring pulling back to $m$ (Lesson 7 is devoted to this). In CIR, the diffusion $\sigma\sqrt{r}$ shrinks as the rate approaches zero, which helps keep rates positive. You can combine pieces too: the **Heston model** uses GBM for the stock but lets its variance follow a CIR process, so volatility itself is random.

### Step 4: Solving an SDE — sometimes possible, usually not

"Solving" an SDE means expressing $X_t$ directly in terms of $W$, or at least knowing its distribution. A few models allow this:

- **Arithmetic BM:** just integrate: $X_t = X_0 + \mu t + \sigma W_t \sim \mathcal{N}(X_0 + \mu t,\; \sigma^2 t)$.
- **GBM:** Itô's lemma on $\ln S$ (Lesson 5) gives the log-normal solution.
- **OU:** a similar trick gives a normal distribution (Lesson 7).

For most realistic models (Heston, local volatility, anything with complicated $a$ and $b$) there's no closed form. Then you **simulate**.

### Step 5: Euler–Maruyama — simulating any SDE

The simplest recipe replaces every $d$ with a small finite step. Chop time into steps of size $\Delta t$ and, at each step, draw a fresh standard normal $Z$:

$$X_{k+1} = X_k + a(X_k, t_k)\,\Delta t + b(X_k, t_k)\,\sqrt{\Delta t}\,Z_k.$$

This is the **Euler–Maruyama scheme**. The $\sqrt{\Delta t}\,Z$ is a Brownian increment ($\mathcal{N}(0, \Delta t)$). It works for *any* SDE — you only need to be able to evaluate $a$ and $b$. It's the default tool for pricing path-dependent products and testing risk scenarios.

A concrete step with GBM: $S = 100$, $\mu = 0.08$, $\sigma = 0.20$, one trading day $\Delta t = 1/252$, and a draw $Z = 1.5$:

$$S_{\text{new}} = 100 + 100(0.08)\tfrac{1}{252} + 100(0.20)\sqrt{\tfrac{1}{252}}(1.5) \approx 100 + 0.0317 + 1.8898 = 101.9216.$$

### Step 6: The price of approximating — discretization error

Euler–Maruyama is only exact in the limit $\Delta t \to 0$. With a finite step it makes an error, because it freezes $a$ and $b$ at their start-of-step values for the whole step. Two practical lessons:

1. **The path error shrinks slowly.** For Euler–Maruyama, the typical pathwise error is proportional to $\sqrt{\Delta t}$ (called **strong order 1/2**).

![Log-log plot of Euler-Maruyama's average path error against steps per year, closely tracking a 1/√n reference slope: quadrupling the steps only halves the error](/diagrams/stage-3/stochastic-processes/06-euler-maruyama-convergence.svg)

Cutting the step size by 4 only halves the error — that's the flat-ish slope in the chart, not the steep drop you'd get from an exact scheme.
2. **Large steps can produce nonsense.** Euler on GBM can produce a negative price if the step return $\mu\Delta t + \sigma\sqrt{\Delta t}\,Z$ is below $-1$, something the true GBM can never do. Either take smaller steps or, better, simulate a transformed variable: for GBM, apply Euler to $\ln S$, which is an arithmetic BM and therefore simulated *exactly*.

The rule of thumb: **if a model has an exact solution, simulate from it; use Euler only when you must.** Lesson 9 uses the exact GBM scheme for this reason.

### Step 7: Reading an SDE like a trader

When a new model lands on your desk, ask three questions of the equation:

1. **Where does the drift push?** Towards a level (mean reversion), steadily in one direction (trend), or nowhere (martingale)?
2. **How does the noise scale with the level?** Constant ($\sigma$ — dollar moves), proportional ($\sigma S$ — percentage moves), or square-root ($\sigma\sqrt{r}$ — somewhere in between)?
3. **Can it go negative, and should it be allowed to?** Stock prices shouldn't; spreads and (as 2014–2022 in the euro area showed) interest rates can.

Those three answers tell you most of what matters about a model before you run a single simulation.

## Examples

**Example 1: Distribution of an arithmetic BM.**
A pairs-trading spread is modelled as $dX = 0.5\,dt + 2\,dW$ with $X_0 = 10$ (units: price points, time in years). Find the distribution of $X_4$.

Integrating directly: $X_4 = 10 + 0.5(4) + 2W_4$. Since $W_4 \sim \mathcal{N}(0, 4)$, $2W_4 \sim \mathcal{N}(0, 16)$. So $X_4 \sim \mathcal{N}(12, 16)$ — mean 12, standard deviation 4. The probability the spread is below zero in 4 years is $P(Z < -12/4) = P(Z < -3) \approx 0.0013$.

**Example 2: One Euler step of the CIR rate model.**
A short rate follows $dr = 0.5(0.04 - r)\,dt + 0.1\sqrt{r}\,dW$. Today $r = 0.03$. Take one monthly step ($\Delta t = 1/12$) with $Z = -0.8$.

Drift: $0.5(0.04 - 0.03)\tfrac{1}{12} \approx 0.000417$. Noise: $0.1\sqrt{0.03}\sqrt{1/12}(-0.8) = 0.1\sqrt{0.0025}(-0.8) = 0.1(0.05)(-0.8) = -0.004$. New rate:

$$r_{\text{new}} \approx 0.03 + 0.000417 - 0.004 = 0.026417.$$

The drift pulled the rate up (it's below the long-run level 0.04) but a negative shock outweighed it this month.

**Example 3: Measuring Euler's error against the exact GBM solution.**
Simulate 10,000 GBM paths, build the Euler approximation with 4, 16, 64, and 256 steps *on the same Brownian paths*, and compare with the exact $S_T$.

```python
import numpy as np

rng = np.random.default_rng(11)
S0, mu, sigma, T = 100.0, 0.08, 0.20, 1.0
n_paths, n_fine = 10_000, 256
dW = rng.normal(0.0, np.sqrt(T / n_fine), size=(n_paths, n_fine))
W_T = dW.sum(axis=1)
exact = S0 * np.exp((mu - 0.5 * sigma**2) * T + sigma * W_T)  # true S_T on each path

for n in [4, 16, 64, 256]:
    dt = T / n
    # group the fine increments so every scheme sees the SAME Brownian path
    dW_n = dW.reshape(n_paths, n, n_fine // n).sum(axis=2)
    S = np.full(n_paths, S0)
    for k in range(n):
        S = S + mu * S * dt + sigma * S * dW_n[:, k]      # Euler-Maruyama step
    print(n, round(np.mean(np.abs(S - exact)), 4))
```

Output:

```
4 1.169
16 0.6048
64 0.3067
256 0.1525
```

Each fourfold increase in steps roughly halves the average error — exactly the $\sqrt{\Delta t}$ (strong order 1/2) behaviour from Step 6. With 4 steps a year, the average path is off by more than a dollar; with daily-ish steps it's about 15 cents.

## Problems

**Problem 1.** For each SDE, identify the drift $a$ and diffusion $b$, and say whether the process can become negative: (a) $dX = -0.3\,dt + 1.5\,dW$; (b) $dS = 0.05 S\,dt + 0.25 S\,dW$; (c) $dr = 2(0.03 - r)\,dt + 0.01\,dW$.

**Problem 2.** Let $dX = -1\,dt + 3\,dW$ with $X_0 = 5$. Find the mean and standard deviation of $X_2$, and $P(X_2 > 5)$ (use $P(Z > 0.4714) \approx 0.3187$).

**Problem 3.** Take one Euler–Maruyama step for $dX = 2(1 - X)\,dt + 0.5\,dW$ from $X_0 = 1.4$ with $\Delta t = 0.01$ and $Z = 0.6$.

**Problem 4.** A GBM stock has $S_0 = 100$, $\mu = 0.05$, $\sigma = 0.80$ (a very volatile asset). Take a single Euler step of size $\Delta t = 1$ with $Z = -1.5$. Then compute the exact GBM value $S_1 = S_0\exp((\mu - \tfrac12\sigma^2) + \sigma Z)$ with the same $Z$. What goes wrong with Euler here?

**Problem 5.** Show that Euler–Maruyama is *exact* for arithmetic Brownian motion $dX = \mu\,dt + \sigma\,dW$, no matter how large the step size. Why doesn't the same argument work for GBM?

**Problem 6.** In the CIR model $dr = \theta(m - r)\,dt + \sigma\sqrt{r}\,dW$, the **Feller condition** $2\theta m \ge \sigma^2$ guarantees the rate never hits zero. Check it for $\theta = 0.5$, $m = 0.04$, $\sigma = 0.1$, and for $\theta = 0.2$, $m = 0.02$, $\sigma = 0.15$. Explain intuitively why a stronger pull ($\theta$), a higher target ($m$), or less noise ($\sigma$) all help.

## Solutions

**Solution 1.** (a) $a = -0.3$, $b = 1.5$: arithmetic BM with negative drift; can be negative. (b) $a = 0.05S$, $b = 0.25S$: GBM; stays positive. (c) $a = 2(0.03 - r)$, $b = 0.01$: OU (the Vasicek rate model) mean-reverting to 3%; noise doesn't shrink near zero, so it can go negative.

**Solution 2.** $X_2 = 5 - 2 + 3W_2$, and $3W_2 \sim \mathcal{N}(0, 18)$. Mean 3, SD $\sqrt{18} \approx 4.243$. $P(X_2 > 5) = P(Z > 2/4.243) = P(Z > 0.4714) \approx 0.3187$.

**Solution 3.** Drift: $2(1 - 1.4)(0.01) = -0.008$. Noise: $0.5\sqrt{0.01}(0.6) = 0.5(0.1)(0.6) = 0.03$. So $X_1 = 1.4 - 0.008 + 0.03 = 1.422$.

**Solution 4.** Euler: $S_1 = 100 + 100(0.05)(1) + 100(0.80)(1)(-1.5) = 100 + 5 - 120 = -15$. A negative stock price. Exact: $S_1 = 100\exp(0.05 - 0.32 - 1.2) = 100e^{-1.47} \approx 22.99$ — a big loss, but still positive. Euler failed because it applies a single linear step to a process that really compounds multiplicatively; over one huge step, a $-120\%$ linear move is possible, whereas true GBM compounds its losses and can only approach zero. Fixes: use many small steps, or simulate $\ln S$ (exact for GBM).

**Solution 5.** For ABM, the exact change over a step is $\mu\Delta t + \sigma(W_{t+\Delta t} - W_t)$, and the Brownian increment is exactly $\mathcal{N}(0, \Delta t)$, i.e. $\sqrt{\Delta t}\,Z$. Euler writes $X_{k+1} = X_k + \mu\Delta t + \sigma\sqrt{\Delta t}\,Z_k$ — identical. Euler's only approximation is freezing $a$ and $b$ at the start of each step; for ABM they are constants, so there's nothing to freeze. For GBM, $a = \mu S$ and $b = \sigma S$ change as $S$ moves *during* the step, and Euler ignores that, which creates the error.

**Solution 6.** First set: $2(0.5)(0.04) = 0.04 \ge 0.01 = 0.1^2$. Satisfied. Second set: $2(0.2)(0.02) = 0.008$ vs $0.15^2 = 0.0225$. Violated — the rate can touch zero. Intuition: near $r = 0$ the drift is about $\theta m$ (a push upward) while the noise is small but not zero. Strong pull and a high target make the upward push big; small $\sigma$ makes the random shoves that could knock the rate to zero small. The condition compares the two.
