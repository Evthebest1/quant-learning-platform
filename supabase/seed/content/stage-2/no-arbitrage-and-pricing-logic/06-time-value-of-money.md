---
title: "Time Value of Money and Discounting"
order: 6
est_minutes: 25
---

## Theory

You've actually been using this lesson's core idea in every single lesson so far — every time we wrote "$PV(K)$" or "$S_0(1+r)$," we were leaning on time value of money without stopping to build it properly. Let's now build it from the ground up, carefully, since Lessons 7 and 8 (and frankly, most of the rest of this course) depend on it being rock solid.

**Step 1: the core intuition, with no math at all.**

Would you rather have \$100 right now, or 100 one year from now? Almost everyone picks right now — and it's not just impatience. If you have the 100 now, you could put it in a safe interest-bearing account and have *more* than 100 in a year. So "100 now" is actually worth more than "\$100 later," even though the number "100" is the same in both cases. This single observation has a name: the **time value of money** — a dollar today is worth more than a dollar in the future, purely because of what you can do with it in the meantime (namely, earn interest on it risk-free).

**Step 2: making "worth more" precise with a concrete number.**

Suppose a bank offers a risk-free savings rate of 5% per year. If you deposit \$100 today, in one year you'll have $100 + 5\% \times 100 = 100 + 5 = 105$. We call the original 100 the **present value** and the \$105 it grows into the **future value**. The process of going from present value to future value is called **compounding** — growing money forward through time by applying interest.

**Step 3: the formal compounding formula.**

If $r$ is the interest rate for the period (as a decimal — 5% is $r=0.05$), and $PV$ is the amount you invest today, then the future value after one period is:

$$
FV = PV \times (1+r)
$$

Check against Step 2: $FV = 100 \times (1+0.05) = 100 \times 1.05 = 105$. Matches.

**Step 4: discounting is just compounding run in reverse.**

Now flip the question around: if you know you'll receive \$105 in one year, and the risk-free rate is 5\%, what is that 105 worth *today*? We just solve the compounding formula backwards. Since $FV = PV(1+r)$, we get $PV = FV / (1+r)$. Plugging in: $PV = 105/1.05 = 100$. This process — converting a *future* amount into its equivalent *present* value — is called **discounting**, and the rate $r$ used to do it is called the **discount rate**. The reasoning for *why* this is the "right" present value is exactly the replication argument from Lesson 3: a risk-free deposit of 100 today grows into exactly 105 in one year, so by the Law of One Price, a guaranteed 105-in-one-year payment must be worth exactly \$100 today — otherwise you'd have an arbitrage (buy the cheap side, sell/lend the expensive side, exactly as in Lesson 2).

**Step 5: the general one-period formulas.**

$$
FV = PV \times (1+r) \qquad \Longleftrightarrow \qquad PV = \frac{FV}{1+r}
$$

The term $\frac{1}{1+r}$ is sometimes called the **discount factor** — it's the number you multiply a future cash flow by to find its present value. A discount factor is always less than 1 (as long as $r>0$), which is just the mathematical way of encoding "future money is worth less than the same amount today."

**Step 6: extending to multiple periods — why you can't just add up interest.**

Here's a place beginners often go wrong: over two years, does \$100 grow by $5 + 5 = 10$ (simple addition), reaching $110$? No — and understanding *why not* is the key new idea in this step. In year one, $100$ grows to $105$, exactly as before. But in year two, the 5\% interest rate applies to the *whole* 105 you now have — not just the original 100 — because that 105 is genuinely sitting in your account earning interest, all of it. So year two grows $105$ to $105 \times 1.05 = 110.25$, not $110$. That extra $0.25$ is "interest on interest" — this effect is called **compounding**, and it's the reason the two-year formula is $FV = PV(1+r)^2$, not $PV(1+r) \times 2$ or $PV + 2 \times (PV \times r)$.

**Step 7: the general multi-period formula.**

For $n$ periods, each growing at rate $r$:

$$
FV = PV \times (1+r)^n \qquad \Longleftrightarrow \qquad PV = \frac{FV}{(1+r)^n}
$$

This exponent — $n$, not a multiplication by $n$ — is the single most important detail to get right in this entire lesson. A common, costly beginner mistake is discounting a cash flow 3 years away by dividing by $(1+3r)$ instead of $(1+r)^3$; these give meaningfully different answers, and only the exponent version is consistent with the no-arbitrage replication logic from Step 4, repeated year after year.

