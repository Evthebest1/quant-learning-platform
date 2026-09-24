---
title: "Why the Volatility Smile Exists"
topic_tag: "derivatives"
---

If Black-Scholes were literally true, every option on the same stock with the same expiry would have the same implied volatility. The model assumes one constant volatility, so backing it out of any strike should give the same number. Look at real option prices and you get something else: implied volatility changes with strike, often dramatically. Plot it against strike and you get a curve called the smile (or, for stock indices, a lopsided version called the skew). The smile is not a bug in the market. It is the market telling you, in the only language Black-Scholes allows, that the model's assumptions are wrong.

## What the curve looks like

Take a stock index at 100 and one-year options. A typical pattern might look like this (hypothetical numbers):

| Strike | Implied vol |
|---|---|
| 80 | 30% |
| 90 | 24% |
| 100 | 20% |
| 110 | 18% |

Low strikes, meaning out-of-the-money puts, carry much higher implied volatility than at-the-money options. That downward slope from left to right is the equity skew. In some markets, like foreign exchange, the curve rises on both sides and looks more like an actual smile.

What does 30% versus 20% mean in money? Price the 80-strike put (zero rates, one year) both ways:

- At a flat 20% volatility, Black-Scholes says the put is worth about \$1.19.
- At its skewed 30% volatility, it trades at about \$3.53.

The market charges roughly three times what the flat-volatility model would. The skew is not a small correction. For deep out-of-the-money options it is most of the price.

## Reason 1: returns have fat tails

Black-Scholes assumes log returns are normally distributed. Under that assumption, with 20% volatility, the probability of the index finishing below 80 in a year is about 15%, and bigger crashes become vanishingly unlikely very fast. A 25% one-day drop, which has happened in real markets, is essentially impossible under a normal distribution with typical daily volatility.

Real return distributions have fatter tails: extreme moves happen far more often than the bell curve predicts. If big moves are more likely than the model thinks, options that pay off only on big moves (far out-of-the-money puts and calls) are worth more than the model says. The only way to make Black-Scholes produce those higher prices is to feed it a higher volatility at those strikes. Fat tails on both sides produce a symmetric smile.

## Reason 2: markets crash down, not up

Equity indices have an asymmetric personality. They tend to grind up slowly and fall fast. The biggest daily moves in stock index history are overwhelmingly on the downside. In statistical terms, returns are negatively skewed.

That asymmetry makes low-strike puts more valuable than high-strike calls at the same distance from the money, which tilts the smile into a skew: high implied volatility on the left, lower on the right.

## Reason 3: volatility rises when prices fall

There is also a dynamic effect. When stocks fall, volatility tends to rise. One story is leverage: as a company's equity value drops, its debt becomes a larger share of the firm, so the equity becomes riskier. Another is behavioral: falling markets bring forced selling, margin calls and panic, all of which increase the size of daily moves.

Either way, the result is that in the states of the world where a low-strike put pays off, volatility is high. The put gains from the price drop and from the volatility spike at the same time. Buyers are willing to pay for that double benefit, and sellers demand to be paid for the double risk.

## Reason 4: supply and demand for protection

Finally, there is plain supply and demand. Institutions that hold stocks buy puts to protect their portfolios. Relatively few natural sellers are comfortable writing crash insurance in size. Heavy, persistent demand for downside puts pushes their prices up. On the other side, many investors sell upside calls to generate income (covered-call writing), which pushes upside implied volatility down. Both forces steepen the skew.

## A brief history lesson

The equity skew was relatively mild before the 1987 crash, when a major index fell over 20% in a single day. After that, the market repriced the probability of sudden crashes, and a steep skew became a permanent feature of index options. Traders sometimes call this "crash-o-phobia." Whatever the exact mix of causes, the lesson is that option prices embed the market's collective memory of disasters.

## What the smile means for you

A few practical consequences:

- **There is no single "implied volatility" for a stock.** When someone quotes one number, they usually mean at-the-money. Always ask which strike and expiry.
- **Out-of-the-money puts are expensive for a reason.** Buying crash protection means paying the skew. Selling it means collecting the skew and holding the tail risk.
- **Models must fit the smile.** Any serious pricing model for exotic options (local volatility, stochastic volatility, jump models) is first calibrated so that it reproduces the observed smile. Pricing a barrier option with one flat volatility can be badly wrong.
- **The shape moves.** The skew steepens in stress and flattens in calm markets. Trading "the skew" (for example, buying puts and selling other puts against them) is a trade on the shape of the distribution, not the level of volatility.

The "Options, Greeks & Volatility" and "Exotic & Structured Products" modules go deeper into how models are calibrated to the smile.

## A useful mental model

Think of implied volatility as a correction factor. Black-Scholes is a simple, wrong model that everyone agrees to use as a quoting convention, like quoting a bond by its yield instead of its price. The smile is the table of corrections needed to make that simple model match reality at every strike. A steep left side says "the market fears crashes more than a bell curve does." A raised right side says "big rallies are also possible." The smile is a picture of the market's view of the whole return distribution, drawn on a volatility scale.

## Takeaways

- Under Black-Scholes, implied volatility should be the same at every strike; in practice it varies, forming a smile or skew.
- Equity indices show a skew: out-of-the-money puts carry much higher implied volatility than calls.
- Causes include fat tails, downside crashes, volatility rising as prices fall, and strong demand for protection.
- The smile can dominate the price of far out-of-the-money options (in our example, the 80 put costs about three times its flat-vol value).
- Any model used for serious pricing must be calibrated to reproduce the smile.
