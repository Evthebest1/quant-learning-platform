---
title: "Regression to the Mean in Trading Performance"
topic_tag: "math-stats"
---

Every year, someone publishes a list of the best-performing funds. Every year, most of the names on it do noticeably worse the following year. Commentators explain it with stories: the managers got complacent, the strategy got crowded, the market changed. Sometimes that's true. But most of the drop is explained by something much simpler, which would happen even if nothing changed at all: **regression to the mean**.

## Performance is skill plus luck

Write any measured result as two parts:

$$
\text{observed performance} = \text{skill} + \text{luck}.
$$

Skill is the part that persists: the manager's true edge. Luck is the part that doesn't: the random noise of which trades happened to work this particular year.

When you pick the top performers, you are selecting on the *sum*. The people at the top are there partly because they are skilled and partly because they got lucky. Next year, their skill carries over but their luck is redrawn from scratch. On average, the new luck is zero. So their performance falls back toward the average, even though they are exactly as good as before.

This is not a behavioral effect or a market effect. It is pure statistics, and it happens in any setting where measurement contains noise: sports, exam scores, sales numbers, and strategy backtests.

## How much regression to expect

There is a neat formula for it. Suppose skill varies across managers with standard deviation $\sigma_s$, and yearly luck has standard deviation $\sigma_\epsilon$, independent of skill. If a manager's observed result is some amount above average, the best prediction for next year is that they stay above average by only a fraction $\beta$ of that amount, where

$$
\beta = \frac{\sigma_s^2}{\sigma_s^2 + \sigma_\epsilon^2}.
$$

$\beta$ is the share of the observed variation that is actually skill. If performance were all skill, $\beta = 1$ and there would be no regression. If it were all luck, $\beta = 0$ and next year's best guess is simply the average.

## A worked example

Here is a hypothetical universe of 1,000 fund managers.

- True skill (annual alpha) is spread with a standard deviation of 1 percentage point around zero. Some managers are genuinely good, some genuinely bad.
- Yearly luck has a standard deviation of 5 percentage points. That is realistic: for an actively managed fund, the noise in one year's return relative to its benchmark is usually much larger than any true edge.

Then

$$
\beta = \frac{1^2}{1^2 + 5^2} = \frac{1}{26} \approx 0.038.
$$

Only about 4% of any outperformance is predictive. A simulation (2,000 repetitions of this 1,000-manager world) shows what happens when you rank managers by year-one results and look at the top 10%:

- **Year 1 average alpha of the top decile:** about +8.9%.
- **Year 2 average alpha of the same managers:** about +0.3%.
- **Their true average skill:** about +0.3%.

The top decile really is slightly more skilled than average: selecting on performance does pick up *some* skill. But almost all of that impressive +8.9% was luck. Year two collapses to the skill level, which is exactly what $\beta$ predicted: $0.038 \times 8.9 \approx 0.34$.

Nobody got worse. The ranking just stopped being flattered by luck.

## Where you'll meet it as a trader

**Hiring and allocation.** Allocating money to whoever did best last year is systematically disappointing. Good allocators ask how much of the result could be luck, given the strategy's volatility and track-record length.

**Your own strategies.** When you pick the best of several backtests, it will perform worse live. Part of its backtest performance was luck (fitting noise), and that part does not repeat. The multiple testing and winner's curse articles look at this from different angles.

**Your own P&L.** After a great month, expect a more ordinary month, even if you keep doing exactly the right things. After a terrible month, expect improvement even if you change nothing. This matters psychologically: if you change your process every time results regress, you will attribute the regression to the changes and learn the wrong lessons.

**The punishment/reward illusion.** A classic story: a flight instructor noticed that praising pilots after great landings was followed by worse landings, and criticizing them after poor landings was followed by better ones. He concluded criticism works and praise doesn't. It was regression to the mean both times. Managers and traders fall into the same trap when evaluating people from one period of results.

**Mean reversion in prices is different.** Don't confuse this with a trading strategy that bets prices will revert. Regression to the mean is about *measured performance* containing noise. Whether a price series mean-reverts is a separate empirical question about market dynamics, handled in the statistical arbitrage module.

## How to account for it

1. **Estimate the noise.** For a strategy, the noise in annual performance is roughly its volatility. A 15%-volatility strategy that returned 20% in one year has told you very little.
2. **Shrink toward the average.** Instead of taking an observed result at face value, predict $\text{average} + \beta \times (\text{observed} - \text{average})$. This is the simplest form of shrinkage estimation, and professionals apply it to everything from alpha forecasts to covariance matrices.
3. **Get more data.** Averaging $n$ independent years cuts the luck variance by a factor of $n$, which raises $\beta$. With the numbers above, ten years gives $\beta = 1/(1 + 25/10) \approx 0.29$. Still mostly noise, but much more informative.
4. **Judge process, not just outcome.** Were the trades well reasoned, sized correctly, and executed cleanly? Process quality is less noisy than one period's P&L.

## Takeaways

- Observed performance is skill plus luck; selecting the top performers selects for luck as well as skill.
- The expected carry-over is $\beta = \sigma_s^2 / (\sigma_s^2 + \sigma_\epsilon^2)$, the fraction of variation that is skill.
- In a hypothetical world where luck is five times larger than skill, a top-decile manager's +8.9% year is followed on average by about +0.3%.
- Expect your best strategies, months, and hires to look worse afterward; don't invent stories to explain pure regression.
- Shrink noisy estimates toward the average, and lengthen the track record before trusting it.
