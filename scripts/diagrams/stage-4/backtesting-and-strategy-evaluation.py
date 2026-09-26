import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
import pandas as pd
from matplotlib.patches import FancyBboxPatch, Patch
from statistics import NormalDist

_ppf = np.vectorize(NormalDist().inv_cdf)

MOD = "stage-4/backtesting-and-strategy-evaluation"


def box(ax, x, y, w, h, text, fc=None, fontsize=10, ec=None):
    fc = fc or COLORS["grid"]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                                 linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def arrow(ax, xy, xytext, color=None, lw=1.6, rad=0.0):
    ax.annotate("", xy=xy, xytext=xytext,
                arrowprops=dict(arrowstyle="->", color=color or COLORS["accent"], lw=lw,
                                connectionstyle=f"arc3,rad={rad}"))


def sharpe(x):
    return np.sqrt(252) * np.mean(x) / np.std(x, ddof=1)


# ---------------------------------------------------------------------------
# 01: the timing rule on Example 2's four closes
# ---------------------------------------------------------------------------
def diagram_01():
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    ax.axis("off"); ax.grid(False)
    ax.set_xlim(0.2, 4.9); ax.set_ylim(-0.3, 4.2)
    closes = [100, 102, 101, 104]
    rets = ["+2.00%", "−0.98%", "+2.97%"]
    sig = {2: 1, 3: 0, 4: 1}
    # timeline of closes
    for d, p in zip(range(1, 5), closes):
        ax.plot(d, 3.4, "o", color=COLORS["fg"], markersize=6)
        ax.text(d, 3.75, f"Day {d}\nclose {p}", ha="center", va="bottom", fontsize=9)
    for d in range(1, 4):
        ax.plot([d, d + 1], [3.4, 3.4], color=COLORS["muted"], lw=2)
        ax.text(d + 0.5, 3.1, f"r = {rets[d - 1]}", ha="center", va="top", fontsize=9, color=COLORS["muted"])

    # correct row: signal at close t -> return of (t, t+1)
    ax.text(0.25, 2.2, "Correct", fontsize=10, color=COLORS["accent"], va="center")
    for d in (2, 3):
        box(ax, d - 0.22, 1.95, 0.44, 0.5, f"s={sig[d]}", fc=COLORS["bg"], fontsize=9)
        arrow(ax, (d + 0.5, 2.95), (d + 0.1, 2.45), rad=-0.25)
    ax.text(4.55, 2.2, "−0.98%", fontsize=10, color=COLORS["accent"], ha="center", va="center")

    # buggy row: signal at close t -> return of (t-1, t) that created it
    ax.text(0.25, 0.8, "Buggy", fontsize=10, color=COLORS["red"], va="center")
    for d in (2, 3, 4):
        box(ax, d - 0.22, 0.55, 0.44, 0.5, f"s={sig[d]}", fc=COLORS["bg"], fontsize=9)
        arrow(ax, (d - 0.5, 2.95), (d - 0.1, 1.05), color=COLORS["red"], lw=1.2, rad=0.15)
    ax.text(4.55, 0.8, "≈ +5%", fontsize=10, color=COLORS["red"], ha="center", va="center")
    ax.text(2.5, -0.2, "Each s is decided at that day's close from its return",
            ha="center", fontsize=9, color=COLORS["muted"])
    save(fig, f"{MOD}/01-signal-timing")


# ---------------------------------------------------------------------------
# 02a: lookahead turns noise into a huge Sharpe (Example 1)
# ---------------------------------------------------------------------------
def diagram_02a():
    rng = np.random.default_rng(1)
    rets = pd.Series(rng.normal(0.0, 0.01, 2520))
    signal = np.sign(rets.rolling(5).mean())
    wrong = (signal * rets).fillna(0.0)
    right = (signal.shift(1) * rets).fillna(0.0)
    print(f"  02a Sharpe wrong {sharpe(wrong):.2f}, right {sharpe(right):.2f}")
    years = np.arange(2520) / 252
    fig, ax = plt.subplots()
    ax.plot(years, (1 + wrong).cumprod(), color=COLORS["red"], label=f"No shift: Sharpe {sharpe(wrong):.2f}")
    ax.plot(years, (1 + right).cumprod(), color=COLORS["blue"], label=f"shift(1): Sharpe {sharpe(right):.2f}")
    ax.set_yscale("log")
    ax.set_xlabel("Years")
    ax.set_ylabel("Growth of 1 (log scale)")
    ax.set_title("Same pure-noise data, same rule, one missing shift")
    ax.legend(loc="upper left")
    save(fig, f"{MOD}/02-lookahead-equity-curves")


