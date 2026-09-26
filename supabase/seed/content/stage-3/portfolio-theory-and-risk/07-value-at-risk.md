---
title: "Value at Risk"
order: 7
est_minutes: 33
---

## Theory

Volatility is a great summary of *typical* fluctuation, but a bank's board, its regulator and its head of risk ask a blunter question: **"How much could we lose on a bad day?"** Value at Risk (VaR) was invented to answer that with one dollar number. It became the industry standard in the 1990s (J.P. Morgan's RiskMetrics made it famous), and every bank, broker and most hedge funds still report it daily. It is also widely misunderstood. This lesson builds it carefully, sign conventions included.

### Step 1: Losses, not returns — fix the sign convention first

Let $V$ be today's portfolio value and $\Delta V$ its change over the next period (the **P&L**, profit and loss). Risk people work with the **loss**:

$$L = -\Delta V$$

So a \$300,000 drop in value is a loss of $L = 300{,}000$ (positive), and a 100,000 gain is a loss of $L = -100{,}000$ (negative). Everything in this lesson is stated in terms of $L$, and **VaR is reported as a positive number representing a loss**. If you ever see a VaR written as negative (some systems quote the P&L quantile instead), translate it before comparing numbers — mixing the two conventions is a classic reporting error.

### Step 2: Define VaR in plain words, with one number

VaR needs two choices: a **confidence level** $\alpha$ (commonly 95% or 99%) and a **horizon** (commonly 1 day, or 10 days for regulatory capital). Then:

> The $\alpha$ VaR over a horizon is the loss level that is exceeded with probability at most $1 - \alpha$.

Concretely, "our 1-day 99% VaR is \$2 million" means: on 99\% of days, we expect to lose no more than 2 million; on roughly 1 day in 100, we expect to lose *more*. Formally, VaR is the $\alpha$-quantile of the loss distribution:

$$\text{VaR}_\alpha = \min\{\ell : P(L > \ell) \le 1 - \alpha\}$$

Notice what VaR is *not*: it's not the worst possible loss, and it says nothing about *how much* worse things get on that 1-in-100 day. We'll come back to this — it's VaR's central weakness.

### Step 3: Parametric (normal) VaR

The quickest method assumes returns are normally distributed. If the portfolio's return over the horizon has mean $\mu$ and volatility $\sigma$, then the loss $L = -rV$ is normal with mean $-\mu V$ and standard deviation $\sigma V$. The $\alpha$-quantile of a normal is its mean plus $z_\alpha$ standard deviations, where $z_\alpha$ is the standard normal quantile:

$$\text{VaR}_\alpha = V\,(z_\alpha\,\sigma - \mu)$$

The two quantiles you'll use constantly: $z_{0.95} \approx 1.645$ and $z_{0.99} \approx 2.326$. Over one day the mean return is tiny compared with volatility, so it's usually dropped:

$$\text{VaR}_\alpha \approx z_\alpha\,\sigma\,V$$

Worked number: a \$10,000,000 portfolio with daily volatility 1.2%.

- 95% 1-day VaR: $1.645 \times 0.012 \times 10{,}000{,}000 = 197{,}400$, i.e. \$197,400.
- 99% 1-day VaR: $2.326 \times 0.012 \times 10{,}000{,}000 = 279{,}120$, i.e. \$279,120.

![A bell-shaped loss distribution with its right tail shaded beyond the 99% VaR cutoff of about \$279k, marked as the boundary exceeded on only 1% of days](/diagrams/stage-3/portfolio-theory-and-risk/07-var-tail-cutoff.svg)

And where does $\sigma$ come from for a multi-asset portfolio? From Lesson 1: $\sigma = \sqrt{w^T\Sigma w}$. So parametric VaR is really just portfolio volatility, rescaled by a normal quantile — which means everything about diversification carries over. This approach is also called **variance-covariance VaR**.

### Step 4: Historical simulation VaR

Real returns are not normal: they have **fat tails** (extreme days are more frequent than the normal predicts). **Historical simulation** avoids assuming a distribution. The recipe:

1. Take the last $N$ days of market moves (often $N = 250$ or $500$).
2. Apply each historical day's moves to *today's* positions, giving $N$ hypothetical P&Ls.
3. Convert to losses, sort, and read off the quantile.

With 500 days and 99% confidence, 1% of 500 is 5, so VaR is roughly the 5th or 6th worst hypothetical loss (conventions differ: some take the 5th, some the 6th, some interpolate — any given report should say which). Historical VaR automatically captures fat tails and realistic correlations, *as long as* the window contains stressful days. Its weaknesses: it's only as good as the window (a calm two years produces a small VaR right before a crisis), and it jumps suddenly when a big day enters or leaves the window.

### Step 5: Monte Carlo VaR

