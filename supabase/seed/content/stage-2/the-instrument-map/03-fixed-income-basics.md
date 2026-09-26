---
title: "Fixed Income Basics: Bonds as Loans"
order: 3
est_minutes: 28
---

## Theory

Let's build this one from the simplest possible scenario, because bonds trip up beginners not due to difficulty but due to unfamiliar vocabulary stacked on top of a genuinely simple idea underneath.

### Step 1: A bond is just a formalized loan, with you as the lender

Suppose you lend a friend 1,000 euros. She agrees to pay you 50 euros every year as a "thank you" for the loan (this is interest), and at the end of 5 years, she pays back your original 1,000 euros in full. That's the entire structure of a **bond**. When a government or a company wants to borrow money from the public instead of from a single friend, it issues bonds: standardized IOUs sold to many lenders at once, each with the exact same terms, so they can be traded afterward (recall Lesson 1 — specific, standardized terms are what make an instrument tradable).

The company or government borrowing the money is called the **issuer**. You, and everyone else who buys the bond, are **bondholders** — lenders, not owners. This is the single most important distinction between this lesson and Lesson 2: a shareholder owns a piece of the company and has no promised repayment; a bondholder is owed a specific, contractual amount and owns no piece of the company at all.

### Step 2: The three numbers that define almost every bond

**Step 2a — face value (also called par value or principal).** This is the amount the issuer promises to repay at the end. If a bond has a face value of 1,000, the issuer will hand back exactly 1,000 to whoever holds the bond on the final day, called the **maturity date**.

**Step 2b — the coupon rate.** This is the fixed annual interest rate, expressed as a percentage of face value, that the issuer pays the bondholder, usually split into regular installments (e.g., twice a year). A bond with a 1,000 face value and a 5 percent coupon rate pays 50 per year in interest, regardless of what happens to the bond's price in the market. The word "coupon" is a historical leftover — old paper bonds literally had physical coupons you'd clip off and redeem for your interest payment.

**Step 2c — maturity.** The date the loan ends and the face value gets repaid. Bonds range from a few months (short-term) to 30 years or more (long-term). Generally, the longer the maturity, the more the bond's price will move in response to interest rate changes — we'll build the intuition for why in Step 4.

**Why this matters before moving on:** notice that coupon payments and the face value repayment are *fixed* — set in the contract on day one and unaffected by how well or poorly the issuer's business does (as long as the issuer doesn't default, meaning fail to pay). This fixed, contractual nature is exactly why this entire asset category is called "fixed income."

### Step 3: The price of a bond is not the same thing as its face value

