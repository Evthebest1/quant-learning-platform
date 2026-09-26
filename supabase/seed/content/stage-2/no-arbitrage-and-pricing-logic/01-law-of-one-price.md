---
title: "The Law of One Price"
order: 1
est_minutes: 25
---

## Theory

Let's start with something almost embarrassingly simple, because everything else in this module — and honestly, most of quantitative finance — is built on top of it.

**Step 1: the plain-English idea.**

Imagine two vending machines standing right next to each other in the same office. Both sell the exact same brand of water bottle, same size, same expiration date — genuinely identical in every way that matters to you. One machine charges 1.00 and the other charges 1.50. What happens? People buy from the 1.00 machine. Nobody with a functioning brain buys from the 1.50 one, because there's zero difference in what they're getting. Given enough time (and if the machines could restock instantly), the 1.50 machine either has to drop its price or it sells nothing forever.

That's it. That's the whole intuition. If two things are *identical* in what they pay you, deliver to you, or expose you to, they should trade at the *same price*. This idea has a name: the **Law of One Price**.

**Step 2: stating it formally.**

Here's the precise version: if two assets (or portfolios of assets) produce *exactly the same future cash flows, in every possible future scenario*, then they must have the same price today. If they don't, we say the market has mispriced one of them relative to the other.

We can write this compactly. Suppose asset $A$ and portfolio $B$ deliver the same payoff $X$ at some future date $T$, no matter what happens between now and then. Then the Law of One Price says:

$$
V_0(A) = V_0(B)
$$

where $V_0(\cdot)$ just means "value today" (today is time 0). Notice this formula isn't claiming anything mysterious — it's just writing "same future payoff $\Rightarrow$ same price today" using symbols instead of words.

**Step 3: why "identical payoff" is the whole ballgame.**

