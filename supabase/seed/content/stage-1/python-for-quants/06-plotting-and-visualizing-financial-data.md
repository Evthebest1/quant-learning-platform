---
title: "Plotting and Visualizing Financial Data"
order: 6
est_minutes: 25
---

## Theory

A number in a table is a claim. A chart is evidence. When you tell a PM "the strategy's drawdown was manageable," they will believe the equity curve before they believe your sentence. Plotting isn't decoration on top of your analysis — for a lot of quant work, it *is* the analysis, because the human eye catches regime changes, outliers, and structural breaks that summary statistics can hide entirely (this is the entire lesson behind Anscombe's quartet: wildly different datasets can share identical means, variances, and correlations).

We'll use matplotlib, the standard plotting library that pandas builds directly on top of. The most basic pattern:

```python
import matplotlib.pyplot as plt
import pandas as pd

dates = pd.date_range("2024-01-02", periods=60, freq="B")
prices = pd.Series(100 + pd.Series(range(60)).cumsum() * 0.02 - 3, index=dates)  # toy uptrend

fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(prices.index, prices.values)
ax.set_title("Price History")
ax.set_xlabel("Date")
ax.set_ylabel("Price ($)")
plt.show()
```

The `fig, ax = plt.subplots()` pattern is worth adopting as your default, even for a single simple chart, over the older `plt.plot(...)` shortcut — `fig` is the overall canvas, `ax` is the actual set of axes you draw on, and having `ax` explicitly means you can add more series, annotations, or a second panel later without restructuring your code. Since pandas Series and DataFrames have a built-in `.plot()` method that wraps matplotlib, you'll often write the even shorter `prices.plot(ax=ax, title="Price History")` — same result, less boilerplate, and it automatically uses the index as the x-axis.

The chart type you'll draw constantly is a **line chart of an equity curve** — this is the single most important visualization in all of quant finance, because it tells you at a glance whether a strategy's returns compound smoothly or lurch through violent drawdowns that a Sharpe ratio alone would hide:

```python
returns = prices.pct_change().fillna(0)
equity_curve = 100 * (1 + returns).cumprod()

fig, ax = plt.subplots(figsize=(9, 4))
equity_curve.plot(ax=ax, title="Equity Curve (Base 100)")
ax.set_ylabel("Portfolio Value")
plt.show()
```

Right behind the equity curve in importance is the **drawdown chart** — plotting how far below the running peak you are at every point, usually as a filled area so the eye immediately registers depth and duration of pain:

```python
running_max = equity_curve.cummax()
drawdown = equity_curve / running_max - 1

fig, ax = plt.subplots(figsize=(9, 3))
ax.fill_between(drawdown.index, drawdown.values, 0, color="crimson", alpha=0.4)
ax.set_title("Drawdown")
ax.set_ylabel("Drawdown (%)")
plt.show()
```

`ax.fill_between` shades the area between the drawdown line and zero — far more visually informative than a plain line for something you want to read as "depth of damage," since your eye reads filled area more naturally than a thin line's distance from an axis.

For distributions — like the shape of a strategy's daily returns, which matters enormously for understanding tail risk — use a **histogram**:

```python
fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(returns, bins=30, edgecolor="black")
ax.set_title("Distribution of Daily Returns")
ax.set_xlabel("Daily Return")
ax.set_ylabel("Frequency")
plt.show()
```

The `bins` parameter controls granularity — too few bins hides structure, too many makes the shape noisy and hard to read; 20-50 bins is a reasonable starting range for a few years of daily data.

When comparing two assets or a strategy against a benchmark, put multiple lines on the same axes with a legend:

```python
fig, ax = plt.subplots(figsize=(9, 4))
strategy_curve.plot(ax=ax, label="Strategy")
benchmark_curve.plot(ax=ax, label="Benchmark")
ax.legend()
ax.set_title("Strategy vs. Benchmark")
plt.show()
```

Always include a legend the moment you have more than one series on a chart — an unlabeled multi-line chart is close to useless to anyone but the person who just made it.

A subplot grid lets you put several related charts together — for instance, equity curve on top and drawdown underneath, sharing the same x-axis so a reader can visually line up a drawdown period with what the equity curve was doing at that exact time:

```python
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
equity_curve.plot(ax=ax1, title="Equity Curve")
ax2.fill_between(drawdown.index, drawdown.values, 0, color="crimson", alpha=0.4)
ax2.set_title("Drawdown")
plt.tight_layout()
plt.show()
```