# ---------------------------------------------------------------------------
# 02b: survivorship (Example 2)
# ---------------------------------------------------------------------------
def diagram_02b():
    rng = np.random.default_rng(7)
    n_stocks, n_years = 2000, 10
    log_r = rng.normal(0.0, 0.35, size=(n_stocks, n_years))
    wealth = np.exp(log_r.cumsum(axis=1))
    dead = (wealth < 0.3).any(axis=1)
    total = np.exp(log_r.sum(axis=1))
    print(f"  02b delisted {dead.sum()}, median all {np.median(total):.3f}, surv {np.median(total[~dead]):.3f}")
    paths = np.hstack([np.ones((n_stocks, 1)), wealth])
    t = np.arange(n_years + 1)
    fig, ax = plt.subplots()
    show = np.arange(0, n_stocks, 25)  # 80 sample stocks
    for i in show:
        if dead[i]:
            k = int(np.argmax(wealth[i] < 0.3)) + 1
            ax.plot(t[:k + 1], paths[i, :k + 1], color=COLORS["red"], lw=0.9, alpha=0.8)
            ax.plot(t[k], paths[i, k], "x", color=COLORS["red"], markersize=5)
        else:
            ax.plot(t, paths[i], color=COLORS["blue"], lw=0.8, alpha=0.55)
    ax.axhline(0.3, color=COLORS["muted"], lw=1.2, ls="--")
    ax.text(10, 0.26, "delisting line (0.3)", ha="right", va="top", fontsize=9, color=COLORS["muted"])
    ax.set_yscale("log")
    ax.set_yticks([0.1, 0.3, 1, 3, 10])
    ax.set_yticklabels(["0.1", "0.3", "1", "3", "10"])
    ax.set_xlabel("Year")
    ax.set_ylabel("Value of 1 invested (log)")
    ax.set_title("Red paths vanish from a survivors-only database")
    ax.legend(handles=[Patch(color=COLORS["blue"], label=f"Survivors: median 10y {np.median(total[~dead]):.2f}"),
                       Patch(color=COLORS["red"], label=f"Delisted: {dead.sum()} of 2,000")],
              loc="upper left", fontsize=9)
    save(fig, f"{MOD}/02-survivorship-paths")


# ---------------------------------------------------------------------------
# 03a: cost erosion and breakeven (Example 1)
# ---------------------------------------------------------------------------
def diagram_03a():
    rng = np.random.default_rng(3)
    n = 2520
    eps = rng.normal(0, 0.01, n)
    r = np.zeros(n)
    for t in range(1, n):
        r[t] = 0.05 * r[t - 1] + eps[t]
    rets = pd.Series(r)
    pos = np.sign(rets).shift(1).fillna(0.0)
    turnover = pos.diff().abs().fillna(pos.abs())
    gross = pos * rets
    be = gross.mean() / turnover.mean() * 1e4
    print(f"  03a breakeven {be:.2f}")
    c = np.linspace(0, 7, 200)
    ann = 252 * (gross.mean() - turnover.mean() * c / 1e4) * 100
    fig, ax = plt.subplots()
    ax.plot(c, ann, color=COLORS["accent"])
    for bps in [0, 1, 2, 5]:
        v = 252 * (gross - turnover * bps / 1e4).mean() * 100
        ax.plot(bps, v, "o", color=COLORS["accent"])
        ax.annotate(f"{v:.1f}%", (bps, v), xytext=(6, 4), textcoords="offset points", fontsize=9)
    ax.axhline(0, color=COLORS["muted"], lw=1)
    ax.plot(be, 0, "o", color=COLORS["red"], markersize=7)
    ax.annotate(f"breakeven {be:.2f} bp", (be, 0), xytext=(-70, -28), textcoords="offset points",
                fontsize=9, color=COLORS["red"], ha="center",
                arrowprops=dict(arrowstyle="->", color=COLORS["red"], lw=1))
    ax.set_xlabel("Cost per unit of turnover (bp)")
    ax.set_ylabel("Net annual return (%)")
    ax.set_title("Each bp of cost removes about 2.4% a year")
    save(fig, f"{MOD}/03-cost-erosion-breakeven")


