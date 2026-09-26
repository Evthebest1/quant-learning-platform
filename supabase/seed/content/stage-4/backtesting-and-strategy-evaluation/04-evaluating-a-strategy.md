---
title: "Evaluating a Strategy: The Metrics That Matter"
order: 4
est_minutes: 32
---

## Theory

You've run a clean backtest with realistic costs. Now you have a column of daily returns. What do you look at? Sharpe Ratio and Performance Metrics (Portfolio Theory & Risk) already defined the Sharpe, Sortino and information ratios, maximum drawdown and the square-root-of-time rule. This lesson doesn't repeat them. It adds the metrics a strategy researcher uses on top: how *precise* the Sharpe estimate is, drawdown-based ratios, trade-level statistics like hit rate and profit factor, and turnover. Together they form the one-page "tear sheet" every desk expects.

### Step 1: A Sharpe ratio is an estimate, so give it an error bar

The Sharpe lesson noted that one year of data gives a Sharpe standard error of about 1. Here's where that comes from. Measure the Sharpe ratio per period (say per day) as $\widehat{\text{SR}}$ from $n$ observations. For roughly normal, independent returns, its standard error is approximately:

$$\text{SE}(\widehat{\text{SR}}) \approx \sqrt{\frac{1 + \tfrac{1}{2}\widehat{\text{SR}}^2}{n}}$$

For daily data the per-day Sharpe is small (0.06 for an annual Sharpe of 1), so the $\tfrac{1}{2}\text{SR}^2$ term is negligible, and $\text{SE} \approx 1/\sqrt{n}$. Annualise by multiplying by $\sqrt{252}$, with $n = 252 \times T$ for $T$ years:

$$\text{SE}_{\text{annual}} \approx \frac{\sqrt{252}}{\sqrt{252\,T}} = \frac{1}{\sqrt{T}}$$

Numbers: 4 years of data gives an annual Sharpe error of about 0.5. 25 years gives about 0.2. Notice that sampling more frequently doesn't help: daily versus monthly data over the same 4 years gives nearly the same error. Precision comes from *calendar time*, not from the number of data points. That's why a 2-year backtest can never prove much, however many trades it contains.

Fat tails and negative skew (common in strategies that sell insurance-like payoffs) make the error larger than this formula says.

![Band of plus or minus two standard errors around an observed Sharpe of 1.0, narrowing as years of data grow](/diagrams/stage-4/backtesting-and-strategy-evaluation/04-sharpe-error-vs-years.svg)

### Step 2: Drawdown-based ratios

Maximum drawdown (MDD) is a single worst event. Two ratios put it next to return:

- **Calmar ratio** $= \text{CAGR}/\text{MDD}$, where **CAGR** (compound annual growth rate) is the constant annual return that would take the starting capital to the ending capital: $\text{CAGR} = (V_{\text{end}}/V_0)^{1/T} - 1$.
- **Drawdown duration** (or "time under water"): the longest stretch between a peak and the moment it's recovered. Investors often find a 2-year recovery harder to tolerate than a deep but quick drop.

A warning: MDD grows with the length of the sample. A 20-year backtest will almost always show a deeper worst drawdown than a 3-year one of the same strategy, simply because it has had more chances. Only compare Calmar ratios over similar lengths. A rough rule of thumb for comparable scale: for a strategy with annual volatility $\sigma$, drawdowns of 2 to 3 times $\sigma$ over a decade are normal, not a sign of failure.

### Step 3: Hit rate

Now look at the returns trade by trade, or day by day while a position is on. The **hit rate** (win rate) is the fraction of trades (or days) that make money:

$$p = \frac{\#\,\text{winning trades}}{\#\,\text{trades}}$$

Hit rate alone says almost nothing about profitability. A trend-following strategy might win only 35% of its trades but make large gains on the winners. A mean-reversion strategy might win 70% of trades but lose big on the rest. What matters is hit rate *combined with* how much you make when you win versus lose.

### Step 4: Payoff ratio and expectancy

Let $\bar{W}$ be the average gain of winning trades and $\bar{L}$ the average loss of losing trades (as a positive number). The **payoff ratio** is $\bar{W}/\bar{L}$. The **expectancy**, the average profit per trade, is:

$$E = p\,\bar{W} - (1-p)\,\bar{L}$$

Numbers: $p = 0.35$, $\bar{W} = 3$, $\bar{L} = 1$ gives $E = 1.05 - 0.65 = 0.40$ per trade: profitable despite losing most of the time. Flip it: $p = 0.7$, $\bar{W} = 1$, $\bar{L} = 3$ gives $E = 0.7 - 0.9 = -0.2$: losing money despite winning most of the time.

The breakeven hit rate for a given payoff ratio $b = \bar{W}/\bar{L}$ solves $pb = 1 - p$, so $p^{*} = 1/(1+b)$. With a payoff ratio of 3, you only need to be right 25% of the time.

![Breakeven curve p = 1/(1+b) splitting hit rate vs payoff ratio into a money-making region above and a losing region below](/diagrams/stage-4/backtesting-and-strategy-evaluation/04-breakeven-hit-rate.svg)

### Step 5: Profit factor

The **profit factor** compresses the same information into one number: total gains divided by total losses.

$$\text{PF} = \frac{\sum \text{gains}}{\sum |\text{losses}|} = \frac{p\,\bar{W}}{(1-p)\,\bar{L}}$$

PF above 1 means the strategy makes money (before whatever costs aren't already included). Rough reference: for daily returns of a diversified strategy, a PF of 1.1 to 1.3 is typical of a decent strategy; for a per-trade PF in a single-name strategy, 1.5 to 2 is good. Very high values (above 3) on many trades usually mean something is wrong: lookahead, unrealistic fills, or a tiny sample.

### Step 6: Turnover and holding period

Lesson 3 defined daily turnover as the sum of absolute weight changes. Annualise by summing over a year. Turnover tells you two things:

- **Cost sensitivity**: annual cost drag $\approx$ annual turnover $\times$ cost per unit.
- **Holding period**: for a portfolio with gross exposure $G$ (the sum of absolute weights; 1 for a fully invested long-only or a 1-unit long/short book), each position is opened and closed once per round trip, costing 2 units of turnover per unit of exposure. So the average holding period is roughly

$$\text{holding period} \approx \frac{2G}{\text{annual turnover}} \text{ years}$$

Numbers: gross exposure 1 and annual turnover 50 give a holding period of $2/50 = 0.04$ years, about 10 trading days. This matters because the holding period should match the signal: a signal that predicts 3-month returns but is traded with a 10-day holding period is paying costs for nothing.

### Step 7: Look beyond the summary numbers

A few more views that experienced reviewers always check:

- **Equity curve on a log scale**, so that a 10% move looks the same size in year 1 and year 10.
- **Rolling Sharpe** (for example over 1 year): is performance steady, or did it all come from one period?
- **Return distribution**: skew and kurtosis. Negative skew with high kurtosis is the fingerprint of hidden tail risk.
- **Exposure**: correlation with the market and with common factors (Factor Models, Portfolio Theory & Risk). A "stat-arb" strategy with a market beta of 0.8 is mostly a stock index in disguise.
- **Performance by year and by asset**: concentration in one year or one instrument is a red flag (Lesson 7).

### Step 8: Putting it together on a desk

A typical internal review looks at the tear sheet in this order: net Sharpe with its error bar; maximum drawdown and duration; turnover and breakeven cost; hit rate and profit factor for consistency with the strategy's story (a trend strategy should have a low hit rate and high payoff ratio; if it doesn't, why?); then the stability views. The goal isn't one magic number; it's to check that every number tells the same, believable story.

## Examples

### Example 1: A full tear sheet in code

We simulate 5 years of a strategy that switches between long and short, plant a small real edge in the asset's returns (true annual Sharpe about 1.06), and compute the metrics.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(4)
n = 1260                                             # 5 years of daily data
pos = np.sign(pd.Series(rng.normal(size=n)).rolling(10).mean()).fillna(0.0)
held = pos.shift(1).fillna(0.0)                      # position actually held each day
asset = 0.0008 * held + pd.Series(rng.normal(0.0, 0.012, n))  # small planted edge
r = held * asset                                     # strategy daily returns

def evaluate(r, pos, periods=252):
    equity = (1 + r).cumprod()
    years = len(r) / periods
    cagr = equity.iloc[-1] ** (1 / years) - 1
    sharpe = np.sqrt(periods) * r.mean() / r.std()
    mdd = -(equity / equity.cummax() - 1).min()
    active = r[pos.shift(1).fillna(0.0) != 0]        # days with a position on
    wins, losses = active[active > 0], active[active < 0]
    return {
        "CAGR": cagr,
        "vol": r.std() * np.sqrt(periods),
        "Sharpe": sharpe,
        "maxDD": mdd,
        "Calmar": cagr / mdd,
        "hit rate": len(wins) / len(active),
        "profit factor": wins.sum() / -losses.sum(),
        "turnover/yr": pos.diff().abs().sum() / years,
    }

for k, v in evaluate(r, pos).items():
    print(f"{k:>13}: {v:.3f}")
```

```
         CAGR: 0.074
          vol: 0.182
       Sharpe: 0.485
        maxDD: 0.290
       Calmar: 0.256
     hit rate: 0.506
profit factor: 1.080
  turnover/yr: 61.400
```

Read it as a reviewer would. The true Sharpe we planted is about $0.0008/0.012 \times \sqrt{252} \approx 1.06$, but 5 years of noise produced an estimate of 0.485. With a standard error of about $1/\sqrt{5} \approx 0.45$, that miss is roughly 1.3 standard errors, entirely normal bad luck. A 29% drawdown at 18% volatility is about 1.6 times volatility, unremarkable. The daily hit rate is barely above 50% and the daily profit factor is 1.08: the edge per day is small, as it is for most real strategies. Turnover of 61 a year means a holding period of about $2/61.4 \approx 0.033$ years, roughly 8 trading days, and at 5 bp per unit, costs would take $61.4 \times 0.0005 \approx 3.1\%$ a year off the 7.4% CAGR.

### Example 2: Trade-level statistics by hand

A strategy made 10 trades with profits (in % of capital): +4, −1, −1, +3, −2, −1, +5, −1, −2, +1.

- Winners: +4, +3, +5, +1, so 4 wins; hit rate $p = 0.4$. Average win $\bar{W} = 13/4 = 3.25$.
- Losers: −1, −1, −2, −1, −1, −2, so 6 losses; total loss 8; average loss $\bar{L} = 8/6 \approx 1.333$.
- Payoff ratio $3.25/1.333 \approx 2.44$. Breakeven hit rate $1/(1 + 2.44) \approx 0.29$.
- Expectancy $0.4 \times 3.25 - 0.6 \times 1.333 = 1.3 - 0.8 = 0.5$ per trade.
- Profit factor $13/8 = 1.625$.

Check: 10 trades times 0.5 expectancy is 5, and total profit is $13 - 8 = 5$. This is the profile of a trend-follower: wrong more often than right, but with winners much bigger than losers.

### Example 3: Same Sharpe, different animals

Strategy A: annual Sharpe 1.0, hit rate 38%, payoff ratio 2.2, positive skew, max drawdown 15% at 10% volatility. Strategy B: annual Sharpe 1.0, hit rate 78%, payoff ratio 0.35, strongly negative skew, max drawdown 25% at 10% volatility.

Sharpe can't tell them apart, but a risk manager can. B wins most of the time and then occasionally gives back a lot at once, the signature of short-volatility or "picking up pennies" strategies. Its Sharpe standard error is larger than $1/\sqrt{T}$ suggests, because of the fat left tail, and its short history may simply not contain its worst event yet. Most desks would size B smaller than A, even at the same Sharpe.

## Problems

**Problem 1.** A backtest over 9 years reports an annual Sharpe of 0.8. Estimate its standard error and a rough 95% confidence interval. How many years would you need for the lower end of the interval to be above 0.3 (assuming the estimate stays at 0.8)?

**Problem 2.** A strategy has a hit rate of 45%. Its average winning trade makes 1.8 units and its average losing trade loses 1.2 units. Compute the expectancy, the profit factor, and the breakeven hit rate.

**Problem 3.** Capital grows from 100 to 190 over 6 years, with a maximum drawdown of 22%. Compute CAGR and the Calmar ratio.

**Problem 4.** A long/short portfolio has gross exposure 2 (100% long, 100% short) and annual turnover 24. Estimate the average holding period in trading days (252 per year). At 8 bp per unit of turnover, what is the annual cost drag?

**Problem 5.** A backtest of a new strategy shows a trade-level profit factor of 4.5 over 2,000 trades and a hit rate of 81%. The strategy is described as "short-term trend following." List two reasons to be suspicious.

## Solutions

**Solution 1.** $\text{SE} \approx 1/\sqrt{9} = 0.333$. 95% interval: $0.8 \pm 2 \times 0.333$, about 0.13 to 1.47. For the lower end to exceed 0.3 we need $0.8 - 2/\sqrt{T} > 0.3$, so $2/\sqrt{T} < 0.5$, $\sqrt{T} > 4$, $T > 16$ years.

**Solution 2.** Expectancy $= 0.45 \times 1.8 - 0.55 \times 1.2 = 0.81 - 0.66 = 0.15$ units per trade. Profit factor $= 0.81/0.66 \approx 1.227$. Payoff ratio $b = 1.8/1.2 = 1.5$, breakeven hit rate $= 1/(1 + 1.5) = 0.4$. At 45% the strategy is 5 percentage points above breakeven.

**Solution 3.** $\text{CAGR} = (190/100)^{1/6} - 1 = 1.9^{1/6} - 1$. Since $\ln 1.9 \approx 0.6419$, divided by 6 is $0.10698$, and $e^{0.10698} \approx 1.1129$: CAGR is about 11.3%. Calmar $\approx 0.1129/0.22 \approx 0.51$.

**Solution 4.** Holding period $\approx 2G/\text{turnover} = 2 \times 2/24 \approx 0.1667$ years, about $0.1667 \times 252 = 42$ trading days. Cost drag $= 24 \times 0.0008 = 0.0192$, about 1.9% a year.

**Solution 5.** (i) The profile contradicts the story: trend-following strategies normally have low hit rates and high payoff ratios. An 81% hit rate is typical of mean-reversion or of a lookahead bug (a signal partly computed from the return it trades). (ii) A per-trade profit factor of 4.5 over 2,000 trades is extraordinarily high; combined with a high hit rate, it suggests unrealistic fills (for example, limit orders assumed to fill on touch, Lesson 3), missing costs, or lookahead. First step: run the tamper test and a next-bar execution test.