`sharex=True` locks the two panels' x-axes together — zoom or pan one and the other follows, which is exactly the behavior you want when the two charts describe the same timeline. `plt.tight_layout()` is a small habit worth always including at the end of a multi-panel figure — it automatically fixes overlapping titles and labels that would otherwise get clipped.

A last practical note, specific to working in this kind of notebook/browser environment: avoid anything that needs a native GUI window or file-system popups — stick to `plt.show()` (or simply letting the figure render inline) and, if you ever need to save a chart, `fig.savefig("chart.png")` writes directly to a file rather than opening an interactive window. Everything in this lesson runs cleanly in a sandboxed Python environment with no native OS dependencies.

The discipline to build here: for any nontrivial piece of analysis, plot before you conclude. A weird-looking Sharpe ratio, an unexpectedly flat correlation, a suspicious mean return — nine times out of ten, plotting the underlying series immediately shows you why, whether that's a bad data point, a regime shift, or a real and interesting result.

## Examples

**Example 1 — equity curve with a drawdown panel underneath**

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(7)
dates = pd.date_range("2023-01-02", periods=250, freq="B")
returns = pd.Series(np.random.normal(0.0006, 0.011, len(dates)), index=dates)
equity = 100 * (1 + returns).cumprod()
drawdown = equity / equity.cummax() - 1

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
equity.plot(ax=ax1, title="Simulated Strategy Equity Curve", color="steelblue")
ax2.fill_between(drawdown.index, drawdown.values, 0, color="crimson", alpha=0.4)
ax2.set_title("Drawdown")
plt.tight_layout()
plt.show()
```
*Why this matters on a desk:* this exact two-panel layout is the standard first chart in any strategy tearsheet — it's usually the first thing a PM asks to see before reading a single number.

**Example 2 — return histogram to eyeball tail risk**

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(3)
returns = pd.Series(np.random.normal(0.0004, 0.014, 500))

fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(returns, bins=40, color="teal", edgecolor="black", alpha=0.8)
ax.axvline(returns.mean(), color="black", linestyle="--", label=f"Mean: {returns.mean():.3%}")
ax.legend()
ax.set_title("Daily Return Distribution")
plt.show()
```
*Why this matters on a desk:* overlaying a vertical line at the mean with `ax.axvline` gives an instant visual reference point for whether the distribution looks symmetric or skewed around it.

**Example 3 — comparing strategy vs. benchmark equity curves**

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1)
dates = pd.date_range("2023-01-02", periods=200, freq="B")
strat_returns = pd.Series(np.random.normal(0.0008, 0.010, len(dates)), index=dates)
bench_returns = pd.Series(np.random.normal(0.0004, 0.009, len(dates)), index=dates)

strat_curve = 100 * (1 + strat_returns).cumprod()
bench_curve = 100 * (1 + bench_returns).cumprod()

fig, ax = plt.subplots(figsize=(9, 4))
strat_curve.plot(ax=ax, label="Strategy")
bench_curve.plot(ax=ax, label="Benchmark")
ax.legend()
ax.set_title("Strategy vs. Benchmark (Base 100)")
plt.show()
```
*Why this matters on a desk:* a strategy's raw equity curve means little without a benchmark on the same chart — this is how you visually communicate whether you're actually adding value over just holding the index.

## Problems

**Problem 1.** Given a Series `prices` of 100 business days of simulated prices (build it with `np.random.seed(42)` and `prices = pd.Series(100 * (1 + pd.Series(np.random.normal(0.0005, 0.01, 100))).cumprod())`), plot the price series as a line chart with a title, x-axis label, and y-axis label.

**Problem 2.** Using the same `prices` from Problem 1, compute daily returns, build the equity curve (base 100), and plot it. Add a horizontal reference line at 100 using `ax.axhline(100, color="gray", linestyle="--")` so the reader can see at a glance whether the strategy is above or below its starting value at any point.

**Problem 3.** Using the returns from Problem 2, compute the drawdown series and plot it as a filled area chart (using `ax.fill_between`) with the title "Drawdown".

**Problem 4.** Build two simulated return series representing "Strategy A" and "Strategy B" (different `np.random.seed` values and different mean/std), turn both into equity curves, and plot them together on one chart with a legend so they can be compared directly.

**Problem 5.** Using the returns from Problem 1, plot a histogram of the daily returns with 25 bins, and add a vertical dashed line at zero using `ax.axvline(0, color="black", linestyle="--")` so a viewer can see at a glance what fraction of the distribution sits on each side of breakeven.

**Problem 6.** Combine an equity curve and its drawdown into a single two-panel figure (equity on top, drawdown below) sharing the x-axis, using the `prices` series from Problem 1. Make sure to call `plt.tight_layout()` before showing the figure.

## Solutions

**Solution 1.**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(42)
prices = pd.Series(100 * (1 + pd.Series(np.random.normal(0.0005, 0.01, 100))).cumprod())

fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(prices.index, prices.values, color="steelblue")
ax.set_title("Simulated Price Series")
ax.set_xlabel("Trading Day")
ax.set_ylabel("Price ($)")
plt.show()
```
A straightforward `ax.plot` call using the Series' own integer index as the x-axis, since we didn't attach real dates here — the pattern is identical when the index is a `DatetimeIndex`.

