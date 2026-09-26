---
title: "Forwards and Futures: Locking In a Price"
order: 6
est_minutes: 30
---

## Theory

Everything up to this lesson has been a cash instrument — something you buy or sell for its price today, right now. This lesson introduces the first true derivative from Lesson 1's map: a contract whose entire value is built around a price that hasn't happened yet.

### Step 1: The core idea — agreeing on a price today, for a trade that happens later

Imagine a bakery that needs 1,000 kilograms of wheat flour in three months and is worried flour prices might rise before then. The bakery calls a flour supplier and says: "Let's agree right now — in three months, I will buy 1,000 kilograms of flour from you at exactly 0.50 per kilogram, no matter what the market price is then." Both sides sign this agreement today. Nothing changes hands today — no flour, no money — but both sides are now locked into a trade that will happen on a specific future date, at a price fixed today.

This is the entire idea behind a **forward contract**: a private agreement between two parties to buy or sell a specific asset, in a specific quantity, at a specific price (called the **forward price**), on a specific future date (called the **delivery date** or **maturity**). The party who agrees to *buy* the asset in the future is said to hold the **long** position; the party who agrees to *sell* it is said to hold the **short** position.

![Long and short forward payoff lines: both run straight through zero at the forward price, with unlimited gain or loss on either side](/diagrams/stage-2/the-instrument-map/09-forward-payoff-symmetric.svg)

Notice the shape: a straight line through the forward price, in both directions, with no cap either way — that symmetry is what "obligation, not choice" looks like on a chart, and it's the first thing that changes once options enter the picture in Lesson 7.

**Why this matters before going further:** notice that unlike every instrument so far, no money or asset changes hands when the contract is signed. The entire value of a forward contract exists purely as a *promise about the future* — which is exactly why it's a derivative (Lesson 1, Step 2): its value is derived from the future price of the underlying flour, not from any flour actually changing hands today.

### Step 2: Why anyone would want this — the two motivations

