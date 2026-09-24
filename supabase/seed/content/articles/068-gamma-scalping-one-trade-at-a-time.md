---
title: "Gamma Scalping, One Trade at a Time"
topic_tag: "derivatives"
---

Gamma scalping is the trade that makes the Greeks click. It takes an abstract idea (an option's delta changes as the stock moves) and turns it into a concrete routine: buy an option, hedge it, and then mechanically sell when the stock goes up and buy when it goes down. Done right, you make money from the stock moving, in either direction, without ever having a view on which way it goes. This article walks through one position, trade by trade, with actual numbers.

## The setup

Assume a stock at \$100. You buy at-the-money calls struck at 100, expiring in three months, on 1,000 shares in total. The market prices them at 20% implied volatility, and interest rates are zero to keep things clean. Black-Scholes gives:

- Call price: about \$3.99 per share, so \$3,988 for the position.
- Delta: about 0.52, so the position behaves like being long 520 shares.
- Gamma: about 0.040 per share, so for every \$1 the stock moves, the position's delta changes by about 40 shares.

You do not want a directional bet. So you **sell 520 shares** against the calls. Your net delta is now zero: a tiny move in the stock, up or down, leaves your total value unchanged. This is a delta-neutral, long-gamma position.

## Trade 1: the stock rises

The stock rallies from \$100 to \$102. What happened?

- The calls rose from \$3.99 to about \$5.11 per share: a gain of about \$1,119 on 1,000 shares.
- The 520 shares you are short lost \$2 each: a loss of \$1,040.
- Net: about **+\$79**.

You made money on a position that was supposed to be neutral. Why? Because as the stock rose, the calls' delta grew, from 0.52 to about 0.60. The calls gained faster than the short stock lost. That is gamma at work.

The second-order approximation predicts this almost exactly:

$$\text{P\&L} \approx \tfrac{1}{2}\,\Gamma\,(\Delta S)^2 = \tfrac{1}{2} \times 0.040 \times 1000 \times 2^2 \approx 80$$

Now, at \$102, your position is no longer neutral. Your calls have a delta of 0.60, so you are long about 598 shares' worth but only short 520. You are net long 78 shares. To get back to neutral, you **sell 78 more shares at \$102**.

Read that again: the stock went up, and your hedging rule told you to sell. You are selling high.

## Trade 2: the stock falls back

Now the stock drops back to \$100.

- The calls fall from about \$5.11 back to \$3.99: a loss of about \$1,119.
- You are now short 598 shares, which gained \$2 each: a gain of about \$1,196.
- Net: about **+\$77**.

Back at \$100, the calls' delta is 0.52 again, but you are short 598 shares. You are net short 78, so you **buy back 78 shares at \$100**. The stock went down, and your rule told you to buy. You are buying low.

## Adding it up

Over one round trip, 100 to 102 and back to 100, the stock ended where it started, yet you made about \$156. You sold 78 shares at \$102 and bought them back at \$100, which is exactly where that profit came from: 78 times \$2 is \$156.

That is gamma scalping. Being long gamma means your hedging trades are automatically counter-trend: sell into rallies, buy into dips. Every oscillation lets you lock in a little profit. The bigger the moves, the more you make, because the gain scales with the square of the move. A \$4 swing would have earned about four times as much as a \$2 swing.

## The catch: you are paying rent

If this sounds too good, it is because we skipped time. While you wait for the stock to move, the calls lose value through time decay (theta). For this position, theta is about \$22 per calendar day, or about \$32 per trading day if you count only days the market is open.

So the question is not "will the stock move?" but "will it move enough?" Each trading day, you need the gamma gains to beat about \$32. Setting $\tfrac{1}{2}\Gamma(\Delta S)^2$ equal to the daily theta and solving gives a breakeven daily move of about \$1.26, which is exactly

$$S \times \frac{\sigma_{\text{implied}}}{\sqrt{252}} = 100 \times \frac{0.20}{\sqrt{252}} \approx 1.26$$

In other words, you break even when the stock moves by roughly what the 20% implied volatility predicted. If the stock realizes more than 20% volatility, the scalping gains outrun the rent and you profit. If it realizes less, time decay wins. Gamma scalping is a bet that realized volatility will exceed implied volatility. The companion article on theta develops this identity in more detail.

## Practical wrinkles

Real gamma scalping is messier than two clean trades:

- **When to rehedge.** You cannot hedge continuously. Traders rehedge on a time schedule (every hour, end of day) or on a move threshold (every \$1). Hedging too often racks up transaction costs; too rarely, and you miss oscillations and carry more directional risk between hedges.
- **Transaction costs.** Each hedge trade pays the bid-ask spread and commissions. With a \$156 edge per round trip, a few cents per share on 78 shares barely matters. With small moves and frequent rehedging, costs can eat everything.
- **Trends hurt less than you would think, but still hurt.** If the stock rises steadily from 100 to 110 without pulling back, you keep selling as it rises and never get to buy back lower. You still capture the convexity along the way, but you do not get the extra oscillation profits of a choppy market.
- **Gamma is not constant.** It is highest near the strike and near expiry. As the stock drifts away from 100, gamma falls and the scalping opportunities shrink, as does the theta you are paying.

## Why this matters for your understanding

Gamma scalping reveals what an option really is: a package of future hedging trades. When you buy an option and delta-hedge it, you have bought the right to trade the stock counter-trend, and you pay for that right through theta. The option's price is the market's estimate of how much those hedging profits will be worth. This is why implied volatility is the number that matters: it sets both the rent and the breakeven.

The "Options, Greeks & Volatility" module covers delta, gamma and theta formally. Try building this example in a spreadsheet or Python with a simulated price path, and watch the running P&L as you rehedge.

## Takeaways

- A delta-hedged long option position profits from stock moves in either direction, because gamma makes the option gain faster than the hedge loses.
- Rehedging a long-gamma position forces you to sell after rallies and buy after dips.
- The P&L from one move is approximately one half of gamma times the move squared.
- Theta is the cost: you profit only if the stock moves more than implied volatility predicted.
- Rehedging frequency, transaction costs and changing gamma make real scalping noisier than the textbook version.