The hardest part of applying this law in practice isn't the logic — it's checking that the payoffs are *truly* identical. Two things can look different on the surface (different names, different markets, different currencies) and still have identical payoffs, in which case the law applies. Or two things can look similar on the surface and have subtly different payoffs (different credit risk, different maturity, a dividend one pays and the other doesn't), in which case the law does *not* apply, and a price difference is not a mispricing — it's compensation for a real difference.

This is the single most common mistake beginners make when they first hear about "mispricings": they see two similar-looking assets trading at different prices and shout "arbitrage!" without checking carefully whether the payoffs are actually the same. We'll spend the next lesson on exactly this trap.

**Step 4: why should the price actually converge, not just "in theory"?**

You might reasonably ask: okay, but *why* would the price actually equalize in a real market? Nobody is forcing it to. Here's the mechanism, in plain terms:

- If asset $A$ is cheaper than portfolio $B$, but they pay the same thing in the future, a trader can buy $A$ and simultaneously sell (or "short," meaning sell something you've borrowed, promising to buy it back later) $B$.
- Buying the cheap thing and selling the expensive thing for the same future payoff locks in a profit *today*, with no future risk, because whatever $A$ pays out later exactly cancels whatever the trader owes on $B$.
- Every trader who notices this wants to do it. Buying pushes $A$'s price up; selling pushes $B$'s price down. This continues until the prices meet.

This buy-cheap/sell-expensive mechanism is called **arbitrage**, and it's the engine that enforces the Law of One Price in real markets. We'll dedicate all of Lesson 2 to arbitrage itself — for now, just remember: the Law of One Price is the *destination*, and arbitrage trading is the *mechanism* that gets prices there.

**Step 5: what would go wrong if you got this backwards?**

Suppose you believed the opposite — that identical payoffs can permanently trade at different prices with no consequence. Then you'd have no reason to trust *any* pricing formula in this entire course, because every single one (put-call parity, forward pricing, discounted cash flow valuation, option pricing models) is derived by constructing two things with identical payoffs and asserting they must have the same value. If that assertion were false, none of these tools would have any claim to being "correct" — they'd just be arbitrary guesses. The Law of One Price is what lets us go from "here's a clever portfolio trick" to "here's a *pricing formula you can trust*."

**Step 6: on a real trading desk.**

Traders use the Law of One Price constantly, usually without saying its name out loud. A few everyday examples of the same underlying logic:

- A stock trades on two different exchanges. If the prices drift apart (accounting for any currency conversion), traders buy on the cheap exchange and sell on the expensive one until they converge.
- An ETF (a basket of stocks packaged into one tradeable security) should trade very close to the value of the stocks it holds. If it doesn't, "authorized participants" step in to create or redeem shares, pulling the ETF price back in line.
- A bond and a portfolio of individual cash flows that replicate that bond's payments should be priced consistently — this is exactly the logic we'll use for discounting in Lessons 6 and 7.

**Step 7: the one big caveat to hold onto.**

In the real world, the Law of One Price holds only *approximately*, and only up to the cost of actually doing the trade — transaction costs, the cost of borrowing to short, and the risk that prices might diverge further before they converge (which can matter if you need to close the position early). In this course, we'll mostly work in an idealized "frictionless market" (no transaction costs, no borrowing constraints, you can buy or sell any amount) because that's what lets us derive clean formulas. Just keep in the back of your mind: the formulas are the *limit* that real markets are pulled toward, not a promise that reality will match them exactly at every second.

That's the foundation. Every other lesson in this module is really just the Law of One Price applied to a specific situation: options and their replicating portfolios, forwards and their cost-of-carry replication, and cash flows priced via discounting.

## Examples

**Example 1: the cross-listed stock.**

A company's stock trades on both the New York exchange and, via a depositary receipt, on a European exchange. Suppose the New York price is \$52.00 and, converting the European price into dollars using the current exchange rate, it comes out to \$51.40. These are claims on the *exact same underlying shares* — same company, same dividend rights, same everything.

![Two prices for the same underlying shares converging toward each other as traders buy the cheap listing and sell the expensive one](/diagrams/stage-2/no-arbitrage-and-pricing-logic/01-price-convergence.svg)

*Why this matters on a desk:* a trader would buy the European listing (cheaper) and sell the New York listing (more expensive) for a risk-free 0.60 per share, before costs. This kind of cross-listing arbitrage is a real, actively-traded strategy — it's one of the cleanest real-world examples of the Law of One Price because the payoffs genuinely are identical (same shares, just held via a different instrument).

**Example 2: two bonds, same issuer, same maturity, one has a slightly different price than expected from its cash flows.**

Suppose a government issues two bonds that mature on the exact same date and pay the exact same coupon rate — they're economically identical, just issued at different times with different bond ID numbers. If one trades at a price implying a 4.10% yield (return) and the other at a price implying 4.05% yield, something is off, since they promise identical cash flows.

*Why this matters on a desk:* bond traders run screens every day precisely to catch situations like this ("relative value" trading). The trade is: buy the cheap one (higher yield = lower price for the same cash flows), sell the rich one, hold until the prices converge (which often happens as other traders notice too), pocket the difference.

**Example 3: a "same payoff, different wrapper" trap.**

A stock is trading at \$100. A separate contract promises to deliver exactly one share of that stock in one year, for free (no payment at delivery), and this contract can be bought today for \$95. Is that a mispricing you can exploit for free money right now?

Not so fast — this contract does *not* have the same payoff as owning the stock today, because owning the stock today also means you'd receive any dividends paid during the year, and you have the stock available for use (e.g., to sell whenever you like) *right now*, not in a year. The Law of One Price only tells you two things must have the same price if their payoffs are truly identical. Here they aren't quite identical, so a raw price gap isn't automatically "free money" — we need to account for the dividends and the time value of money first. (This exact situation — pricing a claim on a future share delivery — is precisely what Lesson 5, forward pricing, works out carefully.)

*Why this matters on a desk:* this is the trap beginners fall into constantly. Before shouting "arbitrage," always ask: are the two payoffs *actually* identical in every scenario, including dividends, timing, and credit risk? If not, a price gap might be completely fair.

## Problems

**Problem 1.** Two savings accounts at two different (but equally safe) banks both let you deposit money and get back the same fixed amount in one year with zero risk of default. Bank A requires a deposit of \$970 today to receive 1,000 in a year. Bank B requires a deposit of 965 today to receive \$1,000 in a year. Do these violate the Law of One Price? If so, describe the trade a rational depositor would make.

**Problem 2.** A single stock trades at \$40.00 on Exchange X. On Exchange Y, a depositary receipt representing exactly one share of the same stock (same dividend rights, same everything) trades for the equivalent of \$40.15 after converting currency. Is this a violation of the Law of One Price? What should happen to these two prices over time if many traders notice the gap?

**Problem 3.** Explain in your own words why "two apartments in the same building, same floor plan, but one costs 20% more" is generally *not* a violation of the Law of One Price, even though the apartments look identical on paper.

**Problem 4.** A company has two classes of shares, Class A and Class B. Both classes receive identical dividends and identical claims on the company's assets — the only difference is that Class A shares carry 10 votes each at shareholder meetings, while Class B shares carry 1 vote each. Class A trades at \$55 and Class B trades at \$50. Does the Law of One Price say this is necessarily a mispricing? Explain.

**Problem 5.** You notice that a 1-year zero-coupon corporate bond from Company Z is priced 2% cheaper than a 1-year zero-coupon government bond with the same face value, despite paying the exact same dollar amount at maturity with no coupons in between. Should you conclude this is a Law-of-One-Price violation you can arbitrage for free? What's missing from the comparison?

**Problem 6 (harder).** Suppose two portfolios, $P$ and $Q$, are guaranteed to produce identical payoffs at time $T$ in every single possible future scenario, and frictionless markets are assumed (no transaction costs, unlimited ability to buy/sell/short). Using the mechanism described in Step 4 of the Theory section, write out in your own words, step by step, exactly what a trader does if $V_0(P) = 100$ and $V_0(Q) = 97$, and explain why this trading activity should force the prices together.

## Solutions

**Solution 1.** Yes, this violates the Law of One Price. Both accounts deliver the exact same payoff — \$1,000 in one year, with zero default risk from either equally-safe bank — so they should cost the same amount today. Since they don't, a rational depositor deposits money in Bank B (get 1,000 for only \$965, a "cheaper" price for the identical future payoff) rather than Bank A. If enough depositors do this, Bank A will need to raise its offered rate (lower the required deposit further, or raise what it pays back) to attract deposits, while Bank B might lower its rate since demand is high — pushing the two back toward consistency.

**Solution 2.** Yes, since the depositary receipt represents the exact same share with the exact same rights, this is a Law-of-One-Price gap. Traders will buy on Exchange X (cheaper, \$40.00) and simultaneously sell the depositary receipt on Exchange Y (more expensive, effectively 40.15), locking in a \$0.15 profit per share before costs. This buying pressure on X and selling pressure on Y should push the prices toward each other until the gap closes (or shrinks to roughly the size of the transaction costs involved in doing this trade).

**Solution 3.** Apartments are not truly identical assets even if the floor plan is the same — the *payoff* here is really "the experience and value of living in that specific unit," and units in the same building can differ in floor level, natural light, noise from the street or the elevator shaft, view, and even superstition around unit numbers. Since the underlying "payoffs" (what living there actually gets you) are not identical, the Law of One Price simply doesn't apply — a price difference reflects a real difference in the good being sold, not a mispricing to exploit.

**Solution 4.** No, this is not automatically a mispricing. The two share classes have identical cash-flow rights (same dividends, same claim on assets) but different *voting* rights, and voting control has real economic value (it affects who can influence company decisions, block a takeover, etc.). Because the payoffs are not identical in every respect — Class A carries extra control rights that Class B doesn't — the Law of One Price doesn't force these prices to be equal. A price premium for Class A is compensation for a genuine additional right, not free money waiting to be arbitraged.

**Solution 5.** No — you should not conclude this is exploitable arbitrage without more investigation. The comparison is missing **credit risk**. A corporate bond from Company Z carries the risk that Company Z could default and fail to pay the promised amount, while a government bond (in a stable, creditworthy country) is treated as effectively default-free. Since the payoffs are not identical in every possible future scenario — one has default risk, the other doesn't — a lower price (equivalently, a higher yield) for the corporate bond is compensation for that extra risk, not a Law-of-One-Price violation. To apply the law correctly here, you'd need to compare bonds with matching credit risk.

**Solution 6.** **Step 1:** the trader buys portfolio $Q$ today for 97, since it's the cheaper of the two portfolios with the identical future payoff. **Step 2:** simultaneously, the trader sells (shorts) portfolio $P$ for 100, receiving 100 in cash today while taking on the obligation to deliver $P$'s payoff at time $T$. **Step 3:** the trader is left with $100 - 97 = 3$ in cash today, pocketed immediately, with no net investment (the cash from selling $P$ more than covers the cost of buying $Q$). **Step 4:** at time $T$, whatever $Q$ pays out is used to exactly cover whatever the trader owes on the short position in $P$, since by assumption $P$ and $Q$ produce identical payoffs in every scenario — so there is no future risk left over. **Step 5:** because many traders can see and act on this same opportunity, everyone tries to buy $Q$ (pushing its price up from 97) and sell $P$ (pushing its price down from 100), and this continues until the prices converge, at which point the free 3-per-unit profit disappears and there's no more incentive to trade.
