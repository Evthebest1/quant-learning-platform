---
title: "Model Risk and Operational Risk"
order: 8
est_minutes: 30
---

## Theory

Every lesson in this module so far has been about **market risk**: prices move against you. But some of the largest and fastest losses in trading history had nothing to do with an adverse market. A model gave the wrong answer and nobody noticed. A trader typed an extra zero. A software release switched on old code. This lesson covers these two non-market risks — **model risk** and **operational risk** — and the controls that exist because of them: validation, pre-trade checks and kill switches.

### Step 1: What model risk is

A **model** is any calculation that turns inputs into a number someone acts on: a pricing formula, a VaR engine, a volatility forecast, a trading signal. **Model risk** is the risk of loss because the model is wrong or misused. It has three sources:

1. **Wrong model**: the assumptions don't match reality. A normal-based VaR on fat-tailed returns (Lesson 6); Black–Scholes with a single flat volatility for a product whose value depends on the smile (The Volatility Smile and Skew).
2. **Wrong inputs**: correct formula, bad data — a stale price, a volatility surface not updated, a correlation estimated on a calm period, an interest rate in percent where the code expects a decimal.
3. **Wrong use**: a model applied outside the conditions it was built for — a model calibrated for liquid, short-dated options used to price a 10-year exotic, or a backtest-optimized signal run in a regime it never saw.

A classic pattern: credit models that priced pools of mortgages using a single, low default correlation, estimated from years when house prices only rose. The formula worked as designed. The assumption that defaults were nearly independent was catastrophically wrong once house prices fell nationwide.

### Step 2: Estimation risk — the quiet form of model risk

Even a correct model has parameters that must be estimated, and estimates have errors. You've seen three examples in this course:

- Mean returns are so noisy that optimizers built on them chase noise (Estimating Covariance in Practice).
- Overestimating your edge by 2x puts you at twice Kelly, where growth is zero (Position Sizing and the Kelly Criterion).
- A backtest tuned over many parameter choices looks better in-sample than it will perform live (Forecasting and Out-of-Sample Testing).

The general lesson: a model's output is only as good as its least reliable input, and the model does not tell you which input that is.

### Step 3: Controlling model risk — validation

Banks and serious funds run **independent model validation**: a team, separate from the model's authors, that reviews every model before it is used for trading or risk. Their standard tests:

- **Conceptual review**: are the assumptions reasonable for this product and market?
- **Replication**: can an independent implementation reproduce the numbers?
- **Benchmarking**: does a different reasonable model give a similar price? A large gap is a warning.
- **Sensitivity analysis**: how much does the output move if each input is shifted within its plausible range?
- **Backtesting**: for a VaR model, are exceptions about as frequent as they should be (Value at Risk); for a forecast, does it work out of sample?

Validated models come with a list of **limitations** and an approved scope. When two reasonable models disagree on a price, desks often hold a **model reserve**: they book a more conservative value than the model's mid price, so that profit on a hard-to-value trade isn't recognized until the uncertainty is resolved.

### Step 4: What operational risk is

**Operational risk** is the risk of loss from failed processes, people, systems, or external events — anything other than the market moving. Main categories:

- **Human error**: typing mistakes, wrong side, wrong units, wrong account.
- **System failure**: bugs, bad deployments, outages, corrupted data feeds.
- **Process failure**: missed confirmations, unreconciled positions, a trade booked twice or not at all.
- **Fraud and unauthorized trading**: a trader hiding losses or exceeding limits and concealing it.
- **External events**: exchange outages, cyberattacks, power failures.

These are rare, but they share a nasty feature with fat tails: when they happen, the loss can be enormous and immediate.

### Step 5: Fat fingers and runaway algorithms

A **fat-finger error** is a manual input mistake — for example, entering a sell order for 1,000,000 shares instead of 1,000, or entering a quantity in the price field. Several well-known incidents involved a trader intending to sell a small number of shares at a certain price and instead selling a huge number at a tiny price, or sending an order worth a large fraction of a country's stock market by mistake.

Automated trading adds **runaway algorithms**. In one widely studied incident from the early 2010s, a market-making firm deployed new software to its servers, but one server still contained old, retired code that the new release accidentally reactivated. That server began sending a stream of unintended orders. By the time staff found and stopped it — roughly 45 minutes later — the firm had accumulated billions of dollars in unwanted positions and lost several hundred million dollars, wiping out much of its capital. It needed an emergency rescue and was soon taken over. The code error was small; the lack of automatic controls turned it into the end of the firm as an independent company.

### Step 6: Pre-trade checks