**Solution 2.**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(42)
prices = pd.Series(100 * (1 + pd.Series(np.random.normal(0.0005, 0.01, 100))).cumprod())
returns = prices.pct_change().fillna(0)
equity_curve = 100 * (1 + returns).cumprod()

fig, ax = plt.subplots(figsize=(9, 4))
equity_curve.plot(ax=ax, title="Equity Curve (Base 100)", color="darkgreen")
ax.axhline(100, color="gray", linestyle="--")
ax.set_ylabel("Portfolio Value")
plt.show()
```
`.fillna(0)` on the first return (which is `NaN` from `.pct_change()`) treats "no prior data" as "no move yet," which is the correct convention when the base value of an equity curve should start exactly at 100.

**Solution 3.**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(42)
prices = pd.Series(100 * (1 + pd.Series(np.random.normal(0.0005, 0.01, 100))).cumprod())
returns = prices.pct_change().fillna(0)
equity_curve = 100 * (1 + returns).cumprod()
drawdown = equity_curve / equity_curve.cummax() - 1

fig, ax = plt.subplots(figsize=(9, 3))
ax.fill_between(drawdown.index, drawdown.values, 0, color="crimson", alpha=0.4)
ax.set_title("Drawdown")
ax.set_ylabel("Drawdown")
plt.show()
```
`.cummax()` gives the running peak at every point, and dividing the current level by that peak (minus 1) gives the standard drawdown definition — filled visually so the depth of each dip is immediately readable.

**Solution 4.**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(10)
returns_a = pd.Series(np.random.normal(0.0007, 0.009, 150))
np.random.seed(20)
returns_b = pd.Series(np.random.normal(0.0003, 0.015, 150))

curve_a = 100 * (1 + returns_a).cumprod()
curve_b = 100 * (1 + returns_b).cumprod()

fig, ax = plt.subplots(figsize=(9, 4))
curve_a.plot(ax=ax, label="Strategy A")
curve_b.plot(ax=ax, label="Strategy B")
ax.legend()
ax.set_title("Strategy A vs. Strategy B")
plt.show()
```
Using two separate `np.random.seed` calls before generating each series keeps the comparison reproducible while giving the two strategies genuinely different (and independently regenerable) random paths.

**Solution 5.**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(42)
prices = pd.Series(100 * (1 + pd.Series(np.random.normal(0.0005, 0.01, 100))).cumprod())
returns = prices.pct_change().dropna()

fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(returns, bins=25, color="slateblue", edgecolor="black")
ax.axvline(0, color="black", linestyle="--")
ax.set_title("Daily Return Distribution")
plt.show()
```
We use `.dropna()` rather than `.fillna(0)` here because injecting a fake zero return into a histogram would distort the shape of the distribution with an artificial spike at zero — dropping the single missing first value is the correct choice for this particular chart.

**Solution 6.**
```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(42)
prices = pd.Series(100 * (1 + pd.Series(np.random.normal(0.0005, 0.01, 100))).cumprod())
returns = prices.pct_change().fillna(0)
equity_curve = 100 * (1 + returns).cumprod()
drawdown = equity_curve / equity_curve.cummax() - 1

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
equity_curve.plot(ax=ax1, title="Equity Curve", color="darkgreen")
ax2.fill_between(drawdown.index, drawdown.values, 0, color="crimson", alpha=0.4)
ax2.set_title("Drawdown")
plt.tight_layout()
plt.show()
```
`sharex=True` ties the two panels' x-axes together and `plt.tight_layout()` prevents the top panel's title from crowding the bottom panel — this combined view is the standard "tearsheet" shape you'll reuse for essentially every strategy evaluation from here forward.
