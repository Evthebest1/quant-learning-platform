import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
import pandas as pd
from matplotlib.patches import FancyBboxPatch

MOD = "stage-5/financial-data-engineering"


def box(ax, x, y, w, h, text, fc=None, fontsize=10, ec=None, color=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc or COLORS["grid"]))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=color or COLORS["fg"])


def arrow(ax, xy, xytext, color=None, lw=1.6):
    ax.annotate("", xy=xy, xytext=xytext, arrowprops=dict(arrowstyle="->", color=color or COLORS["accent"], lw=lw))


def concept_axes(figsize=(6.4, 3.6), xlim=(0, 10), ylim=(0, 5)):
    fig, ax = plt.subplots(figsize=figsize)
    ax.axis("off"); ax.grid(False); ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    return fig, ax


# ---------------------------------------------------------------------------
# 01: quotes (bid/ask steps) and trades on one timeline — Example 1
# ---------------------------------------------------------------------------
def d01_quotes_trades():
    qt = [0.10, 0.45, 1.20, 2.05]
    bid = [100.00, 100.01, 100.02, 100.01]
    ask = [100.02, 100.03, 100.03, 100.04]
    tt = [0.30, 0.90, 1.50, 2.40]
    tp = [100.02, 100.01, 100.03, 100.04]
    ts = [200, 500, 100, 300]
    end = 2.6
    fig, ax = plt.subplots()
    ax.step(qt + [end], ask + [ask[-1]], where="post", color=COLORS["accent"], label="Ask")
    ax.step(qt + [end], bid + [bid[-1]], where="post", color=COLORS["blue"], label="Bid")
    ax.scatter(tt, tp, s=[s / 2.2 for s in ts], color=COLORS["fg"], zorder=3, label="Trade (size = dot)")
    for t, p, s in zip(tt, tp, ts):
        ax.annotate(f"{s}", xy=(t, p), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=9)
    ax.annotate("500 shares at the bid:\na seller crossed the spread", xy=(0.90, 100.01), xytext=(1.25, 99.995),
                fontsize=9, arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=0.9))
    ax.set_xlim(0, end); ax.set_ylim(99.99, 100.055)
    ax.yaxis.set_major_formatter(plt.FormatStrFormatter("%.2f"))
    ax.set_xlabel("Seconds after 09:30:00")
    ax.set_ylabel("Price")
    ax.set_title("Tick data: bid/ask quotes and trades in 2.5 seconds")
    ax.legend(fontsize=9, loc="upper left")
    save(fig, f"{MOD}/01-quotes-and-trades")


