---
title: "What the VIX Actually Measures"
topic_tag: "derivatives"
---

The VIX gets called "the fear index," and financial news treats it like a thermometer for market panic. That nickname is catchy but loose. The VIX is something much more specific: a number computed from S&P 500 option prices that represents the market's price for 30 days of variance, expressed in volatility units. Knowing exactly what goes into it tells you what it can and cannot tell you, and why you cannot simply "buy the VIX."

## The short definition

The VIX is the square root of the market-implied expected variance of the S&P 500 over the next 30 calendar days, annualized and multiplied by 100. A VIX of 20 means the options market is pricing annualized volatility of about 20% over the coming month.

Two details in that definition matter:

1. **It is built from many options, not one.** It is not the implied volatility of a single at-the-money option. It uses a whole strip of out-of-the-money puts and calls across strikes.
2. **It measures variance, then takes the square root.** That choice has consequences, explained below.

## How the calculation works, in spirit

The formula looks intimidating, but the idea is clean. There is a result in option theory that says a portfolio of out-of-the-money options, with each strike weighted by $1/K^2$, replicates exposure to variance itself. Its fair value is (approximately) the expected variance. The VIX calculation adds up option prices across strikes like this:

$$\sigma^2 \approx \frac{2}{T} \sum_i \frac{\Delta K_i}{K_i^2}\, e^{rT}\, Q(K_i) \;-\; \frac{1}{T}\left(\frac{F}{K_0} - 1\right)^2$$

where $Q(K_i)$ is the price of the out-of-the-money option at strike $K_i$, $\Delta K_i$ is the spacing between strikes, $F$ is the forward index level, $K_0$ is the strike just below the forward, and the final term is a small correction. This is done for two expiries that bracket 30 days, the results are interpolated to exactly 30 days, and then

$$\text{VIX} = 100 \times \sqrt{\sigma^2_{30\text{-day}}}$$

The $1/K^2$ weighting is the key intuition. Low strikes get large weights. Deep out-of-the-money puts, which are expensive because of the skew, contribute heavily. So the VIX is partly a measure of how expensive crash protection is.

This approach is often called "model-free": it does not assume Black-Scholes or any particular volatility model. It needs only option prices across strikes.

## Converting VIX into moves you can picture

The VIX is annualized. To turn it into an expected move over a shorter period, scale by the square root of time.

- **One month:** $20 / \sqrt{12} \approx 5.8\%$. With a VIX of 20, the market prices a one-standard-deviation move of roughly 5.8% over the next month.
- **One day:** $20 / \sqrt{252} \approx 1.26\%$. A VIX of 20 implies typical daily moves of about 1.26%.

A quick rule: divide the VIX by 16 (since $\sqrt{256} = 16$) to get the approximate implied daily move. VIX 32 means roughly 2% a day; VIX 12 means roughly 0.75%.

These are standard deviations, not limits. Under a normal distribution, about one day in three would exceed one standard deviation. And since real returns have fat tails, bigger moves happen more often than a bell curve suggests.

## Why variance, and why it matters

Variance weights large moves more heavily than volatility does. That makes a variance-based index sensitive to tail risk, which is part of why it is used as a gauge of fear.

A simple example shows the difference. Suppose next month is equally likely to be calm (10% volatility) or stormy (30% volatility).

- Average volatility: $(10 + 30)/2 = 20$.
- Average variance: $(10^2 + 30^2)/2 = 500$, whose square root is about 22.4.

A measure based on expected variance reports 22.4, not 20. The uncertainty about volatility itself pushes the number up. Combined with the skew, this is why the VIX usually sits somewhat above the implied volatility of an at-the-money S&P 500 option with the same expiry.

## What the VIX is not

**It is not a forecast of direction.** A high VIX means the market expects large moves. In practice, high VIX readings usually coincide with falling stocks, because volatility tends to spike on sell-offs, but the index itself is symmetric about direction.

**It is not an unbiased forecast of realized volatility.** Like implied volatility in general, it has historically tended to exceed the volatility that subsequently materialized, because it embeds the variance risk premium. Think of it as a price, including an insurance margin, rather than a pure prediction.

**It is not directly tradable.** You cannot buy the spot VIX, because it is a calculation, not an asset. What trades are VIX futures and options, which reference the VIX at a future date. A VIX future expiring in two months is a bet on what the 30-day implied volatility will be in two months, which can be very different from today's VIX. This gap is why products that hold VIX futures behave nothing like the spot index over time: in calm periods, futures usually trade above spot and drift down toward it as they approach expiry, creating a steady loss for long holders. The term structure article covers this in more depth.

## Reading the level

Some rough, hypothetical ranges to build intuition:

- Low teens: calm markets, cheap protection, typical daily moves under 1%.
- Around 20: a normal, moderately uncertain environment.
- 30 and above: stress, with daily moves of 2% or more priced in.
- Very high readings: acute crisis, when option prices reflect a real fear of discontinuous moves.

The VIX tends to mean-revert: spikes are usually followed by declines, and long calm stretches eventually end. But "tends to" hides a lot of risk. Betting on mean reversion too early during a volatility spike is a classic way to lose money.

## Why a quant should care

Beyond being a headline number, the VIX is a template for how to extract information from option prices without a model. The same replication idea powers variance swaps, which let traders bet directly on realized variance, and it appears in research on risk premia and volatility forecasting. See the "Options, Greeks & Volatility" module for the underlying mechanics of implied volatility and hedging.

## Takeaways

- The VIX is the square root of 30-day expected variance of the S&P 500, implied by a strip of out-of-the-money options, times 100.
- Divide it by about 16 to get the implied daily move, or by about 3.5 to get the implied monthly move.
- Because it is variance-based and weights low strikes heavily, it is sensitive to crash fears and usually sits above at-the-money implied volatility.
- It is a price that includes a risk premium, not a clean forecast, and it says nothing about direction.
- The spot VIX cannot be bought; VIX futures are bets on future implied volatility and behave differently.
