---
title: "Replication: Building One Payoff Out of Another"
order: 3
est_minutes: 25
---

## Theory

You've now seen the Law of One Price (identical payoffs must have identical prices) and arbitrage (the trading mechanism that enforces it). There's one piece missing before you can actually *price* anything new: how do you even find "another thing with the same payoff" to compare against? That's what **replication** is — and it's arguably the single most useful skill you'll build in this entire course, because it's the tool underneath almost every derivatives pricing formula that follows.

**Step 1: the plain-English idea.**

Suppose someone hands you a complicated financial contract you've never seen before and asks, "what's this worth?" You have no textbook price for it. Replication asks a different question instead: "can I build a *portfolio*, out of simple, everyday assets I already know the price of (stocks, bonds, cash), that pays off in *exactly* the same way as this contract, in every single future scenario?" If you can build such a portfolio, then by the Law of One Price, the contract must be worth exactly what that portfolio costs to build — because they have identical payoffs.

This is a genuinely powerful trick: it turns "I don't know how to price this weird new thing" into "I know exactly how to price a portfolio of stocks and bonds," which is a problem you can actually solve.

**Step 2: a simple concrete example before the formal definition.**

Imagine a contract that promises to pay you exactly \$1,050 in one year, no matter what — a completely safe, fixed payment. You don't have a price quote for this specific contract, but you do know that a 1-year government bond paying 5\% interest, bought for 1,000 today, pays back 1,050 in one year (the 1,000 principal plus 50 interest). That government bond has *exactly* the same payoff as the mystery contract: 1,050 in one year, guaranteed. So the mystery contract must also be worth 1,000 today — if it traded for, say, \$980, you'd buy it and short the bond for a locked-in arbitrage profit, exactly as in Lesson 2. We just replicated a payoff (and, in doing so, previewed the entire logic of discounting, which Lessons 6 and 7 build out fully).

**Step 3: the formal statement.**

A **replicating portfolio** for a target asset or contract is a combination of other, simpler traded assets whose combined payoff matches the target's payoff in every possible future state of the world. If a replicating portfolio exists and costs $V_0(\text{portfolio})$ today, then no-arbitrage forces:

$$
V_0(\text{target}) = V_0(\text{portfolio})
$$

This is just the Law of One Price again — replication is the *technique* for finding the "portfolio $B$" side of that equation when it isn't handed to you directly.

**Step 4: what "building blocks" typically go into a replicating portfolio.**

In this course, the building blocks you'll combine are almost always some mix of: a position in the underlying asset itself (for example, shares of stock), a position in a risk-free bond or cash account (borrowing or lending at a known interest rate), and sometimes other simple derivative contracts (like a forward). The art of replication is figuring out *how much* of each building block you need, and whether you need to be long (own it) or short (owe it) each one, so that the combination's payoff matches the target exactly.

**Step 5: walking through the process step by step.**

Let's build a slightly richer example to show the actual mechanics of setting up a replication, since this is a skill you'll use repeatedly (most importantly in Lesson 4, put-call parity).

**Step 5a — write down the target's payoff in every scenario.** Suppose the target is a contract that pays \$200 if a particular stock index is above 4,000 at year-end, and \$0 otherwise. First, just describe this in words: it's an all-or-nothing payment tied to where the index ends up.

**Step 5b — brainstorm which simple assets could combine to produce that same shape.** This particular payoff (a sharp jump between two fixed values depending on a threshold) is actually tricky to replicate exactly using only stock and cash — it typically requires other derivative building blocks, which is why "digital" or "binary" payoffs like this one are usually priced using richer option models later in the course. The point of this step, for now, isn't to solve this particular case, but to notice that *checking whether replication is even possible with your available building blocks* is itself part of the process.

**Step 5c — for payoffs that scale smoothly and predictably (the more common case in this module), match the sensitivity first.** For a payoff that moves in a simple, proportional way with the underlying asset — like "this contract always pays exactly double whatever the stock is worth at year-end" — you match the *amount of exposure* first: here, you'd hold 2 shares of the stock, since 2 shares pays exactly double the stock's value at any future date.

**Step 5d — then match any fixed cash component using a bond position.** If the target payoff is "double the stock's value, plus a fixed \$30," you'd hold 2 shares of stock (to replicate the "double the stock" part) plus a bond position that guarantees exactly \$30 at that future date (to replicate the fixed part). Add the costs of these two pieces today, and that sum is the no-arbitrage price of the target contract.

**Step 5e — verify by checking a few scenarios.** Before trusting a replicating portfolio, plug in a couple of concrete future stock prices and confirm the portfolio's payoff matches the target's payoff in each case. This "checking your work" habit catches most replication mistakes — it's cheap to do and expensive to skip.

**Step 6: why this matters — the "what if you got it backwards" moment.**

