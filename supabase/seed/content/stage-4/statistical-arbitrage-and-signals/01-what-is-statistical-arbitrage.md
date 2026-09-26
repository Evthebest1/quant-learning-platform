---
title: "What Is Statistical Arbitrage?"
order: 1
est_minutes: 28
---

## Theory

Stage 2 defined **arbitrage** as a riskless profit: buy something cheap and sell the same thing dear, at the same moment, with no way to lose. Real arbitrage of that kind is rare, tiny, and competed away in microseconds. **Statistical arbitrage** (stat arb) is its grown-up, messier cousin: trades that are *not* riskless one by one, but that win slightly more often than they lose, repeated so many times that the total becomes very predictable. This module builds the full stat-arb toolkit, from a single pair of stocks to a portfolio of thousands of signals. This first lesson sets up the core idea and the vocabulary.

### Step 1: From "riskless" to "positive on average"

Start with a true arbitrage. A stock trades at 100.00 on one exchange and 100.05 on another. Buy on the first, sell on the second, simultaneously: you lock in 5 cents per share, whatever happens next. The profit is known at the moment you trade.

Now a statistical version. Two soft-drink makers usually trade in a stable price relationship. Today one is unusually expensive relative to the other. You sell the expensive one and buy the cheap one, betting the gap closes. It *usually* does — but it may not. The gap might widen for weeks, or one company might announce bad news that changes the relationship forever. Your profit is not locked in; it is only **positive in expectation**.

So a stat-arb trade is a bet with a small **edge**: an expected profit that is positive but small compared with the trade's risk.

### Step 2: How small is the edge?

Very small. Picture a bet that pays +1 or −1 with equal size, winning 51% of the time. Its expected profit is

$$0.51 \times 1 + 0.49 \times (-1) = 0.02$$

and its standard deviation is about 1. So a single bet has a Sharpe ratio (expected profit divided by standard deviation, from the Sharpe Ratio lesson in Portfolio Theory) of about $0.02$. On its own, that is indistinguishable from a coin flip. Nobody would build a business on one such bet.

### Step 3: Many small bets — the law of large numbers at work

Now make $N$ such bets, independent of each other, each with expected profit $\mu$ and standard deviation $\sigma$. The total expected profit is $N\mu$, but the standard deviation only grows like $\sqrt{N}\sigma$ (independent risks partly cancel, exactly as in the Diversification lesson). So the Sharpe ratio of the whole book is

$$\text{SR}_{\text{book}} = \frac{N\mu}{\sqrt{N}\,\sigma} = \sqrt{N}\cdot\frac{\mu}{\sigma}$$

With the 51% bet above ($\mu/\sigma \approx 0.02$) and 10,000 independent bets a year, the annual Sharpe is about $\sqrt{10000} \times 0.02 = 2$. That is an excellent strategy, built entirely out of bets that are individually almost worthless.

This is *the* central idea of stat arb: **the edge comes from breadth**, not from being right on any single trade. A stat-arb desk might hold 2,000 stocks long and short, each position small, each chosen by a weak signal. No single position matters; the law of large numbers does the work.

### Step 4: The catch — bets are never fully independent

The $\sqrt{N}$ scaling assumes independent bets. If the bets share a common risk — say they all lose when the stock market falls — you are back in the world of the Diversification lesson, where correlation puts a floor under risk. With $N$ bets each of Sharpe $s$ and average pairwise correlation $\rho$, equally sized, the book's Sharpe is

$$\text{SR}_{\text{book}} = \frac{s}{\sqrt{\tfrac{1}{N} + \left(1 - \tfrac{1}{N}\right)\rho}}$$

As $N$ grows this tends to $s/\sqrt{\rho}$, not to infinity. Even $\rho = 0.01$ caps the Sharpe at $10s$. This is why so much of stat arb is about **removing common exposures**: a long-short book that is hedged against the market, sectors, and styles has bets that are much closer to independent.

![Book Sharpe vs number of bets: growing as âˆšN for independent bets, but capped near 3.2 when bets share a 0.01 correlation](/diagrams/stage-4/statistical-arbitrage-and-signals/01-breadth-sharpe-vs-bets.svg)

### Step 5: Market neutrality

The simplest common exposure is the market itself. If you only buy stocks you like, a 20% market crash wipes out any stock-picking skill. So stat-arb books are **long-short**: they buy stocks the model likes and short stocks it dislikes, in amounts that cancel the market exposure.

Two versions you will meet in Lesson 8:

- **Dollar neutral**: the dollar value of longs equals the dollar value of shorts.
- **Beta neutral**: the *market sensitivity* of the longs equals that of the shorts. Recall from the CAPM lesson that a stock with beta 1.2 moves about 1.2% for each 1% market move.

What's left after hedging is the **relative** performance: did your longs beat your shorts? That is the quantity your signal is supposed to predict.