# ---------------------------------------------------------------------------
# 03b: square-root impact law
# ---------------------------------------------------------------------------
def diagram_03b():
    q = np.linspace(0, 0.10, 300)
    fig, ax = plt.subplots()
    ax.plot(q * 100, 0.02 * np.sqrt(q) * 1e4, color=COLORS["accent"], label="σ = 2% (Step 4)")
    ax.plot(q * 100, 0.025 * np.sqrt(q) * 1e4, color=COLORS["blue"], label="σ = 2.5% (Example 2)")
    for qq, s, col in [(0.01, 0.02, "accent"), (0.04, 0.02, "accent"), (0.005, 0.025, "blue"), (0.05, 0.025, "blue")]:
        v = s * np.sqrt(qq) * 1e4
        ax.plot(qq * 100, v, "o", color=COLORS[col])
        ax.annotate(f"{v:.0f} bp", (qq * 100, v), xytext=(6, -12 if col == "accent" else 5),
                    textcoords="offset points", fontsize=9, color=COLORS[col])
    ax.set_xlabel("Trade size as % of daily volume (Q/V)")
    ax.set_ylabel("Impact cost (bp)")
    ax.set_title("Impact grows with the square root of size (k = 1)")
    ax.set_xlim(0, 10); ax.set_ylim(0, 85)
    ax.legend(loc="lower right")
    save(fig, f"{MOD}/03-square-root-impact")


# ---------------------------------------------------------------------------
# 04a: Sharpe error bar shrinks with calendar time
# ---------------------------------------------------------------------------
def diagram_04a():
    T = np.linspace(1, 25, 300)
    se = 1 / np.sqrt(T)
    fig, ax = plt.subplots()
    ax.fill_between(T, 1 - 2 * se, 1 + 2 * se, color=COLORS["accent"], alpha=0.25, linewidth=0,
                    label="rough 95% range (±2 SE)")
    ax.axhline(1.0, color=COLORS["accent"], lw=2, label="observed Sharpe 1.0")
    ax.axhline(0, color=COLORS["muted"], lw=1)
    for t in (4, 25):
        s = 1 / np.sqrt(t)
        ax.plot([t, t], [1 - 2 * s, 1 + 2 * s], color=COLORS["fg"], lw=1.2)
        ax.annotate(f"{t} years:\n{1 - 2 * s:.1f} to {1 + 2 * s:.1f}", (t, 1 + 2 * s),
                    xytext=(6, 4), textcoords="offset points", fontsize=9,
                    ha="left" if t < 20 else "right")
    ax.set_xlabel("Years of data (T)")
    ax.set_ylabel("Annual Sharpe")
    ax.set_title("SE ≈ 1/√T: precision comes from calendar time")
    ax.set_xlim(1, 25); ax.set_ylim(-1.1, 3.1)
    ax.legend(loc="upper right", fontsize=9)
    save(fig, f"{MOD}/04-sharpe-error-vs-years")


# ---------------------------------------------------------------------------
# 04b: breakeven hit rate vs payoff ratio
# ---------------------------------------------------------------------------
def diagram_04b():
    b = np.logspace(np.log10(0.2), np.log10(5), 300)
    p = 1 / (1 + b)
    fig, ax = plt.subplots()
    ax.fill_between(b, p, 1, color=COLORS["blue"], alpha=0.15, linewidth=0)
    ax.fill_between(b, 0, p, color=COLORS["red"], alpha=0.12, linewidth=0)
    ax.plot(b, p, color=COLORS["fg"], lw=1.8)
    ax.text(3.0, 0.75, "makes money", fontsize=10, color=COLORS["blue"], ha="center")
    ax.text(0.3, 0.12, "loses money", fontsize=10, color=COLORS["red"], ha="center")
    ax.text(1.25, 0.47, "p* = 1/(1+b)", fontsize=10, color=COLORS["fg"], rotation=-22)
    pts = [(3, 0.35, "p=35%, b=3\nE = +0.40", COLORS["blue"], (8, -6)),
           (1 / 3, 0.70, "p=70%, b=1/3\nE = −0.20", COLORS["red"], (-40, -26))]
    for bb, pp, lab, col, off in pts:
        ax.plot(bb, pp, "o", color=col, markersize=8)
        ax.annotate(lab, (bb, pp), xytext=off, textcoords="offset points", fontsize=9, color=col,
                    va="center")
    ax.set_xscale("log")
    ax.minorticks_off()
    ax.set_xticks([0.2, 1 / 3, 0.5, 1, 2, 3, 5])
    ax.set_xticklabels(["0.2", "1/3", "0.5", "1", "2", "3", "5"])
    ax.set_xlim(0.2, 5); ax.set_ylim(0, 1)
    ax.set_xlabel("Payoff ratio b = W̄ / L̄")
    ax.set_ylabel("Hit rate p")
    ax.set_title("Hit rate only matters relative to the payoff ratio")
    save(fig, f"{MOD}/04-breakeven-hit-rate")


