---
title: "Merger Arbitrage: Pricing a Deal Spread"
topic_tag: "trader-thinking"
---

Before the open, a large company announces it will buy a smaller one for \$48 per share in cash. Yesterday the target closed at \$40. By 10 am, the target trades at \$46.50. It does not jump all the way to \$48, even though \$48 is exactly what shareholders will receive if the deal closes. That \$1.50 gap, the **deal spread**, is what merger arbitrage traders spend their careers pricing. This article walks through how they think about it.

## Step 1: Why the spread exists

If the deal were certain to close tomorrow, the target would trade at \$48 (minus a sliver for a day's interest). The spread exists for two reasons:

1. **Time.** Deals take months to close: regulatory approvals, shareholder votes, financing. Money tied up for six months must earn a return.
2. **Risk.** Deals break. Regulators block them, financing falls apart, the buyer walks away after bad news. If the deal breaks, the target usually falls back toward where it was before, or lower.

The spread is the market's price for bearing both.

## Step 2: The return if it works

Buy at \$46.50, receive \$48 at closing. The gross return is

$$
\frac{48 - 46.50}{46.50} \approx 3.23\%
$$

If the deal is expected to close in six months, that is roughly 6.5% annualized. An arb compares this to the risk-free rate and to other deals. A 6.5% annualized spread on a deal with very little risk is decent. On a deal with a real chance of being blocked, it may be far too little.

## Step 3: The implied probability

Now the important part: what does the price say about the chance of success? The arb needs a **downside price**: where the target would trade if the deal broke. A first guess is the pre-announcement price of \$40, but it is often lower (the market may have been anticipating a bid) or higher (the announcement revealed that the company is worth buying). Suppose the arb's estimate is \$38.

If $p$ is the probability the deal closes, then, ignoring time value,

$$
46.50 = p \times 48 + (1 - p) \times 38 \quad\Rightarrow\quad p = \frac{46.50 - 38}{48 - 38} = 0.85
$$

The market is pricing an 85% chance of success. The arb's job is to decide whether the true probability is higher or lower than that.

## Step 4: The shape of the bet

Look at the payoff:

- **Deal closes:** gain \$1.50 per share.
- **Deal breaks:** lose \$8.50 per share (from \$46.50 down to \$38), an 18.3% loss.

The reward-to-risk ratio is $1.50 / 8.50 \approx 0.18$. You win small often and lose big occasionally. This is the same shape as selling insurance or selling a put, and merger arb returns do behave a lot like short-put returns. They look smooth for years and then take a large loss when several deals break at once, often in a market crisis when financing dries up.

That shape dictates how an arb PM builds a portfolio:

- **Diversify across many deals** so no single break is catastrophic.
- **Size by downside, not by spread.** A deal with a \$1.50 spread and a \$3 downside deserves more capital than one with a \$1.50 spread and a \$15 downside.
- **Watch correlated risks.** Deals in the same industry facing the same regulator can break together.

## Step 5: What the arb actually researches

The edge in merger arb is not math. The math above takes a minute. The edge is in estimating $p$ and the downside better than the market. That means reading:

- **Regulatory risk.** Do the two companies compete directly? Would the combined company dominate a market? Antitrust review is the most common deal killer.
- **Financing.** Is the buyer paying with cash on hand, or relying on debt that could become unavailable if markets turn?
- **Deal terms.** What conditions let the buyer walk away? Is there a break fee the buyer must pay if the deal fails?
- **Shareholder votes.** Are major holders happy with the price? Might a rival bidder appear?

A rival bid is the arb's upside surprise. If another company offers \$52, the arb's position jumps. Some arbs specifically look for targets that might attract competing offers.

## Step 6: Stock deals and the hedge

Not all deals are cash. In a **stock-for-stock** deal, the target's holders receive shares of the acquirer. Say each target share becomes 0.8 acquirer shares. Now the value the arb receives depends on the acquirer's future price.

The standard trade is to **buy the target and short 0.8 acquirer shares** for each target share. If the deal closes, the target converts to exactly those 0.8 shares, which cover the short. The arb locks in the spread regardless of where the acquirer's stock goes. The remaining risk is almost purely deal risk, which is what the arb wants to be paid for. This hedge is a direct application of the replication logic from the No-Arbitrage and Pricing Logic module.

## Step 7: How other desks see the same deal

**The options trader** notices that the target's implied volatility has collapsed. If the deal is likely to close at \$48, the stock should barely move, so options on it are cheap. But downside puts keep some value, because a deal break is a sudden 18% drop. The volatility skew in a pending-deal stock looks unusual: flat near the deal price, with a fat left tail.

**The market maker** in the target sees two kinds of flow: arbs building positions (uninformed about the deal in any special way) and occasionally someone selling hard on a rumor of regulatory trouble (possibly informed). Quotes widen whenever the rumor mill heats up.

**The macro trader** mostly ignores individual deals, but watches the aggregate: widening spreads across many deals at once signal tightening credit and falling risk appetite.

## Takeaways

- The deal spread pays for time and for the risk the deal breaks.
- Implied probability: $p = (\text{price} - \text{downside}) / (\text{offer} - \text{downside})$; here 85%.
- Merger arb is a small-win, large-loss payoff, like selling insurance; diversify and size by downside.
- The edge is in researching regulatory, financing and deal-term risk, not in the arithmetic.
- In stock deals, short the acquirer at the exchange ratio to isolate deal risk.
