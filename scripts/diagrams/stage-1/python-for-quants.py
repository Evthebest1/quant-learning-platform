import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch

MOD = "stage-1/python-for-quants"


# ---------------------------------------------------------------------------
# 03: axis=0 vs axis=1 aggregation on a 2D array (the lesson's own 3x3 example)
# ---------------------------------------------------------------------------
def diagram_03_axis():
    data = np.array([
        [0.010, -0.020, 0.005],
        [0.020, 0.010, -0.010],
        [-0.010, 0.030, 0.020],
    ])
    row_labels = ["Day 1", "Day 2", "Day 3"]
    col_labels = ["AAPL", "MSFT", "NVDA"]

    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    ax.set_xlim(-1.3, 3.7)
    ax.set_ylim(-4.0, 1.3)
    ax.axis("off")
    ax.grid(False)

    cell_w, cell_h = 1.0, 0.9
    for r in range(3):
        for c in range(3):
            x, y = c * cell_w, -r * cell_h
            box = FancyBboxPatch((x, y - cell_h * 0.4), cell_w * 0.85, cell_h * 0.75,
                                  boxstyle="round,pad=0.02", linewidth=0,
                                  facecolor=COLORS["grid"])
            ax.add_patch(box)
            ax.text(x + cell_w * 0.42, y, f"{data[r, c]:+.3f}", ha="center", va="center",
                    fontsize=9, color=COLORS["fg"])
        ax.text(-0.55, -r * cell_h, row_labels[r], ha="left", va="center",
                fontsize=9, color=COLORS["muted"])
    for c in range(3):
        ax.text(c * cell_w + cell_w * 0.42, 0.75, col_labels[c], ha="center", va="center",
                fontsize=9, color=COLORS["muted"])

    # axis=0: arrow pointing down, collapsing each column
    ax.annotate("", xy=(1.27, -3.3), xytext=(1.27, -1.6),
                arrowprops=dict(arrowstyle="-|>", color=COLORS["blue"], lw=2))
    ax.text(1.27, -3.7, "axis=0: down each column\n→ mean per ticker", ha="center", va="top",
            fontsize=9, color=COLORS["blue"])

    # axis=1: arrow pointing right, collapsing each row
    ax.annotate("", xy=(3.35, -0.9), xytext=(2.95, -0.9),
                arrowprops=dict(arrowstyle="-|>", color=COLORS["accent"], lw=2))
    ax.text(3.4, -0.9, "axis=1:\nacross\neach row\n→ mean\nper day", ha="left", va="center",
            fontsize=9, color=COLORS["accent"])

    fig.suptitle("Which way does .mean(axis=...) collapse the grid?", fontsize=10.5, color=COLORS["fg"])
    save(fig, f"{MOD}/03-axis-aggregation")


# ---------------------------------------------------------------------------
# 04a: rolling window mechanics (the lesson's own 8-day closes, window=3)
# ---------------------------------------------------------------------------
def diagram_04a_rolling_window():
    closes = np.array([88.2, 89.1, 87.5, 90.0, 91.2, 90.8, 92.5, 93.1])
    days = np.arange(1, len(closes) + 1)
    ma3 = np.full(len(closes), np.nan)
    for i in range(2, len(closes)):
        ma3[i] = closes[i - 2:i + 1].mean()

    fig, ax = plt.subplots()
    ax.plot(days, closes, color=COLORS["accent"], marker="o", markersize=4, label="close")
    ax.plot(days, ma3, color=COLORS["blue"], marker="o", markersize=4, label="rolling mean (window=3)")

    # shade the first input window (days 1-3) that feeds the first output point
    ax.axvspan(0.85, 3.15, color=COLORS["grid"], alpha=0.9, zorder=0)
    ax.annotate("first 3 values\nfeed this output",
                xy=(3, ma3[2]), xytext=(4.6, 89.0),
                fontsize=8.5, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("no output yet\n(not enough history)", xy=(1.5, closes[1] + 0.3), xytext=(1.0, 93.2),
                fontsize=8.5, color=COLORS["muted"],
                arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=0.8))

    ax.set_xlabel("Trading day")
    ax.set_ylabel("Price")
    ax.set_title("A rolling window slides one step at a time")
    ax.legend(fontsize=8, loc="lower right")
    save(fig, f"{MOD}/04-rolling-window-mechanics")