Here's where beginners often get confused, so let's go slowly. A bond with a face value of 1,000 is *issued* at (or near) 1,000. But once it starts trading in the secondary market (Lesson 1's concept again), its price can rise above or fall below 1,000, even though the face value written into the contract never changes.

**Step 3a — why would the price move at all?** The price moves because market interest rates move. Suppose you bought a bond paying a 5 percent coupon, and afterward, newly issued bonds of similar risk start offering 6 percent coupons instead. Your old 5 percent bond is now less attractive than a brand-new bond, so if you wanted to sell it, you'd have to accept a lower price — enough of a discount that the deal becomes competitive again with the new 6 percent bonds. Conversely, if new bonds start offering only 4 percent, your existing 5 percent bond becomes more attractive, and its price rises.

**Step 3b — the core relationship to memorize.** Bond prices and interest rates move in *opposite* directions. When rates rise, existing bond prices fall. When rates fall, existing bond prices rise. This single relationship drives an enormous amount of activity in fixed income markets and macro trading generally.

### Step 4: Yield — turning a price back into a rate of return

A **yield** is the return an investor earns on a bond given the price they actually paid for it — as opposed to the coupon rate, which is fixed and only tells you the return relative to face value.

**Step 4a — the simplest version: current yield.** The most basic yield calculation compares the annual coupon payment to the bond's current market price, not its face value:

$$\text{Current Yield} = \frac{\text{Annual Coupon Payment}}{\text{Current Market Price}}$$

For example, a bond with a 50 annual coupon (face value 1,000, 5 percent coupon rate) trading at a market price of 900 has a current yield of $50 / 900 \approx 0.0556$, or about 5.56 percent — higher than the 5 percent coupon rate, because you're getting the same fixed coupon for a cheaper price.

**Step 4b — why this confirms Step 3b.** Notice the mechanism directly: as price falls (denominator shrinks), yield rises, for the exact same coupon. As price rises, yield falls. This is the price/yield seesaw in formula form.

![Bond price versus current yield for a fixed 50 annual coupon: yield falls as price rises, and rises as price falls](/diagrams/stage-2/the-instrument-map/04-bond-price-yield-inverse.svg)

**Step 4c — a caveat worth knowing, not mastering yet.** Current yield ignores one thing: if you buy a bond below face value and hold it to maturity, you also get a gain when the face value is repaid in full (you paid 900, you get back 1,000 — a 100 gain). A more complete yield measure, called yield to maturity, accounts for this gain (or loss) spread over the remaining life of the bond. You don't need the full formula yet — just know that current yield is a useful quick approximation, while yield to maturity is the more complete, more commonly quoted number on a professional desk.

### Step 5: Why bondholders get paid before shareholders

Recall from Lesson 2 that equity is a residual claim, paid last. Bonds sit higher in the **priority order** (also called the capital structure): if a company runs into trouble, it must pay its bondholders in full before shareholders get anything at all. This is a direct legal consequence of the bond being a contractual debt obligation, not an ownership stake. This is also why bonds are generally considered lower-risk than equity from the same issuer — not risk-free, since issuers can still default (fail to pay), but structurally safer because of where they sit in line.

### Step 6: Credit risk — not all bonds are equally safe

The promise to repay is only as good as the issuer's ability to actually pay. A bond from a stable government (like a well-established sovereign) is generally considered very low risk of default. A bond from a struggling company carries meaningful **credit risk** — the chance the issuer fails to make payments. Credit rating agencies assign letter grades (like AAA down to lower grades) to help investors gauge this risk, and — intuitively — bonds with higher credit risk have to offer higher coupons/yields to attract lenders willing to take on that extra risk. This is the same principle from Lesson 2 (higher risk demands higher expected return) showing up again in a different instrument.

## Examples

**Example 1: Computing current yield from a discounted price.**
A corporate bond has a face value of 1,000, a coupon rate of 4 percent (so an annual coupon of 40), and 8 years left to maturity. It's currently trading at 950 because interest rates in the broader market have risen since it was issued. Current yield = $40 / 950 \approx 0.0421$, or about 4.21 percent — higher than the stated 4 percent coupon rate because the bond is trading below face value. *Why this matters on a desk:* traders constantly quote and compare yields, not coupon rates, because yield reflects the actual return available at today's price — the coupon rate only tells you about the bond's history, not its current opportunity.

**Example 2: Watching price react to a rate move.**
You hold a government bond paying a 3 percent coupon, purchased at face value (1,000). The central bank unexpectedly raises interest rates, and newly issued comparable bonds now offer 4 percent coupons. Nobody would pay 1,000 for your 3 percent bond anymore when a brand-new bond offers a full percentage point more for the same price — so your bond's price falls, say to roughly 920, until its yield becomes competitive with the new 4 percent bonds. *Why this matters on a desk:* this is exactly why fixed income traders watch central bank announcements as closely as equity traders watch earnings reports — a rate decision can instantly reprice every outstanding bond in the market.

**Example 3: Priority order in a stress scenario.**
"Delta Freight," a shipping company, is struggling financially and has 30 million in assets left. It owes 25 million to bondholders and has 10 million shares of common stock outstanding. Bondholders are paid their full 25 million first. The remaining 5 million (30 million minus 25 million) is split among shareholders — far less than what bondholders received, and shareholders only get anything at all because there happened to be money left over. *Why this matters on a desk:* this priority order is precisely why credit analysts (who evaluate bonds) and equity analysts (who evaluate stock) can reach very different conclusions about the very same company — a company can be a perfectly safe bond investment while being a terrible equity investment, if it has just enough assets to cover its debts but nothing left over for shareholders.

## Problems

**Problem 1.** A bond has a face value of 1,000 and a coupon rate of 6 percent. Calculate the fixed annual coupon payment in currency terms.

**Problem 2.** A bond with a 60 annual coupon is currently trading at 1,200 (above its face value of 1,000). Calculate its current yield, and explain in words why the current yield is now lower than the stated 6 percent coupon rate.

**Problem 3.** Interest rates in the broader economy fall sharply. Explain, step by step, what you would expect to happen to the price of an existing bond that was issued before the rate drop, and why.

**Problem 4.** "GreenPeak Corp" issues a bond with a coupon rate of 7 percent because credit rating agencies consider it a risky borrower, while the national government issues a bond with a coupon rate of only 2 percent for the same maturity. Explain why these two coupon rates differ so much, connecting your answer to the concept of credit risk from Step 6.

**Problem 5.** A company has 50 million in total assets remaining and owes 40 million to bondholders. Its equity holders have no other claims ahead of the bondholders. Calculate how much bondholders receive, how much (if anything) is left for shareholders, and explain which group is at greater risk here and why.

**Problem 6 (challenge).** A bond has a face value of 1,000, a coupon rate of 5 percent, and is currently priced at 800 with 10 years left to maturity. (a) Calculate its current yield. (b) Explain, without doing the full calculation, why the bond's actual yield to maturity would be even higher than the current yield you just calculated (hint: think about what happens at maturity, from Step 4c).

## Solutions

**Solution 1.** Annual coupon payment = face value × coupon rate = 1,000 × 0.06 = 60 per year.

**Solution 2.** Current yield = 60 / 1,200 = 0.05, or 5 percent. This is lower than the stated 6 percent coupon rate because the bond is trading above its face value (at a premium) — you're paying more (1,200) for the exact same fixed 60 annual payment that someone who bought at face value (1,000) would also receive, so your return relative to what you actually paid is proportionally lower. This also confirms the price/yield relationship from Step 4b: as price rises, yield falls, for a fixed coupon.

**Solution 3.** When interest rates fall, newly issued bonds start offering lower coupon rates than before. The existing bond, which still pays its original (now relatively higher) fixed coupon, becomes more attractive by comparison — investors would rather hold a bond paying a coupon rate above what's newly available. Since more people want to buy the existing bond at its original price, its market price rises until its yield falls enough to become competitive with the new, lower-rate bonds. This is the price/yield seesaw from Step 3b operating in the opposite direction from Example 2 in the Examples section.

**Solution 4.** The coupon rate a bond issuer must offer is directly related to how risky lenders perceive that issuer to be (Step 6). GreenPeak Corp, viewed as a riskier borrower with meaningful credit risk (a real chance it could struggle to make payments), must offer a much higher coupon rate (7 percent) to compensate lenders for taking on that risk — otherwise no one would lend to it over a safer alternative. The national government, viewed as a very low default-risk borrower, can borrow much more cheaply (2 percent) because lenders are confident they'll be repaid regardless. The gap between the two rates is effectively the market's price for the extra credit risk of lending to GreenPeak Corp instead of the government.

**Solution 5.** Bondholders have priority and are owed 40 million, so they receive the full 40 million since assets (50 million) exceed the debt owed. The remaining 50 million − 40 million = 10 million is left for shareholders. In this scenario, bondholders are fully protected and face essentially no loss, while shareholders bear all of the remaining uncertainty about the company's value — if total assets had instead been only 35 million, bondholders would have absorbed a loss too, but shareholders would have received nothing at all. This illustrates directly why equity carries more risk than debt from the same issuer: shareholders' claim is entirely dependent on how much value is left over after debts are satisfied.

**Solution 6.** (a) Current yield = annual coupon / price = 50 / 800 = 0.0625, or 6.25 percent. (b) The bond was purchased at 800 but will repay its full face value of 1,000 at maturity — an additional gain of 200 that current yield completely ignores, since current yield only accounts for the coupon payments relative to price and says nothing about the eventual repayment of face value. Because yield to maturity accounts for this extra 200 gain spread across the remaining 10 years, in addition to the coupon payments, the true yield to maturity on this bond would be noticeably higher than the 6.25 percent current yield calculated using only the coupon.
