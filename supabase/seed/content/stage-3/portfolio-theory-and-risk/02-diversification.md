---
title: "Diversification: Why Combining Assets Reduces Risk"
order: 2
est_minutes: 28
---

## Theory

"Don't put all your eggs in one basket" is folk wisdom. In quant finance it is a precise, quantitative statement with a precise limit: diversification removes some risk completely, and leaves some risk that no amount of diversification can touch. Knowing exactly which risk is which is the foundation of the next three lessons (optimization, CAPM, factor models).

### Step 1: The simplest case — two identical, unrelated coins

Imagine two assets, each with volatility $\sigma = 0.30$ (30% a year), and a correlation of exactly zero: knowing what one did tells you nothing about the other. Put half your money in each. Using the two-asset formula from Lesson 1 with $\rho = 0$, the cross term disappears:

$$\sigma_p^2 = (0.5)^2(0.09) + (0.5)^2(0.09) = 0.045, \qquad \sigma_p = \sqrt{0.045} \approx 0.2121$$

You went from 30% to about 21.2% volatility while keeping the same expected return (if both assets have the same $\mu$). Why? In any given year, one asset's bad luck is often partly offset by the other's good luck. They don't cancel perfectly, but they cancel *on average*. Notice $0.2121 = 0.30/\sqrt{2}$ — hold that thought.

### Step 2: Scale up to $N$ unrelated assets

Now spread money equally over $N$ uncorrelated assets, each with volatility $\sigma$. Each weight is $1/N$, and with no cross terms the variance is just $N$ copies of $(1/N)^2\sigma^2$:

$$\sigma_p^2 = N \cdot \frac{1}{N^2}\sigma^2 = \frac{\sigma^2}{N}, \qquad \sigma_p = \frac{\sigma}{\sqrt{N}}$$

With 4 assets, volatility halves. With 100, it falls to one tenth. With enough truly independent bets, risk goes to zero. This is exactly the logic of an insurance company, or a casino: each individual bet is risky, but thousands of independent bets add up to a very predictable total. It is also the logic of a statistical-arbitrage desk that runs hundreds of small, roughly independent trades rather than a few big ones.

### Step 3: The catch — real assets are correlated

Stocks are not independent coins. When the economy weakens, most stocks fall together. Let's model that with an **average pairwise correlation** $\rho$: every pair of assets has correlation $\rho$, and every asset has volatility $\sigma$. With equal weights $1/N$, there are $N$ variance terms and $N(N-1)$ cross terms, each worth $(1/N)^2\rho\sigma^2$. Adding them up:

$$\sigma_p^2 = \frac{\sigma^2}{N} + \left(1 - \frac{1}{N}\right)\rho\,\sigma^2$$

Read the two pieces separately. The first, $\sigma^2/N$, shrinks to zero as you add assets — that is the diversifiable part from Step 2. The second, $(1 - 1/N)\rho\sigma^2$, does *not* shrink; it grows slightly toward $\rho\sigma^2$. So as $N \to \infty$:

$$\sigma_p^2 \to \rho\,\sigma^2, \qquad \sigma_p \to \sqrt{\rho}\,\sigma$$

A concrete number: stocks with $\sigma = 0.30$ and average correlation $\rho = 0.2$.

| $N$ | $\sigma_p$ |
|---|---|
| 1 | 0.3000 |
| 2 | 0.2324 |
| 10 | 0.1587 |
| 100 | 0.1368 |
| 1000 | 0.1344 |

The floor is $\sqrt{0.2} \times 0.30 \approx 0.1342$. Most of the benefit arrives with the first 10–30 names; after that, adding stocks barely helps. This is why a portfolio of 1,000 stocks is still about as volatile as the stock market itself.

![Two curves of portfolio volatility against number of stocks: an uncorrelated case falling all the way toward zero, and a realistic ρ=0.2 case dropping sharply at first then flattening onto a dotted systematic floor well above zero](/diagrams/stage-3/portfolio-theory-and-risk/02-diversification-curve.svg)

### Step 4: Name the two kinds of risk

Step 3 splits every asset's risk into two parts, and these names are used everywhere in the industry:

- **Idiosyncratic risk** (also called **specific** or **diversifiable** risk): the part unique to one asset — a failed drug trial, a CEO scandal, a factory fire. It is uncorrelated across assets, so it averages away in a large portfolio. It is the $\sigma^2/N$ term.
- **Systematic risk** (also called **market** or **non-diversifiable** risk): the part shared by all assets — recessions, interest-rate shocks, panics. It shows up as correlation, and it survives any amount of diversification. It is the $\rho\sigma^2$ floor.

