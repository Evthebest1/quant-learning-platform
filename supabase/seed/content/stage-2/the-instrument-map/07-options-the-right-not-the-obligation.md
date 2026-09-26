---
title: "Options: The Right, Not the Obligation"
order: 7
est_minutes: 32
---

## Theory

In Lesson 6, both sides of a forward or futures contract are *obligated* to complete the trade — the long side must buy, the short side must sell, no matter what happens to the price. This lesson introduces a derivative built around a completely different idea: one side gets a choice.

### Step 1: The core idea — paying for a choice, not a commitment

Imagine you're interested in a house priced at 300,000 today, but you're not ready to commit. You pay the seller 5,000 for a special agreement: over the next six months, you have the *right* — but not the obligation — to buy the house for exactly 300,000, whenever you want during that window. If the neighborhood suddenly becomes desirable and similar houses start selling for 340,000, you exercise your right, buying at your locked-in 300,000 and immediately holding something worth much more. If instead the neighborhood declines and similar houses now sell for 270,000, you simply let your right expire unused — you're not obligated to buy an overpriced house, and your only loss is the 5,000 you already paid for the choice itself.

This is the entire idea behind an **option**: a contract that gives its buyer the *right, but not the obligation*, to buy or sell a specific asset at a specific price, by (or on) a specific date, in exchange for an upfront payment. That upfront payment is called the **premium** — it's what the option costs to buy, similar to the 5,000 in our house example.

**Why this matters before going further:** the word "option" is not a marketing name — it is the precise legal and financial description of what you're buying. You are buying optionality: the freedom to act if it benefits you, and the freedom to walk away if it doesn't, with the maximum you can ever lose fixed and known upfront (the premium), no matter how badly the price moves against you. This asymmetry — capped downside, uncapped or large upside — is the single most important feature that separates options from the forwards and futures of Lesson 6, where both sides face full, symmetric exposure to price moves in either direction.

### Step 2: Calls and puts — the two flavors of the right

**Step 2a — the call option.** A **call option** gives its buyer the right to *buy* the underlying asset at a fixed price. You want a call when you expect the price to rise — the house example above was a call option on the house.

**Step 2b — the put option.** A **put option** gives its buyer the right to *sell* the underlying asset at a fixed price. You want a put when you expect the price to fall. Imagine instead you own a stock currently worth 50 and you're worried it might drop — you could buy a put giving you the right to sell that stock for 50 no matter how low it falls, protecting yourself the same way an insurance policy protects your car.

**Step 2c — the vocabulary you need before going further.** The fixed price written into the contract — 300,000 in the house example — is called the **strike price** (or **exercise price**). The date the right expires is the **expiration date**. Using the right (buying, for a call, or selling, for a put, at the strike price) is called **exercising** the option.

### Step 3: Two sides to every option — buyer and seller have opposite risk profiles

**Step 3a — the option buyer.** As we've established, the buyer of an option pays the premium upfront and then has a choice: exercise if it's profitable to do so, or let the option expire worthless if it's not. The buyer's maximum possible loss is the premium paid — nothing more, ever.

**Step 3b — the option seller (the "writer").** Here's the part beginners most often overlook: for every option buyer holding a right, there must be an option **seller** (also called the **writer**) on the other side, who *sold* that right and collected the premium. The seller has the mirror-image obligation: if the buyer chooses to exercise, the seller *must* comply — a call seller must sell the underlying at the strike price if asked, and a put seller must buy the underlying at the strike price if asked, regardless of how unfavorable that has become for them.

**Why this matters — what would go wrong if you ignored it?** A new trader who only ever buys options might never think carefully about the seller's side, and so might badly underestimate risk when they eventually consider *selling* options themselves (a common and legitimate strategy). While an option buyer's loss is capped at the premium, an option seller's loss can be very large — in the case of selling a call, potentially unlimited, since there's no ceiling on how high a stock's price can rise, and the seller is on the hook to deliver at the old, now-far-too-low, strike price. Never treat "options" as a single, uniformly safe or uniformly risky idea — the risk profile is completely different depending on whether you're the buyer or the seller of a given right.

### Step 4: Working out an option's payoff at expiration — building it step by step

**Step 4a — the call option payoff.** Suppose you hold a call option with a strike price $K$, and at expiration the underlying asset's price is $S$. Should you exercise?

- If $S > K$ (the market price is above the strike), exercising lets you buy at $K$ and the asset is immediately worth $S$ — a gain of $S - K$. You would exercise.
- If $S \le K$ (the market price is at or below the strike), exercising would mean buying at $K$ something worth only $S$ or less — a bad deal. You simply let it expire, and your payoff is 0.

Putting these two cases together, the payoff of a call option at expiration is:

$$\text{Call Payoff} = \max(S - K,\ 0)$$

**Step 4b — the put option payoff, by the same logic.** For a put option with strike $K$:

- If $S < K$ (the market price is below the strike), exercising lets you sell at $K$ something only worth $S$ — a gain of $K - S$. You would exercise.
- If $S \ge K$, exercising would mean selling at $K$ something already worth $S$ or more — pointless. You let it expire, payoff 0.

