---
title: "A Commodity Supply Shock"
topic_tag: "trader-thinking"
---

A major processing facility that handles a meaningful share of a region's supply of some industrial commodity goes offline unexpectedly. No one yet knows for how long. The futures market has to reprice the commodity immediately, with incomplete information about how big the shortfall really is and how quickly it will be made up. Supply shocks are a useful lens because, unlike a demand-driven move that develops over weeks, they arrive suddenly and force every desk connected to the commodity to react within the same trading session.

## Step 1: The mechanics of the shock

Suppose a facility that normally supplies 8% of a region's output of a commodity halts production with no clear restart date. The futures curve, previously in a mild contango (later-dated contracts priced above the front month, reflecting storage costs and no scarcity), snaps into backwardation: the front month jumps because immediate supply is now scarce, while deferred months rise less because the market expects the shortfall to ease over time.

Say the front-month futures price gaps from \$80 to \$92 per unit, up 15%, at the open. For a trader short 200 contracts of 1,000 units each with no hedge, the mark-to-market loss is

$$
(92 - 80) \times 1{,}000 \times 200 = 2{,}400{,}000
$$

about \$2.4 million. If initial margin on the position was \$5,000 per contract, or \$1 million total, the loss exceeds the entire initial margin, triggering a variation margin call for the shortfall, \$1.4 million, due before the next session. This is the blunt, mechanical force behind why supply shocks generate forced buying: short positions with insufficient margin must either post more cash or buy back their contracts immediately, and the buying itself pushes the price up further.

## Step 2: The market maker

A commodity market maker's first job is simply keeping a two-sided market while genuinely not knowing the new fair value. In the minutes after the news, they typically:

- **Widen markets sharply** and quote smaller size, since the range of plausible fair values is wide until more information arrives about the outage's likely duration.
- **Watch related markets for information**, for example prices of substitute commodities, or futures on inputs used to produce the affected commodity, which can react faster and carry a signal about how the market is pricing the shortfall.
- **Manage settlement risk carefully.** A large, fast move triggers margin calls across the client base; a market maker who is also a clearing member has to think about counterparty risk, not just directional risk, in the hours after a shock like this.

## Step 3: The options trader

An options trader on the commodity sees the shock show up first in skew. Before the outage, options skew might have been fairly balanced or tilted toward downside puts (a common pattern when the main risk investors hedge is a demand-driven price drop). After a supply shock, the risk investors most want to hedge flips to the upside: consumers of the commodity who need to protect against further price spikes bid up call options, and skew shifts toward calls, often within the same session.

Implied volatility rises across the board, but unevenly. Near-dated options, which are directly exposed to how long the outage lasts, typically see the sharpest volatility increase, while longer-dated options move less, since a temporary supply disruption is expected to resolve well before those contracts expire. An options trader who was short front-month volatility going into the news, a position that looked cheap to run in the calm contango regime, now owns both a directional loss and a volatility loss at the same time, the same two-sided pain seen whenever a short-gamma, short-vega book meets a sudden shock.

## Step 4: The stat-arb PM

Commodity-related stat-arb strategies often trade relationships between related contracts: calendar spreads between near and far months, crack-spread-style relationships between a raw commodity and its refined products, or cross-commodity spreads between substitutable goods. A supply shock concentrated in one specific commodity and one specific point on the curve breaks exactly these relationships, since the near month is affected far more than the far month, and substitutes are affected far less than the commodity in shortage.

A calendar spread that had traded in a tight, predictable range for months can move several multiples of its normal daily range in a single session as the curve flips from contango to backwardation. The PM's response mirrors the general playbook for a broken relationship: recognize that the spread's normal statistical behavior no longer applies while the shock is being priced in, reduce size rather than trade the dislocation as if it were routine mean-reversion, and wait for the outage's likely duration to become clearer before treating the new curve shape as the new normal.

## Step 5: The macro trader

For a macro trader, a supply shock in a commodity that is a meaningful input cost, energy or a widely used industrial metal, for example, has implications well beyond the commodity market itself. A sustained price spike raises input costs across the economy, which can show up in inflation expectations and shift how a central bank is expected to respond. If the affected region is also a major exporter of the commodity, its currency can strengthen on the terms-of-trade improvement, even as the shock is bad news for commodity importers elsewhere.

The macro trader's read depends heavily on expected duration: a shock expected to resolve within weeks is mostly a commodity-desk story, priced almost entirely into the front of the futures curve. A shock that looks structural, where the facility or supply source may be offline for an extended period, gets priced further out the curve and starts showing up in inflation-linked instruments and the currencies of both the affected exporter and major importers.

## Step 6: What ties it together

Every desk is answering a version of the same two questions: how large is the shortfall, and how long will it last. The market maker and options trader are pricing the first hours and days of uncertainty; the stat-arb PM is managing relationships that assumed a stable curve shape; the macro trader is asking whether this is a commodity-desk event or an economy-wide one. Getting the duration question right, more than the initial price reaction, is usually what separates a profitable read of a supply shock from an expensive one.

## Takeaways

- A facility outage removing 8% of regional supply can flip a futures curve from contango to backwardation within one session.
- A 15% gap from \$80 to \$92 on a 200-contract short position produces a \$2.4 million mark-to-market loss, well above a \$1 million initial margin, forcing a real cash margin call.
- Options skew typically flips from put-favoring to call-favoring after a supply shock, as hedging demand shifts from consumers of the commodity to its buyers.
- Calendar spreads and cross-commodity relationships can move many multiples of their normal range as the shock repriced the curve.
- Duration, not just size, determines whether a shock stays a commodity-desk story or becomes a macro one, through inflation expectations and exporter currencies.
