---
title: "Clearing and Settlement: What Happens After a Trade"
order: 9
est_minutes: 24
---

## Theory

Every lesson so far has stopped at the moment a trade executes — the instant a matching engine (Lesson 1) pairs a buy order with a sell order. But executing a trade and actually *finishing* it are not the same thing. This final lesson covers the machinery that runs quietly behind the scenes after that match happens, making sure the buyer actually receives the shares and the seller actually receives the cash, safely, even though neither of them has any personal relationship with — or even knowledge of — who was on the other side of their trade.

**Step 1: A trade "executing" only means both sides agreed on price and quantity — it doesn't mean anything has actually been exchanged yet.**

Let's build the intuition with a plain analogy first. Imagine you and a stranger agree, via a note passed through a middleman, to swap a bicycle for \$200 cash — but you're in different cities, and neither of you wants to send your item first, in case the other person doesn't hold up their end. You need someone trustworthy in the middle to guarantee the swap actually happens fairly. That's exactly the problem the stock market faces, multiplied across millions of trades a day between total strangers, and it's solved by two related processes: **clearing** and **settlement**.

**Step 2: Clearing is the process of confirming exactly what's owed, and by whom, before anything actually changes hands.**

**Clearing** is the step where the details of a trade — who bought, who sold, how many shares, at what price — are verified, matched, and recorded, and the exact obligations each side owes (shares from the seller, cash from the buyer) are calculated. Think of clearing as the bookkeeping and verification stage: making absolutely sure both sides' records agree on what was traded, before actually moving anything.

This job is handled by a specialized institution called a **clearinghouse** (in the U.S. equity market, this role is largely performed by the National Securities Clearing Corporation, a subsidiary of the Depository Trust & Clearing Corporation, or DTCC). *Why does a trade need a separate institution just for bookkeeping, rather than the buyer and seller just sorting it out directly?* Because buyer and seller are usually complete strangers, often represented by different brokers who don't have any direct relationship with each other — a neutral, trusted third party is needed to confirm both sides agree on the trade details and to manage what happens next.

**Step 3: The clearinghouse doesn't just verify — it steps into the middle of every trade, becoming the buyer to every seller and the seller to every buyer.**

This is the single most important and most surprising idea in this lesson, so let's slow all the way down. Once a trade is confirmed, the clearinghouse performs a legal substitution called **novation**: it inserts itself as the counterparty to *both* sides of the trade. In plain terms — instead of you being owed shares by some anonymous seller (who you have no way to verify or trust), you are now owed shares by the clearinghouse itself, and the anonymous seller now owes shares to the clearinghouse, not to you.

*Why this matters / what would go wrong if you got this backwards?* Without novation, every trader would need to personally worry about whether their specific counterparty — a total stranger — will actually follow through and deliver what they promised. With novation, that worry disappears: the clearinghouse is a well-capitalized, highly regulated institution built specifically to always follow through, and it manages the far smaller, more specialized problem of whether any individual trader might default, using tools like required collateral deposits (called **margin**) from all its members. This is precisely why you can trust that your trade will complete even though you have zero personal knowledge of who was on the other side — the clearinghouse has absorbed that risk entirely.

![Without a clearinghouse a buyer and seller are directly exposed to each other; with novation, the clearinghouse becomes the counterparty to both](/diagrams/stage-2/market-microstructure/13-novation.svg)

**Step 4: Settlement is the actual, final exchange — shares for cash — that completes the trade, and it doesn't happen instantly.**

Once clearing has confirmed exactly what's owed, **settlement** is the step where the actual transfer occurs: shares move from the seller's account to the buyer's account, and cash moves from the buyer's account to the seller's account, finalizing the trade. Historically, and even today, this doesn't happen at the exact instant of execution — there's a standard delay, called the **settlement cycle**, or **T+n** (trade date plus n business days). As of the mid-2020s in the U.S. equity market, the standard settlement cycle is **T+1** — one business day after the trade date (this was shortened from the previous T+2 standard in 2024, following a broader multi-decade trend of shortening settlement times as technology improved).

*Why does a delay exist at all, rather than settling instantly?* Historically, physical stock certificates genuinely had to be located and delivered, and payments had to clear through the banking system, both of which took real time — the delay is a holdover from an era of physical, manual processes, progressively shortened as electronic record-keeping made faster settlement possible. Instant, real-time settlement is technically an active area of development, but as of today, a short delay remains standard practice.

![Timeline: Monday's execution and clearing, followed by Tuesday's settlement under T+1](/diagrams/stage-2/market-microstructure/14-settlement-timeline.svg)

