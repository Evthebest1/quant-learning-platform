---
title: "A Day on the Desk: Routines, Meetings, Incidents and Decision Making"
order: 6
est_minutes: 30
---

## Theory

The previous lessons described the structure: firms, roles, the trade lifecycle, P&L and limits, the research pipeline. This lesson puts it in motion. It walks through a typical trading day on a systematic or electronic desk, then looks at what happens when something goes wrong, and at how good desks make decisions under pressure. The details vary by firm and asset class, but the rhythm is surprisingly universal.

### Step 1: Before the open — getting the picture

The day starts well before the market opens. The first hour is about answering three questions: **What happened overnight? What do we hold? Is everything working?**

- **Overnight news and markets.** Moves in Asian and European markets, company announcements, economic data due today (inflation numbers, central bank decisions), and anything that affects specific positions.
- **Yesterday's official P&L and explain** from product control (Lesson 4). Any large unexplained P&L gets chased now.
- **The morning risk and limit report.** Current VaR, sensitivities, utilization of each limit. A desk near a limit plans its day around it.
- **System health.** Did overnight data loads complete? Are the prices, corporate actions and reference data correct? Did the strategies compute today's targets? Are connections to exchanges up?

For a systematic desk, this last item is the most important. A strategy that runs on yesterday's stale data because a file failed to load is one of the most common and most avoidable ways to lose money.

### Step 2: The morning meeting

Most desks hold a short **morning meeting** before the open. It is not a discussion forum; it is a briefing. Typical agenda: yesterday's P&L and any surprises; today's scheduled events and how the desk is positioned for them; limit utilization; any system issues; any large client flows expected (at a bank). At a bank, sales and research strategists also give their views, and traders say what they want to buy or sell so sales can look for clients who want the other side.

A good morning meeting ends with everyone knowing the **plan** — and, as important, the conditions under which the plan changes.

### Step 3: The open and intraday monitoring

The market open is the busiest and riskiest moment: prices move most, spreads are widest, and anything misconfigured shows up immediately. Traders watch fills, positions and P&L closely in the first minutes.

Intraday, the job shifts to **monitoring**. On a systematic desk, dashboards show live P&L by strategy, positions versus targets, fill rates, trading costs, latency, and alerts. Much of the job is **exception handling**: most of the day nothing needs doing, and the skill is noticing the one thing that does. At a bank, intraday also means handling client requests, pricing trades, and hedging the risk they bring.

### Step 4: The close and end of day

