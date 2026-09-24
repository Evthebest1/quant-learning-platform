---
title: "PnL Attribution: Where Did the Money Come From?"
topic_tag: "trading"
---

At the end of every trading day, every professional desk asks the same two questions: *how much did we make or lose*, and *why?* The first is accounting. The second is **PnL attribution**: breaking your profit and loss into the pieces that caused it. It sounds like bookkeeping, but it's one of the most useful habits in trading, because it tells you whether you're being paid for the thing you think you're good at.

## Why the total isn't enough

Suppose you ran a stock-picking strategy last month and made money. Good news? Maybe. Consider three versions of that month:

1. The market rose strongly, all your stocks rose with it, and your picks did no better than the market.
2. The market was flat, and your picks outperformed.
3. Your picks outperformed, but most of the gain was eaten by trading costs.

Same headline number, completely different stories. In case 1 you have no evidence of skill. You just held market exposure, which you could have bought far more cheaply with an index fund. In case 2 your edge is showing up. In case 3 your signal works but your execution is broken.

Attribution is how you tell these apart.

## The simplest attribution: market vs. everything else

The most basic breakdown splits a position's return into a part explained by the overall market and a leftover part, often called alpha or residual:

$$
r_{\text{stock}} = \beta \times r_{\text{market}} + r_{\text{residual}}
$$

Here $\beta$ (beta) measures how sensitive the stock is to market moves. A beta of 1.2 means the stock tends to move 1.2% for every 1% move in the market.

Hypothetical example: you hold \$1,000,000 of a stock with beta 1.2. Over the month, the market rises 2% and the stock rises 3.5%.

- Total PnL: $1{,}000{,}000 \times 0.035 = 35{,}000$, so \$35,000.
- Market (beta) PnL: $1{,}000{,}000 \times 1.2 \times 0.02 = 24{,}000$, so \$24,000.
- Residual PnL: $35{,}000 - 24{,}000 = 11{,}000$, so \$11,000.

Of your \$35,000, about \$24,000 came from simply being exposed to the market. Only \$11,000 is plausibly due to your stock selection. If your strategy is pitched as "stock picking", that \$11,000 is the number that matters, and it's the one you should track over time.

## Adding more layers

Real attribution systems go further. A typical breakdown for an equity strategy might look like this:

| Component | Question it answers |
|---|---|
| Market (beta) | How much came from overall market direction? |
| Sector / industry | How much came from being overweight tech, energy, etc.? |
| Style factors | How much came from exposures like size, value, momentum? |
| Stock-specific (residual) | How much is left after all known factors? |
| Trading costs | How much did spread, fees, slippage and impact cost? |
| Financing | What did borrowing, stock loan fees, and cash interest add or cost? |

The factor layers use the same logic as the beta example, just with more explanatory variables. The factor and portfolio modules on this platform cover how those models are built. The principle is always the same: **explain as much of the PnL as you can with things you could have bought cheaply, and see what's left.**

For derivatives books, attribution is organised around sensitivities instead: how much PnL came from the underlying moving, from the passage of time, from changes in implied volatility, and so on. The structure is the same: decompose the total into drivers, then look at each one.

## Execution attribution

A separate but equally important breakdown compares what you *intended* to earn with what you *actually* earned. One common approach is to compare three prices for every trade:

- The price when the decision was made (the "paper" price).
- The price at which you actually traded.
- The price at some later point (to see if the signal was right).

Hypothetical example: your model says buy at \$50.00. By the time your orders fill, your average price is \$50.08. The stock later reaches \$51.00. Your signal "earned" \$1.00 per share on paper, but you captured only \$0.92; \$0.08 per share, 8% of the gross signal, went to execution. If that ratio is consistent, it's a serious number, and it's invisible in the total PnL unless you break it out.

## What attribution tells you to do

Attribution is valuable because each outcome points to a different action:

- **Most PnL is beta.** You're running an expensive index fund. Either hedge the market exposure so your results reflect your actual skill, or accept that you're a market-exposure product.
- **Most PnL comes from an unintended factor.** For example, a "stock-picking" strategy that is really just a bet on small companies. Decide whether you want that exposure deliberately, and if not, neutralise it.
- **Residual is positive but costs eat it.** The signal works; fix execution, trade less, or trade more patiently.
- **Residual is zero or negative over a long period.** The signal probably doesn't work, no matter what the backtest said.

## A useful discipline

Many professional traders write a short PnL explanation every day: the total, the top drivers, and anything they didn't expect. The habit forces you to confront the gap between your story and the numbers. "I made money because my thesis was right" often turns out, on inspection, to be "I made money because everything went up."

It also protects you from a very human trap: taking credit for good outcomes and blaming bad ones on luck. Attribution applies the same lens to both.

## Takeaways

- Total PnL tells you *how much*; attribution tells you *why*. The "why" decides what you should do next.
- The simplest split is market (beta) PnL versus residual. In the example, \$24,000 of \$35,000 was just market exposure.
- Real systems add sectors, style factors, costs and financing, and attribute derivatives by their sensitivities.
- Execution attribution compares decision price, fill price and later price to measure how much edge is lost in trading.
- Make it a routine. A daily written PnL explanation keeps you honest about where your returns really come from.
