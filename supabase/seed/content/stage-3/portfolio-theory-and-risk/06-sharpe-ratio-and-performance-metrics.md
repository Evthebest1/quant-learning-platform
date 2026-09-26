---
title: "Sharpe Ratio and Performance Metrics"
order: 6
est_minutes: 32
---

## Theory

Suppose two funds pitch you. Fund X returned 20% last year; Fund Y returned 10%. Which is better? You can't tell yet. If X got its 20% by taking wild bets with 40% volatility, while Y made 10% with 8% volatility, then Y is arguably far better: with modest leverage you could turn Y into something with X's risk and much more return. Performance only means something *relative to the risk taken*. This lesson covers the standard risk-adjusted metrics used to judge strategies, traders and funds: Sharpe, Sortino, information ratio and maximum drawdown — and how to annualize them correctly.

### Step 1: Excess return — measure the reward above cash

Any investor can earn the **risk-free rate** $r_f$ by holding Treasury bills, with no risk. So the reward for taking risk is the return *above* that: the **excess return**, $r - r_f$. If a strategy returns 7% in a year when T-bills pay 3%, its excess return is 4%. A strategy that returns 3% in that year has earned nothing for its risk.

### Step 2: The Sharpe ratio

The **Sharpe ratio** divides the average excess return by the volatility of excess returns:

$$\text{SR} = \frac{\bar{r} - r_f}{\sigma}$$

where $\bar{r}$ is the average return and $\sigma$ the standard deviation (of excess returns; for short periods, the volatility of $r$ and of $r - r_f$ are practically the same). It answers: **how much excess return do I get per unit of volatility?** Fund X: $(0.20 - 0.03)/0.40 = 0.425$. Fund Y: $(0.10 - 0.03)/0.08 = 0.875$. Y wins clearly.

Why is this the right comparison? Lesson 3 showed that mixing a portfolio with cash (or borrowing to lever it) moves you along a straight line whose slope is exactly the Sharpe ratio, and **leverage doesn't change the Sharpe ratio** — doubling a position doubles both its excess return and its volatility. So an investor who likes Y's Sharpe but wants more return can lever Y up. At 40% volatility (5 times leverage), Y would have excess return $0.875 \times 0.40 = 0.35$, far above X's 0.17 at the same risk. (Real leverage has costs and limits, but the principle drives how multi-manager hedge funds allocate capital.)

Rough reference points for annual Sharpe ratios: broad stock markets have historically been around 0.3–0.5 over long periods; a sustained 1.0 is good for a fund; above 2 over many years is rare and deserves scrutiny (either real skill in a small, capacity-limited strategy, or hidden risk — see Step 7).

### Step 3: Annualization — the square-root-of-time rule

Returns are often measured daily, but Sharpe ratios are quoted annually. How do you convert? Assume daily returns are **independent and identically distributed** (i.i.d.): each day's return is drawn from the same distribution, unaffected by other days. There are about 252 trading days in a year. Then:

- **Mean scales linearly**: the annual mean excess return is the sum of 252 daily means, $252\,\mu_d$.
- **Variance scales linearly too** (variances of independent variables add): annual variance $= 252\,\sigma_d^2$. So **volatility scales with the square root**: $\sigma_{\text{ann}} = \sqrt{252}\,\sigma_d$.

Put them together:

$$\text{SR}_{\text{ann}} = \frac{252\,\mu_d}{\sqrt{252}\,\sigma_d} = \sqrt{252}\,\text{SR}_{d}$$

Worked number: daily mean excess return 0.0004 and daily volatility 0.01 give a daily Sharpe of 0.04 and an annual Sharpe of $0.04 \times \sqrt{252} \approx 0.635$. For monthly data use $\sqrt{12}$; for weekly, $\sqrt{52}$.

The i.i.d. assumption matters. If returns are positively **autocorrelated** (good days tend to follow good days), variance grows *faster* than linearly and $\sqrt{252}$ overstates the annual Sharpe. This is common for strategies holding illiquid assets whose prices are smoothed, and it's one of the first things a careful allocator checks.

### Step 4: Sortino ratio — only penalize the bad volatility

Volatility treats a +5% day and a −5% day as equally "risky." Investors don't feel that way. The **Sortino ratio** replaces volatility with **downside deviation**, which only counts returns below a target (usually 0 excess return):

$$\sigma_{\text{down}} = \sqrt{\frac{1}{n}\sum_{t=1}^{n}\min(r_t - r_f,\,0)^2}, \qquad \text{Sortino} = \frac{\bar{r} - r_f}{\sigma_{\text{down}}}$$

Positive excess returns contribute zero to the sum; negative ones contribute their square. (Note the divisor is the total count $n$, not just the number of bad periods — conventions vary, so always check which one a report uses.) A strategy with frequent small losses and occasional big gains (like buying options) looks better on Sortino than on Sharpe; one with steady gains and rare large losses looks worse.

### Step 5: Information ratio — performance relative to a benchmark

Most professional managers aren't judged against cash but against a **benchmark**, such as the S&P 500 for a US equity fund. The **active return** is the fund's return minus the benchmark's, and **tracking error** is the volatility of active returns — how far the fund strays from the benchmark. The **information ratio** is:

$$\text{IR} = \frac{\overline{r_p - r_b}}{\sigma(r_p - r_b)}$$

A fund that beats its benchmark by 2% a year with 4% tracking error has $\text{IR} = 0.5$ — generally considered good for a long-only manager. IR annualizes by $\sqrt{252}$ exactly like Sharpe.

A useful link to statistics: $\text{IR} \times \sqrt{\text{years}}$ is approximately the t-statistic that the manager's true active return is above zero. With $\text{IR} = 0.5$, you need about $(2/0.5)^2 = 16$ years of data to reach $t \approx 2$. Skill is very hard to prove from track records.

### Step 6: Maximum drawdown — the pain metric

Volatility-based metrics hide the path. **Drawdown** at time $t$ is how far the portfolio value sits below its highest value so far (its running peak):

$$\text{DD}_t = \frac{V_t}{\max_{s \le t} V_s} - 1$$

**Maximum drawdown (MDD)** is the worst (most negative) drawdown over the whole history, usually quoted as a positive percentage. If a fund goes 100 → 120 → 90 → 125, its peak before the fall was 120 and its trough 90, so MDD is $90/120 - 1 = -25\%$, reported as 25%.

![A NAV line zigzagging up and down against a dashed running-peak line, with the gap between them shaded — widest at the deepest drawdown, where the NAV falls furthest below its prior peak](/diagrams/stage-3/portfolio-theory-and-risk/06-nav-and-drawdown.svg)

Drawdowns matter because losses compound asymmetrically: after a 25% loss you need a $1/0.75 - 1 \approx 33\%$ gain to get back; after a 50% loss, 100%. They also matter practically: many funds have drawdown limits (lose 10% from peak and capital gets cut), and investors redeem after deep drawdowns regardless of Sharpe. The **Calmar ratio** (annual return divided by MDD) combines return with this path-based risk.

### Step 7: Traps that make metrics lie

- **Short samples**: a Sharpe ratio estimated from one year of data has a standard error of roughly 1 (in annual units). A "Sharpe of 2" from 12 months might really be 1, or 3.
- **Hidden tail risk**: strategies that sell out-of-the-money options earn small, steady premiums with tiny volatility — a spectacular Sharpe — until a crash wipes out years of gains in a week. Sharpe assumes volatility captures risk; with fat tails it doesn't. Lessons 7 and 8 add tail-focused measures.
- **Backtest overfitting**: try 100 strategies and the best one will have an impressive Sharpe by pure luck. Quants discount backtested Sharpe ratios heavily for the number of variations tried.

## Examples

**Example 1: Sharpe and Sortino by hand from monthly returns.**
Five monthly returns: 2%, −1%, 3%, 1%, −0.5%. Monthly risk-free rate 0.2%. Excess returns: $0.018, -0.012, 0.028, 0.008, -0.007$.

- Mean excess: $(0.018 - 0.012 + 0.028 + 0.008 - 0.007)/5 = 0.035/5 = 0.007$.
- Sample standard deviation: squared deviations from 0.007 are $0.000121, 0.000361, 0.000441, 0.000001, 0.000196$, summing to $0.00112$. Divide by $n - 1 = 4$: $0.00028$. Square root: $\approx 0.016733$.
- Monthly Sharpe: $0.007/0.016733 \approx 0.4183$. Annualized: $0.4183 \times \sqrt{12} \approx 1.449$.
- Downside deviation: only $-0.012$ and $-0.007$ count. $\sqrt{(0.000144 + 0.000049)/5} = \sqrt{0.0000386} \approx 0.006213$.
- Monthly Sortino: $0.007/0.006213 \approx 1.127$. Annualized: $\approx 3.903$.

Sortino is much higher than Sharpe here because most of the volatility came from *upside* months. And with five data points, neither number deserves much trust (Step 7).

**Example 2: Maximum drawdown from a NAV series.**
A fund's net asset value (NAV) at month-ends: 100, 110, 105, 120, 90, 95, 125, 118. Running peak: 100, 110, 110, 120, 120, 120, 125, 125. Drawdowns ($V/\text{peak} - 1$): 0, 0, −4.5%, 0, −25%, −20.8%, 0, −5.6%. Maximum drawdown: 25% (from 120 down to 90). The fund's final value is 18% above its start, but an investor who bought at the peak of 120 was down a quarter of their money one month later.

*Why this matters on a desk:* risk managers at multi-manager funds track each trader's drawdown from peak in real time; hitting a limit (often 5–10%) typically means the trader's capital is cut in half, or the book is closed.

**Example 3: A full metrics report in numpy.**
Simulated daily returns for a strategy and its benchmark over 4 years, with a 0.0001 daily risk-free rate:

```python
import numpy as np

rng = np.random.default_rng(11)
T, rf = 1008, 0.0001
bench = rng.normal(0.0003, 0.011, T)
strat = 0.0002 + 0.9 * bench + rng.normal(0, 0.004, T)

ex = strat - rf
sharpe = ex.mean() / ex.std(ddof=1) * np.sqrt(252)
downside = np.sqrt(np.mean(np.minimum(ex, 0) ** 2))
sortino = ex.mean() / downside * np.sqrt(252)
active = strat - bench
ir = active.mean() / active.std(ddof=1) * np.sqrt(252)

nav = np.cumprod(1 + strat)
drawdown = nav / np.maximum.accumulate(nav) - 1
mdd = -drawdown.min()

print(f"annual return (mean*252): {strat.mean() * 252:.4f}")
print(f"annual vol:               {strat.std(ddof=1) * np.sqrt(252):.4f}")
print(f"Sharpe:   {sharpe:.3f}")
print(f"Sortino:  {sortino:.3f}")
print(f"IR:       {ir:.3f}")
print(f"Max drawdown: {mdd:.4f}")
```

```
annual return (mean*252): 0.1557
annual vol:               0.1728
Sharpe:   0.755
Sortino:  1.104
IR:       0.531
Max drawdown: 0.1940
```

The same return stream produces several quite different-looking numbers. Always report which metric, which annualization and which sample period — and read any single number with its caveats.

## Problems

**Problem 1.** A strategy's daily excess returns have mean 0.0003 and standard deviation 0.008. Compute the daily Sharpe ratio, the annualized mean excess return, the annualized volatility and the annualized Sharpe ratio (252 trading days).

**Problem 2.** Fund A returned 12% with 15% volatility; Fund B returned 8% with 6% volatility; the risk-free rate is 3%. Compute both Sharpe ratios. If you levered B to 15% volatility (borrowing at the risk-free rate), what return would you expect?

**Problem 3.** A manager reports a monthly Sharpe ratio of 0.3. What is the annualized figure? State the assumption you're making, and one situation where it would overstate the true annual Sharpe.

**Problem 4.** A portfolio's value path is 200, 230, 210, 250, 175, 190, 240. Find the maximum drawdown and the percentage gain needed, from the trough, to get back to the previous peak.

**Problem 5.** A fund's active returns versus its benchmark average 2% per year with 4% annual tracking error. Compute its information ratio. Roughly how many years of track record would you need before the t-statistic of its active return reaches about 2?

**Problem 6.** A strategy sells deep out-of-the-money put options every month. For five years it earns about 1% per month with monthly volatility of 0.5%. Compute its annualized Sharpe ratio (ignore the risk-free rate) and explain why this number is misleading.

## Solutions

**Solution 1.** Daily Sharpe: $0.0003/0.008 = 0.0375$. Annual mean: $252 \times 0.0003 = 0.0756$. Annual volatility: $\sqrt{252} \times 0.008 \approx 0.1270$. Annual Sharpe: $0.0756/0.1270 \approx 0.595$, the same as $0.0375 \times \sqrt{252} \approx 0.595$.

**Solution 2.** A: $(0.12 - 0.03)/0.15 = 0.6$. B: $(0.08 - 0.03)/0.06 \approx 0.833$. Levering B to 15% volatility means leverage $0.15/0.06 = 2.5$: excess return $2.5 \times 0.05 = 0.125$, total return $0.03 + 0.125 = 0.155$, i.e. 15.5% — beating A's 12% at identical volatility, which is exactly what B's higher Sharpe ratio promised.

**Solution 3.** $0.3 \times \sqrt{12} \approx 1.039$. The assumption is that monthly returns are i.i.d. (in particular, uncorrelated across months). If returns are positively autocorrelated — e.g. a fund holding illiquid assets whose prices are marked with a lag and so move smoothly — the annual variance is larger than $12\times$ the monthly variance, and $\sqrt{12}$ overstates the annual Sharpe.

**Solution 4.** Running peak: 200, 230, 230, 250, 250, 250, 250. Drawdowns: 0, 0, $210/230 - 1 \approx -8.7\%$, 0, $175/250 - 1 = -30\%$, $190/250 - 1 = -24\%$, $240/250 - 1 = -4\%$. Maximum drawdown: 30%. Recovery from 175 to 250: $250/175 - 1 \approx 0.4286$, a 42.9% gain.

**Solution 5.** $\text{IR} = 0.02/0.04 = 0.5$. The t-statistic is about $\text{IR} \times \sqrt{\text{years}}$, so $0.5\sqrt{Y} = 2$ gives $\sqrt{Y} = 4$, $Y = 16$ years. Most funds don't survive that long, which is why allocators lean heavily on process and economic rationale, not just track record.

**Solution 6.** Monthly Sharpe $= 0.01/0.005 = 2$; annualized $2 \times \sqrt{12} \approx 6.93$ — an absurdly good number. It's misleading because the strategy's real risk isn't visible in five calm years: selling puts means a small steady premium in normal markets and a huge loss in a crash (the puts go deep in-the-money). Volatility measured over a sample with no crash says almost nothing about that tail. A single month like October 1987 or March 2020 can erase years of gains. The high Sharpe is the *price* of that hidden tail risk, not evidence of skill — which is why tail measures (VaR, Expected Shortfall, stress tests) exist.
