---
title: "Expected Shortfall and Stress Testing"
order: 8
est_minutes: 32
---

## Theory

Lesson 7 ended with two problems with VaR: it says nothing about *how bad* the worst days are, and it can penalize diversification. This lesson covers the two tools risk managers use to fill those gaps. **Expected Shortfall** is a better single number for tail risk, and it is now the basis of bank capital rules for market risk. **Stress testing** gives up on single numbers and asks directly: "what happens to us in *this specific* disaster?"

### Step 1: The question VaR can't answer, with numbers

Two portfolios both have a 99% 1-day VaR of \$1 million. On the worst 1% of days:

- Portfolio A typically loses \$1.1–1.3 million.
- Portfolio B usually loses about \$1.1 million, but occasionally \$8 million (it's short deep out-of-the-money options).

VaR calls them equally risky. Any trader can see they aren't. The missing information is: **given that we're in the bad tail, how much do we lose on average?**

### Step 2: Define Expected Shortfall

**Expected Shortfall (ES)**, also called **Conditional VaR (CVaR)**, at confidence $\alpha$ is the average loss on the days when the loss is at or beyond the VaR:

$$\text{ES}_\alpha = E\big[L \mid L \ge \text{VaR}_\alpha\big]$$

(for continuous loss distributions; for discrete ones there's a slightly more careful definition, which we'll use in Example 3). Like VaR, ES is reported as a **positive loss**, with the same $L = -\Delta V$ convention from Lesson 7. Since it averages losses that are all at least VaR, it's always true that $\text{ES}_\alpha \ge \text{VaR}_\alpha$.

In words: VaR is the *door* to the tail; ES is the *average room size* behind the door.

![The same loss distribution as Lesson 7, with the tail beyond VaR shaded and a second dashed line further right marking ES, the average loss within that shaded tail](/diagrams/stage-3/portfolio-theory-and-risk/08-es-vs-var.svg)

### Step 3: ES from data — historical Expected Shortfall

The historical recipe is a one-line extension of historical VaR: sort the hypothetical losses, take the worst $(1-\alpha)N$ of them, and average. With 500 days at 97.5%, $(1 - 0.975) \times 500 = 12.5$, so average roughly the worst 12 or 13 losses (again, conventions differ; state yours). Because it uses *all* the tail observations rather than just one, historical ES reflects how large the extreme losses are — but that also makes it sensitive to the one or two largest days in the window, and it is noisy, since the tail is by definition a small sample.

### Step 4: ES for a normal distribution

If losses are normal with zero mean and standard deviation $\sigma V$, the tail average has a closed form. Let $z_\alpha$ be the standard normal quantile and $\varphi$ the standard normal density $\varphi(z) = \frac{1}{\sqrt{2\pi}}e^{-z^2/2}$. Then:

$$\text{ES}_\alpha = \sigma V\,\frac{\varphi(z_\alpha)}{1 - \alpha}$$

Where does this come from? ES is the average of $L$ over the tail region $L \ge z_\alpha\sigma V$, which has probability $1 - \alpha$. For a standard normal $Z$, $\int_{z}^{\infty} t\,\varphi(t)\,dt = \varphi(z)$ (differentiate $-\varphi$ to check: $\varphi'(t) = -t\varphi(t)$). Dividing by the tail probability $1-\alpha$ gives the average, and scaling by $\sigma V$ converts to dollars.

The multipliers you'll see most (compare with VaR's $z_\alpha$):

| $\alpha$ | VaR multiplier $z_\alpha$ | ES multiplier $\varphi(z_\alpha)/(1-\alpha)$ |
|---|---|---|
| 95% | 1.645 | 2.063 |
| 97.5% | 1.960 | 2.338 |
| 99% | 2.326 | 2.665 |

Notice that 97.5% ES ($2.338\sigma$) is almost exactly 99% VaR ($2.326\sigma$) for a normal distribution. That's deliberate: when the Basel Committee replaced 99% VaR with **97.5% ES** for market-risk capital (the Fundamental Review of the Trading Book), it picked a level that gives about the same number *if returns were normal* — but a larger number when the tails are fat, which is exactly when it should be larger.

Worked number: the \$10,000,000 portfolio from Lesson 7 with daily volatility 1.2\% has 97.5\% ES $= 2.338 \times 0.012 \times 10{,}000{,}000 = 280{,}560$, i.e. 280,560, next to a 99\% VaR of \$279,120.

### Step 5: Why ES is "coherent"

In 1999, Artzner, Delbaen, Eber and Heath listed four properties a sensible risk measure $\rho$ should have. They called such measures **coherent**:

- **Monotonicity**: if portfolio A always loses at least as much as B, then $\rho(A) \ge \rho(B)$.
- **Translation invariance**: adding \$c of cash reduces risk by exactly \$c.
- **Positive homogeneity**: doubling a position doubles its risk.
- **Subadditivity**: $\rho(A + B) \le \rho(A) + \rho(B)$ — merging never creates extra risk.

VaR satisfies the first three but fails subadditivity (Lesson 7, Example 3). ES satisfies all four. Subadditivity isn't academic: it's what lets a bank set risk limits per desk and know the firm-wide risk is no more than the sum of the desk limits. With VaR, splitting a risky book across two desks can make each desk's VaR look tiny.

ES's weaknesses: it needs more data in the tail (so it's harder to estimate precisely), and it's harder to backtest than VaR, since you can't just count exceptions.

