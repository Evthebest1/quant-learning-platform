---
title: "Theta, Vega, and Rho: The Other Greeks"
order: 6
est_minutes: 30
---

## Theory

Delta and gamma both describe sensitivity to the stock price $S$ — one to its level, one to how fast that sensitivity itself changes. But Black-Scholes has three other inputs — time $T$, volatility $\sigma$, and the interest rate $r$ — and each has its own Greek measuring sensitivity to it. This lesson covers all three: **theta** (time), **vega** (volatility), and **rho** (interest rate). We'll spend the most time on theta and vega, since they matter far more day-to-day on most desks than rho.

### Step 1: Theta — sensitivity to the passage of time

You already met the *idea* behind theta back in Lesson 2, when we discussed time value melting as expiration approaches. Theta simply puts a precise number on that melt.

**Definition, plain language first:** theta measures how much an option's price changes as one day passes, holding the stock price, volatility, and interest rate fixed. If an option has a theta of $-0.05$ (theta is quoted per day, or sometimes per year and then converted), it means: all else equal, this option will be worth about \$0.05 less tomorrow than it's worth today, purely because one day of time has elapsed.

**Formal definition:**

$$\Theta = \frac{\partial V}{\partial t} = -\frac{\partial V}{\partial T}$$

with a sign convention worth pausing on: because $T$ (time *remaining* to expiration) *decreases* as calendar time $t$ passes, and because a long option's price generally decreases as time remaining shrinks, theta for a long option position is typically expressed as a **negative** number when quoted as "value lost per day passing." (You'll sometimes see textbooks define theta as $\partial V/\partial T$ with $T$ as time-to-expiration, which would technically make it positive for a long option — since more time remaining means more value. The convention that matters in practice, and the one you should default to, is theta-per-day-of-decay, which desks always quote as negative for long options. Always check which convention a platform is using before reading a number off a screen.)

**Step-by-step reasoning for the sign:** we established in Lesson 2 that more time to expiration generally means more time value, and that time value melts as expiration nears. A long option holder is therefore fighting the clock: every day that passes with the stock unchanged, some of the premium they paid simply evaporates. That's a loss, hence the negative sign for long positions. A short option position is the mirror image: every day that passes, the writer's obligation becomes worth a little less, which is a *gain* for them. So **theta is negative for long options and positive for short options** — this is the direct reason option sellers are often described as "collecting theta" or "getting paid to wait."