# ---------------------------------------------------------------------------
# 02a: U-shaped activity — trades per 5-min bar (Example 1 simulation)
# ---------------------------------------------------------------------------
def d02_u_shape():
    rng = np.random.default_rng(7)
    minutes = np.arange(390)
    intensity = 20 + 180 * np.exp(-minutes / 30) + 180 * np.exp(-(389 - minutes) / 30)
    counts = rng.poisson(intensity)
    times = np.concatenate([m * 60 + np.sort(rng.uniform(0, 60, c)) for m, c in zip(minutes, counts)])
    per_bar = np.bincount((times // 300).astype(int), minlength=78)[:78]
    assert per_bar[0] == 957 and per_bar[39] == 104 and per_bar[-1] == 911, per_bar[[0, 39, -1]]
    fig, ax = plt.subplots()
    x = np.arange(78)
    ax.bar(x, per_bar, width=0.85, color=COLORS["accent"])
    for i, lab in [(0, "09:30"), (39, "12:45"), (77, "15:55")]:
        ax.annotate(f"{per_bar[i]}", xy=(i, per_bar[i]), xytext=(0, 3), textcoords="offset points",
                    ha="center", fontsize=9.5)
    ax.set_xticks([0, 18, 36, 54, 72])
    ax.set_xticklabels(["09:30", "11:00", "12:30", "14:00", "15:30"])
    ax.set_xlabel("5-minute bar start")
    ax.set_ylabel("Trades in bar")
    ax.set_ylim(0, 1080)
    ax.set_title("Same clock length, ~9x more trades at the open than midday")
    save(fig, f"{MOD}/02-trades-per-time-bar")


# ---------------------------------------------------------------------------
# 02b: floor of cumulative notional → dollar bar ids (Example 3)
# ---------------------------------------------------------------------------
def d02_dollar_bar_ids():
    notional = [1.2, 0.5, 2.0, 0.9, 1.6]
    cum = np.cumsum(notional)
    ids = (cum // 2).astype(int)
    fig, ax = plt.subplots()
    x = np.arange(1, 6)
    ax.set_axisbelow(True); ax.grid(axis="x", visible=False)
    colors = [COLORS["accent"], COLORS["blue"]]
    for i, (xi, c, b) in enumerate(zip(x, cum, ids)):
        ax.bar(xi, notional[i], bottom=c - notional[i], width=0.55, color=colors[b % 2])
        ax.annotate(f"bar {b}", xy=(xi, c), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=9.5)
    for k in range(1, 4):
        ax.axhline(2 * k, color=COLORS["muted"], lw=1, ls="--")
        ax.text(0.45, 2 * k + 0.08, f"{2 * k}", fontsize=9, color=COLORS["muted"])
    ax.set_xticks(x); ax.set_xticklabels([f"trade {i}\n{n}" for i, n in zip(x, notional)])
    ax.set_xlim(0.3, 5.7); ax.set_ylim(0, 7)
    ax.set_ylabel("Cumulative notional (millions)")
    ax.set_title("Dollar bars: a new bar each time the total crosses a multiple of V = 2", fontsize=10)
    save(fig, f"{MOD}/02-dollar-bar-ids")


# ---------------------------------------------------------------------------
# 03: raw vs back-adjusted closes (Example 1)
# ---------------------------------------------------------------------------
def d03_raw_vs_adjusted():
    close = np.array([200.0, 204.0, 103.0, 104.0, 102.5, 104.0])
    split = np.array([1, 1, 2, 1, 1, 1])
    div = np.array([0, 0, 0, 0, 1.5, 0])
    prev = np.r_[np.nan, close[:-1]]
    event = (1 / split) * np.where(np.isnan(prev), 1, 1 - div / np.where(np.isnan(prev), 1, prev))
    factor = np.r_[np.cumprod(event[::-1])[::-1][1:], 1.0]
    adj = close * factor
    assert abs(adj[0] - 98.5577) < 1e-3
    labels = ["Jun 3", "Jun 4", "Jun 5\nsplit ex", "Jun 6", "Jun 7\ndiv ex", "Jun 10"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.6))
    x = np.arange(6)
    ax1.plot(x, close, color=COLORS["red"], marker="o")
    ax1.set_title("Raw close: fake -49.5% day", fontsize=10)
    ax1.set_ylim(90, 215)
    ax2.plot(x, adj, color=COLORS["accent"], marker="o")
    ax2.set_title("Back-adjusted: true returns", fontsize=10)
    ax2.set_ylim(97, 105.5)
    for i in (0, 5):
        ax2.annotate(f"{adj[i]:.2f}", xy=(i, adj[i]), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=9)
    for ax in (ax1, ax2):
        ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8.5, rotation=0)
        for i in (2, 4):
            ax.axvline(i, color=COLORS["muted"], lw=0.9, ls="--")
    ax1.set_ylabel("Price")
    for lab in ax1.get_xticklabels() + ax2.get_xticklabels():
        lab.set_fontsize(8)
    fig.tight_layout()
    save(fig, f"{MOD}/03-raw-vs-adjusted")


# ---------------------------------------------------------------------------
# 04a: period end vs report date — the lookahead window (Example 1)
# ---------------------------------------------------------------------------
def d04_report_lag():
    d = lambda s: pd.Timestamp(s)
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.grid(False)
    ax.axvspan(d("2024-03-31"), d("2024-05-02"), color=COLORS["red"], alpha=0.18)
    ax.text(d("2024-04-16"), 2.55, "wrong join already\n\"knows\" EPS = 1.45", ha="center", fontsize=9.5)
    ax.plot([d("2024-03-31")] * 2, [-0.3, 3.05], color=COLORS["muted"], ls="--", lw=1)
    ax.plot([d("2024-05-02")] * 2, [-0.3, 3.05], color=COLORS["accent"], lw=1.5)
    ax.text(d("2024-03-31"), 3.25, "Q1 period end\n31 Mar", ha="center", fontsize=9.5, color=COLORS["muted"])
    ax.text(d("2024-05-02"), 3.25, "Q1 reported\n2 May", ha="center", fontsize=9.5, color=COLORS["accent"])
    for ds, y in [("2024-03-28", 50.0), ("2024-04-15", 51.0), ("2024-04-30", 49.5), ("2024-05-10", 55.0)]:
        ax.plot(d(ds), 1.2, "o", color=COLORS["fg"], ms=6)
        ax.text(d(ds), 0.75, f"{d(ds):%d %b}\n{y:.1f}", ha="center", va="top", fontsize=9)
    ax.plot([d("2024-03-20"), d("2024-05-18")], [1.2, 1.2], color=COLORS["muted"], lw=1)
    ax.text(d("2024-03-19"), 1.45, "price dates", fontsize=9, color=COLORS["muted"])
    ax.set_ylim(-0.3, 3.9); ax.set_yticks([])
    ax.set_xlim(d("2024-03-18"), d("2024-05-20"))
    ax.set_xticks([])
    ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False)
    ax.set_title("Join on the report date, not the period end", fontsize=10.5)
    save(fig, f"{MOD}/04-period-end-vs-report-date")


