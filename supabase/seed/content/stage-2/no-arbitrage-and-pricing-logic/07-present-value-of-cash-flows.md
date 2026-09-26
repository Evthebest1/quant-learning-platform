---
title: "Present Value and Pricing Simple Cash Flows"
order: 7
est_minutes: 25
---

## Theory

Lesson 6 gave you the tool for discounting a single future payment back to today. Almost nothing in the real world pays you exactly once, though — bonds pay coupons every six months for years, businesses generate cash flow year after year, loans get repaid in installments. This lesson extends the single-payment tool into a complete method for pricing any *stream* of cash flows, and then applies it to the two patterns you'll see constantly: a series of equal payments (an **annuity**), and a bond.

**Step 1: the core idea — one cash flow at a time, then add them up.**

Here's the entire idea in one sentence: **the present value of a stream of cash flows is just the sum of the present values of each individual cash flow, discounted back using the tools from Lesson 6.** There's no new pricing principle here — it's the single-payment discounting formula, applied once per payment, then added together. The only genuinely new step is realizing that addition is even valid here — and it is, precisely because of the Law of One Price: a portfolio's value today equals the sum of its parts' values today (you could always replicate the whole stream by holding a separate simple deposit for each individual payment, exactly as in Lesson 3, and no-arbitrage says a portfolio can't be worth something different from the sum of its replicating pieces).

**Step 2: the general formula.**

If a stream of cash flows $C_1, C_2, \dots, C_n$ arrives at times $1, 2, \dots, n$ (measured in periods from today), and the discount rate per period is $r$, the present value of the whole stream is:

$$
PV = \frac{C_1}{(1+r)^1} + \frac{C_2}{(1+r)^2} + \cdots + \frac{C_n}{(1+r)^n} = \sum_{t=1}^{n} \frac{C_t}{(1+r)^t}
$$

Each term is exactly the single-payment formula from Lesson 6, Step 7 — we're just doing it $n$ times (once per payment date) and summing the results.

**Step 3: walking through a small example by hand before trusting the shortcut formula.**

Suppose you're promised $100$ at the end of year 1, $100$ at the end of year 2, and $100$ at the end of year 3, with a discount rate of 5%. Discount each one separately: $\frac{100}{1.05} \approx 95.24$; $\frac{100}{1.05^2}\approx90.70$; $\frac{100}{1.05^3}\approx86.38$. Adding them: $95.24+90.70+86.38 = 272.32$. That's the present value of the whole stream — no shortcuts yet, just Lesson 6's tool applied three times and summed, exactly per Step 1.

**Step 4: introducing the annuity shortcut — same idea, less arithmetic.**

When every payment in a stream is the *same size* $C$ (as it was in Step 3, where $C=100$ each time), there's a well-known shortcut formula that gives the identical answer without discounting each term by hand. A stream of $n$ equal payments of size $C$, one per period, discounted at rate $r$ per period, is called an **annuity**, and its present value is:

$$
PV_{\text{annuity}} = C \times \left[\frac{1 - (1+r)^{-n}}{r}\right]
$$

This looks intimidating the first time you see it, but it's genuinely just a compressed version of adding up the individual terms from Step 3 — the bracketed part is a mathematical shortcut for "add up $n$ discount factors in a row," derived from summing a geometric series. Checking it against Step 3: $C\times\left[\frac{1-(1.05)^{-3}}{0.05}\right] = 100 \times \left[\frac{1-0.863838}{0.05}\right] = 100\times\left[\frac{0.136162}{0.05}\right]=100\times2.72325\approx272.32$. Matches Step 3's answer exactly (small rounding aside), as it must — the shortcut formula and the term-by-term sum are mathematically the same calculation.

**Step 5: why bother with the shortcut at all?**

For 3 payments, doing it term-by-term (Step 3) is barely more work than the formula. But bonds often pay coupons for 10, 20, even 30 years — that's up to 60 semi-annual payments. Adding 60 individual discounted terms by hand is slow and error-prone; the annuity formula does the same calculation in one step. On a real desk, you'd typically use a spreadsheet or pricing system that implements this formula (or the term-by-term sum) directly — but understanding *why* the shortcut equals the term-by-term sum (rather than just memorizing it) is what lets you catch a spreadsheet error or sanity-check an unfamiliar tool's output.

**Step 6: pricing an actual bond, step by step.**

Now let's put this to work on the single most common application: a **coupon bond**. A bond promises two things: a series of periodic interest payments (called **coupons**) of a fixed size, and a final lump-sum repayment of the **face value** (also called **par value**) at maturity. Here's how to price one from scratch.

**Step 6a — identify the cash flows.** A bond with face value $F=1{,}000$, an annual coupon rate of 6% (so it pays $0.06 \times 1000 = 60$ per year), and 3 years to maturity pays: $60$ at year 1, $60$ at year 2, and $60 + 1000 = 1060$ at year 3 (the final coupon plus the return of the face value).

