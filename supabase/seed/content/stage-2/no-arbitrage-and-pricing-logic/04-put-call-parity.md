---
title: "Put-Call Parity"
order: 4
est_minutes: 30
---

## Theory

This lesson is where the last three lessons pay off directly. Put-call parity is one of the most famous relationships in all of finance, and once you see it derived through replication, it stops looking like a mysterious formula to memorize and starts looking almost obvious.

**Step 1: quick refresher on the two building-block contracts.**

Before we combine anything, let's be precise about the two contracts involved. A **call option** gives its owner the *right, but not the obligation*, to buy one share of a stock at a fixed price (called the **strike price**, written $K$) on a specific future date (called **expiration**, at time $T$). You'd only use this right if the stock is worth more than $K$ at expiration — otherwise, why pay $K$ for something worth less? So a call's payoff at expiration is: the stock's value minus $K$, if that's positive, otherwise $0$. We write this as $\max(S_T - K, 0)$, where $S_T$ is the stock's price at time $T$.

A **put option** gives its owner the right, but not the obligation, to *sell* one share at the strike price $K$ on expiration. You'd only use this right if the stock is worth less than $K$ — why sell for less than market price otherwise? So a put's payoff is $\max(K - S_T, 0)$.

Both options cost something to buy today (a **premium**) precisely because they only ever help you, never hurt you, at expiration — that asymmetry (limited downside, open upside) is valuable, and value has a price.

**Step 2: the intuition, before any algebra.**

Here's the core insight, built with plain numbers first. Suppose a stock is at 100, and you're looking at a call and a put, both with strike $K = 100$, both expiring in one year.

- If the stock ends at 120: the call pays $\max(120-100,0)=20$. The put pays $\max(100-120,0)=0$.
- If the stock ends at 80: the call pays $\max(80-100,0)=0$. The put pays $\max(100-80,0)=20$.

Notice something: in both cases, (call payoff) $-$ (put payoff) $=$ (stock price at expiration) $-$ (strike). At 120: $20 - 0 = 20 = 120-100$. At 80: $0-20=-20=80-100$. This isn't a coincidence — it holds for *every* possible stock price at expiration, and that's the entire content of put-call parity: buying a call and selling a put replicates the payoff of "own the stock, financed partly by a loan of the strike price," which we'll now build precisely with replication.

**Step 3: setting up the replication, step by step.**

**Step 3a — write the target payoff.** Consider the portfolio "long one call, short one put" (own the call, owe the put), both struck at $K$, both expiring at $T$. Its payoff at expiration is:

$$
\max(S_T - K, 0) - \max(K - S_T, 0)
$$

**Step 3b — simplify using the two cases.** If $S_T \geq K$: the call pays $S_T - K$ and the put pays $0$, so the combined payoff is $S_T - K$. If $S_T < K$: the call pays $0$ and the put pays $K - S_T$, which you owe (since you're short the put), so the combined payoff is $-(K-S_T) = S_T - K$. Either way, the payoff is exactly:

$$
S_T - K
$$

**Step 3c — recognize this as a replicable payoff.** "$S_T - K$" is precisely the shape we practiced replicating in Lesson 3: one part that scales with the stock, plus one fixed part. Here, the coefficient on the stock is exactly 1, and the fixed part is $-K$ (an amount you owe at time $T$).

![The call payoff and put payoff are each kinked, but call minus put nets to a single straight line, S_T minus K](/diagrams/stage-2/no-arbitrage-and-pricing-logic/06-call-minus-put-equals-forward.svg)

**Step 3d — build the replicating portfolio.** To replicate "$1$ share's worth of stock exposure, minus a fixed $K$ owed at time $T$," you hold: one share of the stock today (cost: $S_0$, the stock's current price), and you borrow money today in an amount that will require repaying exactly $K$ at time $T$. If the risk-free rate lets $1$ grow to $1+r$ over the period (we'll formalize this discounting mechanics fully in Lessons 6–7), the amount you must borrow today to owe exactly $K$ at $T$ is $K/(1+r)$ — call this the **present value of $K$**, written $PV(K)$.

**Step 3e — apply the Law of One Price.** Since "long call, short put" and "long stock, borrow $PV(K)$" produce the exact same payoff at $T$ in every scenario, they must cost the same today:

$$
C_0 - P_0 = S_0 - PV(K)
$$

where $C_0$ is today's call premium and $P_0$ is today's put premium. Rearranging slightly gives the standard form of **put-call parity**:

$$
C_0 + PV(K) = P_0 + S_0
$$

**Step 4: what this equation is actually saying, in words.**

The left side, "own a call plus a risk-free deposit that grows into $K$," and the right side, "own a put plus own the stock," are two completely different-looking strategies that produce *identical* payoffs at expiration — check: if $S_T \geq K$, the left side gives $(S_T-K) + K = S_T$, and the right side gives $0 + S_T = S_T$; if $S_T < K$, the left side gives $0 + K = K$, and the right side gives $(K-S_T)+S_T = K$. They match in both cases. Since the payoffs match exactly, no-arbitrage says the costs today must match too.

**Step 5: a note on the "no dividends" assumption.**

The version above assumes the stock pays no dividends before expiration. If it does, owning the stock also entitles you to those dividend payments, which the call/put side of the trade doesn't get — so the replication needs to be adjusted by subtracting the present value of expected dividends from the stock side. We're keeping this lesson to the no-dividend case for clarity; just be aware that "dividends" is the first thing to check whenever a real-world put-call parity calculation looks slightly off.

**Step 6: why this matters — what would go wrong if you ignored it.**

Put-call parity gives you an immediate, mechanical way to check whether option prices you're looking at are internally consistent, without needing any opinion about where the stock is heading. If a market's quoted call price, put price, stock price, and interest rate don't satisfy this equation, that's a genuine arbitrage opportunity — you can construct the exact trade from Step 3 (buy the cheap side, sell the expensive side) and lock in risk-free profit, exactly as in Lesson 2. If you didn't know this relationship, you might see a call trading "expensive" and assume it's simply a popular, bullish bet — missing that it might actually be a mechanical, risk-free mispricing relative to the put and stock.

**Step 7: on a real trading desk.**

Options market-makers use put-call parity constantly, in both directions. If they can't easily trade a put directly (say, it's illiquid) but need to hedge a position, they can synthesize a put's payoff using a call, the stock, and cash — this "synthetic put" behaves identically to a real put by construction. Traders also use the formula as an instant sanity check: any time a call price, put price, stock price, and interest rate are quoted together, parity tells you in seconds whether they're mutually consistent, which is why it's often the very first formula new options traders are drilled on.

