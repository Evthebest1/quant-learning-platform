---
title: "Currencies and the FX Market"
order: 4
est_minutes: 24
---

## Theory

So far, every instrument we've discussed has a price *in* a currency — a stock costs so many dollars, a bond has a face value in euros. This lesson is about the currencies themselves becoming the instrument being traded. It's a subtle shift, so let's build it carefully.

### Step 1: A currency is a claim too — just a very liquid, very simple one

When you hold 100 US dollars, you're holding a claim — ultimately, a claim on the general purchasing power and creditworthiness of the United States, backed by its government and central bank. Normally we don't think of cash this way because we use it every day without a second thought, but from a financial-instrument perspective, one currency is simply an asset, exactly as a share or a bond is an asset — it's just one with no coupon, no dividend, and (usually) no maturity date. The **foreign exchange market**, or **FX market**, is where one currency is traded for another.

**Why this matters before going further:** every single trade in the FX market is fundamentally different from every trade we've discussed so far, because it always involves *two* instruments at once — you are simultaneously selling one currency and buying another. There's no such thing as just "buying dollars" in isolation; you're always buying dollars *with* something else, whether that's euros, yen, or another currency.

### Step 2: The currency pair — how FX prices are actually quoted

**Step 2a — the notation.** Because every FX trade involves two currencies, prices are quoted as a **currency pair**, written like EUR/USD. The first currency listed (EUR) is called the **base currency**; the second (USD) is called the **quote currency**. The quoted number tells you how many units of the quote currency it takes to buy one unit of the base currency.

**Step 2b — a concrete reading exercise.** If EUR/USD is quoted at 1.10, that means 1 euro can be exchanged for 1.10 US dollars. If the quote moves to 1.12, the euro has gotten *more valuable* relative to the dollar (it now buys more dollars) — we'd say the euro **appreciated** and the dollar **depreciated**. If the quote falls to 1.08, the opposite happened.

**What would go wrong if you mixed up base and quote?** You'd read every price backwards — thinking the euro was weakening when it was actually strengthening, or miscalculating exactly how many dollars you'd receive for a given amount of euros. Because FX is inherently a two-sided, relative price (unlike a stock price, which stands alone), getting the base/quote order straight in your head is the single most common beginner stumbling block in this market, so it's worth pausing here until it feels automatic.

### Step 3: Every FX price is actually two prices — bid and ask

**Step 3a — the intuition.** Imagine a currency exchange booth at an airport. It will buy your dollars for slightly less than it sells dollars to the next customer — that gap is how the booth makes money. The same structure exists in the professional FX market, just with a much smaller gap.

**Step 3b — the formal terms.** The **bid** is the price (in quote currency) at which a dealer will *buy* the base currency from you. The **ask** (or **offer**) is the price at which a dealer will *sell* the base currency to you. The ask is always slightly higher than the bid. The difference between them is the **bid-ask spread**, and it represents the cost of trading — the compensation a dealer earns for standing ready to trade with you instantly, in either direction, at any moment.

![EUR/USD number line showing the bid at 1.1050 where the dealer buys euros and the ask at 1.1052 where the dealer sells euros](/diagrams/stage-2/the-instrument-map/05-bid-ask-spread.svg)

**Step 3c — why this matters for liquidity.** EUR/USD is the most heavily traded currency pair in the world, and its bid-ask spread is famously tiny — often a fraction of a cent. A less commonly traded pair, say involving a smaller emerging-market currency, will have a much wider spread, because fewer participants are trading it and dealers demand more compensation for the extra risk and effort of matching buyers with sellers. This connects directly back to the liquidity concept from Lesson 1: tighter spreads signal a more liquid market.

### Step 4: Why exchange rates move at all

Exchange rates are, at their core, a supply-and-demand price like any other, but the specific forces driving that supply and demand in FX are worth naming explicitly, because they differ from what moves a single stock:

- **Interest rate differences:** if one country's central bank offers meaningfully higher interest rates than another's, investors are drawn to hold that currency to earn the higher rate, increasing demand for it (this is the seed of the "carry trade" idea, which is a more advanced topic outside this lesson's scope, but the intuition starts right here).
- **Trade flows:** if a country exports far more than it imports, foreign buyers must convert their currency into the exporting country's currency to pay for those goods, creating steady demand for it.
- **Economic health and stability:** currencies of countries seen as economically stable and well-managed tend to attract more investment demand (a "flight to safety") during uncertain times, while currencies of less stable countries can see demand fall sharply.
- **Central bank policy and intervention:** central banks can directly influence their own currency's value through interest rate decisions or, less commonly, by directly buying or selling their own currency in the market.

You don't need to memorize these as a checklist — just recognize that, unlike a single company's stock (driven mostly by that one company's prospects), a currency's value is a relative judgment about an entire economy compared to another entire economy.

### Step 5: Cross rates — deriving a price you weren't directly given

**Step 5a — the problem.** Suppose you're only given the EUR/USD rate and the USD/JPY rate, but you need to know the EUR/JPY rate. You don't need a new market quote — you can derive it, because currencies form a connected web through the US dollar (historically the most common intermediate currency in FX).

**Step 5b — the method, step by step.** If EUR/USD = 1.10 (1 euro = 1.10 dollars) and USD/JPY = 150 (1 dollar = 150 yen), then to find EUR/JPY, think through the chain: 1 euro buys 1.10 dollars, and each of those dollars buys 150 yen, so 1 euro buys $1.10 \times 150 = 165$ yen. This gives EUR/JPY = 165. This calculated rate — one not directly quoted, but derived from two other quoted rates — is called a **cross rate**.

**Why this matters on a desk:** dealers and algorithms constantly check whether cross rates calculated this way match the directly quoted rate for that pair in the market. If they don't match — even by a tiny amount — that mismatch represents a risk-free profit opportunity called **triangular arbitrage** (buying and selling through the chain to lock in the discrepancy). In liquid, professional markets, these mismatches get closed almost instantly by traders and algorithms competing to catch them, which is exactly why, most of the time, cross rates and quoted rates line up almost perfectly.

![Triangle showing EUR to USD to JPY at 1.10 and 150, versus a directly quoted EUR/JPY of 168 that beats the calculated 165 cross rate](/diagrams/stage-2/the-instrument-map/06-cross-rate-triangular-arbitrage.svg)

### Step 6: FX as the "underlying" for currency derivatives later in this module

One last connection worth planting now: everything in this lesson describes the **spot FX market** — trading currencies for (essentially) immediate delivery, at today's rate. Later in this module (Lessons 6 and 7), you'll see currency forwards and currency options — derivative contracts whose entire value is calculated based on the future spot exchange rate. Just as a stock option's value depends on the stock's price (Lesson 1's Example 2), a currency option's value depends on the spot exchange rate you just learned to read here. Understanding spot FX solidly now will make those later lessons far easier.

## Examples

**Example 1: Reading a quote and calculating a conversion.**
GBP/USD is quoted at 1.25. This means 1 British pound buys 1.25 US dollars. If you want to convert 2,000 pounds into dollars, you'd receive $2{,}000 \times 1.25 = 2{,}500$ dollars (ignoring any spread/fees for simplicity). If the pound then appreciates and GBP/USD moves to 1.30, converting that same 2,000 pounds would now yield $2{,}000 \times 1.30 = 2{,}600$ dollars — 100 more dollars purely from the currency move, with no other action taken. *Why this matters on a desk:* this is the entire basis of FX speculation — a trader holding pounds and expecting them to appreciate against the dollar profits exactly this way, with no need for any company, bond, or commodity involved at all.

**Example 2: The bid-ask spread in practice.**
Using the dealer quote from the diagram above (bid 1.1050, ask 1.1052): if you immediately bought 1 million euros at the ask (paying $1{,}105{,}200$) and then immediately sold them back at the bid (receiving $1{,}105{,}000$), you'd lose \$200 purely to the spread, without the exchange rate having moved at all. *Why this matters on a desk:* this is why "the spread is the cost of doing business" in FX — every round-trip trade has to overcome this gap before it becomes profitable, which is precisely why traders favor the most liquid pairs (tightest spreads) when they want to trade frequently or in large size.

**Example 3: Deriving and checking a cross rate.**
Suppose USD/CHF (US dollar to Swiss franc) is quoted at 0.90, and EUR/USD is quoted at 1.10. To find EUR/CHF: 1 euro buys 1.10 dollars, and each dollar buys 0.90 francs, so 1 euro buys $1.10 \times 0.90 = 0.99$ francs — giving a calculated EUR/CHF cross rate of 0.99. If the market's directly quoted EUR/CHF rate is instead sitting at 1.00, there's a small gap between the calculated cross rate and the quoted rate — a discrepancy that, in real markets, professional arbitrage traders would move quickly to exploit until it closes. *Why this matters on a desk:* this exact cross-checking calculation runs constantly, often automated, at every FX trading desk and bank, precisely to catch these fleeting discrepancies before competitors do.

## Problems

**Problem 1.** USD/JPY is quoted at 148. How many yen would you receive for converting 3,000 US dollars (ignore any spread)?

**Problem 2.** EUR/USD moves from 1.08 to 1.05. Has the euro appreciated or depreciated against the dollar? Explain your reasoning using the base/quote framework from Step 2.

**Problem 3.** A dealer quotes AUD/USD as 0.6500 / 0.6504. Identify which number is the bid and which is the ask, and explain what each one means from the dealer's perspective.

**Problem 4.** Given GBP/USD = 1.25 and USD/CAD = 1.35, calculate the cross rate for GBP/CAD, showing the chain of reasoning from Step 5b.

**Problem 5.** Explain, in your own words, why a currency pair involving two major, heavily-traded economies (like EUR/USD) typically has a much tighter bid-ask spread than a pair involving a small, thinly-traded emerging-market currency. Connect your answer to the concept of liquidity from Lesson 1.

**Problem 6 (challenge).** Suppose the market's directly quoted EUR/JPY rate is 168, but based on EUR/USD = 1.10 and USD/JPY = 150, the calculated cross rate should be 165 (as in the Theory section's Step 5b example). Explain what a triangular arbitrage trader might do to profit from this discrepancy (you don't need exact trade mechanics — describe the logic of the opportunity), and explain why this mismatch would likely not last very long in a liquid, professional market.

## Solutions

**Solution 1.** Yen received = 3,000 × 148 = 444,000 yen.

**Solution 2.** The euro has depreciated against the dollar. In EUR/USD, the euro is the base currency and the quoted number tells you how many dollars one euro buys. Since the quote fell from 1.08 to 1.05, one euro now buys fewer dollars than before, meaning the euro has become less valuable relative to the dollar (depreciated), while the dollar has become more valuable relative to the euro (appreciated).

**Solution 3.** The bid is 0.6500 and the ask is 0.6504 — the bid is always the lower of the two numbers. From the dealer's perspective, 0.6500 is the price (in US dollars) at which the dealer is willing to buy Australian dollars from a client, and 0.6504 is the price at which the dealer is willing to sell Australian dollars to a client. The dealer always buys low (at the bid) and sells high (at the ask), and the 0.0004 gap between them is the dealer's spread, compensating them for facilitating the trade.

**Solution 4.** Following the chain-of-conversion logic: 1 pound buys 1.25 dollars, and each of those dollars buys 1.35 Canadian dollars, so 1 pound buys $1.25 \times 1.35 = 1.6875$ Canadian dollars. The calculated GBP/CAD cross rate is 1.6875.

**Solution 5.** Liquidity refers to how easily an instrument can be bought or sold near its current price without moving that price. EUR/USD, involving two of the world's most-traded currencies backed by large, stable economies, has an enormous number of buyers and sellers active at any given moment, meaning dealers can match trades almost instantly and face very little risk holding a position briefly — so they can afford to quote a very tight spread. A thinly-traded emerging-market currency pair has far fewer active participants, meaning a dealer might have to hold a position longer before finding a matching counterparty, taking on more price risk in the meantime — so dealers charge a wider spread to compensate for that extra risk and effort, exactly as described in Step 3c.

**Solution 6.** A triangular arbitrage trader would exploit the gap by converting through the cheaper calculated path and back through the expensive quoted path to lock in a profit: for example, starting with dollars, converting to euros, then converting those euros directly to yen at the quoted (higher) EUR/JPY rate of 168, effectively getting more yen per euro than the "fair" cross-rate chain (through USD/JPY) would suggest — capturing the 3-yen-per-euro gap as risk-free profit, repeated at scale. This mismatch would not last long in a liquid market because many traders and automated systems are constantly scanning for exactly this kind of discrepancy; as soon as it's spotted, a wave of buying/selling in the mispriced direction pushes the quoted EUR/JPY rate back down toward 165 (increased selling of euros for yen through this route drives the euro's yen price down) until the gap disappears, which is why persistent, easily-exploitable arbitrage opportunities are rare in major, liquid currency pairs.