$$\text{Put Payoff} = \max(K - S,\ 0)$$

**Step 4c — turning payoff into profit.** Payoff is not the same as profit — profit must subtract what you originally paid for the option (the premium). If you paid a premium of $p$ for the call, your profit at expiration is the payoff minus that premium: $\max(S - K, 0) - p$. This is why an option can have a positive payoff (it was worth exercising) but still be an overall loss once you account for the premium you paid — the price move simply wasn't large enough to cover your initial cost.

**Step 4d — breakeven, the point where profit turns from negative to zero.** For a call option, breakeven occurs when the payoff exactly equals the premium paid, meaning $S - K = p$, or $S = K + p$. Below this price, the position is a net loss (at most the full premium, if the option isn't exercised); above it, the position turns into a net profit. This single number — strike plus premium — is one of the first things an options trader checks on any new position.

![Call and put payoff and profit lines, each with breakeven marked where the profit line crosses zero](/diagrams/stage-2/the-instrument-map/11-call-put-payoff-breakeven.svg)

The dashed line is payoff; the solid line is profit, sitting exactly one premium below it. Notice where the solid line crosses zero — that's breakeven, and it's always shifted away from the strike by the size of the premium.

### Step 5: Intrinsic value and time value — why a premium is more than "how far in the money"

**Step 5a — intrinsic value.** The **intrinsic value** of an option is simply how much it would be worth if exercised right now — for a call, $\max(S - K, 0)$ using today's price instead of the expiration price; for a put, $\max(K - S, 0)$. This is the "guaranteed" component of the option's worth today.

**Step 5b — time value.** An option almost always trades for *more* than its intrinsic value, because there's still time left for the price to move further in the buyer's favor before expiration — and that remaining possibility has value too. The gap between the option's actual market premium and its intrinsic value is called **time value**. An option with a lot of time remaining until expiration, or on an asset that moves around a great deal (higher volatility), will have more time value, because there's more opportunity for a favorable price swing before the clock runs out.

![Two bars with identical intrinsic value: the six-month option carries much more time value on top, for a higher total premium](/diagrams/stage-2/the-instrument-map/12-time-value-vs-time-to-expiry.svg)

**Why this matters — what would go wrong if you ignored time value?** A beginner might see an option that's deep "in the money" (meaning it already has a large positive intrinsic value) and think its entire premium reflects a bargain. But part of what you're paying for is time value, which mechanically shrinks every single day as expiration approaches (a process called **time decay**) — even if the underlying price doesn't move at all. This is why options are sometimes described as a "wasting asset" for the buyer: time itself works against you unless the price moves favorably enough, and fast enough, to outrun that decay.

### Step 6: Connecting options back to the instrument map

Recall Lesson 1's Example 2, comparing owning Atlas Robotics stock (an equity, cash instrument) to holding a call option on that same stock (a derivative). You now have the full vocabulary to understand exactly why those two claims behave so differently: the shareholder has straight-line exposure in both directions (unlimited upside, with a loss of up to the full purchase price); the option buyer has a capped, known maximum loss (the premium) and only benefits if the price clears the strike by enough to cover that premium. Every derivative in this module — forwards, futures, now options, and swaps next in Lesson 8 — is a different specific shape of "claim calculated from an underlying price," and options are the first one where that shape is asymmetric rather than a straight-line, one-to-one relationship with the underlying's price.

## Examples

**Example 1: A protective put, worked through completely.**
You own 100 shares of a stock currently trading at 60. Worried about a potential decline, you buy a put option with a strike price of 55, paying a premium of 3 per share (300 total for the 100-share contract). If the stock crashes to 40 at expiration, your put payoff is $\max(55 - 40, 0) = 15$ per share, giving you $15 \times 100 = 1{,}500$, which offsets most of the loss on your shares (which fell from 60 to 40, a 20-per-share loss, or 2,000 total) — your net loss across both positions, including the 300 premium, is 2,000 − 1,500 + 300 = 800, far smaller than the 2,000 you would have lost holding the stock alone. If instead the stock rises to 70, your put expires worthless (payoff 0, since $55 - 70$ is negative), and you simply lose the 300 premium — but your shares have gained 1,000 (10 per share × 100 shares), so you're still comfortably ahead overall. *Why this matters on a desk:* this is a textbook hedge, directly analogous to the forward-contract hedges in Lesson 6, but with a crucial difference — because it's an option, not a forward, you keep the upside if the stock rises, paying only the fixed premium as the cost of that protection, rather than giving up the upside entirely as the wheat farmer did in Lesson 6's Example 1.

**Example 2: Comparing payoff to profit on a call.**
You buy a call option with a strike price of 100, paying a premium of 4. At expiration, the stock price is 108. Payoff = $\max(108 - 100, 0) = 8$. Profit = payoff minus premium = $8 - 4 = 4$. Now suppose instead the stock price at expiration is only 102. Payoff = $\max(102 - 100, 0) = 2$. Profit = $2 - 4 = -2$ — a net loss, even though the option had a positive payoff and was technically worth exercising, because the 2-point move wasn't enough to cover the 4-point premium you paid upfront. *Why this matters on a desk:* this distinction between "payoff" and "profit" trips up nearly every beginner at least once, and professional traders are constantly mentally translating between the two — always know your breakeven (Step 4d), not just whether the option finished in-the-money.

**Example 3: Selling a call and facing the mirror-image risk.**
A trader sells (writes) a call option with a strike price of 50, collecting a premium of 2 (their maximum possible gain, received upfront). If the stock stays at or below 50 at expiration, the option expires worthless, and the seller simply keeps the full 2 premium as pure profit. But if the stock unexpectedly surges to 90, the buyer exercises, and the seller must sell the stock at 50 — even though it's worth 90 — a loss of $90 - 50 = 40$ per share on the transaction, only partly offset by the 2 premium originally collected, for a net loss of 38 per share. *Why this matters on a desk:* this example makes Step 3b's warning concrete — the seller's maximum gain was small and fixed (2), but their potential loss was large and, in principle, unlimited if the stock kept climbing, which is exactly why professional call-selling desks manage this risk very carefully rather than treating it as free income.

## Problems

**Problem 1.** Explain, using the house example from Step 1, why an option buyer's maximum possible loss is always known and fixed in advance, no matter how badly the price moves against them.

**Problem 2.** You hold a put option with a strike price of 40. At expiration, the underlying stock is trading at 33. Calculate the payoff of the put option using the formula from Step 4b, and explain in words why exercising is the correct choice here.

**Problem 3.** You bought a call option with a strike price of 75 for a premium of 5. At expiration, the stock is trading at 77. Calculate both the payoff and the profit, and explain why they are different numbers.

**Problem 4.** Using your answer from Problem 3, calculate the breakeven price for this call option using the formula from Step 4d, and confirm that 77 is below that breakeven (consistent with the negative or small profit you calculated).

**Problem 5.** Explain the difference in maximum possible loss between (a) someone who buys a call option and (b) someone who sells (writes) a call option, and explain why this asymmetry exists.

**Problem 6 (challenge).** Two call options exist on the same stock with the same strike price: Option A expires in one week, and Option B expires in six months. Both currently have the exact same intrinsic value (the stock price is identical, and so is the strike). Explain, using the concept of time value from Step 5b, which option should have a higher premium, and why, connecting your answer to the idea of time decay.

## Solutions

**Solution 1.** An option buyer pays a premium upfront and then has a right, not an obligation — if the price moves unfavorably, they simply choose not to exercise the option, letting it expire worthless, exactly as the house buyer in Step 1 would walk away from an overpriced house rather than exercise their option to buy it. Because the worst possible outcome is always "the option expires unused," the buyer's loss can never exceed the premium they already paid, regardless of how far the price moves in the wrong direction — unlike an obligation (as in a forward contract from Lesson 6), where there is no equivalent "walk away" choice and losses can grow without a similar floor.

**Solution 2.** Put payoff = $\max(K - S, 0) = \max(40 - 33, 0) = \max(7, 0) = 7$. Exercising is correct here because the put gives the right to *sell* at the strike price of 40, and the stock is only worth 33 in the market — by exercising, you sell for 40 something the market only values at 33, capturing the 7-per-share difference, which is strictly better than not exercising (which would yield a payoff of 0).

**Solution 3.** Payoff = $\max(S - K, 0) = \max(77 - 75, 0) = 2$. Profit = payoff − premium = $2 - 5 = -3$, a net loss. These numbers differ because payoff only measures the value of exercising the option itself, while profit also accounts for what you originally paid (the premium) to acquire that right — here, the 2-point favorable move wasn't large enough to cover the 5-point premium, resulting in an overall loss even though the option technically had positive value at expiration.

**Solution 4.** Breakeven = strike + premium = $75 + 5 = 80$. Since the actual expiration price of 77 is below this breakeven of 80, the position should show a loss, which matches the −3 profit calculated in Solution 3 (the position only becomes net-profitable once the stock price exceeds 80).

**Solution 5.** The call buyer's maximum possible loss is capped at the premium they paid, because their worst-case action is simply not exercising, exactly as described in Solution 1. The call seller's maximum possible loss is, in principle, unlimited, because there is no ceiling on how high the underlying stock's price can rise, and if the buyer exercises, the seller must sell the stock at the (now far too low) strike price — meaning the seller's loss grows without a fixed limit as the stock price keeps climbing. This asymmetry exists because the buyer holds a right (with a built-in "walk away" option) while the seller holds an obligation (with no equivalent escape once the buyer chooses to exercise) — the exact buyer/seller distinction established in Step 3.

**Solution 6.** Option B (the six-month option) should have the higher premium, even though both options currently have identical intrinsic value. This is because Option B has far more time remaining until expiration, giving the underlying stock much more opportunity to move favorably before the option expires — and that extra opportunity is exactly what time value represents (Step 5b). Option A, with only one week left, has very little time for a favorable move to occur, so its time value is small, and it will lose whatever time value it has left very quickly as time decay accelerates near expiration. In short: more time remaining means more time value means a higher premium for the same intrinsic value, all else being equal.
