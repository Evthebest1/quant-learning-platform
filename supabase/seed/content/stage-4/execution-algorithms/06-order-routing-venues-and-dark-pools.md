---
title: "Order Routing: Venues, Fees, Dark Pools, and Information Leakage"
order: 6
est_minutes: 30
---

## Theory

In Market Microstructure (Stage 2) you met the landscape: many competing lit exchanges, maker-taker fees, dark pools that match at the midpoint, and the NBBO. That lesson described *what exists*. This one is about the decisions an execution system makes inside that landscape, thousands of times per order: where to send each child order, whether to take or post, whether to try the dark, and how to avoid telling the market what you are doing.

### Step 1: The layers of an execution system

Think of execution as three layers stacked on top of each other:

1. **The strategy** decides *what* to trade (the parent order).
2. **The execution algorithm** (TWAP, VWAP, POV, Almgren-Chriss) decides *when and how much*: "sell 3,000 shares in the next two minutes."
3. **The smart order router** (SOR) decides *where and how*: which venues, at which prices, with which order types.

Lessons 2–4 were about layer 2. This lesson is layer 3. A good schedule can be ruined by a bad router, which leaks information or pays needless fees on every slice.

![Three layers: strategy decides what, execution algorithm decides when and how much, smart order router decides where](/diagrams/stage-4/execution-algorithms/06-execution-layers.svg)

### Step 2: The all-in price

Recall maker-taker pricing: most lit venues charge a fee to orders that **take** liquidity (cross the spread) and pay a rebate to orders that **make** liquidity (rest in the book and get filled). Inverted venues do the reverse. Fees are small — typically a fraction of a cent per share — but they are per share, and they sit on top of prices quoted in whole cents.

So a router doesn't compare quoted prices; it compares **all-in prices**. For a buyer taking liquidity:

$$P_{\text{all-in}} = P_{\text{ask}} + \text{take fee}$$

A number: an ask of \$20.00 with a 0.3-cent take fee costs \$20.003 all-in, while an ask of \$20.00 on a venue that *pays* a 0.05-cent rebate to takers costs \$19.9995. On a \$20 stock, 0.35 cents is 1.75 bps — as large as the whole spread cost of many liquid names. For a high-turnover strategy, routing by all-in price is real money.

### Step 3: Take or post? Fill probability and adverse selection

For every child order, the router chooses between crossing the spread (certain fill, pay half-spread plus fee) and posting a limit order (save the spread and maybe earn a rebate, but the fill is uncertain).

The naive view is "posting is cheaper." The correct view weighs three things:

- **Fill probability.** A passive order fills only if someone trades against it. Where you sit in the queue (price-time priority from Stage 2) matters: a venue with a long queue at your price may never reach you.
- **Cost of not filling.** If the passive order doesn't fill, you must trade later, often after the price has moved away (you were buying and the price went up — which is exactly *why* nobody sold to you).
- **Adverse selection.** When a passive buy order *does* fill, it is disproportionately because a seller with information hit it, just before the price drops. You get filled most often when you would rather not have been.

The expected cost of posting is roughly

$$E[\text{cost}] = p \cdot (\text{cost if filled}) + (1 - p) \cdot (\text{cost of chasing later})$$

and the router posts only when this beats the certain cost of taking.

![Expected cost of posting falls with fill probability and beats the certain cost of taking above about 29%](/diagrams/stage-4/execution-algorithms/06-post-vs-take.svg)

### Step 4: Sweeping many venues at once

When a buyer needs more shares than the best venue displays, the router **sweeps**: it sends orders to several venues at the same time. Timing matters. Venues are at different physical distances and latencies; if the order to venue A arrives a millisecond before the one to venue B, fast market makers who see the fill on A can cancel or reprice their quotes on B before your second order gets there. The displayed liquidity "fades". Good routers time their messages so they arrive at all venues simultaneously, and they measure each venue's **fill rate**: the fraction of displayed size they actually receive when they try to take it.

### Step 5: Dark pools inside a routing decision

Dark pools offer two things: midpoint execution (saving the half-spread) and no pre-trade display (less impact). A typical router tries the dark first with small **immediate-or-cancel** (IOC) orders — orders that fill against whatever is resting at that instant and cancel the rest — or rests a hidden order at the midpoint while also working the lit market.

But dark pools are not uniformly safe:

- **Pinging leaks information.** Repeated small IOC orders probing many pools can be detected by other participants, who learn that a large buyer is looking.
- **Counterparty quality varies.** In some pools, the other side is mostly other institutions (benign). In others, fast traders post resting orders precisely to detect large orders and trade ahead of them in the lit market.
- **Minimum quantity** instructions ("only fill me for at least 5,000 shares") reduce the risk of being pinged with tiny fills that exist only to reveal you.

### Step 6: Measuring venue quality with markouts

How does a desk know which venues are toxic? It measures **markouts**: the move of the mid-price at a fixed time after each fill, from the trader's point of view:

$$\text{Markout}_h = s \cdot \frac{M_{t+h} - P_{\text{fill}}}{P_{\text{fill}}}$$

with $s = +1$ for a buy, $M_{t+h}$ the mid $h$ seconds after the fill, typically computed at several horizons (1 second, 10 seconds, 1 minute, 5 minutes). A negative markout means the price moved against you right after you traded: your counterparty knew something. Venues with consistently worse markouts get less flow in the routing table. This is adverse selection from Step 3, measured.

### Step 7: Information leakage and how to limit it

Every child order leaks a little: a visible limit order shows size and direction; a regular pattern (a 1,000-share buy every 30 seconds, as a naive TWAP would produce) is easy to spot. Once others infer there is a large buyer, they buy ahead of it and sell to it at higher prices. This is often the largest hidden cost of all, and it shows up in TCA as higher-than-expected impact.

Defences a desk builds into its router and algorithms:

- **Randomize** child order sizes and timing.
- **Display little.** Use iceberg (reserve) orders that show only a small part of the size, or hidden orders.
- **Choose counterparties.** Prefer venues and pools with good markouts; avoid pinging everything.
- **Don't be predictable in time.** Avoid trading at exactly the same second each interval, and avoid always crossing the spread at the same moment in the schedule.

### Step 8: How the desk uses it

The routing table — which venues to use, in what order, with what order types — is a living object, re-estimated from the desk's own fills and markouts. Brokers also have **best execution** obligations: they must be able to show that their routing aims for the best overall outcome for the client, not just the lowest fee or the biggest rebate for the broker. Transaction Cost Analysis (Lesson 7) is where all these routing effects are finally measured.

## Examples

### Example 1: Price-only versus fee-aware routing

Three venues display offers for the same stock. A buyer needs 10,000 shares. A price-only router sweeps by quoted price and a fixed venue order; a fee-aware router sorts by all-in price.

```python
import pandas as pd

# Displayed offers across venues for one stock; fees are per share to TAKE liquidity
book = pd.DataFrame({
    "venue":    ["A", "B", "C", "A", "B", "C"],
    "ask":      [20.00, 20.00, 20.00, 20.01, 20.01, 20.02],
    "size":     [3000, 2000, 1500, 4000, 5000, 6000],
    "take_fee": [0.0030, 0.0010, -0.0005, 0.0030, 0.0010, -0.0005],  # negative = rebate
})
book["all_in"] = book["ask"] + book["take_fee"]

def route(order, table):
    left, fills = order, []
    for _, row in table.iterrows():
        q = min(left, row["size"])
        if q > 0:
            fills.append((row["venue"], row["ask"], q, q * row["all_in"]))
            left -= q
    f = pd.DataFrame(fills, columns=["venue", "ask", "shares", "cost"])
    return f, f["cost"].sum() / f["shares"].sum()

naive = book.sort_values(["ask", "venue"])                      # price only, fixed venue order
smart = book.sort_values("all_in", kind="stable")                # price including fees
for name, table in [("price-only", naive), ("fee-aware", smart)]:
    fills, avg = route(10_000, table)
    print(f"{name:>10}: all-in avg {avg:.5f}  venues {fills['venue'].tolist()}")
```

```
price-only: all-in avg 20.00558  venues ['A', 'B', 'C', 'A']
 fee-aware: all-in avg 20.00487  venues ['C', 'B', 'A', 'B']
```

The fee-aware router takes the rebate venue first and, at the second price level, prefers B (0.1-cent fee) to A (0.3-cent fee). It saves 0.071 cents per share, about 7 dollars on this 10,000-share sweep, roughly 0.35 bps. Tiny per order — but a desk that trades billions of dollars a day saves millions a year.

### Example 2: Should this child order post or take?

You need to buy 1,000 shares. Bid \$20.00, ask \$20.02, mid \$20.01. Take fee 0.3 cents, post rebate 0.2 cents.

