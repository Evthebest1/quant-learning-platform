---
title: "Plotting and Visualizing Financial Data"
order: 6
est_minutes: 25
---

## Theory

**Why plotting isn't optional.** A number in a table is a claim. A chart is evidence. Tell a PM "the strategy's drawdown was manageable" and they'll trust the equity curve before they trust your sentence. For a lot of quant work, plotting isn't decoration layered on top of the analysis — it *is* the analysis, because the human eye catches regime changes, outliers, and structural breaks that summary statistics can hide completely. (This is the entire lesson behind Anscombe's quartet: four datasets with identical means, variances, and correlations that look nothing alike once plotted.)

**The tool, and the pattern to adopt from day one.** We'll use matplotlib, the standard Python plotting library, which pandas builds directly on top of. Before looking at the "shortcut" version, learn the explicit version, because it's what the shortcut is secretly doing for you:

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

Two objects come out of `plt.subplots()`, and it's worth knowing what each one is: `fig` is the overall canvas — the whole figure, potentially holding several charts — and `ax` is one actual set of axes you draw onto. Why bother with two objects for a single simple chart? Because having `ax` explicitly means that later, when you want to add a second line, an annotation, or a second panel, you're extending code you already have rather than restructuring it from scratch. Adopt this `fig, ax = plt.subplots()` pattern as your default from the start, even for the simplest chart.

Since pandas Series and DataFrames have a built-in `.plot()` method that wraps matplotlib for you, you'll often write the shorter form instead:

```python
prices.plot(ax=ax, title="Price History")
```

Same result, less boilerplate — and it automatically uses the Series' index (your dates) as the x-axis, which is exactly what you want for time series.

**The single most important chart in quant finance: the equity curve.** An equity curve just plots a portfolio's value over time, and it's the chart you'll draw constantly, because it shows at a glance whether a strategy's returns compound smoothly or lurch through violent drawdowns — something a single Sharpe ratio number can hide entirely.

```python
returns = prices.pct_change().fillna(0)
equity_curve = 100 * (1 + returns).cumprod()

fig, ax = plt.subplots(figsize=(9, 4))
equity_curve.plot(ax=ax, title="Equity Curve (Base 100)")
ax.set_ylabel("Portfolio Value")
plt.show()
```

**Right behind it in importance: the drawdown chart.** A drawdown is how far below the running peak the equity curve currently sits. Plotting it as a *filled* area, rather than a plain line, matters for a specific reason: your eye reads a shaded region's depth and duration far more naturally than it reads a thin line's distance from an axis, and depth-and-duration-of-pain is exactly what a drawdown chart needs to communicate instantly.

```python
running_max = equity_curve.cummax()
drawdown = equity_curve / running_max - 1

fig, ax = plt.subplots(figsize=(9, 3))
ax.fill_between(drawdown.index, drawdown.values, 0, color="crimson", alpha=0.4)
ax.set_title("Drawdown")
ax.set_ylabel("Drawdown (%)")
plt.show()
```

`ax.fill_between` shades the area between the drawdown line and zero — that's the mechanism behind the visual effect just described. Stacked together, equity curve on top and drawdown below, this is the target output (built with `plt.subplots(2, 1, ...)`, covered a little further down):

![Two-panel tearsheet: a simulated equity curve on top swinging between about 95 and 115, with the corresponding drawdown filled in red below, bottoming near -15% around day 150](/diagrams/stage-1/python-for-quants/06-equity-curve-drawdown.svg)

**Histograms: seeing the shape of a distribution, not just its average.** A mean return tells you the center of a distribution; it tells you nothing about the shape around that center — and shape is exactly what matters for tail risk. A **histogram** groups values into buckets ("bins") and shows how many observations fall into each one, which is how you see that shape directly:

```python
fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(returns, bins=30, edgecolor="black")
ax.set_title("Distribution of Daily Returns")
ax.set_xlabel("Daily Return")
ax.set_ylabel("Frequency")
plt.show()
```

![A histogram of 500 simulated daily returns, roughly bell-shaped and centered near a dashed mean line at 0.048%](/diagrams/stage-1/python-for-quants/06-return-histogram.svg)

The `bins` parameter controls how many buckets you split the data into, and it's a genuine tradeoff: too few bins hides real structure by lumping too much together, too many makes the shape noisy and hard to read because each bin has too few observations to be meaningful. For a few years of daily data, 20-50 bins is a reasonable starting range.

**Comparing series: multiple lines need a legend.** When you're comparing a strategy against a benchmark, or two strategies against each other, put both lines on the same axes:

```python
fig, ax = plt.subplots(figsize=(9, 4))
strategy_curve.plot(ax=ax, label="Strategy")
benchmark_curve.plot(ax=ax, label="Benchmark")
ax.legend()
ax.set_title("Strategy vs. Benchmark")
plt.show()
```

The `label=` argument on each `.plot()` call and the single `ax.legend()` at the end work together: `label` names each series, and `legend()` actually draws the little labeled key on the chart. Skip either one and you have an unlabeled multi-line chart — which is close to useless to anyone but the person who just made it, since there's no way to tell which line is which. Always add a legend the moment a chart has more than one series.

**Stacking related charts: subplot grids.** Sometimes you want two charts read together — equity curve on top, drawdown directly below, so a reader can visually line up a drawdown period with exactly what the equity curve was doing at that same moment. `plt.subplots()` can create a grid of multiple panels instead of just one:

```python
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
equity_curve.plot(ax=ax1, title="Equity Curve")
ax2.fill_between(drawdown.index, drawdown.values, 0, color="crimson", alpha=0.4)
ax2.set_title("Drawdown")
plt.tight_layout()
plt.show()
```

Two details worth understanding rather than copying blindly. `sharex=True` locks the two panels' x-axes together, so zooming or panning one moves the other in sync — exactly the behavior you want when both charts describe the same timeline. `plt.tight_layout()`, called once at the end, automatically fixes titles and axis labels that would otherwise overlap or get clipped between the two panels; it's a small habit worth including on every multi-panel figure you build.

**A note on the environment you're working in.** In this notebook/browser-based environment, avoid anything that expects a native GUI window or file-system popup — stick to `plt.show()` (or simply letting the figure render inline), and if you ever need to save a chart, `fig.savefig("chart.png")` writes it directly to a file rather than opening an interactive window. Everything in this lesson runs cleanly with no native OS dependencies.

**The discipline to build.** For any nontrivial piece of analysis, plot before you conclude. A weird-looking Sharpe ratio, an unexpectedly flat correlation, a suspicious mean return — nine times out of ten, plotting the underlying series immediately shows you why: a bad data point, a regime shift, or occasionally, a real and interesting result you'd have talked yourself out of trusting.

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
