---
title: "Capacity: Why Good Strategies Can't Just Scale"
topic_tag: "trading"
---

Suppose you find a strategy that reliably earns 10% a year on \$100,000. The obvious next thought is: put in \$100 million and earn \$10 million a year. It doesn't work that way, and the reason is one of the most important and least discussed ideas in trading: **capacity**, the amount of money a strategy can run before its returns are eaten by its own trading.

## Why returns shrink as size grows

A strategy's gross return comes from its signals: buying things that go up, selling things that go down. That part doesn't care how big you are. The *costs* of acting on those signals do.

As covered in the article on trading costs, market impact, the price move you cause by trading, grows with your order size relative to the market's normal volume. When you're small, your orders are a rounding error and you trade near the quoted price. When you're large, every buy order pushes the price up before you've finished, and every sell order pushes it down.

So there are two forces:

- **Gross return (in percent)** stays roughly constant as you scale.
- **Cost (in percent)** rises as you scale.

Eventually cost equals gross return, and the strategy earns nothing. That point is sometimes called the *break-even capacity*.

## A worked example

Let's build a simple, clearly hypothetical model. A strategy earns 10% a year gross. Its annual trading costs, as a percentage of assets, grow with the square root of assets under management (AUM), and reach the full 10% at \$100 million. That gives a net return of:

$$
r(A) = 10\% \times \left( 1 - \sqrt{\frac{A}{100}} \right)
$$

with $A$ in millions of dollars. Here's what that looks like:

| AUM | Net return | Dollar profit per year |
|---|---|---|
| \$1M | about 9.0\% | about \$90,000 |
| \$10M | about 6.8\% | about \$684,000 |
| \$25M | 5.0\% | \$1,250,000 |
| \$44M | about 3.3\% | about \$1,480,000 |
| \$100M | 0\% | \$0 |

Two things stand out.

First, **percentage returns fall steadily from the very first dollar.** There's no size at which the strategy is "free" to scale; every extra dollar makes every other dollar a little less profitable.

Second, **total dollar profit peaks well before break-even.** In this model, dollar profit is highest at about \$44 million, where the net return has fallen to a third of the gross. Solving it exactly: dollar profit $A \times r(A)$ is maximised where $\sqrt{A / 100} = 2/3$, which is $A \approx 44.4$ million. Beyond that point, adding money *reduces* the total profit, because the extra costs on all the existing money outweigh what the new money earns.

## The conflict of interest

Notice the tension this creates. An investor cares about percentage return, which is highest when the fund is small. A fund manager paid a percentage of assets cares about total dollars, which are maximised at a much larger size, and management fees keep growing even past the point where total trading profit starts falling.

This is why well-regarded funds often **close to new money** or return capital to investors. The best-performing strategies are frequently the ones that deliberately stay small. It's also why a strategy's historical returns at a small size tell you very little about what it would earn at ten times the size.

## What determines capacity

Capacity isn't a fixed property; it depends on how and where the strategy trades.

- **Liquidity of the instruments.** Strategies in large, heavily traded markets (major index futures, large-company stocks, major currencies) have far more capacity than ones in small stocks or niche instruments.
- **Turnover.** A strategy that turns its portfolio over daily pays impact 250 times a year; one that rebalances monthly pays it 12 times. Lower turnover usually means much higher capacity.
- **Holding period and signal decay.** If a signal's edge disappears within minutes, you must trade immediately and pay full impact. If it lasts for weeks, you can spread trades out patiently and pay much less.
- **Breadth.** Spreading the same idea across hundreds of instruments means each individual order is smaller, which reduces impact.
- **Crowding.** If many funds run similar strategies, they're all trading the same direction at the same time, so the market impact is shared, and effective capacity for everyone falls.

The last point is subtle and dangerous: your costs depend not just on your own size but on everyone else doing the same thing.

## The typical capacity hierarchy

Very roughly, and with plenty of exceptions:

- **High-frequency and short-term strategies** often have the highest Sharpe ratios and the lowest capacity. Their edge per trade is tiny, so even small impact destroys it.
- **Medium-term statistical strategies** sit in the middle.
- **Slow strategies**, such as long-horizon factor tilts and trend-following in liquid futures, tend to have lower Sharpe ratios but can absorb very large amounts of money.

This is a real trade-off. It's why the quant industry contains both small, extremely profitable firms that run very little outside capital and huge firms that run enormous amounts at more modest returns.

## Estimating capacity in practice

A practical approach for your own research:

1. **Put a realistic impact model in the backtest** (the square-root model is a common starting point), with trade sizes that scale with a chosen AUM.
2. **Re-run the backtest at several AUM levels**: for example 1x, 10x and 100x your starting size.
3. **Plot net Sharpe and net dollar profit against AUM.** Look for where the Sharpe drops sharply and where dollar profit peaks.
4. **Cap position size as a share of daily volume.** A common hypothetical guardrail is never trading more than a few percent of an instrument's average daily volume.
5. **Be conservative.** Impact models are approximate, and live costs almost always turn out higher than modelled.

## Takeaways

- Capacity is how much money a strategy can run before costs, mainly market impact, eat its returns.
- Percentage returns decline from the first dollar; total dollar profit peaks well before break-even. In the example, it peaks at about \$44M when break-even is \$100M.
- Investors (who care about percentage returns) and managers (who care about dollars) want different sizes.
- Liquidity, turnover, signal decay, breadth and crowding determine capacity.
- Always backtest a strategy at the size you actually intend to trade, not the size that makes the numbers look best.
