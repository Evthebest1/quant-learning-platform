---
title: "What Actually Moves Currency Markets"
topic_tag: "markets"
---

The foreign exchange market is the largest financial market in the world by daily turnover, yet it is the one most beginners understand least. There is no central exchange, no closing auction, and no single price. A currency has no earnings or dividends to anchor its value. So what actually moves the price of euros in dollars, or yen in pounds? The honest answer is a mix of interest rates, trade and capital flows, central bank policy, and risk appetite, with a lot of noise on top. This article lays out the main drivers and the structure of the market itself.

## How the FX market is built

FX trades **over the counter**. There is no one exchange. Instead:

- Large banks act as dealers, quoting prices to clients and to each other.
- Electronic platforms aggregate quotes from many dealers, and interdealer platforms let banks trade with each other.
- Non-bank market makers now provide a large share of liquidity in the most traded pairs.
- Clients range from multinational companies paying suppliers to asset managers hedging foreign holdings to central banks managing reserves.

The market runs around the clock during the week, passing from Asian to European to American trading hours. Liquidity peaks when London and New York overlap. Currencies are quoted in pairs: EUR/USD = 1.1000 means one euro costs 1.10 US dollars. The first currency is the base, the second the quote.

Because trading is spread across many venues, there is no official "price" at any moment. Benchmark rates, such as widely used daily fixings computed from trades in a short window, fill that gap for funds that need a reference.

## Driver 1: interest rates

The single most important fundamental driver of currencies is **interest rate differentials**. If you can earn 5% a year holding dollars and 3% holding euros, all else equal, investors prefer dollars. That demand tends to support the dollar.

But there is a subtlety that trips up almost everyone at first: **covered interest parity**. The forward exchange rate adjusts to cancel the interest difference, otherwise there would be a riskless arbitrage. With hypothetical numbers: spot EUR/USD is 1.1000, the one-year dollar rate is 5%, and the one-year euro rate is 3%. The one-year forward rate must be:

$$F = 1.1000 \times \frac{1.05}{1.03} \approx 1.1214$$

The euro trades at a higher price in the forward market. Why? If you convert euros to dollars today, earn the higher dollar rate, and convert back at the forward, you must end up with the same amount as simply holding euros at the lower rate. The forward "gives back" the extra interest. This relationship holds very tightly in normal markets, because banks arbitrage deviations.

What parity does not tell you is where the *spot* rate will be in a year. The forward is not a forecast. Empirically, high-interest-rate currencies have, on average over long periods, not depreciated as much as the forward implied. That gap is the basis of the **carry trade**: borrow in a low-rate currency, invest in a high-rate one, and collect the difference. It tends to earn small, steady returns punctuated by sharp losses when risk appetite collapses and investors rush back into funding currencies. Carry is a classic example of being paid to bear crash risk.

## Driver 2: central banks and expectations

Since rate differentials matter so much, the institutions that set rates matter even more. Currencies react not just to rate changes but to **changes in expected future rates**. If markets expect a central bank to cut rates twice this year and it signals three cuts, the currency tends to weaken on the news, even though no cut has happened yet.

This is why FX traders parse central bank statements word by word, and why scheduled releases like inflation and employment data, which shape rate expectations, produce some of the largest short-term moves. The currency is effectively a claim on the future path of a country's monetary policy.

Central banks can also intervene directly, buying or selling their own currency to push it in a direction. Some countries manage their exchange rate tightly or peg it to another currency; others let it float freely. A pegged currency behaves nothing like a floating one: calm for long stretches, then capable of an abrupt jump if the peg breaks.

## Driver 3: flows

Currencies are also moved by **flows**: actual money that must cross borders.

- **Trade flows**: an exporter selling goods abroad receives foreign currency and converts it home, supporting the home currency.
- **Investment flows**: foreign investors buying a country's stocks or bonds must first buy its currency.
- **Hedging flows**: a fund holding foreign assets may sell the foreign currency forward to hedge; changes in hedge ratios create large flows.
- **Mechanical flows**: month-end portfolio rebalancing, dividend repatriation, and benchmark fixings generate predictable, price-insensitive demand at specific times.

Flows are often more important than fundamentals over days and weeks. A currency can be "fundamentally" strong and still fall for a month because a large group of investors is repatriating money.

## Driver 4: risk appetite

Some currencies behave as **safe havens** and tend to strengthen when global markets panic. Others, typically those of commodity exporters or high-yielding economies, tend to weaken in a crisis. A major reason is the carry trade: in calm times investors borrow cheap safe-haven currencies to fund higher-yielding positions; when fear rises, they unwind, buying back the funding currency. That is why a risk-off episode can produce currency moves that seem to contradict the local economic news.

## Why FX is hard to forecast

Economists have a famous, humbling result: over short to medium horizons, simple structural models of exchange rates struggle to beat a random walk forecast. Currencies respond to so many interacting forces that the daily moves look close to unpredictable.

For a quant, the tractable parts of FX tend to be:

- **Risk premia**, like carry and trend-following across many currency pairs, harvested systematically with careful risk control.
- **Flow-driven effects** around fixings and month-ends.
- **Execution and market making**, where the edge comes from pricing and risk management, not direction.

The FX-related lessons in the platform's instruments and pricing modules cover forwards and interest parity in more detail.

## Takeaways

- FX is an over-the-counter, 24-hour, dealer-and-platform market with no single official price.
- Interest rate differentials are the main fundamental driver; forwards adjust via covered interest parity so there is no free arbitrage.
- The forward is not a forecast; the carry trade earns the rate difference but carries crash risk.
- Currencies react to changes in expected central bank policy, often more than to actual policy moves.
- Trade, investment, hedging, and mechanical flows can dominate fundamentals over days and weeks.
- Safe-haven and high-yield currencies behave very differently when risk appetite shifts.