Around the close, desks finish any trading that must be done at closing prices, check that positions match targets, and prepare the **flash P&L** (Lesson 3). After the close, positions are marked, product control starts the official P&L, and overnight batch jobs (risk, next day's signals, data loads) begin. Researchers often spend the afternoon and evening on longer-term projects, away from the noise of the open.

![The desk's day in five phases: pre-open, morning meeting, the open, intraday monitoring, and close / end of day](/diagrams/stage-6/how-trading-desks-actually-work/06-day-timeline.svg)

### Step 5: Incidents — when things go wrong

An **incident** is any unexpected event that could cause losses or breach rules: a strategy trading far more than intended, a market data feed freezing, a booking error, an exchange outage, a sudden market crash. The first rule of incidents is simple: **stop the bleeding first, understand later.**

For automated trading this means **kill switches**: controls that immediately cancel all open orders and stop a strategy (or the whole firm) from sending new ones. The value of a kill switch is entirely about **speed**. If a malfunctioning algorithm loses money at a steady rate, the loss is simply

$$\text{loss} = \text{loss rate} \times \text{time to stop}$$

so cutting the time to stop from two minutes to ten seconds cuts the loss twelvefold (Example 2). The most famous example: in 2012, Knight Capital's faulty deployment of trading software sent unintended orders for about 45 minutes and lost roughly \$460 million, enough to end the firm as an independent company. (Case Studies looks at such episodes in detail.)

### Step 6: Pre-trade controls — preventing incidents

Better than stopping an incident fast is preventing it. **Pre-trade risk checks** run on every order before it leaves the firm (Lesson 3). Common ones:

- **Maximum order size** (shares or contracts) and **maximum order notional** (dollar value).
- **Price collars**: reject orders whose price is too far from the current market, which catches typing errors ("fat fingers") and bad model outputs.
- **Position and exposure limits**: reject orders that would take the position beyond its limit.
- **Message rate limits**: cap how many orders per second a strategy can send.

Each check is simple. Together they catch most of the ways a single mistake could turn into a disaster.

### Step 7: After an incident — the post-mortem

Once the incident is contained, the desk writes a **post-mortem**: what happened, a timeline, the impact, the root cause, and actions to prevent it happening again. Good firms run them **blameless**: the aim is to find which control was missing or failed, not whom to punish. The reason is practical: if people fear blame, they hide mistakes, and hidden mistakes grow. A culture where someone says "I think I just booked that wrong" within five minutes is worth more than any single control.

### Step 8: Decision making under pressure

Trading forces decisions with incomplete information and a clock running. A few principles used on good desks:

- **Decide rules in calm, apply them in stress.** Loss limits, kill criteria and event plans are set in advance (Drawdowns and Stop-Losses), so in the moment the question is "does the rule apply?" rather than "what do I feel like doing?"
- **When unsure, reduce risk.** If you do not understand what is happening, the cost of cutting a position and being wrong is usually smaller than the cost of keeping it and being wrong. You can always add risk back later.
- **Separate the decision from the outcome.** A good decision can lose money and a bad one can make it. Desks review decisions on the information available at the time, not on how they turned out.
- **Size for the worst plausible move, not the expected one.** Before a big scheduled event, ask what the position loses in a bad but realistic scenario, and whether the desk can live with that (Example 3).

## Examples

### Example 1: The pre-trade check catches a fat finger

A trader means to buy 8,000 shares at \$72.50 but types 80,000. The desk's maximum order notional is \$5 million.

Order notional: $80{,}000 \times 72.50 = 5{,}800{,}000$, i.e. \$5.8 million — above the \$5 million limit, so the order is rejected. The intended order, $8{,}000 \times 72.50 = 580{,}000$ (\$580,000), would have passed. Note the limit is not really about this one trade: it caps the damage from *any* error, human or machine.

### Example 2: The value of a fast kill switch

A strategy malfunctions and starts losing \$12,000 per second. On a desk where a human must notice the problem (90 seconds) and then manually stop it (30 seconds), the time to stop is 120 seconds:

$$12{,}000 \times 120 = 1{,}440{,}000$$

a loss of \$1.44 million. With an automated control that detects abnormal losses and halts the strategy within 10 seconds, the loss is $12{,}000 \times 10 = 120{,}000$, i.e. \$120,000 — twelve times smaller. This is why firms invest heavily in automated monitoring: the benefit is concentrated in rare, extreme events.

![Loss vs time to stop at 12,000 dollars per second: 0.12 million with a 10-second automated stop, 1.44 million with a human](/diagrams/stage-6/how-trading-desks-actually-work/06-kill-switch-loss.svg)

### Example 3: Sizing before a central bank announcement

A desk is long \$20 million of an equity index (delta exposure) going into a central bank decision. On announcement days, the index's daily volatility is about 1.5\%. The desk has \$500,000 of room left under its monthly loss limit.

- One-standard-deviation move: $0.015 \times 20{,}000{,}000 = 300{,}000$, i.e. \$300,000.
- A bad but plausible move, at the 99% level under a normal assumption: $2.326 \times 300{,}000 \approx 697{,}800$, about \$698,000.

That exceeds the remaining \$500,000, so a bad outcome would breach the loss limit. To keep the 99\% loss inside \$500,000, the position must be at most $500{,}000 / (2.326 \times 0.015) \approx 14{,}330{,}000$, about \$14.3 million. The decision — reduce to about \$14 million before the announcement — is made in the morning meeting, not at 1:59 pm. (And since event-day moves have fat tails, a prudent desk might cut further.)

## Problems

**Problem 1.** A desk's pre-trade checks are: maximum order notional \$5 million, and a price collar rejecting any limit order more than 5\% away from the last traded price. The last price is \$185.20. Which of these orders pass? (a) Buy 30,000 shares at a limit of \$185.50. (b) Buy 4,000 shares at a limit of \$195.00. (c) Sell 25,000 shares at a limit of \$180.00.

**Problem 2.** A faulty algorithm loses \$8,000 per second. How much is lost if it takes 3 minutes to notice and 1 minute to stop? How much if an automated control stops it after 15 seconds?

**Problem 3.** A desk is long \$30 million of an index ahead of an employment report. Event-day volatility is 1.2\%. Its remaining loss-limit room is \$600,000. Using a 99% normal move ($2.326$ standard deviations), does the position fit? If not, what is the maximum position?

**Problem 4.** At 10:15 your dashboard shows that one stock's price has not changed for 12 minutes, while the rest of the market is moving normally. A systematic strategy is trading that stock. What do you do, in what order, and why?

**Problem 5.** At 5:30 pm, a junior trader tells you they think they booked a client trade as a buy instead of a sell this morning. The flash P&L has already been sent. What should happen next, and why does it matter that they told you immediately?

## Solutions

**Solution 1.** The collar allows prices within $0.05 \times 185.20 = 9.26$ dollars of the last price, i.e. between \$175.94 and \$194.46. (a) Notional $30{,}000 \times 185.50 = 5{,}565{,}000$, i.e. \$5.565 million: **rejected** by the notional limit, although the price is fine. (b) Notional $4{,}000 \times 195 = 780{,}000$ is fine, but \$195.00 is above \$194.46 (about 5.3\% above the last price): **rejected** by the price collar. (c) Notional $25{,}000 \times 180 = 4{,}500{,}000$, i.e. \$4.5 million, under the limit, and \$180.00 is within the collar: **passes**.

**Solution 2.** Manual: time to stop is $180 + 60 = 240$ seconds, loss $8{,}000 \times 240 = 1{,}920{,}000$, i.e. \$1.92 million. Automated: $8{,}000 \times 15 = 120{,}000$, i.e. \$120,000 — sixteen times smaller.

**Solution 3.** One standard deviation: $0.012 \times 30{,}000{,}000 = 360{,}000$. The 99% move: $2.326 \times 360{,}000 \approx 837{,}400$, about \$837,000, above the \$600,000 room — it does not fit. Maximum position: $600{,}000 / (2.326 \times 0.012) \approx 21{,}500{,}000$, so about \$21.5 million.

**Solution 4.** A price frozen for 12 minutes in a moving market most likely means a **stale data feed** (or a trading halt in that stock). (1) First, **stop the strategy trading that stock** (or pause it entirely): it is making decisions on a price that may be wrong, so every order it sends is suspect. Reducing risk is the right default when you do not understand what is happening. (2) Then **check the cause**: compare with a second data source, and check whether the exchange has halted the stock. (3) If it is a feed problem, get it fixed and check which orders were sent on stale data, and whether positions still match targets. (4) Only then resume, and log the incident for a post-mortem, including why no automatic alert fired for a frozen price.

**Solution 5.** The trade must be investigated and corrected immediately: check the client's order and the confirmation (operations may already have caught a mismatch), and amend the booking through the proper process (not by the trader directly, see segregation of duties in Lesson 3). The desk's risk is wrong right now: a sell booked as a buy means the recorded position is off by twice the trade size, so any hedge put on this afternoon may have *added* risk instead of removing it. The hedge must be checked and fixed, and product control told so the official P&L is correct. Speaking up immediately matters because the error is cheapest to fix today, before settlement fails, before the market moves further against the misbooked position, and before overnight risk runs on wrong positions. A culture that punishes such honesty guarantees that the next error is hidden instead.
