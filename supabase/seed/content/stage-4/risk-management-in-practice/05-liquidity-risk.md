---
title: "Liquidity Risk"
order: 5
est_minutes: 30
---

## Theory

Every risk number so far has quietly assumed that you can exit a position at today's market price whenever you like. VaR marks the book at mid prices; the 1-day horizon assumes you could be out in a day. For a large position in a thinly traded asset, both assumptions are false. **Liquidity risk** is the risk that exiting costs much more, or takes much longer, than your models assume — and it tends to become severe exactly when you most need to get out.

### Step 1: Two kinds of liquidity risk

- **Market liquidity risk** (or asset liquidity risk): you cannot sell an asset quickly without pushing its price down. This lesson's topic.
- **Funding liquidity risk**: you cannot raise the cash to meet obligations such as margin calls or investor redemptions. This is covered in Leverage and Margin (Lesson 7).

The two feed each other. A fund that needs cash (funding) must sell assets, and if those assets are illiquid (market), the selling pushes prices down, which creates losses and more need for cash.

### Step 2: The cost of exiting, part one — the spread

The simplest cost is the **bid-ask spread**. Recall from Market Microstructure: you buy at the ask and sell at the bid. Valuing a position at the mid price and then selling it at the bid costs half the spread:

$$\text{half-spread cost} = \tfrac{1}{2} \times s \times V$$

where $s$ is the spread as a fraction of price and $V$ is the position's value. For a large-cap stock with a spread of 2 basis points (0.02%), exiting \$30 million costs about \$3,000. For a small-cap with a 60 basis point spread, exiting \$7.2 million costs \$21,600 — seven times as much on a quarter of the size.

### Step 3: The cost of exiting, part two — market impact

The quoted spread only covers small trades. A large sell order eats through the order book and pushes the price down as it trades — **market impact**. Empirically, impact grows roughly with the square root of the order size relative to daily volume. A common rule of thumb (the **square-root law**) is

$$\text{impact (fraction of price)} \approx Y \sigma_{d} \sqrt{\frac{Q}{\text{ADV}}}$$

where $\sigma_d$ is the daily volatility, $Q$ the number of shares traded, $\text{ADV}$ the **average daily volume** in shares, and $Y$ a constant of order 1. With daily vol 2% and an order equal to 25% of a day's volume, impact is about $0.02 \times \sqrt{0.25} = 0.01$, i.e. 1% of the price. Because of the square root, trading 4 times as much only doubles the impact per share — but the total cost, impact times size, still grows like $Q^{1.5}$.

### Step 4: Liquidation horizon

To keep impact tolerable, traders sell slowly: typically at most 10–20% of daily volume per day, called the **participation rate**. That makes the time to exit

$$h = \frac{Q}{\text{participation} \times \text{ADV}}$$

A position of 600,000 shares in a stock trading 150,000 shares a day, sold at 20% participation, takes $600{,}000/(0.2 \times 150{,}000) = 20$ days to exit. Risk desks report **days to liquidate** for every position and set limits on it: "no position may take more than 5 days to liquidate at 20% participation." It is also a key input to concentration limits from Lesson 1.

### Step 5: Scaling VaR to the liquidation horizon

If you need 20 days to exit, a 1-day VaR understates your risk: prices can move against you for 20 days while you're still selling. A naive fix scales by the square root of time (from the Value at Risk lesson): $\text{VaR}_h = \text{VaR}_1\sqrt{h}$.

But that overstates it, because you are not holding the full position for all $h$ days — you sell a fraction every day. If you sell equal amounts at the end of each day, the position held on day $j$ is $(h - j + 1)/h$ of the original, and (assuming independent daily returns) the variance of the total P&L is the daily variance times

$$\sum_{j=1}^{h}\left(\frac{j}{h}\right)^2 = \frac{(h + 1)(2h + 1)}{6h}$$

For $h = 20$ that factor is 7.175, so VaR scales by $\sqrt{7.175} \approx 2.68$, rather than $\sqrt{20} \approx 4.47$. For large $h$ the factor is close to $h/3$: selling steadily is like holding the full position for about a third of the time.