# ---------------------------------------------------------------------------
# 04b: resample("W") collapsing daily rows into weekly open/close/high
# ---------------------------------------------------------------------------
def diagram_04b_resample():
    week1 = np.array([100.0, 101.2, 99.8, 102.5, 101.0])
    week2 = np.array([103.4, 104.8, 102.1, 105.6, 104.2])
    closes = np.concatenate([week1, week2])
    days = np.arange(1, 11)

    fig, ax = plt.subplots()
    ax.plot(days, closes, color=COLORS["accent"], marker="o", markersize=4, zorder=3)
    ax.axvspan(0.6, 5.4, color=COLORS["grid"], alpha=0.6, zorder=0)
    ax.axvspan(5.6, 10.4, color=COLORS["bg"], alpha=0.0, zorder=0)
    ax.axvline(5.5, color=COLORS["muted"], linewidth=1, linestyle="--")

    for wk_days, wk_closes, offset in [(days[:5], week1, 0), (days[5:], week2, 5)]:
        o, c, h = wk_closes[0], wk_closes[-1], wk_closes.max()
        h_idx = wk_closes.argmax()
        ax.plot(wk_days[0], o, marker="^", color=COLORS["blue"], markersize=8, zorder=4)
        ax.plot(wk_days[-1], c, marker="v", color=COLORS["blue"], markersize=8, zorder=4)
        ax.annotate(f"high {h:.1f}", xy=(wk_days[h_idx], h), xytext=(0, 10),
                    textcoords="offset points", ha="center", fontsize=8, color=COLORS["fg"])

    ax.margins(y=0.18)
    ax.text(3, 98.3, "week 1", ha="center", fontsize=8.5, color=COLORS["muted"])
    ax.text(8, 98.3, "week 2", ha="center", fontsize=8.5, color=COLORS["muted"])
    ax.plot([], [], marker="^", color=COLORS["blue"], linestyle="none", markersize=8, label="open (first)")
    ax.plot([], [], marker="v", color=COLORS["blue"], linestyle="none", markersize=8, label="close (last)")

    ax.set_xlabel("Trading day")
    ax.set_ylabel("Close price")
    ax.set_title('resample("W") folds 5 daily rows into one weekly bar')
    ax.legend(fontsize=8, loc="lower right")
    save(fig, f"{MOD}/04-weekly-resample")


# ---------------------------------------------------------------------------
# 05: forward-fill vs interpolate on the same gappy series (Example 1's data)
# ---------------------------------------------------------------------------
def diagram_05_nan_fill():
    raw = np.array([50.0, np.nan, 50.8, np.nan, np.nan, 52.1, 52.5])
    days = np.arange(1, len(raw) + 1)

    # manual ffill
    ffilled = raw.copy()
    last = ffilled[0]
    for i in range(len(ffilled)):
        if np.isnan(ffilled[i]):
            ffilled[i] = last
        else:
            last = ffilled[i]

    # manual linear interpolation
    interp = raw.copy()
    known_idx = np.where(~np.isnan(raw))[0]
    interp = np.interp(np.arange(len(raw)), known_idx, raw[known_idx])

    fig, ax = plt.subplots()
    ax.step(days, ffilled, where="post", color=COLORS["accent"], marker="o", markersize=4,
            label="forward-fill (flat steps)")
    ax.plot(days, interp, color=COLORS["blue"], marker="o", markersize=4, linestyle="--",
            label="interpolate (straight lines)")
    known_mask = ~np.isnan(raw)
    ax.plot(days[known_mask], raw[known_mask], color=COLORS["fg"], marker="o", markersize=6,
            linestyle="none", label="known prices", zorder=5)

    ax.text(1.1, 52.35, "same gap,\ndifferent shape", fontsize=8.5, color=COLORS["fg"], va="top")

    ax.set_xlabel("Trading day")
    ax.set_ylabel("Price")
    ax.set_title("Filling the same gaps two different ways")
    ax.legend(fontsize=8, loc="lower right")
    save(fig, f"{MOD}/05-nan-fill-strategies")


# ---------------------------------------------------------------------------
# 06a: equity curve + drawdown, two panels (Theory/Example 1's own simulation)
# ---------------------------------------------------------------------------
def diagram_06a_equity_drawdown():
    np.random.seed(7)
    dates = np.arange(250)
    returns = np.random.normal(0.0006, 0.011, len(dates))
    equity = 100 * np.cumprod(1 + returns)
    drawdown = equity / np.maximum.accumulate(equity) - 1

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 5.2), sharex=True)
    ax1.plot(dates, equity, color=COLORS["accent"])
    ax1.set_title("Equity curve", fontsize=10)
    ax1.set_ylabel("Portfolio value")

    ax2.fill_between(dates, drawdown, 0, color=COLORS["red"], alpha=0.4)
    ax2.set_title("Drawdown", fontsize=10)
    ax2.set_ylabel("Drawdown")
    ax2.set_xlabel("Trading day")

    fig.suptitle("The standard two-panel tearsheet view", fontsize=11, color=COLORS["fg"])
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    save(fig, f"{MOD}/06-equity-curve-drawdown")


