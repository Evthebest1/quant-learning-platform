---
title: "Credit Spreads and the Probability of Default"
topic_tag: "derivatives"
---

A government bond and a corporate bond with the same maturity almost never have the same yield. The corporate bond pays more. That extra yield, the **credit spread**, is the market's price for the chance that the company does not pay you back. What makes credit interesting for a quant is that this spread can be turned into a default probability with a few lines of arithmetic, and that the resulting number is usually much higher than the rate at which companies actually default. Understanding why is the core of credit trading.

## Step 1: A one-year toy bond

Start as simply as possible. A company issues a bond that promises to pay \$100 in one year. There is no coupon. The risk-free rate is 4%.

Two things can happen:

- With probability $1 - p$, the company survives and pays \$100.
- With probability $p$, the company defaults. Bondholders do not get zero; they typically recover some fraction of face value through the bankruptcy process. Call that the **recovery rate** $R$. Say $R = 40\%$, so they get \$40.

If investors simply want the expected payoff discounted at the risk-free rate, the price is

$$
P = \frac{(1-p) \times 100 + p \times 40}{1.04}
$$

With $p = 3\%$, the expected payoff is $97 + 1.2 = 98.2$, and the price is about \$94.42.

## Step 2: From price to spread

What yield does that price imply? The bond pays \$100 for a price of \$94.42, so the yield is $100 / 94.42 - 1 \approx 5.91\%$. Subtract the 4% risk-free rate and the spread is about **1.91%**, or 191 basis points.

Now notice something. The expected loss per \$100 of face is the probability of default times the amount lost when it happens:

$$
\text{expected loss} = p \times (1 - R) = 0.03 \times 0.60 = 1.8\%
$$

The spread (1.91%) is almost exactly the expected loss (1.8%). The small gap comes from compounding and the fact that you lose some interest too. This near-equality is not a coincidence, and it gives the most useful rule in credit.

## Step 3: The credit triangle

Stated in continuous time, with a constant default intensity $\lambda$ (the probability per year of defaulting, given you have survived so far), the relationship is

$$
s \approx \lambda \times (1 - R)
$$

Traders call it the **credit triangle** because it links three quantities: spread, default intensity and recovery. Know any two and you have the third. Intuitively, the spread is the yearly insurance premium for a loss that happens with rate $\lambda$ and costs $1 - R$ when it does.

## Step 4: Reading a real spread

Suppose a company's 5-year bonds trade at a spread of 200 basis points, and the market convention is to assume 40% recovery. Then

$$
\lambda \approx \frac{0.02}{1 - 0.40} = \frac{0.02}{0.60} \approx 3.33\% \text{ per year}
$$

Over five years, the probability of surviving is $e^{-\lambda \times 5} = e^{-0.1667} \approx 84.6\%$. So the market-implied chance of default within five years is about **15.4%**.

Notice how sensitive this is to the recovery assumption:

- At $R = 40\%$: $\lambda \approx 3.33\%$ per year.
- At $R = 20\%$: $\lambda = 0.02 / 0.80 = 2.5\%$ per year.
- At $R = 0\%$: $\lambda = 2.0\%$ per year.

A lower recovery means each default hurts more, so fewer defaults are needed to justify the same spread. Recovery is the least observable number in the triangle, which is why traders argue about it and why instruments exist to trade it separately.

## Step 5: The puzzle, implied versus actual

Here is where it gets interesting. Take a highly rated company whose bonds trade at 150 basis points. The triangle with 40% recovery implies a default intensity of about 2.5% per year. But historically, companies with that kind of rating have defaulted at a rate closer to a tenth of a percent per year in normal times.

The market is pricing something like 20 times more default than actually happens. Is everyone in the credit market irrational? No. The implied probability is a **risk-neutral** probability. It is the probability that makes the price fair *if investors did not care about risk*. Real investors do care, so the spread contains extra compensation for:

- **Default risk premium.** Defaults cluster in recessions, exactly when investors are also losing money elsewhere. A loss that arrives in the worst possible state of the world is worth more than its expected value to avoid.
- **Liquidity premium.** Corporate bonds trade much less than government bonds. Selling a large position quickly, especially in a crisis, can mean a steep discount. Investors want paying for that.
- **Uncertainty about recovery** and about the model itself.

This gap between risk-neutral and real-world default rates is the credit version of the volatility risk premium in options. Selling credit protection, or simply owning corporate bonds, earns it on average. And like selling options, it produces steady returns punctuated by sharp losses when many spreads widen at once.

## How spreads move, and who trades them

A spread is a live price, not a fixed property of a company. It widens when default looks more likely, when recovery looks worse, or when investors simply demand more premium for bearing risk. During a sell-off, the third effect often dominates: spreads on almost every company widen together, even those whose fundamentals have not changed.

- **The credit analyst** focuses on the company: leverage, cash flows, debt maturities. Their question is whether the market's implied default rate is too high or too low for *this* issuer.
- **The credit derivatives trader** uses credit default swaps (CDS), which are insurance contracts on a company's debt. The buyer pays a running premium (the CDS spread) and receives $1 - R$ of the notional if the company defaults. The credit triangle is literally how CDS are quoted and marked.
- **The capital structure arbitrageur** compares the credit spread with the company's equity and equity options. If the stock's implied volatility says the company is getting riskier but its bond spread has not moved, one of the two markets is probably wrong.
- **The macro trader** watches spreads across the whole market as a gauge of risk appetite. Broadly widening spreads often signal stress before it shows up in stock indices.

## The dollar impact of a spread move

For a position, what matters is how much money a spread move makes or loses. The measure is spread duration: roughly, the percentage price change for a one-unit change in spread. For a 5-year bond it might be about 4.4. So a widening from 200 to 250 basis points (0.5%) costs roughly $4.4 \times 0.5\% = 2.2\%$ of the position. On \$10 million, that is about \$220,000, even though the company has not defaulted and may never default. Most credit P&L comes from spread moves like this, not from defaults themselves.

## Takeaways

- The credit spread is the extra yield for bearing default risk, and it is approximately the default intensity times the loss given default: $s \approx \lambda (1 - R)$.
- A 200 basis point spread with 40% recovery implies about 3.33% default intensity per year and about 15% default probability over five years.
- Implied default probabilities depend heavily on the recovery assumption.
- Market-implied (risk-neutral) default rates are far above historical default rates, because spreads also pay for risk, illiquidity and bad timing of losses.
- Most credit P&L comes from spreads widening and tightening, not from actual defaults.