![VaR multiplier vs days to liquidate: holding everything grows as âˆšh, selling steadily grows much slower](/diagrams/stage-4/risk-management-in-practice/05-liquidation-horizon-var.svg)

### Step 6: Liquidity-adjusted VaR

**Liquidity-adjusted VaR (LVaR)** combines the two effects: the price risk over the liquidation horizon, plus the cost of crossing the spread. In its simplest form:

$$\text{LVaR} = \text{VaR}_1 \sqrt{\frac{(h + 1)(2h + 1)}{6h}} + \tfrac{1}{2} s_{\text{stress}} V$$

Two design choices matter. First, use a **stressed spread** $s_{\text{stress}}$ (for example, the 99th percentile of historical spreads), not today's calm spread, because you are measuring a bad day and spreads widen on bad days. Second, the horizon $h$ should use stressed volumes too — volumes can dry up in a crisis, so a 5-day exit can become a 20-day exit.

### Step 7: Crowding

The formulas above assume you are the only seller. The most dangerous liquidity events happen when **many investors hold the same positions** and all try to sell at once. This is called **crowding**.

Crowding happens naturally in quant finance: funds use similar data, similar factor models (Factor Models) and similar optimizers, so they end up with overlapping portfolios. In calm markets, that is invisible. Then one large fund has to cut risk — perhaps because of losses elsewhere — and sells. Its selling pushes prices against the shared positions, so every other fund holding them loses money, and some of them cut risk too, selling more. A well-known episode in the late 2000s saw many market-neutral statistical-arbitrage funds suffer their worst losses in a matter of days in exactly this way, with no obvious news, while the overall stock market barely moved.

In terms of the square-root law: if five funds each sell 20% of daily volume in the same stock, the total order is 100% of daily volume, and impact per share is $\sqrt{1/0.2} = \sqrt{5} \approx 2.24$ times what each fund's model assumed.

Risk managers look for crowding with measures such as overlap with known popular factor portfolios, short interest and **days to cover** (short interest divided by ADV) for short positions, and how many other funds hold the same names (from public holdings filings).

### Step 8: What a desk does about it

Practical controls for liquidity risk:

- Limits on days to liquidate, both per position and for the whole book (for example, "80% of the book liquidatable within 5 days").
- Limits on position size as a percentage of ADV.
- LVaR, or at least stressed spreads and horizons, in the risk report.
- Matching liquidity to funding: a fund whose investors can withdraw monthly should not hold assets that take a year to sell.
- Crowding monitors, and smaller positions in trades everyone else owns.

## Examples

### Example 1: A liquidity report

A fund holds three stocks. Compute each position's value, days to liquidate at 20% of ADV, and the half-spread cost of exiting:

```python
import numpy as np

names = ["BigCap", "MidCap", "SmallCap"]
shares = np.array([200_000, 400_000, 600_000])
price = np.array([150.0, 40.0, 12.0])
adv = np.array([5_000_000, 800_000, 150_000])      # average daily volume
spread = np.array([0.0002, 0.0010, 0.0060])        # bid-ask spread, fraction of price
part = 0.20                                         # trade at most 20% of ADV per day

value = shares * price
days = shares / (part * adv)                        # days to exit
cost = 0.5 * spread * value                         # cross half the spread
for n, v, d, c in zip(names, value, days, cost):
    print(f"{n:<9} value={v:>10,.0f}  days={d:5.1f}  half-spread cost={c:8,.0f}")
```

```
BigCap    value=30,000,000  days=  0.2  half-spread cost=   3,000
MidCap    value=16,000,000  days=  2.5  half-spread cost=   8,000
SmallCap  value= 7,200,000  days= 20.0  half-spread cost=  21,600
```

The smallest position by value is the biggest liquidity problem by far: 20 days to exit and the highest spread cost. A report sorted by value would put it last; a liquidity report puts it first.

### Example 2: LVaR for the small-cap position