# ---------------------------------------------------------------------------
# 05a: expected maximum Sharpe of N zero-edge strategies
# ---------------------------------------------------------------------------
def exp_max_z(n):
    g = 0.5772156649
    return (1 - g) * _ppf(1 - 1 / n) + g * _ppf(1 - 1 / (n * np.e))


def diagram_05a():
    N = np.logspace(1, 4, 200)
    fig, ax = plt.subplots()
    ax.plot(N, exp_max_z(N) / np.sqrt(2), color=COLORS["accent"], label="2 years of data")
    ax.plot(N, exp_max_z(N) / np.sqrt(10), color=COLORS["blue"], label="10 years of data")
    for n in (10, 100, 1000, 10000):
        for T, col in ((2, "accent"), (10, "blue")):
            v = exp_max_z(n) / np.sqrt(T)
            ax.plot(n, v, "o", color=COLORS[col], markersize=5)
            ax.annotate(f"{v:.2f}", (n, v), xytext=(-4, 7), textcoords="offset points",
                        fontsize=9, color=COLORS[col], ha="right")
    ax.set_xscale("log")
    ax.minorticks_off()
    ax.set_xlabel("Number of strategies tried (N)")
    ax.set_ylabel("Expected best Sharpe")
    ax.set_title("The best of N zero-edge strategies, from luck alone")
    ax.set_ylim(0, 3.1)
    ax.legend(loc="upper left")
    save(fig, f"{MOD}/05-expected-max-sharpe")


# ---------------------------------------------------------------------------
# 05b: in-sample winners regress to zero out of sample (Example 1)
# ---------------------------------------------------------------------------
def diagram_05b():
    rng = np.random.default_rng(5)
    ins = rng.normal(0.0, 0.01, size=(504, 1000))
    oos = rng.normal(0.0, 0.01, size=(504, 1000))

    def ann(x):
        return np.sqrt(252) * x.mean(axis=0) / x.std(axis=0, ddof=1)

    si, so = ann(ins), ann(oos)
    win = si > 1
    print(f"  05b best {si.max():.2f}, winners {win.sum()}, in {si[win].mean():.2f}, out {so[win].mean():.2f}")
    fig, ax = plt.subplots()
    ax.scatter(si[~win], so[~win], s=8, color=COLORS["muted"], alpha=0.5, linewidths=0)
    ax.scatter(si[win], so[win], s=14, color=COLORS["accent"], linewidths=0,
               label=f"{win.sum()} 'winners' (in-sample > 1)")
    ax.axvline(1, color=COLORS["accent"], lw=1, ls="--")
    ax.axhline(0, color=COLORS["muted"], lw=1)
    ax.plot([1, si.max()], [so[win].mean()] * 2, color=COLORS["blue"], lw=2.2,
            label=f"winners' out-of-sample mean: {so[win].mean():.2f}")
    ax.set_xlabel("In-sample Sharpe (years 1–2)")
    ax.set_ylabel("Out-of-sample Sharpe (years 3–4)")
    ax.set_title("1,000 zero-edge strategies: no link between the two")
    ax.legend(loc="upper left", fontsize=9)
    ax.set_ylim(-3, 3.4)
    save(fig, f"{MOD}/05-in-vs-out-of-sample")


# ---------------------------------------------------------------------------
# 06a: rolling vs anchored walk-forward windows
# ---------------------------------------------------------------------------
def diagram_06a():
    fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.6), sharey=True)
    for ax, mode in zip(axes, ("Rolling", "Anchored")):
        ax.grid(False)
        for i in range(8):
            y = 7 - i
            start = i if mode == "Rolling" else 0
            ax.barh(y, i + 2 - start, left=start, height=0.7, color=COLORS["blue"])
            ax.barh(y, 1, left=i + 2, height=0.7, color=COLORS["accent"])
        ax.set_xlim(0, 10)
        ax.set_xticks(range(0, 11, 2))
        ax.set_xlabel("Year")
        ax.set_title(f"{mode} training window", fontsize=10)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
    fig.legend(handles=[Patch(color=COLORS["blue"], label="Train (choose parameters)"),
                        Patch(color=COLORS["accent"], label="Test (trade, record)")],
               loc="lower center", ncol=2, fontsize=9, bbox_to_anchor=(0.5, -0.02))
    fig.tight_layout(rect=[0, 0.08, 1, 1])
    save(fig, f"{MOD}/06-walk-forward-windows")