### Step 6: Where does the edge come from?

A signal only keeps working if there is a reason for it. The usual sources:

- **Liquidity provision.** Someone sells in a hurry (a fund facing redemptions, an index rebalance). The price overshoots; the patient buyer who absorbs the flow is paid for it when the price recovers. Short-term reversal and many pairs trades live here.
- **Behavioural biases.** Investors underreact to news, then overreact to trends. Momentum and some value effects are often explained this way.
- **Risk premia.** Some "anomalies" are compensation for bearing an unpleasant risk — value stocks and carry trades tend to crash together in bad times.
- **Structural constraints.** Some investors *cannot* hold certain assets (mandates, regulations), leaving mispricings others can harvest.

A signal with no story is usually a data-mining accident. Desks ask "who is on the other side of this trade, and why are they willing to lose?"

### Step 7: The pipeline this module follows

Every stat-arb system has the same stages, and each gets a lesson:

1. **A relationship or signal** — pairs (Lesson 2), normalized signals (Lesson 3), classic factor signals (Lesson 4).
2. **Evaluation** — does it actually predict returns? (Lesson 5).
3. **Combination** — merging many weak signals into one stronger one (Lesson 6).
4. **Costs and turnover** — does the edge survive trading costs? (Lesson 7).
5. **Portfolio construction** — turning scores into neutral, sized positions (Lesson 8).

### Step 8: What goes wrong

Stat arb's risks are statistical, so they are easy to underestimate:

- **Regime change.** A relationship estimated on the past stops holding.
- **Crowding.** If many funds run similar signals, they hold similar positions. When one is forced to sell, prices move against all of them at once. In August 2007, many quantitative equity market-neutral funds suffered sharp losses over a few days as crowded positions were unwound — their "independent" bets turned out to be the same bet.
- **Overfitting.** Test enough signals on the same data and some will look great by chance (Lesson 5 returns to this).
- **Costs.** An edge of a few basis points per trade disappears if trading costs a few basis points too (Lesson 7).

## Examples

### Example 1: Simulating the breadth effect

Each bet below has a daily expected return of 0.02% (2 basis points) and a daily standard deviation of 1%, so on its own it has an annualized Sharpe of $0.0002/0.01 \times \sqrt{252} \approx 0.32$. We equal-weight $N$ independent bets and measure the book's Sharpe over 10 years of simulated days.

```python
import numpy as np

rng = np.random.default_rng(0)
days, edge, vol = 2520, 0.0002, 0.01   # 10 years; each bet: +2bp mean, 1% daily vol

for n_bets in [1, 10, 100, 400]:
    pnl = rng.normal(edge, vol, size=(days, n_bets)).mean(axis=1)  # equal-weighted book
    sharpe = pnl.mean() / pnl.std() * np.sqrt(252)
    win = (pnl > 0).mean()
    print(f"bets={n_bets:>3}  annual Sharpe={sharpe:5.2f}  winning days={win:.1%}")
```

```
bets=  1  annual Sharpe=-0.17  winning days=48.9%
bets= 10  annual Sharpe= 1.40  winning days=53.3%
bets=100  annual Sharpe= 3.25  winning days=58.2%
bets=400  annual Sharpe= 6.64  winning days=65.9%
```

Theory says the book's Sharpe should be about $0.32\sqrt{N}$: roughly 1.0, 3.2 and 6.3 for 10, 100 and 400 bets. The simulation agrees up to noise. Notice the single bet: over *ten years* its measured Sharpe came out **negative**, even though its true edge is positive. The standard error of a Sharpe ratio measured over $Y$ years is roughly $1/\sqrt{Y}$, here about 0.32 — as big as the edge itself. One weak bet cannot even be *detected*, let alone relied on. 400 of them give a book that makes money on two days out of three.

### Example 2: Hit rate to annual Sharpe, by hand

A signal trades symmetric bets (win +1 or lose −1) and is right 51% of the time. Per bet: mean $= 0.02$, variance $= 1 - 0.02^2 = 0.9996$, so standard deviation $\approx 0.9998$ and per-bet Sharpe $\approx 0.0200$.

If the strategy places 10,000 independent bets a year, annual Sharpe $\approx 0.0200 \times \sqrt{10000} = 2.0$. If it only places 100 a year, annual Sharpe $\approx 0.0200 \times 10 = 0.2$ — not worth running. Same skill, very different business: breadth is what turns skill into a Sharpe ratio. Lesson 5 makes this precise as the **fundamental law of active management**.

### Example 3: Hedging out the market

You buy \$1M of stock A (beta 1.2) because your model likes it relative to stock B (beta 0.8), which you short. How much B should you short to be **beta neutral**?

The market exposure of the long leg is $1.2 \times 1 = 1.2$ (in millions of dollars of "market-equivalent" exposure). To cancel it, the short leg needs $0.8 \times D_B = 1.2$, so $D_B = 1.5$: short \$1.5M of B.

