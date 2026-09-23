---
title: "Commodities and Physical vs. Financial Exposure"
order: 5
est_minutes: 24
---

## Theory

Every instrument we've covered so far — stocks, bonds, currencies — is, in some sense, already "financial" by nature: a share of stock has never been a physical object you could hold. Commodities break that pattern, and that break is exactly what makes this lesson worth its own careful treatment.

### Step 1: What makes something a commodity

A **commodity** is a basic physical good that is largely interchangeable regardless of who produced it — a barrel of crude oil from one producer is (for trading purposes) treated as equivalent to a barrel from another producer, as long as it meets the same quality specification. This interchangeability is called **fungibility**, and it's what allows commodities to be standardized and traded the way financial instruments are, even though they're physical goods you could, in principle, touch, store, and transport.

Commodities are usually grouped into a few broad categories, which is worth knowing simply so the vocabulary doesn't trip you up later: **energy** (crude oil, natural gas), **metals** (gold, silver, copper), and **agriculture** (wheat, corn, coffee, cattle). Gold and silver get an extra label sometimes — "precious metals" — because they're also held as stores of value, not just industrial inputs.

**Why this matters before going further:** a share of Apple stock represents a claim on a company that itself is a legal, financial construction. A barrel of oil is a barrel of oil — it exists in the physical world whether or not any financial market exists at all. This means commodity prices are anchored, at least partly, to real-world physical forces (how much was actually produced, how much is actually being consumed, how full the storage tanks physically are) in a way that a stock price never fully is.

### Step 2: Two totally different ways to gain "exposure" to a commodity

Here's the central idea of this whole lesson, so let's build it in careful steps. Suppose you want to profit from an expectation that oil prices will rise. There are two fundamentally different ways to do this, and confusing them is a classic and costly beginner mistake.

**Step 2a — physical exposure.** You could actually buy real, physical oil — arrange for barrels to be pumped, stored in a tank, and later sold. This is **physical exposure**: you own the actual underlying good. This requires you to solve real physical problems: where do you store it, who insures it against spills or theft, how do you transport it, and what does storage cost you every single day you hold it (this ongoing cost is called the **carrying cost**, or **cost of carry**).

