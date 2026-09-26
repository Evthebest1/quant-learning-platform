---
title: "Roles on a Desk: Traders, Quants, Developers, Strategists, Sales, Structurers"
order: 2
est_minutes: 30
---

## Theory

Lesson 1 sorted firms by whose money they risk. This lesson zooms into a single desk and asks: who sits there, and what does each person actually do all day? Job titles vary wildly between firms (a "strategist" at one bank is a "desk quant" at another), so the goal is to understand the *functions*, which are remarkably stable, rather than memorize titles.

### Step 1: A desk is a small business

A **desk** is a team responsible for one slice of the market — say, "US equity index options" or "euro interest rate swaps" or "systematic US equities." Think of it as a small business with a revenue line (its P&L), a budget of risk (its limits, see The Risk Function and Limits), and a set of people who each own one part of the job. A useful mental model is that every desk has to do five things:

1. **Decide** what risk to take (trading or portfolio management).
2. **Find edge** — understand prices and predict them (quant research).
3. **Build and run systems** (quant development).
4. **Bring in and serve clients** (sales, only at client-facing firms).
5. **Design products** (structuring, mostly at banks).

Each role below maps to one of these.

### Step 2: The trader — owner of the risk

The **trader** (or **portfolio manager**, PM, at a fund) is the person accountable for the desk's positions and P&L. At a bank, the trader quotes prices to clients and decides how to hedge. At a fund, the PM decides what to hold. In a fully systematic shop, the trader may rarely click a button: the models trade, and the trader's job becomes supervising them — watching positions, adjusting parameters, deciding when to switch a strategy off, and handling anything unusual.

Two words define the trader's job: **judgment** and **accountability**. When something unexpected happens — a market gap, a model misbehaving, a big client order — the trader makes the call and owns the result.

### Step 3: The quant researcher — finding and measuring edge

A **quant researcher** (QR) turns data into trading ideas and models. On a systematic desk this means discovering signals, building forecasts, and designing portfolio construction — the whole of Stages 4 and 5. On a bank derivatives desk, the equivalent role (often called **desk quant** or **front-office quant**) builds **pricing models**: the volatility surface, the model for an exotic option, the calibration of an interest rate model.

The daily output of a researcher is not trades; it is **evidence**: a backtest, a notebook, a research memo, a model validated against data. The key skill is scientific honesty — knowing when a result is real and when it is overfitting (Overfitting and Multiple Testing).

### Step 4: The quant developer — making it real

A **quant developer** (QD) builds the software that turns research into a running system: data pipelines, the production trading engine, the pricing library, the risk system, execution connectivity. At high-frequency firms, the line between QD and QR blurs: a speed improvement *is* edge. At banks, QDs maintain the huge pricing and risk libraries that every trade passes through.

The QD's measure of success is **reliability**: the system does exactly what the research said, every time, and fails safely when something goes wrong. Lesson 5 covers the handover between research and production.

### Step 5: The strategist — the name that means different things

**Strategist** has two common meanings, so always ask:

- At some banks (notably Goldman Sachs, where "strats" is the house name for its quants), a **strat** is a front-office quant who sits with traders and builds models, tools, and analytics.
- Elsewhere, a **research strategist** writes market views and trade ideas for clients — for example, a rates strategist who publishes a weekly note arguing the yield curve will steepen, and explains the trade to express it.

Either way, the strategist sits between pure research and the trading decision.

### Step 6: Sales — the link to clients

At a client-facing firm, **sales** (the "salesperson" or "sales trader") manages relationships with clients: fund managers, pensions, corporates, other banks. When a client wants to trade, they call or message their salesperson, who gets a price from the trader and relays it. Good salespeople understand what the client is trying to achieve and bring the desk business it would never have seen otherwise.

Sales are usually measured by **sales credits**: an internal accounting number that credits them with a share of the revenue from each client trade they bring in. This creates a known tension. The salesperson wants the tightest price for the client (to win the trade); the trader wants a wider price (to be paid for the risk). The right answer depends on how risky the trade is for the desk, which is exactly the kind of judgment the trader is paid for.