# ---------------------------------------------------------------------------
# 04b: security master — one ticker, two companies (Example 2)
# ---------------------------------------------------------------------------
def d04_ticker_reuse():
    d = lambda s: pd.Timestamp(s)
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.grid(False)
    end = d("2025-06-30")
    rows = [(1, "perm 1001", [(d("2019-01-01"), d("2022-06-08"), "FBX", COLORS["accent"]),
                              (d("2022-06-09"), end, "MTX", COLORS["blue"])]),
            (0, "perm 1002", [(d("2023-01-17"), end, "FBX", COLORS["accent"])])]
    for y, name, spans in rows:
        for a, b, tick, c in spans:
            ax.barh(y, (b - a).days, left=a, height=0.5, color=c)
            ax.text(a + (b - a) / 2, y, tick, ha="center", va="center", fontsize=10, color=COLORS["bg"], weight="bold")
    for q, lab in [(d("2021-03-01"), "FBX on 2021-03-01\n→ 1001"), (d("2024-03-01"), "FBX on 2024-03-01\n→ 1002")]:
        ax.axvline(q, color=COLORS["fg"], ls=":", lw=1.2)
        ax.text(q, 1.55, lab, ha="center", fontsize=9)
    ax.set_yticks([1, 0]); ax.set_yticklabels(["perm 1001", "perm 1002"])
    ax.set_ylim(-0.5, 2.1)
    ax.set_xlim(d("2019-01-01"), end)
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.set_title("A ticker is valid for a date range, not forever", fontsize=10.5)
    save(fig, f"{MOD}/04-ticker-reuse")


