---
title: "Transaction Cost Analysis: Measuring and Explaining Trading Costs"
order: 7
est_minutes: 30
---

## Theory

The previous six lessons built the pieces: a cost framework (implementation shortfall), scheduling algorithms, an optimal-execution model, an impact model, and routing. **Transaction Cost Analysis** (TCA) is the discipline that ties them together with data. Before a trade, it forecasts cost. After a trade, it measures what actually happened and explains why. Done well, it closes the loop: measured costs recalibrate the models, which improve the next forecast and the next algorithm choice.

### Step 1: Three moments of TCA

- **Pre-trade TCA** happens before the order is sent. Given the order and market conditions, it forecasts the expected cost and its uncertainty, and recommends a strategy (which algorithm, what urgency, what horizon).
- **Intraday (real-time) TCA** monitors orders while they run: is the algorithm on schedule, is slippage drifting far from the forecast, is a venue behaving badly?
- **Post-trade TCA** happens after completion. It measures realized cost against benchmarks and attributes it to causes.

A desk that only does post-trade TCA gets a report card but no steering wheel. A desk that only does pre-trade TCA never learns whether its forecasts were right.

### Step 2: Pre-trade estimates

A pre-trade model takes a few inputs per order: size as a fraction of ADV, the stock's volatility and spread, and the intended horizon. It combines the models you have already seen:

- **Spread cost**: roughly half the spread on the portion you expect to cross.
- **Impact cost**: from the square-root law (Lesson 5), e.g. $\tfrac23 Y \sigma_d \sqrt{Q/V_d}$.
- **Timing risk**: the standard deviation of cost from price moves during the horizon, from the variance formula in Almgren-Chriss (Lesson 4).

A typical output: "expected cost 22 bps, standard deviation 35 bps; suggested strategy: medium-urgency IS algorithm over 3 hours." Portfolio managers also use pre-trade estimates *before deciding* whether to trade at all: if the expected alpha of a rebalance is 15 bps and the expected cost is 22 bps, the trade shouldn't happen.

### Step 3: Choosing a benchmark

Post-trade TCA compares your average fill price against a **benchmark** price. The benchmark must match the order's intent:

- **Arrival price** (implementation shortfall): the default for alpha-driven orders. It measures the full cost of turning a decision into a position (Lesson 1).
- **Interval VWAP**: the market VWAP while your order was active. Suitable for patient orders that were *meant* to get an average price, but flattered by your own volume and blind to delay (Lesson 2).
- **Close**: for orders that must match the closing price, such as index-fund rebalances whose performance is measured at the close.
- **Previous close** or **open**: used for measuring overnight delay, or for orders decided before the market opened.

The same order can look excellent against one benchmark and poor against another. A good TCA report shows several, but the desk agrees in advance which one is the scorecard for each order type — otherwise traders will always point to whichever looks best.

### Step 4: Measuring slippage in basis points

For a benchmark price $B$ and average fill $\bar P$, with side $s = +1$ for a buy and $-1$ for a sell:

$$\text{cost}_{\text{bps}} = 10^4 \times s \times \frac{\bar P - B}{B}$$

With this sign convention, positive always means you did worse than the benchmark, for buys and sells alike. A number: buy at an average of 40.06 against an arrival of 40.00 gives $10^4 \times 0.06/40 = 15$ bps of cost. Sell at 112.38 against an arrival of 112.50 gives $10^4 \times (-1) \times (-0.12)/112.50 \approx 10.67$ bps of cost.

To summarize many orders, desks use a **notional-weighted average** (each order weighted by its dollar size), because that is what matches the fund's actual dollar loss. A simple average treats a 100,000-dollar order the same as a 10-million-dollar order and can be dominated by small, noisy trades.

### Step 5: Attribution — explaining the number

A single cost number doesn't tell you what to fix. **Attribution** breaks it down, using the implementation shortfall components from Lesson 1 plus model estimates:

