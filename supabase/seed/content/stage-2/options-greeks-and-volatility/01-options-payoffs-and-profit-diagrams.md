---
title: "Options Payoffs and Profit Diagrams"
order: 1
est_minutes: 25
---

## Theory

Let's start from the very beginning, with a plain-language definition, before any math shows up.

An **option** is a contract that gives its buyer the *right, but not the obligation,* to buy or sell a specific asset (the **underlying**) at a specific price (the **strike price**, often written $K$) on or before a specific date (**expiration**). There are exactly two kinds:

- A **call option** gives the buyer the right to *buy* the underlying at strike $K$.
- A **put option** gives the buyer the right to *sell* the underlying at strike $K$.

Every option has two sides. The **buyer** (also called the **holder** or "**long**" the option) pays an upfront amount called the **premium** to get that right. The **seller** (also called the **writer** or "**short**" the option) collects the premium and, in exchange, takes on the obligation to fulfill the contract if the buyer chooses to exercise it. This asymmetry — one side has a right, the other has an obligation — is the single most important fact about options, and everything in this lesson follows from it.

### Step 1: What is the option worth at the exact moment it expires?

Before we worry about premiums or profit, let's answer a narrower question: on expiration day, given the underlying's price $S$, what is the option itself worth? This is called the **payoff**, and it has nothing to do with what you originally paid for it — it's just "if I own this contract right now and it's the last moment it exists, how much cash does it hand me?"

**Long call payoff.** Suppose you hold a call with strike $K = 100$. If the stock closes at $S = 110$, your right to buy at 100 is worth exercising: you buy at 100, and the stock is worth 110, so you've captured 10 of value. If the stock closes at $S = 90$, your right to buy at 100 is worthless — nobody would pay 100 for something trading at 90, so you simply let the option expire unused, and it pays you nothing (never negative, because you're never forced to exercise). In formula form:

$$\text{Call payoff} = \max(S - K, 0)$$

**Long put payoff.** A put is the mirror image: it's the right to *sell* at $K$. If the stock is at $S = 90$ and your strike is $K = 100$, you can sell something worth 90 for 100 — that's worth 10. If the stock is at $S = 110$, nobody would sell at 100 something worth more on the open market, so the put is worthless.

$$\text{Put payoff} = \max(K - S, 0)$$

*Why this matters:* the $\max(\cdot, 0)$ is not a mathematical nicety — it's the entire reason options exist as an asset class. It encodes the fact that the buyer's downside is capped at the premium paid, while the upside (for a call) is theoretically unlimited. No other common financial instrument has this shape built in for free.

### Step 2: Turn payoff into profit by subtracting the premium

Payoff tells you what the contract is worth at expiration. **Profit** tells you whether *you* made money, and that depends on what you paid (or received) to enter the position. If you bought that $K=100$ call for a premium of 4, and the stock ends at $S=110$, your payoff was \$10, but your profit is:

$$\text{Profit} = \text{Payoff} - \text{Premium paid} = 10 - 4 = 6$$

If the stock ends anywhere at or below \$100, your payoff is 0, and your profit is $-4$ — you lose exactly what you paid, no more. This is the defining feature of being *long* an option (call or put): **maximum loss is capped at the premium**, no matter how badly the trade goes.

### Step 3: Flip the position — what does the seller's payoff look like?

Every option contract has a buyer and a seller, and it's a zero-sum trade *before* considering premium: whatever the buyer gains, the seller loses, dollar for dollar, on the payoff. So the seller's (short) payoff is just the negative of the buyer's (long) payoff:

$$\text{Short call payoff} = -\max(S-K, 0), \qquad \text{Short put payoff} = -\max(K-S,0)$$

But the seller *received* the premium upfront rather than paying it, so their profit is:

$$\text{Short profit} = \text{Premium received} - \text{Payoff owed}$$

This flips the risk profile completely: a short call seller's maximum *gain* is capped at the premium received (best case: the option expires worthless and they keep it all), but their maximum *loss* is theoretically unlimited, because the stock can rise without bound. This asymmetry — capped gain, uncapped loss — is exactly why option selling is treated as a much higher-risk activity on a trading desk, and why it typically requires margin, whereas buying an option only requires the premium.

### Step 4: Draw the picture

A **payoff diagram** plots the payoff (y-axis) against the underlying price at expiration $S$ (x-axis). A **profit diagram** does the same but for profit (payoff shifted down by the premium for longs, or the mirror shift for shorts). These four basic shapes are the alphabet of options trading — every strategy you'll encounter later (spreads, straddles, collars) is built by adding several of these shapes together:

![Profit diagrams for long call, short call, long put, and short put, each a two-segment line kinked at the strike](/diagrams/stage-2/options-greeks-and-volatility/01-four-payoff-shapes.svg)

Long call and long put are flat at $-\text{premium}$ on the side where they expire worthless, then move one-for-one with $S$ once in-the-money — a call's line rises to the right, a put's rises to the left. A short call or short put is the exact mirror image, flipped top-to-bottom: flat at $+\text{premium}$, then moving one-for-one against the seller. Notice the short call's loss is unbounded (the stock can rise forever) while the short put's loss is merely large (it's capped once the stock hits zero).

A useful mental checkpoint: at $S = K$ exactly, the payoff is always zero for both calls and puts (the option is exactly "at the money," neither in-the-money nor out-of-the-money), so every payoff line passes through $(K, 0)$, and every profit line passes through $(K, -\text{premium})$ for a long position or $(K, +\text{premium})$ for a short position. If your diagram doesn't hit that point, you've made an arithmetic error somewhere — this is a fast way to sanity-check your own sketches.

*What would go wrong if you got this backwards:* a surprisingly common beginner mistake is drawing a put's payoff as if it behaved like a call (rising to the right). If you did that in practice — say, sizing a hedge — you'd buy protection that pays off exactly when you *don't* need it (when the stock is rising) and pays nothing when you do (when the stock is falling). Getting the direction of the kink right is not a cosmetic detail; it's the entire point of the instrument.

## Examples

**Example 1: A simple long call, worked end to end.**
You buy one call option on stock XYZ, strike $K = 50$, premium $3.20$ per share (options are quoted per share but typically represent 100 shares per contract; we'll work per-share here for clarity). At expiration:

- If $S = 45$: payoff $= \max(45-50, 0) = 0$. Profit $= 0 - 3.20 = -3.20$.
- If $S = 50$: payoff $= 0$. Profit $= -3.20$ (the breakeven has not yet been reached).
- If $S = 53.20$: payoff $= \max(53.20-50,0) = 3.20$. Profit $= 3.20 - 3.20 = 0$. This is the **breakeven point**: $K + \text{premium}$.
- If $S = 60$: payoff $= 10$. Profit $= 10 - 3.20 = 6.80$.

*Why this matters on a desk:* the breakeven ($K$ + premium paid, for a call) is one of the first numbers a trader quotes when asked "does this trade make sense?" It tells you exactly how far the stock has to move just to get back to flat, before you've made a cent.

**Example 2: Comparing a long put to short stock.**
Suppose XYZ trades at $S=50$ and you're bearish. You could short the stock (borrow and sell 100 shares), which has *unlimited* upside risk if the stock rallies. Alternatively, you buy a put, strike $K=50$, premium $2.50$. If the stock falls to $S=40$: put payoff $=10$, profit $=7.50$. If the stock instead rallies to $S=70$ (bad news for a bear), your put payoff is $0$ and your loss is capped at $-2.50$ — compare that to a short-stock position, which would have lost $20$ per share.

*Why this matters on a desk:* this is the core sales pitch for buying options over using leverage or shorting directly — you trade some of your potential profit (the premium, and the fact you need the stock to move past breakeven) for a hard cap on your loss. Risk managers love this asymmetry; it's why "long optionality" is a phrase you'll hear constantly around risk desks.

**Example 3: A short put, and why premium collection isn't free money.**
You sell (write) a put on XYZ, strike $K=45$, and collect a premium of $1.80$. If the stock stays above $45$ at expiration, the put expires worthless, and you keep the full $1.80$ — a good outcome for you. But if the stock craters to $S=30$, the payoff you owe is $\max(45-30,0)=15$, and your profit is $1.80 - 15 = -13.20$. Selling puts is a common strategy for traders willing to buy the stock at a discount (the strike), but it is *not* a low-risk way to earn premium income — the loss on a big downside move dwarfs the premium collected.

## Problems

**Problem 1.** You buy a call option on stock ABC with strike $K=75$ for a premium of $2.10$. Compute the profit at expiration if $S$ is: (a) $70$, (b) $75$, (c) $77.10$, (d) $85$.

**Problem 2.** You buy a put option on stock ABC with strike $K=75$ for a premium of $3.00$. Find the breakeven stock price, and compute profit if $S=60$ at expiration.

**Problem 3.** You sell (write) a call option, strike $K=120$, and collect a premium of $5.00$. At what stock price does your profit become exactly zero? What is your profit if the stock closes at $S=140$? At $S=100$?

**Problem 4.** A trader is deciding between two ways to express a bullish view on a stock currently at $S=40$: (a) buy 100 shares outright, or (b) buy one call option, strike $K=40$, premium $2.50$ (covering 100 shares). Compare the profit of each approach if the stock ends at $S=50$, and again if it ends at $S=30$. What is the maximum possible loss under each approach?

**Problem 5.** You simultaneously buy a call with strike $K=50$ for premium $4$ and buy a put with strike $K=50$ for premium $3.50$ (this combination is called a **straddle** — you'll see it again later in the course). Write the combined profit as a function of $S$, and find both breakeven points.

**Problem 6.** A short put writer, strike $K=90$, collected premium $4.50$. Their broker requires them to post margin equal to 20% of the strike value. If they instead had simply placed a limit order to buy the stock at $90$, how would the cash outcomes compare if the stock ends at $S=80$? (Assume 100 shares / 1 contract in both cases, and ignore interest on margin.)

## Solutions

**Solution 1.** Payoff $=\max(S-75,0)$, profit $=$ payoff $-2.10$.
(a) $S=70$: payoff $=0$, profit $=-2.10$.
(b) $S=75$: payoff $=0$, profit $=-2.10$.
(c) $S=77.10$: payoff $=2.10$, profit $=0$ (this is the breakeven, $K+\text{premium}=75+2.10$).
(d) $S=85$: payoff $=10$, profit $=10-2.10=7.90$.

**Solution 2.** For a long put, breakeven is $K - \text{premium} = 75 - 3.00 = 72.00$. At $S=60$: payoff $=\max(75-60,0)=15$, profit $=15-3.00=12.00$.

**Solution 3.** As a short call, profit $=\text{premium} - \max(S-120,0) = 5.00 - \max(S-120,0)$. This equals zero when $\max(S-120,0)=5$, i.e. $S=125$ (breakeven for a short call is $K+\text{premium}$, same number as for the long call — only the sign of the resulting profit differs). At $S=140$: payoff owed $=20$, profit $=5-20=-15$. At $S=100$ (below strike): payoff owed $=0$, profit $=+5.00$, the maximum possible gain.

**Solution 4.** 
(a) Stock at $S=50$: profit per share $=50-40=10$, total $=1{,}000$. Stock at $S=30$: profit $=30-40=-10$, total $=-1{,}000$. Max loss $=4{,}000$ (if stock goes to zero, ignoring the practical floor).
(b) Call at $S=50$: payoff $=\max(50-40,0)=10$, profit $=10-2.50=7.50$ per share, total $=750$. Call at $S=30$: payoff $=0$, profit $=-2.50$ per share, total $=-250$. Max loss $=250$ (the full premium, regardless of how far the stock falls).
Takeaway: the call gives up some upside ($750$ vs. $1{,}000$) in exchange for a dramatically smaller and hard-capped downside ($250$ vs. up to $4{,}000$).

**Solution 5.** Combined profit $= \max(S-50,0) + \max(50-S,0) - 4 - 3.50 = \max(S-50,0)+\max(50-S,0) - 7.50$. For $S \ge 50$, this is $(S-50) - 7.50$; for $S < 50$, this is $(50-S)-7.50$. In both cases the position only profits once the stock has moved more than $7.50$ away from $50$ in *either* direction. Breakevens: $S = 50+7.50=57.50$ and $S=50-7.50=42.50$. Between $42.50$ and $57.50$, the position loses money, with the maximum loss of $-7.50$ occurring exactly at $S=50$ (both options expire worthless, and the full combined premium is lost).

**Solution 6.** Short put: keeps the $4.50$ premium regardless, but if $S=80$, owes payoff $=\max(90-80,0)=10$, net profit $=4.50-10=-5.50$ per share, i.e. $-550$ total, while having tied up margin of $0.20 \times 90 \times 100 = 1{,}800$ along the way. Limit buy at $90$: if filled, the trader owns stock bought at $90$ now worth $80$, an unrealized loss of $-10$ per share, i.e. $-1{,}000$ total — worse than the put writer's outcome, because the put writer at least pocketed the premium first. This illustrates why cash-secured put writing is often pitched as "getting paid to place a limit order" — the premium cushions the loss on assignment, though it doesn't eliminate downside risk.