**Pre-trade risk checks** are automatic tests that every order must pass before it reaches the market. They are the first line of defense against both fat fingers and runaway code:

- **Maximum order size** in shares or contracts.
- **Maximum order notional** (value).
- **Price bands** or collars: reject orders priced too far from a reference price (last trade, or mid).
- **Position limits**: reject an order that would push the position past the limit.
- **Message rate limits**: cap the number of orders per second from one strategy.
- **Duplicate detection**: flag identical orders sent within a short window.

A good check is cheap (microseconds), deterministic, and fails closed: if the check can't run — say the reference price is missing — the order is rejected, not waved through. Example 1 implements a minimal version.

### Step 7: Kill switches

Pre-trade checks look at one order at a time. A **kill switch** looks at the whole strategy and stops it when something is clearly wrong. Typical triggers:

- Daily loss beyond a threshold.
- Position or gross exposure beyond a limit.
- Order or fill rate far above normal.
- Loss of connection to market data or to the risk system.

When triggered, a kill switch cancels all open orders and blocks new ones. Whether it also automatically flattens positions is a design choice: automatic liquidation in a broken market can make things worse, so many firms stop trading automatically and have a human decide how to unwind. Kill switches must be tested regularly — a switch that has never been pulled is one you don't know works — and every trader and risk manager should know where the manual one is.

The arithmetic is brutal. An algorithm losing \$150,000 per minute costs \$6.75 million over 45 minutes of human diagnosis, but only \$1 million if an automatic switch fires at a \$1 million loss (Example 2).

### Step 8: Controls, process and culture

The remaining operational controls are less technical but just as important:

- **Four-eyes principle**: important actions (large trades, model changes, limit increases, code deployments) need a second person to approve.
- **Segregation of duties**: the people who trade are not the people who book, confirm and settle trades, or who set the prices used to value the book. Several large unauthorized-trading losses happened because one person controlled both the trading and the records that should have caught it.
- **Reconciliation**: every day, compare internal positions and cash with what brokers, exchanges and custodians report. An unexplained difference (a **break**) is investigated immediately.
- **Deployment discipline**: code changes are reviewed, tested, rolled out gradually, and can be rolled back; stale code is deleted, not left switched off.
- **Culture**: people report mistakes early. A small error reported in minutes is cheap; a small error hidden for weeks becomes a disaster.

## Examples

### Example 1: A minimal pre-trade check

A function that returns the reasons to reject an order, tested on a good order, a fat-finger order, and a mispriced order. The stock's reference price is \$40 and the desk already holds 60,000 shares:

```python
def pre_trade_check(order, ref_price, position, limits):
    """Return a list of reasons to reject the order (empty list = accept)."""
    reasons = []
    notional = order["qty"] * order["price"]
    if order["qty"] > limits["max_qty"]:
        reasons.append("quantity above max order size")
    if notional > limits["max_notional"]:
        reasons.append("notional above max order value")
    if abs(order["price"] / ref_price - 1) > limits["price_band"]:
        reasons.append("price outside band around reference")
    signed = order["qty"] if order["side"] == "buy" else -order["qty"]
    if abs(position + signed) > limits["max_position"]:
        reasons.append("would breach position limit")
    return reasons

limits = {"max_qty": 50_000, "max_notional": 2_000_000,
          "price_band": 0.05, "max_position": 100_000}

good = {"side": "buy", "qty": 10_000, "price": 40.10}
fat_finger = {"side": "buy", "qty": 1_000_000, "price": 40.10}
bad_price = {"side": "sell", "qty": 5_000, "price": 4.01}

for name, order in [("good", good), ("fat_finger", fat_finger), ("bad_price", bad_price)]:
    print(name, pre_trade_check(order, ref_price=40.00, position=60_000, limits=limits))
```

```
good []
fat_finger ['quantity above max order size', 'notional above max order value', 'would breach position limit']
bad_price ['price outside band around reference']
```

The fat-finger order (1,000,000 shares instead of 10,000) is caught three times over. The sell order with a misplaced decimal (\$4.01 instead of \$40.10) passes the size checks but is caught by the price band — without it, the order would have sold stock at a 90% discount. Layered checks matter because each one catches a different kind of mistake.

### Example 2: The value of a kill switch

A runaway algorithm loses \$150,000 per minute. Compare:

- **Human detection only**: it takes 45 minutes to notice, diagnose and stop. Loss: $150{,}000 \times 45 = 6{,}750{,}000$, i.e. \$6.75 million.
- **Automatic kill switch at a \$1 million daily loss**: it fires after $1{,}000{,}000/150{,}000 \approx 6.7$ minutes. Loss: about \$1 million, plus whatever it costs to unwind the positions.

