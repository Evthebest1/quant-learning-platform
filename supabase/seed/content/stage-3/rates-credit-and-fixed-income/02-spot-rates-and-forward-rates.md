---
title: "Spot Rates, Forward Rates and the Yield Curve"
order: 2
est_minutes: 30
---

## Theory

Lesson 1 discounted every cash flow of a bond at one rate, the YTM. That's a useful summary, but it hides something. Money due in 1 year and money due in 10 years don't really command the same interest rate, so why discount them at the same one? This lesson replaces the single yield with a separate rate for every maturity (the **spot curve**) and shows that it quietly contains the market's pricing of *future* borrowing rates (**forward rates**).

### Step 1: A spot rate is the yield on a zero-coupon bond

A **zero-coupon bond** (or "zero") pays a single amount at maturity and nothing before. Its yield is unambiguous: there are no coupons to reinvest, so the only question is how fast 100 grows. The yield on a zero maturing at time $t$ is called the **spot rate** or **zero rate** for maturity $t$, written $z_t$.

With annual compounding, a zero maturing at $t$ with face 100 has price:

$$
P_t = \frac{100}{(1+z_t)^t}
$$

Concrete numbers used throughout this lesson (annual compounding): $z_1 = 3\%$, $z_2 = 3.5\%$, $z_3 = 4\%$.

### Step 2: Discount factors

Divide a zero's price by its face value and you get the **discount factor** $DF_t$: the value today of 1 unit paid at time $t$.

$$
DF_t = \frac{1}{(1+z_t)^t}
$$

For our curve: $DF_1 = 1/1.03 = 0.970874$, $DF_2 = 1/1.035^2 = 0.933511$, $DF_3 = 1/1.04^3 = 0.888996$.

Discount factors are the form that pricing systems actually store. They don't depend on a compounding convention (a 0.933511 is a 0.933511 whether you quote the rate annually or continuously), and pricing becomes plain multiplication.

### Step 3: Pricing a coupon bond off the curve

A coupon bond is just a bundle of zeros: one for each coupon, plus one for the final coupon and face value. By the Law of One Price from Stage 2, the bond must cost the sum of those zeros. So each cash flow gets *its own* discount factor:

$$
P = \sum_{t=1}^{n} CF_t \cdot DF_t
$$

A 3-year, 5% annual bond on our curve:

$$
P = 5(0.970874) + 5(0.933511) + 105(0.888996) = 4.8544 + 4.6676 + 93.3446 = 102.8665
$$

If you now solve for this bond's YTM (Lesson 1), you get 3.9677%. That's close to the 3-year spot rate of 4% but not equal. The YTM is a kind of weighted average of the spot rates, weighted toward the maturity where the biggest cash flow sits. **This is why desks build a spot curve**: two bonds with the same maturity but different coupons have different YTMs even when they're priced off the exact same curve. So YTM alone can make fairly priced bonds look cheap or rich.

### Step 4: What is a forward rate? Start with a choice

Say you have 1,000,000 to invest for 2 years. Two ways to do it:

- **Route A:** buy a 2-year zero. You end with $1{,}000{,}000 \times 1.035^2 = 1{,}071{,}225$.
- **Route B:** buy a 1-year zero at 3%, then reinvest for a second year at a rate $f$ that you agree *today*.

If $f$ were too high, everyone would take Route B, and too low, everyone would take Route A. The only $f$ with no arbitrage makes the two routes end at exactly the same amount:

$$
(1+z_1)(1+f_{1,2}) = (1+z_2)^2
$$

This $f_{1,2}$ is the **forward rate** from year 1 to year 2: the rate the market lets you lock in today for borrowing or lending over a future period. Solving:

$$
f_{1,2} = \frac{1.035^2}{1.03} - 1 = 0.040024 \approx 4.0024\%
$$

Check: $1{,}000{,}000 \times 1.03 \times 1.040024 = 1{,}071{,}225$, the same as Route A.

### Step 5: The general forward formula

The same argument works between any two dates $t_1 < t_2$. Growing at the spot rate to $t_2$ must match growing to $t_1$ and then at the forward rate for the remaining $t_2 - t_1$ years:

$$
(1+f_{t_1,t_2})^{t_2-t_1} = \frac{(1+z_{t_2})^{t_2}}{(1+z_{t_1})^{t_1}} = \frac{DF_{t_1}}{DF_{t_2}}
$$

For our curve, $f_{2,3} = 1.04^3/1.035^2 - 1 = 5.0073\%$.

With **continuous compounding** (spot $r_t$, $DF_t = e^{-r_t t}$), the formula becomes linear, which is why quants like it:

$$
f_{t_1,t_2} = \frac{r_{t_2} t_2 - r_{t_1} t_1}{t_2 - t_1}
$$

With continuous spots of 3%, 3.5% and 4%, the forwards are exactly 4% and 5%.

### Step 6: Why forwards run ahead of spots on an upward curve

Look at the numbers: spots 3%, 3.5%, 4%, and forwards 3% (the first year), 4.0%, 5.0%.

![A line for the spot curve rising from 3% to 4% across three years, with a step-shaped forward-rate curve that starts level with the spot curve, then jumps above it at each successive year](/diagrams/stage-3/rates-credit-and-fixed-income/02-spot-vs-forward-curve.svg)

The 2-year spot is roughly the *average* of the first two one-year rates, and the 3-year spot is roughly the average of all three. If an average is rising, the newest number being added must be above the average — exactly the step pulling away from the line above. So on an upward-sloping spot curve, forwards sit above spots. On a downward-sloping curve they sit below. The spot curve is roughly the running average of the forward curve.

