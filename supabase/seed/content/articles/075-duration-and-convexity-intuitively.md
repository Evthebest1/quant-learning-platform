---
title: "Duration and Convexity, Intuitively"
topic_tag: "derivatives"
---

When interest rates rise, bond prices fall. Everyone learns that sentence early. The useful question is *how much*. A bond trader who cannot answer "what happens to my book if rates go up by a tenth of a percent?" in a few seconds is not really managing risk. Two numbers answer it: duration, which is the first-order sensitivity, and convexity, which is the correction for the fact that the relationship is curved. They play the same role for bonds that delta and gamma play for options, and once you see that parallel, both become easy.

## Why price and yield move in opposite directions

A bond is a promise of fixed future cash flows. Its price is the present value of those cash flows, discounted at the bond's yield. If the yield rises, each future payment is discounted more heavily, so the price falls. Nothing about the cash flows changed; only the rate used to value them did.

Take a 10-year bond paying a 5% annual coupon on \$100 of face value, with the market yield at 5\%. It pays \$5 a year for ten years plus \$100 at the end. Because the coupon equals the yield, it prices at exactly \$100.

## Step 1: Duration as a time

The first way to think about duration is as an average time. Each cash flow arrives at a different date. Weight each date by the share of the bond's value that arrives then, and average. That weighted average is the **Macaulay duration**.

For our bond, most of the value comes from the final \$105 payment in year 10, but the coupons pull the average earlier. The result is about **8.11 years**. A zero-coupon bond, which pays everything at maturity, has a Macaulay duration exactly equal to its maturity.

Why should an average time measure rate sensitivity? Because money that arrives far in the future is discounted over many years, so a change in the rate compounds over all those years. The later the cash, the more a rate change hurts it.

## Step 2: Duration as a sensitivity

The second, more practical, view: **modified duration** is the percentage change in price for a one-unit change in yield. With annual compounding, it equals Macaulay duration divided by $(1 + y)$:

$$
D_{\text{mod}} = \frac{8.11}{1.05} \approx 7.72
$$

The first-order rule is then

$$
\frac{\Delta P}{P} \approx -D_{\text{mod}} \times \Delta y
$$

If the yield rises by 1 percentage point ($\Delta y = 0.01$), the price should fall by about $7.72 \times 0.01 = 7.72\%$, to about \$92.28.

Traders usually express this in money per basis point, called **DV01** (dollar value of one basis point, where one basis point is 0.01%). For our bond, DV01 is about \$0.077 per \$100 of face value. On a \$10 million position that is about \$7,700 per basis point. That single number is how a rates desk talks about risk: "we are long \$250k a basis point" is instantly understood.

## Step 3: The curve bends, so duration is not enough

Now compute the actual price at a 6% yield by discounting every cash flow. It is about **\$92.64**, not \$92.28. Duration underestimated the price by 36 cents.

Try a yield fall to 4%. Duration predicts \$107.72. The true price is about **\$108.11**. Again duration is too low.

This pattern is not a coincidence. The price-yield relationship is a convex curve: it bends upward. Duration is the slope of the tangent line at the current yield, and a tangent line to a convex curve always sits *below* the curve. So a straight-line estimate underestimates the price whichever way yields move.

## Step 4: Adding convexity

Convexity is the second derivative of price with respect to yield, divided by price: the curvature. For our bond, convexity is about **75**. The second-order approximation is

$$
\frac{\Delta P}{P} \approx -D_{\text{mod}}\,\Delta y + \tfrac{1}{2}\,C\,(\Delta y)^2
$$

For a 1 point rise: $-7.72 \times 0.01 + \tfrac{1}{2} \times 75 \times 0.0001 = -7.72\% + 0.375\% \approx -7.35\%$, a price of about \$92.65. The true price is \$92.64. Nearly perfect.

Here is how the three estimates compare:

| Yield change | Duration only | Duration + convexity | Actual price |
|---|---|---|---|
| +1 point | \$92.28 | \$92.65 | \$92.64 |
| −1 point | \$107.72 | \$108.10 | \$108.11 |
| +3 points | \$76.83 | \$80.21 | \$79.87 |
| −3 points | \$123.17 | \$126.54 | \$126.95 |

For small moves, duration alone is fine. For big moves, convexity matters a lot: at 3 points the duration-only estimate is off by about \$3 or more. Even the two-term approximation drifts at that size, because higher-order terms start to matter.

## The options parallel

If this feels familiar, it should:

- Duration is like **delta**: the first-order sensitivity to the driving variable.
- Convexity is like **gamma**: how that sensitivity itself changes as the variable moves.
- Positive convexity means you gain more on a favorable move than you lose on an equally sized unfavorable one. For the bond, a 3 point fall gains about \$26.95; a 3 point rise loses only about \$20.13.

And just like gamma, convexity is not free. If two portfolios have the same duration but one has more convexity, the market will usually give it a slightly lower yield. You pay for convexity by giving up carry, exactly as an option buyer pays theta. Whether that is worth it depends on how much rates end up moving: in a volatile market, convexity pays; in a quiet one, the extra yield of the less convex portfolio wins.

## When convexity turns negative

Some instruments have **negative convexity**. The classic example is a mortgage-backed bond. When rates fall, homeowners refinance and repay their loans early, so the bondholder gets their money back just when they would have liked to keep earning the higher coupon. The price rises less than a normal bond's would. When rates rise, prepayments slow and the bond's life extends, so the price falls more. That is the payoff shape of someone who is short an option, and it is exactly how mortgage investors should think about it: they have sold the homeowners a prepayment option.

Desks that hold negatively convex assets must hedge dynamically, selling duration as rates rise and buying it as rates fall. When many large holders do this at once, their hedging can amplify rate moves, the fixed income cousin of the short-gamma dynamics in options markets.

## How desks use these numbers

- **Hedging.** A trader long a 10-year bond with DV01 \$7,700 can hedge with a futures contract or a swap that has the same DV01, leaving the book flat to small parallel moves.
- **Relative value.** Duration-neutral trades (long one bond, short another, sized to equal DV01) isolate a view on the spread between them rather than on the level of rates.
- **Scenario analysis.** For large shocks, desks reprice everything fully rather than trusting the approximation; the 3 point rows in the table show why.
- **Key rate durations.** Real curves do not move in parallel. Desks measure sensitivity to each maturity bucket separately, so they know their exposure to a steepening as well as to a level shift.

## Takeaways

- Duration measures how much a bond's price changes for a small change in yield. Our 10-year 5% bond has a modified duration of about 7.72.
- DV01 turns duration into money per basis point, the everyday unit of rates risk.
- The price-yield curve is convex, so duration alone underestimates the price after any large move. Convexity (about 75 here) corrects most of that.
- Duration and convexity are the bond world's delta and gamma. Positive convexity is valuable and you pay for it through lower yield.
- Callable and mortgage-backed bonds can have negative convexity, which behaves like being short an option.
