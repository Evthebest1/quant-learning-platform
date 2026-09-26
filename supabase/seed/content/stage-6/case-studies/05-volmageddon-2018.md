---
title: "Volmageddon (February 2018): Short Volatility and XIV"
order: 5
est_minutes: 35
---

## Theory

On February 5, 2018, a popular exchange-traded product that let ordinary investors "sell volatility" lost more than 90% of its value in a single session and was shut down days later. The episode, nicknamed **Volmageddon**, packs three lessons into one day: the payoff shape of short-volatility strategies, the hidden mechanics of daily-rebalanced leveraged and inverse products, and how a predictable flow of trades can feed on itself.

### Step 1: The VIX and VIX futures

The **VIX** is an index published by Cboe that measures the market's expectation of S&P 500 volatility over the next 30 days, computed from the prices of S&P 500 options. In other words, it is a measure of implied volatility (see Implied Volatility and the Volatility Surface). A VIX of 15 means options are priced as if the S&P 500 will move with an annualized volatility of about 15%.

You cannot buy the VIX itself. What you can trade are **VIX futures**: contracts that settle at expiry to the value of the VIX on that date. A futures price of 14 for next month means the market will exchange the VIX value at next month's expiry for 14.

### Step 2: Contango and the roll

Most of the time, VIX futures trade **above** the current VIX, and longer-dated futures trade above shorter-dated ones. This upward-sloping shape is called **contango**. Why? Buying volatility is buying insurance, and insurance usually costs more than its average payout; investors pay a premium to be protected against a spike.

Now imagine the VIX sits at 12 and next month's future trades at 14. If nothing happens and the VIX is still 12 at expiry, the future must converge down to 12. A **short** position in the future earns the 2 points; a long position loses them. This drift is called **roll yield** (see Forward Pricing via Cost of Carry for the general idea of futures converging to spot).

Continually shorting the front VIX futures therefore earns a steady income in calm markets, the same way selling options earns theta (see Theta, Vega, and Rho: The Other Greeks). And like selling options, it is **short vega** (you lose when implied volatility rises) with a payoff of many small gains and occasional huge losses.

### Step 3: The products — XIV and its cousins

From about 2010 onward, banks and fund companies listed exchange-traded products that packaged these trades for anyone with a brokerage account:

- **Long volatility** products that track an index of short-term VIX futures (roughly one month to expiry, rolled daily), some at 2x leverage.
- **Inverse volatility** products that deliver **minus one times the daily return** of that same futures index. The best known was **XIV**, an exchange-traded note (ETN) issued by Credit Suisse; a similar fund, SVXY, was run by ProShares. An ETN is an unsecured debt security of the issuing bank that pays a return linked to an index.

In the calm, low-volatility market of 2017 — the VIX spent much of the year near record lows — the inverse products did spectacularly. XIV more than doubled during 2017, attracting a large number of retail investors and more than a billion dollars of assets.

Two details in the fine print mattered enormously:

1. **Daily targets.** A "−1x daily" product delivers −1 times each day's return, not −1 times the return over longer periods. If the index rises 100% in one day, a −1x daily product loses 100% — it goes to zero, and it can never recover.
2. **Early redemption.** XIV's terms allowed Credit Suisse to redeem (terminate) the note if its value fell by 80% or more in a single day.

### Step 4: Daily rebalancing means buying into a rally

To hit its target every day, a leveraged or inverse product must **rebalance** at the end of each day. Let a product with leverage $L$ have net assets $A$ and exposure $LA$. If the index returns $r$, the exposure becomes $LA(1+r)$ while the assets become $A(1+Lr)$, so the new target exposure is $LA(1+Lr)$. The trade needed is

$$\text{trade} = LA(1+Lr) - LA(1+r) = L(L-1)\,r\,A$$

For an inverse product, $L = -1$, so $L(L-1) = 2$: when the futures index **rises** ($r > 0$), the inverse product must **buy** futures — buying back part of its short. For a 2x long product, $L(L-1) = 2$ as well: it also must **buy** after a rise. Both kinds of products need to buy VIX futures after VIX futures go up, and sell after they go down. Their combined rebalancing is a **momentum flow** — it amplifies whatever move happened that day. And because the rules are public, everyone knows roughly when and how much they will trade: near the close of the VIX futures market (Example 1).

This should remind you of the Flash Crash: a mechanical, price-insensitive trading rule that speeds up precisely when the market is moving.

### Step 5: The trigger — February 2 and 5, 2018

Stocks had risen steadily into late January 2018. On Friday, February 2, they fell about 2% amid worries about rising interest rates. On Monday, February 5, the sell-off accelerated: the S&P 500 fell about 4.1% and the Dow fell about 1,175 points — at the time its largest point drop ever. The VIX closed at about 37, up from about 17 the previous trading day, a rise of more than 100% and the largest one-day percentage jump in its history.