### Step 7: The structurer — designing products

A **structurer** designs tailored products for clients by combining building blocks: a bond plus an option, a swap with an embedded cap, a note whose return depends on a basket of stocks (Exotic and Structured Products). The structurer works out what the client wants ("capital protection plus some equity upside"), builds a product that delivers it, prices each component, and makes sure the bank earns a margin and can hedge the result.

The structurer's arithmetic is simple and important: the price the client pays minus the cost of the components (the hedge) is the bank's **margin**. Example 2 works one through.

### Step 8: How the roles interact on one trade

Follow a single client request through a bank desk:

1. The **salesperson** hears that a client wants protection against a fall in European stocks over the next year, but doesn't want to pay much for it.
2. The **structurer** proposes a put spread (buy one put, sell a lower-strike put) that caps the cost, and prices it.
3. The **desk quant's** pricing model values the options off the volatility surface.
4. The **trader** decides the final price given the book's existing risk, executes the trade, and hedges the new exposure.
5. The **quant developer's** systems book the trade, update the risk numbers, and include it in the overnight P&L.

At a systematic fund, the chain is shorter: researcher finds a signal, developer puts it in production, PM decides how much capital it gets and monitors it.

![One client trade passing through sales, structurer, desk quant, trader and quant developer, with each role's job](/diagrams/stage-6/how-trading-desks-actually-work/02-roles-on-one-trade.svg)

### Step 9: Pay, careers and fit

Pay structures differ by role. Traders and PMs have the most variable pay, heavily tied to P&L. Researchers are paid on the value of what they built, often with some link to the strategies' P&L. Developers typically have more stable pay. Sales are paid on credits and relationships. When choosing a path, the question is less "which pays most" than "which daily work do I want": deciding under uncertainty (trading), discovering things in data (research), building systems (development), or working with people and products (sales and structuring).

## Examples

### Example 1: Who owns the problem?

A systematic equity strategy loses 3 times its usual daily loss in one morning. Who does what?

- The **PM/trader** decides immediately whether to reduce or switch off the strategy — they own the risk.
- The **quant developer** checks whether the system is behaving as designed: are the data feeds live, are the positions what the model intended, is anything stuck?
- The **quant researcher** checks whether the loss is consistent with the model (a large but plausible move) or signals that the model's assumptions have broken.
- **Risk management** (the second line, see The Risk Function and Limits) checks whether any limit is breached and asks for an explanation.

The skill is separating a **system problem** (fix immediately, switch off if unsure) from a **model problem** (think carefully) from **ordinary bad luck** (do nothing rash).

### Example 2: The structurer's margin

A client invests \$10 million in a one-year capital-protected note: at maturity they get their \$10 million back plus 60% of any rise in an equity index. The structurer builds it from:

- a one-year zero-coupon bond that pays \$10 million at maturity, costing 96\% of face today: \$9.6 million;
- call options on the index giving 60% participation on \$10 million notional, costing 3.3\% of that notional: $0.033 \times 10{,}000{,}000 = 330{,}000$, i.e. \$330,000.

Total hedge cost: $9{,}600{,}000 + 330{,}000 = 9{,}930{,}000$. The client paid \$10 million, so the bank's margin is \$70,000, or 0.7% of notional. If rates fall so the bond costs 97%, the components now cost \$10.03 million — more than the client pays — so the structurer must lower the participation rate to make the product work. That is why capital-protected notes offer less upside when interest rates are low.

![Capital-protected note priced at 10 million: 9.60 zero-coupon bond, 0.33 index calls and 0.07 bank margin](/diagrams/stage-6/how-trading-desks-actually-work/02-structurer-margin.svg)

### Example 3: The sales–trader tension in numbers

A client wants to sell a \$20 million block of a less liquid corporate bond. The trader estimates it will take several days to sell and that the expected cost of holding it (price moves and hedging) is about 0.25 points per 100 of face. The salesperson says a competitor bid 0.15 points below the fair mid; the trader's own quote is 0.40 below mid.

- At 0.15 below mid, the desk's expected gain is $(0.15 - 0.25)/100 \times 20{,}000{,}000 = -20{,}000$: an expected loss of \$20,000.
- At 0.40 below mid, the expected gain is $(0.40 - 0.25)/100 \times 20{,}000{,}000 = 30{,}000$, i.e. \$30,000.

Any price between 0.25 and 0.40 below mid is profitable in expectation. A reasonable compromise might be around 0.30 below: the desk expects to earn \$10,000 and keeps the client relationship. The disagreement is not personal; it is two roles weighing different things.

## Problems

**Problem 1.** For each task, name the role most likely to own it: (a) calibrating a volatility surface model to option prices each morning; (b) deciding to cut a position by half after a news event; (c) rewriting a data pipeline to cut latency from 50 milliseconds to 5; (d) explaining to a pension fund how a swap would hedge its liabilities; (e) designing a note that pays a coupon unless an index falls 30%.

**Problem 2.** A structurer designs a \$5 million one-year capital-protected note. The zero-coupon bond costs 95.5% of face and index call options cost 5% of notional for 100% participation. The bank wants a margin of at least 1% of notional. What is the highest participation rate it can offer (assume option cost scales linearly with participation)?

**Problem 3.** A salesperson earns sales credits of 40% of the day-one revenue on each client trade. They bring in three trades with day-one revenues of \$25,000, \$60,000 and \$15,000. What are their total credits? Why might a desk refuse to count a trade's day-one revenue in full when the trade leaves the desk with a large, hard-to-hedge risk?

**Problem 4.** A researcher's new signal backtests at a Sharpe ratio of 2.5. The PM says "I'll give it a small allocation." The researcher argues for a large one. Give two reasons the PM might be cautious and one piece of evidence that would change the PM's mind.

**Problem 5.** A systematic strategy's live positions differ from what the research model says they should be. Which role investigates first, and what are two possible causes?

## Solutions

**Solution 1.** (a) The **desk quant / quant researcher** (front-office quant). (b) The **trader / PM**, who owns the risk decision. (c) The **quant developer**. (d) **Sales** (possibly with a structurer or strategist in support). (e) The **structurer** — this is a barrier-style income note.

**Solution 2.** The bond costs $0.955 \times 5{,}000{,}000 = 4{,}775{,}000$. The minimum margin is $0.01 \times 5{,}000{,}000 = 50{,}000$. So the budget for options is $5{,}000{,}000 - 4{,}775{,}000 - 50{,}000 = 175{,}000$. Full (100%) participation costs $0.05 \times 5{,}000{,}000 = 250{,}000$. The maximum participation is $175{,}000 / 250{,}000 = 0.70$, i.e. 70%.

**Solution 3.** Total day-one revenue is $25{,}000 + 60{,}000 + 15{,}000 = 100{,}000$; credits are $0.40 \times 100{,}000 = 40{,}000$, i.e. \$40,000. Day-one revenue is the difference between the trade price and the model's fair value at inception. If the trade leaves a large risk that cannot be hedged cheaply, the desk may lose much of that revenue later in hedging costs or model error. Desks therefore often hold back part of the revenue as a **reserve** until the risk is gone, so sales are not rewarded for trades that later lose money.

**Solution 4.** Reasons for caution: (1) backtested Sharpe ratios usually fall substantially in live trading because of overfitting and costs not captured in the backtest (Overfitting and Multiple Testing); (2) the signal may have low **capacity** — it works at small size but its edge disappears once trading moves prices (Execution Algorithms). Also, a new strategy may be correlated with what the fund already runs. Evidence that would change the PM's mind: several months of **live or paper-trading** results consistent with the backtest, at realistic size and costs.

**Solution 5.** The **quant developer** investigates first, because a gap between intended and actual positions is a system question before it is a research question (with the PM deciding whether to pause trading meanwhile). Possible causes: (1) orders were rejected or only partly filled, so actual positions lag the targets (an execution problem); (2) the production system is using different input data or code from the research model — for example a stale price feed or a missed corporate action (a research-to-production mismatch, see Lesson 5).