This split has a big consequence, which Lesson 4 turns into a theory: since anyone can remove idiosyncratic risk for free by holding many assets, markets should not *pay* you for bearing it. Only systematic risk should earn a risk premium.

### Step 5: Correlation below zero — hedging

So far $\rho \ge 0$. If two assets are negatively correlated, the cross term in $\sigma_p^2 = w_A^2\sigma_A^2 + w_B^2\sigma_B^2 + 2w_Aw_B\rho\sigma_A\sigma_B$ becomes negative and actively subtracts risk. In the extreme $\rho = -1$, the two assets move in exact lockstep in opposite directions, and you can make the risk vanish entirely. With $\rho = -1$ the variance is a perfect square, $(w_A\sigma_A - w_B\sigma_B)^2$, which is zero when $w_A\sigma_A = w_B\sigma_B$. With $w_A + w_B = 1$:

$$w_A = \frac{\sigma_B}{\sigma_A + \sigma_B}$$

For $\sigma_A = 0.20$ and $\sigma_B = 0.30$, that gives $w_A = 0.6$ — the more volatile asset gets the smaller weight. Real assets are never exactly at $-1$, but this is the principle behind every **hedge**: pair a position with something that moves against it. A long stock position hedged with a short index future, or an equity book with some government bonds, is diversification using negative (or engineered negative) correlation.

### Step 6: The warning every risk manager learns the hard way

Diversification depends on correlations, and correlations are not constants. In calm markets, average stock correlations might sit around 0.2–0.3. In a crash — 2008, March 2020 — they can jump well above 0.5 as everyone sells everything at once. Plug $\rho = 0.6$ into the Step 3 formula with $N = 50$ and $\sigma = 0.30$: portfolio volatility is about 0.234, compared with about 0.139 at $\rho = 0.2$ — roughly 1.7 times as much risk, *exactly* when you least want it. The folk version: "correlations go to one in a crisis." Lesson 8 (stress testing) exists largely because of this.

## Examples

**Example 1: How much does the 21st stock help?**
Stocks with $\sigma = 0.35$, average correlation $\rho = 0.25$. Compare $N = 20$ and $N = 21$ equal-weighted:

$$\sigma_p^2(20) = \frac{0.1225}{20} + \frac{19}{20}(0.25)(0.1225) = 0.006125 + 0.02909375 = 0.03521875$$

$$\sigma_p^2(21) = \frac{0.1225}{21} + \frac{20}{21}(0.25)(0.1225) \approx 0.0058333 + 0.0291667 = 0.035$$

Volatilities: $\sqrt{0.03521875} \approx 0.18767$ and $\sqrt{0.035} \approx 0.18708$. The 21st stock cuts volatility by less than 0.06 percentage points. The floor is $\sqrt{0.25}(0.35) = 0.175$.

*Why this matters on a desk:* concentrated fund managers justify holding 20–30 names precisely because the marginal diversification benefit of name #50 is tiny, while every extra name dilutes their best ideas.

**Example 2: Simulating the diversification curve.**
Rather than trust the formula, simulate it. Each stock's daily return is a shared market shock plus its own independent noise, calibrated so each stock has daily volatility about 0.02 and pairwise correlation 0.2:

```python
import numpy as np

rng = np.random.default_rng(42)
T, N_max = 5000, 200
sigma, rho = 0.02, 0.2
market = rng.normal(0, np.sqrt(rho) * sigma, size=(T, 1))
noise = rng.normal(0, np.sqrt(1 - rho) * sigma, size=(T, N_max))
returns = market + noise              # T days x N_max stocks

for N in [1, 5, 20, 100, 200]:
    port = returns[:, :N].mean(axis=1)  # equal-weighted portfolio
    theory = np.sqrt(sigma**2 / N + (1 - 1/N) * rho * sigma**2)
    print(f"N={N:>3}  simulated={port.std():.5f}  formula={theory:.5f}")
```

```
N=  1  simulated=0.02001  formula=0.02000
N=  5  simulated=0.01204  formula=0.01200
N= 20  simulated=0.00976  formula=0.00980
N=100  simulated=0.00913  formula=0.00912
N=200  simulated=0.00904  formula=0.00903
```

Simulation and formula agree up to sampling noise, and both flatten out near the floor $\sqrt{0.2}(0.02) \approx 0.00894$.

