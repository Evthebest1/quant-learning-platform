---
title: "How Commodities Differ from Financial Assets"
topic_tag: "markets"
---

A share of stock is a claim on a company's future cash flows. A bond is a claim on scheduled coupon and principal payments. A barrel of oil is a barrel of oil. It pays nothing, it has to be stored somewhere, it can leak, spoil or be stolen, and someone eventually needs to burn it. That physical reality changes almost everything about how commodity markets price, trade and behave. If you bring equity intuition to a commodity futures screen, you will misread it. This article covers the main differences and why they matter to a trader.

## No cash flows, so no "fair value" in the usual sense

For a stock, you can at least try to estimate a fair value: discount the expected future cash flows. Analysts disagree about the inputs, but the framework exists. A commodity has no cash flows to discount. Its price today is set by the balance between physical supply and physical demand, plus the cost of moving that balance through time.

This has two consequences. First, there is no natural long-run upward drift from reinvested earnings. A diversified stock portfolio grows partly because companies retain and reinvest profits. A pile of copper does not grow. Any return from holding commodities has to come from price changes or from the structure of the futures curve, not from the asset "earning" anything.

Second, prices are anchored by production costs and substitutes rather than by valuation models. If a crop's price falls below what it costs most farmers to grow it, planting drops next season and supply tightens. If it rises far enough, farmers plant more, and consumers switch to substitutes. These feedback loops play out over months or years, not seconds.

## Storage and the cost of carry

Because commodities are physical, holding them costs money. There is warehouse rent, insurance, and the financing cost of the cash tied up in inventory. This is called the **cost of carry**, and it links today's spot price to the futures price for later delivery.

The logic is a no-arbitrage argument. Suppose you can either buy a futures contract for delivery in six months, or buy the physical commodity today and store it for six months. Both leave you holding the commodity in six months, so they should cost roughly the same. Ignoring some subtleties:

$$
F \approx S \times (1 + rT) + \text{storage} - \text{convenience yield}
$$

where $S$ is the spot price, $r$ the annual interest rate, $T$ the time in years, and the convenience yield is explained below.

A hypothetical worked example: crude trades at \$80 per barrel spot. The interest rate is 5\% per year, and storage costs \$0.50 per barrel per month. For six months:

- Financing: $80 \times 0.05 \times 0.5 = 2$, so \$2 per barrel.
- Storage: $0.50 \times 6 = 3$, so \$3 per barrel.
- Full-carry futures price: $80 + 2 + 3 = 85$, so \$85.

If the six-month future traded at \$88, a trader could buy spot at \$80, store it, sell the future at \$88, and lock in \$3 of profit. That trade, **cash-and-carry arbitrage**, caps how far futures can rise above spot. Stocks have a version of this too, but equity carry is just financing minus dividends. For commodities, storage costs and physical constraints (is there any tank space left?) dominate.

## Convenience yield: why futures can sit below spot

The full-carry formula says futures should sit above spot. Often they do not. Sometimes the six-month future trades well below spot. Why would anyone hold physical inventory when they could sell it today and buy it back cheaper via futures?

Because inventory has a use value that a paper contract does not. A refinery with crude in its tanks can keep running if a pipeline breaks. A food processor with wheat in its silos can meet orders during a shortage. That benefit of physically having the commodity is called the **convenience yield**. When inventories are low, the convenience yield is high, and it can outweigh financing and storage costs.

Continuing the example: if the six-month future trades at \$83 instead of the full-carry \$85, the implied convenience yield is about \$2 per barrel. The market is telling you that holding physical crude is worth \$2 more than its carrying cost suggests, which usually means supply is tight.

This gives two curve shapes you will see constantly:

- **Contango**: futures above spot, rising with maturity. Typical when inventories are ample and storage is the dominant force.
- **Backwardation**: futures below spot, falling with maturity. Typical when inventories are scarce and the convenience yield is high.

The shape of the curve is information. A steep contango says "the world has too much of this right now." A steep backwardation says "people need it now and will pay up for it." The article on futures roll explains how this shape turns into gains or losses for anyone who holds futures over time.

## Delivery, seasonality and physical constraints

Most financial futures settle in cash. Many commodity futures can end in **physical delivery**: someone actually receives barrels, bushels or tonnes at a specified location. Speculators almost always close or roll their positions before delivery, precisely because they have no warehouse and no use for 1,000 barrels of crude. The contract's delivery terms (grade, location, timing) matter, and near expiry, prices can behave strangely if storage at the delivery point is full or empty.

Commodities also have **seasonality** that financial assets mostly lack. Natural gas demand peaks in winter. Grain supply arrives at harvest. Gasoline demand rises in driving season. So the futures curve is not a smooth line; it can have humps, with winter contracts priced above the months around them. A naive model that assumes each maturity is "the same asset, a bit later" will produce false signals.

Finally, **location and quality** matter. Two stocks of the same company are identical wherever they trade. Two barrels of oil differ by sulphur content and by where they physically sit. Price differences between grades and delivery points (spreads) are a large part of commodity trading.

## Who trades commodities, and why it matters

The participant mix is different. Alongside speculators and investors, commodity markets have large **commercial hedgers**: producers selling future output to lock in a price, and consumers buying future supply to lock in costs. A farmer selling next year's crop forward is not making a forecast; they are reducing risk. That steady hedging demand can create a **risk premium** that speculators earn for taking the other side, similar to an insurance premium.

Supply shocks also behave differently. A company's earnings rarely vanish overnight, but a pipeline outage, a drought or an export ban can remove a slice of physical supply in a day. Because short-term demand for many commodities is inelastic (people still heat their homes), a small supply shock can cause a large price move. That is why commodity returns often show sudden upward spikes, the opposite of the sudden crashes more typical in equities.

## Takeaways

- Commodities pay no cash flows; their prices come from physical supply and demand, anchored by production costs and substitutes.
- Holding a commodity costs money (financing, storage, insurance), and the cost of carry links spot to futures prices.
- Convenience yield, the value of having physical inventory on hand, explains why futures can trade below spot when supplies are tight.
- Contango signals ample supply; backwardation signals scarcity. The curve's shape is information, not noise.
- Delivery terms, seasonality, grade and location make commodity futures much less uniform than financial ones.
- Commercial hedgers and supply shocks give commodities a distinct risk profile, including a tendency toward sharp upward spikes.