The switch doesn't need to understand what went wrong. It only needs to recognize that *something* is wrong and stop the bleeding while humans investigate.

![Cumulative loss of a runaway algo: 6.75 million after 45 minutes of human detection vs 1 million with a kill switch](/diagrams/stage-4/risk-management-in-practice/08-kill-switch-loss.svg)

### Example 3: Model reserve for a hard-to-value trade

A desk sells an exotic option to a client for \$5.00 million. The desk's main model values it at \$4.10 million, suggesting \$0.90 million of immediate profit. An alternative model that treats the smile differently values it at \$4.60 million. The validation team concludes the fair value is uncertain within that range and requires a model reserve equal to the gap between the models, \$0.50 million. The desk books a day-one profit of only \$0.40 million; the remaining \$0.50 million is released gradually as the trade approaches maturity and the uncertainty shrinks. If the main model turns out to be wrong, the loss is absorbed by the reserve instead of reversing profits that were already paid out as bonuses.

## Problems

**Problem 1.** For each error, name the pre-trade check most likely to catch it: (a) a trader enters 500,000 shares instead of 5,000; (b) a trader enters a limit sell at \$1.95 when the stock is at \$19.50; (c) a bug makes a strategy resend the same order in a loop; (d) a strategy's order would make its position three times its approved size.

**Problem 2.** An algorithm starts losing \$80,000 per minute. The firm's automatic kill switch fires at a daily loss of \$2 million; the manual process takes 60 minutes. Compute the loss in each case. If the algorithm had already lost \$500,000 earlier in the day, when does the automatic switch fire?

**Problem 3.** A risk system reports a position of 120,000 shares in a stock at \$40. The prime broker reports 95,000 shares. What is the value of the break? List three possible causes and what the desk should do before the next day's trading.

**Problem 4.** A desk uses a single 5% price band for all stocks. Explain why this is too tight for a volatile small-cap stock and too loose for a very stable large-cap. Propose a better design.

**Problem 5.** A VaR model uses one year of daily data. It passed its backtest last year with 2 exceptions at the 99% level, below the expected 2.5. The model validation team still flags it. Give two reasons they might be right to.

## Solutions

**Solution 1.** (a) Maximum order size (and probably the notional check). (b) The price band — the price is 90% away from the reference. (c) The message rate limit or duplicate order detection. (d) The position limit check, which looks at the resulting position, not just the order.

**Solution 2.** Automatic: fires after $2{,}000{,}000/80{,}000 = 25$ minutes, loss \$2 million. Manual: $80{,}000 \times 60 = 4{,}800{,}000$, i.e. \$4.8 million. If \$500,000 was already lost, the switch has only \$1.5 million of room, so it fires after $1{,}500{,}000/80{,}000 \approx 18.75$ minutes. Daily loss switches count all of the day's losses, not just those since the problem began, which makes them fire faster on a day that was already bad.

**Solution 3.** The break is $25{,}000 \times 40 = 1{,}000{,}000$, i.e. \$1 million of unexplained exposure. Possible causes: a trade booked internally but not executed (or executed but not yet reported by the broker); a trade booked twice internally; a corporate action (split, dividend in stock) processed by one side but not the other; a trade allocated to the wrong account. Before trading, the desk should find which record is correct by matching trade by trade, fix the wrong record, and until it is resolved treat the position conservatively — for example, measure risk on whichever number gives the larger exposure, and don't trade the stock on the assumption either number is right.

**Solution 4.** A small-cap with 5% daily volatility regularly moves more than 5% in a day, so legitimate orders placed during a fast move would be rejected — the check blocks trading exactly when it's needed. A large-cap with 1% daily volatility rarely moves 5%, so a band that wide lets through orders that are clearly errors (a price 4% away from the market is almost certainly a mistake). Better: scale the band by volatility, for example $k$ times the stock's recent daily volatility with $k$ around 3–5, with a minimum width, and widen it automatically when the market itself is moving fast.

**Solution 5.** (a) With only one year of data, backtests have very little power: 2 exceptions versus an expected 2.5 is consistent with a good model but also with a model that understates tail risk, because 250 days rarely contain a real crisis. (b) Passing a 99% backtest says nothing about losses beyond VaR — the model can be right about how often 99% VaR is exceeded and still badly wrong about how large those exceedances are (the fat-tail point from Lesson 6). The validation team might also flag that one year of calm data will understate risk in a regime change, and ask for stressed VaR or Expected Shortfall alongside it.