# ---------------------------------------------------------------------------
# 05a: bad tick vs rolling median, and a stale run (Example 1)
# ---------------------------------------------------------------------------
def d05_bad_tick_stale():
    p = pd.Series([100.0, 100.2, 100.1, 10.03, 100.3, 100.4, 100.4, 100.4, 100.4, 100.4, 100.6])
    med = p.rolling(5, center=True, min_periods=3).median()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.4))
    x = np.arange(1, 12)
    ax1.plot(x, p, color=COLORS["accent"], marker="o", label="Price")
    ax1.plot(x, med, color=COLORS["blue"], ls="--", label="Centred median")
    ax1.scatter([4], [10.03], color=COLORS["red"], s=70, zorder=3)
    ax1.annotate("10.03: 90% off\nthe median", xy=(4, 10.03), xytext=(5.3, 30), fontsize=9,
                 arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=0.9))
    ax1.set_title("Bad tick: jumps and reverses", fontsize=10)
    ax1.legend(fontsize=8.5, loc="center left", bbox_to_anchor=(0.0, 0.62))
    ax1.set_xlabel("Day"); ax1.set_ylabel("Price")
    clean = p.mask(p.index == 3)
    ax2.plot(x, clean, color=COLORS["accent"], marker="o")
    ax2.axvspan(5.7, 10.3, color=COLORS["muted"], alpha=0.2)
    ax2.text(8, 100.52, "100.4 repeated:\nrun of 4 zero changes", ha="center", fontsize=9)
    ax2.set_ylim(99.9, 100.7)
    ax2.set_title("After masking: a stale stretch", fontsize=10)
    ax2.set_xlabel("Day")
    for ax in (ax1, ax2):
        ax.set_xticks(range(1, 12, 2))
    fig.tight_layout()
    save(fig, f"{MOD}/05-bad-tick-and-stale-run")


# ---------------------------------------------------------------------------
# 05b: DST — New York close in London time, March–April 2024 (Example 3)
# ---------------------------------------------------------------------------
def d05_dst():
    days = pd.date_range("2024-02-26", "2024-04-12", freq="B")
    hrs = [pd.Timestamp(f"{dd:%Y-%m-%d} 16:00").tz_localize("America/New_York").tz_convert("Europe/London").hour
           for dd in days]
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    ax.step(days, hrs, where="post", color=COLORS["accent"])
    ax.axvspan(pd.Timestamp("2024-03-10"), pd.Timestamp("2024-03-31"), color=COLORS["red"], alpha=0.15)
    ax.text(pd.Timestamp("2024-03-20 12:00"), 20.45, "US switched 10 Mar,\nUK not until 31 Mar",
            ha="center", fontsize=9.5)
    ax.set_yticks([20, 21]); ax.set_yticklabels(["20:00", "21:00"])
    ax.set_ylim(19.6, 21.4)
    ax.set_ylabel("NY close in London")
    import matplotlib.dates as mdates
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
    ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO, interval=1))
    for lab in ax.get_xticklabels():
        lab.set_fontsize(8.5)
    ax.set_title("The NY close is not always 21:00 London (2024)", fontsize=10.5)
    save(fig, f"{MOD}/05-dst-ny-close-london")


