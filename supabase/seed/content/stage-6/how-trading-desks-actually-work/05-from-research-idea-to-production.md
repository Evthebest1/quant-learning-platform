---
title: "From Research Idea to Production: The Quant Research Workflow and Tech Stack"
order: 5
est_minutes: 35
---

## Theory

Stages 4 and 5 taught you the individual pieces: signals, backtests, cost models, machine learning, data pipelines. This lesson is about how a quant firm strings them together into a **process** — the path an idea travels from "I wonder if…" to real money trading it — and the tools used along the way. The central fact to hold on to: **most ideas die, and they should**. A good research process is designed to kill bad ideas cheaply and early.

### Step 1: The research funnel

Think of research as a funnel with a gate at each stage. Many ideas enter the top; few come out the bottom:

1. **Idea** — a hypothesis with an economic reason: "stocks with rising analyst estimates keep outperforming for a few weeks, because analysts update slowly."
2. **Data check** — is there clean, point-in-time data to test it (Point-in-Time Data and Identifiers)?
3. **Backtest** — does the signal predict returns, after realistic costs (Stage 4)?
4. **Review** — do other researchers, trying hard to break it, still believe it?
5. **Paper trading / incubation** — does it work on data that did not exist when it was designed?
6. **Small live allocation** — does it work with real orders and real market impact?
7. **Scale-up** — full allocation, with ongoing monitoring.

If each gate passes only a fraction of what arrives, the numbers get small quickly. With 200 ideas, a 10% backtest pass rate, 30% surviving review, and 50% surviving incubation, you end with $200 \times 0.1 \times 0.3 \times 0.5 = 3$ strategies. That is normal, not a failure.

![Research funnel: 200 ideas, 20 pass backtest, 6 pass review, 3 survive incubation](/diagrams/stage-6/how-trading-desks-actually-work/05-research-funnel.svg)

### Step 2: Why start from an economic story

Why insist on a reason (Step 1, gate 1) rather than just searching the data for patterns? Because of **multiple testing** (Overfitting and Multiple Testing): if you test 1,000 random signals, dozens will look significant by pure luck. A hypothesis with a mechanism — someone is forced to trade, someone reacts slowly, someone is paid to take a risk — is much more likely to be real, and it tells you *when it should stop working*. A pattern with no story is a pattern you cannot monitor.

Good firms keep a **research log**: every hypothesis tested, including the failures. This makes it possible to count how many things were tried, which is exactly what you need to judge whether the survivor is real.

### Step 3: The backtest and the review

The backtest is where most ideas die, and it must be done honestly: point-in-time data, realistic fills and costs, out-of-sample periods set aside before looking (Walk-Forward and Cross-Validation).

Then comes **review**: at serious firms, a new strategy is presented to senior researchers whose job is to find what is wrong. Typical questions: Is the signal just a known factor (value, momentum, size) in disguise? Does it survive in each sub-period, or only in one? What happens if costs are doubled? How much capital can it absorb? Is it correlated with strategies we already run? A signal that is 90% correlated with an existing one adds almost nothing, however good it looks alone.

### Step 4: Incubation — the only truly out-of-sample test

Even an honest backtest has been looked at many times. The only data a researcher has *never* seen is the future. So strategies go through **incubation**: they run on live data, either as **paper trading** (simulated orders, no real money) or with a very small real allocation.

How long does incubation need to be? Here is a simple rule. If a strategy's true annual Sharpe ratio is $S$, then after $T$ years of live trading the t-statistic of its mean return is roughly

$$t \approx S \sqrt{T}$$

To reach $t \approx 2$ (a rough "probably not luck" threshold), you need $T \approx (2/S)^2$ years. A Sharpe 2 strategy needs about 1 year; a Sharpe 1 strategy about 4 years; a Sharpe 0.5 strategy about 16 years. This is why high-Sharpe, high-frequency strategies can be validated quickly and slow strategies must lean much more on economic reasoning.

Firms also expect **decay**: live Sharpe is usually well below backtest Sharpe, because of overfitting and costs the backtest missed. Many practitioners expect to lose something like half of the backtested Sharpe, and plan capital accordingly.

### Step 5: The handover to production

