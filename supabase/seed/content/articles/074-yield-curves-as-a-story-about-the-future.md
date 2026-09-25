---
title: "Yield Curves as a Story About the Future"
topic_tag: "derivatives"
---

A yield curve looks like a boring chart: interest rates on the vertical axis, maturity on the horizontal axis, a line connecting a handful of points. But every point on that line is a price that thousands of traders agree on, and together those prices encode what the market expects interest rates to do over the coming years, plus how much extra it wants to be paid for waiting. Learning to read the curve as a forecast, and knowing where that reading breaks down, is one of the most useful skills in fixed income and macro trading.

## What the curve is

The yield curve plots the yield on government bonds (usually zero-coupon yields, or "spot rates") against maturity. If the 1-year spot rate is 3%, lending money to the government for one year earns 3% per year. If the 2-year spot rate is 4%, lending for two years earns 4% per year, compounded.

Most of the time the curve slopes upward: longer loans pay more. Sometimes it is flat, and occasionally it inverts, with short rates above long rates. Traders talk about the "slope" (for example, 10-year yield minus 2-year yield) and the "level" (how high rates are overall), and these two numbers already tell a story.

## Step 1: Two ways to invest for two years

Here is the key idea. You have \$100 to invest for two years. You can:

- **Option A:** buy a 2-year bond at 4% per year. After two years you have $100 \times 1.04^2 = 108.16$.
- **Option B:** buy a 1-year bond at 3%, then reinvest for another year at whatever the 1-year rate turns out to be next year.

If both options are available and people are indifferent between them, then the rate you expect to get next year must make Option B end at the same \$108.16. That rate is called the **forward rate**: the rate for a one-year loan starting in one year, implied by today's curve.

## Step 2: Compute the forward rate

Setting the two outcomes equal:

$$
1.03 \times (1 + f_{1,2}) = 1.04^2
$$

$$
f_{1,2} = \frac{1.04^2}{1.03} - 1 = \frac{1.0816}{1.03} - 1 \approx 5.01\%
$$

So a curve with 3% at one year and 4% at two years is "saying" that one-year rates will be about 5% a year from now. The 2-year yield of 4% is roughly the average of this year's 3% and next year's 5%.

Add a 3-year spot rate of 4.5% and you can extract the next forward:

$$
f_{2,3} = \frac{1.045^3}{1.04^2} - 1 \approx 5.51\%
$$

The curve now reads as a path: 3% this year, about 5% next year, about 5.5% the year after. An upward-sloping curve is a story about rising rates.

## Step 3: The inverted curve

Flip it. Suppose the 1-year rate is 5% and the 2-year rate is 4%. The forward is

$$
f_{1,2} = \frac{1.04^2}{1.05} - 1 \approx 3.01\%
$$

The market is pricing a drop of about two percentage points in short rates over the next year. Why would short rates fall that much? Usually because traders expect the central bank to cut rates, and central banks usually cut when growth is weakening. This is why an inverted curve gets so much attention: it is the market collectively forecasting rate cuts, which is often a forecast of a slowdown.

## Where the story is incomplete: the term premium

The forward rate is not a pure forecast. If you lock your money up for ten years, you bear the risk that rates rise and your bond's price falls, and the risk that inflation erodes your returns. Investors typically demand extra yield for that risk. This extra yield is the **term premium**.

So a more honest decomposition is:

$$
\text{long yield} \approx \text{average expected short rate} + \text{term premium}
$$

In our first example, part of the 5.01% forward might be the market's genuine expectation for next year's rate (say 4.6%), and part might be compensation for risk (0.4%). You cannot see the split directly. Economists estimate it with models, and the estimates disagree. The practical lesson: an upward-sloping curve does not *guarantee* the market expects rates to rise. It might just be the term premium.

This matters for trading. If forwards systematically sit above the rates that actually materialize, then someone who lends at the forward rate (for example, by receiving fixed in a forward-starting swap) earns that premium on average. That is a well-documented, if noisy, source of return in rates markets, and like every risk premium, it can lose badly when rates rise faster than priced.

## How different desks read the same curve

- **The macro trader** reads the front end of the curve (the first two years) as the market's forecast of central bank decisions. If the forwards price three rate cuts and the trader thinks the central bank will deliver only one, the trade is to bet on short rates staying higher than priced. The edge comes entirely from disagreeing with the path embedded in the curve.
- **The rates relative-value trader** looks for kinks: a 7-year yield that sits oddly high compared with the 5-year and 10-year neighbors. They might buy the 7-year and sell a mix of the 5-year and 10-year (a "butterfly"), betting the kink smooths out, while staying neutral to the overall level and slope.
- **The derivatives desk** needs the curve to price everything. Swaps, futures on rates, caps and floors are all priced by discounting cash flows along the curve and projecting future floating payments at the forward rates. A small mistake in building the curve shows up as mispriced trades across the entire book.
- **The equity investor** watches the curve as a macro signal. Long-dated rates are the discount rate for company cash flows far in the future, so a rise in long yields hits growth stocks, whose value lies mostly in distant earnings, harder than value stocks.

## Level, slope and curvature

Traders compress the entire curve into three numbers, because in practice most curve moves can be described by them:

1. **Level**: all rates move up or down together. This is by far the largest source of variation.
2. **Slope**: short and long rates move in opposite directions (steepening or flattening).
3. **Curvature**: the middle of the curve moves relative to both ends.

This is not arbitrary: a principal component analysis of historical daily yield changes typically finds these three components explaining the large majority of variation, with level alone explaining most of it. You will meet that decomposition in the rates and fixed income material, and it is a clean example of dimensionality reduction on real financial data.

## A worked "what if"

Suppose the curve today is 3% at one year and 4% at two years, so the forward is about 5.01%. A year passes and the 1-year rate turns out to be 4%, not 5%. Who won?

- The investor who chose Option A (2-year bond) locked in \$108.16.
- The investor who chose Option B got $100 \times 1.03 \times 1.04 = 107.12$.

Option A won by about \$1.04 per \$100, because realized rates came in below the forward. Every bet on the yield curve, however complicated it looks, reduces to this: will rates end up above or below what the forwards priced?

## Takeaways

- The yield curve contains forward rates: the rates for future periods that make different investment horizons equivalent today.
- The forward from year 1 to year 2 is $(1+s_2)^2/(1+s_1) - 1$. With 3% and 4% spot rates, it is about 5.01%.
- An upward slope implies rising expected rates; an inversion implies expected cuts, often a signal of an expected slowdown.
- Forwards include a term premium, so they are biased forecasts. Earning that premium is a strategy with real risk.
- Most curve moves decompose into level, slope and curvature, and every curve trade is ultimately a bet on realized rates versus the forwards.
