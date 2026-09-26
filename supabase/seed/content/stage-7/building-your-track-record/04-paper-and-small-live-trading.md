---
title: "Paper Trading and Small Live Trading: Measuring Yourself Honestly"
order: 4
est_minutes: 35
---

## Theory

Lesson 1 said paper-trading records are weak *evidence* for other people. They are still extremely useful for *you* — as long as you measure yourself honestly. And a small real-money account, run with discipline, is one of the few ways a student can learn how markets feel and build a record that's actually verifiable. This lesson is about running both properly: what to log, which numbers to compute, how much a short record can tell you, and how to keep live trading small enough to be safe.

### Step 1: Paper first, then small live — and why both

**Paper trading** is free and risk-free, so it's the right place to test whether your rules are even executable: do you actually get signals, can you follow them on time, does the logic behave as expected? **Small live trading** — real money, sized so that losing all of it wouldn't hurt your life — adds what paper can't: real fills, real costs and real emotions.

A sensible path is: backtest (see Backtesting & Strategy Evaluation), then a few months of paper trading with *exactly* the same rules, then small live trading. At each stage, compare to the previous one. The gap between them is information.

### Step 2: Write the rules down before you start

Before the first trade, write a short **trading plan** in a timestamped place (a Git commit works well — see Lesson 1):

- What you trade and why you expect an edge.
- Entry and exit rules, precise enough that someone else could follow them.
- Position sizing and a maximum loss per trade and per month.
- How long you'll run it before judging it, and which metrics you'll use.

Then keep a **trade journal**: for every trade, the time, instrument, size, price, the reason, and later the exit and result. Include the losers and the trades you skipped. An incomplete journal is worthless, because you'll unconsciously remember the good trades.

### Step 3: The core metrics

Compute these from your periodic (daily or monthly) returns. They all come from Sharpe Ratio and Performance Metrics in Portfolio Theory & Risk:

- **Total and average return.**
- **Volatility**: the standard deviation of returns, annualized with $\sqrt{12}$ for monthly data or $\sqrt{252}$ for daily data.
- **Sharpe ratio**: average excess return over volatility, annualized the same way.
- **Maximum drawdown**: the worst peak-to-trough fall in account value.
- **Hit rate and payoff ratio**: the fraction of trades that make money, and the average win divided by the average loss. A 40% hit rate is fine if winners are twice the size of losers.

For a small personal account you can usually ignore the risk-free rate at first, but say so when you report numbers.

### Step 4: How much can a short record tell you?

Recall from Lesson 1: the measured Sharpe has standard error about $1/\sqrt{T}$, with $T$ in years, and the t-statistic is about $\widehat{\text{SR}}\sqrt{T}$. Rearranging, the record length needed for an expected t-statistic of 2 is

$$T = \left(\frac{2}{\text{SR}}\right)^2 \text{ years}.$$

| True Sharpe | Years needed | Months needed |
|---|---|---|
| 0.5 | 16 | 192 |
| 1.0 | 4 | 48 |
| 1.5 | 1.78 | about 21 |
| 2.0 | 1 | 12 |

Read this table carefully. A few months of results — good or bad — tell you very little about your true edge. What they *do* tell you quickly is whether you follow your rules, whether costs are what you assumed, and whether the strategy behaves like the backtest.

![Histogram of one-year measured Sharpe for a true Sharpe of 1: 5th percentile âˆ’0.63, 95th percentile 2.66](/diagrams/stage-7/building-your-track-record/04-realized-sharpe-distribution.svg)

### Step 5: Expect bad periods even with a real edge

The flip side: a genuinely good strategy will often look bad over short windows. If yearly returns are roughly normal, the probability that a strategy with true Sharpe SR loses money over $T$ years is about

$$P(\text{loss}) \approx P\left(Z < -\text{SR}\sqrt{T}\right)$$

where $Z$ is a standard normal variable. For a true Sharpe of 1 over one year: $P(Z < -1) \approx 0.16$ — about one year in six is a losing year. Over 6 months: $P(Z < -0.71) \approx 0.24$. So one bad quarter is not a reason to abandon a well-founded strategy, and one good quarter is not a reason to triple your size. Decide in advance (Step 2) how long you'll run it.

