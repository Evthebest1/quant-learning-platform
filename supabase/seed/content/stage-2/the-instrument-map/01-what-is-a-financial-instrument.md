---
title: "What Is a Financial Instrument, Really?"
order: 1
est_minutes: 22
---

## Theory

Let's start before any jargon at all. Imagine you lend your friend 100 euros, and she writes you a note on a piece of paper: "I owe Evan 100 euros, plus 5 euros interest, back in one year — signed, Marie." That piece of paper is not the money. The money already left your hand. The paper is something else: a *claim* on a future payment. If Marie's business does well, that paper is worth something. If she disappears, the paper is worth nothing, even though it still says the same words.

That piece of paper is, in miniature, exactly what a financial instrument is. A **financial instrument** is a contract — meaning a set of promises with terms both sides agreed to — that represents a claim on value, usually a future cash flow, ownership stake, or right to do something. It is not the underlying "stuff" (the euros, the company, the barrel of oil). It is the paper trail that says who owns a claim on that stuff, and under what conditions.

**Why this matters before anything else:** almost every confusion a beginner has later in this course — "wait, is a future the same as owning the stock?", "why does a bond have a price if it's just a loan?" — traces back to blurring the instrument with the thing it references. Keep the distinction sharp from day one: instrument = the contract/claim; underlying = the real thing (a company, a currency, a ton of wheat) the contract is defined against.

### Step 1: Every instrument has two sides