### Step 6: Stress testing — pick the disaster, compute the damage

VaR and ES are both **statistical**: they summarize a distribution estimated from the past. But the worst events are often ones the recent data never contained. **Stress testing** takes a different approach: specify a concrete scenario — a set of market moves — and revalue the portfolio under it. No probabilities needed.

Three kinds of scenario:

1. **Historical scenarios**: replay a real crisis. The October 19, 1987 crash (the S&P 500 fell about 20% in one day), the 2008 Lehman collapse, the March 2020 COVID sell-off. Credible because they happened.
2. **Hypothetical scenarios**: design a plausible shock that hasn't happened, e.g. "yields +200 basis points, equities −25%, dollar +10%." Useful for risks specific to today's book or today's world.
3. **Reverse stress tests**: work backwards. "What scenario would lose us enough to breach our capital or be forced to close?" This finds the portfolio's specific weak points rather than testing generic disasters.

For a simple portfolio you can compute scenario P&L with **sensitivities** (first-order approximations):
- Equity position with value $V$ and beta $\beta$: $\text{P\&L} \approx \beta\,V\,\Delta_{\text{mkt}}$, where $\Delta_{\text{mkt}}$ is the market's return in the scenario.
- Bond position with value $V$ and (modified) duration $D$: $\text{P\&L} \approx -D\,V\,\Delta y$, where $\Delta y$ is the change in yield (so rising yields cause losses).
- Foreign-currency position worth $V$ (in home currency): $\text{P\&L} \approx V\,\Delta_{\text{FX}}$.

For books with options, first-order approximations aren't enough (gamma matters in large moves), so the whole book is fully revalued in each scenario.

### Step 7: How stress tests are used

Regulators run system-wide stress tests on large banks (the US Federal Reserve's annual tests, the European Banking Authority's exercises) and set capital requirements partly on the results. Inside firms, stress losses have their own limits alongside VaR/ES limits: a desk might be within its VaR limit but blocked from a trade because it would lose too much in the "2008 replay" scenario. The key discipline is that **stress tests should include correlation breakdowns** — scenarios where normally-hedging positions move against you together (Lesson 2, Step 6) — since that's where statistical models fail most.

## Examples

**Example 1: Same VaR, different ES.**
Using the normal multipliers, a \$50,000,000 portfolio with daily volatility 0.8\% (dollar volatility 400,000) has 99\% VaR $2.326 \times 400{,}000 = 930{,}400$, 97.5\% ES $2.338 \times 400{,}000 = 935{,}200$, and 99\% ES $2.665 \times 400{,}000 = 1{,}066{,}000$.