The SmallCap position is worth \$7.2 million with daily volatility 2.5\%. Its 1-day 99\% VaR is $2.326 \times 0.025 \times 7{,}200{,}000 = 418{,}680$, i.e. \$418,680.

Horizon adjustment for $h = 20$ days of steady selling: factor $\sqrt{21 \times 41/120} = \sqrt{7.175} \approx 2.679$, giving about \$1,121,500.

Spread cost with a stressed spread of three times normal (1.8%): $\tfrac{1}{2} \times 0.018 \times 7{,}200{,}000 = 64{,}800$.

LVaR $\approx$ \$1,121,500 + \$64,800 = \$1,186,300 — about 2.8 times the headline 1-day VaR. The headline number badly understates what it would cost to get out of this position on a bad day.

### Example 3: Crowding and impact

Your model says selling 20% of ADV in a stock with 2% daily vol costs impact of about $0.02 \times \sqrt{0.2} \approx 0.0089$, i.e. 0.89% of price. If four other funds with the same position sell at the same time, total selling is 100% of ADV and impact becomes $0.02 \times \sqrt{1} = 0.02$, i.e. 2% — about 2.24 times your estimate, on every share you sell. And that's before counting the price drop from their selling on the part of the position you haven't sold yet.

## Problems

**Problem 1.** You hold 2 million shares of a stock that trades 500,000 shares a day. Your policy is to trade at most 10% of ADV per day. How many days does it take to exit? Does the position meet a limit of "exit within 10 days at 10% participation"? What is the largest position that would?

**Problem 2.** Using the square-root law with $Y = 1$, estimate the impact cost of selling a \$10 million position that is 25% of ADV in a stock with 2% daily volatility.

**Problem 3.** A position has 1-day 99% VaR of \$200,000 and takes 5 days to liquidate by selling equal amounts each day. Compute the liquidation-horizon VaR using the steady-selling factor, and compare with the naive square-root-of-time answer.

**Problem 4.** A \$5 million position has 1-day 99\% VaR of \$150,000, takes 10 days to liquidate, and has a normal spread of 0.4% which you stress to 1.2%. Compute its LVaR.

**Problem 5.** Explain why a market-neutral fund, whose net exposure to the stock market is near zero, can still suffer large losses from crowding on a day the stock market barely moves.

## Solutions

**Solution 1.** $h = 2{,}000{,}000/(0.1 \times 500{,}000) = 40$ days. That fails the 10-day limit. The largest compliant position is $10 \times 0.1 \times 500{,}000 = 500{,}000$ shares, a quarter of the current holding.

**Solution 2.** Impact $\approx 0.02 \times \sqrt{0.25} = 0.01$, i.e. 1% of price. On \$10 million, that is about \$100,000 (on top of the spread).

**Solution 3.** Factor: $(6)(11)/30 = 2.2$, so VaR scales by $\sqrt{2.2} \approx 1.483$, giving about \$296,600. The naive answer is $200{,}000 \times \sqrt{5} \approx 447{,}200$. Selling steadily cuts the horizon risk by about a third compared to holding the whole position for 5 days.

**Solution 4.** Horizon factor for $h = 10$: $(11)(21)/60 = 3.85$, so $\sqrt{3.85} \approx 1.962$ and the horizon VaR is about $150{,}000 \times 1.962 \approx 294{,}300$. Stressed spread cost: $\tfrac{1}{2} \times 0.012 \times 5{,}000{,}000 = 30{,}000$. LVaR is about \$324,300.

**Solution 5.** A market-neutral fund is long some stocks and short others, so the market's overall move cancels. But its longs and shorts are chosen by signals — value, momentum, quality — that other quant funds also use, so its long book resembles theirs and its short book resembles theirs. When crowded funds de-risk, they sell their longs and buy back their shorts at the same time. That pushes the crowded longs down and the crowded shorts up: both legs lose money at once. The index can be unchanged because the forced trades mostly offset at the market level. The fund's risk model, which measures exposure to the market and to known factors under normal conditions, sees nothing unusual until the losses arrive.
