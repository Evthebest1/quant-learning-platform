---
title: "Drawdowns and Stop-Losses"
order: 3
est_minutes: 30
---

## Theory

Volatility and VaR describe day-to-day risk. But what ends careers and closes funds is usually a **drawdown**: a long, deep slide from a previous high. Investors pull money, risk managers cut capital, and the math of compounding makes the hole hard to climb out of. This lesson covers drawdown arithmetic, why even good strategies suffer large drawdowns, and what stop-loss rules buy you — and what they cost.

### Step 1: Drawdown, defined

You met maximum drawdown in Sharpe Ratio and Performance Metrics. Here is the full picture. Let $W_t$ be the value of your account (the **equity curve**), and let $M_t = \max_{s \le t} W_s$ be its running maximum, called the **high-water mark**. The drawdown at time $t$ is the percentage below that peak:

$$D_t = 1 - \frac{W_t}{M_t}$$

If your account peaked at \$120 and is now \$90, the drawdown is $1 - 90/120 = 0.25$, i.e. 25%. **Maximum drawdown** is the largest $D_t$ over the whole history. **Time under water** is how long you stay below the previous peak.

### Step 2: The recovery asymmetry

Lose 50%, and you need a 100% gain to get back to where you started. In general, after a drawdown $d$, the gain needed to recover is

$$\text{required gain} = \frac{1}{1 - d} - 1 = \frac{d}{1 - d}$$

| Drawdown | Gain needed to recover |
|---|---|
| 10% | 11.1% |
| 20% | 25.0% |
| 30% | 42.9% |
| 50% | 100% |
| 75% | 300% |
| 90% | 900% |

Small drawdowns are easy to recover from. Large ones are almost unrecoverable in any reasonable time: at 10% a year, a 50% drawdown takes over 7 years to repair. This convexity is why risk managers care much more about avoiding big drawdowns than about squeezing out a little extra return.

![Gain needed to recover vs drawdown: +11% after âˆ’10%, +100% after âˆ’50%, +300% after âˆ’75%](/diagrams/stage-4/risk-management-in-practice/03-recovery-asymmetry.svg)

### Step 3: Good strategies have big drawdowns too

It is tempting to think a large drawdown means the strategy is broken. Often it doesn't. Even with a genuine edge, randomness alone produces deep, long drawdowns. Take a strategy with a 10% expected return and 20% volatility — a Sharpe ratio of 0.5, which is respectable — and simulate 10 years (Example 2). Across many simulated runs the median maximum drawdown is roughly 35% (a quarter of runs exceed 40%), and a typical run spends years below its previous peak, even though it ends up far ahead.

The practical lesson: before you run a strategy, simulate its drawdowns so you know what "normal bad" looks like. Otherwise you will abandon a good strategy at its low point, or keep running a broken one because "drawdowns happen."

### Step 4: Leverage makes drawdowns non-linear

Leverage (Lesson 7) multiplies drawdowns. At 2x leverage, a 20% drop in the asset is a 40% drop in your equity. The recovery table then applies to the *leveraged* number: a 40% equity drawdown needs a 66.7% gain. Worse, if you keep leverage constant through the drawdown, the recovery also happens at 2x on a smaller capital base — and the volatility drag from the Kelly lesson ($\tfrac{1}{2}f^2\sigma^2$) grows with the square of leverage. Drawdowns and leverage together are how funds die.

### Step 5: Stop-loss rules

A **stop-loss** is a rule that cuts risk after a loss. Common forms:

- **Price stop on a position**: sell if the price falls 8% below the entry price.
- **Trailing stop**: sell if the price falls 8% below its highest level since entry. It locks in gains as the position rises.
- **Portfolio drawdown rule**: at a 5% drawdown on a trader's book, cut their capital in half; at 10%, flatten and review. Multi-manager funds, which allocate capital to many independent portfolio managers, typically run rules like this and enforce them strictly.
- **Loss limits** (from Lesson 1): monthly or annual loss thresholds that trigger a review.

### Step 6: What a stop-loss really does to your P&L

Here is a surprising fact. If prices follow a martingale — no predictable drift, as in Markov Property and Martingales — then **a stop-loss does not change your expected P&L**. This is the optional stopping idea: no rule for when to stop playing a fair game can make it favorable or unfavorable. Example 3 checks this by simulation.

