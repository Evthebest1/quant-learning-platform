---
title: "Correlation Is Not a Constant"
topic_tag: "math-stats"
---

Correlation is the number most portfolios are built on. It decides how much diversification you get, how much a hedge actually hedges, and how risky a pair trade is. Yet people routinely quote a correlation as if it were a physical constant, like the speed of light. It is not. Measured correlations wobble because of noise, and true correlations shift because markets change. Worst of all, they tend to rise exactly when you need them low.

## A quick refresher

The **correlation** between two return series $x$ and $y$ is

$$
\rho = \frac{\text{Cov}(x, y)}{\sigma_x \sigma_y},
$$

a number between −1 and +1. It measures how consistently the two move together in a linear way. It says nothing about the size of the moves, only their co-movement relative to their own volatility.

## Problem 1: measured correlation is noisy

Suppose two assets have a true, unchanging correlation of 0.3. You estimate it from a rolling 60-day window, which is a common choice. How much will your estimate jump around purely from sampling noise?

A standard approximation for the standard error of a sample correlation is

$$
\text{SE}(\hat{\rho}) \approx \frac{1 - \rho^2}{\sqrt{n}}.
$$

With $\rho = 0.3$ and $n = 60$: $\text{SE} \approx 0.91 / \sqrt{60} \approx 0.12$.

A simulation of 20,000 hypothetical 60-day windows confirms it: the estimated correlation has a standard deviation of about 0.12, and 90% of estimates land between roughly 0.09 and 0.49. Nothing about the relationship changed. A rolling correlation chart of these two assets would still show "regimes" of high and low correlation that are pure noise.

Before you conclude that a correlation has changed, ask whether the change is larger than two or three standard errors. With 60 observations, a move from 0.3 to 0.45 is not evidence of anything.

## Problem 2: true correlation really does change

Separately from noise, the underlying relationships between assets move over time:

- **Stocks and bonds.** The sign of the stock/government-bond correlation has flipped over long historical periods, broadly depending on whether inflation or growth was the dominant worry. A portfolio that assumed bonds always hedge stocks was relying on one regime.
- **Sector links.** Two companies can become more correlated when they start competing in the same product market or share a common risk, like interest rates.
- **Crowding.** When many funds own the same set of positions, those positions start moving together because the same investors buy and sell them at once.

A correlation estimated over the past five years is an average over whatever regimes happened in those five years. It may describe none of them well.

## Problem 3: correlations spike in a crisis

The most dangerous pattern is that correlations across risky assets tend to jump toward 1 during market stress. When everyone is selling to raise cash or cut risk, they sell whatever they can, and assets that normally move independently fall together.

Here is why that hurts. Take two assets, each with 20% volatility, held 50/50. The portfolio volatility is

$$
\sigma_p = \sqrt{w^2\sigma_1^2 + w^2\sigma_2^2 + 2w^2\rho\,\sigma_1\sigma_2},
$$

with $w = 0.5$ and $\sigma_1 = \sigma_2 = 0.20$:

- $\rho = 0.2$: $\sigma_p \approx 15.5\%$
- $\rho = 0.5$: $\sigma_p \approx 17.3\%$
- $\rho = 0.9$: $\sigma_p \approx 19.5\%$

At low correlation, diversification cuts risk by about a quarter. At 0.9 it barely helps at all. If your risk budget assumed 0.2 and the crisis delivers 0.9, your portfolio is about 25% riskier than you planned, at the exact moment losses are largest. (And volatilities usually rise in a crisis too, which compounds the problem.)

There is also a subtle statistical trap here. If you measure correlation only during periods of large moves, you will often find it higher even when the true relationship has not changed, because conditioning on big moves mechanically raises measured correlation. So "correlations rise in crises" is partly real contagion and partly a measurement effect. For risk management it doesn't matter much which: either way, your diversification disappears when you look at the bad days.

## Problem 4: correlation misses nonlinear links

Correlation captures linear co-movement. Two assets can have near-zero correlation in normal times and still crash together, because their relationship only switches on in the tail. Tail dependence is what matters for survival, and ordinary correlation is not designed to see it. The portfolio theory and risk management modules discuss tools like stress scenarios and conditional correlations for this reason.

## How to work with unstable correlations

1. **Report an uncertainty band.** Whenever you quote a correlation, have a rough standard error in mind. With 60 points it is about ±0.12; with 250 points, about ±0.06 for $\rho = 0.3$.
2. **Use longer windows for structure, shorter for monitoring.** Long windows estimate the average relationship with less noise; short windows detect changes but with lots of false alarms. Exponentially weighted estimates are a common compromise.
3. **Stress-test with high correlation.** Recompute portfolio risk with correlations pushed toward their crisis levels. If the portfolio is only safe at normal correlations, it is not safe.
4. **Don't trust hedges blindly.** A hedge ratio built on a historical correlation can stop working when the correlation moves. Check it regularly.
5. **Look at the bad days.** Compute co-movement specifically on the worst 5% of days for your portfolio. That is the correlation that decides whether you survive.

## Takeaways

- Correlation is an estimate with sizable noise: with 60 observations and a true value of 0.3, estimates commonly range from about 0.1 to 0.5.
- True correlations also change over time as regimes, competition, and crowding change.
- Correlations across risky assets tend to spike in crises, erasing diversification when you need it most.
- Correlation only measures linear co-movement and misses tail dependence.
- Stress-test portfolios with higher correlations than history suggests, and always attach an error bar to a measured correlation.