Check with a 5% market rally, ignoring stock-specific moves: A gains about $1.2 \times 5\% = 6\%$ of \$1M, i.e. \$60,000; the short B position loses about $0.8 \times 5\% = 4\%$ of \$1.5M, i.e. \$60,000. Net: zero. Note that this book is *not* dollar neutral — it is net short \$0.5M. Dollar neutral and beta neutral are different targets, and Lesson 8 discusses when to use which.

## Problems

**Problem 1.** Each of your bets has a per-bet Sharpe ratio of 0.05, and the bets are independent. How many bets per year do you need for an annual Sharpe of 2?

**Problem 2.** A strategy places 400 independent symmetric bets a year (win +1 or lose −1) with a hit rate of 52%. Compute the per-bet Sharpe ratio and the annual Sharpe ratio.

**Problem 3.** You run 1,000 equally sized bets, each with a Sharpe of 0.1 on its own. Compute the book's Sharpe if the bets are independent, and if every pair has correlation 0.01. What is the maximum Sharpe achievable with correlation 0.01, however many bets you add?

**Problem 4.** You buy \$2M of stock A (beta 1.5) and want to short stock B (beta 1.0) to be beta neutral. How much B do you short? What is the book's net dollar exposure? Verify that a 2% market rise leaves the book's P&L unchanged (ignoring stock-specific moves).

**Problem 5.** Classify each as true arbitrage or statistical arbitrage, and explain: (a) buying a stock's shares on one exchange at 50.00 while simultaneously selling the identical shares on another exchange at 50.03; (b) buying a stock that has fallen 8% in two days with no news, expecting a partial rebound; (c) shorting an ETF and buying its exact underlying basket when the ETF trades above the basket's value, with the ability to deliver the basket to the ETF issuer in exchange for new ETF shares.

**Problem 6.** A colleague shows you a signal with a 60% hit rate on 40 trades from last year and wants to run it with large size. Give two statistical reasons to be cautious.

## Solutions

**Solution 1.** Annual Sharpe $= \sqrt{N} \times 0.05 = 2$ gives $\sqrt{N} = 40$, so $N = 1600$ independent bets per year — about six or seven per trading day.

**Solution 2.** Mean per bet: $0.52 - 0.48 = 0.04$. Variance: $1 - 0.04^2 = 0.9984$, so standard deviation $\approx 0.9992$. Per-bet Sharpe $\approx 0.04/0.9992 \approx 0.0400$. Annual Sharpe $\approx 0.0400 \times \sqrt{400} = 0.0400 \times 20 \approx 0.80$.

**Solution 3.** Independent: $0.1 \times \sqrt{1000} \approx 3.16$. With $\rho = 0.01$: the denominator is $\sqrt{1/1000 + 0.999 \times 0.01} = \sqrt{0.001 + 0.00999} = \sqrt{0.01099} \approx 0.1048$, so the book's Sharpe is $0.1/0.1048 \approx 0.95$. The limit as $N \to \infty$ is $0.1/\sqrt{0.01} = 1.0$. A correlation of just 0.01 cuts the Sharpe from 3.16 to under 1 — which is why stat-arb desks work so hard to strip common factors out of their books.

**Solution 4.** Long-leg market exposure: $1.5 \times 2 = 3$ (millions). Short leg: $1.0 \times D_B = 3$, so short \$3M of B. Net dollar exposure: $2 - 3 = -1$, i.e. net short \$1M. Check with a 2% rally: A gains $1.5 \times 2\% = 3\%$ of \$2M, i.e. \$60,000; B rises $1.0 \times 2\% = 2\%$, so the \$3M short loses \$60,000. Net P&L zero.

**Solution 5.** (a) True arbitrage (up to execution risk): identical asset, simultaneous trades, profit of 3 cents per share locked in at the moment of trading. (b) Statistical arbitrage: this is a short-term reversal bet; it wins on average if the drop was driven by temporary selling pressure, but any individual rebound is uncertain and the stock can keep falling. (c) Essentially true arbitrage: the creation/redemption mechanism lets you convert the basket into ETF shares, so the two positions are the same asset in different wrappers and the gap is locked in (minus fees and execution risk). This is how ETF prices are kept close to fair value.

**Solution 6.** First, 40 trades is tiny: with a true hit rate of 50%, the standard deviation of the observed hit rate over 40 trades is $\sqrt{0.5 \times 0.5/40} \approx 0.079$, so 60% is only about 1.3 standard deviations above a coin flip — easily luck. Second, if the colleague (or anyone) tried several signals and is showing you the best one, the result is subject to selection bias: the best of many noisy backtests looks good by construction. Other valid reasons: one year may be a single market regime; the hit rate says nothing about the sizes of wins and losses; and trading costs are not mentioned.
