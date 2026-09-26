---
title: "Why No-Arbitrage Is the Foundation of Every Pricing Model"
order: 8
est_minutes: 25
---

## Theory

This closing lesson doesn't introduce a new formula. Instead, it steps back and connects everything from Lessons 1–7 into one coherent picture, and previews why this exact logic keeps reappearing for the rest of your quant-finance education, all the way up to the more advanced option-pricing models later in this course.

**Step 1: recapping the chain of ideas, one link at a time.**

Let's retrace the path so you can see it as a single chain rather than seven separate topics.

- **Link 1 (Lesson 1):** if two things produce identical payoffs, they must have the same price today — the **Law of One Price**. This is the destination every pricing argument in this module aims for.
- **Link 2 (Lesson 2):** the reason the Law of One Price actually holds in real markets is that violations create **arbitrage** — risk-free, costless profit — and traders competing to grab that profit push prices back into line. Arbitrage is the *mechanism*.
- **Link 3 (Lesson 3):** to use the Law of One Price on something new and unfamiliar, you need to find (or construct) another portfolio with an identical payoff — this construction process is **replication**, and it's the *technique*.
- **Links 4–5 (Lessons 4–5):** put-call parity and cost-of-carry forward pricing are simply replication applied to two of the most common derivative contracts in finance — options and forwards — each producing a clean formula you can check any quoted price against.
- **Links 6–7 (Lessons 6–7):** time value of money and present value are what happens when you apply replication to the very simplest possible payoff: a plain future cash payment. A risk-free deposit is the replicating portfolio, and discounting is just the price of that replicating portfolio, computed in reverse.

**Step 2: the one-sentence unification.**

Here's the single idea sitting underneath everything above: **every pricing formula in this module is derived by finding two things with identical future payoffs and asserting, via no-arbitrage, that they must cost the same today.** Discounting, put-call parity, and cost-of-carry aren't three unrelated formulas to memorize — they're the *same argument*, run three times, on three different targets (a cash payment, an option, and a forward contract).

![Law of One Price feeding arbitrage as its enforcement mechanism, replication as the technique, branching into put-call parity, forward pricing, and discounting](/diagrams/stage-2/no-arbitrage-and-pricing-logic/10-unification-map.svg)

**Step 3: why this "one-sentence idea" is worth taking seriously, not just admiring.**

You might think: fine, that's a nice unifying observation, but why does it matter practically? Here's the concrete payoff (pun intended): once you internalize the *pattern* — describe the target payoff, find or build a replicating portfolio with an identical payoff, invoke the Law of One Price, derive the price, and identify the specific arbitrage trade if the market price ever disagrees — you can apply that same five-step pattern to derivative contracts you've *never seen before*. You are not memorizing a list of formulas; you're learning a method that generates the correct formula for a new situation, on the spot, from first principles. That's a fundamentally more durable and valuable skill.

**Step 4: a worked "cold" example — applying the pattern to something new.**

Let's prove Step 3's claim by pricing something this module never explicitly covered: a contract that pays exactly the value of a share of stock at year-end, plus a fixed cash bonus of \$15, minus a fixed 5 "fee" — so a net fixed component of $+10$ — with no dividends on the stock, stock currently at $S_0=70$, and a risk-free rate with $(1+r)=1.04$.

**Step 4a — describe the target payoff.** At year-end, the contract pays $S_T + 10$.

**Step 4b — find a replicating portfolio (Lesson 3's technique).** Hold 1 share of stock (replicates the $S_T$ part) plus a risk-free deposit that grows into exactly $10$ at year-end (replicates the fixed $+10$ part). That deposit requires investing $10/1.04\approx9.62$ today (Lesson 6's discounting tool).

**Step 4c — invoke the Law of One Price (Lesson 1).** The contract must cost exactly what the replicating portfolio costs: $70 + 9.62 = 79.62$ today.

