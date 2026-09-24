---
title: "The Law of Large Numbers vs. the Gambler's Fallacy"
topic_tag: "math-stats"
---

A roulette wheel lands on red ten times in a row. The person next to you puts a big bet on black: "It's due." They are wrong, and yet they think they are applying a real law of mathematics. The law of large numbers is real. The idea that it makes outcomes "balance out" in the short run is not. Understanding the difference is essential for anyone who trades, because the same mistake shows up when a strategy has a losing streak or a winning one.

## What the law of large numbers says

The **law of large numbers** says that the average of many independent trials of the same random experiment gets closer and closer to the expected value as the number of trials grows.

Flip a fair coin $n$ times and let $\hat{p}$ be the fraction of heads. Then $\hat{p}$ tends to 0.5 as $n$ grows. How fast? The standard deviation of $\hat{p}$ is

$$
\text{SD}(\hat{p}) = \sqrt{\frac{p(1-p)}{n}} = \frac{0.5}{\sqrt{n}}.
$$

- After 100 flips: standard deviation 5 percentage points (so 45% to 55% heads is ordinary).
- After 10,000 flips: 0.5 percentage points.

The fraction converges. That is the whole claim.

## What it does not say

The law says nothing about the coin "correcting" past imbalances. A coin has no memory. After ten heads in a row, the next flip is still 50/50. The probability of those ten heads in advance was $0.5^{10} \approx 0.001$, but once they have happened, they are history; they do not change the future.

So how does the average converge if there is no correction? By **dilution**, not compensation. Suppose you are 10 heads ahead after 20 flips (15 heads, 5 tails, a 75% heads rate). Flip 10,000 more times. On average those produce 5,000 heads. Your total is about 5,015 heads out of 10,020, or 50.05%. The early surplus of 10 is still there. It is simply swamped by the size of what came after.

In fact, the *count* of heads minus half the flips does not shrink at all. Its standard deviation grows like $\sqrt{n}/2$: about 5 after 100 flips, about 50 after 10,000 flips. The absolute imbalance tends to get *bigger* over time, while the percentage imbalance shrinks. Both facts are true at once, and seeing both is the key to not falling for the fallacy.

## The gambler's fallacy in trading

The **gambler's fallacy** is believing that after a run of one outcome, the opposite outcome becomes more likely, for a process where outcomes are independent. In trading it appears as:

- "My strategy has lost eight trades in a row, so the next one is almost certainly a winner." If trades are independent, the next trade has the same win probability as always.
- "The market has gone up five days in a row, so it's due for a down day." Maybe there is real mean reversion in some market at some horizon, but that is an empirical question to test, not a law of probability.
- Doubling position size after losses to "catch the reversal" (the martingale strategy). This does not change the edge; it only makes the eventual bad streak catastrophic.

There is a mirror-image error called the **hot-hand fallacy**: believing a streak will continue when outcomes are independent. "I've won six in a row, I'm on fire, size up." Same mistake, opposite direction.

Important caveat: market returns are not coin flips, and some do show dependence (momentum, mean reversion, volatility clustering). The fallacy is assuming dependence without evidence. The correct move is to measure it, as in the time-series lessons, not to feel it.

## How many trades until your edge shows?

The law of large numbers is also a warning about patience. Suppose (hypothetically) you have a strategy that wins 52% of trades, with wins and losses of equal size. That is a genuine edge. How often will you still be behind, with at most half your trades winning?

| Number of trades | Standard deviation of win rate | Probability of 50% wins or fewer |
|---|---|---|
| 100 | 5.0 points | about 38% |
| 1,000 | 1.6 points | about 11% |
| 10,000 | 0.5 points | about 0.003% |

After 100 trades, a real edge looks like no edge (or a negative one) more than a third of the time. You need thousands of trades before the law of large numbers reliably reveals a small edge. This is why high-frequency market makers, who make millions of small trades, can rely on thin edges, while someone making 30 trades a year cannot tell skill from luck for a very long time.

## Independence is doing the heavy lifting

Both the law of large numbers and the math above assume trades are independent and drawn from a stable distribution. Two common violations:

- **Correlated trades.** Ten positions that all go bad when the market drops are not ten independent trials; they are closer to one big trial. Your "sample size" is smaller than your trade count.
- **Changing edge.** If the win rate is 55% in one regime and 45% in another, the long-run average may converge to something that describes neither regime.

## Takeaways

- The law of large numbers says averages converge to the expected value as the sample grows; it says nothing about short-run correction.
- Averages converge by dilution: past imbalances are swamped, not reversed. The absolute imbalance usually grows like $\sqrt{n}$.
- The gambler's fallacy (a streak is "due" to reverse) and the hot-hand fallacy (a streak will continue) are both wrong for independent outcomes.
- A 52% win-rate edge is invisible after 100 trades more than a third of the time; small edges need thousands of trades to show.
- Correlated trades shrink your effective sample size, so the edge takes even longer to reveal itself.