**Step 2b — financial exposure.** Alternatively, you could buy a financial instrument whose value is tied to the price of oil — for example, a futures contract on oil (which we'll cover in full in Lesson 6) or shares in a fund that tracks oil prices. This is **financial exposure**: you never touch a barrel of oil, never arrange storage, never worry about spills. Your gain or loss is calculated purely from the change in oil's price, settled in cash.

**What would go wrong if you mixed these up?** This is not a hypothetical warning — it happens. A beginner who buys a futures contract without understanding it can, in some cases, technically be obligated to take delivery of the physical underlying commodity if they hold the contract to its final settlement date (we'll cover this precisely in Lesson 6). Imagine buying what you thought was a simple financial bet on oil prices, only to discover you're contractually on the hook to accept 1,000 barrels of actual crude oil delivered to a specified location. This is a real risk professional traders manage carefully, and it's exactly why understanding the physical-vs-financial distinction matters from day one, not as an afterthought.

### Step 3: Why almost all trading activity is financial, not physical

**Step 3a — the practical reality.** The vast majority of commodity trading volume in modern markets is financial exposure, not physical. Pension funds, hedge funds, and retail traders speculating on or hedging against commodity price moves almost never want to actually handle barrels of oil or bushels of wheat — they want the price exposure without the physical hassle.

**Step 3b — who actually deals in the physical goods.** The physical side of the market is dominated by producers (oil companies, mining companies, farms) and consumers (airlines that need jet fuel, food companies that need wheat, manufacturers that need copper) — participants who either produce or genuinely need to use the physical good in their business. These players often use financial instruments too, but for a different purpose: managing risk (called **hedging**, which will get its own deeper treatment once you've learned forwards and futures in Lesson 6) rather than pure speculation.

**Step 3c — a useful mental model.** Think of the commodity market as having two layers stacked on top of each other: a physical layer (real oil, real wheat, real trucks and storage tanks) where actual goods change hands between producers and consumers, and a much larger financial layer built on top of it, where financial instruments referencing those same goods trade far more frequently, among participants who mostly never touch the physical good at all. The financial layer takes its cues from the physical layer (a real supply disruption at an oil field will move financial oil prices), but day-to-day trading volume overwhelmingly happens in the financial layer.

### Step 4: Storage cost — the hidden force unique to commodities

**Step 4a — why storage cost matters so much here.** A share of stock costs nothing extra to "hold" — it sits in an electronic account. A bond costs nothing extra to hold either. But physical oil sitting in a tank costs real money every day: rent for the tank, insurance, and sometimes spoilage or evaporation. This ongoing cost is a genuinely unique feature of physical commodities among the instruments in this module.

**Step 4b — the intuitive consequence.** Because storing a physical commodity costs money over time, a contract to buy oil for delivery in the future (rather than today) has to account for that storage cost somehow — the future price needs to compensate whoever is holding and storing the commodity in the meantime. This idea — that the relationship between today's price and a future price depends on storage costs (plus interest rates and other factors) — is the seed of a concept called the **cost-of-carry model**, which becomes central once you study forwards and futures in Lesson 6. For now, simply notice: commodities are the one instrument category in this module where physically holding the thing costs money over time, and that fact ripples into how commodity-linked financial contracts get priced.

### Step 5: Commodities as a distinct source of risk and return

Commodities behave differently from stocks and bonds in ways that matter for how a portfolio is built (a topic for later stages of this course), but it's worth planting the seed here: commodity prices are driven heavily by real-world supply shocks (a drought hitting a wheat harvest, a war disrupting oil supply, a mine closing) and demand shocks (a cold winter increasing natural gas demand, a manufacturing boom increasing copper demand) in ways that are often less connected to the same forces that move stock and bond prices. This is part of why commodities are frequently discussed as a way to diversify — though the details of diversification belong to a later stage, not this lesson.

## Examples

**Example 1: The airline and the fuel price spike.**
"Skyline Airways" needs to buy jet fuel every month to operate its flights — a genuine physical, operational need. If crude oil prices spike sharply, Skyline's fuel costs rise immediately, squeezing its profits. To manage this risk, Skyline might use financial commodity instruments (like the futures contracts we'll study in Lesson 6) to lock in fuel costs in advance, without ever changing how it actually buys and receives physical fuel for its planes — the financial contract and the physical fuel purchase are two separate, parallel activities. *Why this matters on a desk:* this is the clearest possible illustration of hedging — using financial exposure to manage the risk created by a real, physical business need, a theme that will reappear constantly once forwards and futures are introduced.

**Example 2: The retail trader who wanted "gold" but got physical delivery risk.**
Imagine a retail trader who buys a gold futures contract, expecting gold prices to rise, purely as a speculative bet — they have no interest in ever owning actual gold bars. If they don't understand the contract's terms and hold it all the way to its final settlement date, they could, in some contract structures, become obligated to accept physical delivery of gold bars to a specified vault, along with all the logistics and costs that entails. Most retail platforms actually prevent this by automatically closing out positions before delivery, but professional traders on unrestricted accounts must manage this deadline themselves. *Why this matters on a desk:* this is precisely the "what would go wrong if you mixed these up" warning from Step 2b made concrete — professional commodity desks track delivery dates on every physical-settlement contract as carefully as they track the price itself.

**Example 3: Storage cost shaping a real decision.**
A trading firm considers whether to buy physical crude oil today and store it for six months, betting that oil prices will be higher then. Before doing this, the firm must calculate the total carrying cost: tank rental, insurance, and any financing cost for the cash tied up in the oil — say this totals 3 dollars per barrel over six months. If the trader expects oil to rise from 75 to 80 dollars per barrel in that time (a 5 dollar gain), but storage costs 3 dollars per barrel, the real expected profit is only about 2 dollars per barrel — much thinner than the naive "buy low, sell high" story would suggest. *Why this matters on a desk:* this is exactly why professional commodity trading desks think in terms of "storage-adjusted" or "carry-adjusted" returns rather than simply comparing today's price to an expected future price, and it's a direct, concrete preview of the cost-of-carry idea from Step 4b.

## Problems

**Problem 1.** Explain, in your own words, the difference between physical exposure and financial exposure to a commodity, using an example other than oil or gold.

**Problem 2.** A wheat farmer and a hedge fund manager both hold financial contracts referencing the future price of wheat. Explain why each of them might be using the same type of instrument for a fundamentally different purpose, connecting your answer to Step 3b.

**Problem 3.** Why does storing a physical commodity cost money over time, while holding a share of stock or a bond does not? Name at least two specific costs involved in physically storing a commodity.

**Problem 4.** A trader wants to speculate on the price of natural gas but has zero interest in ever handling physical natural gas. Which type of exposure should they seek out, and what specific risk should they be careful to manage if they use a contract with a physical delivery mechanism?

**Problem 5.** Explain why a barrel of crude oil from one producer can be treated as interchangeable with a barrel from a completely different producer, and why this property (fungibility) is necessary for commodities to be traded the way standardized financial instruments are (connect this back to Lesson 1's Step 3).

**Problem 6 (challenge).** A trading firm is deciding whether to buy physical copper today and store it for four months, expecting the price to rise from 4.00 to 4.30 per pound. Storage, insurance, and financing costs are estimated at 0.20 per pound over the four months. Calculate the firm's real expected profit per pound after accounting for carrying costs, and explain why ignoring carrying costs would have made this trade look meaningfully more attractive than it actually is.

## Solutions

**Solution 1.** Physical exposure means actually owning the real, tangible good — for example, buying and storing real bushels of wheat in a grain silo, dealing with real transportation, spoilage risk, and storage costs. Financial exposure means owning a financial instrument whose value is calculated based on the price of wheat, without ever touching or storing any actual wheat — for example, owning a fund or contract that rises and falls in value with the price of wheat, settled entirely in cash. The key difference is that physical exposure comes with real logistical burdens and costs, while financial exposure isolates just the price risk/reward without those burdens.

**Solution 2.** The farmer is likely using the contract to hedge — locking in a price for the wheat they will actually grow and sell, protecting themselves against the risk that prices fall before harvest and hurt their real, physical business. The hedge fund manager is likely using the identical type of contract purely to speculate — placing a bet on which direction wheat prices will move, with no intention of ever growing, buying, or selling physical wheat. This matches Step 3b directly: the same financial instrument can serve two very different purposes (risk management for someone with real physical exposure, versus pure speculation for someone with none) depending entirely on who is holding it and why.

**Solution 3.** Storing a physical commodity costs money because the good is a real, physical object that must be kept somewhere safe over time, unlike a stock or bond, which exist only as electronic or contractual records with no physical footprint. Two specific costs: (1) rental or facility cost for the physical storage space (a tank, warehouse, or silo), and (2) insurance to protect against loss, theft, spoilage, or damage while the good sits in storage. (A third acceptable answer: financing cost, since money is tied up in the stored good instead of earning interest elsewhere.)

**Solution 4.** The trader should seek out financial exposure — for example, a futures contract or another cash-settled instrument tied to natural gas prices — rather than any arrangement involving actual physical natural gas. If they use a contract that includes a physical delivery mechanism, they must carefully manage the contract's settlement/delivery date and close out or roll their position before that date arrives, to avoid becoming contractually obligated to accept physical delivery of natural gas, which they have no ability or desire to actually receive, store, or use.

**Solution 5.** A barrel of crude oil from one producer can be treated as interchangeable with a barrel from another producer because commodities are typically defined and traded against a specific quality standard (for example, a specific grade of crude oil) — as long as both barrels meet that same standard, buyers and sellers don't need to care which specific producer the oil physically came from. This fungibility is necessary for commodities to trade as standardized financial instruments because, as established in Lesson 1 (Step 3), tradability requires specific, agreed-upon terms that any stranger can rely on; if every barrel of oil were a unique, non-interchangeable good (the way a specific piece of art is unique), there would be no way to write a standardized contract that any buyer or seller could trust and trade without personally inspecting that exact barrel.

**Solution 6.** Expected price gain = 4.30 − 4.00 = 0.30 per pound. Real expected profit after carrying costs = 0.30 − 0.20 = 0.10 per pound. Ignoring carrying costs would have made the trade look three times more profitable (0.30 per pound) than it actually is after accounting for the real cost of physically holding the copper (0.10 per pound) — a significant difference that could easily turn a seemingly attractive trade into one that barely clears its costs, or even loses money if the price rise turns out smaller than expected or storage costs run higher than estimated. This is exactly the discipline referenced in Step 4b and Example 3: professional commodity traders always evaluate carry-adjusted returns, not just the raw expected price change.
