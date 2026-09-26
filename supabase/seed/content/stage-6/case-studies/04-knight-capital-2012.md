---
title: "Knight Capital (2012): Operational Risk in Automated Trading"
order: 4
est_minutes: 30
---

## Theory

The first three case studies were about market risk: prices moving against positions. Knight Capital lost roughly \$460 million in about 45 minutes on August 1, 2012, and almost none of it came from a view on the market. It came from a software deployment. This is the defining example of **operational risk** in automated trading (see Model Risk and Operational Risk, which described it without naming the firm). The facts below follow the US Securities and Exchange Commission (SEC) order that settled the case in 2013.

### Step 1: Who Knight was

Knight Capital Group was one of the largest traders in US equities. Its main business was **market making** and handling orders from retail brokers: when an individual investor bought shares through many online brokers, Knight was often the firm on the other side or the firm routing the order to an exchange. It handled a large share of all US stock trading volume.

Orders reached the market through Knight's automated **router**, a system called SMARS. A router takes a large "parent" order and sends smaller "child" orders to exchanges, tracking how much of the parent has been filled (see Order Routing: Venues, Fees, Dark Pools, and Information Leakage).

### Step 2: The setup — a new program and old code

The New York Stock Exchange was launching a new Retail Liquidity Program on August 1, 2012. To take part, Knight updated SMARS. Three details, each harmless on its own, combined into disaster:

1. **Dead code.** SMARS still contained an old feature called "Power Peg," which Knight had stopped using years earlier (around 2003). The code was never removed.
2. **A broken safety mechanism inside the dead code.** In 2005, a change moved the part of the code that counted how many shares had been filled. After that change, Power Peg could no longer tell when its parent order was complete. If it were ever switched on, it would keep sending child orders forever.
3. **A reused flag.** The new Retail Liquidity Program code reused a flag (a setting on each order) that had formerly meant "use Power Peg."

On the new code, the flag meant "this is a Retail Liquidity Program order." On any server still running the old code, the same flag meant "run Power Peg."

### Step 3: The deployment error

Knight's SMARS ran on eight servers. In the days before August 1, a technician copied the new code to them manually. The new code reached seven of the eight. Nobody noticed that one server was still running the old code: there was no second-person review and no automated check that all servers matched.

That morning, before the market opened, the system sent automated emails to staff mentioning SMARS and an error message referring to Power Peg. The emails were not designed as alerts, and nobody acted on them.

### Step 4: The trigger — 9:30 am

When the market opened, Retail Liquidity Program orders arrived carrying the reused flag. On the eighth server, the flag switched on Power Peg. Because Power Peg could not see its fills, it kept sending child orders to buy or sell, far beyond what any parent order asked for.

Over roughly the next 45 minutes, according to the SEC, SMARS sent millions of orders into the market, resulting in over 4 million executions in 154 stocks — more than 397 million shares. By the time it was stopped, Knight had accidentally built positions of roughly \$3.5 billion long in 80 stocks and roughly \$3.15 billion short in 74 stocks: about \$6.65 billion of gross exposure it never intended to hold.

### Step 5: The fix that made it worse

Knight did not have a kill switch — an automated, one-button way to stop all order sending from the system (see Model Risk and Operational Risk, Step 7). Staff tried to diagnose the problem while it was running. At one point they **rolled back** the new code on the seven correctly updated servers, reasoning that the new release was the problem. But the Retail Liquidity Program orders were still arriving with the reused flag — and now all eight servers had the old code, so all eight started running Power Peg. The rollback spread the fault rather than containing it.

![Eight servers: at 9:30 one still runs old Power Peg code; after the rollback all eight do](/diagrams/stage-6/case-studies/04-knight-servers.svg)

### Step 6: The aftermath

Knight exited the unwanted positions the same day, reportedly by selling them to Goldman Sachs, and lost over \$460 million — more than it could absorb. Its share price fell by most of its value within two days. About a week later, a group of investors put in roughly \$400 million to keep it alive, taking a large share of the company. In 2013 Knight merged with another trading firm, Getco, and ceased to exist as an independent company.