**Step 2a — hedging (managing existing risk).** The bakery in our example already has real exposure to flour prices, because it needs flour to run its business (recall Lesson 5's Step 3b — this is exactly the kind of physical-business risk that financial contracts are used to manage). By locking in a price now, the bakery removes the uncertainty about what it will pay in three months — even if flour prices spike, the bakery still pays exactly 0.50/kg as agreed. This is **hedging**: using a derivative to reduce or eliminate an existing risk you're already exposed to.

**Step 2b — speculation (creating new risk on purpose).** A trader with no connection to baking at all could also enter this exact same kind of contract, betting purely that flour prices will rise above 0.50/kg by the delivery date — if they're right, they can buy flour at the agreed 0.50/kg and immediately resell it at the higher market price, pocketing the difference (or, in practice, the contract is usually settled financially rather than through actually taking delivery — more on this in Step 5). This is **speculation**: taking on new price risk on purpose, in pursuit of profit, with no underlying business need being protected.

**What would go wrong if you confused these two motivations?** A hedger who accidentally speculates (taking on new risk instead of reducing existing risk) can find their business now exposed to price swings it never needed to face. This distinction — are you removing a risk you already have, or adding a new one — is one of the most important lenses professional traders use to understand *why* any given market participant is doing a trade, and we'll return to it constantly through the rest of this module.

### Step 3: Futures — the same core idea, standardized and made safe

A **futures contract** has the exact same basic structure as a forward (an agreement to buy/sell a specific asset at a specific price on a specific future date), but with three crucial differences that make it dramatically safer and easier to trade with strangers, echoing the standardization theme from Lesson 1.

**Step 3a — standardized terms, traded on an exchange.** A forward is a private, customized deal — the bakery and flour supplier can agree to any quantity, any date, any price they want. A futures contract instead has fixed, standardized terms set by an exchange (a specific quantity per contract, specific delivery months, specific quality grades for the underlying) and trades on that exchange, exactly like the exchange-traded instruments from Lesson 1, Step 5.

**Step 3b — a clearinghouse removes counterparty risk.** Recall from Lesson 1 that OTC (private) contracts carry counterparty risk — the chance the other side fails to pay. With futures, a **clearinghouse** sits between every buyer and every seller, guaranteeing both sides of every trade. If your original counterparty defaults, the clearinghouse still ensures you get paid what you're owed. This is precisely why futures are dramatically safer than private forwards, even though the underlying economic idea (locking in a future price) is identical.

**Step 3c — daily mark-to-market and margin.** This is the piece that most surprises beginners, so let's go slowly. With a forward contract, no money changes hands until the final delivery date — all gains and losses are settled at once, at the very end. A futures contract instead settles gains and losses *every single day* while the contract is open, a process called **marking to market**. Here's how it works, step by step:

- **Step 3c-i:** each day, the exchange calculates the day's change in the futures price.
- **Step 3c-ii:** if the price moved in your favor, that day's gain is credited in cash directly to your account.
- **Step 3c-iii:** if the price moved against you, that day's loss is debited from your account in cash.
- **Step 3c-iv:** to make sure you can cover potential losses, you're required to keep a deposit called **margin** in your account — a good-faith deposit, not a down payment on the full contract value, that gets adjusted daily to absorb these gains and losses.

![Margin account balance stepping from 5,000 to 5,020 on a gain day, then down to 4,990 on a loss day](/diagrams/stage-2/the-instrument-map/10-margin-mark-to-market.svg)

**Why this matters — what would go wrong without it?** Daily settlement prevents losses from silently piling up unnoticed over months, only to be discovered as one enormous, potentially unpayable bill at the very end. By settling in cash every day, the exchange makes sure that if a trader can't cover their losses, that gets discovered (and the position gets closed out) almost immediately, rather than at the worst possible moment — the final delivery date, when the stakes are highest.

### Step 4: Pricing a forward — the cost-of-carry intuition

**Step 4a — building the intuition first.** Suppose an asset costs 100 today and doesn't pay any dividend or interest. If you wanted to own that asset one year from now, you have two equivalent choices: (1) wait a year and buy it then, or (2) buy it today with borrowed money, and pay back the loan (with interest) in a year. Because these two paths must cost the same in a well-functioning market (otherwise everyone would just take the cheaper path, which would quickly push prices back into line), the fair forward price today must equal the spot price plus the cost of financing that purchase for a year.

**Step 4b — the formal statement.** If $S_0$ is today's spot price and $r$ is the annual interest rate (expressed as a decimal, like 0.04 for four percent), the fair forward price for delivery in one year is approximately:

$$F_0 = S_0 (1 + r)$$

For an asset priced at 100 with a 4 percent interest rate, the fair one-year forward price is $F_0 = 100 \times (1 + 0.04) = 104$.

**Step 4c — adding storage costs, connecting back to Lesson 5.** For a physical commodity with storage costs (recall Lesson 5, Step 4), those costs add to the forward price, because whoever holds the physical asset until delivery has to pay for storing it, and the forward price must compensate for that. Using $u$ as the storage cost (as a decimal fraction of the spot price), the formula extends naturally to $F_0 = S_0(1 + r + u)$. You don't need to memorize every variant — just hold onto the core intuition: the forward price is the spot price adjusted for the cost of "carrying" the asset forward in time.

### Step 5: How these contracts actually end — delivery vs. cash settlement vs. closing out early

**Step 5a — physical delivery.** Some contracts genuinely end with the underlying asset changing hands on the delivery date, exactly as agreed. This is common for commodities used by real producers and consumers (recall Lesson 5).

**Step 5b — cash settlement.** Many contracts, especially those on things that are impractical to physically deliver (a stock market index, for example — you can't "deliver" an index), settle purely in cash: whoever is on the losing side of the final price move simply pays the difference to whoever is on the winning side, with no physical asset ever moving.

**Step 5c — closing out early (by far the most common outcome for futures).** In practice, the vast majority of futures traders never intend to make or take delivery at all — they simply enter an opposite, offsetting trade before the delivery date arrives (a trader who is long one contract sells an identical contract to exit the position), locking in whatever cash gain or loss has accumulated so far and walking away entirely before delivery becomes relevant. This is why, in Lesson 5's Example 2, we flagged delivery-date risk as something traders must actively manage — closing out early is a deliberate action, not something that happens automatically.

## Examples

**Example 1: A hedger locking in a sale price.**
A wheat farmer expects to harvest 10,000 bushels in four months and is worried prices might fall before then. Today's spot price for wheat is 6.00 per bushel. The farmer enters a forward contract to sell 10,000 bushels at a forward price of 6.20 per bushel in four months (the forward price is slightly above spot here to reflect the cost-of-carry style adjustments from Step 4, plus market expectations). Four months later, if the market price has fallen to 5.50, the farmer is still guaranteed to sell at 6.20 as agreed — protected from the price drop. If instead the market price had risen to 7.00, the farmer would still only receive 6.20 — giving up the extra upside in exchange for the earlier protection. *Why this matters on a desk:* this trade-off — protection against the downside in exchange for giving up potential upside — is the fundamental cost of hedging, and it's a decision every risk manager has to make deliberately, not something to be surprised by later.

**Example 2: Margin and daily mark-to-market in action.**
A speculator buys one futures contract (long position) on an index, with the futures price at 4,000 and a required margin deposit of 5,000 (for simplicity, assume each index point is worth 1 unit of cash). On day one, the futures price rises to 4,020 — a 20-point gain, credited in cash, bringing the balance to 5,020 as shown in the diagram above. On day two, the price falls to 3,990 — a 30-point loss debited from the account, bringing the balance down to 4,990. This daily crediting and debiting continues every single trading day the position stays open, regardless of whether the trader ever plans to hold to the contract's final delivery date. *Why this matters on a desk:* this is why futures traders watch their account balance daily, not just at the end — margin calls (demands for more cash if the balance falls too low) can happen at any time, and a trader who ignores this can be forced to close a position at the worst possible moment.

**Example 3: Computing a fair forward price.**
A financial asset (paying no dividends) trades at a spot price of 200 today. The annual interest rate is 3 percent. Using the formula from Step 4b, the fair one-year forward price is $F_0 = 200 \times (1 + 0.03) = 206$. If a dealer instead quoted a one-year forward at 215 — well above this fair value — an arbitrage trader could, in principle, borrow money to buy the asset today at 200, simultaneously sell a forward contract at the inflated 215, and lock in a profit larger than the financing cost, since they'd be effectively "selling forward" for more than the true cost-of-carry justifies. *Why this matters on a desk:* this is the same self-correcting mechanism from Lesson 4's triangular arbitrage example (Lesson 4, Step 5b) showing up again — mispriced forward contracts attract arbitrage trading that pushes prices back toward their fair, cost-of-carry-implied value.

## Problems

**Problem 1.** Explain the key difference between the long position and the short position in a forward contract, using the bakery/flour-supplier example from Step 1.

**Problem 2.** A furniture manufacturer needs a large amount of lumber in six months and enters a forward contract to buy it at a fixed price today. A separate trader, with no furniture business at all, enters an identical forward contract on lumber purely betting that prices will rise. Identify which party is hedging and which is speculating, and explain the difference in their underlying motivation.

**Problem 3.** List the three main differences between a forward contract and a futures contract, as described in Step 3, and briefly explain why each difference makes futures generally safer or easier to trade with strangers.

**Problem 4.** A trader holds a long futures position with a required margin of 8,000. On day one, the futures price change results in a 500 loss. On day two, it results in a 1,200 gain. Calculate the trader's margin account balance after each day, starting from the initial 8,000 deposit.

**Problem 5.** An asset trades at a spot price of 150 today, with no dividends, and the annual interest rate is 5 percent. Using the formula from Step 4b, calculate the fair one-year forward price. Then explain, in words, why a forward price significantly below this fair value would attract arbitrage trading.

**Problem 6 (challenge).** A commodity trades at a spot price of 80 per unit. The annual interest rate is 4 percent, and the annual storage cost is estimated at 2 percent of the spot price. Using the extended formula from Step 4c ($F_0 = S_0(1 + r + u)$), calculate the fair one-year forward price. Then explain why ignoring the storage cost term ($u$) would cause you to underestimate the fair forward price for a physical commodity compared to a financial asset with the same spot price and interest rate.

## Solutions

**Solution 1.** The long position is the party who agrees to *buy* the asset in the future — in the example, the bakery, which commits to buying 1,000 kg of flour at 0.50/kg in three months. The short position is the party who agrees to *sell* the asset in the future — the flour supplier, who commits to delivering that flour at the agreed price. The long position benefits if the market price rises above the agreed price (they're buying cheaper than the market), while the short position benefits if the market price falls below the agreed price (they're selling for more than the market would otherwise offer).

**Solution 2.** The furniture manufacturer is hedging: they have a genuine, pre-existing business need for lumber, and locking in a price today removes the uncertainty of what they'll pay when they actually need to buy it — this is reducing an existing risk. The separate trader is speculating: they have no actual need for lumber and no pre-existing exposure to its price; they are deliberately taking on new price risk purely in pursuit of a potential profit if their prediction about rising prices turns out correct. The instrument is identical in both cases — the difference lies entirely in the participant's underlying motivation and whether they had pre-existing exposure to hedge.

**Solution 3.** (1) Standardized terms traded on an exchange, versus a forward's fully customized private terms — this makes futures easier to trade with strangers because everyone is trading the exact same, well-understood contract, rather than needing to negotiate unique terms each time. (2) A clearinghouse guarantees both sides of every futures trade, removing counterparty risk, whereas a forward's counterparty risk is borne directly and privately by the two parties involved — this makes futures safer because a trader doesn't need to personally assess and trust the creditworthiness of whoever is on the other side of their trade. (3) Daily mark-to-market and margin requirements settle gains and losses every day in futures, rather than only at the final delivery date as with a forward — this makes futures safer because losses are caught and addressed quickly, in small daily amounts, rather than being allowed to silently accumulate into one large, potentially unpayable amount by the contract's end.

**Solution 4.** Starting balance: 8,000. After day one's 500 loss: 8,000 − 500 = 7,500. After day two's 1,200 gain: 7,500 + 1,200 = 8,700. Each day's gain or loss is settled in cash immediately into or out of the margin account, exactly as described in Step 3c.

**Solution 5.** Fair one-year forward price: $F_0 = 150 \times (1 + 0.05) = 157.50$. A forward price significantly below this fair value (say, quoted at 145) would attract arbitrage trading because a trader could sell the asset short today at the spot price of 150 (or simply not need to own it), invest the proceeds at the 5 percent interest rate, and simultaneously agree to buy it back later via the underpriced forward contract at only 145 — locking in a risk-free profit larger than what the fair-pricing relationship would allow. This buying pressure on the underpriced forward (and the corresponding actions in the spot market) would push the forward price back up toward its fair value of 157.50, just as with the mispriced forward in Example 3.

**Solution 6.** Fair one-year forward price: $F_0 = 80 \times (1 + 0.04 + 0.02) = 80 \times 1.06 = 84.80$. Ignoring the storage cost term would give a forward price of only $80 \times (1 + 0.04) = 83.20$ — underestimating the true fair forward price by 1.60 per unit. This happens because a physical commodity requires real, ongoing costs to hold until the delivery date (as established in Lesson 5, Step 4), and the forward price must compensate whoever holds and stores the physical good for those extra costs on top of the pure financing cost; a financial asset with no storage requirement only needs to account for the financing cost, which is why the two formulas differ by exactly the storage term $u$.