## Examples

**Example 1: verifying parity holds with clean numbers.**

A stock trades at $S_0 = 100$. A 1-year call struck at $K=100$ costs $C_0 = 10$. A 1-year put struck at $K=100$ costs $P_0 = 5.24$. The 1-year risk-free rate implies $PV(100) = 100/1.05 \approx 95.24$ (using a 5% annual rate). Check: left side $C_0 + PV(K) = 10 + 95.24 = 105.24$. Right side $P_0 + S_0 = 5.24 + 100 = 105.24$. They match.

*Why this matters on a desk:* when parity holds exactly like this, there's nothing to trade — the market is internally consistent, and a trader would look elsewhere for opportunities rather than wasting capital here.

**Example 2: spotting and exploiting a parity violation.**

Same setup as Example 1, but now the put is quoted at $P_0 = 4.00$ instead of 5.24 (everything else unchanged). Check: left side is still $10 + 95.24 = 105.24$. Right side is now $4.00 + 100 = 104.00$. The left side is more expensive than the right side by $105.24 - 104.00 = 1.24$.

*Why this matters on a desk:* since the left side (call + risk-free deposit) is overpriced relative to the right side (put + stock), a trader sells the expensive side and buys the cheap side: sell the call and borrow $PV(K)=95.24$ (i.e., short the risk-free deposit: "sell call, sell risk-free bond"), while buying the put and buying the stock — receiving $10 + 95.24 = 105.24$ from the sold/borrowed side and paying $4.00+100=104.00$ for the bought side, pocketing $1.24$ today risk-free, with the two sides' payoffs exactly cancelling at expiration regardless of where the stock ends up.

**Example 3: using parity to find a "fair" put price given a call price.**

A stock trades at $S_0 = 50$. A 6-month call struck at $K=50$ trades at $C_0=3.50$. The 6-month risk-free rate implies $PV(50) = 50/1.02 \approx 49.02$ (using a 2% 6-month rate). Rearranging parity: $P_0 = C_0 + PV(K) - S_0 = 3.50 + 49.02 - 50 = 2.52$.

*Why this matters on a desk:* traders frequently use parity exactly this way — as a live quoting tool. If a client asks for a put price and the desk already has a reliable call price, stock price, and funding rate, parity gives an instant, defensible put quote without needing a separate options-pricing model at all.

## Problems

**Problem 1.** A stock trades at $S_0=80$. A 1-year call struck at $K=80$ costs $C_0=7$. The 1-year risk-free rate implies $PV(80) = 80/1.04 \approx 76.92$. Use put-call parity to find the fair price of the corresponding 1-year put struck at $K=80$.

**Problem 2.** A stock trades at $S_0=60$. A 1-year put struck at $K=60$ costs $P_0=4$. $PV(60) = 60/1.05 \approx 57.14$. Use put-call parity to find the fair price of the corresponding 1-year call struck at $K=60$.

**Problem 3.** A stock trades at $S_0=100$. A 1-year call struck at $K=100$ trades at $C_0=12$, and the corresponding put trades at $P_0=6$. $PV(100)=100/1.05\approx95.24$. Does put-call parity hold? If not, which side is overpriced, by how much, and what is the exact arbitrage trade (all legs) to exploit it?

**Problem 4.** Explain in your own words, using Step 3b of the Theory section, why "long call, short put" always pays exactly $S_T - K$ regardless of whether the stock ends above or below the strike. Do not just restate the formula — walk through both cases.

