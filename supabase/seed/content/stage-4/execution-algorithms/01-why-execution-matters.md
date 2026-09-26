---
title: "Why Execution Matters: Paper Returns vs Real Returns"
order: 1
est_minutes: 28
---

## Theory

Every backtest you ran in Statistical Arbitrage & Signals made a silent assumption: when the signal says "buy", you buy at the price on the screen. Real trading never works that way. Between the moment a portfolio manager decides to trade and the moment the last share is filled, money leaks out through several separate holes. This module is about measuring those holes, and then about the algorithms desks use to make them smaller. This first lesson builds the accounting framework that everything else in the module plugs into.

### Step 1: The paper portfolio and the real portfolio

Picture two copies of the same fund. The **paper portfolio** executes every decision instantly, at the price that was on the screen at the moment of the decision, with no fees and no market reaction. The **real portfolio** executes the same decisions through a real broker in a real market.

A simple number. A manager decides to buy 100,000 shares of a stock trading at \$50.00. On paper, that is \$5,000,000 of stock bought at exactly \$50.00. In reality the order reaches the trading desk a few minutes later, gets worked over several hours, and ends up filling at an average of \$50.17 — and some of it may not fill at all. If the stock closes at \$50.60, the paper portfolio made \$0.60 per share. The real portfolio made less, and the gap is pure cost.

The gap between paper and real performance is called **implementation shortfall** (IS). It is the single most important number in execution, because it is the honest answer to "how much did trading cost us?"

### Step 2: Define the reference prices

To split the shortfall into pieces, you need a few named prices. Each one marks a moment in the life of an order:

- **Decision price**: the price when the manager decided to trade. This is what the paper portfolio pays.
- **Arrival price**: the mid-price (halfway between the best bid and best ask, from Market Microstructure) at the moment the order reaches the trader or the algorithm. This is the standard benchmark desks are judged against.
- **Average fill price**: the volume-weighted average of all the prices you actually traded at.
- **End price**: the price when the order is finished or abandoned (often the close). Used to value shares you never bought.

The order has a **target size** (what you wanted) and a **filled size** (what you got). The difference is the **unfilled size**.

### Step 3: Break the shortfall into cost components

Now walk through the life of a buy order and ask "where did money go?" at each stage. Each piece is measured in dollars, and a positive number is a cost.

**Delay cost.** The price drifted between the decision and the order's arrival at the desk. You pay that drift on every share you eventually fill:

$$\text{Delay} = (P_{\text{arrival}} - P_{\text{decision}}) \times Q_{\text{filled}}$$

**Execution cost** (also called trading cost). Once the order arrives, you trade at an average price above the arrival mid:

$$\text{Execution} = (\bar P_{\text{fill}} - P_{\text{arrival}}) \times Q_{\text{filled}}$$

This single number hides three things you met in Market Microstructure: the **spread** (you pay above mid whenever you cross it), **market impact** (your own buying pushes the price up), and plain **market drift** while you work the order (the price moves for reasons unrelated to you).

**Opportunity cost.** Shares you never bought still count. The paper portfolio owns them; the real one doesn't. You missed the move from the decision price to the end price on those shares:

$$\text{Opportunity} = (P_{\text{end}} - P_{\text{decision}}) \times (Q_{\text{target}} - Q_{\text{filled}})$$

**Fees.** Commissions, exchange fees, taxes. Explicit and easy to measure.

Adding them up:

$$\text{IS} = \text{Delay} + \text{Execution} + \text{Opportunity} + \text{Fees}$$

For a sell order, flip every price difference (a seller is hurt when prices fall). A clean way to write it for either side is to multiply each price difference by a **side** variable $s$, with $s = +1$ for a buy and $s = -1$ for a sell.

### Step 4: Express costs in basis points

Dollar costs are hard to compare across a \$50,000 order and a \$50 million order. Desks divide by the paper notional (target shares times decision price) and multiply by 10,000 to get **basis points** (bps; 1 bp = 0.01%):

$$\text{IS}_{\text{bps}} = 10^4 \times \frac{\text{IS}}{Q_{\text{target}} \times P_{\text{decision}}}$$

Typical orders of magnitude: a small order in a large, liquid stock might cost 2–10 bps; a large order in a mid-cap stock can cost 30–100 bps or more.

### Step 5: The central trade-off — impact versus risk

Look at the components again. Some of them get *worse* when you trade fast, and some get worse when you trade slow:

- Trade fast (one big market order): little time for the price to drift, no unfilled shares, but huge market impact because you eat deep into the book.
- Trade slow (tiny pieces over days): small impact per piece, but the price wanders in the meantime (**timing risk**), and if it runs away from you, you may end up with unfilled shares and a large opportunity cost.

There is no free option. Every execution algorithm in this module — TWAP, VWAP, participation, Almgren-Chriss — is a different answer to "how fast should I trade?" Lesson 4 makes that trade-off precise.

![Expected impact cost falling and timing risk rising as the time taken to sell 1M shares grows](/diagrams/stage-4/execution-algorithms/01-impact-vs-risk.svg)

### Step 6: Why this matters to a quant, not just a trader

Execution cost is not a rounding error. Suppose a strategy has a gross alpha of 8% a year and trades a total of 20 times its capital per year (one-way). If each one-way trade costs 15 bps, the drag is $20 \times 15 = 300$ bps, or 3% a year — over a third of the gross alpha. Strategies with faster signals trade more and pay more; many high-turnover ideas that look brilliant in a backtest are simply cost-negative.

Costs also decide **capacity**: because impact grows with order size (Lesson 5), a strategy that nets 5% at \$10 million may net zero at \$500 million. A quant who ignores execution overestimates both the returns and the size of every strategy they build. This is why serious backtests (Backtesting & Strategy Evaluation, later in this stage) subtract a cost model, and why the same cost model is used before trading (pre-trade estimates) and after (Transaction Cost Analysis, Lesson 7).

## Examples

### Example 1: Decomposing a partially filled buy order

A manager decides to buy 100,000 shares at a decision price of \$50.00. The order reaches the desk when the mid is \$50.06. The desk fills 80,000 shares in three pieces, then the manager cancels the rest. The stock closes at \$50.60. Fees are 0.2 cents per share.

```python
import pandas as pd

# A buy order for 100,000 shares; decision price 50.00
decision_px = 50.00
arrival_px = 50.06          # mid when the order reached the desk
fills = pd.DataFrame({
    "shares": [30_000, 30_000, 20_000],
    "price":  [50.10, 50.18, 50.25],
})
close_px = 50.60            # unfilled 20,000 shares were abandoned
target = 100_000
fees_per_share = 0.002

filled = fills["shares"].sum()
avg_px = (fills["shares"] * fills["price"]).sum() / filled
delay = (arrival_px - decision_px) * filled
execution = (avg_px - arrival_px) * filled
opportunity = (close_px - decision_px) * (target - filled)
fees = fees_per_share * filled
total = delay + execution + opportunity + fees
paper_notional = decision_px * target

print(f"filled {filled}, avg price {avg_px:.4f}")
for name, v in [("delay", delay), ("execution", execution),
                ("opportunity", opportunity), ("fees", fees), ("total", total)]:
    print(f"{name:>12}: {v:>9.2f} dollars = {1e4 * v / paper_notional:6.2f} bps")
```

```
filled 80000, avg price 50.1675
       delay:   4800.00 dollars =   9.60 bps
   execution:   8600.00 dollars =  17.20 bps
 opportunity:  12000.00 dollars =  24.00 bps
        fees:    160.00 dollars =   0.32 bps
       total:  25560.00 dollars =  51.12 bps
```

The biggest single item is opportunity cost: the 20,000 abandoned shares missed a 60-cent rally. A report that only looked at the filled shares would have said "17 bps, fine" and missed more than half the real cost.

*Why this matters on a desk:* managers who cancel orders when the price runs away feel like they are "avoiding overpaying", but IS shows they are often paying the most expensive cost of all.

![Waterfall of implementation shortfall: delay 9.6, execution 17.2, opportunity 24.0 and fees 0.32 bps summing to 51.12 bps](/diagrams/stage-4/execution-algorithms/01-is-waterfall.svg)

### Example 2: How much alpha survives costs

A strategy forecasts 8% gross annual alpha and trades 20 times its capital per year (one-way). The desk's average one-way cost is 15 bps. Annual cost drag: $20 \times 0.0015 = 0.03$, so 3%. Net alpha: 8% − 3% = 5%.

Now the signal is sped up so that turnover doubles to 40 times capital, and gross alpha rises to 10%. Cost drag is now 6%, net alpha 4%. The "better" signal is worse after costs. This calculation is the first thing a portfolio manager does before approving a faster version of a strategy.

### Example 3: A sell order

