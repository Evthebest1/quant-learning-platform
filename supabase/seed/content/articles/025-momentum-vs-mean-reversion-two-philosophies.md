---
title: "Momentum vs Mean Reversion: Two Philosophies"
topic_tag: "trading"
---

Almost every price-based trading strategy is a bet on one of two opposite ideas. **Momentum** says that what has been going up will keep going up. **Mean reversion** says that what has gone up too far will come back down. They sound contradictory, and in a single market at a single horizon, they are. But both can be true at the same time in different places: in different assets, at different time scales, in different market conditions. Learning to think in both, and to know which one you are betting on, is one of the most useful habits a new quant can build.

## Both are bets on autocorrelation

Strip away the stories and both philosophies make a claim about **autocorrelation**: whether past returns predict future returns.

If returns are positively autocorrelated, a positive return tends to be followed by another positive return. That is momentum. If they are negatively autocorrelated, a positive return tends to be followed by a negative one. That is mean reversion. If they are uncorrelated, past returns tell you nothing, and neither strategy works.

A simple forecast makes this concrete. Suppose the lag-1 autocorrelation of daily returns is $\rho$. Then a crude forecast of tomorrow's return is $\rho$ times today's return. If a stock rose 2% today:

- With $\rho = 0.1$, the forecast is $0.1 \times 2 = 0.2$, so about +0.2% tomorrow: momentum.
- With $\rho = -0.1$, the forecast is $-0.1 \times 2 = -0.2$, so about −0.2% tomorrow: reversion.

Real autocorrelations are small and noisy, which is why both strategies need many trades or many assets to work.

## A test across horizons: the variance ratio

A neat diagnostic is the **variance ratio**. If returns were independent, the variance of a $q$-day return would be exactly $q$ times the variance of a one-day return. So compare them:

$$
VR(q) = \frac{\text{Var}(q\text{-day return})}{q \times \text{Var}(1\text{-day return})}
$$

A ratio above 1 means multi-day moves are bigger than independence would predict: trends are building up (momentum). Below 1 means multi-day moves are smaller than expected: moves are partly reversing (mean reversion).

Hypothetical example: a series has 1% daily volatility. Under independence, 5-day volatility would be $\sqrt{5} \approx 2.24$ in percent.

- If measured 5-day volatility is 2.5%: $VR = 2.5^2 / (5 \times 1^2) = 6.25 / 5 = 1.25$. Trending.
- If it is 1.8%: $VR = 1.8^2 / 5 = 3.24 / 5 \approx 0.65$. Reverting.

The same asset can show a ratio below 1 at short horizons and above 1 at longer ones. That is the main reason both philosophies coexist: they often operate at different time scales.

## Why momentum might exist

Momentum stories usually rely on information spreading slowly:

- **Underreaction.** Investors update too slowly to news, so prices drift in the direction of the news for weeks or months.
- **Herding and flows.** Rising prices attract more buyers, including funds that chase performance, which pushes prices further.
- **Slow-moving fundamentals.** Changes in earnings, economic conditions or monetary policy tend to persist, and prices follow them in stages.

Trend-following in futures and cross-sectional momentum in stocks (buy recent winners, sell recent losers) are the classic implementations.

## Why mean reversion might exist

Mean reversion stories usually rely on temporary price pressure:

- **Liquidity demands.** A large seller pushes the price below fair value; once the selling ends, the price recovers. The reversal is the payment to whoever supplied liquidity.
- **Overreaction.** Investors sometimes overreact to vivid news, and prices partially snap back.
- **An anchor.** Mean reversion is strongest when there is something to revert to: the spread between two closely related assets, a futures price and its cash equivalent, or an exchange rate held near a level by policy. Pairs trading and statistical arbitrage rely on this.

Short-horizon reversal in individual stocks and relative-value trades between related instruments are the classic implementations.

## They feel completely different to trade

The two philosophies produce opposite return profiles, and this matters as much as their average returns.

A hypothetical momentum strategy might win only 40% of its trades, with an average win of 3 units and an average loss of 1.5 units:

$$
0.4 \times 3 - 0.6 \times 1.5 = 1.2 - 0.9 = 0.3
$$

A hypothetical mean-reversion strategy might win 75% of its trades, with an average win of 1 unit and an average loss of 1.8 units:

$$
0.75 \times 1 - 0.25 \times 1.8 = 0.75 - 0.45 = 0.3
$$

Same expected value per trade, 0.3 units. Completely different experience.

- **Momentum** loses often, in small amounts, and occasionally makes a large gain when a big trend develops. Returns are **positively skewed**. The emotional challenge is sitting through long strings of small losses.
- **Mean reversion** wins often, in small amounts, and occasionally takes a large loss when the "temporary" move turns out to be permanent. Returns are **negatively skewed**. The emotional challenge is that it feels safe right until it is not.

This also explains how the two treat risk controls differently. Stop-losses fit naturally with momentum: a position moving against you is evidence the trend is over. For mean reversion, a position moving against you often means the opportunity just got better, so a mechanical stop can cut trades at their best entry point. Mean reversion instead needs a clear rule for when the anchor itself has broken.

## Choosing, and combining

The real question is not "which is right?" but "which effect dominates here, at this horizon, and why?" A good strategy starts with a reason, not just a pattern: who is pushing the price, and why would that push continue or reverse?

Because the two philosophies often pay off in different conditions, combining them can smooth returns. Trend strategies tend to do well when markets move persistently in one direction, including sustained selloffs; mean reversion tends to do well in choppy, range-bound markets. Their returns are often weakly or even negatively correlated, which is exactly what you want when diversifying.

## Takeaways

- Momentum bets that recent returns continue; mean reversion bets they reverse. Both are claims about autocorrelation.
- The variance ratio compares multi-period variance to one-period variance: above 1 suggests trending, below 1 suggests reverting.
- The same asset can revert at one horizon and trend at another.
- Momentum typically comes from slow information diffusion and flows; mean reversion from temporary liquidity pressure or a strong anchor.
- Momentum is positively skewed (many small losses, rare big wins); mean reversion is negatively skewed (many small wins, rare big losses).
- Stop-losses suit momentum more than mean reversion, and combining the two can diversify a portfolio.
