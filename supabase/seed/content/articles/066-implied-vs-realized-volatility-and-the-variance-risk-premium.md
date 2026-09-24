---
title: "Implied vs Realized Volatility and the Variance Risk Premium"
topic_tag: "derivatives"
---

Every option price contains a forecast. Not a forecast of where the stock goes, but of how much it will move. That forecast is called implied volatility, and the market's track record with it has a curious, persistent bias: on average, it guesses too high. The gap between what options imply and what actually happens is called the variance risk premium, and it is one of the most studied and most traded patterns in derivatives. This article explains what the two volatilities are, why the gap exists, and why "just sell options" is not the free lunch it sounds like.

## Two kinds of volatility

**Realized volatility** is backward-looking. Take a stock's daily returns over some window, compute their standard deviation, and scale it to a year. If daily returns have a standard deviation of 1%, annualized realized volatility is roughly

$$\sigma_{\text{realized}} = 1\% \times \sqrt{252} \approx 15.9\%$$

because there are about 252 trading days in a year and variance adds up over time, so standard deviation grows with the square root of time.

**Implied volatility** is forward-looking. You take the market price of an option, plug everything you know into Black-Scholes (stock price, strike, time, interest rate) and solve for the one input you do not know: $\sigma$. That number is the volatility the market is "charging" you for. It is not a measurement of anything that has happened. It is a price, quoted in volatility units.

The key point: implied volatility is what you pay, realized volatility is what you get. Whether an option was cheap or expensive is only known after the fact, once you see how much the stock actually moved.

## What the gap is worth, in dollars

Take a stock at \$100 and a 30-day at-the-money straddle (a call plus a put, both struck at 100). If the market prices it at 20\% implied volatility, Black-Scholes gives a straddle price of about \$4.57. A handy rule of thumb confirms it:

$$\text{ATM straddle} \approx 0.8 \times S \times \sigma \sqrt{T} = 0.8 \times 100 \times 0.20 \times \sqrt{30/365} \approx 4.59$$

Now suppose the stock actually realizes 15% volatility over the month. The same straddle priced at 15% would be worth about \$3.43. If you bought at 20\% and continuously delta-hedged (so that only volatility, not direction, drives your profit), you would expect to lose roughly the difference: about \$1.14 per share of underlying, or around 25% of what you paid. The seller, hedging the same way, expects to earn it.

That is the variance risk premium in one example: options priced at 20%, realized 15%, the seller collects the gap.

## Why the premium exists

If implied volatility were a pure, unbiased forecast, the gap would average zero. Empirically, for broad equity indices, it does not: implied has tended to sit above subsequent realized most of the time. Three reasons fit together.

1. **People want insurance.** Pension funds, asset managers and retail investors hold large amounts of stock. Many are willing to overpay for protection against crashes, in the same way you overpay for home insurance relative to the expected cost of a fire. That demand pushes put prices, and therefore implied volatility, up.
2. **Sellers need compensation for crash risk.** Whoever sells that protection takes the other side of the worst days in the market. Those losses arrive exactly when everything else in their portfolio is also falling, and when they can least afford it. Rational sellers demand a premium for bearing risk that hits at the worst time.
3. **Volatility itself is volatile.** Realized volatility can jump from 12% to 60% in a week. A seller is exposed not just to a big move, but to a regime change, and that uncertainty is priced too.

Notice what this means: the variance risk premium is not a mispricing waiting to be arbitraged away. It is a payment for bearing a specific, unpleasant risk. That is why it persists.

## The catch: the shape of the payoff

Here is the problem with selling volatility. The payoff pattern looks like this: small, steady gains most months, then a rare month with a loss that wipes out a year or more of income.

Continue the example. Say a seller earns the \$1.14 gap in a typical month. Then comes a month where realized volatility is 60\% instead of 15\%. A 60\%-vol straddle over 30 days is worth roughly $0.8 \times 100 \times 0.60 \times \sqrt{30/365} \approx 13.8$, against the \$4.57 collected. That single month costs about \$9, erasing around eight typical months of profit, and in a true crash the loss can be much larger because the stock jumps before you can rehedge.

This is sometimes called "picking up nickels in front of a steamroller." The average return can be positive while the strategy is still dangerous, because:

- the loss distribution has a fat left tail,
- the bad months cluster together and correlate with stock market crashes,
- leverage turns a painful month into a fatal one.

A strategy's Sharpe ratio over a calm five-year window can look spectacular and tell you almost nothing about the tail.

## How professionals actually harvest it

Desks that trade the variance risk premium tend to do a few things differently from someone who simply sells puts every month:

- **Size for the tail, not the average.** Position size is set by asking "what happens if volatility triples overnight?" rather than by the expected return.
- **Hedge the delta.** Delta-hedging isolates the volatility bet so that profit comes from the implied-realized gap rather than from a directional view.
- **Define the risk.** Selling a spread (sell one option, buy a further out-of-the-money one) caps the maximum loss, at the cost of giving up part of the premium.
- **Watch the level of the gap.** When implied volatility is only slightly above recent realized, the cushion is thin. When implied is far above, the premium is richer, though often for good reason.

You will see these mechanics in more depth in the "Options, Greeks & Volatility" module, particularly the lessons on Black-Scholes inputs and delta hedging.

## Measuring it yourself

A simple way to see the premium in data: for each day, record the 30-day implied volatility of an index (or of an at-the-money option), then compute the realized volatility over the following 30 days. Plot the difference. You will typically find the difference is positive most of the time, with occasional sharp negative spikes during market stress. The average of that series is the premium; the spikes are the risk.

Two cautions when you do this. First, compare like with like: implied volatility is quoted on an annualized basis, so annualize realized volatility the same way. Second, remember that you are comparing a forward-looking price with what happened after, so align the windows carefully to avoid look-ahead bias.

## Takeaways

- Implied volatility is the price of an option expressed in volatility units; realized volatility is what the underlying actually does.
- A delta-hedged option buyer profits roughly when realized exceeds implied, and loses when it falls short.
- Implied has historically tended to exceed realized for equity indices: that gap is the variance risk premium.
- The premium exists because investors pay for crash insurance and sellers demand compensation for tail risk.
- Selling volatility earns small steady gains with rare, large, clustered losses; position sizing for the tail matters more than the average return.
