---
title: "The Winner's Curse: Why the Best-Looking Estimate Disappoints"
topic_tag: "math-stats"
---

You evaluate ten strategies, pick the one with the best backtest, and put money behind it. It works, but not nearly as well as the backtest said. You check for bugs and find none. Nothing went wrong in the usual sense. You were hit by the **winner's curse**: whenever you choose the option with the highest *estimate*, that estimate is, on average, too high. This is not a statement about overfitting or bad data. It happens even when every individual estimate is perfectly unbiased. Understanding why, and how to correct for it, changes how you allocate capital, hire, bid, and read any leaderboard.

## Unbiased estimates, biased winner

Start with the definition. An estimate is **unbiased** if, averaged over many repetitions, it equals the true value. A backtested Sharpe ratio on fresh, clean data can be unbiased in this sense: sometimes too high, sometimes too low, right on average.

Now take ten such estimates and keep only the largest. The largest estimate is large for two reasons mixed together: the strategy may genuinely be good, *and* its noise may have happened to push it up. Selection prefers options whose noise was positive. So even though each estimate is fair on its own, the estimate you selected is not. It is the maximum of noisy numbers, and the maximum of noise is positive.

The effect has a name in several fields: the winner's curse in auctions, the optimizer's curse in decision analysis, and selection bias in statistics. They are the same mathematics.

## Worked example: the auction

The cleanest case is an auction. A block of a hypothetical asset is worth exactly \$100 to everyone, but nobody knows that. Five bidders each form an estimate of its value that is unbiased with a standard deviation of \$2, and each naively bids their estimate. The highest bid wins.

What does the winner pay? The expected maximum of five independent standard normal draws is about 1.16. So the winning bid averages about

$$
100 + 2 \times 1.16 \approx 102.3.
$$

The winner overpays by about \$2.30 on average, even though every bidder's estimate was unbiased. Winning is itself bad news about your estimate: it tells you that you were probably the most optimistic person in the room. This is why experienced bidders **shade their bids** below their own estimate, and shade more when there are more competitors or more uncertainty. The same logic applies to a dealer competing with others to quote a price on a large block (the most aggressive quote wins the trade), or to a firm competing to hire the candidate every other firm also wants.

## Worked example: picking a strategy

Now a setting where options genuinely differ. You have ten hypothetical strategies. Their true annual Sharpe ratios vary: think of them as drawn from a distribution with mean 0.5 and standard deviation 0.3. You measure each over four years. Measurement noise on an annual Sharpe ratio is roughly $1/\sqrt{\text{years}}$, so here about $1/\sqrt{4} = 0.5$.

A simulation of 200,000 repetitions of this setup gives:

- The **highest measured** Sharpe ratio averages about **1.39**.
- The **true** Sharpe of the strategy you picked averages about **0.74**.
- The best true Sharpe among the ten averages about 0.96.

Two lessons. First, the backtest number of your winner overstates its true value by nearly a factor of two. Second, you usually do pick a better-than-average strategy (0.74 beats the average of 0.5), just not the best one, and not as good as it looked. Selection works; it just works less than the raw numbers suggest.

The article on the deflated Sharpe ratio covers the extreme case where *all* candidates are worthless and you want to know whether your winner beats pure luck. The winner's curse is the more general problem: even when the candidates are real, you need to shrink your expectations of the one you choose.

## The fix: shrink toward the average

The correction is called **shrinkage**. The intuition: an observed value is a mix of signal and noise, so your best guess of the true value lies somewhere between the observation and the average of the group. How far toward the average depends on how noisy the measurement is compared with how much the true values really vary.

With $\bar{m}$ the group average, $\tau^2$ the variance of true values across options, and $s^2$ the variance of measurement noise, the standard formula is

$$
\hat{\theta} = \bar{m} + k\,(x - \bar{m}), \qquad k = \frac{\tau^2}{\tau^2 + s^2}.
$$

Here $x$ is the observed estimate and $k$, between 0 and 1, is the fraction of the observed deviation you believe.

In the strategy example, $\tau = 0.3$ and $s = 0.5$, so

$$
k = \frac{0.09}{0.09 + 0.25} \approx 0.26.
$$

Only about a quarter of any strategy's deviation from the average is signal. If the winner shows a measured Sharpe of 1.4, your shrunk estimate is

$$
0.5 + 0.26 \times (1.4 - 0.5) \approx 0.74.
$$

That matches the simulation: averaged over all the winners, the shrunk estimate is about 0.74, the same as their true average. Shrinkage removes the bias.

Two features of $k$ are worth remembering:

- **Noisier measurements mean more shrinkage.** With only one year of data ($s = 1$), $k = 0.09/1.09 \approx 0.08$, so you should believe almost nothing of an outstanding one-year result.
- **More genuine spread means less shrinkage.** If options truly differ a lot, observed differences are more likely to be real.

In practice you do not know $\tau$ exactly, but you can estimate it from the data: the spread of observed values across options is roughly $\tau^2 + s^2$, and you usually have a decent idea of $s^2$ from sample size.

## Where it shows up in trading

- **Capital allocation.** Allocating to strategies or portfolio managers in proportion to their recent Sharpe ratio overweights the lucky ones. Allocate on shrunk estimates instead.
- **Signal research.** The best feature out of a hundred always looks stronger in-sample than it will live. Budget for decay before you size it.
- **Forecast combination.** When combining many forecasts, regression weights fitted on limited data overweight whichever forecast happened to fit the sample best. Shrinking weights toward equal weights is often more robust.
- **Bidding for risk.** When you win a trade that several counterparties competed for, ask what the others knew. Winning at a price others refused is information.
- **Reading leaderboards.** Top performers in any noisy ranking, whether competitions, funds, or trading contests, will tend to fall back. That is regression to the mean seen from the other side.

## Takeaways

- Picking the option with the highest estimate biases that estimate upward, even if every estimate is individually unbiased.
- In an auction, the winner is likely the most optimistic bidder; rational bidders shade their bids.
- In a hypothetical 10-strategy example, the best backtest Sharpe averaged about 1.39 while its true Sharpe averaged about 0.74.
- Correct with shrinkage: $\hat{\theta} = \bar{m} + k(x - \bar{m})$ with $k = \tau^2/(\tau^2 + s^2)$.
- The noisier your measurement relative to real differences, the more you should shrink.
