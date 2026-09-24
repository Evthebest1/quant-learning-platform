---
title: "When Volatility Spikes: A Desk-by-Desk Walkthrough"
topic_tag: "trader-thinking"
---

It is a quiet Tuesday. A broad equity volatility index has been sitting around 14 for weeks, which corresponds to the market expecting roughly 14% annualized volatility. By lunchtime, on some combination of bad headlines and forced selling, the index is at 30. The equity market is down 4%. No single piece of news explains the size of the move. This is a volatility spike, and it tests every desk's risk management at the same time.

## Step 1: What a vol spike actually is

Two things happen together in a spike:

1. **Realized volatility jumps.** Prices move more, minute to minute, than they did yesterday.
2. **Implied volatility jumps.** Option prices rise because the market now expects bigger moves in the future, and because people rush to buy protection.

These two are linked but not identical. Implied vol usually overshoots on the way up: people pay almost anything for puts during a panic. That overshoot is where some traders make money later, and where others lose a lot of money right now.

A third effect matters just as much: **correlations go up.** In calm markets, individual stocks move somewhat independently. In a spike, almost everything falls together. Diversification, which you rely on in normal times, partially disappears exactly when you need it.

## Step 2: The options market maker

The options market maker is the desk most directly in the line of fire. Customers have spent months buying out-of-the-money puts as insurance and selling calls to earn income, so the market maker is typically **short gamma and short vega** on the downside.

Short gamma means that as the market falls, the market maker's delta moves against them. They have to sell more of the underlying into a falling market to stay hedged, locking in losses. A useful approximation for the gamma loss on a move of $\Delta S$ is

$$
\text{P\&L}_{\text{gamma}} \approx \tfrac{1}{2}\,\Gamma\,(\Delta S)^2
$$

Say the book's gamma is −2,000 shares per dollar of move (every 1-point drop makes them 2,000 shares longer, so they must sell 2,000 more to stay hedged). A 5-point move costs about $\tfrac12 \times 2000 \times 25 = 25{,}000$ in hedging losses, and that is before any vega effect.

Then vega. If the book is short 50,000 per vol point and implied vol rises 16 points, that is an 800,000 mark-to-market loss. Vega is usually the bigger number in a spike.

So the market maker does what the textbook says and what feels terrible: they **widen quotes**, **buy back some short options** even at inflated prices to cut risk, and **hedge more often** to control the gamma bleed. Their priority is surviving the day with capital intact, not optimizing P&L.

## Step 3: The macro trader

The macro trader looks at the spike and asks: is this the start of something, or an overreaction?

The questions they work through:

- **Is there a fundamental cause?** A credit event, a policy mistake, a real shock to growth. If yes, the spike may be the first leg of a larger move.
- **Is it positioning?** If the market had been calm for months and many funds were running leverage on low-vol assumptions, a small shock can force selling that feeds on itself. That kind of spike often reverses once the forced sellers are done.
- **What are other markets saying?** If government bonds are rallying hard, credit spreads are blowing out and safe-haven currencies are strengthening, the market believes this is a genuine risk-off event. If equities are down but credit is calm, it may be more of an equity-only positioning story.

A macro trader might buy protection early in the move, or, if they believe it is a positioning flush, sell expensive implied vol once the panic peaks. What they avoid is making that call while prices are still moving 1% every few minutes and they have no information advantage.

## Step 4: The stat-arb PM

The stat-arb PM runs a book that is supposed to be market-neutral. On a spike day, three problems appear:

**Correlations break the hedges.** The book's risk model was estimated in a calm period. When correlations jump, positions that looked offsetting start moving together, and the book's real risk is much larger than the model says. The Risk Management in Practice module calls this model risk: your risk number is only as good as the period it was estimated on.

**Crowded factors unwind.** If many funds share similar positions, deleveraging by one forces selling that hurts all of them. A stat-arb book can lose money on a day when the market is down 4% even though it is "neutral," simply because its longs are other funds' longs.

**Leverage limits bind.** When volatility doubles, a book sized for 14% vol now carries roughly twice the risk. If the fund targets a fixed risk level, the PM must cut gross exposure, which means selling longs and buying back shorts into a disorderly market.

The disciplined response is to reduce size in a controlled way (not all at once), keep a close eye on liquidity, and not second-guess the risk limits. Rules made in calm conditions exist precisely for moments like this.

## Step 5: After the spike

Two days later, the volatility index is back to 22. The equity market has recovered half its losses. Looking back:

- The market maker lost money on the day but survived because they cut risk early.
- The macro trader who sold vol near the peak made money; the one who bought puts at the top lost some of it.
- The stat-arb PM lost on the unwind, cut size, and will scale back up as volatility normalizes.

The common thread: every desk needed a plan written before the spike. Deciding your response while prices are in free fall is how accounts blow up.

## Takeaways

- A vol spike means higher realized vol, higher implied vol and higher correlations all at once.
- Market makers are usually short downside gamma and vega, so spikes hit them hardest; vega is often the bigger loss.
- Gamma loss is roughly $\tfrac12 \Gamma (\Delta S)^2$: it grows with the square of the move.
- Macro traders check whether a spike is fundamental or positioning-driven by looking across bonds, credit and currencies.
- Risk models fitted to calm periods understate risk in a spike; pre-set limits exist so you do not have to improvise.
