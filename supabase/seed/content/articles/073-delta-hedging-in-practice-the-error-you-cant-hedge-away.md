---
title: "Delta Hedging in Practice: The Error You Can't Hedge Away"
topic_tag: "derivatives"
---

Textbooks say that if you sell an option and delta-hedge it continuously, you lock in a riskless profit or loss determined only by the difference between the volatility you sold and the volatility the stock actually delivers. That is a beautiful result, and nobody trades that way. Real desks hedge a few times a day at most, sometimes once at the close. Between hedges, the position carries risk. This article puts a number on that risk, shows where it comes from, and explains the trade-off every options desk faces when deciding how often to rehedge.

## The setup

You are an options market maker. A customer buys 1,000 at-the-money calls (one share per option, to keep the arithmetic clean) on a stock trading at \$100, with three months to expiry. You sell them at 20% implied volatility, interest rates are zero. Black-Scholes gives:

- Call price: about \$3.99, so you collect \$3,988.
- Delta: about 0.52. You buy 520 shares to hedge.
- Gamma: about 0.040 per share, so a \$1 move changes the position's delta by about 40 shares.
- Vega: about \$19.9 per share per one unit of volatility (so about \$0.20 per share per volatility point).

After buying the 520 shares, your position is delta-neutral: a tiny move leaves your value unchanged. The key word is *tiny*.

## One day, one move

Suppose you hedge once a day at the close. Overnight and during the next session, the stock rallies to \$103. You do not touch the hedge until the close.

Because you are short the call, you are short gamma. As the stock rose, the call's delta increased, so you became effectively short more stock than your 520-share hedge covers. Your hedge was always behind the move. The loss from that lag is approximately

$$
\text{loss} \approx \tfrac{1}{2}\,\Gamma\,(\Delta S)^2 = \tfrac{1}{2} \times 0.040 \times 3^2 \approx 0.18
$$

per share, partly offset by one day of time decay you earn as the option seller, about 0.03 per share. Net, you lose roughly \$0.145 per share, or about \$145 on the position. Repricing the call exactly with Black-Scholes gives the same answer to within a cent.

Now look at what happens on a quiet day where the stock moves only \$0.50. The gamma loss is $\tfrac{1}{2} \times 0.040 \times 0.25 = 0.005$, much smaller than the theta you collect. You win.

This is the heartbeat of a short-option book: small daily gains from theta, occasional larger losses from big moves. On average, if the stock realizes exactly the volatility you sold, these cancel. But "on average" hides a spread of outcomes, and that spread is the hedging error.

## Why discrete hedging leaves noise

With continuous hedging, the gamma losses and theta gains cancel instant by instant, because the tiny moves are perfectly predictable in aggregate. With discrete hedging, each interval produces a squared move $(\Delta S)^2$ that is random. Some days it is well above its expected value, some days well below. Theta pays you the *expected* value; gamma charges you the *realized* value. The difference on each day is noise.

Over the life of the option, the noise partially averages out, because you are summing many independent daily errors. The more often you hedge, the more pieces you add up and the smaller each one is. A well-known approximation (due to Derman and Kamal) gives the standard deviation of the final P&L:

$$
\sigma_{\text{P\&L}} \approx \sqrt{\frac{\pi}{4}}\;\times\;\frac{\text{vega} \times \sigma}{\sqrt{N}}
$$

where $N$ is the number of rehedges over the option's life and $\sigma$ is the volatility. The intuition: the error scales like vega (how exposed you are to volatility), and it shrinks with the square root of the number of hedges, exactly like averaging independent samples.

## Putting in the numbers

For our position, vega is 19.9 per share and $\sigma = 0.20$:

| Hedging frequency | Rehedges $N$ | Std. dev. of P&L per share | On 1,000 options |
|---|---|---|---|
| Weekly | 13 | 0.98 | \$980 |
| Daily | 63 | 0.44 | \$445 |
| Four times a day | 252 | 0.22 | \$222 |

A quick Monte Carlo simulation (thousands of random stock paths at 20% volatility, rehedged on each schedule) gives 0.94, 0.43 and 0.22, very close to the formula. The average P&L in every case is essentially zero, as theory promises when implied equals realized.

Look at the daily row. You sold the option for \$3,988 and the "fair" expected P&L is zero, yet the standard deviation of your outcome is \$445, about 11% of the premium. Hedge weekly and the noise is a quarter of the premium. That is not an edge or a loss; it is pure randomness created by the hedging schedule.

## The trade-off: noise versus cost

The obvious fix is to hedge more often. Going from daily to four times a day halves the noise. Going to every minute would shrink it further. But every rehedge costs money: you cross a bid-ask spread and pay fees.

The two effects scale differently. Noise falls like $1/\sqrt{N}$. Total transaction costs grow roughly like $\sqrt{N}$, because each hedge trades a smaller amount (the delta change over a short interval is small, about proportional to $\sqrt{\Delta t}$), but you do $N$ of them. So there is an optimum, and it depends on:

- **How liquid the underlying is.** A stock with a one-cent spread can be hedged often; an illiquid small cap cannot.
- **How big the book's gamma is.** A book with huge gamma near expiry generates big hedging errors and deserves more frequent hedging.
- **How much the desk cares about variance.** A desk with plenty of capital and thousands of offsetting positions can tolerate noise that would sink a single trader.

In practice, desks rarely hedge on a fixed clock. They use **bands**: rehedge whenever the net delta drifts beyond a threshold, say 50 shares per 1,000 options, or whenever the stock moves a set amount. Bands concentrate trading on the moments when it matters and skip it when nothing is happening.

## Realized volatility is the bigger risk

Hedging error from discreteness is noise around zero. The systematic risk is that the stock realizes a different volatility than you sold. Run the same simulation with the stock actually moving at 25% volatility while you still hedge using 20% deltas, daily. The average P&L is now about **−\$0.99 per share**, almost exactly the difference between the Black-Scholes price at 25\% and at 20\%. The standard deviation around that is about \$0.69.

So there are two separate things in your P&L:

1. **The volatility bet**: implied minus realized, times roughly vega. This is the trade you meant to put on.
2. **The hedging noise**: random, mean zero, shrinking with more frequent hedging. This is the cost of living in a discrete world.

Good traders track both. If the book lost money, was it because realized volatility beat implied (a view that was wrong) or because a few large moves landed between hedges (bad luck in the noise)? The answer changes what you do next.

## Other practical wrinkles

- **Gaps.** Overnight jumps and news events cannot be hedged at all, whatever your frequency. A short-gamma book loses the full $\tfrac{1}{2}\Gamma(\Delta S)^2$ on a gap.
- **Gamma concentrates near expiry.** An at-the-money option with a day left has enormous gamma, so hedging noise explodes. Desks often cut positions near the strike before expiry for exactly this reason.
- **Model delta is not the only choice.** Some desks hedge with a delta adjusted for the volatility smile, since when the stock falls, implied volatility tends to rise. The choice of delta itself changes the hedging P&L.

## Takeaways

- Delta hedging is only riskless if it is continuous. Real hedging is discrete and leaves a random P&L.
- Each interval's error is roughly one half of gamma times the squared move, minus the theta earned.
- The standard deviation of total hedging error is about $\sqrt{\pi/4}$ times vega times volatility divided by $\sqrt{N}$: more hedges, less noise.
- More frequent hedging costs more in spreads and fees, so desks balance noise against cost, often using delta bands.
- Separate the volatility bet (implied vs realized) from the hedging noise when you explain a P&L.
