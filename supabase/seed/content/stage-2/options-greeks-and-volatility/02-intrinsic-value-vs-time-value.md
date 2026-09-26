---
title: "Intrinsic Value vs. Time Value"
order: 2
est_minutes: 22
---

## Theory

In the last lesson, we computed an option's **payoff** — its value at the single instant it expires. But most of the time you're looking at an option, it hasn't expired yet: there's still a week, a month, six months left on the clock. During that time, the option trades in the market at some **premium**, and that premium is almost never exactly equal to what the payoff formula would give you if you plugged in today's stock price. This lesson explains why, by splitting the premium into two pieces that add up to the whole.

### Step 1: Define intrinsic value — "what would I get if I exercised right now?"

**Intrinsic value** answers a very concrete question: if this option expired *this instant*, what would it pay off? It's exactly the payoff formula from Lesson 1, just applied using today's stock price $S$ instead of the expiration-day price:

$$\text{Call intrinsic value} = \max(S - K, 0), \qquad \text{Put intrinsic value} = \max(K - S, 0)$$

Intrinsic value can never be negative — if exercising right now would lose you money, you simply wouldn't do it, so the "value of exercising" floors at zero.

This gives us vocabulary for describing where an option sits relative to the stock price:

- **In-the-money (ITM)**: intrinsic value is positive. A call is ITM when $S > K$; a put is ITM when $S < K$.
- **At-the-money (ATM)**: $S$ is (approximately) equal to $K$; intrinsic value is at or near zero.
- **Out-of-the-money (OTM)**: intrinsic value is exactly zero. A call is OTM when $S < K$; a put is OTM when $S > K$.

### Step 2: Notice the premium is usually *more* than the intrinsic value

Here's the puzzle this lesson exists to solve. Suppose a stock trades at $S=100$, and a call with strike $K=100$ (exactly at-the-money) has three months left until expiration. Its intrinsic value is $\max(100-100,0)=0$. But if you actually looked this option up on an exchange, it would almost certainly *not* be trading at a price of $0$ — it might trade at, say, $4.50$. Why would anyone pay $4.50$ for something whose "exercise value today" is zero?

The answer is that the stock price isn't frozen — it has three months left to move around before expiration, and there's a real chance it moves well above $100$, in which case this call would be worth a great deal. The buyer isn't paying for what the option is worth *today*; they're paying for the *possibility* that it becomes valuable before it expires. That possibility has a price, and we give it a name.

### Step 3: Define time value as "whatever's left over"

**Time value** (sometimes called extrinsic value) is defined simply as whatever part of the premium isn't intrinsic value:

$$\text{Time value} = \text{Premium} - \text{Intrinsic value}$$

Rearranged, this is the more useful way to think about it: **Premium = Intrinsic value + Time value.** Every option's price is the sum of "what it's worth if I cashed it in right now" plus "what I'm paying for the chance that it becomes worth more before I have to decide." In our example above, time value $= 4.50 - 0 = 4.50$ — the entire premium is time value, because there's no intrinsic value yet at all.

*Why this matters:* this decomposition is the lens traders use to talk about option pricing all day. When a trader says "this option is trading rich" or "cheap," they usually mean relative to some model's estimate of fair time value — not intrinsic value, which is just arithmetic and never in dispute.

### Step 4: Work out how time value behaves as the stock moves and time passes

Time value isn't constant — it depends systematically on a few things, and building intuition for *how* is the real payoff of this lesson.

**Time value is maximized when the option is at-the-money.** The picture below plots a call's premium against the stock price: the dashed line is intrinsic value (the kinked payoff line from Lesson 1), and the solid line is the actual premium. The gap between them — time value — is widest right around the strike and narrows toward zero on both sides.

