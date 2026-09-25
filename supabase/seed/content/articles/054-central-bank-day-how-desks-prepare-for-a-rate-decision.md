---
title: "Central Bank Day: How Desks Prepare for a Rate Decision"
topic_tag: "trader-thinking"
---

A central bank will announce its policy rate decision at 2:00 pm, followed by a press conference half an hour later. The current rate is 4.00%. Economists are split between holding and cutting by 0.25 percentage points. For most of the day, markets are quiet. Then, in a few minutes, rates, currencies, equities and volatility all reprice at once. This is one of the most concentrated risk events in finance, and every desk treats it differently.

## Step 1: What is priced in?

The single most important idea for central bank day: **markets move on the surprise, not the decision.** If everyone expects a cut and the bank cuts, very little happens. If everyone expects a cut and the bank holds, the move can be violent.

So a macro trader starts by extracting the market's expectation from interest rate futures. Many short-term rate futures are quoted as 100 minus the expected policy rate over the contract period. Suppose the relevant contract implies an expected rate of 3.90% after the meeting. There are only two realistic outcomes: stay at 4.00% or cut to 3.75%. If $p$ is the probability of a cut:

$$
3.90 = p \times 3.75 + (1 - p) \times 4.00 \quad\Rightarrow\quad p = \frac{4.00 - 3.90}{0.25} = 0.40
$$

The market is pricing a 40% chance of a cut. (In practice there are wrinkles: a contract may average the rate over a month in which the meeting falls mid-way, and there can be a small risk premium. Real desks adjust for both. The logic is the same.)

Now the trader has something concrete. A cut is a moderate surprise (60% of the market was leaning the other way). A hold is a smaller surprise. The reaction will be asymmetric, and a trader can estimate roughly how big each reaction should be from past meetings with similar surprises.

## Step 2: The macro trader's decision

The macro trader has three choices: take a view, trade the reaction, or stay flat.

**Taking a view.** If they think the probability of a cut is really 70%, not 40%, they can receive rates (a position that profits if rates fall) in the front end of the curve. The expected profit comes from the gap between their 70% and the market's 40%. The risk is being wrong on a binary event, so they size it assuming they lose the full move.

**Trading the second-order stuff.** Often more interesting than the decision is the guidance. A cut delivered with a message of "this is one and done" can make longer rates rise even as short rates fall. Many macro traders focus on the shape of the curve (the difference between 2-year and 10-year rates, for example) rather than the level, because the press conference moves shape more than the decision does.

**Staying flat.** A perfectly respectable choice. If the trader has no edge on the probability, a coin-flip bet with large size is just gambling. Plenty of experienced macro traders cut positions before the event and trade the aftermath, when the new information is public and prices are still adjusting.

## Step 3: The options trader's view

Implied volatility on rates and currency options with expiries spanning the meeting is elevated going in. As with earnings, the event carries its own "event vol." After 2:00 pm, the uncertainty resolves and those options drop in value.

An options trader asks the same question as on earnings day: is the implied move bigger or smaller than what will likely happen? A central bank that has pre-announced its move clearly through speeches usually produces a small realized move, so selling event vol can make sense. A bank with a history of surprising the market does not.

There is also a timing subtlety. The decision at 2:00 pm and the press conference at 2:30 pm are two separate events. Options traders who sell volatility after the first headline sometimes get burned by the second.

## Step 4: The market maker's view

For a market maker in rate futures or currencies, the minutes around the announcement are dangerous.

In the seconds after the headline, prices jump. Anyone with a resting quote at the old price gets picked off by faster participants who have already read the number. This is the purest form of adverse selection. So market makers typically:

- **Pull or widen quotes** a few seconds before the announcement.
- **Reduce inventory** beforehand so they are not carrying a big position through the jump.
- **Re-enter gradually** once the first burst of trading is done and prices stabilize.

The result is a predictable liquidity pattern: spreads widen and depth vanishes right around the release, then return over the next minutes. If you ever try to trade exactly at the announcement, this is why your execution is terrible. The Market Microstructure module covers why liquidity is thinnest exactly when information arrives.

## Step 5: The stat-arb PM's view

An equity stat-arb PM running a market-neutral book might seem unaffected. They are not. Rate surprises hit sectors very differently: banks, utilities, real estate, and long-duration growth stocks all react to rates in their own way. A book that is neutral to the overall market can still have a large hidden bet on rates through its sector and style tilts.

So before the meeting, the PM checks the book's exposure to interest rates as a risk factor. If the book is, say, long utilities and short banks for unrelated reasons, it is effectively betting on lower rates. The PM may hedge that factor or cut the position. The goal is for the portfolio's P&L to come from stock-specific signals, not from a central bank decision they have no edge on. This is the factor-risk thinking from the Portfolio Theory and Risk module in action.

## Step 6: After the decision

The bank holds at 4.00% but signals that cuts are likely later in the year. Short-dated rates move only modestly (a 60%-likely outcome was delivered, so the meeting contract reprices from 3.90% to about 4.00%, roughly 10 basis points), but the dovish message pulls longer rates down a little. Event vol collapses. Market makers return. The stat-arb book, having hedged its rate factor, barely notices.

The trader who took a big view on a cut lost money. The ones who traded the guidance, the curve shape, or nothing at all mostly did fine.

## Takeaways

- Markets react to the surprise relative to what was priced, not to the decision itself.
- Rate futures let you back out an implied probability of a move; here, $(4.00 - 3.90)/0.25 = 0.40$.
- The guidance and press conference often move the curve's shape more than the decision moves its level.
- Market makers pull liquidity around the release to avoid being picked off; expect wide spreads.
- Market-neutral equity books can still carry large hidden rate exposure through sectors; check it before the event.