# ---------------------------------------------------------------------------
# 06: row-oriented vs columnar layout, reading only `close`
# ---------------------------------------------------------------------------
def d06_row_vs_column():
    fig, ax = concept_axes(figsize=(6.4, 3.8), xlim=(0, 7.6), ylim=(0, 5.6))
    cols = ["date", "tick", "open", "close", "vol"]
    cw, ch = 0.78, 0.42
    # row-oriented: records contiguous
    ax.text(0.1, 5.2, "Row-oriented (CSV): read everything", fontsize=10, color=COLORS["fg"])
    for r in range(3):
        for c, name in enumerate(cols):
            x = 0.1 + (r * 5 + c) * 0.32
            fc = COLORS["accent"] if name == "close" else COLORS["grid"]
            ax.add_patch(FancyBboxPatch((x, 4.35), 0.28, 0.55, boxstyle="square,pad=0", facecolor=fc,
                                        edgecolor=COLORS["muted"], lw=0.8))
        ax.text(0.1 + (r * 5 + 2.5) * 0.32 - 0.02, 4.05, f"record {r + 1}", ha="center", fontsize=9, color=COLORS["muted"])
    ax.annotate("", xy=(4.9, 3.7), xytext=(0.1, 3.7),
                arrowprops=dict(arrowstyle="->", color=COLORS["red"], lw=1.4))
    ax.text(5.05, 3.62, "scan all 15 cells", fontsize=9.5, color=COLORS["red"])
    # columnar: columns contiguous
    ax.text(0.1, 2.75, "Columnar (Parquet): read one column", fontsize=10, color=COLORS["fg"])
    for c, name in enumerate(cols):
        for r in range(3):
            x = 0.1 + (c * 3 + r) * 0.32 + c * 0.12
            fc = COLORS["accent"] if name == "close" else COLORS["grid"]
            ax.add_patch(FancyBboxPatch((x, 1.9), 0.28, 0.55, boxstyle="square,pad=0", facecolor=fc,
                                        edgecolor=COLORS["muted"], lw=0.8))
        ax.text(0.1 + (c * 3 + 1.5) * 0.32 + c * 0.12 - 0.02, 1.6, name, ha="center", fontsize=9, color=COLORS["muted"])
    cx0 = 0.1 + 9 * 0.32 + 3 * 0.12
    ax.annotate("", xy=(cx0 + 0.94, 1.25), xytext=(cx0, 1.25),
                arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=1.4))
    ax.text(cx0 + 1.05, 1.17, "read 3 cells, skip the rest", fontsize=9.5, color=COLORS["accent"])
    ax.text(0.1, 0.35, "Query: SELECT close …  (orange = cells needed)", fontsize=9.5, color=COLORS["muted"])
    save(fig, f"{MOD}/06-row-vs-columnar")


# ---------------------------------------------------------------------------
# 07: ingest → validate → store → serve, with quarantine
# ---------------------------------------------------------------------------
def d07_pipeline():
    fig, ax = concept_axes(figsize=(6.4, 3.4), ylim=(0, 4.2))
    stages = [("Ingest", "raw copy,\nas received"), ("Validate", "hard + soft\nchecks"),
              ("Store", "clean, long,\npartitioned"), ("Serve", "get_prices()\nfor users")]
    w, h, y = 2.2, 1.4, 2.2
    xs = [0.0, 2.6, 5.2, 7.8]
    for (name, sub), x in zip(stages, xs):
        box(ax, x, y, w, h, f"{name}\n{sub}", fontsize=9.5,
            fc=COLORS["accent"] if name == "Validate" else COLORS["grid"],
            color=COLORS["bg"] if name == "Validate" else COLORS["fg"])
    for a, b in zip(xs[:-1], xs[1:]):
        arrow(ax, (b - 0.02, y + h / 2), (a + w + 0.02, y + h / 2), color=COLORS["muted"])
    box(ax, 2.6, 0.2, 2.0, 1.0, "Quarantine\n(hard fail)", fontsize=9.5, ec=COLORS["red"])
    arrow(ax, (3.6, 1.22), (3.6, y - 0.02), color=COLORS["red"])
    box(ax, 5.1, 0.2, 2.8, 1.0, "Alert a human\n(soft fail, still load)", fontsize=9.5)
    ax.annotate("", xy=(6.5, 1.22), xytext=(4.3, y - 0.02),
                arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1.3, connectionstyle="arc3,rad=0.2"))
    ax.set_title("Four stages, each with one job", fontsize=10.5)
    save(fig, f"{MOD}/07-pipeline-stages")