**Step 5: What happens if you sell shares you already own versus shares you're buying — walk through both sides of a single trade explicitly.**

Let's trace a complete example end to end, step by step, so the sequence is fully concrete:

- **Step A — Execution:** Your buy order matches against a seller's order at \$40.00 for 100 shares, on the trade date (call it Monday).
- **Step B — Clearing:** The clearinghouse confirms both sides agree on the details (100 shares, \$40.00, this specific stock) and, via novation, becomes the counterparty to both you and the original seller — you're now owed 100 shares by the clearinghouse, and you owe 4,000 to the clearinghouse; the original seller is owed \$4,000 by the clearinghouse and owes it 100 shares.
- **Step C — Settlement instructions:** Both sides' brokers confirm they have what's needed to fulfill their obligation — your broker confirms you have (or can obtain) \$4,000 in your account, and the seller's broker confirms the seller actually holds 100 shares to deliver.
- **Step D — Settlement:** On the settlement date (T+1, so Tuesday, the next business day), the actual transfer occurs: 100 shares move into your brokerage account's records, and \$4,000 moves into the seller's account, with the clearinghouse's systems (and, ultimately, a central securities depository that holds the master electronic record of share ownership) coordinating the transfer.

**Step 6: This machinery is invisible to most retail traders precisely because it works — but it's why "the market" can be trusted at all.**

Almost nobody using a retail trading app ever thinks about clearing and settlement, because your broker and the wider infrastructure handle it entirely behind the scenes — you place a trade, and a day later, it simply "is done," with the shares showing up in your account as if by magic. But this lesson's job was to pull back the curtain: the reason you never have to personally worry about whether a total stranger on the other side of your trade will actually deliver is that an entire regulated, purpose-built system — clearing (verification and novation) followed by settlement (the actual transfer, on a fixed T+1 cycle) — exists specifically to make that trust unnecessary. It's the final, quiet layer of infrastructure that makes everything covered in Lessons 1 through 8 — matching, order books, spreads, market makers, price discovery, venues, and execution cost — actually safe to rely on with real money.

## Examples

**Example 1: Tracing a single trade from execution to settlement**

A trader buys 200 shares of stock ABCD at \$85.00 on Monday (the trade date). Clearing occurs essentially immediately (same day), with the clearinghouse confirming the trade details and stepping in via novation as the counterparty to both the buyer and the original seller. Under the current T+1 standard, settlement — the actual movement of 200 shares into the buyer's account and $200 \times 85.00 = 17{,}000$ into the seller's account — completes on Tuesday, the next business day.

*Why this matters on a desk:* This is why professional traders distinguish "trade date" from "settlement date" when discussing exactly when funds or shares are truly available — a trader who sells shares on Monday technically doesn't have final, settled cash in hand until Tuesday, even though the trade itself is agreed and locked in on Monday.

**Example 2: Novation removing counterparty risk**

Trader P sells 500 shares to Trader Q, complete strangers to each other, through their respective brokers. Suppose, hypothetically, Trader Q's broker had a serious problem and could not deliver the \$25,000 owed. Without a clearinghouse, Trader P would be directly exposed to that failure and might not receive payment. With novation, however, Trader P was never actually owed money by Trader Q in the first place — Trader P is owed by the clearinghouse, which maintains capital and risk-management procedures (including margin requirements on all its clearing members) specifically to absorb exactly this kind of individual default without Trader P ever being affected.

*Why this matters on a desk:* This is the entire reason large-scale, anonymous trading between strangers is possible at all — nobody needs to personally vet their counterparty's creditworthiness before every single trade, because the clearinghouse has already assumed that risk on behalf of the whole market.

**Example 3: Why the settlement cycle matters for cash availability**

A trader sells stock on Monday, expecting to use the proceeds to buy a different stock the same day. Because settlement is T+1, the cash from Monday's sale technically doesn't fully settle until Tuesday — though in practice, most brokers extend the trader "buying power" against pending settlement, allowing a same-day reinvestment without waiting for the literal cash transfer to complete, subject to the broker's own risk policies.

*Why this matters on a desk:* This shows how the formal clearing/settlement timeline (T+1) and the practical, broker-provided trading experience (near-instant reinvestment) are related but distinct — the underlying T+1 mechanics still govern what's actually, finally settled, even when a broker's convenience features make the delay invisible to the end user.

## Problems

**Problem 1.** In your own words, explain the difference between "clearing" and "settlement," using the definitions from Steps 2 and 4.