![A call's premium plotted against the stock price: intrinsic value is a kinked dashed line, the premium curve sits above it, and the gap between them (time value) is widest at the strike and narrows on both sides](/diagrams/stage-2/options-greeks-and-volatility/02-intrinsic-vs-time-value.svg)

Think about why the gap behaves this way: deep in-the-money, the option behaves almost like owning the stock outright (its intrinsic value already captures most of the possible outcomes, so there's less "uncertainty premium" left to price in). Deep out-of-the-money, the stock would need an enormous, unlikely move to ever pay off, so few people will pay much for that lottery ticket. It's right around the strike, where the outcome is most genuinely uncertain, that the "chance of being worth more" is most valuable — and that uncertainty is exactly what time value is pricing.

**Time value shrinks as expiration approaches, all else equal.** This is called **time decay**, and it happens because there's simply less time left for the stock to move — less opportunity for the "possibility" to turn into something real. Critically, time decay isn't linear: it accelerates as expiration nears. An option with a year left loses time value slowly; the same option with a week left can lose a meaningful chunk of its remaining time value every single day. We'll formalize the *rate* of this decay when we cover the Greek called theta in a later lesson — for now, just build the qualitative picture: time value melts, and it melts faster near the end.

**Time value grows with volatility.** A more volatile stock has a wider range of plausible outcomes by expiration, so the "chance of ending up valuable" is worth more, and time value is higher. This is the seed of an idea — that an option's price is fundamentally a bet on how much the underlying will move — that becomes the entire subject of the volatility lessons later in this module.

### Step 5: Put it together — why this decomposition matters for a trader's P&L

Here's the practical payoff of everything above. Suppose you buy a call and the stock goes up by \$2 tomorrow, but your option's premium only goes up by 1.20. Did something go wrong? Not necessarily — you need the intrinsic/time-value split to diagnose it. If intrinsic value rose by the full 2 (because you're already in-the-money and captured the stock move one-for-one) but time value *fell* by 0.80 (because one day of decay passed, or because the market's volatility expectations dropped), the net change of \$1.20 makes complete sense. Without separating these two effects, a trader looking only at the total premium change would be flying blind about *why* the P&L moved the way it did — and being able to explain "why" your position made or lost money, not just "how much," is a core daily task on any options desk. This is called **P&L attribution**, and it's a theme this whole module builds toward: eventually you'll attribute P&L not just to intrinsic value and generic "time," but to specific, named Greeks (delta, gamma, theta, vega), each capturing one particular source of price movement.

*What would go wrong if you got this backwards:* a common beginner error is assuming an option "must" gain value whenever the stock moves favorably. But if the stock barely moves and a lot of time passes, time value decay can dominate and the option can lose money even on a day the stock ticked up. Missing this is exactly how new options traders get surprised by an option "not working" even though they were directionally right.

## Examples

**Example 1: Splitting the premium, ATM case.**
Stock XYZ trades at $S=60$. A call, strike $K=60$, with two months to expiration, trades at a premium of $2.35$. Intrinsic value $=\max(60-60,0)=0$. Time value $=2.35-0=2.35$. The entire premium here is time value — makes sense, since being exactly at-the-money means today's exercise value is zero, and the price you're paying is purely for the chance the stock moves your way before expiration.

**Example 2: Splitting the premium, ITM case.**
Same stock, but now consider a call with strike $K=55$, trading at a premium of $7.10$. Intrinsic value $=\max(60-55,0)=5.00$. Time value $=7.10-5.00=2.10$. Notice the time value here ($2.10$) is a bit lower than the ATM option's time value ($2.35$) even though this option is more expensive overall — consistent with the idea that time value peaks near the money and shrinks as you move in-the-money.

*Why this matters on a desk:* when comparing two options with different strikes, never compare raw premiums directly — always split out intrinsic value first. Otherwise you're comparing apples (guaranteed exercise value) to oranges (pure uncertainty premium), and you'll draw the wrong conclusion about which one is "cheap" or "expensive."

**Example 3: Watching time value melt.**
A put, strike $K=45$, on a stock at $S=50$ (so it's OTM, intrinsic value $=0$) trades at $3.00$ with 60 days left. Thirty days later, with the stock unchanged at $S=50$, the same put trades at $1.80$. Intrinsic value is still $0$ (nothing changed about moneyness), so the entire $1.20$ drop is time decay: $3.00 - 1.80 = 1.20$ of time value evaporated over 30 days with zero stock movement. This is time decay operating in isolation — a clean illustration of why option *sellers*, not just buyers, need to understand this decomposition: the seller of this put made $1.20$ of profit purely from time passing, with no view on direction required.

## Problems

**Problem 1.** Stock ABC trades at $S=82$. A call with strike $K=75$ trades at a premium of $9.40$. Find its intrinsic value and time value.

**Problem 2.** Using the same stock at $S=82$, a put with strike $K=90$ trades at a premium of $9.75$. Find its intrinsic value and time value.

**Problem 3.** A call with strike $K=100$ on a stock at $S=100$ trades at $3.80$ with 45 days to expiration. Classify this option as ITM, ATM, or OTM, and state how much of the $3.80$ is time value.

**Problem 4.** A trader observes two calls on the same stock (same expiration): strike $K=50$ trading at $6.20$, and strike $K=55$ trading at $2.90$, with the stock at $S=54$. Compute the intrinsic and time value of each, and state which one has more time value.

**Problem 5.** A call, strike $K=40$, on a stock at $S=48$, trades at $9.50$ today with 20 days to expiration. Ten days later, the stock has risen to $S=50$ and the same call now trades at $10.80$. Break down the total premium change into the portion from intrinsic value and the portion from time value, and interpret the result.

**Problem 6.** Explain, without doing any calculation, why a deep out-of-the-money option (say, a call struck 40% above the current stock price with one week to expiration) typically has both very low intrinsic value and very low time value — even though "low time value" might seem to contradict the idea that uncertain outcomes carry a premium.

## Solutions

**Solution 1.** Intrinsic value $=\max(82-75,0)=7.00$. Time value $=9.40-7.00=2.40$.

**Solution 2.** Intrinsic value (put) $=\max(90-82,0)=8.00$. Time value $=9.75-8.00=1.75$.

**Solution 3.** With $S=K=100$, the option is at-the-money. Intrinsic value $=0$, so the full premium, $3.80$, is time value.

**Solution 4.** $K=50$ call: intrinsic $=\max(54-50,0)=4.00$, time value $=6.20-4.00=2.20$. $K=55$ call: intrinsic $=\max(54-55,0)=0$, time value $=2.90-0=2.90$. The $K=55$ call, despite being cheaper in dollar terms and out-of-the-money, actually carries more time value — consistent with it being closer to at-the-money (only 1 away from the stock price, vs. \$4 for the other strike) and therefore closer to the point of peak uncertainty.

**Solution 5.** Initial: intrinsic $=\max(48-40,0)=8.00$, time value $=9.50-8.00=1.50$. Later: intrinsic $=\max(50-40,0)=10.00$, time value $=10.80-10.00=0.80$. Total premium change $=10.80-9.50=1.30$. Of this, intrinsic value rose by $10.00-8.00=2.00$ (from the 2 stock move, captured one-for-one since the option is already deep ITM), while time value fell by $1.50-0.80=0.70$ (decay over 10 days, likely accelerated by the option moving further ITM, which reduces remaining uncertainty). Net: $+2.00 - 0.70 = +1.30$, matching the observed premium change. Interpretation: even though the stock moved favorably, decay ate back a meaningful chunk of that gain.

**Solution 6.** A 40%-out-of-the-money call has essentially zero chance of finishing in-the-money within one week — the stock would need an extreme, low-probability move. Intrinsic value is zero by definition (it's OTM). Time value, despite pricing in "the chance of becoming valuable," is *also* low here precisely because that chance is so small: time value isn't a flat premium for uncertainty in general, it's proportional to the *probability-weighted* payoff the option could still deliver. With almost no probability mass anywhere near the strike and almost no time left for that to change, both components of the premium collapse toward zero. This is why such options are often called "cheap lottery tickets" — low absolute price, but also a low chance of ever paying off.