# ---------------------------------------------------------------------------
# 08a: timeline rule — trailing feature window vs correct / leaky target
# ---------------------------------------------------------------------------
def d08_timeline():
    fig, ax = concept_axes(figsize=(6.4, 3.4), xlim=(-6.2, 3.2), ylim=(0, 4.4))
    for i in range(-5, 3):
        ax.plot([i, i], [0.55, 0.7], color=COLORS["muted"], lw=1)
        ax.text(i, 0.25, "t" if i == 0 else f"t{i:+d}", ha="center", fontsize=9.5, color=COLORS["muted"])
    ax.plot([-5.6, 2.6], [0.62, 0.62], color=COLORS["muted"], lw=1)
    ax.axvline(0, ymin=0.14, ymax=0.93, color=COLORS["fg"], ls="--", lw=1.2)
    ax.text(0.08, 4.05, "decision at close of t", fontsize=9.5)
    box(ax, -5, 2.75, 5, 0.6, "5-day momentum: closes t-5 … t", fontsize=9.5, fc=COLORS["blue"], color=COLORS["bg"])
    box(ax, 0, 1.85, 1, 0.6, "", fc=COLORS["accent"])
    ax.text(1.12, 2.15, "target r(t+1)  ✓", va="center", fontsize=9.5, color=COLORS["accent"])
    box(ax, -1, 0.95, 1, 0.6, "", fc=COLORS["red"])
    ax.text(-1.12, 1.25, "leaky target r(t)  ✗", va="center", ha="right", fontsize=9.5, color=COLORS["red"])
    ax.set_title("Features end at t; the target must start after t", fontsize=10.5)
    save(fig, f"{MOD}/08-feature-target-timeline")


# ---------------------------------------------------------------------------
# 08b: overlapping 10-day targets — random split vs time split with a gap
# ---------------------------------------------------------------------------
def d08_split():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 3.6))
    rng = np.random.default_rng(1)
    n = 60
    rand_test = rng.random(n) < 0.2
    for i in range(n):
        ax1.barh(0, 1, left=i, height=0.6, color=COLORS["accent"] if rand_test[i] else COLORS["blue"],
                 edgecolor=COLORS["bg"], lw=0.5)
    ax1.set_title("Random 80/20 split: test days sit between train days (leak)", fontsize=10)
    for i in range(n):
        if i < 40:
            c = COLORS["blue"]
        elif i < 50:
            c = COLORS["grid"]
        else:
            c = COLORS["accent"]
        ax2.barh(0, 1, left=i, height=0.6, color=c, edgecolor=COLORS["bg"], lw=0.5)
    ax2.text(20, 0, "train", ha="center", va="center", fontsize=10, color=COLORS["bg"], weight="bold")
    ax2.text(45, 0, "gap ≥ 10", ha="center", va="center", fontsize=9.5, color=COLORS["fg"])
    ax2.text(55, 0, "test", ha="center", va="center", fontsize=10, color=COLORS["bg"], weight="bold")
    ax2.set_title("Time-ordered split with a gap of at least the target horizon", fontsize=10)
    for ax in (ax1, ax2):
        ax.set_xlim(0, n); ax.set_ylim(-0.5, 0.5); ax.set_yticks([]); ax.grid(False)
        ax.spines["left"].set_visible(False)
    ax2.set_xlabel("Trading day (each row's target spans the next 10 days)")
    ax1.set_xticks([])
    from matplotlib.patches import Patch
    ax1.legend(handles=[Patch(color=COLORS["blue"], label="train"), Patch(color=COLORS["accent"], label="test")],
               fontsize=8.5, loc="upper right", bbox_to_anchor=(1.0, 1.55), ncol=2)
    fig.tight_layout()
    save(fig, f"{MOD}/08-train-test-gap")


if __name__ == "__main__":
    d01_quotes_trades()
    d02_u_shape()
    d02_dollar_bar_ids()
    d03_raw_vs_adjusted()
    d04_report_lag()
    d04_ticker_reuse()
    d05_bad_tick_stale()
    d05_dst()
    d06_row_vs_column()
    d07_pipeline()
    d08_timeline()
    d08_split()