The third method simulates thousands of possible scenarios from a model (e.g. multivariate normal or fatter-tailed distributions, with a covariance matrix from Lesson 9), fully revalues the portfolio in each, and takes the quantile of simulated losses. It's slower, but it's the only practical choice for books with options, whose P&L is non-linear in the underlying (a short option position's loss grows faster than linearly — the Stage 2 Greeks), so a simple $z\sigma V$ misses the shape.

### Step 6: Changing the horizon — the square-root-of-time rule and its caveats

Regulators have historically used a 10-day horizon, but it's easier to compute 1-day VaR. Under the same i.i.d. assumption as Sharpe annualization (Lesson 6), volatility over $h$ days is $\sqrt{h}$ times daily volatility, so with zero mean:

$$\text{VaR}_{h\text{-day}} = \sqrt{h}\;\text{VaR}_{1\text{-day}}$$

For $h = 10$: $\sqrt{10} \approx 3.162$, so a 279,120 1-day 99% VaR scales to about \$882,655.

Treat this as an approximation with known failure modes:
- **Volatility clustering**: calm and turbulent periods come in runs, so after a shock, the next 10 days are riskier than $\sqrt{10}$ times a calm-period daily estimate.
- **Autocorrelation**: trending losses make multi-day variance grow faster than $h$.
- **Mean isn't negligible** over long horizons: the mean grows like $h$ but volatility like $\sqrt{h}$, so eventually the drift matters.
- **Fat tails don't scale like normals**: quantiles of non-normal distributions don't follow $\sqrt{h}$ exactly.
- **Positions change**: the rule assumes you hold the same book for 10 days and can't cut losses — conservative in one way, but it ignores that in a crisis you *can't* always sell (liquidity risk).

### Step 7: Backtesting and VaR's big flaw

**Backtesting** checks whether a VaR model is honest. Count **exceptions**: days where the actual loss exceeded that day's VaR. With 99% VaR over 250 days, you expect about $250 \times 0.01 = 2.5$ exceptions. Too many means the model underestimates risk; far too few can mean it's too conservative (wasting capital). The Basel framework formalized this as a "traffic light": 0–4 exceptions in 250 days is green, 5–9 yellow (capital add-on), 10 or more red.

And the big flaw: VaR can **punish diversification**. A good risk measure should satisfy **subadditivity**: the risk of two positions combined should be no more than the sum of their separate risks, $\rho(A + B) \le \rho(A) + \rho(B)$. VaR can violate this (Example 3). It also ignores tail *size*: two portfolios with the same 99% VaR can have wildly different losses on the worst 1% of days. Lesson 8's Expected Shortfall fixes both problems — which is why the Basel Committee's newer market-risk rules (the Fundamental Review of the Trading Book) moved capital calculations from VaR to Expected Shortfall.

## Examples

**Example 1: Parametric VaR for a two-asset book.**
A desk holds \$5,000,000 of equities (daily volatility 1.5\%) and 3,000,000 of bonds (daily volatility 0.5\%), with correlation −0.2. Work in dollar volatilities: equities $5{,}000{,}000 \times 0.015 = 75{,}000$; bonds $3{,}000{,}000 \times 0.005 = 15{,}000$. Dollar variance of P&L:

$$75{,}000^2 + 15{,}000^2 + 2(-0.2)(75{,}000)(15{,}000) = 5.625 \times 10^9 + 2.25 \times 10^8 - 4.5 \times 10^8 = 5.4 \times 10^9$$

Dollar volatility $\sqrt{5.4 \times 10^9} \approx 73{,}485$. 99% 1-day VaR $\approx 2.326 \times 73{,}485 \approx 170{,}925$, i.e. about 170,900. If you added the two positions' standalone VaRs, you'd get $2.326 \times (75{,}000 + 15{,}000) = 209{,}340$: the negative correlation saves about \$38,000 of VaR.

*Why this matters on a desk:* desk-level VaR limits are set on the *combined* number, so a trader who adds a position negatively correlated with the book can actually reduce the desk's VaR usage while adding a trade.

**Example 2: Historical vs. normal VaR on fat-tailed data.**
Simulate 500 days of fat-tailed returns (Student-t with 3 degrees of freedom, scaled to about 1% daily volatility) on a \$1,000,000 position, and compare methods:

```python
import numpy as np

rng = np.random.default_rng(5)
V = 1_000_000
nu = 3
returns = rng.standard_t(nu, 500) * 0.01 / np.sqrt(nu / (nu - 2))
losses = -returns * V                     # positive = loss

sigma = returns.std(ddof=1)
for alpha, z in [(0.95, 1.645), (0.99, 2.326)]:
    hist = np.quantile(losses, alpha)
    normal = z * sigma * V
    print(f"{alpha:.0%}  historical VaR = {hist:,.0f}   normal VaR = {normal:,.0f}")
print(f"worst day loss = {losses.max():,.0f}")
```

```
95%  historical VaR = 14,672   normal VaR = 14,425
99%  historical VaR = 30,168   normal VaR = 20,397
worst day loss = 46,558
```

At 95% the two methods nearly agree (\$14,672 vs 14,425). At 99\% the normal model says 20,397, but the historical quantile is 30,168 — the normal assumption understates the 1-in-100-day loss by about a third, because it doesn't know the tails are fat. And the worst single day (\$46,558) was more than twice the normal 99% VaR, a reminder that VaR is a threshold, not a worst case.

*Why this matters on a desk:* this gap between the "body" and the "tail" of the distribution is why most banks rely on historical or Monte Carlo VaR rather than a pure normal model, and why after 2008 regulators added "stressed VaR", calibrated on a period of significant market stress.

**Example 3: VaR is not subadditive.**
Two independent bonds, each worth 100, each with a 4% chance of defaulting (loss 100) and otherwise no loss. For one bond, $P(L > 0) = 0.04 \le 0.05$, so its 95% VaR is **0**: the loss exceeds 0 with probability below 5%. Hold both: $P(\text{no default}) = 0.96^2 = 0.9216$, $P(\text{exactly one}) = 2(0.04)(0.96) = 0.0768$, $P(\text{both}) = 0.0016$. Now $P(L > 0) = 0.0784 > 0.05$, while $P(L > 100) = 0.0016 \le 0.05$, so the 95% VaR is **100**. Combined VaR (100) exceeds the sum of standalone VaRs (0 + 0). VaR says the diversified portfolio is riskier than the two concentrated pieces — nonsense that a desk could exploit by splitting a book across traders to hide risk.

## Problems

**Problem 1.** A \$20,000,000 portfolio has daily volatility 0.9%. Compute the 1-day 95% and 99% parametric VaR (zero mean), and the 10-day 99% VaR using the square-root-of-time rule.

**Problem 2.** A \$1,000,000 position has expected daily return 0.05% and daily volatility 1%. Compute the 95% 1-day VaR *with* the mean included. How much does including the mean change the answer compared with ignoring it?

**Problem 3.** A risk report lists "1-day 99% VaR: −\$4.2m" for one desk and "\$3.9m" for another. A colleague concludes the first desk is less risky because its number is lower. What's wrong with that reasoning?

**Problem 4.** Over 250 trading days, a bank's 99% 1-day VaR model had 7 exceptions. How many were expected? Which Basel traffic-light zone is this? The probability of 7 or more exceptions if the model were correct is about 1.4% — what do you conclude?

**Problem 5.** A 250-day historical window contains these 6 largest losses (in \$ thousands): 820, 610, 590, 540, 505, 480. Using the convention "95\% VaR = the $0.05N$-th largest loss" and "99\% VaR = the $0.01N$-th largest loss" (rounding down), what are the 99% VaR and, if you are also told the 12th and 13th largest losses are 355 and 340, the 95% VaR?

**Problem 6.** Give two specific reasons why the square-root-of-time rule might *understate* 10-day risk for a portfolio immediately after a market shock.

## Solutions

**Solution 1.** Dollar volatility: $0.009 \times 20{,}000{,}000 = 180{,}000$. 95%: $1.645 \times 180{,}000 = 296{,}100$, i.e. 296,100. 99%: $2.326 \times 180{,}000 = 418{,}680$, i.e. 418,680. 10-day 99%: $\sqrt{10} \times 418{,}680 \approx 3.1623 \times 418{,}680 \approx 1{,}323{,}982$, about \$1.32 million.

**Solution 2.** $\text{VaR} = V(z\sigma - \mu) = 1{,}000{,}000 \times (1.645 \times 0.01 - 0.0005) = 1{,}000{,}000 \times 0.01595 = 15{,}950$, i.e. 15,950. Ignoring the mean gives 16,450. The difference, 500, is about 3\% of the VaR — small at a 1-day horizon, which is why the mean is usually dropped. (Over a year, with mean growing like $h$ and volatility like $\sqrt{h}$, it would matter much more.)

**Solution 3.** The two numbers use different sign conventions. The "−\$4.2m" is almost certainly quoted as a P&L quantile (a loss written as a negative P&L), while "3.9m" follows the loss convention. In the standard loss convention, the first desk's VaR is 4.2m, which is *larger* than \$3.9m, so it's the riskier desk. Always normalize to "VaR = positive loss" before comparing.

**Solution 4.** Expected: $250 \times 0.01 = 2.5$. Seven exceptions falls in the yellow zone (5–9). If the model were correct, seeing 7 or more would happen only about 1.4% of the time, so it is strong evidence the model *underestimates* risk — e.g. volatility estimate too low, fat tails ignored, or correlations off. The bank would face a capital add-on and should investigate the model.

**Solution 5.** $N = 250$. 99%: $0.01 \times 250 = 2.5$, rounded down to 2, so the 2nd largest loss: 610 thousand. 95%: $0.05 \times 250 = 12.5$, rounded down to 12, so the 12th largest: \$355 thousand. (Another convention — rounding up, or interpolating — would give somewhat different answers. With only 250 observations the 99% estimate rests on 2–3 data points, which is why historical 99% VaR is so noisy.)

**Solution 6.** (1) **Volatility clustering**: after a shock, volatility tends to stay elevated for days or weeks, so the next 10 days' volatility is larger than $\sqrt{10}$ times a daily volatility estimated mostly from calmer data. (2) **Autocorrelation / momentum in losses**: forced selling and deleveraging after a shock make losses trend over several days, so multi-day variance grows faster than linearly in $h$. A third reason: **liquidity** — after a shock, positions may not be sellable at quoted prices, so realized losses over 10 days can exceed what a static model predicts.
