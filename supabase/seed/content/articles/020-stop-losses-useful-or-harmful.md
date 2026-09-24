---
title: "Stop Losses: Useful or Harmful?"
topic_tag: "trading"
---

Ask ten traders about stop losses and you'll get ten confident answers. "Always use a stop." "Stops just get you shaken out before the move." "Stops are for amateurs; professionals size properly." Each of these contains some truth. The useful way to think about stops is not as good or bad, but as a tool with a specific effect, one that helps some strategies, hurts others, and is often misunderstood.

## What a stop loss actually is

A stop loss is a rule that exits a position once the price moves against you by a set amount. Buy at \$100 with a stop at \$95, and if the price trades down to \$95, you sell.

It's worth being precise about what this does and doesn't do. A stop **changes the shape of your outcomes**: it cuts off the left tail of individual trades. It does **not**, by itself, create edge.

## The random-walk result: stops don't create expectancy

Suppose a price moves like a fair coin: each step it goes up or down \$1 with equal probability. There's no trend and no mean reversion, just noise.

You buy and set a stop \$2 below and a profit target \$6 above. How often do you hit the target first? For a symmetric random walk, the probability of reaching the upper level before the lower one is proportional to the distance to the lower one:

$$
P(\text{target first}) = \frac{2}{2 + 6} = 0.25
$$

Your expected result per trade is:

$$
0.25 \times 6 - 0.75 \times 2 = 1.5 - 1.5 = 0
$$

Zero. Try any combination of stop and target and you'll get the same answer. Tight stop, wide target: low win rate, big wins. Wide stop, tight target: high win rate, small wins. The expectancy is always zero. **On a random walk, stops and targets just trade win rate against payoff size. They move expectancy around, but they can't create it.**

Then add costs. Every stop-out is a trade, and every trade pays spread and fees. On pure noise, a strategy that stops out frequently has *negative* expectancy after costs, and the tighter the stop, the more often it pays.

So the question becomes: **what does the price process look like after you've entered?**

## When stops help: trending behaviour

If price moves tend to continue (momentum), then a trade that's going against you is more likely to *keep* going against you. Cutting it early saves money on average. Letting winners run captures the continuation.

This is why trend-following strategies almost always use some form of stop or trailing exit. The stop isn't a separate risk tool bolted on. It's part of the signal. The strategy's thesis is "moves persist", and the stop is the logical exit when the move reverses.

## When stops hurt: mean-reverting behaviour

If price moves tend to reverse (mean reversion), a trade that has moved against you is now a *better* trade than when you entered: the price is further from fair value and more likely to snap back. A stop exits right at the moment the expected return is highest.

Mean-reversion traders who add tight stops often find that the stops systematically sell the bottom and turn a profitable strategy into a losing one. These strategies usually control risk another way: small position sizes, diversification across many independent bets, and exits based on time or on the thesis being invalidated, not on price alone.

The general rule: **a stop should match the strategy's logic.** If your edge says adverse moves are temporary, a price stop fights your own edge.

## The real risks stops don't cover

Even when stops are appropriate, they don't deliver the clean loss they promise.

**Gaps.** A stop is usually an instruction to sell *once the price is reached*, not a guarantee of selling *at* that price. Hypothetical example: you buy at \$100 with a stop at \$95. Overnight, bad news arrives and the stock opens at \$88. Your stop triggers at the open and you sell around \$88. Your planned \$5 loss per share is actually \$12. Any sizing plan that assumed a maximum \$5 loss just underestimated risk by more than a factor of two.

**Slippage in fast markets.** When prices fall quickly, many stops trigger at the same time, and they all want to sell into thin liquidity. Fills can be much worse than the stop level.

**Predictable levels.** Stops placed at obvious round numbers or just below recent lows cluster together. Clustered stops can be triggered by short-lived moves, and some participants deliberately push price through them.

## Stops as a sizing tool, not a signal

The most defensible use of a stop for many traders is as an input to **position sizing**. As covered in the position sizing article, if you know roughly where you'll exit when wrong, you can size so that the loss at that level is a fixed fraction of your account.

In that role, the stop is less about predicting price and more about defining risk in advance, so a single trade can't do disproportionate damage. Even then, remember gaps: size assuming the stop may fill worse than planned, especially for positions held overnight or through scheduled announcements.

There's also a behavioural argument, and it's a real one. People are bad at closing losing trades. They hope, they average down, they tell themselves stories. A pre-committed exit rule removes that decision from the moment when you're least able to make it well. For a discretionary trader, a stop is often less about the market and more about protecting yourself from yourself.

## A better question to ask

Instead of "should I use stops?", ask:

1. **Does my strategy's edge come from continuation or reversal?** Stops fit the first; they usually fight the second.
2. **Have I tested the strategy with and without stops, after costs?** The answer often surprises people.
3. **What's my plan if the market gaps through my stop?** If the answer is "that won't happen", size smaller.
4. **Would a time-based or thesis-based exit work better?** "Exit if the reason I entered is no longer true" is often a better rule than "exit if price hits X".

## Takeaways

- On a pure random walk, stops and targets reshape win rate and payoff but can't create expectancy. After costs, frequent stops lose money.
- Stops fit momentum strategies, where adverse moves tend to continue. They often hurt mean-reversion strategies, where adverse moves tend to reverse.
- A stop doesn't guarantee the exit price. Gaps and fast markets can make real losses much larger than planned.
- The strongest case for stops is defining risk for sizing and enforcing discipline, not predicting price.
- Test with and without stops, after costs, and make the exit rule match your strategy's logic.
