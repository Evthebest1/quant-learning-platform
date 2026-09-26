---
title: "The Bid-Ask Spread and the Cost of Trading"
order: 4
est_minutes: 24
---

## Theory

You now know what a bid and an ask are (Lesson 2), and you know that a market order gets filled against whatever the best price on the other side happens to be (Lesson 3). This lesson connects those two facts to reveal something that surprises almost every beginner: simply buying and then immediately selling back — doing nothing else, no price movement, no waiting — loses you money. That built-in cost is called the **bid-ask spread**, and understanding it precisely is one of the most practically useful things you'll learn in this entire course.

**Step 1: The spread is just the gap between the best bid and the best ask.**

Recall from Lesson 2: the best bid is the highest price a buyer currently offers, and the best ask is the lowest price a seller currently asks. These are almost never the exact same number — there's typically a small gap between them. That gap is the **bid-ask spread**, defined simply as:

$$\text{Spread} = \text{Best Ask} - \text{Best Bid}$$

If the best bid is \$49.98 and the best ask is 50.05 (the NUVA example from Lesson 2 used 24.50/24.55 — let's use fresh numbers here), the spread is $50.05 - 49.98 = 0.07$, or 7 cents.

**Step 2: Why does this gap exist at all? Think about it from the seller's perspective first.**

Here's the plain-language intuition, before any formulas. Imagine you own a used bicycle and you're willing to sell it for as little as \$200 if you had to. But you don't *list* it for 200 — you list it for 230, because you're hoping to get more, and listing higher costs you nothing if a buyer is willing to pay it. Meanwhile, a buyer shopping for a bike might genuinely be willing to pay up to 220, but they open by offering \$190, hoping to get a bargain. Nobody is being dishonest — both sides are simply trying to get the best price they can, and the "true" fair value of the bike sits somewhere in between their two offers. The bid-ask spread in a stock works exactly the same way: buyers bid a little below what they'd truly be willing to pay, and sellers ask a little above what they'd truly be willing to accept, and the market price sits somewhere in that gap.

**Step 3: This means buying and immediately selling back always loses you the spread — even with a "flat" stock.**

Now formalize the bicycle intuition. Suppose you buy a stock right now with a market order — you pay the best ask (Lesson 3, Step 1). One second later, having changed your mind, you sell it back immediately with another market order — you receive the best bid. If the price genuinely hasn't moved at all in that one second, you paid the ask and received the bid, and:

$$\text{Round-trip loss} = \text{Ask} - \text{Bid} = \text{Spread}$$

*Why this matters / what would go wrong if you got this backwards:* A beginner might assume that if a stock's price is unchanged, buying and selling back should be a wash — zero gain, zero loss. It's not. You lose exactly the spread, every single time, regardless of whether the price moved. This is the single most basic, unavoidable cost of trading, and it exists purely because of market structure — it has nothing to do with being right or wrong about where the stock is headed.

**Step 4: The spread is usually quoted as a fraction of price — "in basis points" or as a percentage — because a fixed dollar spread means very different things for a cheap stock versus an expensive one.**

A 7-cent spread on a \$50 stock is a very different cost than a 7-cent spread on a \$5 stock. To compare spreads fairly across different stocks, traders usually express the spread as a percentage of price:

$$\text{Spread \%} = \frac{\text{Spread}}{\text{Mid-price}} \times 100$$

where the **mid-price** (or "mid") is simply the average of the best bid and best ask, $\text{Mid} = \frac{\text{Bid} + \text{Ask}}{2}$, used as a convenient stand-in for "the current fair price" since it sits exactly between what buyers and sellers are offering. A 7-cent spread on a 50 mid-price is $\frac{0.07}{50} \times 100 = 0.14\%$ — quite tight. The same 7-cent spread on a 5 stock would be $\frac{0.07}{5} \times 100 = 1.4\%$ — ten times more expensive relative to the trade size. This is exactly why cheap, thinly-traded stocks tend to feel far more "expensive to trade" than their low share price suggests.

**Step 5: What determines whether a spread is wide or narrow? Primarily, how much competition and trading activity exists.**

A **narrow (tight) spread** means the best bid and ask are very close together — this happens on heavily traded stocks (think large, popular companies) where many traders are constantly competing to offer the best price, and where — crucially — someone offering a slightly better price than the current best bid/ask has a good chance of getting filled quickly, making that competition worthwhile. A **wide spread** means a large gap — this happens on thinly traded, obscure, or highly volatile stocks, where fewer participants are willing to post resting orders, partly because they're less confident about the "true" value and partly because there's less reward for being competitive if trading volume is low anyway.

This connects directly forward to Lesson 5: the traders who specialize in constantly posting both a bid and an ask, profiting from the spread by buying at their bid and selling at their ask over and over, are called **market makers**, and the width of the spread is essentially the price they charge for providing that constant availability to trade. We'll build that idea out fully next lesson — for now, just note that the spread isn't an accident or a flaw in the market; it's compensation for someone being willing to always be there, ready to take the other side of your trade.

**Step 6: The spread is a real, measurable transaction cost — separate from broker commissions.**

Many beginners think "commission-free trading" means trading is free. It doesn't — even with a \$0 commission broker, you still pay the spread every time you cross it with a market order (or an aggressively priced limit order). This is sometimes called an **implicit cost**, because it doesn't show up as a line-item fee on your statement the way a commission would — it's baked into the price you receive, invisible unless you specifically compare it to the mid-price. Professional traders track spread costs meticulously precisely because they're easy to overlook, and across thousands of trades they add up to real money.

Put together: the bid-ask spread is the unavoidable, structural cost of demanding immediate execution, arising from the natural gap between what buyers offer and sellers ask. It's usually measured relative to price (as a percentage) so it can be compared across stocks, it tends to be narrower for actively traded stocks and wider for illiquid ones, and it exists as compensation to whoever is willing to constantly stand ready on both sides of the market — a role we examine in full in the next lesson.

## Examples

**Example 1: Computing a round-trip spread cost**

Stock ABCD has best bid \$120.40 and best ask 120.55. A trader buys 100 shares at market (paying the ask, 120.55) and, five minutes later with the price completely unchanged, sells all 100 shares at market (receiving the bid, \$120.40).

$$\text{Loss} = 100 \times (120.55 - 120.40) = 100 \times 0.15 = \$15.00$$

*Why this matters on a desk:* Even though the trader correctly judged that the stock's "value" didn't change, they still lost \$15 purely to the spread. Any trading strategy that involves frequent buying and selling needs to overcome this cost just to break even — a strategy that predicts price moves correctly only 51% of the time can still lose money overall if the spread costs more than the edge it captures.

**Example 2: Comparing spread as a percentage across two stocks**

Stock LOWP trades with best bid \$4.90 and best ask 5.00 (spread = 0.10). Stock HIGHP trades with best bid 199.80 and best ask 200.20 (spread = \$0.40).

$$\text{LOWP spread \%} = \frac{0.10}{4.95} \times 100 \approx 2.02\%$$
$$\text{HIGHP spread \%} = \frac{0.40}{200.00} \times 100 = 0.20\%$$

![Dollar spread bar chart makes HIGHP look pricier, but the percentage-of-price chart shows LOWP is ten times more expensive to trade](/diagrams/stage-2/market-microstructure/06-spread-pct-comparison.svg)

*Why this matters on a desk:* Even though HIGHP has a larger dollar spread (\$0.40 vs. \$0.10), it's actually roughly ten times *cheaper* to trade as a fraction of price. A trader comparing "which stock is more expensive to trade" purely by looking at the raw dollar spread would get the wrong answer — always normalize by price.

**Example 3: A wide spread on an illiquid stock**

A small, thinly traded stock, MICROX, shows best bid \$8.20 and best ask 8.90 — a 70-cent spread on an \$8.55 mid-price.

$$\text{Spread \%} = \frac{0.70}{8.55} \times 100 \approx 8.19\%$$

*Why this matters on a desk:* An 8%+ spread means a trader who buys and immediately reverses loses over 8% instantly — before the stock has to move against them at all. This is exactly why professional desks treat illiquid names with extra caution: the built-in cost of getting in and out can dwarf a strategy's expected profit margin on any single trade.

## Problems

**Problem 1.** A stock has best bid \$62.10 and best ask \$62.25. Compute the spread in dollars and the mid-price.

**Problem 2.** Using the stock from Problem 1, compute the spread as a percentage of the mid-price.

**Problem 3.** A trader buys 500 shares at the ask (\$62.25) and, with prices unchanged, sells all 500 shares at the bid (\$62.10) thirty seconds later. Compute the total dollar loss purely from the spread.

**Problem 4.** Stock J has bid \$9.95 / ask 10.05. Stock K has bid 149.00 / ask \$149.20. Which stock is more expensive to trade as a percentage of price, and by how much (in percentage points)?

**Problem 5.** Explain, using the "compensation for standing ready to trade" idea from Step 5, why a stock that trades only a few hundred shares per day typically has a much wider percentage spread than a stock that trades tens of millions of shares per day.

**Problem 6.** A new trader says: "My broker charges zero commission, so my only cost is if the stock price moves against me." Identify the flaw in this statement and rewrite it correctly, incorporating the concept of implicit costs from Step 6.

## Solutions

**Solution 1.** Spread $= 62.25 - 62.10 = 0.15$. Mid-price $= \frac{62.10 + 62.25}{2} = 62.175$.

**Solution 2.** Spread \% $= \frac{0.15}{62.175} \times 100 \approx 0.241\%$.

**Solution 3.** Loss $= 500 \times (62.25 - 62.10) = 500 \times 0.15 = 75.00$.

**Solution 4.** Stock J: spread $= 10.05 - 9.95 = 0.10$, mid $= 10.00$, spread \% $= \frac{0.10}{10.00} \times 100 = 1.00\%$. Stock K: spread $= 149.20 - 149.00 = 0.20$, mid $= 149.10$, spread \% $= \frac{0.20}{149.10} \times 100 \approx 0.134\%$. Stock J is more expensive to trade as a percentage of price, by approximately $1.00\% - 0.134\% = 0.866$ percentage points, even though its dollar spread (0.10) is smaller than Stock K's (\$0.20) — another reminder to always compare spreads in percentage terms, not raw dollars.

**Solution 5.** A stock trading only a few hundred shares a day attracts very few participants willing to post resting limit orders, because there's little reward for being competitive (few trades happen anyway) and more uncertainty about the "true" price given how rarely it trades — so whoever does post a quote demands more compensation (a wider spread) for the risk and inconvenience of being one of the only ones providing liquidity. A stock trading tens of millions of shares a day has intense competition among many participants (including dedicated market makers, covered in Lesson 5) all trying to capture trading volume by offering tighter prices than each other, which mechanically compresses the spread toward the minimum needed to compensate for the (much lower, per-trade) risk of quoting continuously on an actively traded name.

**Solution 6.** The flaw is treating "zero commission" as "zero cost." Even with no commission fee, every market order (or aggressively priced limit order) still crosses the bid-ask spread, paying the ask when buying and receiving the bid when selling — this is a real cost, just not one itemized as a fee. A corrected statement: "My broker charges zero commission, but I still pay the bid-ask spread on every trade (an implicit cost, invisible on my statement but real), plus I'm exposed to the price moving against me after I trade."