- **Delay**: decision to arrival. A portfolio management or workflow issue, not the trader's.
- **Spread**: from the quotes at the time of each fill.
- **Impact**: estimated by the impact model given size and participation.
- **Timing / market drift**: the market or sector move during execution that is unrelated to your order (often estimated with the stock's beta times the index move).
- **Opportunity**: unfilled shares (cancelled orders must be included, or the report is biased).
- **Fees**: explicit.

Costs are also sliced by broker, algorithm, venue, time of day, order difficulty (size relative to ADV) and trader. The key comparison is **actual versus forecast**: an order that cost 48 bps against a forecast of 20 bps with a standard deviation of 35 bps is only $(48 - 20)/35 = 0.8$ standard deviations worse than expected — ordinary noise, not a failure.

### Step 6: The statistics problem — noise

This is the part beginners underestimate. Market drift during execution is large and random, so the cost of a single order has a big standard deviation, often 50–100 bps or more for multi-hour orders, compared with average costs of 10–30 bps. Comparing two brokers or algorithms is a statistics problem: with per-order standard deviation $\sigma_c$ and $n$ orders each, the standard error of the difference in average cost is

$$\text{SE} = \sigma_c \sqrt{\frac{2}{n}}$$

A number: $\sigma_c = 60$ bps and 200 orders per broker give $\text{SE} = 60 \times \sqrt{0.01} = 6$ bps. A 3 bps difference between brokers is half a standard error — indistinguishable from luck. Desks normalize each order's cost by its pre-trade forecast (or its forecast standard deviation) to remove some noise, and they are cautious about declaring winners from small samples.

### Step 7: Common pitfalls

- **Benchmark gaming**: judging urgent orders against VWAP rewards slow trading (Lesson 2).
- **Survivorship**: dropping cancelled or unfinished orders hides opportunity cost, often the largest cost (Lesson 1, Example 1).
- **Comparing unequal difficulty**: a broker handling harder orders (bigger relative to ADV, more volatile names) will show higher raw costs. Compare against forecasts, not raw numbers.
- **Confusing alpha with cost**: if orders are placed on good short-term signals, the price moves in the trade's direction during execution regardless of the trader; that shows up as cost (Lesson 5, alpha contamination). The trader may be blamed for the portfolio manager's alpha.

### Step 8: The feedback loop

Put together, TCA is how a quant desk learns. Post-trade data recalibrates the impact model ($Y$ and the exponent in the square-root law), the volume profiles for VWAP, and the venue rankings in the router. Better models improve pre-trade forecasts, which feed back into portfolio construction and strategy capacity. In Backtesting & Strategy Evaluation, the transaction cost model you subtract from every backtest should be exactly the one your TCA has validated.

![TCA feedback loop: pre-trade estimate, execution with intraday monitoring, post-trade measurement, model recalibration](/diagrams/stage-4/execution-algorithms/07-tca-loop.svg)

## Examples

### Example 1: A post-trade TCA table

Four orders from one day, each with arrival price, average fill, and the market's interval VWAP while the order was working:

```python
import pandas as pd

orders = pd.DataFrame({
    "order_id":     ["o1", "o2", "o3", "o4"],
    "side":         [1, -1, 1, -1],             # +1 buy, -1 sell
    "shares":       [50_000, 80_000, 20_000, 120_000],
    "arrival":      [40.00, 112.50, 8.20, 65.00],
    "avg_fill":     [40.06, 112.38, 8.215, 64.90],
    "interval_vwap": [40.07, 112.35, 8.21, 64.95],
})
s = orders["side"]
# Positive bps = cost (we did worse than the benchmark)
orders["is_bps"] = 1e4 * s * (orders["avg_fill"] - orders["arrival"]) / orders["arrival"]
orders["vs_vwap_bps"] = (1e4 * s * (orders["avg_fill"] - orders["interval_vwap"])
                         / orders["interval_vwap"])
orders["notional"] = orders["shares"] * orders["arrival"]
print(orders[["order_id", "is_bps", "vs_vwap_bps"]].round(2).to_string(index=False))

w = orders["notional"] / orders["notional"].sum()
print(f"notional-weighted IS: {(w * orders['is_bps']).sum():.2f} bps")
print(f"simple average IS:    {orders['is_bps'].mean():.2f} bps")
```

```
order_id  is_bps  vs_vwap_bps
      o1   15.00        -2.50
      o2   10.67        -2.67
      o3   18.29         6.09
      o4   15.38         7.70
notional-weighted IS: 13.13 bps
simple average IS:    14.84 bps
```

Against arrival, every order cost money. Against VWAP, orders o1 and o2 *beat* the benchmark (negative cost) while o3 and o4 lost to it. The two benchmarks tell different stories because the market moved against o1 and o2 while they were working (up during the buy, down during the sell), and VWAP moves along with the market. The simple average is pulled up by o3, a small 164,000-dollar order; the notional-weighted figure, dominated by the 9-million-dollar o2 and the 7.8-million-dollar o4, is the one that matches the fund's actual dollar cost.

![Four orders measured against arrival price and interval VWAP: the same fills look costly on one benchmark and cheap on the other](/diagrams/stage-4/execution-algorithms/07-benchmarks-compared.svg)

### Example 2: Is broker A really better than broker B?

Over a quarter, broker A's average IS is 12 bps and broker B's is 15 bps, with 200 orders each and a per-order standard deviation of about 60 bps. The standard error of the difference is $60\sqrt{2/200} = 6$ bps, so the 3 bps gap is 0.5 standard errors: no evidence either way.

How many orders per broker would make a 3 bps gap equal to two standard errors? Need $60\sqrt{2/n} = 1.5$, so $2/n = 0.000625$ and $n = 3{,}200$ orders per broker. This is why desks normalize costs by forecasts and pool data over long periods before moving flow between brokers.

### Example 3: Attributing a bad-looking order

A buy order's pre-trade forecast was 20 bps with a 35 bps standard deviation. Realized IS was 48 bps. Attribution: spread 4 bps, estimated impact 18 bps (in line with the model), and market drift 26 bps — the whole sector rallied while the order was working. The trader executed as planned; the extra cost was the market. The z-score $(48 - 20)/35 = 0.8$ confirms this is normal noise. Without attribution, the trader might have been blamed, or the algorithm switched for no reason.

## Problems

**Problem 1.** A buy order fills at an average of \$25.13 against an arrival price of \$25.05. Compute the cost in bps.

**Problem 2.** A sell order fills at an average of \$99.80. The arrival price was \$100.20 and the interval VWAP was \$99.90. Compute the cost against both benchmarks. Are both costs?

**Problem 3.** Order 1: 1,000,000 dollars notional, cost 50 bps. Order 2: 20,000,000 dollars notional, cost 10 bps. Compute the simple and the notional-weighted average cost. Which reflects the fund's total dollar cost?

**Problem 4.** Per-order cost standard deviation is 80 bps. How many orders per algorithm are needed so that a 5 bps difference in average cost equals two standard errors?

**Problem 5.** A buy order for 100,000 shares has decision price equal to arrival price. 40,000 shares are filled with an execution cost of 10 bps; then the manager cancels the rest. By the cancellation time, the price is 150 bps above the decision price. What is the total implementation shortfall in bps of the paper notional? What would a report that only counts filled shares say?

**Problem 6.** An index fund must rebalance so that its holdings match the index at today's official close. Which benchmark should its TCA use, and why would arrival price be misleading here?

## Solutions

**Solution 1.** $10^4 \times (25.13 - 25.05)/25.05 = 10^4 \times 0.08/25.05 \approx 31.94$ bps.

**Solution 2.** Against arrival: $10^4 \times (-1) \times (99.80 - 100.20)/100.20 \approx 39.92$ bps. Against VWAP: $10^4 \times (-1) \times (99.80 - 99.90)/99.90 \approx 10.01$ bps. Both are costs (positive). Most of the arrival cost is the market falling during execution, which VWAP partly absorbs because it fell along with the price.

**Solution 3.** Simple average: $(50 + 10)/2 = 30$ bps. Weighted: $(1 \times 50 + 20 \times 10)/21 = 250/21 \approx 11.90$ bps. The weighted figure: total dollar cost is $0.005 \times 1{,}000{,}000 + 0.001 \times 20{,}000{,}000 = 25{,}000$ dollars, and $25{,}000/21{,}000{,}000 \approx 11.90$ bps.

**Solution 4.** Need $80\sqrt{2/n} = 2.5$, so $\sqrt{2/n} = 0.03125$, $2/n = 0.0009765625$, $n = 2{,}048$ orders per algorithm.

**Solution 5.** Filled portion: 40% of the notional at 10 bps contributes $0.4 \times 10 = 4$ bps. Unfilled portion: 60% of the notional missed a 150 bps move, contributing $0.6 \times 150 = 90$ bps. Total IS $= 94$ bps of the paper notional. A fills-only report would show 10 bps — understating the true cost almost tenfold.

**Solution 6.** The close. The fund's performance is measured against an index valued at closing prices, so the cost that matters is the difference between its fill prices and the close; trading at the close (often in the closing auction) makes that difference small. Arrival price would be misleading: if the fund bought at the close and the stock had risen during the day, arrival-based TCA would report a large "cost", even though the fund achieved exactly the closing price that its benchmark uses. Buying early to "beat arrival" would actually create tracking error against the index.