**Step 6b — pick the appropriate discount rate.** Suppose the market's required rate of return for a bond of this risk and maturity is 5% per year. (In practice this rate comes from the market — it's whatever yield investors currently demand for bonds like this one — but for pricing, we treat it as a given input.)

**Step 6c — discount each cash flow and sum, exactly as in Step 2.**

$$
PV = \frac{60}{1.05} + \frac{60}{1.05^2} + \frac{1060}{1.05^3}
$$

$$
PV \approx 57.14 + 54.42 + 915.67 \approx 1{,}027.23
$$

**Step 6d — interpret the result.** This bond is worth about $1,027.23$ today — *more* than its $1,000$ face value, because its 6% coupon rate is more generous than the 5% rate the market currently requires for bonds like it. A bond priced above its face value like this is said to trade "at a premium"; one priced below face value trades "at a discount." Notice you could split this bond's cash flows into "an annuity of $60$ for 3 years" plus "a single lump sum of $1,000$ at year 3," price each piece separately using Steps 2/4 and Lesson 6, and add them — that's exactly how Step 6c works under the hood.

**Step 7: why this matters — what would go wrong if you got it backwards.**

If you priced a bond by just adding up its raw, undiscounted cash flows ($60+60+1060=1180$ in the example above), you'd wildly overstate its value — ignoring that money arriving in 1, 2, and 3 years is worth *less* today than the same amount in hand right now (Lesson 6, Step 1). Anyone doing this would be willing to overpay for bonds relative to their true no-arbitrage value, and a more careful counterparty could sell them bonds at a price that looks "fair" to the mistaken buyer but is actually well above true value — a real and costly mistake, not just an academic one.

**Step 8: on a real trading desk.**

This is, quite literally, how every bond in the world gets priced day to day: take the known, contractually fixed future cash flows (coupons plus face value), discount each by the market's current required rate for that maturity and credit quality, and sum. Fixed-income traders do this constantly, often with rates that vary slightly period by period (a full "yield curve," which you'll meet in a later module) rather than a single flat rate as used here for simplicity. The exact same present-value machinery — sum of discounted cash flows — is also how equity analysts value a whole company's future free cash flows, how banks price loans, and how corporate finance teams evaluate whether a project is worth investing in. Once you have this tool solidly in hand, you have the core valuation engine used across essentially the entire finance industry.

## Examples

**Example 1: pricing a short stream of uneven cash flows.**

A contract promises $200$ in 1 year, $300$ in 2 years, and $150$ in 3 years, with a discount rate of 4% per year. $PV = \frac{200}{1.04}+\frac{300}{1.04^2}+\frac{150}{1.04^3} \approx 192.31+277.37+133.35 \approx 603.02$.