### Step 6: Compare live to paper to backtest

The most useful single analysis for a student trader is the **degradation table**: the same metrics for backtest, paper and live, side by side. Typical findings:

- Live returns lower than paper by roughly the cost you pay per trade times your number of trades — confirming your cost assumptions, or showing they were too optimistic.
- Live trades entered later than the rules said, because you hesitated. That's execution slippage caused by you.
- Paper returns far below backtest, pointing to overfitting (see Overfitting and Multiple Testing).

Each gap has a cause, and finding it is exactly the skill a trading desk wants.

### Step 7: Keep live trading small and safe

Small live trading is education, not a way to get rich. Guidelines:

- **Only risk money you can afford to lose entirely.** Assume you might.
- **Size positions by risk, not by conviction.** A common rule: risk at most about 1% of the account on a single trade. If your stop-loss (the price at which you'll exit a losing trade) is a fixed distance below your entry, the position size is (account × risk fraction) ÷ (stop distance as a fraction of price).
- **Avoid leverage and short options** until you deeply understand their tail risk (see Options, Greeks & Volatility).
- **Set a monthly loss limit** — if you hit it, stop and review rather than trying to win it back.

Following these rules visibly in your journal is itself valuable evidence of the discipline trading firms look for.

## Examples

### Example 1: A year of monthly results

Twelve monthly returns (%): 1.2, −0.8, 2.1, 0.4, −1.5, 1.8, 0.9, −0.3, 1.1, −2.0, 1.6, 0.7. Ignoring the risk-free rate:

- Mean monthly return: 0.433%. Sample standard deviation: 1.316%.
- Monthly Sharpe: $0.433 / 1.316 \approx 0.329$; annualized: $0.329 \times \sqrt{12} \approx 1.14$.
- Compounding the returns gives a total of about 5.23% for the year.
- The worst drawdown is the −2.0% month (from the account's peak after month 9), so maximum drawdown is 2.0%.
- t-statistic: $1.14 \times \sqrt{1} = 1.14$ — encouraging, but not significant.

### Example 2: How long until you know?

You believe your strategy has a true Sharpe of 1.5. The expected time to reach $t = 2$ is $(2/1.5)^2 \approx 1.78$ years, about 21 months. That's the honest horizon to write in your trading plan — not "three months".

### Example 3: Simulating a true Sharpe of 1

What does one year of results from a strategy with true annual Sharpe exactly 1 look like? Simulate 10,000 years of daily returns:

```python
import numpy as np

rng = np.random.default_rng(7)
n_paths, days = 10_000, 252
mu, sigma = 0.10 / 252, 0.10 / np.sqrt(252)   # true annual Sharpe = 1

r = rng.normal(mu, sigma, size=(n_paths, days))
sharpe = r.mean(axis=1) / r.std(axis=1, ddof=1) * np.sqrt(252)

print(f"median realized Sharpe: {np.median(sharpe):.2f}")
print(f"5th-95th percentile:    {np.percentile(sharpe, 5):.2f} to {np.percentile(sharpe, 95):.2f}")
print(f"share of losing years:  {(r.sum(axis=1) < 0).mean():.3f}")
```

```
median realized Sharpe: 1.01
5th-95th percentile:    -0.63 to 2.66
share of losing years:  0.157
```

The same true skill produces measured Sharpe ratios anywhere from about −0.6 to 2.7, and a losing year about 16% of the time — matching $P(Z < -1) \approx 0.16$ from Step 5.

## Problems

**Problem 1.** How many months of returns does a strategy with true Sharpe 0.8 need for its expected t-statistic to reach 2?

**Problem 2.** After 6 months of live trading your measured annualized Sharpe is 2.4. Compute the approximate t-statistic. Is it significant at the $t = 2$ level? What should you do next?

**Problem 3.** A strategy has true Sharpe 1. Using the normal approximation, what is the probability it loses money over a 6-month period? (Use $P(Z < -0.707) \approx 0.24$.) What is the practical lesson?

**Problem 4.** Eight monthly returns (%): 3.0, −2.0, 1.5, −4.0, 2.5, 0.5, −1.0, 3.5. Ignoring the risk-free rate, compute the mean monthly return, the sample standard deviation, the annualized Sharpe ratio, the total compounded return and the maximum drawdown.

**Problem 5.** Your account holds 5,000 euros. You risk at most 1% of the account per trade, and your stop-loss is 4% below the entry price. What is the maximum position size? If the stop is instead 2.5% below entry?

**Problem 6.** Your backtest showed an average of 12 bp per trade, paper trading showed 10 bp, and live trading shows 3 bp over 150 trades. Give three plausible causes of the gaps and, for each, the data from your journal that would confirm or rule it out.

## Solutions

**Solution 1.** $T = (2/0.8)^2 = 6.25$ years $= 75$ months.

**Solution 2.** $T = 0.5$, so $t \approx 2.4 \times \sqrt{0.5} \approx 1.70$ — not significant at the 2 level. Next: keep following the pre-written plan at the same size, keep logging, and check the degradation versus paper and backtest. At a true Sharpe near 2.4 you'd expect to reach $t = 2$ after about $(2/2.4)^2 \approx 0.69$ years, a few more months. Don't scale up on six months of data.

**Solution 3.** $P(Z < -1 \times \sqrt{0.5}) = P(Z < -0.707) \approx 0.24$ — roughly one six-month period in four is a loss, even with a genuinely good strategy (true Sharpe 1). Lesson: judge a strategy over the horizon set in your plan, not on one bad half-year; and conversely don't over-trust one good half-year.

**Solution 4.**
- Mean: $(3.0 - 2.0 + 1.5 - 4.0 + 2.5 + 0.5 - 1.0 + 3.5)/8 = 4.0/8 = 0.5\%$ per month.
- Squared deviations from 0.5: 6.25, 6.25, 1, 20.25, 4, 0, 2.25, 9; sum 49. Divide by $n - 1 = 7$: 7. Standard deviation $\sqrt{7} \approx 2.646\%$.
- Annualized Sharpe: $(0.5 / 2.646) \times \sqrt{12} \approx 0.189 \times 3.464 \approx 0.65$.
- Compounded value: 1.03, 1.0094, 1.02454, 0.98356, 1.00815, 1.01319, 1.00306, 1.03816. Total return about 3.82%.
- Maximum drawdown: from the peak of 1.03 (month 1) to the trough of 0.98356 (month 4): $0.98356 / 1.03 - 1 \approx -4.51\%$, so 4.51%.

With 8 months, $t \approx 0.65 \times \sqrt{8/12} \approx 0.53$ — no evidence either way yet.

**Solution 5.** Risk budget: $5000 \times 0.01 = 50$ euros. With a 4% stop, position size $= 50 / 0.04 = 1250$ euros (a stop-out loses $1250 \times 0.04 = 50$). With a 2.5% stop: $50 / 0.025 = 2000$ euros. A tighter stop allows a larger position for the same risk.

**Solution 6.** Plausible causes and checks:
1. **Costs higher than assumed** (backtest → live): compare actual fill prices and fees in the journal to the prices your rules used; if the average shortfall per trade is around 7–9 bp, costs explain most of the gap.
2. **Execution delay or hesitation** (paper → live): compare the timestamp when each signal fired to the actual entry time; if live entries are systematically late and the price has already moved, you're paying for the delay.
3. **Overfitting or regime change** (backtest → paper): the smaller 12 → 10 bp gap could be noise, but if you re-run the backtest on the paper-trading period and it also shows about 10 bp, the backtest period was just more favourable; if the backtest on that period still shows 12 bp, look for differences between the backtest logic and what you actually traded.

Also note 150 trades is a small sample: compute the standard error of the per-trade mean (standard deviation of per-trade returns divided by $\sqrt{150}$) before concluding the gaps are real.