**Problem 2.** Explain what "novation" means in the context of a clearinghouse, and describe specifically what it changes about who owes what to whom after a trade executes.

**Problem 3.** A trade for 300 shares at \$60.00 executes on a Wednesday. Under the current T+1 standard, on what day does settlement occur (assume no holidays), and what two things move on that day?

**Problem 4.** Explain why the existence of a clearinghouse makes it possible for two complete strangers, with no way to verify each other's trustworthiness, to safely trade with one another.

**Problem 5.** A friend argues: "T+1 settlement is pointless bureaucracy — trades should just settle instantly." Give one historical/practical reason the delay exists, and one reason a clearinghouse might still want *some* short window between execution and final settlement even with modern technology (hint: think about what the clearinghouse needs to verify or manage in that window).

**Problem 6.** Walk through, step by step (using the lettered-step structure from Theory Step 5), what happens when Trader R buys 1,000 shares of a stock at \$15.00 from Trader S, from the moment the order matches through to final settlement.

## Solutions

**Solution 1.** Clearing is the verification and bookkeeping stage: confirming that both sides of a trade agree on exactly what was traded (shares, price, quantity) and calculating what each side now owes, and it's also the stage at which the clearinghouse legally inserts itself as the counterparty to both sides via novation. Settlement is the actual, final transfer stage: shares physically (electronically) move into the buyer's account and cash moves into the seller's account, completing the trade. Clearing happens essentially immediately after execution; settlement happens on a delay (T+1 under the current standard).

**Solution 2.** Novation is the legal process by which the clearinghouse replaces the original buyer and seller as each other's counterparty, becoming the seller to the original buyer and the buyer to the original seller. Before novation, the buyer would be directly owed shares by the (unknown, unverified) original seller, and the seller would be directly owed cash by the (unknown, unverified) original buyer. After novation, the buyer is owed shares by the clearinghouse instead, and the seller is owed cash by the clearinghouse instead — neither party's completion of the trade depends any longer on the other party's individual reliability.

**Solution 3.** Settlement occurs on Thursday (the next business day after the Wednesday trade date, under T+1). On that day, 300 shares move into the buyer's account, and $300 \times 60.00 = 18{,}000$ in cash moves into the seller's account.

**Solution 4.** Ordinarily, trading with a stranger would require some way to verify they'll actually follow through on their side of the deal — a real obstacle when trades happen anonymously and at high volume between people who will likely never interact again. A clearinghouse removes this need entirely by using novation (Step 3) to insert itself as the counterparty to every trade: each trader's only real counterparty risk is with the well-capitalized, heavily regulated clearinghouse itself, not with the anonymous individual on the other side of their specific trade. The clearinghouse manages the aggregate risk of any of its many members defaulting using tools like required margin deposits, spreading and absorbing that risk in a way no individual trader could do on their own.

**Solution 5.** Historical/practical reason for the delay: settlement processes originated when share ownership was tracked via physical certificates and payments moved through the traditional banking system, both of which took real, non-trivial time to transfer and verify — the delay is a legacy of that earlier infrastructure, progressively shortened (from T+3, to T+2, to the current T+1) as technology improved, rather than eliminated outright. Reason a clearinghouse might still want some window even today: the window gives time to confirm that both sides can actually fulfill their obligations (the seller genuinely holds the shares, the buyer's funds are genuinely available) and gives the clearinghouse a controlled period to manage and net out the huge volume of obligations across the entire market before finalizing irreversible transfers — collapsing this to true real-time settlement for every single trade, at the scale of an entire national market, remains a genuinely hard operational and risk-management problem, which is why even highly advanced markets have moved cautiously (T+2 to T+1) rather than jumping straight to instant settlement.

**Solution 6.** Step A — Execution: Trader R's buy order for 1,000 shares matches Trader S's sell order at \$15.00 on the exchange, on the trade date. Step B — Clearing: the clearinghouse confirms both sides agree on the trade details (1,000 shares, 15.00) and, via novation, inserts itself as the counterparty to both — Trader R is now owed 1,000 shares by the clearinghouse (and owes it $1000 \times 15.00 = 15{,}000$), while Trader S is now owed 15,000 by the clearinghouse (and owes it 1,000 shares). Step C — Settlement instructions: Trader R's broker confirms Trader R's account has (or will have) the 15,000 needed, and Trader S's broker confirms Trader S actually holds the 1,000 shares to deliver. Step D — Settlement: on the settlement date (T+1, the next business day), the actual transfer completes — 1,000 shares are recorded into Trader R's brokerage account, and \$15,000 is recorded into Trader S's account, finalizing the trade.
