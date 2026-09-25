---
title: "Carry Trades: Getting Paid to Wait"
topic_tag: "trading"
---

Most trades make money only if the price moves in your favor. A carry trade is different: it makes money if nothing happens. You hold a position that pays you a steady income, and as long as prices stay roughly where they are, you collect it. That sounds like free money, and it is not. Carry is compensation for bearing a specific kind of risk, one that tends to show up all at once and at the worst possible time. Understanding carry means understanding both halves: why the income exists, and what you are implicitly promising in return.

## The basic idea: borrow cheap, lend dear

The classic example is in currencies. Imagine two hypothetical currencies: a low-yield currency, L, where deposits pay 1% a year, and a high-yield currency, H, where deposits pay 5%. A carry trader borrows in L, converts to H, and deposits the money in H.

If the exchange rate does not change over the year, the trader earns 5% on the deposit, pays 1% on the loan, and keeps the 4% difference. Nothing had to go right. The trader was paid to wait.

In practice, traders do this with **forward contracts** rather than actual loans and deposits. The forward price already embeds the interest-rate difference. Suppose spot is 10 H per L. The one-year forward price comes from the requirement that you cannot earn a riskless profit by depositing in one currency and hedging back:

$$
F = S \times \frac{1 + r_H}{1 + r_L} = 10 \times \frac{1.05}{1.01} \approx 10.396
$$

A carry trader sells L forward at 10.396 H. If spot is still 10 in a year, they buy the 1 L they owe for 10 H and deliver it for 10.396 H, keeping 0.396 H, about a 3.96% gain on 10 H. That is the rate differential again (slightly under 4% because of how rates compound). The forward market just packages it.

## Why the income should not exist, and why it does

Here is the puzzle. Economic theory offers a clean answer to why the carry should vanish: **uncovered interest parity**. If H pays 4% more, investors should expect H to weaken by about 4% over the year, exactly cancelling the extra interest. The high rate is compensation for expected depreciation, not free money.

Historically, on average, high-yield currencies have not weakened by the full rate gap, and carry trades have earned positive average returns over long periods. This is sometimes called the forward premium puzzle. The most widely accepted explanation is that carry is a **risk premium**: the trade loses money in exactly the scenarios where investors can least afford it.

## What you are actually selling: crash risk

Carry trades tend to earn small, steady gains most of the time and suffer sharp losses occasionally. The losses cluster in periods of market stress. When fear rises, investors unwind risky positions, sell high-yield currencies and buy back the low-yield ones they borrowed in. Everyone rushes for the same exit, and the high-yield currency can fall far more in weeks than the carry earned in a year.

A hypothetical example with leverage shows how fast that happens. A trader puts up \$1 million of capital and runs a \$10 million carry position (10× leverage) earning a 4% rate differential.

- One quiet year: $10{,}000{,}000 \times 0.04 = 400{,}000$, so \$400,000, a 40% return on capital.
- One bad year, where the high-yield currency falls 5%: the carry still earns \$400,000, but the currency loss is $10{,}000{,}000 \times 0.05 = 500{,}000$. Net result: a \$100,000 loss, or −10% on capital.

The break-even is simple: without leverage, the currency can fall by up to the rate differential (here about 4%) before you lose money. Anything larger and the carry is overwhelmed. With leverage, gains and losses on capital are both multiplied, and a sharp enough move can wipe out the whole account.

This return profile, many small gains and occasional large losses, is called **negative skew**. The classic description is "picking up nickels in front of a steamroller." A carry strategy's backtest often looks superb until the sample happens to include a crash.

## Carry is everywhere

Once you see the pattern, you find carry across asset classes. Broadly, carry is the return you earn if prices do not change.

- **Bonds.** Holding a bond earns its yield minus your funding cost. If the yield curve slopes upward, a bond also "rolls down" the curve as it ages: a 5-year bond becomes a 4-year bond, which, on an unchanged upward-sloping curve, has a lower yield and therefore a higher price.
- **Commodity futures.** In backwardation, futures trade below spot. If spot stays flat, a long futures position drifts up toward spot as it approaches expiry, earning a positive roll yield. In contango, the long position loses that roll instead.
- **Equities.** Dividend yield minus funding cost is a simple equity carry.
- **Options.** Selling options collects premium that decays in your favor if the underlying stays calm. This is carry in a different costume, with the same negative skew.

A **cross-sectional carry strategy** ranks many instruments by carry, goes long the highest and short the lowest. Because it is long and short, it removes some broad market exposure, but it still tends to lose together in stress periods, when high-carry assets are dumped.

## Managing carry risk

Professionals who run carry do several things:

- **Size for the crash, not the average.** Leverage is set based on what a stress-period drawdown would do to capital, not on the smooth average return.
- **Diversify across markets.** Currency, bond, commodity and equity carry do not all crash at the same moment, though in severe stress correlations rise.
- **Combine with other signals.** Carry is often paired with momentum or value. A carry position that has also started losing money on price is a warning sign, and momentum filters can cut exposure before the worst of an unwind.
- **Watch crowding.** When many funds hold the same carry trade, the exit gets narrower. The more popular a carry trade becomes, the more violent its unwinds tend to be.

## Takeaways

- A carry trade earns income if prices stay put: borrowing at a low rate and investing at a high one is the classic form.
- Forward prices already embed the rate differential, so carry trades are usually expressed through forwards or futures.
- Theory says the income should be offset by depreciation; on average it has not been, which suggests carry is a risk premium.
- The risk is crash risk: small steady gains and occasional sharp losses in stress periods, amplified by leverage.
- Carry appears in bonds, commodities, equities and options, always with the same basic trade-off.
- Size carry positions for the crash, diversify them, and be wary when a carry trade is crowded.