**Step 4d — identify the arbitrage if the market disagrees (Lesson 2's mechanism).** If this contract actually traded at, say, $82$, a trader would sell the contract and buy the replicating portfolio (1 share plus the $9.62$ deposit), pocketing $82-79.62=2.38$ today risk-free, with the portfolio's payout at year-end exactly covering the short contract obligation regardless of where the stock ends up.

Notice: nothing in Step 4 required a "new formula" — it's the exact five-step pattern from Step 3, and it correctly priced a contract this module never named. That's the entire point of building the general method instead of memorizing outputs.

**Step 5: no-arbitrage as the shared foundation under every model you'll meet later.**

As this course progresses into genuinely richer territory — option pricing models that handle payoffs no simple stock-and-bond portfolio can replicate exactly (recall Lesson 3, Problem 5's $S_T^2$ payoff, which a straight-line stock-and-bond combination literally cannot match), models with uncertainty and probability, and dynamic hedging strategies that rebalance a replicating portfolio continuously through time — the no-arbitrage principle never gets replaced. What changes is only the *richness of the building blocks* available for replication (adding options themselves, or allowing trading strategies that adjust over time, as new tools in the replication toolbox) and the *mathematical machinery* needed to handle more complex payoffs and continuous rebalancing. The foundational logical move — no-arbitrage forces identical payoffs to have identical prices — is exactly the same idea you learned in Lesson 1, applied with more powerful tools.

**Step 6: what would go wrong if you treated no-arbitrage as "just one topic" instead of the foundation.**

If you memorized Lessons 4–7's formulas as independent facts rather than understanding them as instances of one underlying argument, you'd be stuck the moment you meet a contract or situation that doesn't exactly match a memorized formula — which happens constantly in real markets and in more advanced coursework (custom derivatives, unusual payoff structures, cross-asset relationships). Worse, you'd have no way to sanity-check a formula you're unsure about, because you wouldn't have the underlying tool (replicate, then invoke the Law of One Price) needed to re-derive or verify it from scratch. Treating no-arbitrage as the foundation, rather than as one topic among many, is precisely what lets you extend your knowledge confidently into situations this course hasn't explicitly covered.

**Step 7: the honest limits of no-arbitrage pricing — what it can and can't tell you.**

It's worth being precise about what no-arbitrage pricing actually delivers, so you don't overreach with it. No-arbitrage pricing tells you the *relative* price one asset must have, *given* the prices of other assets used in the replication (the stock price, the risk-free rate, other option prices, and so on) — it does not, by itself, tell you what the stock price itself "should" be, or forecast where any of these inputs are headed. Put-call parity tells you how a call and put price relate to each other and to the stock, but it doesn't tell you whether the stock is a good investment. This distinction — no-arbitrage as a *relative*, formula-driven pricing tool, not a forecasting tool — is one you'll want to hold onto firmly as you meet more sophisticated models later, some of which (unlike everything in this module) genuinely do require assumptions about probabilities and risk preferences to fully price a contract, precisely because replication with only simple assets isn't always sufficient (as previewed in Step 5).

**Step 8: on a real trading desk, one last time.**

Every derivatives desk in the world runs on this exact logical structure, even when the specific model is far more mathematically sophisticated than anything in this module. A trader pricing a new, complex structured product still starts by asking, "what combination of things I can already trade would replicate this payoff?" — and when a perfect replication isn't available with simple assets, the entire enterprise of modern option pricing (which you'll build toward later in this course) exists specifically to handle that gap, while still resting on the same no-arbitrage bedrock you've now built from scratch across these eight lessons. If you remember one thing from this entire module going forward, make it this: **find the identical payoff, and the price falls out for free.**

## Examples

**Example 1: re-deriving put-call parity's logic "cold," to confirm the pattern generalizes.**

Without looking back at Lesson 4, apply the five-step pattern to a new mini-problem: a contract pays $\max(S_T-K,0) + K$ at expiration (a call, plus a fixed guaranteed amount $K$). Step 1: describe the payoff — it's a call payoff plus a fixed $K$. Step 2: replicate — hold the call itself (cost $C_0$) plus a risk-free deposit that grows into $K$ (cost $PV(K)$). Step 3: Law of One Price — the contract's fair price is $C_0+PV(K)$.

*Why this matters on a desk:* notice this instantly recovers the left-hand side of put-call parity from Lesson 4 — and by Lesson 4's derivation, that must equal $P_0+S_0$. This shows the "new" pattern from this lesson isn't a different method from Lesson 4 — it's literally the same reasoning, confirming the unification claimed in Step 2.

**Example 2: applying the pattern to a two-asset combination the module never named.**

A contract pays, at year-end, $2S_T - 30$ (double the stock's value minus a fixed $30$ owed), with the stock at $S_0=55$, no dividends, and $(1+r)=1.05$. Step 1: payoff is $2S_T-30$. Step 2: replicate with 2 shares of stock (cost $2\times55=110$) minus a risk-free deposit sized so that repaying it costs exactly $30$ at year-end — borrow $30/1.05\approx28.57$ today (a cash inflow). Step 3: fair price today $=110-28.57=81.43$.

*Why this matters on a desk:* this is a "made up" payoff never explicitly discussed in Lessons 1–7, yet it took under a minute to price correctly using nothing but the five-step pattern — this is exactly the generalizable skill this course is training.

**Example 3: using no-arbitrage as a sanity check, not a forecast (Step 7 in action).**

A trader is asked, "given put-call parity holds and all option prices look internally consistent, should I buy the stock?" The honest answer: put-call parity and the other tools in this module say nothing about whether the stock is a good investment — they only confirm that the *quoted prices of the call, put, stock, and forward are mutually consistent with each other* under no-arbitrage.

*Why this matters on a desk:* this distinction prevents a common and costly confusion — treating "the options market looks fairly priced" as the same claim as "the stock is a good buy." They are entirely different questions, and no-arbitrage pricing, by itself, only ever answers the first one.

## Problems

**Problem 1.** Using the five-step pattern from Step 3/Step 4, price a contract that pays $3S_T + 20$ at year-end, where $S_0=25$, no dividends, and $(1+r)=1.02$. Show every step explicitly.

**Problem 2.** A contract pays $S_T - 40$ at year-end (this should look familiar). Using the five-step pattern, derive its fair price in terms of $S_0$, $(1+r)$, and the number $40$, and confirm it matches the forward pricing logic from Lesson 5 when you set the fair price equal to zero and solve for the "fair" fixed amount (this recovers the forward price formula).

**Problem 3.** Explain in your own words why Lessons 4 (put-call parity), 5 (forward pricing), and 6–7 (discounting) are described in this lesson as "the same argument, run three times" rather than as three separate ideas. Use the five-step pattern to justify your answer.

**Problem 4.** A friend says, "I checked and put-call parity holds exactly for this stock's options, so I'm confident the stock is going to go up." Using Step 7, explain precisely what is wrong with this reasoning.

**Problem 5.** Recall from Lesson 3, Problem 5, that a payoff of $S_T^2$ cannot be replicated using only a fixed number of shares of stock and a risk-free bond. Explain, using Step 5 and Step 7 of this lesson, why this limitation is exactly the kind of gap that motivates needing richer pricing models later in the course, and why it does not mean the no-arbitrage principle itself has failed.

**Problem 6 (harder).** A contract pays $\max(S_T-K,0)$ (a plain call option) at expiration — but suppose, hypothetically, you did *not* know the Black-Scholes model or any option-pricing formula, and you only had access to stock and risk-free bonds (no other options) to build a replicating portfolio. Explain, using the reasoning style of Lesson 3, Problem 5 (straight lines versus curves), why a call option's payoff cannot be exactly replicated using only a *fixed*, unchanging combination of shares and a bond decided today, and briefly describe (in plain language, no formulas required) what kind of trading strategy you'd intuitively need instead to fix this problem.

## Solutions

**Solution 1.** Step 1 (describe payoff): the contract pays $3S_T+20$ at year-end. Step 2 (replicate): hold 3 shares of stock, costing $3\times25=75$ today, plus a risk-free deposit that grows into exactly $20$ at year-end, costing $20/1.02\approx19.61$ today. Step 3 (Law of One Price): the fair price today is $75+19.61=94.61$. Step 4 (arbitrage check, generic): if the market price differs from $94.61$, sell the expensive side (either the contract or the replicating portfolio) and buy the cheap side, collecting the difference today risk-free, with the two sides' payoffs cancelling exactly at year-end regardless of the stock's price then.

**Solution 2.** Step 1: payoff is $S_T-40$. Step 2: replicate with 1 share of stock (cost $S_0$) minus a risk-free deposit sized to cost exactly $40$ at year-end, i.e., borrow $40/(1+r)$ today. Step 3: fair price $=S_0-\dfrac{40}{1+r}$. Setting this fair price to zero (the defining feature of a forward contract, which costs nothing to enter) and solving: $S_0=\dfrac{40}{1+r}$, i.e., $40=S_0(1+r)$. This recovers exactly the cost-of-carry formula $F_0=S_0(1+r)$ from Lesson 5, with $40$ playing the role of the forward price $F_0$ — confirming forward pricing is a special case of this same general payoff-and-replicate pattern.

**Solution 3.** In all three cases, the derivation follows the identical sequence: describe the target's future payoff precisely, build a replicating portfolio out of simpler assets (stock and/or risk-free bonds) whose payoff matches exactly in every scenario, then invoke the Law of One Price to say the two must cost the same today. Put-call parity replicates "long call, short put" with "long stock, borrow $PV(K)$"; forward pricing replicates the forward's payoff with "buy the asset, finance it with a loan"; discounting replicates a fixed future cash payment with a risk-free deposit. The only things that differ between the three are the specific target payoff being replicated and the specific building blocks used — the underlying logical machinery (Steps 1–3 of the five-step pattern) is identical in every case, which is exactly why this lesson calls them "the same argument, run three times" rather than three unrelated formulas.

**Solution 4.** Put-call parity holding exactly only confirms that the market's quoted call price, put price, stock price, and risk-free rate are internally consistent with each other under no-arbitrage — it says nothing whatsoever about whether the stock's price itself is likely to rise, fall, or stay flat. No-arbitrage pricing is a *relative* pricing tool (it prices one thing in terms of others' already-observed prices) and never a forecasting tool. The friend has confused "the options market is not offering a free-money mispricing" with "the stock is a good investment" — these are unrelated claims, and confirming the former tells you nothing about the latter.

**Solution 5.** The $S_T^2$ payoff cannot be produced by any combination of a fixed number of shares plus a fixed bond position, because such a combination always produces a payoff that is a straight line in $S_T$ (as established in Lesson 3, Problem 5), while $S_T^2$ is a curve — no straight line can match a curve at every possible point. This means the *technique* of replication (Step 5's "richer building blocks") simply needs more powerful tools to handle this payoff — for instance, using options themselves (or continuously-adjusted trading strategies) as additional building blocks, which is exactly the direction more advanced parts of this course go. This limitation reflects a limit of what simple stock-and-bond replication can achieve, not a failure of the no-arbitrage *principle* itself — the principle (identical payoffs must have identical prices) remains just as true; we simply need a bigger toolbox to construct the identical payoff in the first place.

**Solution 6.** A call option's payoff, $\max(S_T-K,0)$, is flat (equal to $0$) for every $S_T$ below $K$, and then rises one-for-one with $S_T$ for every value above $K$ — it has a distinct "kink" or bend at $S_T=K$. A *fixed*, unchanging combination of shares and a bond, decided once today and never adjusted, always produces a payoff that is a single straight line across all values of $S_T$ (exactly the reasoning from Lesson 3, Problem 5) — a single straight line can never bend partway through and become flat, so it cannot match a payoff with a kink in it at every possible future stock price. Intuitively, to replicate this successfully you'd need a strategy that isn't decided once and left alone, but instead changes how many shares you hold as the stock price moves and as time passes — holding more shares when the stock is comfortably above the strike (behaving more like owning the stock outright) and fewer shares (down toward none) when it's comfortably below the strike (behaving more like holding nothing) — continuously adjusting the mix as conditions change, rather than fixing it once today. That intuitive idea — a replicating portfolio that trades dynamically over time rather than being set once — is exactly the direction option-pricing models take later in this course.
