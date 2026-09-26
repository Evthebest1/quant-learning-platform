---
title: "Forward Pricing via Cost of Carry"
order: 5
est_minutes: 25
---

## Theory

Back in Lesson 1, Example 3, we ran into a contract that promised to deliver a share of stock in one year for free (no payment at delivery) and asked whether its price was consistent with the stock's current price. We deferred the answer until we had replication tools. Now we have them — this lesson finishes that thread and derives one of the most-used formulas on any trading desk that touches commodities, currencies, or index futures.

**Step 1: what is a forward contract, precisely?**

A **forward contract** is an agreement made *today* between two parties to buy and sell a specific asset at a specific future date $T$, at a price agreed upon *today* — called the **forward price**, written $F_0$. Critically: no money changes hands today. All the cash flow happens at $T$, when the buyer pays $F_0$ and receives the asset. This is different from just buying the asset outright today, where you pay now and hold the asset now.

Why would anyone use a forward instead of just buying now? A classic reason: an airline knows it will need to buy jet fuel in six months and wants to lock in today's price to avoid the risk of fuel prices spiking, without tying up cash right now to actually buy and store six months' worth of fuel. The forward lets them fix the *price* today while deferring the *cash and physical delivery* to later.

**Step 2: the plain-English intuition for pricing it.**

Here's the key question: what forward price $F_0$ is "fair" — meaning, consistent with no-arbitrage? Think about it this way: there are two different ways to end up owning the asset at time $T$. Way 1: enter a forward today, and pay $F_0$ at time $T$ to receive the asset then. Way 2: buy the asset outright today (paying $S_0$, the current spot price) and just hold onto it until $T$. Both ways leave you owning exactly one unit of the asset at time $T$ — so by the Law of One Price, the *cost*, properly compared on the same time basis, must line up between these two approaches. The forward price $F_0$ must equal exactly what it costs to buy the asset today and finance (carry) it until $T$.

**Step 3: building the replication precisely, step by step.**

**Step 3a — describe the forward's payoff at $T$.** At time $T$, the long side of the forward pays $F_0$ and receives one unit of the asset worth $S_T$ (whatever it turns out to be). The net payoff of holding the forward position is $S_T - F_0$.

