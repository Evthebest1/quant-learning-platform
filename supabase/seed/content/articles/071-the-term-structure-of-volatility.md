---
title: "The Term Structure of Volatility"
topic_tag: "derivatives"
---

The volatility smile describes how implied volatility changes across strikes. The term structure describes how it changes across time: a one-week option, a one-month option and a one-year option on the same stock usually carry different implied volatilities. The shape of that curve is one of the most informative things in the options market. It tells you whether traders think the current environment is calm or stressed, whether they expect that to last, and when they expect specific events to hit.

## Two normal shapes

Plot at-the-money implied volatility against time to expiry and you usually see one of two shapes.

**Upward sloping (contango).** Short-dated options have lower implied volatility than long-dated ones. For example: 1 month at 16%, 3 months at 18%, 1 year at 21%. This is the typical state in calm markets. Recent moves have been small, so near-term volatility is priced low, but further out the market prices in the chance that calm will not last, plus a larger risk premium for longer exposure.

**Downward sloping (backwardation, or inverted).** Short-dated options have higher implied volatility: 1 month at 40%, 3 months at 30%, 1 year at 25%. This happens in stress. The market is panicking now but expects things to settle down. Near-term protection is expensive because the next few weeks look dangerous.

The flip from upward to downward sloping is one of the clearest market signals of acute stress, and the flip back usually marks the stress easing.

## Why the curve bends: mean reversion

Volatility mean-reverts. Periods of very high volatility tend to calm down; periods of very low volatility tend to end. Long-dated implied volatility reflects an average over many months, so it stays close to a long-run level. Short-dated implied volatility reflects current conditions and can swing wildly.

The result is that the front of the curve moves a lot and the back moves a little. When a shock hits, one-month implied volatility might jump from 15% to 40% while one-year volatility only rises from 20% to 26%. Traders say the curve "pivots": it swings around the long end.

## Forward volatility: reading the curve between the points

Variance, not volatility, is what adds up over time. This lets you extract the market's implied volatility for a future window, called forward volatility.

If $\sigma_1$ is implied volatility to time $T_1$ and $\sigma_2$ to a later time $T_2$, then total implied variance to $T_2$ is the variance to $T_1$ plus the forward variance between them:

$$\sigma_2^2 T_2 = \sigma_1^2 T_1 + \sigma_{\text{fwd}}^2 (T_2 - T_1)$$

so

$$\sigma_{\text{fwd}} = \sqrt{\frac{\sigma_2^2 T_2 - \sigma_1^2 T_1}{T_2 - T_1}}$$

**Example 1 (calm, upward sloping).** One-month implied volatility is 18%, three-month is 20%. Measuring time in months (the units cancel):

$$\sigma_{\text{fwd}} = \sqrt{\frac{0.20^2 \times 3 - 0.18^2 \times 1}{2}} \approx 20.9\%$$

The market prices about 20.9% volatility for months two and three, higher than both quoted numbers. An upward-sloping curve implies forward volatility above the longer quote.

**Example 2 (stressed, inverted).** One-month implied volatility is 40%, three-month is 30%:

$$\sigma_{\text{fwd}} = \sqrt{\frac{0.30^2 \times 3 - 0.40^2 \times 1}{2}} \approx 23.5\%$$

The market prices extreme volatility for the next month but only about 23.5% for the two months after. That is the mean reversion story written in numbers.

One sanity check: if the formula ever produces a negative number under the square root, the quotes imply negative forward variance, which is impossible. That would be an arbitrage (or a data error), and in liquid markets it essentially never survives.

## Events create kinks

Scheduled events, such as earnings announcements, central bank decisions or product launches, add a bump of variance on one specific day. Options expiring after the event include it; options expiring before do not. This creates kinks in the term structure.

You can back out how big a move the market expects on the event day. Suppose a stock normally trades at about 20% implied volatility, but the one-month option (21 trading days) that spans an earnings report is priced at 30%. Working in variance and trading days:

- Total one-month variance: $0.30^2 \times 21/252 = 0.0075$.
- Normal variance for the other 20 days: $0.20^2 \times 20/252 \approx 0.0032$.
- Left over for earnings day: $0.0075 - 0.0032 \approx 0.0043$.

The implied earnings-day move is $\sqrt{0.0043} \approx 6.6\%$, one standard deviation. Traders compare this with the stock's historical earnings moves to decide whether the event is over- or under-priced.

After the announcement, the event variance disappears from every option, and implied volatility typically drops sharply, a move known as a "volatility crush."

## Trading the term structure

Because the front and back of the curve behave differently, traders take positions on the shape itself rather than the level.

- **Calendar spreads.** Sell a short-dated option and buy a longer-dated one at the same strike. You collect the faster decay of the front month and hold the vega of the back month. The trade profits if the front stays quiet and the curve steepens, and suffers if near-term volatility spikes and the curve inverts.
- **Event trades.** Buy or sell the option spanning an event based on whether the implied event move looks too high or too low compared with history.
- **Volatility futures roll.** When volatility futures are in contango, a long position tends to lose value as each future drifts down toward the lower spot level. Short positions collect that roll but face huge losses if the curve inverts suddenly. This roll is the main reason long-volatility products tend to decay over time.

Each of these is a bet on a specific piece of the curve, and each carries a specific risk: calendar spreads lose on front-end spikes, short roll positions lose on inversions, event trades lose when the surprise is bigger than priced.

## Putting it together with the smile

Combine strike and time and you get the full volatility surface: implied volatility as a function of both. The smile is one slice; the term structure is another. Short-dated smiles tend to be steeper than long-dated ones, because jumps matter more over short horizons. Models used for exotic pricing must fit the whole surface, not just one slice. The "Options, Greeks & Volatility" and "Exotic & Structured Products" modules develop both dimensions.

## Takeaways

- The term structure is implied volatility plotted against time to expiry.
- Calm markets usually show an upward-sloping curve; stressed markets show an inverted curve.
- Volatility mean-reverts, so the front of the curve moves far more than the back.
- Forward volatility follows from additive variance: $\sigma_{\text{fwd}}^2 = (\sigma_2^2 T_2 - \sigma_1^2 T_1)/(T_2 - T_1)$.
- Events create kinks from which you can extract the implied event-day move.