# ---------------------------------------------------------------------------
# 06b: return histogram with mean line (Example 2's own simulation)
# ---------------------------------------------------------------------------
def diagram_06b_histogram():
    np.random.seed(3)
    returns = np.random.normal(0.0004, 0.014, 500)

    fig, ax = plt.subplots()
    ax.hist(returns, bins=40, color=COLORS["accent"], edgecolor=COLORS["bg"], alpha=0.9)
    ax.axvline(returns.mean(), color=COLORS["fg"], linestyle="--", linewidth=1.5,
               label=f"mean: {returns.mean():.3%}")
    ax.set_xlabel("Daily return")
    ax.set_ylabel("Frequency")
    ax.set_title("A histogram shows shape, not just the average")
    ax.legend(fontsize=8)
    save(fig, f"{MOD}/06-return-histogram")


# ---------------------------------------------------------------------------
# 08a: Monte Carlo fan chart (Example 1's own simulation parameters)
# ---------------------------------------------------------------------------
def diagram_08a_fan_chart():
    rng = np.random.default_rng(seed=1)
    n_sims, n_days = 10000, 252
    returns = rng.normal(0.0004, 0.011, size=(n_sims, n_days))
    equity_paths = 100 * np.cumprod(1 + returns, axis=1)

    days = np.arange(n_days)
    p5 = np.percentile(equity_paths, 5, axis=0)
    p50 = np.percentile(equity_paths, 50, axis=0)
    p95 = np.percentile(equity_paths, 95, axis=0)

    fig, ax = plt.subplots()
    for path in equity_paths[:30]:
        ax.plot(days, path, color=COLORS["muted"], alpha=0.25, linewidth=0.7)
    ax.fill_between(days, p5, p95, color=COLORS["blue"], alpha=0.2, linewidth=0)
    ax.plot(days, p50, color=COLORS["accent"], linewidth=2, label="median path")
    ax.plot(days, p95, color=COLORS["blue"], linewidth=1, linestyle="--", label="5th–95th pct band")
    ax.plot(days, p5, color=COLORS["blue"], linewidth=1, linestyle="--")

    ax.set_xlabel("Trading day")
    ax.set_ylabel("Portfolio value")
    ax.set_title("10,000 simulated one-year paths, 30 shown")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/08-monte-carlo-fan-chart")


# ---------------------------------------------------------------------------
# 08b: distribution of ending values with percentiles marked (same simulation)
# ---------------------------------------------------------------------------
def diagram_08b_ending_distribution():
    rng = np.random.default_rng(seed=1)
    n_sims, n_days = 10000, 252
    returns = rng.normal(0.0004, 0.011, size=(n_sims, n_days))
    ending_values = 100 * np.cumprod(1 + returns, axis=1)[:, -1]
    p5, p50, p95 = np.percentile(ending_values, [5, 50, 95])

    fig, ax = plt.subplots()
    ax.hist(ending_values, bins=50, color=COLORS["accent"], edgecolor=COLORS["bg"], alpha=0.9)
    for val, label in [(p5, "5th"), (p50, "median"), (p95, "95th")]:
        ax.axvline(val, color=COLORS["fg"], linestyle="--", linewidth=1)
    ax.annotate(f"5th pct\n{p5:.0f}", xy=(p5, ax.get_ylim()[1] * 0.85), fontsize=8, ha="center", color=COLORS["fg"])
    ax.annotate(f"median\n{p50:.0f}", xy=(p50, ax.get_ylim()[1] * 0.95), fontsize=8, ha="center", color=COLORS["fg"])
    ax.annotate(f"95th pct\n{p95:.0f}", xy=(p95, ax.get_ylim()[1] * 0.85), fontsize=8, ha="center", color=COLORS["fg"])

    ax.set_xlabel("Ending portfolio value")
    ax.set_ylabel("Frequency")
    ax.set_title("The full outcome distribution, not just one number")
    save(fig, f"{MOD}/08-ending-value-distribution")


# ---------------------------------------------------------------------------
# 09: loop vs. vectorized runtime, log scale (Example 1's own timeit numbers)
# ---------------------------------------------------------------------------
def diagram_09_runtime():
    labels = ["Python loop", "pandas .rolling()"]
    times = [1.842, 0.004]

    fig, ax = plt.subplots()
    bars = ax.bar(labels, times, color=[COLORS["accent"], COLORS["blue"]], width=0.5)
    ax.set_yscale("log")
    ax.set_ylabel("Seconds (log scale)")
    ax.set_title("460x speedup: rolling std on 5,000 prices")
    for bar, t in zip(bars, times):
        ax.annotate(f"{t:.3f}s", xy=(bar.get_x() + bar.get_width() / 2, t), xytext=(0, 4),
                    textcoords="offset points", ha="center", fontsize=9, color=COLORS["fg"])
    save(fig, f"{MOD}/09-loop-vs-vectorized-runtime")


if __name__ == "__main__":
    diagram_03_axis()
    diagram_04a_rolling_window()
    diagram_04b_resample()
    diagram_05_nan_fill()
    diagram_06a_equity_drawdown()
    diagram_06b_histogram()
    diagram_08a_fan_chart()
    diagram_08b_ending_distribution()
    diagram_09_runtime()