Once a strategy is approved, it must be rebuilt (or hardened) as production code. This is where research and development meet (Lesson 2), and where a whole class of bugs lives: the **research–production mismatch**. The production system receives data one bar at a time, in real time, with delays, gaps and corrections; the research code saw a clean historical file. If they compute even slightly different signals, the live strategy is not the one that was tested.

The best defence is simple: **the same code computes the signal in research and in production**, and an automated **parity test** checks that, fed the same data, both paths give identical outputs. Example 2 shows a minimal version.

### Step 6: Capacity — how big can it get?

A signal that makes 10 basis points per trade at small size may make nothing at large size, because your own trading moves the price (market impact, see Execution Algorithms). A strategy's **capacity** is the size beyond which adding capital no longer adds profit. Researchers estimate it by combining the signal's gross edge with an impact model, and the answer is often surprisingly small. Example 3 works one through.

![Daily profit vs trading size: rising to a maximum of 6,250 a day at 12.5 million, then falling to zero at 25 million](/diagrams/stage-6/how-trading-desks-actually-work/05-capacity-curve.svg)

### Step 7: The tech stack

The tools differ by time horizon, but a typical quant firm uses:

- **Research**: Python (NumPy, pandas, scikit-learn, PyTorch), Jupyter notebooks, and often R or Julia in some teams.
- **Data storage**: columnar files (Parquet) and databases built for time series, such as kdb+ (with its language q), widely used for tick data at banks and trading firms (Storing Financial Time Series).
- **Production trading**: C++ for latency-sensitive systems (also Rust and, at some firms, Java or OCaml); Python for slower strategies and orchestration.
- **Compute**: large internal clusters or cloud computing to run thousands of backtests in parallel.
- **Engineering hygiene**: version control (Git), code review, automated tests, continuous integration — the same practices as any software company, because a trading system is a software product where bugs cost money directly.

You do not need to know all of these. What matters is the split: **fast iteration in research, reliability in production**, and a disciplined bridge between the two.

### Step 8: Monitoring after launch

A live strategy is never finished. Monitoring tracks: live P&L versus what the backtest would have predicted over the same period; turnover and costs versus assumptions; signal behaviour (is its distribution drifting?); and correlation with other strategies. Firms set **kill criteria** in advance — for example, "if live drawdown exceeds twice the worst backtested drawdown, the strategy is switched off and reviewed" — so the decision to stop is made calmly, before any losses, rather than in a panic during them (Drawdowns and Stop-Losses).

## Examples

### Example 1: Funnel economics

A research team of 5 researchers tests about 40 ideas each per year: 200 ideas. With pass rates of 10% (backtest), 30% (review), 50% (incubation), the team produces $200 \times 0.1 \times 0.3 \times 0.5 = 3$ live strategies a year.

If each surviving strategy adds \$2 million of annual P&L, the team generates \$6 million a year of new P&L. If each researcher costs the firm \$400,000 all-in, team cost is \$2 million: a good return. But the arithmetic is fragile. If sloppy backtesting lets 20% through instead of 10%, and review is weaker too, more strategies reach incubation — and most of the extra ones are false positives that lose money until killed. A strict funnel is cheaper than a loose one.

### Example 2: A research–production parity check

The code below uses one function for a simple momentum signal in both research and production, then checks that the two paths agree.

```python
def momentum_signal(prices, lookback=3):
    """Shared by research and production: return over the last `lookback` bars."""
    if len(prices) <= lookback:
        return None
    return prices[-1] / prices[-1 - lookback] - 1

# Research: computed on a clean historical series
history = [100.0, 101.0, 99.5, 102.0, 103.5]
research_value = momentum_signal(history)

# Production: the same function, fed bar by bar from the live feed
live = []
for p in history:
    live.append(p)
    prod_value = momentum_signal(live)

print(round(research_value, 6), round(prod_value, 6))
assert abs(research_value - prod_value) < 1e-12, "research/production mismatch"
print("parity check passed")
```

Output:

```
0.024752 0.024752
parity check passed
```

The signal is $103.5/101 - 1 \approx 0.0248$, about 2.5%. In a real firm, the "live" path would read from the actual production feed, and the test would run automatically every day on the previous day's data. A mismatch (for example, production skipping a bar that arrived late) is caught before it silently changes the strategy.