**Where theta is largest:** following the same logic as gamma in the last lesson, time decay accelerates as expiration approaches and is most pronounced for at-the-money options (recall: time value itself peaks at-the-money, per Lesson 2, so there's more of it to decay away). This gives us an important, memorable pairing: **theta and gamma tend to move together in magnitude, and with opposite intent for the same position.** A long, at-the-money, short-dated option has both high (positive) gamma and high (negative) theta — you're paying a steep, fast-accelerating time cost in exchange for a hedge-rebalancing benefit that's also fast and large. This is not a coincidence; it reflects a genuine no-arbitrage relationship between the two Greeks embedded in the mathematics of the Black-Scholes equation itself, though the details of that relationship are beyond what we need here.

*Why this matters:* every desk that runs an options book watches its net theta the way a business watches daily operating costs (if net long options) or daily recurring revenue (if net short options). It's one of the few Greeks that produces P&L with total certainty even if the stock doesn't move at all — which is exactly why it's tracked so closely.

### Step 2: Vega — sensitivity to volatility

**Definition, plain language first:** vega measures how much an option's price changes when the market's expectation of future volatility ($\sigma$) rises by one percentage point (e.g., from 20% to 21%), holding the stock price, time, and rate fixed. If an option has a vega of $0.12$, a 1-point rise in implied volatility should raise its price by about \$0.12.

**Formal definition:**

$$\text{Vega} = \frac{\partial V}{\partial \sigma}$$

(Note: despite the name, vega is not an actual Greek letter — it was adopted by market convention because it starts with "v" for volatility, alongside the genuinely Greek-lettered theta, delta, gamma, and rho.)

**Sign:** we showed back in Lesson 3, Example 2, that raising $\sigma$ raised the call price substantially. The same logic applies to puts (more dispersion in outcomes raises the value of both calls and puts, since both have capped downside and open-ended upside in their respective directions). So **vega is positive for both long calls and long puts** — just like gamma, vega does not flip sign between calls and puts, only between long and short positions. Being long any option means positive vega (you benefit if implied volatility rises); being short any option means negative vega (you benefit if implied volatility falls).

**Where vega is largest:** vega, like gamma and theta, is largest for at-the-money options. It also behaves differently from gamma with respect to time: vega tends to be larger for *longer-dated* options, not shorter-dated ones. This makes intuitive sense once you think about it directly: a change in annualized volatility compounds over a longer remaining window (recall $\sigma\sqrt{T}$ from Lesson 3 — a bigger $T$ means a given change in $\sigma$ has more "room" to affect the total uncertainty over the option's life), so long-dated options are more sensitive to shifts in the volatility assumption. This is the opposite pattern from gamma and theta, which both peak for short-dated options — a genuinely important distinction to keep straight, and one the picture below makes directly: gamma and theta shrink as expiration lengthens, while vega grows.

![Two plots against days to expiration for an at-the-money option: gamma and theta magnitude both fall sharply as expiration lengthens, while vega rises steadily](/diagrams/stage-2/options-greeks-and-volatility/06-gamma-theta-vega-vs-time.svg)

*Why this matters:* this is precisely why traders with a pure view on volatility (rather than direction) often prefer longer-dated options — they get more vega exposure per option, and their positions are less dominated by the fast-moving gamma/theta dynamics that short-dated options carry. A trader who says "I want to buy some volatility" is, in Greek terms, saying "I want positive vega exposure," and will typically reach for longer-dated, near-the-money options to express that view most cleanly.

### Step 3: Rho — sensitivity to interest rates

**Definition, plain language first:** rho measures how much an option's price changes when the risk-free interest rate $r$ rises by one percentage point, holding everything else fixed.

$$\rho = \frac{\partial V}{\partial r}$$

Recall from Lesson 3, Solution 6, that a higher $r$ increases a call's value (through the discounting of the strike) — so **rho is positive for calls.** For puts, the discounting effect runs the other way (a higher $r$ makes the present value of the strike you'd eventually *receive* smaller), so **rho is negative for puts.**

*Why this matters (or rather, why it usually doesn't, day to day):* in most equity option trading environments, interest rates move slowly and by small amounts compared to how much stock prices and volatility move within a single trading day. As a result, rho is generally the least actively monitored of the main Greeks on an equity options desk — traders check it, but it rarely drives daily P&L the way delta, gamma, theta, and vega do. The exception is for **very long-dated options** (a year or more to expiration, sometimes called LEAPS) or in environments where interest rates are unusually volatile — there, rho can become a meaningfully sized risk that a desk actively manages, and rates desks and long-dated options desks pay much closer attention to it than short-term equity desks do.

### Step 4: Seeing the Greeks as a team — a first look at P&L attribution

We now have four Greeks that together describe how an option's price responds to small changes in each of its four live inputs ($S$, $T$, $\sigma$, $r$; we treat $K$ as fixed by contract, not something that changes day to day). Put together, they let you approximate the total change in an option's value using a first-order (and, if you include gamma, second-order) Taylor expansion — a technique directly from this course's calculus module, now applied to a function of several variables:

$$\Delta V \approx \Delta \cdot \Delta S + \frac{1}{2}\Gamma \cdot (\Delta S)^2 + \Theta \cdot \Delta t + \text{Vega} \cdot \Delta \sigma + \rho \cdot \Delta r$$

*Why this matters:* this equation is the mathematical backbone of daily P&L attribution on an options desk. At the end of a trading day, a risk system can take the day's actual changes in stock price, time, volatility, and rates, plug them into this formula alongside the position's Greeks (calculated at the start of the day), and produce an estimate of how much of the day's P&L came from each source — direction ($\Delta$), the rate of change of direction ($\Gamma$), time decay ($\Theta$), or a shift in volatility expectations (vega). This is precisely the diagnostic power we foreshadowed back in Lesson 2: rather than just seeing "the position made 340 today," a trader can see "500 from delta, -140 from theta, -60 from a small drop in implied vol, roughly \$40 from gamma" — and that breakdown is what lets a desk actually understand and manage its risk, rather than just observing the scoreboard.

## Examples

**Example 1: Theta as a daily bill.**
A trader is long one at-the-money call, theta $-0.08$ per day. If the stock is completely unchanged tomorrow and implied volatility doesn't move, the option should be worth about 0.08 less than today — an 8 loss on the 100-share contract, purely from one day passing. Over a 5-day trading week with no stock movement at all, that's roughly 0.40 of decay per share, or \$40 per contract — a real, quantifiable cost of holding the position, sometimes described informally as "rent" the option buyer pays for the right to hold their optionality.

*Why this matters on a desk:* this is why option buyers need the stock to move (in their favor, and by enough) not just eventually, but within their holding period — theta is a running cost, not a one-time fee, and it compounds against a stagnant position exactly like Example 3 in Lesson 2 illustrated for time value generally.

**Example 2: Vega and an earnings announcement.**
A stock has an earnings announcement coming up in two weeks, and implied volatility on its options has risen from 25% to 40% in anticipation (markets often price in extra uncertainty ahead of known catalysts — we'll explore this pattern more in Lesson 7). A trader holding a call with vega $0.18$ has already benefited: the 15-point rise in implied volatility, by itself, added roughly $0.18 \times 15 = 2.70$ to the option's price, even though the stock price itself hasn't moved at all yet. After the earnings announcement passes, implied volatility often collapses back down sharply (a well-known pattern called "vol crush," which we'll return to later in the course) — if it falls back to 25%, that same \$2.70 of value would evaporate, again independent of any stock price move.

*Why this matters on a desk:* this is why simply being "right" about a stock's direction around an earnings event isn't enough to guarantee an options trade profits — if you bought the option while implied volatility was already elevated, a post-earnings vol crush can erase your gains even if the stock moved in your favor, because the vega loss can outweigh the delta gain.

**Example 3: Rho in a low-rate vs. high-rate environment.**
A one-year call option has rho $0.42$. If interest rates rise by 1 percentage point (say from 4% to 5%), this option's price should rise by about 0.42, all else equal — a small but non-trivial effect for a long-dated option. Compare this to a one-week option on the same stock, which might have a rho closer to $0.01$ — utterly negligible. This contrast is exactly why rho is generally ignored for short-dated trades but becomes worth modeling explicitly for LEAPS or other long-dated option strategies, especially during periods when central bank policy is actively shifting rates by a percentage point or more within a matter of months.

## Problems

**Problem 1.** An at-the-money put has theta $-0.06$ per day. If the stock is unchanged and implied volatility is unchanged, what should this put be worth relative to today's price after 3 days pass?

**Problem 2.** A trader is short one call option with vega $0.15$. If implied volatility rises by 4 percentage points, what is the approximate dollar impact (per share) on the trader's position, and is it a gain or a loss?

**Problem 3.** Explain why vega tends to be larger for longer-dated options while gamma and theta tend to be larger for shorter-dated (near-expiration) options. Your explanation should reference how each Greek connects to the passage of time differently.

**Problem 4.** A long-dated call (2 years to expiration) has rho $0.55$, while an otherwise similar short-dated call (1 month to expiration) has rho $0.03$. Explain why the long-dated option's rho is so much larger, connecting your answer to the discounting term $e^{-rT}$ from the Black-Scholes formula.

**Problem 5.** A position has delta $200$ (in shares), gamma $50$, theta $-30$ per day, and vega $80$. Over one trading day, the stock rises by \$1.50, implied volatility falls by 2 percentage points, and one day of time passes. Using the Taylor expansion from Step 4 (you may ignore the gamma term's contribution if you find it easiest, but attempt including it first), estimate the total P&L, and then attribute the estimate to each source.

**Problem 6.** A trader holds two different-strike options on the same stock and expiration: long some quantity of an out-of-the-money call (strike well above the stock price) and long some quantity of an out-of-the-money put (strike well below the stock price), sized so that the position's net delta comes out to approximately zero today. The trader says: "My delta is flat, so my whole Greek exposure must be flat too." Explain why this conclusion doesn't follow, given that the two legs sit at different strikes.

## Solutions

**Solution 1.** Approximate decay $\approx -0.06 \times 3 = -0.18$. The put should be worth about \$0.18 less than today's price after 3 days (holding stock and volatility fixed) — though in practice theta itself may change slightly over those 3 days, so this is a first-order approximation, not an exact prediction.

**Solution 2.** As a long call holder, a 4-point rise in vol would add about $0.15 \times 4 = 0.60$ per share. But the trader is *short* the call, so their position moves in the opposite direction: they lose approximately $0.60$ per share — a loss, because rising implied volatility increases the value of the option they're obligated to deliver, working against a short position exactly as rising theta-driven decay would work in their favor.

**Solution 3.** Vega scales with how much "room" a change in annualized volatility has to affect total outcome uncertainty over the option's remaining life — captured by the $\sigma\sqrt{T}$ term, which grows with $T$, so longer-dated options are more sensitive to a shift in the volatility assumption. Gamma and theta, by contrast, are both tied to how urgently the option's directional fate (delta) must resolve before expiration: with little time left, even a small stock move can decisively swing an at-the-money option's odds of finishing in or out of the money, producing large gamma, and correspondingly large theta as that resolving uncertainty melts away quickly. Long-dated options have plenty of time for the situation to change again, so a given stock move matters proportionally less to their immediate delta (lower gamma) and their value erodes more gradually day to day (lower theta).

**Solution 4.** Rho measures sensitivity to $r$, which enters the Black-Scholes call formula partly through the discount factor $e^{-rT}$ applied to the strike. The sensitivity of $e^{-rT}$ to a change in $r$ scales with $T$ itself (a larger $T$ means the exponent $-rT$ changes more for a given change in $r$, producing a proportionally larger change in the discount factor). A 2-year option has far more "compounding room" for a rate change to affect the present value of its strike than a 1-month option does, so its rho is much larger — consistent with the values given.

**Solution 5.** Using $\Delta V \approx \Delta \cdot \Delta S + \frac12 \Gamma (\Delta S)^2 + \Theta \cdot \Delta t + \text{Vega}\cdot\Delta\sigma$: delta contribution $= 200 \times 1.50 = 300$. Gamma contribution $= 0.5 \times 50 \times (1.50)^2 = 0.5\times50\times2.25=56.25$. Theta contribution (one day passing) $=-30 \times 1 = -30$. Vega contribution (vol *fell* by 2 points, so use $\Delta\sigma=-2$) $=80\times(-2)=-160$. Total estimated P&L $\approx 300+56.25-30-160=166.25$. Attribution: the position made money primarily from the stock's favorable move (delta, plus a smaller gamma boost from the position's convexity), partially offset by one day of time decay and a larger offset from falling implied volatility — a useful illustration of how a position can be net profitable even while losing money on two of its four Greek exposures.

**Solution 6.** Delta being flat here is really just an arithmetic coincidence of sizing: the trader chose quantities so that (small positive delta from the long OTM call) plus (small negative delta from the long OTM put) happened to sum to zero. But gamma, theta, and vega each depend on *where* an option's strike sits relative to the stock (peaking at-the-money, as Step 4 and the gamma lesson established), and the two legs here sit at two different, unrelated strikes. The call's gamma and vega are shaped by how far the stock is from the call's strike; the put's are shaped by how far the stock is from the put's (different) strike. There is no reason those two separately-determined magnitudes should happen to offset just because a completely different calculation (the delta-weighted sizing) made delta cancel — and here they cannot offset at all: both legs are long options, so both contribute positive gamma and positive vega (and negative theta), which add up rather than cancel. In general, each Greek is its own independent constraint — netting one to zero (by choosing quantities and strikes) does not net any of the others to zero, unless you deliberately solve for that too. This is exactly why real option books track delta, gamma, theta, and vega as separate risk limits, each monitored and hedged independently, rather than assuming that flattening one automatically flattens the rest.
