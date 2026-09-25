---
title: "Tail Hedging: What Insurance Really Costs"
topic_tag: "derivatives"
---

Every investor who lives through a sharp market crash asks the same question afterward: why wasn't I hedged? The answer is usually that hedging felt expensive in all the quiet months before the crash, and it was. Tail hedging, buying protection against rare, large losses, is one of the most debated topics in portfolio management because both sides are right. Protection saves you when it matters most, and it quietly drains returns the rest of the time. This article puts numbers on both halves so you can see the trade-off clearly.

## The setup

You manage a \$10 million equity portfolio that tracks a broad stock index, currently at 100. You worry about a crash. The textbook hedge is to buy **out-of-the-money put options**: contracts that pay off if the index falls below a strike price.

You choose puts struck at 90, 10% below the current level, expiring in three months. The market prices them at 25% implied volatility (downside puts usually trade at higher implied volatility than at-the-money options, the "skew"). With zero interest rates, Black-Scholes gives a price of about **\$1.32 per \$100 of notional**, and a delta of about −0.18.

To protect \$10 million, you buy puts on \$10 million of notional. Cost: about \$132,000 for three months.

## What you get: the crash scenario

Suppose the index falls 30% to 70 by expiry.

- The portfolio loses \$3 million.
- Each put pays $90 - 70 = 20$ per 100 of notional, so the puts pay \$2 million.
- Net loss: \$1 million from the first 10\% of the fall (the part below your strike is covered), plus the \$132,000 premium.

Instead of losing 30%, you lost about 11.3%. That is a dramatically different outcome, especially for an investor who might otherwise be forced to sell at the bottom.

It gets better if the crash happens early. Suppose the index hits 70 one month in, and implied volatility jumps to 50%, as it tends to during crashes. The puts, with two months left, are now worth about \$20.85 per 100 notional: more than their intrinsic value of 20, because the high volatility adds time value. The hedge now pays slightly more than the loss beyond the strike, and you can sell the puts and redeploy the cash at depressed prices. The combination of a price drop and a volatility spike is exactly why puts are such effective crash insurance.

## What you pay: the quiet years

Now the other side. If you roll this hedge every quarter, you spend about \$132,000 four times a year: roughly **\$528,000 a year, or 5.3% of the portfolio**. If the market does not crash, the puts expire worthless and that money is gone.

Think about what 5.3% a year does. If the portfolio would otherwise return 8% a year, a hedge costing 5.3% leaves you with about 2.7%. Over ten years without a crash, \$1 compounds to about \$2.16 unhedged but only about \$1.31 hedged. You have given up most of your long-run growth to protect against an event that may not happen in that decade.

This is the core tension. The crash payoff is enormous but rare; the cost is small but certain, every single quarter. And because investors are willing to overpay for protection, out-of-the-money puts have historically been priced above their average payoff. The buyer of insurance, on average, loses money on the insurance itself.

## Why buy it anyway

If puts lose money on average, why would a rational investor hold them? Several reasons, and they are not all equally strong:

- **Avoiding forced selling.** An investor who must meet redemptions, margin calls or spending needs during a crash may be forced to sell at the worst possible prices. The hedge prevents that, and its value to that investor is much larger than its expected payoff.
- **Rebalancing into the crash.** A hedged portfolio has cash at the bottom. Buying assets after a 30% fall can recover much of the insurance cost over the following years.
- **Allowing more risk elsewhere.** An investor with a hard floor on losses might run a bigger equity allocation than they otherwise could, and the extra expected return can outweigh the cost of the puts.
- **Survival.** For a leveraged fund, a 30% loss might mean closing down. No expected-value calculation matters if you are not around to collect it.

## Cheaper ways to buy protection

Because the full hedge is so expensive, practitioners use variations that trade coverage for cost:

1. **Put spreads.** Buy the 90 put and sell an 80 put (priced at about \$0.40 per 100 at, say, 30\% volatility, since further out-of-the-money puts carry even higher implied volatility). Net cost falls to about \$0.92 per 100, around 30% cheaper. But protection stops at 80: in a 30% crash, the spread pays only 10 per 100, or \$1 million, rather than \$2 million.
2. **Longer-dated or further out-of-the-money puts.** A one-year put struck at 80 at 25% volatility costs about \$2.27 per 100 per year, well under half the cost of rolling quarterly 90 puts. It only kicks in after a 20% fall, and it responds more slowly to short, sharp crashes.
3. **Collars.** Sell an out-of-the-money call to fund the put. You give up upside above the call strike. If markets rally strongly, the hedge costs you a lot in forgone gains.
4. **Buying protection when it is cheap.** Implied volatility varies over time. Some managers buy more protection when volatility is low and less when it is high. This helps, but volatility is often low right before it spikes, so it takes discipline to pay for insurance when nothing seems wrong.
5. **Not using options at all.** Simply holding less equity is the most transparent tail hedge. It reduces returns in good times too, but it has no expiry, no roll cost and no model risk.

## The seller's side

Every put bought is sold by someone. The sellers, including options market makers, volatility funds and insurance-like strategies, earn the premium most of the time. This is the volatility risk premium you meet in the companion article on who sells options insurance. Their profile is the mirror image of yours: steady gains, occasional devastating losses. A market maker selling you the 90 put will delta-hedge it, but as the article on discrete hedging shows, that hedge fails exactly during gaps and crashes, which is when the put matters.

## Measuring whether a hedge is worth it

A useful way to judge a tail hedge is to evaluate the whole portfolio rather than the hedge alone. Ask:

- What is the worst plausible drawdown with and without the hedge?
- What is the long-run growth rate with and without it, including realistic crash frequency?
- Would the hedge let you avoid a decision you would regret, such as selling at the bottom?

Looking at the hedge in isolation, it will almost always appear to lose money. That is the nature of insurance. The right question is whether the combined portfolio, with its lower worst case and its lower average, better fits the constraints you actually face.

## Takeaways

- Out-of-the-money puts turn a large crash loss into a bounded one: a 90 strike limits losses to about 10% plus premium.
- Protection is expensive when rolled continuously. Quarterly 10% out-of-the-money puts at 25% volatility cost about 5.3% a year in this example, enough to wipe out most long-run growth.
- On average, insurance loses money for the buyer; its value lies in avoiding forced selling, enabling rebalancing and surviving.
- Put spreads, longer-dated puts, collars and simply holding less equity all trade coverage for cost.
- Judge a tail hedge by what it does to the whole portfolio, not by its own P&L.