### Example 3: Estimating capacity

A signal has a gross edge of 10 basis points (bps) per dollar traded. Market impact costs grow with size: trading $Q$ million dollars a day costs $0.4Q$ bps. So the net edge is $10 - 0.4Q$ bps, and daily profit in dollars is

$$\text{profit}(Q) = Q \times 10^6 \times \frac{10 - 0.4Q}{10{,}000} = 100Q(10 - 0.4Q)$$

- At $Q = 5$: $500 \times 8 = 4{,}000$, i.e. \$4,000 a day.
- At $Q = 12.5$: $1{,}250 \times 5 = 6{,}250$, i.e. \$6,250 a day — the maximum (setting the derivative $1{,}000 - 80Q$ to zero gives $Q = 12.5$).
- At $Q = 25$: net edge is $10 - 10 = 0$, profit zero.

Trading more than \$12.5 million a day *reduces* profit. The strategy's capacity is modest, however good its Sharpe ratio looks at small size.

## Problems

**Problem 1.** A firm's research funnel has pass rates of 8% (backtest), 40% (review), 60% (incubation) and 70% (small live allocation). How many fully scaled strategies should it expect from 500 ideas?

**Problem 2.** Using $t \approx S\sqrt{T}$, how many years of live trading are needed to reach $t = 2$ for a strategy with true annual Sharpe ratio 0.8? And for Sharpe 3?

**Problem 3.** A backtest shows an annual Sharpe of 2.0. The firm applies a 50% haircut for expected decay. The strategy's live annual P&L volatility will be \$4 million. What annual P&L should the firm expect?

**Problem 4.** A signal has gross edge 8 bps per dollar traded; impact costs are $0.5Q$ bps when trading $Q$ million dollars a day. Find the daily trading size that maximizes daily profit, the net edge at that size, the maximum daily profit, and the size at which profit falls to zero.

**Problem 5.** A strategy's live P&L has been well below its backtest for three months, although live trading costs match the backtest's assumptions. List three things you would check, in order, and explain why you would check them in that order.

## Solutions

**Solution 1.** $500 \times 0.08 \times 0.40 \times 0.60 \times 0.70 = 6.72$, so about 6 or 7 fully scaled strategies.

**Solution 2.** $T \approx (2/S)^2$. For $S = 0.8$: $(2/0.8)^2 = 2.5^2 = 6.25$ years. For $S = 3$: $(2/3)^2 \approx 0.44$ years, about 5 months. Low-Sharpe strategies cannot be validated quickly by live trading alone.

**Solution 3.** Haircut Sharpe: $2.0 \times 0.5 = 1.0$. Expected annual P&L is Sharpe times volatility: $1.0 \times 4 = 4$, i.e. \$4 million. (Without the haircut, one would wrongly budget for \$8 million.)

**Solution 4.** Daily profit is $Q \times 10^6 \times (8 - 0.5Q)/10{,}000 = 100Q(8 - 0.5Q) = 800Q - 50Q^2$ dollars. The derivative $800 - 100Q = 0$ gives $Q = 8$, i.e. \$8 million a day. Net edge there: $8 - 4 = 4$ bps. Maximum profit: $800 \times 8 - 50 \times 64 = 6{,}400 - 3{,}200 = 3{,}200$, i.e. \$3,200 a day. Profit is zero when $8 - 0.5Q = 0$, i.e. at $Q = 16$, \$16 million a day.

**Solution 5.** (1) **Research–production parity**: compare live signals and target positions with what the research code produces on the same data. This is fast, and if the live strategy is not the tested strategy, nothing else matters. (2) **Execution**: check that intended trades were actually filled at the expected times — partial fills or delays can quietly change the strategy even when average costs look fine. (3) **Signal decay or regime change**: only once the system is confirmed to be doing what was tested, ask whether the edge itself has weakened — for example because others found the same signal, or because the market regime changed. Also consider that three months may simply be too short: with an annual Sharpe of 1, a quarter of underperformance is well within normal noise. Check the cheap, mechanical explanations before concluding the idea has stopped working.
