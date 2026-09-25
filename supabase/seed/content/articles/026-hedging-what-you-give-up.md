---
title: "Hedging: What You Give Up"
topic_tag: "trading"
---

Hedging is often described as if it were pure good: you reduce risk, you sleep better, done. But a hedge is a trade like any other, and every trade has a price. Sometimes the price is explicit, like an option premium. Sometimes it is hidden, like the expected return you quietly surrender or the residual risk the hedge fails to remove. A good trader hedges constantly, and a good trader also knows exactly what each hedge is costing. This article walks through the four main things you give up.

## 1. Expected return

The most important cost is the one most people forget. If you hold a risky asset because it pays a risk premium, and you hedge away the risk, you also hedge away the premium.

A hypothetical example: you manage a \$1 million stock portfolio with a **beta** of 1.2, meaning it tends to move 1.2\% for every 1\% move in the market. You want to isolate the stock-picking skill in the portfolio, so you short \$1.2 million of index futures. Now a broad market move roughly cancels out.

But suppose the market is expected to earn a premium of 5% a year over cash. Your unhedged portfolio would have expected to earn $1.2 \times 5 = 6$ percent a year from that premium, about \$60,000 a year in expectation. The hedge removes it. What is left is your stock-picking alpha plus cash interest, minus costs.

That can be exactly the right decision. If your edge is stock selection, you do not want your results dominated by the market. But be clear about the trade: you converted a portfolio with a high expected return and high risk into one with a lower expected return and lower risk. You did not get risk reduction for free.

## 2. Upside

Some hedges remove bad outcomes without removing good ones. Those cost money up front. Others are free up front but cap your gains. There is no hedge that removes the downside, keeps the upside and costs nothing.

Take a hypothetical stock at \$100. You buy a one-year put option with a strike of \$90 for \$4. The put pays the amount the stock ends below \$90.

| Stock in one year | Unhedged P&L | Hedged P&L |
|---|---|---|
| \$130 | +\$30 | +\$26 |
| \$100 | \$0 | −\$4 |
| \$90 | −\$10 | −\$14 |
| \$70 | −\$30 | −\$14 |

The hedge caps your worst case at −\$14 (the \$10 drop to the strike plus the \$4 premium). In exchange, every good outcome is \$4 worse, and if the stock goes nowhere, you simply lose the \$4. In a calm year, the hedge looks like wasted money. That is not a mistake; it is what insurance looks like when you do not need it.

To avoid paying the premium, you could also sell a call with a strike of \$115, collecting, say, another \$4. This **collar** costs nothing up front, but now your gains stop at \$115. In the \$130 scenario, you earn \$15 instead of \$30. You paid for the downside protection with the upside instead of with cash.

## 3. Explicit costs

Hedges cost money to put on and to maintain:

- **Transaction costs.** Every hedge trade pays spread, fees and possibly impact. Hedges that must be adjusted frequently, such as delta hedges on options, pay these costs again and again.
- **Option premiums.** Protective options are often priced above their expected payoff, because hedgers are willing to pay for insurance. The article on who sells options explains why this premium tends to persist.
- **Carry and financing.** Shorting a futures contract, borrowing a stock or holding a currency forward all have carry. If the thing you short pays a high dividend or interest rate, you pay it.
- **Margin and liquidity.** A futures hedge can require cash to cover losses on the hedge leg immediately, even if the offsetting gain on your portfolio is not yet realized. Hedges can create cash crunches.

## 4. Basis risk: the hedge that does not quite match

The perfect hedge is the exact same asset, shorted. Usually, you hedge with something similar instead: an index future against a stock portfolio, a related commodity against an input you actually buy. The difference between the two is **basis risk**, and it is often larger than people expect.

With a correlation $\rho$ between your position and the hedge instrument, the best possible (minimum-variance) hedge still leaves a fraction $1 - \rho^2$ of the original variance. Take square roots to translate that into volatility:

- $\rho = 0.90$: $1 - 0.81 = 0.19$ of the variance remains, and $\sqrt{0.19} \approx 0.44$, so about 44% of the original volatility is still there.
- $\rho = 0.95$: $1 - 0.9025 = 0.0975$ of the variance remains, and $\sqrt{0.0975} \approx 0.31$, so about 31% of the volatility.
- $\rho = 0.99$: about 14% of the volatility remains.

A correlation of 0.9 sounds excellent, yet the hedge only removes a bit more than half of your risk measured in volatility. And correlations are not constant; they tend to shift during stress, which is exactly when you need the hedge most. The article on why correlation is not a constant covers this.

## Deciding whether to hedge

Given all these costs, when is a hedge worth it? A few questions help:

- **Which risk do you want to be paid for?** Keep the risks you have an edge in, hedge the ones you do not. A stock picker hedges the market. A market maker hedges inventory. Neither wants to be paid for guessing the index.
- **What would the unhedged loss do to you?** If a bad outcome would force you to stop trading, sell at the worst time, or breach a limit, the hedge is buying survival, which is worth a lot more than its expected cost.
- **Is the hedge cheaper than just holding less?** Sometimes the simplest hedge is a smaller position. It has no basis risk and no premium.
- **Will you actually keep it on?** A hedge removed after a few months of "wasted" premium usually disappears right before it would have paid off.

## Takeaways

- Hedging always has a price; the question is what form it takes.
- Hedging a risk also removes the premium you were being paid for bearing it.
- Protection that keeps your upside costs cash up front; protection that costs nothing up front usually gives up upside.
- Transaction costs, option premiums, carry and margin needs all add to the explicit cost of hedging.
- Basis risk is large: even with 0.9 correlation, the best hedge leaves about 44% of the volatility.
- Hedge the risks you have no edge in, especially those that could force you out of the game.