*Why this matters on a desk:* real cash flow streams (an M&A earnout, a royalty stream, a project's forecasted cash flows) are rarely equal-sized like a textbook annuity — this term-by-term approach handles any arbitrary pattern of cash flows, which is why understanding the sum-of-discounted-terms logic (not just the annuity shortcut) matters.

**Example 2: pricing an equal-payment annuity with the shortcut formula.**

A structured settlement pays $5,000$ per year for 10 years, with a discount rate of 6% per year. Using the annuity formula: $PV = 5000\times\left[\frac{1-(1.06)^{-10}}{0.06}\right] = 5000\times\left[\frac{1-0.558395}{0.06}\right]=5000\times\left[\frac{0.441605}{0.06}\right]=5000\times7.36009\approx36{,}800.44$.

*Why this matters on a desk:* structured settlements, lottery payouts, and lease payments are commonly quoted as "X per year for Y years" — this formula is exactly what a buyer of that payment stream (for example, a company that buys structured settlements for a lump sum) uses to determine a fair purchase price today.

**Example 3: pricing a bond trading at a discount.**

A bond has face value $1,000$, pays a 3% annual coupon ($30$/year) for 4 years, and the market's required rate for bonds like it is 5%. Cash flows: $30, 30, 30, 1030$ at years 1–4. $PV = \frac{30}{1.05}+\frac{30}{1.05^2}+\frac{30}{1.05^3}+\frac{1030}{1.05^4} \approx 28.57+27.21+25.92+847.38 \approx 929.08$.

![A dollar due in year 1 is worth 95.2% of its face amount today; by year 4 that's fallen to 82.3%](/diagrams/stage-2/no-arbitrage-and-pricing-logic/09-bond-cashflow-discounting.svg)

*Why this matters on a desk:* this bond's coupon (3%) is lower than the market's required rate (5%), so it prices below face value ($929.08$ vs. $1,000$) — trading "at a discount." A bond trader seeing this bond quoted significantly above or below $929.08$ would immediately suspect either a pricing error or a difference in assumed credit risk, since the raw discounted-cash-flow math is unambiguous once the rate and coupon are known.

## Problems

**Problem 1.** A contract pays $400$ in 1 year and $600$ in 2 years. The discount rate is 5% per year. Find the present value using the term-by-term method.

**Problem 2.** An annuity pays $1,000$ per year for 5 years, with a discount rate of 7% per year. Use the annuity formula to find its present value.

**Problem 3.** A bond has face value $1,000$, a 4% annual coupon, and 2 years to maturity. The market's required rate is 6%. List out each cash flow with its timing, then compute the bond's present value.

**Problem 4.** Explain, in your own words, why the annuity formula in Step 4 must give exactly the same answer as discounting each payment individually and summing (Step 3), rather than being a different, competing method. What principle from Step 1 guarantees this?

**Problem 5.** A bond has face value $1,000$, a 7% annual coupon, and 3 years to maturity. The market's required rate is 5%. Compute its present value, and state whether it trades at a premium or a discount relative to face value, explaining why in terms of the coupon rate versus the market rate.

**Problem 6 (harder).** A company is deciding whether to buy a piece of equipment for $8,000$ today that is expected to generate extra cash flow of $2,500$ per year for 4 years (received at the end of each year), after which the equipment is worthless. The company's discount rate is 8% per year. (a) Find the present value of the 4 years of cash flows using the annuity formula. (b) Compare this present value to the $8,000$ upfront cost and state whether, on a pure no-arbitrage/discounted-cash-flow basis, this is a good investment. (c) Explain briefly what economic idea from Lesson 6 justifies comparing a future cash flow stream to a today cost by discounting rather than just comparing $10{,}000$ total cash received ($2{,}500 \times 4$) to $8{,}000$ spent.

## Solutions

**Solution 1.** $PV = \frac{400}{1.05} + \frac{600}{1.05^2} = 380.95 + 544.22 = 925.17$.

**Solution 2.** $PV = 1000 \times \left[\frac{1-(1.07)^{-5}}{0.07}\right] = 1000\times\left[\frac{1-0.712986}{0.07}\right] = 1000\times\left[\frac{0.287014}{0.07}\right] = 1000\times4.10020 \approx 4{,}100.20$.

**Solution 3.** Coupon payment: $0.04\times1000=40$ per year. Cash flows: $40$ at year 1, and $40+1000=1040$ at year 2. $PV = \frac{40}{1.06}+\frac{1040}{1.06^2} = 37.74+925.60 \approx 963.33$.

**Solution 4.** The annuity formula is a purely algebraic shortcut for summing $n$ equal terms of the form $\frac{C}{(1+r)^t}$ for $t=1$ to $n$ — it is derived directly from that sum (using the formula for summing a geometric series) and is not an independently justified method. The reason they must agree is the same principle from Step 1: the present value of a stream of cash flows is defined as the sum of the present values of the individual payments (this itself follows from the Law of One Price — a portfolio of separate deposits, one per payment date, replicates the whole stream, and no-arbitrage says the whole must cost the same as the sum of the parts). Since the annuity formula is just an algebraically compressed version of that same sum for the special case of equal payments, it cannot give a different answer — if it did, that would indicate an arithmetic error, not a genuine alternative method.

**Solution 5.** Coupon payment: $0.07\times1000=70$ per year. Cash flows: $70$ at year 1, $70$ at year 2, $70+1000=1070$ at year 3. $PV = \frac{70}{1.05}+\frac{70}{1.05^2}+\frac{1070}{1.05^3} = 66.67+63.49+924.31 \approx 1{,}054.46$. Since $1,054.46 > 1,000$ (face value), the bond trades at a premium. This makes sense because the bond's coupon rate (7%) is higher than the market's required rate (5%) — investors are willing to pay more than face value today to lock in above-market coupon payments for the next three years.

**Solution 6.** **(a)** $PV = 2500\times\left[\frac{1-(1.08)^{-4}}{0.08}\right] = 2500\times\left[\frac{1-0.735030}{0.08}\right]=2500\times\left[\frac{0.264970}{0.08}\right]=2500\times3.31213\approx8{,}280.32$. **(b)** The present value of the future cash flows ($8,280.32$) exceeds the upfront cost ($8,000$) by about $280.32$, so on a discounted-cash-flow basis, this is a good investment — the company is effectively paying $8,000$ today for something worth more than $8,000$ in today's-money terms, which is analogous to buying an underpriced replicating portfolio in Lesson 3. **(c)** Comparing raw totals ($10,000$ received vs. $8,000$ spent) ignores the time value of money from Lesson 6 — a dollar received in year 4 is worth less today than a dollar spent today, because the $8,000$ spent today could instead have been invested at the risk-free/discount rate and grown over those same 4 years. Discounting each future cash flow back to today (Lesson 6, Step 4) puts every cash flow — the upfront cost and the future receipts — on the same "today's dollars" footing, which is the only fair basis for comparison; naively summing raw dollar amounts from different points in time compares numbers that aren't actually equivalent in value.