Now suppose a second portfolio has the same 99% VaR of \$930,400 but its 12 worst losses in a 500-day window average 1,700,000, driven by a few short-option blow-ups. Its historical 97.5\% ES of about 1.7 million — nearly double the normal portfolio's \$935,200 — flags the difference VaR hid.

*Why this matters on a desk:* under ES-based limits, the option seller's tail is charged for what it is, and the desk needs roughly twice as much risk capital to hold it.

**Example 2: Historical VaR and ES on fat-tailed data, versus the normal formula.**
Simulate 500 days of fat-tailed (Student-t) returns on a \$1,000,000 position, then compute the 97.5% historical VaR, the historical ES (average of the losses at or beyond it), and the normal-formula ES from Step 4:

```python
import numpy as np

rng = np.random.default_rng(5)
V = 1_000_000
nu = 3
returns = rng.standard_t(nu, 500) * 0.01 / np.sqrt(nu / (nu - 2))
losses = -returns * V                     # positive = loss

alpha = 0.975
var_hist = np.quantile(losses, alpha)
tail = losses[losses >= var_hist]
es_hist = tail.mean()

sigma = returns.std(ddof=1)
z = 1.959964
phi = np.exp(-z**2 / 2) / np.sqrt(2 * np.pi)
es_normal = sigma * V * phi / (1 - alpha)

print(f"tail days used: {len(tail)}")
print(f"97.5% historical VaR: {var_hist:,.0f}")
print(f"97.5% historical ES:  {es_hist:,.0f}")
print(f"97.5% normal ES:      {es_normal:,.0f}")
```

```
tail days used: 13
97.5% historical VaR: 20,300
97.5% historical ES:  28,664
97.5% normal ES:      20,500
```

This uses the same simulated fat-tailed returns as Lesson 7, Example 2. The normal model's 97.5% ES (\$20,500) is almost identical to the *historical VaR* (20,300) — so a normal-based ES would suggest the tail is no worse than the VaR threshold. The actual average of the 13 worst days is \$28,664, about 40% higher. ES computed from the data sees the fat tail; ES computed from a normal assumption inherits the normal's blind spot. ES is only as good as the distribution you feed it.

**Example 3: ES restores subadditivity for the default example.**
Back to the two independent bonds from Lesson 7 (each worth 100, 4% default probability, loss 100 on default). At 95%, ES averages the worst 5% of outcomes by probability.

- One bond: the worst 5% consists of the 4% default state (loss 100) plus 1% of the no-default state (loss 0). $\text{ES} = (0.04 \times 100 + 0.01 \times 0)/0.05 = 80$.
- Both bonds: loss 200 with probability 0.0016, loss 100 with probability 0.0768. The worst 5% is all of the 0.0016 plus 0.0484 of the loss-100 state: $\text{ES} = (0.0016 \times 200 + 0.0484 \times 100)/0.05 = (0.32 + 4.84)/0.05 = 103.2$.

Combined ES (103.2) $\le$ sum of standalone ES ($80 + 80 = 160$). Subadditivity holds, and ES correctly recognizes that holding two independent bonds is *less* risky than holding two bonds' worth of concentrated exposure — the opposite of what VaR said.

## Problems

**Problem 1.** A \$25,000,000 portfolio has normally distributed daily returns with zero mean and 1% daily volatility. Compute its 1-day 95% VaR, 95% ES, 99% VaR and 99% ES (use the multipliers from the table).

**Problem 2.** A 250-day historical window gives these 8 largest losses (\$ thousands): 950, 720, 640, 600, 560, 530, 505, 470. Compute the 97.5\% historical ES, using the convention "average the worst $\lfloor 0.025N \rfloor$ losses," and compare it with the 97.5\% VaR under the convention "VaR = the $\lfloor 0.025N \rfloor$-th largest loss."

**Problem 3.** Repeat Example 3 with a default probability of 3% instead of 4% (each bond worth 100, loss 100 on default, independent). Compute the 95% VaR and 95% ES of one bond and of the pair. Which measure is subadditive here?