If your replicating portfolio's payoff *doesn't* actually match the target's payoff in every scenario — say it matches when the stock goes up but not when it goes down — then the Law of One Price gives you *nothing*. The prices are allowed to differ, because the payoffs differ. A huge amount of the discipline in replication is being ruthlessly honest about whether the match is truly exact in *every* scenario, not just the scenarios you happened to check. This is exactly the same discipline you practiced in Lesson 1 (checking that "identical payoff" really means identical) — replication is where that discipline gets put to work constructively, to build a price rather than just to critique one.

**Step 7: connecting replication forward to what's coming.**

Replication is the technique; the next several lessons are its biggest applications. Put-call parity (Lesson 4) is nothing more than replicating a call option's payoff using a put, the stock, and a bond (or vice versa). Forward pricing via cost of carry (Lesson 5) is replicating a forward contract's payoff by buying the underlying asset today and financing it with borrowed cash. Discounting a future cash flow (Lessons 6–7) is replicating that cash flow using a bond. Every one of these will follow the exact same five-step process you just walked through: describe the target's payoff, find building blocks, match the exposure, match any fixed component, verify, then invoke the Law of One Price to set the price.

**Step 8: on a real trading desk.**

Replication isn't just an academic exercise — it's literally how market-makers manage risk. A trading desk that sells a client a complicated custom derivative doesn't want to just sit there hoping the market moves in its favor; instead, it builds (and continuously adjusts) a replicating portfolio of simpler, liquid instruments that offsets the payoff it just sold. This is called **hedging**, and it's replication used defensively, in real time, rather than just once to compute a fair price. You'll see this idea return, much more fully developed, when the course reaches dynamic hedging and option Greeks — but the core skill is exactly what you practiced here.

## Examples

**Example 1: replicating a simple guaranteed cash payment.**

A contract promises to pay exactly \$500 in six months, with no risk. The 6-month risk-free interest rate is 4\% (annualized), meaning 1 invested risk-free today grows to 1.02 in six months (roughly half of the 4\% annual rate, for a rough approximation). To replicate a guaranteed 500 in six months, you'd invest an amount $X$ today such that $X \times 1.02 = 500$, giving $X = 500 / 1.02 \approx 490.20$.

*Why this matters on a desk:* this is the exact logic of discounting, previewed here through replication, and formalized fully in Lessons 6 and 7. If the contract traded for anything other than about 490.20 today, you could arbitrage it against a risk-free deposit or loan of the same maturity.

**Example 2: replicating a "leveraged" stock payoff.**

A contract pays exactly 3 times the value of one share of stock at year-end, and nothing else (no dividends, no fixed component). If the stock is currently 60, the replicating portfolio is simply 3 shares of the stock, costing $3 \times 60 = 180$ today.

*Why this matters on a desk:* this looks almost too simple to be worth stating, but it's the base case that every more complex replication builds from — always start by matching the coefficient on the underlying asset (here, 3) before worrying about any additional fixed cash flows.

**Example 3: replicating a payoff with both a stock component and a fixed component.**