As VIX futures rose through the afternoon, the rebalancing needs of the inverse and leveraged long products grew. They had to buy VIX futures around the close in a quantity that was large relative to the market's normal liquidity. VIX futures, which trade for a short time after the stock market closes, jumped further in those final minutes. The short-term VIX futures index that XIV tracked nearly doubled over the day, and XIV's indicative value fell by more than 90%, from about \$108 at the previous close to around \$4 a share.

How much of the late spike was *caused* by the products' own rebalancing, versus traders anticipating it, versus genuine hedging demand, is debated. But the mechanism is clear: the products had to buy, the amount was predictable, and liquidity was thin.

### Step 6: The aftermath

The next day, Credit Suisse announced it would use its early-redemption right, and XIV was terminated shortly afterwards, locking in the losses for holders. SVXY also lost most of its value; its sponsor later cut its target from −1x to −0.5x daily. Several other short-volatility funds and strategies suffered large losses. Assets in inverse volatility products shrank dramatically, and regulators and brokers put more emphasis on warning retail investors about daily-reset products.

![Value of a short-volatility investment: 24 months of steady gains to 3.23, then a 90% loss in one day](/diagrams/stage-6/case-studies/05-short-vol-profile.svg)

### Step 7: The quant lessons

- **Short volatility is selling insurance.** Steady carry income, negative skew, and a loss that arrives all at once (Example 3; see Tail Risk and Correlation Breakdown). A smooth track record is not evidence of low risk.
- **Know the Greeks of what you hold.** An inverse VIX product is short vega and short convexity: losses accelerate as volatility rises (see Gamma: The Rate of Change of Delta and Theta, Vega, and Rho: The Other Greeks).
- **Read the path-dependence.** Daily-reset products do not deliver their multiple over longer horizons, and a one-day move of $1/|L|$ wipes them out.
- **Predictable flows are a vulnerability.** If everyone knows you must buy at 4:15 pm, the market prices that in against you. Size of the product relative to the market it trades in is itself a risk (compare the crowding in The Quant Quake).
- **Read the termination clauses.** The 80% acceleration clause turned a catastrophic day into a permanent loss.

## Examples

All numbers in these examples are **stylized and illustrative**.

### Example 1: Rebalancing flows after a spike

Suppose inverse (−1x) products hold \$2 billion of assets and 2x long products hold \$1 billion. The futures index rises 50% during the day ($r = 0.5$).

- Inverse: trade $= 2 \times 0.5 \times 2{,}000 = 2{,}000$ million dollars of futures to **buy**. Check: assets fall to $2{,}000 \times 0.5 = 1{,}000$; the short position has grown to $2{,}000 \times 1.5 = 3{,}000$; the target short is $1{,}000$, so it must buy back $2{,}000$.
- 2x long: trade $= 2 \times 1 \times 0.5 \times 1{,}000 = 1{,}000$ million dollars to **buy**.

Together, about \$3 billion of VIX futures must be bought near the close, after a 50% rise, regardless of price. If the market can't absorb that without moving, the rebalancing pushes the index up further — which increases the next rebalancing need.

### Example 2: Daily reset and path-dependence

Start the futures index at 100 and a −1x daily product at 100.

- **Up 10%, then down 10%:** index $100 \times 1.1 \times 0.9 = 99$. Product $100 \times 0.9 \times 1.1 = 99$. Both lose 1% — volatility drag hits the inverse product too.
- **Up 100% in one day:** index 200. Product $100 \times (1 - 1) = 0$. No subsequent fall in volatility can bring it back.

The product's fate depends on the path of daily returns, not just the start and end values.

### Example 3: The short-volatility return profile

A short-volatility strategy earns 5% a month for 24 months, then loses 90% in one day.

$$1.05^{24} \approx 3.225, \qquad 3.225 \times 0.10 \approx 0.32$$

Two years of steady gains turned 1 dollar into about 3.23, and one day turned it into 0.32 — a 68% loss versus the starting capital, despite 24 winning months out of 25. An investor who joined near the end, attracted by the track record, lost almost everything.

## Problems

**Problem 1.** A −1x daily inverse product starts at 100. The underlying futures index returns $+15\%$, $-5\%$, $+80\%$ on three consecutive days. (a) Compute the product's value after each day. (b) Compute the index's cumulative return. (c) Compare the product's cumulative return with minus the index's cumulative return, and explain.

**Problem 2.** Inverse products hold \$1.8 billion and 2x long products hold \$1.2 billion. The futures index rises 40% in a day. Using $\text{trade} = L(L-1)\,r\,A$, compute each group's end-of-day trade and the total, and say whether it is a buy or sell.