**Example 3: Building a zero-risk pair.**
Asset X has $\sigma_X = 0.10$, asset Y has $\sigma_Y = 0.25$, and $\rho = -1$. Zero-variance weights: $w_X = 0.25/(0.10 + 0.25) = 0.25/0.35 \approx 0.714$, $w_Y \approx 0.286$. Check: $w_X\sigma_X \approx 0.0714$ and $w_Y\sigma_Y \approx 0.0714$ — equal, so $(w_X\sigma_X - w_Y\sigma_Y)^2 = 0$. With zero risk, no-arbitrage (Stage 2) says this portfolio must earn exactly the risk-free rate; if it earned more, you could borrow at the risk-free rate and buy it for a riskless profit.

## Problems

**Problem 1.** Assets each have volatility 40% and are mutually uncorrelated. What is the volatility of an equal-weighted portfolio of 4 of them? Of 16? How many would you need to get volatility down to 5%?

**Problem 2.** A portfolio equally weights 25 stocks, each with volatility 35% and average pairwise correlation 0.25. Compute the portfolio volatility, and split its variance into the diversifiable part and the systematic part. What is the lowest volatility achievable with more stocks of this type?

**Problem 3.** Two assets have volatilities 12% and 18% and correlation $-1$. Find the fully invested weights that make the portfolio riskless.

**Problem 4.** A 50-stock equal-weighted portfolio holds stocks with volatility 30%. Compute its volatility when the average correlation is 0.2 and when it is 0.6. Express the second as a multiple of the first, and explain what this implies for a risk model calibrated only on calm-market data.

**Problem 5.** Explain in your own words why, in a market where many investors hold large diversified portfolios, you should not expect to earn a higher expected return just for holding a stock with lots of idiosyncratic risk.

## Solutions

**Solution 1.** With zero correlation, $\sigma_p = \sigma/\sqrt{N}$. For $N = 4$: $0.40/2 = 0.20$. For $N = 16$: $0.40/4 = 0.10$. For 5%: $0.40/\sqrt{N} = 0.05 \Rightarrow \sqrt{N} = 8 \Rightarrow N = 64$.

**Solution 2.** $\sigma^2 = 0.1225$. Diversifiable part: $\sigma^2/N = 0.1225/25 = 0.0049$. Systematic part: $(1 - 1/25)(0.25)(0.1225) = 0.96 \times 0.030625 = 0.0294$. Total variance $0.0343$, so $\sigma_p = \sqrt{0.0343} \approx 0.1852$, about 18.5%. The floor as $N \to \infty$ is $\sqrt{0.25} \times 0.35 = 0.175$, i.e. 17.5%. With 25 stocks you are already within about one percentage point of the best achievable.

**Solution 3.** $w_1 = \sigma_2/(\sigma_1 + \sigma_2) = 0.18/0.30 = 0.6$ and $w_2 = 0.4$. Check: $w_1\sigma_1 = 0.072 = w_2\sigma_2$, so $\sigma_p = |w_1\sigma_1 - w_2\sigma_2| = 0$.

**Solution 4.** Using $\sigma_p^2 = \sigma^2/N + (1 - 1/N)\rho\sigma^2$ with $\sigma^2 = 0.09$, $N = 50$:

- $\rho = 0.2$: $0.0018 + 0.98(0.2)(0.09) = 0.0018 + 0.01764 = 0.01944$, so $\sigma_p \approx 0.1394$.
- $\rho = 0.6$: $0.0018 + 0.98(0.6)(0.09) = 0.0018 + 0.05292 = 0.05472$, so $\sigma_p \approx 0.2339$.

Ratio: $0.2339/0.1394 \approx 1.68$. A risk model calibrated on calm data (low $\rho$) would understate the portfolio's crisis risk by roughly 40% ($1 - 1/1.68$). Any position sizes or leverage set from that model would be too large precisely in the scenario that matters most — which is why risk managers stress correlations separately rather than trusting a single historical estimate.

**Solution 5.** Idiosyncratic risk can be removed almost for free by spreading money across many assets, as Step 3 showed. A diversified investor considering the stock doesn't care about its idiosyncratic risk, because in their portfolio it averages away. If the stock offered an extra return for that risk, diversified investors would happily buy it (getting the extra return without really bearing the risk), which would push its price up and its expected return back down. So in equilibrium, prices only compensate for risk that cannot be diversified away — systematic risk. This is the core idea behind CAPM in Lesson 4.