A contract pays exactly (1 share of stock's value at year-end) $+ 20$, guaranteed, at year-end. The stock is worth 45 today.

![The target contract's payoff line sits exactly on top of the replicating portfolio's payoff, for every possible stock price](/diagrams/stage-2/no-arbitrage-and-pricing-logic/04-replicating-portfolio-match.svg) The risk-free rate lets you lock in 20 in one year by investing $20 / 1.05 \approx 19.05$ today (using a 5% annual risk-free rate as a rough one-year discount factor). The replicating portfolio is: 1 share of stock (cost: 45) plus a risk-free deposit of about 19.05 (which grows to 20 in one year). Total cost today: $45 + 19.05 = 64.05$.

*Why this matters on a desk:* this two-piece structure — one part tracking the underlying asset, one part a fixed cash flow financed at the risk-free rate — is precisely the shape you'll see again in put-call parity, where a call option's payoff gets decomposed into a stock piece and a cash piece.

## Problems

**Problem 1.** A contract guarantees a payment of exactly \$800 in one year with no risk. The 1-year risk-free rate is such that 1 invested today grows to \$1.06 in one year. Construct the replicating portfolio and state the no-arbitrage price of the contract today.

**Problem 2.** A contract pays exactly 4 times the value of a share of stock at year-end, with no other cash flows. The stock trades at 25 today. What is the replicating portfolio, and what is the no-arbitrage price of the contract?

**Problem 3.** A contract pays (2 shares of stock's value at year-end) minus a fixed \$10 (i.e., you owe the 10, it's subtracted from the payoff) at year-end. The stock is worth 30 today, and 1 invested risk-free today grows to \$1.04 in one year. Construct the replicating portfolio (being careful with the sign on the fixed component) and find the no-arbitrage price.

**Problem 4.** Explain, in your own words, why "checking a few scenarios" (Step 5e in the Theory section) is not actually sufficient to *prove* a replicating portfolio is correct, but is still a valuable habit. What would actually be required to prove it in general?

**Problem 5.** A trader proposes replicating a contract that pays the *square* of the stock's year-end value (i.e., if the stock ends at $S_T$, the contract pays $S_T^2$) using some fixed number of shares of stock plus a risk-free bond. Explain why this replication attempt is doomed to fail, using the logic from Step 5b.

**Problem 6 (harder).** A contract pays exactly (3 shares of stock's value at year-end) $+ 50$ at year-end. The stock trades at 40 today, and the 1-year risk-free rate implies $1$ today grows to $1.05$ in one year. (a) Construct the replicating portfolio and compute its cost today. (b) Suppose this contract is actually trading in the market for 195 today. Describe the exact arbitrage trade (long/short legs, immediate cash flow, and why there's no future risk), drawing on the Lesson 2 framework.

## Solutions

**Solution 1.** The replicating portfolio is a risk-free deposit of amount $X$ today such that $X \times 1.06 = 800$. Solving: $X = 800 / 1.06 \approx 754.72$. By the Law of One Price, the no-arbitrage price of the contract today is approximately 754.72, since this deposit produces the exact same guaranteed \$800 payoff in one year.

**Solution 2.** Since the contract pays exactly 4 times the stock's year-end value with nothing else, the replicating portfolio is simply 4 shares of stock. Cost today: $4 \times 25 = 100$. The no-arbitrage price of the contract is 100.

**Solution 3.** The payoff is (2 shares of stock at year-end) minus a fixed \$10 owed. The stock part is replicated with 2 shares of stock, costing $2 \times 30 = 60$ today. The fixed $-10$ part means you need to *owe* $10$ in one year, which you replicate by *borrowing* an amount $Y$ today such that repaying it with interest costs exactly 10 in one year: $Y \times 1.04 = 10$, so $Y = 10/1.04 \approx 9.62$ — meaning you borrow 9.62 today (a cash inflow to you today) and must repay 10 in one year. Total cost of the replicating portfolio today: $60 - 9.62 = 50.38$ (the 60 you spend on stock, minus the 9.62 you receive from borrowing). The no-arbitrage price of the contract is approximately 50.38.

**Solution 4.** Checking a few scenarios only confirms the payoffs match at the specific stock prices you happened to test — it says nothing about what happens at prices you didn't check. Since the underlying asset can end up at effectively any value in a continuous range, there are infinitely many possible scenarios, and a portfolio could match at, say, three tested prices purely by coincidence while diverging elsewhere. To actually *prove* a replication is correct in general, you need an algebraic argument: write the target's payoff as a formula in terms of the future stock price $S_T$ (or whatever the relevant future variable is), write the replicating portfolio's payoff as a formula in the same variable, and show the two formulas are identical for *all* values of $S_T$, not just a few sampled ones.

**Solution 5.** A portfolio of a fixed number of shares of stock, $n$, plus a fixed risk-free bond position of value $Y$ (growing at some fixed rate), produces a payoff at year-end of the form $n \times S_T + (\text{fixed cash amount})$ — this is always a *straight line* (a linear function) in $S_T$. The target payoff, $S_T^2$, is a *curve* (specifically a parabola), not a straight line — for example, doubling $S_T$ more than doubles $S_T^2$, which no combination of a fixed number of shares plus a fixed bond amount can reproduce, since that combination always scales in direct proportion to $S_T$ plus a constant.

![A parabola ($S_T^2$) and the best-fitting straight line only touch at one point, diverging everywhere else](/diagrams/stage-2/no-arbitrage-and-pricing-logic/05-straight-line-vs-curve.svg)

Because a straight line can never exactly match a curve at every possible point, this replication is mathematically impossible with only stock and a risk-free bond; it would require a richer set of building blocks (in later parts of the course, this is exactly the kind of payoff that motivates using options, since options can create these curved payoff shapes).

**Solution 6.** **(a)** The stock component (3 shares) costs $3 \times 40 = 120$ today. The fixed $50$ component requires a risk-free deposit of $Z$ today such that $Z \times 1.05 = 50$, giving $Z = 50/1.05 \approx 47.62$. Total replicating portfolio cost: $120 + 47.62 = 167.62$. This is the no-arbitrage price of the contract. **(b)** The contract is trading at 195, which is more expensive than the replicating portfolio's cost of 167.62 — so the contract is overpriced relative to its replication. The arbitrage: sell (short) the contract for 195 today, and simultaneously buy the replicating portfolio (3 shares of stock plus the 47.62 risk-free deposit) for 167.62. Net cash today: $195 - 167.62 = 27.38$, pocketed immediately. At year-end, the replicating portfolio pays out exactly (3 shares' value $+ 50$), which is exactly what you owe on the short contract position, so the two obligations cancel out perfectly with no future cash flow needed — leaving the 27.38 collected today as risk-free profit, regardless of where the stock price ends up.
