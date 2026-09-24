---
title: "Trading Costs That Silently Kill Strategies"
topic_tag: "trading"
---

The graveyard of trading strategies is full of ideas that worked beautifully in a backtest and lost money live. The single most common cause isn't a bad signal. It's **costs**: the small, unglamorous frictions paid every time you trade. Each looks negligible on its own. Together, multiplied by how often you trade, they can eat an entire edge. This article walks through the four main costs, how to estimate each, and why they matter far more than beginners expect.

## The four main costs

### 1. The bid-ask spread

At any moment, there's a price at which you can buy immediately (the ask) and a slightly lower price at which you can sell immediately (the bid). If you buy at the ask and sell at the bid, you lose the spread even if the "price" didn't move.

Costs are usually measured in **basis points (bps)**, hundredths of a percent: 1 bp = 0.01%. If a stock's mid price is \$50.00 with a bid of \$49.99 and an ask of \$50.01, the spread is \$0.02, or 4 bps. Crossing it costs you half the spread each way, 2 bps to get in and 2 bps to get out, so 4 bps per round trip.

### 2. Commissions and fees

Broker commissions, exchange fees, clearing fees, and in some markets transaction taxes. These are the most visible cost and, for most active strategies, often not the biggest one.

### 3. Slippage

Slippage is the gap between the price you expected when you decided to trade and the price you actually got. It comes from latency (the price moved while your order travelled), from the market moving before your order finished filling, and from misjudging available liquidity. Backtests that assume you trade exactly at the closing price or at the moment the signal fires ignore slippage completely.

### 4. Market impact

Impact is the price move *you cause* by trading. When you buy a meaningful amount, you use up the sellers at the best price, then the next price, and so on. Other participants also see the buying pressure and adjust. The larger your order relative to normal volume, the further you push the price against yourself.

A widely used rule of thumb is the **square-root impact model**:

$$
\text{impact} \approx c \times \sigma_{\text{daily}} \times \sqrt{\frac{Q}{V}}
$$

where $\sigma_{\text{daily}}$ is the stock's daily volatility, $Q$ is your order size, $V$ is its average daily volume, and $c$ is a constant of order 1 that depends on the market. With a hypothetical 2% daily volatility and $c = 1$:

- Trading 1% of daily volume: $0.02 \times \sqrt{0.01} = 0.002$, about 20 bps.
- Trading 0.1% of daily volume: $0.02 \times \sqrt{0.001} \approx 0.0006$, about 6 bps.

Notice the square root. Trading ten times more doesn't cost ten times more per share, but it costs about three times more per share, and the total cost grows faster than the trade size. Impact is the cost that punishes success: it's small when you're small and it grows as you scale.

## A worked cost budget

Here's a hypothetical short-term strategy that expects to earn 10 bps per round trip on average, before costs. A plausible cost stack:

| Cost | Per round trip |
|---|---|
| Spread (half-spread in and out) | 4 bps |
| Fees and commissions | 1 bp |
| Slippage | 2 bps |
| Market impact | 3 bps |
| **Total** | **10 bps** |

Net edge: zero. Every trade is a coin flip that pays the broker and the market maker. And this strategy would have looked great in a backtest that ignored costs, possibly with an attractive Sharpe ratio, since the gross returns are real.

Now scale it up. If the strategy trades its whole capital once a day, about 250 round trips a year, then 10 bps per round trip is 25% a year of cost drag. **Frequency multiplies everything.** A cost that's trivial for a strategy that trades monthly is fatal for one that trades daily.

## Why backtests hide costs

- **Mid-price fills.** Many backtests assume you trade at the mid or the last price, which silently gifts you half the spread on every trade.
- **Perfect timing.** The backtest trades at the same closing price that generated the signal, which is impossible in real life.
- **Ignoring size.** Impact depends on your order size. A backtest that assumes you can trade any amount at the quoted price is only valid for tiny sizes.
- **Illiquid names.** Many "amazing" backtested returns come from small, illiquid stocks where the real spread and impact are huge. The signal may be real, but it's not capturable.

## How professionals deal with costs

- **Model costs before you trade, not after.** Build spread, fees and an impact estimate into the backtest from day one, and be pessimistic.
- **Compare gross edge per trade with cost per trade.** A useful sanity check is the ratio of expected gross profit per trade to expected cost per trade. If it's close to 1, the strategy is fragile; small errors in either number flip it to losing.
- **Trade less.** Often the best improvement to a strategy is to require a bigger signal before trading, or to trade only part of the way toward the target position. The article on cost-aware turnover goes into this.
- **Trade patiently.** Splitting large orders over time, using limit orders, and trading when liquidity is high all reduce impact and spread, at the cost of some delay.
- **Measure live costs.** Compare actual fills against the decision price on every trade, and feed those numbers back into your models.

## Takeaways

- The four main costs are spread, fees, slippage and market impact. Fees are the most visible and often the smallest.
- Costs are measured in basis points per trade, then multiplied by how often you trade. Frequency turns small costs into large drag.
- Market impact grows roughly with the square root of trade size relative to volume, so it gets worse as the strategy scales.
- Backtests that fill at mid, at the signal price, or at unlimited size overstate returns, sometimes completely.
- If gross edge per trade isn't comfortably larger than cost per trade, the strategy doesn't really exist.