### Step 7: The shape of the yield curve

The **yield curve** is a plot of rates against maturity. There are three shapes to recognise:

- **Upward sloping (normal):** long rates above short rates. Investors usually want extra yield for tying money up longer (a **term premium**), and markets may expect rates to rise.
- **Inverted:** short rates above long rates. The market usually expects the central bank to cut, which often happens ahead of a recession.
- **Flat or humped:** transitions between the two.

A common first theory, the **expectations hypothesis**, says forward rates equal expected future spot rates. It's a useful baseline, but historically forwards have overshot the rates that actually came later, largely because of the term premium. On a desk the safer reading is that forwards are **rates you can lock in today**, not forecasts.

### Step 8: How a desk uses this

Forward rates are directly tradable. A **forward rate agreement (FRA)** fixes the rate on a future loan, and interest rate futures and swaps (Lesson 6) are strips of forwards. When a trader says "the market is pricing three cuts next year," she's reading the forward curve. The practical workflow is: build the spot and discount-factor curve from liquid instruments (Lesson 5), price everything as $\sum CF_t \cdot DF_t$, and read forwards off the same curve.

## Examples

**Example 1: Comparing a bond's YTM with the spot curve.**
With the curve above, the 3-year 5% bond prices at 102.8665 and has YTM 3.9677%. A 3-year *zero* has yield 4% by definition. Both are fairly priced off the same curve, yet their "yields" differ by about 3 bp. The coupon bond receives some of its cash early, at the cheaper 1- and 2-year rates, which pulls its YTM below 4%. *Why this matters on a desk:* a relative-value screen that ranks bonds by YTM alone would flag that 3 bp as an opportunity when it's only a coupon effect. Serious desks rank bonds by their spread to a fitted spot curve.

**Example 2: Reading an inverted curve.**
Suppose the 1-year spot is 5% and the 2-year spot is 4% (annual). Then $f_{1,2} = 1.04^2/1.05 - 1 = 3.0095\%$. The market lets you lock in about 3.01% for year two, far below today's 5%. *Why this matters on a desk:* this is what "the market is pricing cuts" means in numbers. A macro trader who thinks the central bank will keep rates high for longer could lock in borrowing now and lend later at the higher realised rate, profiting if she's right.

**Example 3: Continuous forwards.**
With continuous compounding, $r_1 = 3\%$ and $r_3 = 3.6\%$. The 2-year forward rate starting in one year is $f_{1,3} = (0.036 \times 3 - 0.03 \times 1)/2 = 0.039$, or 3.9%. *Why this matters on a desk:* in quant libraries almost everything is stored as continuous rates or discount factors, because forward rates then come from simple subtraction.

## Problems

**Problem 1.** Annual-compounding spot rates are $z_1 = 2\%$, $z_2 = 2.5\%$, $z_3 = 3.2\%$ and $z_4 = 3.5\%$. Compute the four discount factors to 6 decimal places.

**Problem 2.** Using the curve from Problem 1, compute the one-year forward rates $f_{1,2}$, $f_{2,3}$ and $f_{3,4}$.

**Problem 3.** Price a 4-year, 4% annual-coupon bond off the curve in Problem 1. Then state whether its YTM should be above or below 3.5%, and why.

**Problem 4.** Using the curve from Problem 1, find the 2-year forward rate starting in 2 years, $f_{2,4}$ (annual compounding, expressed per year).

**Problem 5.** A colleague says: "The 1-year rate is 3% and the 1-year rate one year forward is 4%, so the market is certain rates will rise." Explain what's wrong with this statement.

## Solutions

**Solution 1.** $DF_1 = 1/1.02 = 0.980392$. $DF_2 = 1/1.025^2 = 0.951814$. $DF_3 = 1/1.032^3 = 0.909831$. $DF_4 = 1/1.035^4 = 0.871442$.

**Solution 2.** $f_{1,2} = 1.025^2/1.02 - 1 = 0.030025$, or 3.0025%. $f_{2,3} = 1.032^3/1.025^2 - 1 = 0.046144$, or 4.6144%. $f_{3,4} = 1.035^4/1.032^3 - 1 = 0.044052$, or 4.4052%. The forwards jump in year 3 (where the spot curve steepens sharply) and ease back in year 4. The forward curve reveals features that the smoother-looking spot curve hides.

**Solution 3.** $P = 4(0.980392) + 4(0.951814) + 4(0.909831) + 104(0.871442) = 3.9216 + 3.8073 + 3.6393 + 90.6300 = 101.9981$. The YTM must be *below* 3.5%. Most cash flows are discounted at 3.5%, but the early coupons are discounted at lower spot rates (2%, 2.5%, 3.2%). A single rate that reproduces the price therefore lands a little below 3.5%. (Solving numerically gives 3.4566%.)

**Solution 4.** $(1+f_{2,4})^2 = (1+z_4)^4/(1+z_2)^2 = 1.035^4/1.025^2$, so $f_{2,4} = \sqrt{1.035^4/1.025^2} - 1 = 0.045098$, or about 4.5098% per year. As a check, it sits between $f_{2,3}$ and $f_{3,4}$, as a two-year average of them should.

**Solution 5.** The 4% forward is the rate you can *lock in today* for year two. It isn't a guarantee, and it isn't even a pure forecast. It's fixed by no-arbitrage from today's spot rates (Step 4). Nobody is certain of anything: the future 1-year rate could come in at 2% or 6%. Forwards also include a term premium, meaning compensation for holding longer-dated bonds, so even the market's *expected* future rate is probably somewhat below 4%. The correct statement is "the market is pricing a forward rate of 4%, consistent with some expected rise plus a term premium."