What a stop *does* change is the **shape** of the P&L distribution: it cuts off the big losses, and in exchange you get stopped out much more often, locking in small losses on positions that would have recovered.

So whether a stop helps depends on what the price does *after* the stop:

- **Trending (momentum) markets**: prices that fell tend to keep falling. A stop gets you out early, and adds value.
- **Mean-reverting markets** (think of the OU process from Stochastic Processes): prices that fell tend to bounce back. A stop sells at exactly the worst point, just before the recovery. For a mean-reversion strategy — say a pairs trade whose spread just widened — a tight stop systematically destroys the edge.
- **A strategy with positive drift**: stopping out forfeits the drift you would have earned by staying in.

On top of this, every stop-out costs transaction fees and spread, and "whipsaw" (stopped out, then the price rebounds and you re-enter) repeats those costs.

![One-year P&L histograms: holding gives a wide symmetric spread, a âˆ’5% stop piles 72.6% of paths near âˆ’5% with the upside kept by the rest](/diagrams/stage-4/risk-management-in-practice/03-stop-loss-distribution.svg)

### Step 7: Gap risk — stops aren't guarantees

A stop order at \$95 does not guarantee you sell at \$95. If a stock closes at \$97 and opens the next morning at \$85 after bad news, your stop fills at around \$85. Prices move in jumps (Poisson Processes and Jumps), especially overnight and around news. A stop-loss caps the loss you *intend* to take, not the loss you *can* take.

### Step 8: So why do desks use stops at all?

If stops don't raise expected P&L in a fair market, why are they everywhere? Three good reasons:

1. **Evidence that the edge is gone.** A large loss is data. It raises the probability that your model is broken, the regime has changed, or the trade is crowded. Cutting risk while you investigate is a rational response to that evidence.
2. **Protecting the capital base.** Because of the recovery asymmetry, avoiding a 50% drawdown matters more than the expected-value math suggests, especially when investors will withdraw money after big losses.
3. **Behavior.** Traders who are losing are tempted to "double down" to get back to even. A pre-committed rule removes that temptation.

The best stop rules are set in advance, sized to the strategy's normal drawdowns (so they don't trigger on ordinary noise), and treated as a trigger for *review and de-risking*, not always as an automatic liquidation.

## Examples

### Example 1: Recovery with leverage

An unlevered fund loses 15% in a bad quarter. It needs $0.15/0.85 \approx 17.6\%$ to recover. The same trades run at 3x leverage lose 45% of equity, and need $0.45/0.55 \approx 81.8\%$ to recover. Leverage tripled the loss but more than quadrupled the required recovery.

### Example 2: Drawdowns of a good strategy

Simulate 10 years of daily returns for a strategy with 10% expected return and 20% volatility, then compute the drawdown series:

```python
import numpy as np

rng = np.random.default_rng(11)
mu, sigma, days = 0.10, 0.20, 252 * 10       # annual drift/vol, 10 years
r = rng.normal(mu / 252, sigma / np.sqrt(252), size=days)
wealth = np.exp(np.cumsum(r))                 # equity curve, starts near 1

peak = np.maximum.accumulate(wealth)          # running high-water mark
dd = 1 - wealth / peak                        # drawdown on each day
print(f"max drawdown   = {dd.max():.3f}")
print(f"days in DD>10% = {np.sum(dd > 0.10)}")
print(f"final wealth   = {wealth[-1]:.3f}")
```

```
max drawdown   = 0.287
days in DD>10% = 801
final wealth   = 3.484
```

The strategy more than triples its money, yet it suffers a 28.7% drawdown and spends 801 trading days — over three years — more than 10% below a previous peak. An investor who fled at the bottom would have locked in the loss on a strategy that was working all along.

![Equity curve ending at 3.48 times the start with its high-water mark, and the drawdown underneath reaching 28.7%](/diagrams/stage-4/risk-management-in-practice/03-equity-and-drawdown.svg)

### Example 3: A stop-loss on a fair game

Simulate 20,000 one-year paths of a zero-drift position with 1% daily volatility. Compare holding to the end with a rule that flattens the position the first day cumulative P&L is at or below −5%:

```python
import numpy as np

rng = np.random.default_rng(3)
n_paths, days = 20000, 252
sigma_d = 0.01                                    # 1% daily vol, zero drift
r = rng.normal(0.0, sigma_d, size=(n_paths, days))
pnl = np.cumsum(r, axis=1)                        # cumulative P&L, no stop

stop = -0.05                                      # flatten at -5% from start
hit = pnl <= stop
first = np.where(hit.any(axis=1), hit.argmax(axis=1), days - 1)
pnl_stop = pnl[np.arange(n_paths), first]         # P&L frozen at stop day

print(f"no stop:   mean={pnl[:, -1].mean():+.4f}  worst={pnl[:, -1].min():+.3f}")
print(f"with stop: mean={pnl_stop.mean():+.4f}  worst={pnl_stop.min():+.3f}")
print(f"fraction of paths stopped out = {hit.any(axis=1).mean():.3f}")
```

```
no stop:   mean=-0.0008  worst=-0.605
with stop: mean=-0.0002  worst=-0.090
fraction of paths stopped out = 0.726
```

Both means are zero up to sampling noise — the stop didn't change expected P&L. It did change the worst case dramatically, from −60.5% to −9.0%. Notice that the worst stopped-out loss is −9%, not −5%: when P&L crosses the stop between checks, you exit at wherever it landed, which is gap risk in miniature. And 72.6% of paths got stopped out, most of them at a small loss.

## Problems

**Problem 1.** A fund loses 35% from its peak. What return does it need to recover? If it then earns 10% a year, roughly how many years does recovery take?

**Problem 2.** An account has month-end values 100, 120, 90, 110, 130, 104, 125. Compute the high-water mark and drawdown at each month, and the maximum drawdown.

**Problem 3.** A portfolio manager at a multi-manager fund runs \$100 million. The rule: at a 5\% drawdown, capital is cut to \$50 million. The manager hits exactly −5% (a \$5 million loss) and is cut. What return on the reduced capital does the manager now need to earn back the \$5 million? Comment on the effect of the rule.

**Problem 4.** You hold \$2 million of a stock with a stop-loss 5% below the current price. Overnight, the company announces a fraud investigation and the stock opens 12% lower. What is your loss, and what was the loss you intended to limit yourself to?

**Problem 5.** A pairs-trading strategy bets that the spread between two related stocks reverts to its mean. The risk manager proposes a tight stop: close any pair whose spread widens a further 1 standard deviation after entry. Explain why this might hurt the strategy, and suggest a better form of risk control.

## Solutions

**Solution 1.** Required gain $= 0.35/0.65 \approx 0.538$, i.e. about 53.8%. At 10% a year: $1.1^n = 1/0.65$, so $n = \ln(1.5385)/\ln(1.1) = 0.4308/0.0953 \approx 4.5$ years.

**Solution 2.** High-water marks: 100, 120, 120, 120, 130, 130, 130. Drawdowns: 0, 0, $1 - 90/120 = 25\%$, $1 - 110/120 \approx 8.3\%$, 0, $1 - 104/130 = 20\%$, $1 - 125/130 \approx 3.8\%$. Maximum drawdown is 25%.

**Solution 3.** The manager must earn \$5 million on \$50 million, a 10% return, instead of about 5.3% on \$95 million. The rule roughly doubles the return needed to recover. That is deliberate: the fund is saying "you have shown less evidence of edge, so you get less capital until you prove yourself again." It limits the fund's losses from a manager whose edge may have disappeared, at the cost of making recovery slow for a manager who was just unlucky.

**Solution 4.** The stock opens 12% down and the stop fills near the open, so the loss is about $0.12 \times 2{,}000{,}000 = 240{,}000$, i.e. \$240,000. The intended maximum loss was $0.05 \times 2{,}000{,}000 = 100{,}000$, i.e. \$100,000. The stop limited nothing on the gap; it only prevents further losses after the open.

**Solution 5.** A mean-reversion trade is entered *because* the spread is unusually wide; a further widening makes the expected reversion bigger, not smaller (if the relationship still holds). A tight stop exits at the most attractive point, just before the typical reversion, and turns the edge into a string of small realized losses — the mean-reverting case from Step 6. Better controls: size each pair small enough that a large widening is survivable (so a stop is not needed for survival), set a loose stop only at a level that suggests the relationship has actually broken (for example, a spread far outside its historical range, or a failed cointegration test from Time Series Analysis), cap exposure with concentration limits, and use a time stop (close a pair that hasn't reverted within a few half-lives of its estimated OU process).