**Problem 4.** A multi-asset portfolio holds \$6,000,000 of equities with beta 1.1, 4,000,000 of bonds with duration 7, and \$2,000,000 of euro-denominated assets (the home currency is the dollar). Estimate the P&L under two scenarios: (a) "inflation shock": equities −20%, yields +1.5 percentage points (0.015), euro −5%; (b) "flight to quality": equities −30%, yields −1 percentage point, euro −10%.

**Problem 5.** A fund has \$100,000,000 of equity exposure with portfolio beta 1.2 and a \$15,000,000 loss threshold at which its prime broker would cut its financing. Run a simple reverse stress test: what market decline triggers the threshold? What other scenario ingredient could trigger it sooner?

## Solutions

**Solution 1.** Dollar volatility: $0.01 \times 25{,}000{,}000 = 250{,}000$.
- 95% VaR: $1.645 \times 250{,}000 = 411{,}250$.
- 95% ES: $2.063 \times 250{,}000 = 515{,}750$.
- 99% VaR: $2.326 \times 250{,}000 = 581{,}500$.
- 99% ES: $2.665 \times 250{,}000 = 666{,}250$.

At each level, ES is about 15–25% above VaR for a normal distribution; for fat-tailed returns the gap would be larger.

**Solution 2.** $0.025 \times 250 = 6.25$, rounded down to 6. ES: average of the worst 6 losses: $(950 + 720 + 640 + 600 + 560 + 530)/6 = 4{,}000/6 \approx 666.7$, i.e. about 666,700. VaR: the 6th largest loss, 530,000. ES is about 26\% higher, driven largely by the single \$950,000 day, which VaR ignores entirely.

**Solution 3.** One bond: $P(L > 0) = 0.03 \le 0.05$, so 95% VaR $= 0$. ES: worst 5% is 3% at loss 100 plus 2% at loss 0: $(0.03 \times 100)/0.05 = 60$.
Pair: $P(\text{both}) = 0.03^2 = 0.0009$, $P(\text{exactly one}) = 2(0.03)(0.97) = 0.0582$. $P(L > 0) = 0.0591 > 0.05$ but $P(L > 100) = 0.0009 \le 0.05$, so 95% VaR $= 100$. ES: worst 5% is 0.0009 at 200 plus 0.0491 at 100: $(0.18 + 4.91)/0.05 = 101.8$.
VaR: $100 > 0 + 0$ — **not** subadditive. ES: $101.8 \le 60 + 60 = 120$ — subadditive.

**Solution 4.** (a) Equities: $1.1 \times 6{,}000{,}000 \times (-0.20) = -1{,}320{,}000$. Bonds: $-7 \times 4{,}000{,}000 \times 0.015 = -420{,}000$. Euro: $2{,}000{,}000 \times (-0.05) = -100{,}000$. Total: $-1{,}840{,}000$, a loss of about \$1.84 million — every leg loses, because in an inflation shock stocks *and* bonds fall together.
(b) Equities: $1.1 \times 6{,}000{,}000 \times (-0.30) = -1{,}980{,}000$. Bonds: $-7 \times 4{,}000{,}000 \times (-0.01) = +280{,}000$. Euro: $2{,}000{,}000 \times (-0.10) = -200{,}000$. Total: $-1{,}900{,}000$, a loss of \$1.9 million. The bonds hedge a bit here, but not much. Note that scenario (a), with a milder equity fall, loses almost as much as (b) because the usual stock-bond hedge breaks down — exactly the correlation failure stress tests are designed to catch.

**Solution 5.** Loss $\approx 1.2 \times 100{,}000{,}000 \times d$ for a market decline $d$. Setting this to 15,000,000: $d = 15/120 = 0.125$. A 12.5% market fall triggers the threshold. Things that could trigger it sooner: beta rising in a sell-off (e.g. to 1.5, which makes the threshold a 10% fall); losses on the specific names the fund holds beyond what beta predicts (a crowded-trade unwind); or the broker raising margin requirements at the same time, reducing the loss the fund can absorb. Reverse stress tests are most useful when they make you list these combinations explicitly.