- **Take:** pay 20.02 plus 0.003, so the all-in cost against mid is 1.3 cents per share.
- **Post at the bid:** if it fills, you pay 20.00 minus the 0.002 rebate: 1.2 cents *better* than mid. Suppose the fill probability over the next minute is 60%. If it doesn't fill (40%), the price has typically moved up and you take at a new ask of 20.03 plus fee: 2.3 cents worse than the original mid.

Expected cost of posting, in cents: $0.6 \times (-1.2) + 0.4 \times 2.3 = -0.72 + 0.92 = 0.20$. That beats 1.3 cents for taking, so the router posts. If the fill probability fell below about 29% (Problem 2), taking would win.

### Example 3: Spotting a toxic dark pool

A desk compares 1-minute markouts on its midpoint buy fills in two dark pools. In pool X, fills at an average mid of \$50.00 are followed by an average mid of \$49.97 one minute later: markout $= (49.97 - 50.00)/50.00 = -6$ bps. In pool Y, the mid one minute later averages \$49.995: markout $-1$ bp. Both pools "saved the spread", but in pool X the desk's buy orders were filled just before the price fell — someone on the other side was consistently better informed, or was using the fills to detect the desk's order. The desk down-weights pool X in its router.

## Problems

**Problem 1.** Two venues both offer a stock at \$15.00. Venue P charges a take fee of 0.30 cents per share; venue Q pays takers a rebate of 0.10 cents per share. How much does routing 10,000 shares to Q instead of P save in dollars, and how many bps is that?

**Problem 2.** Using the numbers from Example 2 (take cost 1.3 cents, filled-posting gain 1.2 cents, unfilled-posting cost 2.3 cents), find the fill probability below which taking is cheaper than posting.

**Problem 3.** A desk sells at \$80.00 in a dark pool. One minute later the mid is \$80.12. Compute the 1-minute markout in bps from the seller's perspective and interpret it.

**Problem 4.** Why does a router try to make its sweep orders arrive at all venues at the same moment, rather than sending them one after another as fast as possible?

**Problem 5.** An inverted venue pays you to take liquidity and charges you to post. A passive buyer is choosing between posting on a normal maker-taker venue with a long queue and posting on an inverted venue with a short queue. What is the trade-off?

**Problem 6.** A naive algorithm buys by sending 500-share IOC orders to ten dark pools every ten seconds. Explain what a sophisticated counterparty might learn and how it could profit.

## Solutions

**Solution 1.** Difference per share: $0.0030 - (-0.0010) = 0.0040$ dollars, i.e. 0.4 cents. On 10,000 shares: 40 dollars. In bps: $10^4 \times 0.004/15 \approx 2.67$ bps. On a cheap stock, fee differences are large relative to price.

**Solution 2.** Posting's expected cost: $-1.2p + 2.3(1 - p) = 2.3 - 3.5p$. Set equal to 1.3: $3.5p = 1.0$, so $p \approx 0.286$. Below about 29% fill probability, take instead.

**Solution 3.** For a sell, $s = -1$: markout $= -1 \times (80.12 - 80.00)/80.00 = -0.0015$, i.e. $-15$ bps. The price rose right after the desk sold — the buyer on the other side was well informed (or the desk's selling was being detected and front-run elsewhere). Consistent negative markouts in a pool signal adverse selection.

**Solution 4.** If orders arrive one after another, the first fill is visible (to fast participants who watch trades on every venue) before the later orders arrive. Market makers on the remaining venues then cancel or raise their offers, so the displayed liquidity disappears before the router can take it, and the order ends up filling at worse prices. Synchronizing arrival times prevents that fade.

**Solution 5.** On the maker-taker venue, the posting buyer earns a rebate but may wait a long time at the back of the queue, with a lower fill probability and more exposure to the price moving away. On the inverted venue, posting costs a fee, but the short queue means a faster, more likely fill — and takers are attracted there by the rebate, bringing more counterparties. The router pays a small fee to jump the effective queue when the value of a quick fill (lower opportunity cost, less timing risk) outweighs the rebate given up.

**Solution 6.** The pattern is regular in size, timing and venues, so it is detectable: a counterparty resting small sell orders in several pools will see fills arriving every ten seconds from the same side, revealing a persistent large buyer. It can then buy in the lit market ahead of the algorithm and sell back to it at higher prices, or simply raise its offers. The algorithm pays through extra impact. Randomizing sizes and timing, using minimum-quantity instructions, and limiting which pools are pinged all reduce this leak.
