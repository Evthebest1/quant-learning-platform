---
title: "Risk of Ruin"
topic_tag: "trading"
---

Having an edge doesn't guarantee you'll profit from it. You also have to survive long enough for the edge to show up. **Risk of ruin** is the probability that a run of bad luck wipes you out, or pushes you past a point you can't come back from, before the positive expectation has time to work. It's one of the most important numbers in trading, and one of the least intuitive.

## The gambler's ruin

Start with the cleanest possible setup. You play a game where each round you win 1 unit with probability $p$ or lose 1 unit with probability $q = 1 - p$. You start with $k$ units. You keep playing forever unless you hit zero.

If $p > q$, so you have an edge, the probability of eventually going broke is:

$$
P(\text{ruin}) = \left( \frac{q}{p} \right)^k
$$

Plug in a hypothetical 55% win rate, so $q/p = 0.45/0.55 \approx 0.818$:

| Starting capital (in bet units) | Probability of ruin |
|---|---|
| 10 | about 13.4% |
| 20 | about 1.8% |
| 50 | about 0.004% |

Two things jump out.

First, **even with a solid 55% edge, betting a tenth of your capital per round gives you roughly a 1-in-7 chance of going broke.** The edge is real, but it can't protect you from an early losing streak.

Second, the relationship is exponential. Going from 10 units to 20 units of capital doesn't halve the risk, it cuts it by a factor of about seven. Smaller bets relative to capital shrink ruin probability dramatically.

Now reduce the edge to a thin 51% win rate, which is closer to what many real strategies have. With 20 units, the ruin probability is about 45%. With 50 units, it's about 13.5%. **The thinner your edge, the more capital (relative to bet size) you need to survive.**

## Why this matters even though you "never hit zero"

A natural objection: if you bet a fixed *percentage* of current wealth instead of a fixed number of units, you can never literally reach zero. After a loss your bets shrink, so you approach zero but never touch it.

That's mathematically true and practically irrelevant. In real trading, "ruin" arrives long before zero:

- A fund that loses 30% to 40% typically faces investor redemptions and may be forced to close.
- A trader at a bank or prop firm usually has a drawdown limit. Hit it and you're stopped out, often permanently.
- Leveraged accounts face margin calls that force you to sell at the worst moment, locking in losses.
- Individuals lose nerve. After a large drawdown, most people abandon the strategy, often right before it would have recovered.

So the useful definition is: **ruin is hitting any drawdown level at which you will stop trading the strategy**, whether you choose to or someone else chooses for you. Your "capital" in the ruin formula is really your distance to that line, measured in bet sizes.

If your personal limit is a 20% drawdown and you risk 2% per trade, you're about 10 losing units away from ruin, not 50. That changes the numbers a lot.

## The drivers of ruin

Risk of ruin comes down to four things:

1. **Edge.** Bigger edge, lower ruin. But edge is the hardest thing to increase.
2. **Bet size relative to capital.** The lever you actually control. It has an exponential effect.
3. **Variance of outcomes.** Strategies with occasional huge losses (selling insurance-like payoffs, for instance) have far higher ruin risk than their average suggests. The simple formula above assumes wins and losses of equal size. Fat left tails make everything worse.
4. **Correlation between bets.** The formula assumes independent rounds. If your positions all lose together in a crisis, you effectively made one big bet instead of many small ones, and your real ruin risk is much higher.

## Leverage: the multiplier on everything

Leverage deserves special mention because it's how most ruin actually happens. Leverage doesn't change your edge per unit of risk. It multiplies both your expected return and your volatility, and it shortens your distance to ruin.

A hypothetical example: an unlevered strategy with a worst plausible month of −8% is uncomfortable but survivable. At 5x leverage, that same month is −40%. At 10x, it's −80%, and in practice your broker would liquidate you before you got there, at the worst prices. The strategy didn't change. Only your distance to ruin did.

This is why "positive expected value + high leverage" is one of the most common stories behind blown-up accounts and failed funds. The expectation was fine. The path killed them.

## Practical ways to control ruin risk

- **Define your ruin line explicitly.** Write down the drawdown at which you'd stop, and measure bet sizes as a fraction of the distance to that line, not of total capital.
- **Bet small relative to that distance.** A common heuristic is to make sure a statistically plausible losing streak (say 10 to 15 losses) doesn't get you close to the line.
- **Stress-test with fat tails.** Don't just simulate normal returns. Replay the worst periods in your data, then assume the future can be worse.
- **Treat correlated positions as one bet.** Ten positions that all depend on the same factor don't diversify your ruin risk.
- **Cut size after drawdowns, not the opposite.** Fixed-fractional sizing does this automatically, which is a big part of why it's used.
- **Use Monte Carlo simulation.** Resample your strategy's trades thousands of times and count how often the equity curve crosses your ruin line. It's a simple exercise in Python and far more honest than looking at one backtest path.

## Takeaways

- Positive edge doesn't prevent ruin. With a 55% edge and 10 units of capital, the classic ruin probability is about 13%.
- Ruin probability falls exponentially as capital grows relative to bet size. Bet size is your most powerful lever.
- Thin edges need much more cushion: at 51%, even 50 units carries about a 13.5% ruin risk.
- In practice, "ruin" means hitting the drawdown at which you or someone else stops the strategy, which is well above zero.
- Leverage, fat tails and correlation all shorten your real distance to ruin. Measure risk against that distance.
