---
title: "Earnings Day Through a Trader's Eyes"
topic_tag: "trader-thinking"
---

A mid-sized company is reporting quarterly earnings tomorrow after the close. The stock trades at \$100. To someone outside the industry this looks like a coin flip: good numbers, stock goes up; bad numbers, stock goes down. To a trading desk, the direction is usually the least interesting part. The real questions are how big the move will be, how much the market is already charging for that move, and who is positioned on which side of it. This article walks through how three different desks think about the same event.

## Step 1: Read the price of the move

The first thing an options trader looks at is not the news. It is the at-the-money straddle that expires right after the announcement: one call and one put, both struck at \$100. Say the straddle costs \$7.20.

A straddle pays off the absolute size of the move, whichever direction it goes. So its price is a direct, tradable estimate of the expected move. A useful rule of thumb: for a roughly normal move, the expected absolute move is about 0.8 times the standard deviation, and an at-the-money straddle costs about that much. So

$$
\text{implied move} \approx \frac{\text{straddle}}{S} = \frac{7.20}{100} = 7.2\%
$$

The market is saying: "we expect the stock to move about 7.2% in either direction." Because it is 0.8 of a standard deviation, the implied one-standard-deviation move is roughly $7.2 / 0.8 = 9\%$.

This number is the anchor for everything else. A trader who says "the stock will jump on earnings" has said nothing useful. A trader who says "I think the stock will move 11%, and the market is only pricing 7.2%" has a trade.

## Step 2: Compare implied to realized

Now the trader pulls the history. Over the last eight reports, the stock's next-day moves were: +4.1%, −6.8%, +2.3%, +9.5%, −3.0%, +5.2%, −1.8%, +4.9%. The average absolute move is 4.7%.

So the market is pricing 7.2%, and history says 4.7%. That gap is typical. Options on earnings usually trade at a premium to what actually happens, because the people buying them (hedgers, speculators who want a lottery ticket) are less price-sensitive than the people selling them. That premium is the "volatility risk premium" you meet in the Options, Greeks and Volatility module.

But the trader does not immediately sell the straddle. Eight data points is a tiny sample, and one of them was a 9.5% move. Before acting, they ask:

- **Has something changed?** A new CEO, a pending guidance change, or a business that is now more uncertain than it was two years ago can justify a bigger move than history shows.
- **What do peers look like?** If a similar company reported last week and moved 12%, the market may be reasonably marking this one up.
- **What does a loss look like?** Selling the straddle at \$7.20 makes \$3.20 if the stock moves 4%, but loses \$3.80 if it moves 11%. The payoff is capped on the upside and open on the downside.

That asymmetry is the whole story of short volatility: many small wins, occasional large losses. Sizing matters more than the edge.

## Step 3: The market maker's view

The options market maker does not have an opinion on the company. Their job is to quote both sides and manage the risk that lands on their book.

Before earnings, their main concern is **inventory**. If customers have been buying calls all week, the market maker is short calls. They hedge the delta by buying stock, but they are still short gamma and short vega into the event. That means:

- A big move in either direction hurts them, because their hedge is always behind the move.
- After the announcement, implied volatility collapses (the "vol crush"). The uncertainty has been resolved, so options on the following weeks lose value overnight. Being short vega into the event helps them here.

So the market maker widens quotes into the event, skews prices to attract trades that offset their inventory, and keeps size small. After the number comes out, the stock often gaps at the open, and the market maker's first job is to re-hedge delta at whatever price is available. This is also where the Market Making Mechanics module's point about adverse selection gets real: the people trading right before a big event are more likely to know something.

## Step 4: The stat-arb PM's view

A statistical arbitrage PM runs a book of hundreds of positions, usually long some stocks and short others in a way that cancels out market and sector exposure. For them, an earnings announcement is mostly a **risk to be controlled**, not an opportunity.

Their model predicts small, steady returns from things like short-term reversal or relative value against peers. An earnings move of 7% is noise that overwhelms a signal worth a few basis points. So many stat-arb books do one of three things:

1. Cut positions in names reporting in the next day or two.
2. Keep them, but reduce size so no single report can move the book much.
3. Run a separate, dedicated "post-earnings drift" signal. There is a long-studied tendency for stocks with big positive surprises to keep drifting up over the following weeks, and vice versa. The PM might trade this, but only after the announcement, once the surprise is known.

The key point: the stat-arb PM does not try to predict the number. They try not to be hurt by it, and then trade the market's slow reaction to it.

## Step 5: After the print

The number comes out. Revenue beats, but guidance for next quarter is cut. The stock opens down 5%.

- The options seller who sold the straddle at \$7.20 made \$2.20 on a 5% move. The vol crush also helped anything with later expiries.
- The market maker re-hedges at the open, probably losing a little on gamma but gaining on vega.
- The stat-arb PM checks the surprise against their drift model. A guidance cut tends to be a stronger signal than a revenue beat, so the model may lean short for the next few weeks.

Notice what nobody did: nobody "called" earnings. Each desk turned the event into a question about price, risk, and positioning that they could actually answer.

## Takeaways

- The straddle price divided by the stock price gives the market's implied move. Start there, not with the news.
- Compare implied to historical realized moves, but respect how small the sample is and whether the business has changed.
- Short straddles earn a premium most of the time and lose big occasionally. Size for the bad case.
- Market makers care about inventory, gamma and the post-event vol crush, not about direction.
- Stat-arb books usually reduce risk into earnings and trade the drift afterward.