# ---------------------------------------------------------------------------
# 06b: purged k-fold with embargo (Example 2)
# ---------------------------------------------------------------------------
def diagram_06b():
    n, k, h, emb = 20, 4, 3, 2
    folds = np.array_split(np.arange(n), k)
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.grid(False)
    cmap = {"train": COLORS["blue"], "test": COLORS["accent"], "purged": COLORS["red"], "embargo": COLORS["muted"]}
    for f, test in enumerate(folds):
        lo, hi = test[0], test[-1]
        for t in range(n):
            if lo <= t <= hi:
                kind = "test"
            elif t + h - 1 >= lo and t <= hi:
                kind = "purged"
            elif hi < t <= hi + emb:
                kind = "embargo"
            else:
                kind = "train"
            ax.add_patch(plt.Rectangle((t, 3 - f), 0.9, 0.8, color=cmap[kind]))
    ax.set_xlim(-0.2, 20); ax.set_ylim(-0.1, 4)
    ax.set_xticks(np.arange(n) + 0.45)
    ax.set_xticklabels(range(n), fontsize=9)
    ax.set_yticks([3.4, 2.4, 1.4, 0.4])
    ax.set_yticklabels([f"Fold {i}" for i in range(1, 5)])
    ax.tick_params(length=0)
    ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False)
    ax.set_xlabel("Observation (day)")
    ax.legend(handles=[Patch(color=cmap[c], label=c.capitalize()) for c in cmap],
              loc="upper center", bbox_to_anchor=(0.5, 1.2), ncol=4, fontsize=9)
    save(fig, f"{MOD}/06-purged-kfold")


# ---------------------------------------------------------------------------
# 07 shared market
# ---------------------------------------------------------------------------
def lesson7_market():
    rng = np.random.default_rng(8)
    n = 2520
    d = np.zeros(n)
    for t in range(1, n):
        d[t] = 0.99 * d[t - 1] + rng.normal(0, 0.00015)
    rets = pd.Series(d + rng.normal(0.0, 0.01, n))
    prices = (1 + rets).cumprod()
    return rets, prices


def diagram_07a():
    rets, prices = lesson7_market()
    lbs = [10, 20, 30, 40, 60, 80, 120]
    srs = []
    for lb in lbs:
        pos = np.sign(prices - prices.rolling(lb).mean()).shift(1).fillna(0.0)
        srs.append(np.sqrt(252) * (pos * rets).mean() / (pos * rets).std())
    print("  07a", " ".join(f"{s:+.2f}" for s in srs))
    fig, ax = plt.subplots()
    ax.axhspan(0.6, 0.9, xmin=0, xmax=1, color=COLORS["blue"], alpha=0.12, linewidth=0)
    ax.text(125, 0.93, "plateau: 0.6 to 0.9", fontsize=9, color=COLORS["blue"], ha="right", va="bottom")
    ax.plot(lbs, srs, "o-", color=COLORS["accent"])
    for lb, s in zip(lbs, srs):
        ax.annotate(f"{s:+.2f}", (lb, s), xytext=(0, -15), textcoords="offset points",
                    fontsize=9, ha="center")
    ax.set_xlabel("Moving-average lookback (days)")
    ax.set_ylabel("Sharpe")
    ax.set_title("A smooth plateau: no single lookback is special")
    ax.set_ylim(0, 1.1); ax.set_xlim(0, 130)
    save(fig, f"{MOD}/07-parameter-plateau")