In October 2013, the SEC fined Knight \$12 million for violating the **Market Access Rule**, which requires brokers to have risk controls that prevent erroneous orders and orders exceeding pre-set credit or capital limits from reaching the market. It was the first enforcement action under that rule.

### Step 7: Why an operational loss is different

Market risk scales with your positions and the market's volatility; your VaR model can estimate it. Operational risk scales with **how fast your systems can act without supervision**. A human trader who makes a mistake makes one wrong trade. An automated system that makes a mistake makes it thousands of times per second. The loss rate of Knight's malfunction was roughly \$10 million per minute (Example 2). At that rate, the difference between a two-minute response and a 45-minute response is the difference between a bad day and the end of the firm.

### Step 8: The quant lessons

- **Pre-trade checks are the last line of defense.** Position caps, notional caps, and message-rate limits that sit *outside* the strategy's code would have stopped the loop within seconds (Example 1; see Pre-trade checks in Model Risk and Operational Risk).
- **Have a kill switch, and use it first.** When something unexplained is happening, stop, then diagnose. Knight diagnosed while running.
- **Delete dead code, and never reuse flags or fields** for a new meaning. Code paths that "can't run" eventually do.
- **Automate deployment and verify it.** A manual copy to eight machines with no check is a process error waiting to happen (Problem 3).
- **Alerts must be designed as alerts.** Warnings buried in routine emails are not monitoring.
- **Rollback is not automatically safe.** Know what state you are rolling back *to*.

## Examples

Examples 1 and 2 use **stylized, illustrative numbers**, not a reconstruction of Knight's systems.

### Example 1: A position cap that catches a runaway loop

A buggy parent order should buy 1,000 shares in 100-share child orders, but, like Power Peg, it never counts its fills. A small risk gate outside the strategy caps the position per symbol and the message rate:

```python
class RiskGate:
    """Minimal per-symbol position cap and message-rate cap, failing closed."""
    def __init__(self, max_pos, max_msgs_per_sec):
        self.max_pos = max_pos
        self.max_rate = max_msgs_per_sec
        self.pos = {}
        self.msgs_this_sec = 0
        self.killed = False

    def allow(self, symbol, qty):
        if self.killed:
            return False
        self.msgs_this_sec += 1
        new_pos = self.pos.get(symbol, 0) + qty
        if self.msgs_this_sec > self.max_rate or abs(new_pos) > self.max_pos:
            self.killed = True          # stop everything, page a human
            return False
        self.pos[symbol] = new_pos      # assume the child order fills
        return True

# A buggy parent order: target 1,000 shares, but the loop never counts its fills.
gate = RiskGate(max_pos=5_000, max_msgs_per_sec=500)
target, sent = 1_000, 0
for i in range(10_000):                 # the bug: should stop once 1,000 are filled
    if not gate.allow("XYZ", 100):
        print(f"blocked at child order {i + 1}; position = {gate.pos['XYZ']}")
        break
    sent += 100
print(f"shares bought = {sent}, intended = {target}, kill switch = {gate.killed}")
```

```
blocked at child order 51; position = 5000
shares bought = 5000, intended = 1000, kill switch = True
```

The strategy still bought five times its target — the cap was set generously — but the damage stopped at 5,000 shares instead of continuing indefinitely. The key design choices: the check lives **outside** the buggy code, it trips a firm-wide stop rather than just rejecting one order, and it fails closed.

### Example 2: The cost of response time

Roughly \$460 million lost in roughly 45 minutes is a loss rate of about

$$\frac{460}{45} \approx 10.2 \text{ million dollars per minute}$$

Treating the loss rate as constant (a simplification):

| Time to stop | Approximate loss |
|---|---|
| 2 minutes | $2 \times 10.2 \approx 20$ million dollars |
| 5 minutes | $5 \times 10.2 \approx 51$ million dollars |
| 45 minutes | about 460 million dollars |

A 2-minute stop would have been a painful but survivable loss. Response time was the dominant risk parameter, not the bug itself.

### Example 3: Gross versus net exposure of the accident

The unintended positions were roughly \$3.5 billion long and \$3.15 billion short.

- Gross exposure: $3.5 + 3.15 = 6.65$ billion dollars.
- Net exposure: $3.5 - 3.15 = 0.35$ billion dollars long.