**Step 3b — describe an alternative way to get the same payoff at $T$.** Buy one unit of the asset today for $S_0$, using *borrowed* money (so you don't need any cash today), and hold it until $T$. At $T$, you own an asset worth $S_T$, but you owe back the loan plus interest.

**Step 3c — work out exactly how much you owe at $T$.** If the risk-free rate lets $1$ borrowed today grow into $(1+r)$ owed at $T$ (again, we'll formalize this compounding mechanic fully in Lesson 6), then borrowing $S_0$ today means you owe $S_0 \times (1+r)$ at $T$.

**Step 3d — compute the net payoff of this "buy and borrow" strategy.** At $T$: you have the asset (worth $S_T$) and you owe $S_0(1+r)$. Net payoff: $S_T - S_0(1+r)$.

**Step 3e — match the two payoffs.** The forward's payoff was $S_T - F_0$ (Step 3a). The buy-and-borrow strategy's payoff is $S_T - S_0(1+r)$ (Step 3d). Since entering the forward costs nothing today, and the buy-and-borrow strategy also costs nothing today (the loan exactly covers the purchase), the Law of One Price says these two zero-cost strategies must produce the same payoff at $T$ in every scenario — which means:

$$
F_0 = S_0(1+r)
$$

This is the **cost-of-carry** forward pricing formula in its simplest form: the forward price equals the spot price grown forward at the risk-free rate. The name "cost of carry" refers to the cost of financing (and, in the general case below, storing) the asset from today until delivery.

**Step 4: extending to assets with carrying costs or benefits.**

The formula above assumed the asset just sits there costing nothing extra to hold besides financing. Real assets often aren't like that:

- **Storage costs:** physical commodities (oil, wheat, gold) cost money to store and insure. If storing costs an amount with present value $PV(\text{storage})$, holding the asset gets *more* expensive, so the forward price rises to compensate: $F_0 = S_0(1+r) + \text{storage cost carried to } T$.
- **Dividends (for stocks) or a "convenience yield" (for commodities):** if the asset pays you something for holding it (a dividend, or the practical benefit of having physical inventory on hand), holding it is *cheaper* than the bare financing cost, so the forward price falls to compensate. If the present value of expected dividends is $PV(D)$, the formula becomes $F_0 = (S_0 - PV(D))(1+r)$.

The general shape is always the same: **forward price = (cost of buying and holding the asset until $T$, net of any benefits received along the way), expressed in future-dollars at $T$.** Every specific case (stocks with dividends, commodities with storage, currencies with foreign interest rates) is just a variation on plugging in the right cost or benefit.

**Step 5: why this matters — what would go wrong if you ignored it.**

If the market's actual forward price didn't match this formula, you'd have a genuine arbitrage, exploitable using exactly the replication logic above (buy-and-borrow versus forward). This is called a **cash-and-carry arbitrage** when the forward is overpriced (you buy the asset with borrowed money and simultaneously sell the forward), and a **reverse cash-and-carry arbitrage** when the forward is underpriced (you short the asset and simultaneously buy the forward). If you didn't know this formula, you might see a commodity's forward price and assume it reflects the market's "prediction" of future prices — but that's a common and important misconception: the cost-of-carry forward price is a pure financing-and-storage calculation, not a forecast. It holds even if literally nobody in the market has any opinion about where prices are headed.

**Step 6: forwards versus futures — a quick, honest note.**

You'll also hear about **futures contracts**, which are extremely similar to forwards (same basic idea: agree today on a price for delivery later) but are standardized, traded on an exchange, and typically settled daily rather than all at once at $T$ (a mechanic called "marking to market"). The cost-of-carry logic above is the right starting intuition for both, and for most of this course we won't stress the distinction — but be aware that daily settlement introduces a subtlety (interest earned or paid on the daily gains/losses) that can make futures and forward prices diverge slightly in theory, even when they behave almost identically in practice for short maturities.

**Step 7: on a real trading desk.**

Cost-of-carry is the daily bread-and-butter calculation for anyone trading commodities, index futures, or currency forwards. A commodities desk constantly checks whether the quoted futures price for oil three months out is in line with today's spot price, financing costs, and storage costs — deviations (even small ones) get traded immediately by "cash-and-carry" arbitrage desks, which is exactly why real-world forward and futures prices track this formula so closely. On the currency side, the same formula (with the "benefit" being the foreign country's interest rate) is called **covered interest rate parity**, and it's one of the most heavily arbitraged relationships in all of global finance — you'll very rarely see it meaningfully violated for major currencies, precisely because so many well-capitalized desks watch it every second.

## Examples

**Example 1: a simple no-dividend stock forward.**

A non-dividend-paying stock trades at $S_0 = 50$. The 1-year risk-free rate implies $(1+r) = 1.04$. Using the basic formula: $F_0 = S_0(1+r) = 50 \times 1.04 = 52$.

*Why this matters on a desk:* if a market-maker is asked to quote a 1-year forward on this stock, 52 is the number the cost-of-carry formula produces instantly, with no need to forecast the stock's future price at all — it's a pure arbitrage-free calculation from today's spot price and the financing rate.

**Example 2: a forward on a dividend-paying stock.**

A stock trades at $S_0=100$ and is expected to pay a dividend with present value $PV(D) = 2$ before the 1-year forward's delivery date. The 1-year risk-free rate implies $(1+r)=1.05$. Using the dividend-adjusted formula: $F_0 = (S_0 - PV(D))(1+r) = (100-2)\times 1.05 = 98 \times 1.05 = 102.90$.

![Spot price of $100 reduced to $98 by the dividend, then grown by financing to a forward price of \$102.90](/diagrams/stage-2/no-arbitrage-and-pricing-logic/07-cost-of-carry-buildup.svg)

*Why this matters on a desk:* notice the forward price (102.90) is lower than the simple no-dividend calculation would have given ($100\times1.05=105$). This is because whoever holds the forward (rather than the stock itself) misses out on the dividend, so the forward price must be reduced to compensate — an equity derivatives desk gets this wrong constantly if it forgets to account for an upcoming dividend, and it's one of the first things checked when a stock forward or futures price looks "off."

**Example 3: cash-and-carry arbitrage when the forward is mispriced.**

Using the stock from Example 1 ($S_0=50$, $(1+r)=1.04$, fair forward $=52$), suppose the market is actually quoting the 1-year forward at $F_0 = 53$.

*Why this matters on a desk:* since the market forward (53) is more expensive than the fair value (52), a trader executes a cash-and-carry: borrow 50 today, buy the stock with it, and simultaneously sell (go short) the forward at 53. At $T$: deliver the stock into the forward, receiving 53; repay the loan, which has grown to $50\times1.04=52$. Net profit: $53-52=1$, collected at $T$ with zero net investment today and zero price risk in between, since the stock you're holding is exactly offset by your obligation to deliver it at the fixed forward price.

## Problems

**Problem 1.** A non-dividend-paying stock trades at $S_0=80$. The 1-year risk-free rate implies $(1+r)=1.03$. What is the no-arbitrage 1-year forward price?

**Problem 2.** A stock trades at $S_0=120$ and will pay a dividend with present value $PV(D)=3$ before the 1-year forward's delivery. The 1-year risk-free rate implies $(1+r)=1.06$. What is the no-arbitrage 1-year forward price?

**Problem 3.** A commodity trades at $S_0=40$ per unit. Storing it for one year has a present value cost of $PV(\text{storage})=1.50$ per unit (paid effectively today, then carried forward like the rest of the position). The 1-year risk-free rate implies $(1+r)=1.05$. Using the logic from Step 4 (storage costs make holding the asset more expensive, raising the forward price), find the no-arbitrage 1-year forward price. (Hint: add the storage cost to the spot price before applying the financing growth factor, mirroring how a dividend is subtracted before applying growth.)

**Problem 4.** Using the stock from Problem 1 ($S_0=80$, fair forward $=82.40$), suppose the market is quoting the 1-year forward at $F_0=84$. Describe the complete cash-and-carry arbitrage trade (every leg, both today and at $T$) and compute the risk-free profit.

**Problem 5.** Using the same stock as Problem 1, suppose instead the market is quoting the 1-year forward at $F_0=81$ (below the fair value of 82.40). Describe the complete *reverse* cash-and-carry arbitrage trade (you will need to short the stock today and buy the forward) and compute the risk-free profit at $T$.

**Problem 6 (harder).** Explain, using the replication logic from Steps 3a–3e, why it would be *wrong* to price a forward by simply forecasting where you personally expect the stock price to be at time $T$ and using that as $F_0$. Specifically, address what would go wrong (in terms of a concrete arbitrage opportunity) if the market's forward price were set purely by average trader sentiment about the future, and happened to sit above $S_0(1+r)$.

## Solutions

**Solution 1.** $F_0 = S_0(1+r) = 80 \times 1.03 = 82.40$.

**Solution 2.** $F_0 = (S_0 - PV(D))(1+r) = (120-3)\times 1.06 = 117 \times 1.06 = 124.02$.

**Solution 3.** Mirroring the dividend logic but in reverse (storage is a cost, so it's added rather than subtracted): $F_0 = (S_0 + PV(\text{storage}))(1+r) = (40+1.50)\times1.05 = 41.50\times1.05 = 43.575$, or about 43.58 per unit.

**Solution 4.** Fair forward is 82.40; market forward is 84, which is overpriced. Cash-and-carry trade: today, borrow 80 at the risk-free rate and use it to buy one share of stock (net cash today: 0); simultaneously, sell (go short) the forward at 84 (no cash today, per forward contract convention). At $T$: deliver the stock into the forward contract, receiving 84; repay the loan, which has grown to $80\times1.03=82.40$. Net profit at $T$: $84-82.40=1.60$, risk-free, since the stock delivered into the forward exactly satisfies the forward obligation regardless of the stock's actual price at $T$.

**Solution 5.** Fair forward is 82.40; market forward is 81, which is underpriced. Reverse cash-and-carry trade: today, short-sell one share of stock, receiving 80 in cash, and invest that 80 at the risk-free rate (net cash today: 0); simultaneously, buy the forward at 81 (no cash today). At $T$: the risk-free deposit has grown to $80\times1.03=82.40$; use $81$ of that to pay for the stock delivered to you under the forward contract, and use that stock to close out (return) the short position. Net profit at $T$: $82.40-81=1.40$, risk-free, since the forward guarantees you the stock at exactly 81 regardless of where the stock's actual price ends up, and that stock is exactly what's needed to close the short.

**Solution 6.** The replication in Steps 3a–3e never used anyone's forecast or opinion about the future stock price $S_T$ at all — it only used today's observable spot price $S_0$ and today's observable risk-free rate $r$, comparing two zero-cost strategies (enter the forward, versus buy-and-borrow) that produce the same payoff $S_T - (\text{fixed amount})$ in every possible scenario. If the market's forward price were instead set by average sentiment and happened to sit above $S_0(1+r)$ (say, because traders are broadly bullish and want to lock in a higher price), that forward would be overpriced relative to the buy-and-borrow alternative — exactly the situation in Example 3 and Problem 4. A cash-and-carry trader could then buy the asset with borrowed money and sell the forward, locking in a riskless profit regardless of whether the bullish sentiment turns out to be correct or not. This arbitrage activity (selling the "sentiment-driven" expensive forward) would push the forward price back down toward $S_0(1+r)$, which is exactly why sentiment cannot persistently determine the forward price in a market where cash-and-carry trading is possible — the no-arbitrage price wins out over any collective forecast.