A financial instrument always connects (at least) two parties, and it is never valuable to one side without a matching obligation on the other. When you buy a bond, you have a claim (you're owed money); the company that issued it has an obligation (it owes you money). These two sides are mirror images — one party's asset is the other party's liability. This is worth internalizing early: on a trading desk, whenever you look at a position, you should reflexively ask "who is on the other side of this, and what did they agree to?"

### Step 2: Instruments split into two big families

Almost everything you'll trade falls into one of two families:

- **Cash instruments** (also called "primary" instruments): their value comes directly from the market for that instrument itself. A share of stock, a bond, a unit of a foreign currency — you can own it outright, today, and its value doesn't depend on some other contract. Think of these as the base layer.
- **Derivative instruments**: their value is *derived* from — i.e., calculated based on — the price of something else (the "underlying"). A contract that pays you money if the price of oil goes above \$80 a barrel is a derivative on oil; you never have to touch a barrel of oil to trade it. Futures, forwards, options, and swaps (the second half of this module) all live here.

![Financial instrument taxonomy: cash instruments derive value from themselves, derivatives derive value from an underlying](/diagrams/stage-2/the-instrument-map/01-cash-vs-derivative-map.svg)

Cash instruments are the "things themselves" (or close to it); derivatives are "bets/contracts defined on top of things." You need to understand cash instruments first, because every derivative eventually points back down to one.

### Step 3: An instrument is a bundle of specific, agreed-upon terms

A vague promise isn't tradable. "I'll pay you back sometime" cannot be bought and sold between strangers because no two people would agree on what it's worth. A financial instrument becomes tradable precisely because its terms are standardized and specific enough that a stranger, who has never met the original two parties, can look at the contract and calculate roughly what it should be worth. This is why instruments have precise legal terms: face value, maturity date, interest rate, number of shares, strike price, and so on — we'll meet all of these in later lessons. The specificity is not bureaucratic overhead; it's the entire reason the instrument can trade in a market with strangers instead of just existing as a personal IOU between two people who trust each other.

**What would go wrong if terms were vague?** Imagine a bond that said "pay back the money eventually, with some interest, roughly." No buyer could price it, because pricing requires knowing exactly when cash arrives and how much. Vagueness kills tradability. This is also why, later in the course, you'll see that a huge amount of a trader's job is simply reading the exact terms of a contract before touching it.

### Step 4: Where instruments live — primary vs. secondary markets

**Step 4a — issuance (the primary market):** an instrument is first created when an issuer (a company, a government, a bank) sells it directly to raise money or transfer risk. A company selling new shares in an IPO, or a government selling new bonds at auction, is a primary market transaction. Money flows from the buyer to the issuer.

**Step 4b — trading (the secondary market):** after issuance, instruments change hands between investors who are not the original issuer. When you buy Apple stock through a broker, Apple gets none of that money — you're buying it from another investor who already owned it. Almost all day-to-day trading activity, and almost everything in this course, happens in secondary markets. The issuer created the instrument once; the market re-prices and re-trades it forever after.

### Step 5: Two more axes that matter — standardized vs. customized, and listed vs. private

Beyond the cash/derivative split, instruments differ along two more practical dimensions you'll keep running into:

- **Exchange-traded vs. over-the-counter (OTC):** an exchange-traded instrument (like a stock, or a listed future) has standardized terms set by the exchange, trades in a central venue, and has visible, public prices. An OTC instrument is negotiated privately between two counterparties — more flexible, but less transparent and carrying more counterparty risk (the risk your specific counterparty fails to pay, since there's no exchange guaranteeing the trade).
- **Liquid vs. illiquid:** liquidity is how easily you can buy or sell the instrument near its current price without moving that price against yourself. A mega-cap stock is highly liquid; a small private company's shares are not. This matters enormously in practice — a "great trade on paper" that you can't actually exit at a fair price isn't a great trade.

### Tying it together

By the end of this lesson, hold onto one mental model: a financial instrument is a specific, agreed-upon contract representing a claim, it sits in one of two families (cash or derivative), it was born in a primary market and now (usually) trades in a secondary market, and it lives somewhere on the spectrum from standardized-and-liquid to customized-and-illiquid. Every lesson after this one is really just filling in the details of specific instruments that fit into this same map — which is why this module is called "The Instrument Map." Equities and bonds are cash instruments. Currencies are cash instruments with their own quirks. Commodities blur the line between a physical asset and a financial one. Forwards, futures, options, and swaps are all derivatives, each with a different shape of promise. Once you can place any new instrument you meet onto this map, you're no longer memorizing definitions — you're recognizing patterns.

## Examples

**Example 1: The handshake loan vs. the tradable bond.**
Suppose your neighbor lends his cousin €10,000 with a handwritten note: "pay me back with a bit of interest when you can." Compare that to a French government bond (an OAT) with a face value of €10,000, a fixed 3% annual coupon, and a maturity date of exactly March 25, 2031. The neighbor's note is a private, vague claim — nobody but the two of them could ever agree on its value, and no stranger would buy it from him. The government bond has exact terms, so a bank in Tokyo, a pension fund in London, and a random retail investor in Paris can all independently calculate roughly what it's worth today and trade it with each other, never having met the French government official who issued it. *Why this matters on a desk:* liquidity and tradability aren't accidents — they are manufactured by precise contractual terms. When you evaluate any new instrument on a desk, the first question is "how exact are the terms, and who else could price this the same way I just did?"

**Example 2: Same company, two instruments, different claims.**
Consider a company, "Atlas Robotics." You could buy a share of Atlas Robotics stock (a cash instrument — you now own a tiny slice of the company and its future profits). Separately, you could buy a call option that pays off only if Atlas Robotics stock rises above €50 in the next six months (a derivative instrument — you own no piece of the company at all, just a contract whose value depends on the stock price). Both instruments reference the same underlying company, but they are completely different claims with different risks: as a shareholder you can lose your entire investment but never owe more than you paid; as an option buyer your maximum loss is the price of the option, and if the stock never reaches €50 the option simply expires worthless. *Why this matters on a desk:* traders constantly choose between different instruments on the *same* underlying because each shape of claim has a different risk/payoff profile — this menu of choices is the entire reason derivatives exist, and we'll unpack it fully in Lessons 6 and 7.

**Example 3: Primary vs. secondary, made concrete.**
When Atlas Robotics first sells 1 million new shares to the public at €20 each, that's the primary market — Atlas Robotics receives €20 million to fund its business. The next day, when you buy 100 of those shares from another investor through your brokerage app at €21 each, Atlas Robotics receives nothing; the €2,100 you paid goes to the seller, not the company. *Why this matters on a desk:* almost every price you will ever look at — stock quotes, bond yields, futures prices — is a secondary-market price, set by supply and demand between traders, not by the original issuer. Understanding this stops a common beginner mistake of thinking that a rising stock price "gives the company more money."

## Problems

**Problem 1.** Your cousin asks to borrow €500 and says he'll "pay you back with a little extra whenever he can." Explain, using the vocabulary from this lesson, why this arrangement is not a tradable financial instrument even though it involves money and a promise to repay.

**Problem 2.** Classify each of the following as a cash instrument or a derivative instrument, and briefly justify each answer: (a) a share of Tesla stock, (b) a contract that pays you the difference if gold is above \$2,000/oz in three months, (c) a euro-denominated corporate bond, (d) a contract giving you the right to buy 100 barrels of oil at \$75 in December.

**Problem 3.** A friend says, "When I bought shares of Apple on my brokerage app last week, I gave Apple my money directly." Is this correct? Explain using the primary vs. secondary market distinction.

**Problem 4.** Two instruments both reference the same underlying company, "Nordic Energy": Instrument A is a share of Nordic Energy stock. Instrument B is a derivative contract whose payoff depends on Nordic Energy's stock price six months from now. If Nordic Energy goes bankrupt and its stock becomes worthless, explain what happens to the value of each instrument and why they are still fundamentally different claims.

**Problem 5.** Explain, in your own words, why an OTC (over-the-counter) instrument typically carries more counterparty risk than an exchange-traded instrument. What is the practical trade-off an investor faces when choosing between the flexibility of OTC contracts and the safety of exchange-traded ones?

**Problem 6 (challenge).** A startup founder tells investors: "I'll give you 10% of whatever profit the company makes, forever, no strike price, no maturity date, and I might change the terms later if I need to." Using the concepts of standardization and specificity from Step 3, explain why professional investors would likely refuse this deal in its current form, and suggest one specific change that would make it closer to a real, tradable financial instrument.

## Solutions

**Solution 1.** The cousin's promise lacks the specific, agreed-upon terms that make an instrument tradable: there is no fixed repayment date, no stated interest rate, and no formal documentation. Because the terms are vague, no third party could ever calculate what the claim is worth, and therefore nobody besides you and your cousin could ever buy or sell this claim. It is a personal IOU built on trust, not a financial instrument, because financial instruments require precise terms (face value, maturity, rate) that let strangers price and trade the same claim.

**Solution 2.** (a) Cash instrument — a share of Tesla stock is direct ownership; its value doesn't derive from some separate contract, it *is* the base claim on the company. (b) Derivative — its payoff is calculated based on the price of gold, an underlying asset, rather than being gold itself. (c) Cash instrument — a bond is a direct claim (a loan) on the issuer, not a contract derived from some other instrument's price. (d) Derivative — this is an option-like contract (in fact, as you'll see in Lesson 7, this is literally a call option) whose value depends entirely on the price of oil, the underlying.

**Solution 3.** This is incorrect. Buying shares through a brokerage app almost always happens in the secondary market — you are buying existing shares from another investor (or a market maker) who already owned them, not newly issued shares from Apple itself. Apple only receives money directly from investors during primary market events, like its original IPO or a subsequent share offering. Day-to-day trades on an app move money between investors, with the company itself uninvolved and receiving nothing from that specific trade.

**Solution 4.** If Nordic Energy goes bankrupt, Instrument A (the stock) becomes worthless because shareholders have a claim on the company's remaining value, and after bankruptcy there is typically nothing left for shareholders (bondholders and other creditors are paid first). Instrument B, the derivative, also loses essentially all value in this scenario, but for a different reason: it depends on Nordic Energy's stock price, which has collapsed to (or near) zero, so any payoff formula based on that price also collapses to (or near) zero. The key conceptual point: both went to roughly zero here, but for structurally different reasons — one because the ownership claim itself is worthless, the other because the underlying price it's calculated from is worthless. In other scenarios (for example, if the derivative's payoff depended on the stock falling, like a bet that pays off when the price drops), the two instruments could move in completely opposite directions even though they reference the same company — which is exactly why you must never treat "same underlying" as "same risk."

**Solution 5.** An exchange-traded instrument is guaranteed by the exchange (and its clearinghouse), which sits between every buyer and seller and ensures that if one side fails to pay, the trade still settles — so an individual trader doesn't need to worry about the specific creditworthiness of whoever is on the other side of their trade. An OTC instrument is a private, direct contract between two specific counterparties with no such central guarantee; if your counterparty goes bankrupt or refuses to pay, you may not receive what you're owed, which is counterparty risk. The trade-off: OTC contracts can be customized exactly to an investor's needs (any size, any date, any specific terms), while exchange-traded contracts are limited to standardized sizes and dates but come with much greater safety and transparency. Investors and institutions pick whichever side of this trade-off matters more for their specific situation.

**Solution 6.** Professional investors would likely refuse because the deal violates the specificity principle from Step 3 in multiple ways: there's no maturity date (does the claim ever end?), no defined mechanism for calculating "profit" (accounting profit can be manipulated many ways), and — most alarmingly — the founder reserves the right to unilaterally change the terms later, which destroys the entire basis on which a stranger could price or trust the claim. A specific improvement: define "profit" precisely (e.g., audited net income under a named accounting standard), fix the percentage and its duration (e.g., 10% of audited net income for 10 years, non-renegotiable without investor consent), and remove the founder's unilateral right to change terms, replacing it with a formal amendment process requiring investor approval. This converts a vague, one-sided promise into something closer to a real, tradable financial instrument with terms precise enough that a third party could independently estimate its value.