The small net figure hides the risk. If the whole market rises 1%, the book gains only about $0.01 \times 350 = 3.5$ million dollars. But if the 80 long stocks fall 1% while the 74 short stocks rise 1%, the loss is $0.01 \times 6{,}650 = 66.5$ million dollars. And exiting \$6.65 billion of positions in 154 stocks means paying spreads and market impact on the whole gross amount (see Slippage, Market Impact, and Execution Cost). The final loss of about \$460 million was roughly $460/6{,}650 \approx 6.9\%$ of the gross exposure.

## Problems

**Problem 1.** A malfunctioning algorithm loses money at a steady \$8 million per minute. The firm's equity is \$300 million. (a) How long until the loss equals the firm's equity? (b) How much is lost if an automated kill switch stops it after 90 seconds? (c) If a human must notice, diagnose, and act, taking 20 minutes?

**Problem 2.** A runaway system accumulates \$2 billion long and \$1.8 billion short across many stocks. (a) Compute gross and net exposure. (b) Compute the P&L if all stocks rise 2%. (c) Compute the P&L if the longs fall 2% and the shorts rise 2%. (d) Which number better describes the firm's risk?

**Problem 3.** A deployment requires a manual step on each of 8 servers, and each step independently has a 1% chance of being done wrong. (a) What is the probability that at least one server is wrong in a single deployment? (b) The firm deploys 50 times a year. What is the probability of at least one bad server in a year? (c) What does this imply?

**Problem 4.** Over roughly 45 minutes (2,700 seconds), the malfunction produced about 4 million executions. (a) What was the average execution rate per second? (b) A risk gate limits each strategy to 500 order messages per second. Would it have triggered? What else would you cap?

**Problem 5.** During the incident, engineers rolled back the new code on seven servers, which made things worse. State the general principle this violates, and describe what an incident procedure for an automated trading system should say to do first.

## Solutions

**Solution 1.** (a) $300/8 = 37.5$ minutes. (b) $1.5 \times 8 = 12$ million dollars. (c) $20 \times 8 = 160$ million dollars — over half the firm's equity. The automated stop turns a potentially fatal event into a manageable one.

**Solution 2.** (a) Gross $= 2 + 1.8 = 3.8$ billion dollars; net $= 2 - 1.8 = 0.2$ billion dollars long. (b) $0.02 \times 2{,}000 - 0.02 \times 1{,}800 = 40 - 36 = 4$ million dollars gain. (c) Loss $= 0.02 \times 2{,}000 + 0.02 \times 1{,}800 = 40 + 36 = 76$ million dollars. (d) The gross number. Net exposure only measures sensitivity to a uniform market move; a book of unintended, unhedged stock positions is exposed to every stock-specific move and to the full cost of liquidating the gross amount.

**Solution 3.** (a) $1 - 0.99^8 \approx 1 - 0.923 = 0.077$, about 7.7%. (b) $50 \times 8 = 400$ manual steps: $1 - 0.99^{400} \approx 0.982$, about 98%. (c) A rare-per-step manual error becomes near-certain over a year. The fix is not "be more careful" but removing the manual step: automated deployment, plus an automated check that every server runs the identical version before trading is allowed to start.

**Solution 4.** (a) $4{,}000{,}000/2{,}700 \approx 1{,}481$ executions per second on average — and each execution needs at least one order message, so the message rate was at least that high. (b) Yes, a 500-message-per-second cap would have tripped within the first second or so of abnormal activity. Other caps: maximum position per symbol, maximum gross and net notional per strategy and firm-wide, maximum number of symbols traded per minute, and a loss limit that stops the strategy after a given intraday loss.

**Solution 5.** The principle: **contain first, diagnose second**. Changing the system while it is actively misbehaving, based on an unconfirmed theory of the cause, can spread the fault. An incident procedure should say: (1) hit the kill switch — stop all new order messages from the affected system immediately, which requires that a kill switch exists and that operators are authorized to use it without asking permission; (2) cancel open orders; (3) assess and hedge or reduce the resulting positions; (4) only then diagnose, in a non-production environment; (5) restart only after a verified fix and a controlled, monitored restart.
