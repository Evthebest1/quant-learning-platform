---
title: "Options Are Insurance, So Who Sells It?"
topic_tag: "derivatives"
---

A put option is an insurance policy. You pay a premium up front, and if something bad happens (the stock falls below the strike) the policy pays out. If nothing bad happens, the premium is gone, just like the money you spend on car insurance in a year without accidents. This framing is more than an analogy. It explains why options are priced the way they are, why the people who sell them earn money most of the time, and why they occasionally lose spectacularly.

## The policy, in numbers

Take a stock index at 100. You want protection against a drop of more than 5% over the next month, so you buy a one-month put struck at 95. At 20% implied volatility and zero rates, Black-Scholes prices it at about \$0.58 per unit of index.

Mapping the insurance vocabulary:

| Insurance | Put option |
|---|---|
| Premium | Option price, \$0.58 |
| Deductible | The first 5% of losses (100 down to 95) |
| Coverage | Every point below 95 |
| Policy term | One month |

If the index finishes at 97, the put expires worthless and you are out \$0.58. If it finishes at 80, the put pays \$15, and your net gain on the policy is about \$14.42.

## Is the premium fair?

An insurer prices a policy above the expected payout, because it needs a profit margin and a buffer for bad years. Options work the same way.

Suppose the index actually moves with 15% volatility over the month, rather than the 20% the market charged. The fair value of the same put, priced at 15%, is only about \$0.24. The buyer paid \$0.58 for protection whose expected payout, under that scenario, is about \$0.24. The difference is the insurer's margin, which in options markets is called the variance risk premium.

Under the 15% assumption, the chance of the index finishing below 95 is roughly 12%. So roughly seven months out of eight, the seller simply keeps the \$0.58. Occasionally they pay out a modest amount. And very rarely, they pay out a catastrophe.

## The seller's problem: a few terrible months

Look at it from the seller's side. Each month they collect \$0.58. In the month the index crashes to 80, they pay \$15. That one event costs about $15 - 0.58 = 14.42$, which is roughly **25 months of premium**.

This is the defining feature of insurance selling: the income is small and frequent, the losses are large and rare, and the losses are correlated with the rest of the world going wrong. A home insurer faces its worst year when a hurricane hits every client at once. An option seller faces its worst month when the whole market crashes, which is also when the rest of their portfolio falls, credit lines tighten and margin calls arrive.

Buyers are rational to overpay, and sellers are rational to demand a margin. The buyer is hedging a risk they cannot afford; the seller is being paid to carry it.

## Who actually sells the insurance?

If so many investors want to buy puts, someone must be writing them. The main natural sellers are:

**Market makers and dealers.** Banks and trading firms quote options all day and often end up short the options their clients buy. They do not usually want to hold the risk. They delta-hedge (trading the underlying to offset directional exposure) and try to earn the spread and the variance risk premium, while limiting tail exposure by buying some protection elsewhere. When dealers end up heavily short options, their hedging activity can amplify market moves: they must sell into falling markets to stay hedged.

**Volatility-selling funds.** Some hedge funds and asset managers run strategies whose explicit purpose is to harvest the variance risk premium, selling options systematically and managing the tail with position limits and hedges.

**Income investors.** Many individual and institutional investors sell covered calls (calls against stock they own) or cash-secured puts to "earn income." They are selling insurance, often without thinking of it that way. The income is real; so is the risk, even if it is hidden until a big move.

**Structured product issuers.** Many retail structured notes offer an attractive coupon in exchange for exposure to a market fall. The investor who buys such a note is effectively selling a put to the bank that issued it, and the coupon is the premium. The "Exotic & Structured Products" module breaks down several of these.

**Corporates and producers.** In commodities, producers sometimes sell calls on their future output, accepting a cap on the upside in exchange for premium income.

## Why the buyers keep buying

It might seem irrational to keep paying more than the expected payout. It is not, for the same reason buying home insurance is not irrational. What matters is not the expected payout but when it arrives. A payout during a crash is worth far more to a buyer than the same amount in a calm month, because it arrives exactly when they need cash and when other assets are cheap. A pension fund that must meet obligations, or a manager whose clients will leave after a large loss, can justify paying a steady premium to cut off the worst outcomes. The tail hedging article looks at how expensive that can get.

## Lessons for a future quant

Three practical points follow from the insurance framing.

1. **A high win rate says nothing on its own.** An option-selling strategy that wins 90% of months can still have a negative expected value if the losing months are large enough. Always look at the size of losses, not just their frequency.
2. **Backtests of insurance selling are dangerous.** A five-year window without a crash makes insurance selling look like a money machine. The strategy's true risk only appears in the rare periods your data may not include.
3. **Know which side you are on.** Every options trade is either buying or selling insurance on some scenario. Covered calls sell insurance against a rally you would miss; protective puts buy insurance against a crash. Naming the side clarifies the risk.

## Takeaways

- A put is an insurance policy: premium up front, payout if the underlying falls past the strike.
- Option prices typically exceed expected payouts, and that margin is the variance risk premium.
- Selling options means small, frequent gains and rare, large losses that coincide with market crashes.
- Natural sellers include dealers, volatility funds, income investors and, indirectly, buyers of structured notes.
- Buyers rationally overpay because a payout during a crash is worth more than the same amount in calm times.