Decide to sell 40,000 shares at \$30.00. The order arrives with the mid at \$29.95, and fills entirely at an average of \$29.88. For a sell, costs are the price *drops*:

- Delay: $(30.00 - 29.95) \times 40{,}000 = 2{,}000$ dollars.
- Execution: $(29.95 - 29.88) \times 40{,}000 = 2{,}800$ dollars.
- Total: 4,800 dollars on a paper notional of 1,200,000 dollars, i.e. $10^4 \times 4800 / 1{,}200{,}000 = 40$ bps.

## Problems

**Problem 1.** Buy 10,000 shares. Decision price \$25.00, arrival mid \$25.02, all shares filled at an average of \$25.08, fees 0.1 cent per share. Compute delay, execution, fees, and total IS in dollars and in bps.

**Problem 2.** Buy 50,000 shares with a decision price of \$80.00. The arrival mid is \$80.10. Only 30,000 shares fill, at an average of \$80.40, before the stock runs to \$82.00 and the order is abandoned. Ignore fees. Compute every component in dollars and the total in bps. What does this suggest about how the order was worked?

**Problem 3.** Sell 25,000 shares. Decision price \$60.00, arrival mid \$60.10, average fill \$59.95, all filled, no fees. Compute delay and execution cost. Can a cost component be negative? What does a negative value mean?

**Problem 4.** Why do desks prefer the arrival price over the day's closing price as the main benchmark for judging a trader? Give one way a closing-price benchmark could reward bad behaviour.

**Problem 5.** A signal earns 12 bps per one-way trade before costs. Costs are: half-spread 3 bps, market impact 6 bps, fees 0.5 bps. (a) What is the net edge per trade? (b) The fund doubles its trade sizes. If impact per share scales with the square root of order size (Lesson 5) and the other costs are unchanged, what is the new net edge?

## Solutions

**Solution 1.** Delay: $(25.02 - 25.00) \times 10{,}000 = 200$ dollars. Execution: $(25.08 - 25.02) \times 10{,}000 = 600$ dollars. Fees: $0.001 \times 10{,}000 = 10$ dollars. Total 810 dollars. Paper notional is $10{,}000 \times 25 = 250{,}000$ dollars, so IS $= 10^4 \times 810/250{,}000 = 32.4$ bps. No opportunity cost, since everything filled.

**Solution 2.** Delay: $0.10 \times 30{,}000 = 3{,}000$. Execution: $(80.40 - 80.10) \times 30{,}000 = 9{,}000$. Opportunity: $(82.00 - 80.00) \times 20{,}000 = 40{,}000$. Total 52,000 dollars on a paper notional of 4,000,000 dollars, so 130 bps. Opportunity cost is over three-quarters of the total. The order was worked too passively for a stock that was trending: trading faster would have raised impact on the filled shares but avoided most of the 40,000-dollar miss. An urgency setting that reacts to the price running away (or a higher participation rate, Lesson 3) was needed.

**Solution 3.** For a sell, costs are $(P_{\text{decision}} - P_{\text{arrival}})$ and $(P_{\text{arrival}} - \bar P_{\text{fill}})$ per share. Delay: $(60.00 - 60.10) \times 25{,}000 = -2{,}500$ dollars. Execution: $(60.10 - 59.95) \times 25{,}000 = 3{,}750$ dollars. Total 1,250 dollars on 1,500,000 dollars of notional, about 8.33 bps. Yes, components can be negative: here the price rose before the order arrived, which *helped* a seller. A negative component is a gain relative to the paper portfolio. Over many orders, delay should average close to zero unless the manager's decisions are predictable (or leak) and the market moves ahead of them.

**Solution 4.** The arrival price is fixed the moment the trader receives the order, so nothing the trader does afterwards can move it; it measures exactly the cost the trader is responsible for. The close is set *after* trading and is influenced by the trader's own activity. A trader buying a large block could concentrate buying near the close, pushing the closing price up; their average fill would then look cheap relative to the (inflated) close, even though they paid a lot relative to arrival. The benchmark would reward exactly the impact it should penalize.

**Solution 5.** (a) Net edge $= 12 - 3 - 6 - 0.5 = 2.5$ bps. (b) New impact $= 6 \times \sqrt 2 \approx 8.49$ bps. Net edge $\approx 12 - 3 - 8.49 - 0.5 = 0.01$ bps, essentially zero. The strategy has hit its capacity: at double the size, all the alpha goes to the market as impact. This is how cost models set the maximum size of a strategy.
