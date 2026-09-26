---
title: "Toxic Flow and Order-Flow Analysis"
order: 5
est_minutes: 30
---

## Theory

Lesson 2 proved that informed traders cost market makers money, but in that model nobody could tell informed from uninformed. In practice you can partly tell — not trader by trader, but statistically, by venue, by client, by order type, by time of day. This lesson covers the tools desks use: **markouts** to measure how bad a fill was after the fact, **flow toxicity** as the name for the problem, and **VPIN**-style imbalance measures as an early-warning signal.

### Step 1: A fill's quality is revealed by what happens next

At the moment of a fill you earn the half-spread against the mid (Lesson 1). But what matters is the price a little later. If you bought at 49.99 with the mid at 50.00, and ten seconds later the mid is 49.96, you have in effect bought at 0.03 above where the stock now trades. The spread you "earned" turned into a loss.

The **markout** at horizon $h$ measures exactly this. For a fill at price $P$ on side $s$ ($s = +1$ if you bought, $-1$ if you sold), with mid $m_{t+h}$ at time $h$ after the fill:

$$\text{markout}(h) = s\,(m_{t+h} - P)$$

It is the PnL per share of the fill if you had marked it to mid $h$ seconds later. At $h = 0$ it equals the half-spread. As $h$ grows it captures how the price moved against or with you.

The example above: $s = +1$, $P = 49.99$, $m_{t+10} = 49.96$, so the 10-second markout is $49.96 - 49.99 = -0.03$.

### Step 2: The markout curve

A single fill's markout is mostly noise. The signal appears when you *average* markouts over thousands of fills and plot the average against horizon: 0 seconds, 1 second, 10 seconds, a minute, five minutes. This **markout curve** is one of the most-watched charts on any market-making desk.

Two shapes matter:

- **Flat curve.** Starts at the half-spread and stays there. The counterparties had no information on average; you kept your spread. This is **benign** flow.
- **Falling curve.** Starts at the half-spread, then falls, often below zero. The price systematically moves in the direction the counterparty traded. This is **toxic** flow: trading against it loses money on average.

The horizon at which the curve flattens out tells you *how fast* the information gets into the price. A curve that drops within a second signals very fast, latency-driven traders; a curve that keeps drifting over minutes signals slower, research-driven information.

![Markout curves after a fill: benign flow stays at +1 cent while toxic flow falls to âˆ’2 cents within minutes](/diagrams/stage-4/market-making-mechanics/05-markout-curves.svg)

### Step 3: Flow toxicity — segment and price it

**Flow toxicity** is the degree to which a stream of orders adversely selects the liquidity provider. The practical lesson from Lesson 2 is that uninformed flow pays for informed flow. So market makers try to *segment*: split flow by source and price each segment according to its own markouts.

Real examples:

- **Retail flow.** Individual investors' orders are, on average, uninformed about the next few minutes, so their markouts are close to flat. This is why wholesale market makers pay brokers for the right to execute retail orders (payment for order flow) and can still offer them prices inside the exchange spread.
- **Venue analysis.** A desk computes markouts separately for each exchange and dark pool. A venue with persistently negative markouts gets wider quotes, smaller size, or none at all.
- **Client tiering.** Bank FX and bond desks track markouts per client. Clients whose trades are consistently followed by adverse moves get wider prices ("skewed pricing") or are asked to trade differently.

### Step 4: Fill quality — you get filled most when you least want to

A painful statistical fact: **fills and bad markouts are positively related.** When the price is about to fall, sellers rush in and your bid gets hit a lot. When it is about to rise, nobody sells to you. So conditional on getting filled, the price is more likely to be moving against you. Market makers call this "the winner's curse" of passive trading.

This is why **fill rate** alone is a dangerous metric. A strategy that proudly doubles its fill rate by quoting more aggressively may simply be absorbing more toxic flow. The right metric pairs the two: fill rate *and* markout per fill, or better, total markout PnL at a horizon long enough for information to be absorbed.

### Step 5: Detecting toxicity in real time — order-flow imbalance and VPIN