**Problem 3.** An options desk is delta-hedged and has vega of $-40{,}000$ dollars per volatility point and gamma of $-50$ (delta change per index point, in index units, so gamma P&L is $\tfrac{1}{2}\Gamma(\Delta S)^2$ dollars). The index (at 2,700) falls 4.1% and implied volatility jumps from 12 to 30. Estimate (a) the vega P&L; (b) the gamma P&L; (c) comment on why this first-order estimate may still understate the loss.

**Problem 4.** The VIX is 11 and the one-month VIX future trades at 13. You short one future. (a) If the VIX is still 11 at expiry, what is your gain in points and as a fraction of the initial futures price? (b) If the VIX is 35 at expiry, what is your loss in points and as a fraction? (c) What does the comparison tell you?

**Problem 5.** An investor allocates 20% of a portfolio to a short-volatility product and 80% to cash (zero return), and never rebalances. The product earns 3% a month for 36 months, then loses 85% in a day. (a) What is the portfolio worth just before the crash (starting at 1)? (b) Just after? (c) What is the portfolio's drawdown from its peak?

**Problem 6.** A friend wants to buy an inverse VIX product because "it went up a lot last year and volatility is low, so it can only go down so far." List three specific things in the product's structure and payoff that they should understand first.

## Solutions

**Solution 1.** (a) Day 1: $100 \times 0.85 = 85$. Day 2: $85 \times 1.05 = 89.25$. Day 3: $89.25 \times 0.20 = 17.85$. (b) $1.15 \times 0.95 \times 1.80 = 1.9665$, a cumulative gain of about 96.65%. (c) The product fell $1 - 0.1785 = 82.15\%$, not 96.65%. A −1x daily product delivers −1 times each *daily* return; over several days the compounding of those daily returns differs from −1 times the total return. Here the path helped slightly, but in general the result can be better or worse, and a single large daily move dominates.

**Solution 2.** Inverse: $L(L-1) = 2$, trade $= 2 \times 0.4 \times 1{,}800 = 1{,}440$ million dollars. 2x long: $L(L-1) = 2$, trade $= 2 \times 0.4 \times 1{,}200 = 960$ million dollars. Total $= 2{,}400$ million dollars — about \$2.4 billion of VIX futures to **buy**, positive because $r > 0$. Both groups buy into the rise.

**Solution 3.** (a) Vega P&L $= -40{,}000 \times (30 - 12) = -720{,}000$ dollars. (b) $\Delta S = 2{,}700 \times 0.041 \approx 110.7$; using $\Delta S \approx 111$, gamma P&L $\approx \tfrac{1}{2} \times (-50) \times 111^2 = -308{,}025$ dollars. Total roughly $-1.03$ million dollars. (c) The Greeks are local: vega and gamma themselves change as volatility and the index move (short-option positions typically get *more* short as the market moves against them — negative convexity), out-of-the-money puts reprice much more than a single vega number implies because skew steepens in a sell-off (see Volatility Smile and Skew), and hedging in a stressed market costs wider spreads.

**Solution 4.** (a) The future converges from 13 to 11: gain of 2 points, $2/13 \approx 15.4\%$ of the initial price. (b) The future settles at 35: loss of $35 - 13 = 22$ points, $22/13 \approx 169\%$ of the initial price. (c) The typical gain is small and the tail loss is many times larger — a single bad month can erase roughly a year of typical roll gains. This is the insurance-seller's profile.

**Solution 5.** (a) $1.03^{36} \approx 2.898$, so the short-vol sleeve is worth $0.2 \times 2.898 \approx 0.580$ and the portfolio $0.8 + 0.580 \approx 1.380$. (b) The sleeve falls to $0.580 \times 0.15 \approx 0.087$, portfolio $\approx 0.887$. (c) Drawdown $= 1 - 0.887/1.380 \approx 35.7\%$. Even a "modest" 20% allocation grew, through its own success, into a large share of the portfolio (42% just before the crash), so the tail event hit much harder than the original allocation suggested.

**Solution 6.** Any three of: (i) **Daily reset**: it delivers −1 times each day's return of a futures index, not the inverse of the VIX over time; a single day with the index up 100% takes it to zero permanently. (ii) **It is short volatility, i.e. selling insurance**: steady gains come from roll yield in contango, and the payoff has a large negative tail; last year's return says nothing about that tail. (iii) **Termination clauses**: the issuer may be able to redeem the product after a large one-day loss, locking in the loss. (iv) **Issuer credit risk**: an ETN is unsecured debt of the issuing bank. (v) **Rebalancing flows**: the product must buy futures after rises, which can worsen spikes when the product is large relative to the futures market. (vi) **Low volatility is when it is most dangerous**: low VIX means little cushion and often a crowded short-volatility trade.