**Step 8: why this matters — what would go wrong if you got it backwards.**

If you discounted with simple (additive) interest instead of compound (exponential) interest, your present values would be systematically wrong for anything beyond one period — and worse, they'd create real arbitrage opportunities. A trader using the wrong formula would misprice a multi-year bond or cash flow, and other market participants using the correct compounding formula could trade against that misplaced price for free money, exactly following the arbitrage mechanics from Lesson 2. This is not a pedantic detail — it's the difference between a formula that survives contact with a competitive market and one that doesn't.

**Step 9: compounding frequency — a brief but important wrinkle.**

So far we've assumed interest compounds once per period (e.g., once per year for an annual rate). In practice, rates are often compounded more frequently — semi-annually, quarterly, monthly, or even continuously. If an annual rate $r$ compounds $m$ times per year, the future value after $n$ years is $FV = PV\left(1+\frac{r}{m}\right)^{mn}$. The intuition is exactly the same as Step 6 (interest earns interest), just applied more often, in smaller increments. In this course we'll mostly work with the simplest case (annual compounding, or a stated "per-period" rate matching the timing of the cash flow) to keep the mechanics from Step 7 front and center — but be aware that real-world quoted rates always specify (or assume by convention) a compounding frequency, and mismatching that convention is a real, common source of pricing errors on a desk.

**Step 10: on a real trading desk.**

Discounting isn't an abstract textbook exercise — it's the literal mechanism by which every bond, every loan, and every stream of future cash flows gets a price today. A fixed-income trader pricing a bond takes every promised future payment, discounts each one back to today using the appropriate rate, and sums them up (this is exactly what Lesson 7 builds out in full). An M&A analyst valuing a company forecasts its future cash flows and discounts them back to today to get a present value for the business. Even the $PV(K)$ term you saw in put-call parity (Lesson 4) and the $(1+r)$ growth factor in cost-of-carry forward pricing (Lesson 5) are nothing more than this lesson's formulas, doing quiet work inside bigger pricing relationships. Time value of money is the plumbing that runs underneath essentially all of quantitative finance — which is exactly why it earns its own dedicated lesson here, even though you'd already been using pieces of it since Lesson 1.

## Examples

**Example 1: simple one-year compounding and discounting.**

You deposit \$200 today at a 6\% annual risk-free rate. Future value in one year: $FV = 200 \times 1.06 = 212$. Now flip it: if you're promised 212 in exactly one year at the same 6\% rate, its present value is $PV = 212/1.06 = 200$ — consistent, as it should be, since these are just the same relationship read in opposite directions.

*Why this matters on a desk:* this is the simplest possible sanity check for any discounting calculation — compounding forward and then discounting back should always return you to your starting number. If it doesn't, you've made an arithmetic or formula error.

**Example 2: multi-period compounding, showing why the exponent matters.**

You invest $1,000$ today at an 8% annual rate for 3 years. Correct (compound) future value: $FV = 1000 \times (1.08)^3 = 1000 \times 1.259712 \approx 1,259.71$. Incorrect (simple-interest) calculation some beginners mistakenly use: $FV = 1000 \times (1 + 3\times0.08) = 1000\times1.24 = 1,240$.

![Compound growth curve pulling away from the simple-interest line, with the year-3 gap of \$19.71 marked](/diagrams/stage-2/no-arbitrage-and-pricing-logic/08-compound-vs-simple-interest.svg)

*Why this matters on a desk:* the difference — about $19.71$ on a $1,000$ position over just 3 years — grows dramatically larger with bigger principal amounts, higher rates, or longer horizons. A trader or analyst who uses simple interest instead of compounding on a multi-year cash flow will misprice it, and that mispricing is exactly the kind of gap a competitor could trade against.

**Example 3: discounting a cash flow several years out.**

A contract guarantees a payment of $5,000$ in exactly 4 years, and the appropriate annual risk-free discount rate is 4%. Present value: $PV = \dfrac{5000}{(1.04)^4} = \dfrac{5000}{1.16985856} \approx 4,274.02$.

*Why this matters on a desk:* this is precisely the calculation used to price a single future cash flow — such as one payment from a bond, or a single milestone payment in an M&A earnout — and it's the direct building block for Lesson 7, where we'll price a whole *stream* of such cash flows by discounting and summing each one.

## Problems