Markouts are measured after the fact. Can we see toxicity coming? The Lesson 2 model says informed traders all trade on the same side, so toxic periods should show **one-sided order flow**: buys far outnumbering sells, or the reverse.

The **VPIN** measure (Volume-Synchronized Probability of Informed Trading, proposed by Easley, López de Prado and O'Hara) turns this into a number:

1. Cut the trading stream into **volume buckets** of equal size $V$ (say, every 50,000 shares), rather than equal clock time. Busy periods produce many buckets, quiet ones few.
2. In each bucket, classify volume as buyer-initiated $V^B$ or seller-initiated $V^S$ (with $V^B + V^S = V$).
3. Average the absolute imbalance over the last $n$ buckets:

$$\text{VPIN} = \frac{1}{nV}\sum_{\tau=1}^{n} \left| V^B_\tau - V^S_\tau \right|$$

VPIN runs from 0 (perfectly balanced flow) to 1 (entirely one-sided). A worked number: five buckets of 10,000 shares with buy volumes 5,200, 6,100, 7,800, 8,500 and 9,000. Imbalances $|2V^B - V|$ are 400, 2,200, 5,600, 7,000 and 8,000, summing to 23,200. VPIN $= 23{,}200/50{,}000 = 0.464$, and it is clearly rising.

Its authors argued VPIN was elevated in the hours before the May 2010 Flash Crash; other researchers disputed how much predictive power it adds beyond volume and volatility. Treat it as a well-known example of a family of **order-flow imbalance** signals rather than a magic indicator. Desks use many such features — trade imbalance, quote imbalance at the top of the book, sweeps across several levels — as inputs to decide when to widen, skew, or step back.

![Five volume buckets of 10,000 shares turning increasingly buyer-dominated, giving VPIN of 0.464](/diagrams/stage-4/market-making-mechanics/05-vpin-buckets.svg)

### Step 6: What a desk does with all this

The workflow ties the module together:

1. **Measure**: markout curves by venue, client, order size, time of day.
2. **Price**: widen or shrink size where markouts are bad (the adverse-selection term of Lesson 2 made empirical).
3. **Predict**: short-horizon signals (imbalance, VPIN-like measures, moves in related instruments) shift the quote centre in the direction the price is likely to go — a second skew on top of Lesson 4's inventory skew.
4. **Review**: the adverse-selection line in the PnL decomposition (Lesson 7) tells you whether it worked.

## Examples

### Example 1: Markouts on one fill

You sell 500 shares at 20.05 when the mid is 20.04. One second later the mid is 20.045; 60 seconds later it is 20.07. With $s = -1$:

- $h = 0$: $-(20.04 - 20.05) = +0.01$ per share, \$5 in total.
- $h = 1$s: $-(20.045 - 20.05) = +0.005$, \$2.50.
- $h = 60$s: $-(20.07 - 20.05) = -0.02$, a \$10 loss.

The buyer knew something, or at least behaved as if they did.

### Example 2: Markout curves for benign and toxic flow

Simulate fills from two client types, both paying a half-spread of 0.01. For the informed type, the mid moves 0.03 in the client's direction after the trade, on a timescale of about 10 seconds; both types also see random mid noise.

```python
import numpy as np

rng = np.random.default_rng(5)
n = 50_000                       # fills per client type
half_spread = 0.01               # we earn this vs mid at the moment of the fill
alpha, tau = 0.03, 10.0          # informed flow: price moves 0.03 their way, ~10s timescale
noise = 0.005                    # mid noise per sqrt(second)
horizons = [0, 1, 10, 60, 300]   # seconds after the fill

def markouts(informed):
    d = rng.choice([-1, 1], size=n)          # +1 = client buys (we sell)
    out = []
    for h in horizons:
        drift = alpha * (1 - np.exp(-h / tau)) if informed else 0.0
        move = d * drift + rng.normal(0, noise * np.sqrt(h), size=n)
        out.append(np.mean(half_spread - d * move))  # our PnL per share vs mid at t+h
    return out

print("horizon  " + "  ".join(f"{h:>6}s" for h in horizons))
for name, inf in [("retail  ", False), ("informed", True)]:
    row = "  ".join(f"{m:+.4f}" for m in markouts(inf))
    print(f"{name} " + row)
```

```
horizon       0s       1s      10s      60s     300s
retail   +0.0100  +0.0100  +0.0101  +0.0100  +0.0095
informed +0.0100  +0.0071  -0.0088  -0.0201  -0.0201
```

Both curves start at the half-spread. The retail curve stays flat (the small wiggles are noise). The informed curve crosses zero within ten seconds and settles near $0.01 - 0.03 = -0.02$. At $h = 0$ the two types are indistinguishable; only the markout curve separates them — which is why desks cannot judge flow by fill price alone.

### Example 3: Venue decision

A desk's 60-second markouts over a month: Venue A, +0.004 per share on 1 million shares; Venue B, −0.003 per share on 3 million shares. Total markout PnL: $4{,}000 - 9{,}000 = -5{,}000$. Venue B does three times the volume but destroys all of Venue A's profit and more. Options: stop quoting on B, quote smaller size there, or quote B 0.004 wider on each side (which would lower B's volume but, if its toxic flow is price-insensitive, may still leave it negative). The measured markouts, not the volume, drive the decision.

## Problems

**Problem 1.** You buy 1,000 shares at 35.20 when the mid is 35.21. The mid is 35.215 after 1 second and 35.17 after 60 seconds. Compute the markouts per share and in dollars at 0, 1 and 60 seconds.

**Problem 2.** Four volume buckets of 20,000 shares have buyer-initiated volumes of 10,400, 9,000, 14,000 and 16,500. Compute VPIN over these four buckets.

**Problem 3.** A strategy change doubles your fill rate, and average 0-second markout stays at +0.005 per share, but the average 60-second markout falls from +0.002 to −0.001. Previously you traded 1 million shares a day. Compare daily markout PnL at 60 seconds before and after. Was the change good?

**Problem 4.** Explain in terms of Lesson 2's model why a wholesaler can pay a broker for retail order flow and still profit, while offering those clients better prices than the exchange quote.

**Problem 5.** In the Example 2 code, what would the informed markout at 300 seconds converge to if `alpha` were raised to 0.05 (with the half-spread unchanged)? What half-spread would a market maker need to break even on that flow alone at 300 seconds?

## Solutions

**Solution 1.** $s = +1$, $P = 35.20$. At 0s: $35.21 - 35.20 = +0.01$, \$10 in total. At 1s: $35.215 - 35.20 = +0.015$, \$15. At 60s: $35.17 - 35.20 = -0.03$, a \$30 loss. The seller was ahead of a decline.

**Solution 2.** Imbalances $|2V^B - V|$: $|20{,}800 - 20{,}000| = 800$, $|18{,}000 - 20{,}000| = 2{,}000$, $|28{,}000 - 20{,}000| = 8{,}000$, $|33{,}000 - 20{,}000| = 13{,}000$. Sum 23,800. VPIN $= 23{,}800/(4 \times 20{,}000) = 0.2975$. The last two buckets are increasingly buyer-dominated, so a desk would watch this rise closely.

**Solution 3.** Before: $1{,}000{,}000 \times 0.002 = 2{,}000$ per day. After: $2{,}000{,}000 \times (-0.001) = -2{,}000$ per day. The change turned a \$2,000 daily gain into a \$2,000 loss. The unchanged 0-second markout hid the problem: the extra fills were disproportionately toxic, the Step 4 winner's curse.

**Solution 4.** In Lesson 2, the spread exists to pay for losses to informed traders; its size scales with the informed fraction $\mu$. Retail flow has a very low $\mu$ over short horizons, so the zero-profit spread for that flow alone is much narrower than the exchange spread, which is set for a mix including informed traders. The wholesaler can quote retail clients inside the exchange spread (price improvement), still earn more than its adverse-selection cost on that flow, and pay part of the surplus to the broker.

**Solution 5.** Markout converges to $0.01 - 0.05 = -0.04$ per share. To break even at 300 seconds, the half-spread must cover the full 0.05 move, so a half-spread of 0.05 — five times wider than for benign flow. This is exactly Lesson 2's point: the spread charged against a flow should match its information content.