**Problem 5.** Suppose a stock is expected to pay a dividend of $2$ before the option's expiration, with a present value today of $PV(\text{div}) \approx 1.96$. Explain, conceptually (no need to derive the full adjusted formula), why the basic put-call parity equation from Step 3e would no longer hold exactly, and which side of the equation you'd expect to need adjusting.

**Problem 6 (harder).** A stock trades at $S_0=45$. A 1-year call struck at $K=45$ costs $C_0=5$, and the put struck at $K=45$ costs $P_0=3.20$. The 1-year risk-free rate implies $PV(45) = 45/1.06 \approx 42.45$. (a) Check whether parity holds. (b) If it doesn't, construct the complete arbitrage trade (every leg, every cash flow today), and verify algebraically (using $S_T$ as a variable, checking both $S_T \geq 45$ and $S_T < 45$) that the position has zero payoff risk at expiration.

## Solutions

**Solution 1.** Rearranging put-call parity, $P_0 = C_0 + PV(K) - S_0 = 7 + 76.92 - 80 = 3.92$. The fair price of the put is approximately 3.92.

**Solution 2.** Rearranging put-call parity, $C_0 = P_0 + S_0 - PV(K) = 4 + 60 - 57.14 = 6.86$. The fair price of the call is approximately 6.86.

**Solution 3.** Left side: $C_0 + PV(K) = 12 + 95.24 = 107.24$. Right side: $P_0 + S_0 = 6 + 100 = 106$. The left side is more expensive by $107.24 - 106 = 1.24$, so the "call + risk-free deposit" side is overpriced relative to "put + stock." Arbitrage trade: sell the expensive side and buy the cheap side. Sell the call (+12 cash) and simultaneously buy the put (-6 cash) and buy the stock (-100 cash), while also borrowing $PV(K)=95.24$ today (a cash inflow of +95.24, to be repaid as $100$ at expiration, replicating the "short the risk-free deposit" leg). Net cash today: $12 - 6 - 100 + 95.24 = 1.24$, collected immediately. At expiration, the short call obligation combined with the long put and long stock exactly offsets the $100$ repayment owed on the borrowed cash in every scenario (this is exactly the parity identity rearranged), leaving the $1.24$ as risk-free profit.

**Solution 4.** If $S_T \geq K$ (stock ends at or above the strike): the call is exercised and pays its owner $S_T - K$; the put expires worthless (paying $0$) since nobody would sell at $K$ when the market price $S_T$ is higher, so the amount owed on the short put is $0$. Combined payoff: $(S_T - K) - 0 = S_T - K$. If $S_T < K$ (stock ends below the strike): the call expires worthless, paying $0$; the put is exercised by its owner (you're short it, so you owe the payout) for $K - S_T$. Combined payoff: $0 - (K-S_T) = S_T - K$. In both cases the combined payoff simplifies to the same expression, $S_T - K$, confirming the payoff is a single straight-line function of $S_T$ with no kink at the strike, even though each individual option has a kink there.

**Solution 5.** If the stock pays a dividend before expiration, owning the stock (the right side of the parity equation) entitles you to receive that dividend, but the call and put contracts on the right/left sides do not adjust for it — the options' payoffs depend only on $S_T$ at expiration, not on dividends paid along the way. This breaks the exact payoff match used in the replication in Step 3: "long call, short put" no longer has literally the same value as "long stock, borrow $PV(K)$," because the stock side effectively delivers extra value (the dividend) that the option side doesn't. You'd expect the adjustment to reduce the effective value attributed to the stock side — specifically, the stock side of the equation would need to be reduced by $PV(\text{dividend})$, since part of the stock's value today is really "payment for a dividend you'll receive before expiration," which the options side never gets.

**Solution 6.** **(a)** Left side: $C_0+PV(K)=5+42.45=47.45$. Right side: $P_0+S_0=3.20+45=48.20$. The right side (put + stock) is more expensive by $48.20-47.45=0.75$, so parity does not hold. **(b)** Since the right side is overpriced, sell it and buy the left side: sell the put (+3.20 cash) and sell (short) the stock (+45 cash), while buying the call (-5 cash) and lending out $PV(K)=42.45$ risk-free (-42.45 cash, to receive $45$ at expiration). Net cash today: $3.20+45-5-42.45=0.75$, collected immediately. Algebraic check at expiration: you owe the put payoff (since short), owe the return of the borrowed stock (worth $S_T$ at expiration, since you shorted it), you receive the call payoff, and you receive $45$ from the matured risk-free deposit. Total payoff $= \max(S_T-45,0) - \max(45-S_T,0) - S_T + 45$. Using Step 3b's identity, $\max(S_T-45,0)-\max(45-S_T,0)=S_T-45$ in both cases, so total payoff $=(S_T-45)-S_T+45=0$ for every value of $S_T$, confirming zero risk at expiration in both the $S_T\geq45$ and $S_T<45$ cases — leaving the $0.75$ collected today as pure risk-free profit.