**Problem 1.** You deposit $500$ today at a 4% annual risk-free rate, compounded annually. What is the future value in one year? In two years (using compounding correctly)?

**Problem 2.** A contract promises to pay $1,200$ in exactly 2 years. The annual risk-free discount rate is 5%. What is the present value of this payment today?

**Problem 3.** Explain, in your own words, why $FV = PV \times (1+r)^2$ is correct for two years of compounding, but $FV = PV \times (1+2r)$ is not — reference the "interest on interest" idea from Step 6.

**Problem 4.** A contract promises to pay $10,000$ in exactly 5 years. The annual risk-free discount rate is 6%. Find the present value. Then verify your answer by compounding it back forward 5 years at the same rate and confirming you recover $10,000$ (allow for small rounding).

**Problem 5.** Two contracts are being compared: Contract A pays $2,000$ in 3 years; Contract B pays $2,200$ in 4 years. Using an annual discount rate of 5% for both, which contract has the higher present value today? Show your work.

**Problem 6 (harder).** A trader mistakenly discounts a cash flow of $8,000$ due in 6 years using simple interest, $PV = \dfrac{8000}{1+6r}$, with $r=0.07$, instead of the correct compound formula $PV = \dfrac{8000}{(1+r)^6}$. Compute both present values, find the dollar difference, and explain (referencing Step 8) what would happen if a competing trader knew the correct formula and traded against the mistaken one — describe the direction of the trade (who buys, who sells) they would use to profit.

## Solutions

**Solution 1.** Future value in one year: $FV_1 = 500 \times 1.04 = 520$. Future value in two years (compounding the year-one result forward again, per Step 6): $FV_2 = 520 \times 1.04 = 540.80$, which matches the general formula $FV_2 = 500\times(1.04)^2 = 500\times1.0816=540.80$.

**Solution 2.** $PV = \dfrac{1200}{(1.05)^2} = \dfrac{1200}{1.1025} \approx 1,088.44$.

**Solution 3.** $(1+r)^2$ correctly captures that during year two, interest is earned not only on the original principal but also on the interest already credited during year one — that combined amount sits in the account for all of year two and earns the full rate $r$ on itself, which is the "interest on interest" effect. $(1+2r)$, by contrast, only ever applies the rate $r$ to the *original* principal, twice, and never lets the year-one interest itself earn any further interest — understating the true future value (and correspondingly overstating the present value of a future cash flow, if used for discounting) for any horizon beyond one period.

**Solution 4.** $PV = \dfrac{10000}{(1.06)^5} = \dfrac{10000}{1.33822558} \approx 7,472.58$. Verification: compounding forward, $7,472.58 \times (1.06)^5 = 7,472.58 \times 1.33822558 \approx 10,000.00$ (matching up to rounding), confirming the present value is correct.

**Solution 5.** Contract A: $PV_A = \dfrac{2000}{(1.05)^3} = \dfrac{2000}{1.157625} \approx 1,727.68$. Contract B: $PV_B = \dfrac{2200}{(1.05)^4} = \dfrac{2200}{1.21550625} \approx 1,809.95$. Contract B has the higher present value today ($1,809.95$ versus $1,727.68$), even though its payment arrives later, because its larger face amount ($2,200$ vs. $2,000$) more than compensates for the extra year of discounting at this rate.

**Solution 6.** Correct (compound) present value: $PV_{\text{correct}} = \dfrac{8000}{(1.07)^6} = \dfrac{8000}{1.50073035} \approx 5,330.74$. Mistaken (simple-interest) present value: $PV_{\text{mistake}} = \dfrac{8000}{1+6(0.07)} = \dfrac{8000}{1.42} \approx 5,633.80$. The mistaken trader's present value is too high by about $5,633.80 - 5,330.74 = 303.06$ — meaning the mistaken trader thinks this future cash flow (or a contract promising it) is worth more today than it truly is under correct discounting. A competing trader who knows the correct formula would recognize the contract as overvalued at the mistaken trader's price: they would sell the contract (or a claim on that future $8,000$) to the mistaken trader at the inflated price implied by $5,633.80$, while their own fair valuation (using the correct compound formula) says it's only worth $5,330.74$ — locking in the roughly $303.06$ difference as profit, since they're receiving more for the contract than they believe it will cost them to eventually deliver on it (or, equivalently, buying the equivalent replicating risk-free deposit for less than what they're being paid for the contract).