def diagram_07b():
    rets, prices = lesson7_market()
    n = len(rets)
    pos = np.sign(prices - prices.rolling(60).mean()).shift(1).fillna(0.0)
    strat = pos * rets
    years = np.arange(n) // 252
    ys = [sharpe(g) for _, g in strat.groupby(years)]
    x = strat.to_numpy()
    boot_rng = np.random.default_rng(0)
    block, B = 20, 2000
    sims = np.empty(B)
    for b in range(B):
        starts = boot_rng.integers(0, n - block, size=n // block)
        sims[b] = sharpe(np.concatenate([x[s:s + block] for s in starts]))
    lo, hi = np.percentile(sims, [5, 95])
    full = sharpe(x)
    print("  07b yearly", " ".join(f"{s:+.1f}" for s in ys), f"full {full:.2f} [{lo:.2f},{hi:.2f}]")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.4))
    cols = [COLORS["accent"] if s >= 0 else COLORS["red"] for s in ys]
    ax1.bar(np.arange(1, 11), ys, color=cols, width=0.7)
    ax1.axhline(0, color=COLORS["muted"], lw=1)
    ax1.axhline(full, color=COLORS["blue"], lw=1.2, ls="--")
    ax1.text(10.4, full + 0.08, f"full {full:.2f}", fontsize=9, color=COLORS["blue"], ha="right")
    ax1.set_xticks(range(1, 11))
    ax1.set_xlabel("Year")
    ax1.set_ylabel("Sharpe")
    ax1.set_title("Sharpe by year", fontsize=10)

    ax2.hist(sims, bins=40, color=COLORS["muted"], alpha=0.8)
    ax2.axvspan(lo, hi, color=COLORS["accent"], alpha=0.18, linewidth=0)
    ax2.axvline(full, color=COLORS["blue"], lw=1.5)
    ax2.axvline(0, color=COLORS["red"], lw=1.2)
    ax2.text((lo + hi) / 2, ax2.get_ylim()[1] * 0.93, f"90%: [{lo:.2f}, {hi:.2f}]",
             ha="center", fontsize=9, color=COLORS["accent"])
    ax2.set_xlabel("Bootstrap Sharpe")
    ax2.set_yticks([])
    ax2.set_title("Block bootstrap (2,000 paths)", fontsize=10)
    fig.tight_layout()
    save(fig, f"{MOD}/07-subperiods-and-bootstrap")


# ---------------------------------------------------------------------------
# 08: strategy / engine separation
# ---------------------------------------------------------------------------
def diagram_08():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.axis("off"); ax.grid(False)
    ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    # strategy side
    box(ax, 0.1, 4.3, 2.0, 1.0, "Prices\n(date × asset)", fc=COLORS["bg"], fontsize=8.5)
    box(ax, 2.9, 4.3, 2.3, 1.0, "Strategy\nuses data ≤ close t", ec=COLORS["blue"], fontsize=8.5)
    box(ax, 6.0, 4.3, 2.2, 1.0, "Target\nweights w(t)", fc=COLORS["bg"], fontsize=8.5)
    arrow(ax, (2.9, 4.8), (2.1, 4.8), color=COLORS["blue"])
    arrow(ax, (6.0, 4.8), (5.2, 4.8), color=COLORS["blue"])
    ax.text(4.05, 5.6, "STRATEGY", ha="center", fontsize=9, color=COLORS["blue"])
    # engine
    ax.add_patch(FancyBboxPatch((0.05, 0.1), 9.85, 3.55, boxstyle="round,pad=0.02,rounding_size=0.1",
                                linewidth=1, edgecolor=COLORS["accent"], facecolor="none", linestyle="--"))
    ax.text(0.3, 3.35, "ENGINE", fontsize=9, color=COLORS["accent"])
    box(ax, 6.0, 2.2, 2.2, 0.9, "shift(1) → held", ec=COLORS["accent"], fontsize=8.5)
    arrow(ax, (7.1, 3.1), (7.1, 4.3))
    box(ax, 3.1, 2.2, 2.3, 0.9, "gross =\nΣ held × returns", fontsize=8.5)
    box(ax, 3.1, 0.5, 2.3, 0.9, "turnover =\nΣ |Δ held|", fontsize=8.5)
    arrow(ax, (5.4, 2.65), (6.0, 2.65))
    arrow(ax, (5.4, 0.95), (6.0, 2.4), rad=0.2)
    box(ax, 0.3, 1.35, 2.2, 0.9, "net = gross −\nturnover × cost", fontsize=8.5)
    arrow(ax, (2.5, 1.95), (3.1, 2.6))
    arrow(ax, (2.5, 1.65), (3.1, 0.95))
    box(ax, 6.3, 0.35, 3.4, 1.0, "Metrics: CAGR, Sharpe,\nmax DD (gross vs net)", fc=COLORS["bg"], fontsize=8.5)
    arrow(ax, (6.3, 0.85), (2.5, 1.45), rad=0.25)
    save(fig, f"{MOD}/08-strategy-engine-flow")


if __name__ == "__main__":
    for f in [diagram_01, diagram_02a, diagram_02b, diagram_03a, diagram_03b, diagram_04a, diagram_04b,
              diagram_05a, diagram_05b, diagram_06a, diagram_06b, diagram_07a, diagram_07b, diagram_08]:
        f()
