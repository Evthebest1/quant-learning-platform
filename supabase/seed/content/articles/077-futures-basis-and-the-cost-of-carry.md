---
title: "Futures Basis and the Cost of Carry"
topic_tag: "derivatives"
---

Pull up the price of a stock index and the price of its futures contract expiring in six months, and they will not match. The gap is called the **basis**. Beginners often read it as a forecast: "futures are higher, so the market expects the index to rise." That is almost always wrong. For most futures, the basis is set by arbitrage, not by opinion, and the formula that pins it down, the cost of carry, is one of the cleanest ideas in finance. Where the formula fails is where the interesting trading happens.

## Step 1: Two ways to own the index in six months

You want to own a stock index in six months. The index is at 5,000 points. You have two choices:

- **Buy it now.** You pay 5,000 today. For six months you give up the interest you could have earned on that cash, but you collect the dividends the stocks pay.
- **Buy the futures.** You agree today to buy at price $F$ in six months. You pay nothing now (beyond a margin deposit that earns interest), so you keep earning interest on your cash, but you receive no dividends.

Both routes leave you owning the same index on the same date. If one were cheaper, everyone would use it and the price gap would close. So the futures price must make the two routes cost the same.

## Step 2: The cost of carry formula

Buying now costs you interest (at rate $r$) and pays you dividends (at yield $q$). The net cost of holding, or "carrying", the index is $r - q$. The futures price must equal the spot price grown at that net rate:

$$
F = S \, e^{(r - q)T}
$$

With $S = 5000$, $r = 5\%$, $q = 2\%$ and $T = 0.5$ years:

$$
F = 5000 \times e^{0.03 \times 0.5} = 5000 \times e^{0.015} \approx 5075.6
$$

The basis is $F - S \approx 75.6$ points. Break it down roughly: six months of interest on 5,000 is about 126.6 points, and six months of dividends is about 50 points. The futures is higher than spot because interest rates exceed the dividend yield, not because anyone expects the market to rally.

If dividends yielded more than interest rates, the futures would trade *below* spot. Same logic, opposite sign.

## Step 3: What happens if the price is wrong

Suppose the futures trades at 5,100 instead of 5,075.6. It is too expensive by about 24.4 points. An arbitrageur does a **cash-and-carry** trade:

1. Borrow money and buy the index basket at 5,000.
2. Sell the futures at 5,100.
3. Hold for six months, collecting dividends and paying interest.
4. At expiry, deliver the basket into the futures (or, for cash-settled contracts, the two positions converge and offset).

The carry costs net out to 75.6 points, the futures locked in a 100 point premium, so the profit is about 24.4 points per contract, with no exposure to where the index goes. If the futures were too cheap, the arbitrageur would do the reverse: short the basket, buy the futures, and lend the cash.

In practice, the arbitrage is not free. Trading hundreds of stocks costs commissions and spread; shorting stocks costs borrow fees; and funding rates differ between institutions. So the futures can drift inside a band around fair value without anyone bothering. Index arbitrage desks live on the edges of that band.

## Step 4: Convergence

As expiry approaches, $T$ shrinks, the carry shrinks, and the basis goes to zero. At expiry, the futures and spot must be the same price. This convergence is not a forecast of anything; it is mechanical. A trader holding a basis trade knows exactly where the basis will end up, which is what makes it trade like a fixed-income instrument rather than a bet on the market.

## Commodities: storage and convenience yield

For commodities, the carry has more ingredients. Holding physical oil or grain costs interest *and* storage (tanks, warehouses, insurance). There are no dividends. So the naive formula becomes

$$
F = S \, e^{(r + u)T}
$$

where $u$ is the storage cost as a yearly rate. With oil at 80, interest at 5% and storage at 3% a year, the one-year futures should be $80 \times e^{0.08} \approx 86.7$.

But in the real market, commodity futures often trade *below* that level, and sometimes below spot. Suppose the one-year contract is at 76. Cash-and-carry says it should be 86.7, and the reverse arbitrage (sell spot oil, buy the futures) would fix it, except you cannot short-sell physical oil you do not have, and those who do have it do not want to sell.

Why not? Because holding the physical commodity has a benefit that financial traders cannot capture: a refinery that runs out of crude has to shut down. Having oil in the tank *now* is worth something. That benefit is called the **convenience yield** $y$, and it enters the formula like a dividend:

$$
F = S \, e^{(r + u - y)T}
$$

Solving for the convenience yield that makes $F = 76$:

$$
y = 0.08 - \ln\!\left(\frac{76}{80}\right) \approx 0.08 + 0.0513 \approx 13.1\%
$$

A high convenience yield signals a tight market: inventories are low and physical supply is scarce. This shape, where futures slope downward, is called **backwardation**. The opposite, futures above spot and rising with maturity, is **contango**, typical when inventories are ample.

## Why the basis matters to traders

- **Index futures traders** watch the basis to see if futures are rich or cheap to fair value. Persistent richness can signal heavy demand for leveraged long exposure or tight funding conditions.
- **Commodity traders** read the curve's shape as a real-time inventory report. A move from contango into backwardation says physical supply is getting tight, often before official inventory data confirms it.
- **Long-only investors in commodity futures** face **roll yield**. To stay invested, they must sell the expiring contract and buy the next one. In backwardation they sell high and buy low, earning a positive roll; in contango they sell low and buy high, bleeding a little each month. Two investors with the same view on the commodity can earn very different returns depending on the curve's shape.
- **Bond futures traders** run a close cousin of this trade, the "basis trade", buying the cheapest bond deliverable into a futures contract and selling the futures. It is low-risk in theory but usually run with heavy leverage, so a sudden rise in funding costs can force many holders to exit at once.

## A reality check on "the futures predicts the price"

In financial futures (indices, currencies, bonds), the futures price is almost entirely determined by spot and carry. It contains no extra forecast. A futures price above spot on a stock index simply reflects that interest rates exceed dividends.

In commodities the story is subtler, because storage is limited and convenience yield moves with supply and demand. Even so, the futures curve is better read as a map of current scarcity and storage economics than as a clean forecast of future spot prices.

## Takeaways

- The basis is futures minus spot, and for financial futures it is pinned by arbitrage to the cost of carry: $F = S e^{(r-q)T}$.
- With the index at 5,000, 5% rates and 2% dividends, the six-month fair futures price is about 5,075.6.
- A mispriced futures invites cash-and-carry arbitrage, limited in practice by trading costs, borrow fees and funding.
- For commodities, storage adds to carry and convenience yield subtracts from it. A high convenience yield means a tight market and a backwardated curve.
- Roll yield from the curve's shape can make or break the returns of anyone holding futures over time.
