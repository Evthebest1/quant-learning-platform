import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
import pandas as pd

MOD = "stage-4/statistical-arbitrage-and-signals"


# ---------------------------------------------------------------------------
# 01: book Sharpe vs number of bets, independent vs correlated
# ---------------------------------------------------------------------------
def diagram_01():
    s = 0.32  # per-bet annual Sharpe from Example 1
    n = np.arange(1, 401)
    indep = s * np.sqrt(n)
    rho = 0.01
    corr = s / np.sqrt(1 / n + (1 - 1 / n) * rho)
    fig, ax = plt.subplots()
    ax.plot(n, indep, color=COLORS["accent"], label="independent bets: 0.32·√N")
    ax.plot(n, corr, color=COLORS["blue"], label="pairwise correlation ρ = 0.01")
    ax.axhline(s / np.sqrt(rho), color=COLORS["muted"], linestyle="--", linewidth=1)
    ax.text(395, s / np.sqrt(rho) + 0.15, "cap s/√ρ = 3.2", ha="right", fontsize=9, color=COLORS["muted"])
    for k in [10, 100, 400]:
        ax.scatter([k], [s * np.sqrt(k)], color=COLORS["accent"], zorder=3, s=25)
        ax.annotate(f"{s * np.sqrt(k):.1f}", xy=(k, s * np.sqrt(k)), xytext=(4, 6),
                    textcoords="offset points", fontsize=9)
    ax.set_xlabel("Number of equal-sized bets N")
    ax.set_ylabel("Annual Sharpe of the book")
    ax.set_title("Breadth builds Sharpe, until correlation caps it", fontsize=10.5)
    ax.legend(loc="upper left", fontsize=9)
    ax.set_ylim(0, 7)
    save(fig, f"{MOD}/01-breadth-sharpe-vs-bets")


# ---------------------------------------------------------------------------
# 02: pair z-score with entry/exit bands (Example 1 simulation, same seed)
# ---------------------------------------------------------------------------
def diagram_02():
    rng = np.random.default_rng(7)
    n = 1000
    x = 50 + np.cumsum(rng.normal(0, 1, n))
    s = np.zeros(n)
    for t in range(1, n):
        s[t] = 0.95 * s[t - 1] + rng.normal(0, 1)
    y = 10 + 1.5 * x + s
    train = slice(0, 500)
    beta, alpha = np.polyfit(x[train], y[train], 1)
    spread = y - beta * x - alpha
    mu, sd = spread[train].mean(), spread[train].std()
    z = (spread - mu) / sd
    pos = np.zeros(n)
    for t in range(500, n):
        prev = pos[t - 1]
        if prev == 0:
            pos[t] = -1 if z[t] > 2 else (1 if z[t] < -2 else 0)
        elif prev == 1:
            pos[t] = 0 if z[t] > -0.5 else 1
        else:
            pos[t] = 0 if z[t] < 0.5 else -1
    days = np.arange(500, n)
    zt, pt = z[500:], pos[500:]
    entries = int(((pos[501:] != 0) & (pos[500:-1] == 0)).sum())
    assert entries == 7, entries

    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ymin, ymax = min(-3.5, zt.min() - 0.3), max(3.5, zt.max() + 0.3)
    ax.fill_between(days, ymin, ymax, where=pt == -1, color=COLORS["accent"], alpha=0.18, linewidth=0,
                    label="short the spread")
    ax.fill_between(days, ymin, ymax, where=pt == 1, color=COLORS["blue"], alpha=0.22, linewidth=0,
                    label="long the spread")
    ax.plot(days, zt, color=COLORS["fg"], linewidth=0.9)
    for lvl in (2, -2):
        ax.axhline(lvl, color=COLORS["accent"], linestyle="--", linewidth=1)
    for lvl in (0.5, -0.5):
        ax.axhline(lvl, color=COLORS["muted"], linestyle=":", linewidth=1)
    ax.text(1003, 2, "enter ±2", va="center", fontsize=9, color=COLORS["accent"])
    ax.text(1003, -2, "enter ±2", va="center", fontsize=9, color=COLORS["accent"])
    ax.text(1003, 0, "exit ±0.5", va="center", fontsize=9, color=COLORS["muted"])
    ax.set_ylim(ymin, ymax)
    ax.set_xlim(500, 1000)
    ax.set_xlabel("Day (test window only)")
    ax.set_ylabel("Spread z-score")
    ax.set_title("7 trades in 500 test days: enter at |z| > 2, exit inside ±0.5", fontsize=10.5)
    ax.legend(loc="lower left", fontsize=9, ncol=2)
    save(fig, f"{MOD}/02-pairs-zscore-entries-exits")


# ---------------------------------------------------------------------------
# 03: raw z vs winsorized z vs rank for the eight-stock outlier example
# ---------------------------------------------------------------------------
def diagram_03():
    raw = pd.Series([0.8, 1.1, -0.4, 0.2, 9.5, -1.3, 0.5, -0.9], index=list("ABCDEFGH"))
    z = lambda s: (s - s.mean()) / s.std()
    med = raw.median()
    mad = 1.4826 * (raw - med).abs().median()
    wins = raw.clip(med - 3 * mad, med + 3 * mad)
    rank = raw.rank()
    rank_score = (rank - rank.mean()) / rank.std()
    order = raw.sort_values().index
    labels = [f"{k}\n{raw[k]:g}" for k in order]
    xs = np.arange(len(order))
    w = 0.27
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.bar(xs - w, z(raw)[order], w, color=COLORS["muted"], label="raw z-score")
    ax.bar(xs, z(wins)[order], w, color=COLORS["accent"], label="winsorized z")
    ax.bar(xs + w, rank_score[order], w, color=COLORS["blue"], label="rank score")
    ax.axhline(0, color=COLORS["fg"], linewidth=0.8)
    ax.axvspan(3.5, 6.5, color=COLORS["grid"], alpha=0.6, zorder=0)
    ax.text(5, -1.35, "G, A, B: above median,\nyet raw z says short", ha="center", fontsize=9,
            color=COLORS["fg"])
    ax.set_xticks(xs)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_xlabel("Stock and raw value (sorted low to high)")
    ax.set_ylabel("Score")
    ax.set_ylim(-1.7, 2.7)
    ax.set_title("One outlier (E = 9.5) pushes the raw z-scores of the rest below zero", fontsize=10)
    ax.legend(loc="upper left", fontsize=9)
    save(fig, f"{MOD}/03-outlier-raw-vs-winsor-vs-rank")


# ---------------------------------------------------------------------------
# 04: 12-1 momentum window vs one-month reversal window (Example 2 numbers)
# ---------------------------------------------------------------------------
def diagram_04():
    months = np.array([-12, -1, 0])
    prices = np.array([50, 65, 60])
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.plot(months, prices, color=COLORS["fg"], marker="o", linewidth=1.6)
    ax.axvspan(-12, -1, color=COLORS["accent"], alpha=0.15, linewidth=0)
    ax.axvspan(-1, 0, color=COLORS["blue"], alpha=0.25, linewidth=0)
    ax.text(-6.5, 68.5, "12-1 momentum window\n65/50 − 1 = +30%  → buy", ha="center", fontsize=9.5,
            color=COLORS["accent"])
    ax.text(2.0, 55.2, "skipped\nlast month\n60/65 − 1\n= −7.7%", ha="center", fontsize=9,
            color=COLORS["blue"])
    for m, p in zip(months, prices):
        ax.annotate(f"{p}", xy=(m, p), xytext=(-4 if m == 0 else 6, 6 if m != 0 else -14),
                    textcoords="offset points", fontsize=9.5)
    ax.set_xticks([-12, -9, -6, -3, 0])
    ax.set_xticklabels(["t−12m", "−9m", "−6m", "−3m", "today"])
    ax.set_xlim(-12.5, 3.6)
    ax.set_ylim(46, 73)
    ax.set_ylabel("Price")
    ax.set_title("Momentum uses months −12 to −1; reversal uses the last month", fontsize=10.5)
    save(fig, f"{MOD}/04-momentum-vs-reversal-windows")


# ---------------------------------------------------------------------------
# 05a: 120 monthly ICs from Example 1 (same seed)
# ---------------------------------------------------------------------------
def diagram_05a():
    rng = np.random.default_rng(11)
    T, N, true_ic = 120, 500, 0.05
    signal = rng.normal(size=(T, N))
    noise = rng.normal(size=(T, N))
    fwd_ret = 0.08 * (true_ic * signal + np.sqrt(1 - true_ic**2) * noise)
    ic = pd.DataFrame(signal).corrwith(pd.DataFrame(fwd_ret), axis=1).to_numpy()
    assert abs(ic.mean() - 0.0421) < 5e-4, ic.mean()
    fig, ax = plt.subplots()
    colors = [COLORS["accent"] if v > 0 else COLORS["red"] for v in ic]
    ax.bar(np.arange(1, T + 1), ic, color=colors, width=0.8)
    ax.axhline(ic.mean(), color=COLORS["blue"], linewidth=1.8)
    ax.axhline(0, color=COLORS["fg"], linewidth=0.8)
    ax.text(121, ic.mean(), f" mean\n {ic.mean():.3f}", va="center", fontsize=9, color=COLORS["blue"])
    ax.set_xlim(0, 121)
    ax.set_xlabel("Month")
    ax.set_ylabel("Cross-sectional IC")
    ax.set_title(f"Monthly IC: noisy each month, negative in {(ic < 0).mean():.0%} of them", fontsize=10.5)
    save(fig, f"{MOD}/05-monthly-ic-series")


# ---------------------------------------------------------------------------
# 05b: IC decay profile, fast vs slow signal
# ---------------------------------------------------------------------------
def diagram_05b():
    h = np.arange(0, 13)
    fig, ax = plt.subplots()
    for lam, col, name in [(0.5, COLORS["blue"], "fast, λ = 0.5 (half-life 1 period)"),
                           (0.9, COLORS["accent"], "slow, λ = 0.9 (half-life 6.6 periods)")]:
        ax.plot(h, 0.05 * lam**h, color=col, marker="o", markersize=4, label=name)
    ax.axhline(0.025, color=COLORS["muted"], linestyle="--", linewidth=1)
    ax.text(12, 0.0262, "half of IC(0)", ha="right", fontsize=9, color=COLORS["muted"])
    hl = np.log(0.5) / np.log(0.9)
    ax.axvline(hl, color=COLORS["accent"], linestyle=":", linewidth=1)
    ax.set_xlabel("Lag h (periods between signal and return)")
    ax.set_ylabel("IC(h)")
    ax.set_title("Decay profile: IC(h) = IC(0)·λʰ", fontsize=10.5)
    ax.legend(fontsize=9)
    ax.set_ylim(0, 0.055)
    save(fig, f"{MOD}/05-ic-decay-profile")


# ---------------------------------------------------------------------------
# 06a: composite IC vs correlation between two signals (each IC 0.04)
# ---------------------------------------------------------------------------
def diagram_06a():
    rho = np.linspace(-0.6, 1, 200)
    ic = 0.08 / np.sqrt(2 * (1 + rho))
    fig, ax = plt.subplots()
    ax.plot(rho, ic, color=COLORS["accent"])
    ax.axhline(0.04, color=COLORS["muted"], linestyle="--", linewidth=1)
    ax.text(-0.58, 0.0385, "one signal alone: 0.04", fontsize=9, color=COLORS["muted"], va="top")
    for r in (0, 0.5, 1):
        v = 0.08 / np.sqrt(2 * (1 + r))
        ax.scatter([r], [v], color=COLORS["accent"], zorder=3, s=25)
        ax.annotate(f"{v:.4f}", xy=(r, v), xytext=(5, 6), textcoords="offset points", fontsize=9)
    ax.set_xlabel("Correlation ρ between the two signals")
    ax.set_ylabel("IC of equal-weight composite")
    ax.set_title("Less correlated signals combine into a stronger one", fontsize=10.5)
    ax.set_ylim(0.035, 0.075)
    save(fig, f"{MOD}/06-composite-ic-vs-correlation")


# ---------------------------------------------------------------------------
# 06b: orthogonalization geometry, B = gamma*A + B_perp  (rho = 0.8)
# ---------------------------------------------------------------------------
def diagram_06b():
    rho = 0.8
    ang = np.arccos(rho)
    B = np.array([np.cos(ang), np.sin(ang)])
    proj = np.array([rho, 0.0])
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.axis("off"); ax.grid(False)
    ax.set_aspect("equal")
    kw = dict(arrowstyle="-|>", lw=2, mutation_scale=14)
    ax.annotate("", xy=(1.15, 0), xytext=(0, 0), arrowprops=dict(color=COLORS["blue"], **kw))
    ax.annotate("", xy=B, xytext=(0, 0), arrowprops=dict(color=COLORS["accent"], **kw))
    ax.annotate("", xy=B, xytext=proj, arrowprops=dict(color=COLORS["fg"], **kw))
    ax.plot([0, proj[0]], [0, 0], color=COLORS["muted"], linewidth=4, alpha=0.7, solid_capstyle="butt")
    # right-angle marker
    d = 0.04
    ax.plot([proj[0] - d, proj[0] - d, proj[0]], [0, d, d], color=COLORS["fg"], linewidth=1)
    ax.text(1.18, 0, "A (existing signal)", va="center", fontsize=10, color=COLORS["blue"])
    ax.text(B[0] - 0.05, B[1] + 0.06, "B (new signal)", ha="right", fontsize=10, color=COLORS["accent"])
    ax.text(B[0] + 0.04, B[1] / 2, "B⊥: what A\ncan't explain", va="center", fontsize=10, color=COLORS["fg"])
    ax.text(proj[0] / 2, -0.09, "γ̂A: the part of B\nthat is A in disguise", ha="center", va="top",
            fontsize=10, color=COLORS["muted"])
    ax.text(0.2, 0.05, f"corr = cos θ = {rho}", fontsize=9, color=COLORS["fg"])
    ax.set_xlim(-0.1, 1.9)
    ax.set_ylim(-0.35, 0.75)
    ax.set_title("Orthogonalizing B against A keeps only the new part", fontsize=10.5)
    save(fig, f"{MOD}/06-orthogonalization-geometry")


# ---------------------------------------------------------------------------
# 07a: turnover per day vs rebalance interval (formula + simulation points)
# ---------------------------------------------------------------------------
def diagram_07a():
    phi = 0.5 ** (1 / 10)
    H = np.arange(1, 41)
    per_day = np.sqrt(2 * (1 - phi**H)) / H
    sim = {1: 0.364, 5: 0.152, 10: 0.099, 20: 0.061}  # Example 1 output
    fig, ax = plt.subplots()
    ax.plot(H, per_day, color=COLORS["accent"], label="formula √(2(1 − φᴴ)) / H")
    ax.scatter(list(sim), list(sim.values()), color=COLORS["blue"], zorder=3, s=30, label="simulation")
    for k, v in sim.items():
        ax.annotate(f"{v:.3f}", xy=(k, v), xytext=(6, 5), textcoords="offset points", fontsize=9)
    ax.axvline(10, color=COLORS["muted"], linestyle=":", linewidth=1)
    ax.text(10.5, 0.3, "signal half-life\n= 10 days", fontsize=9, color=COLORS["muted"])
    ax.set_xlabel("Rebalance every H days")
    ax.set_ylabel("Turnover per day (fraction of gross)")
    ax.set_title("Rebalancing less often cuts daily turnover fast at first", fontsize=10.5)
    ax.legend(fontsize=9)
    ax.set_ylim(0, 0.4)
    save(fig, f"{MOD}/07-turnover-vs-rebalance-interval")


# ---------------------------------------------------------------------------
# 07b: net alpha vs cost, fast vs slow signal (Example 2)
# ---------------------------------------------------------------------------
def diagram_07b():
    c = np.linspace(0, 65, 300)
    fast = 8 - 0.40 * c
    slow = 3 - 0.05 * c
    cross = 5 / 0.35
    fig, ax = plt.subplots()
    ax.plot(c, fast, color=COLORS["accent"], label="fast: 8 bp gross, 40% turnover")
    ax.plot(c, slow, color=COLORS["blue"], label="slow: 3 bp gross, 5% turnover")
    ax.axhline(0, color=COLORS["fg"], linewidth=0.8)
    ax.axhspan(-20, 0, color=COLORS["red"], alpha=0.08, linewidth=0)
    ax.axvline(cross, color=COLORS["muted"], linestyle=":", linewidth=1)
    ax.text(cross + 1, 6.5, f"curves cross\nat {cross:.1f} bp", fontsize=9, color=COLORS["muted"])
    for x0, col in [(20, COLORS["accent"]), (60, COLORS["blue"])]:
        ax.scatter([x0], [0], color=col, zorder=3, s=30)
        ax.annotate(f"break-even\n{x0} bp", xy=(x0, 0), xytext=(x0 - 2, -4.2), fontsize=9, ha="center",
                    color=col)
    ax.set_xlabel("Trading cost (bp per dollar traded)")
    ax.set_ylabel("Net alpha (bp per day)")
    ax.set_title("Cheap execution favours the fast signal; costly, the slow one", fontsize=10.5)
    ax.set_ylim(-6, 9)
    ax.set_xlim(0, 65)
    ax.legend(fontsize=9, loc="upper right")
    save(fig, f"{MOD}/07-net-alpha-vs-cost")


# ---------------------------------------------------------------------------
# 08: sector-demeaning by hand (Example 2)
# ---------------------------------------------------------------------------
def diagram_08():
    names = ["A\nTech", "B\nTech", "C\nEnergy", "D\nEnergy"]
    raw = np.array([0.375, 0.125, -0.125, -0.375])
    dm = np.array([0.25, -0.25, 0.25, -0.25])
    xs = np.arange(4)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.4), sharey=True)
    for ax, w, title in [(ax1, raw, "Raw: long Tech, short Energy"),
                         (ax2, dm, "Sector-demeaned: 0 net per sector")]:
        cols = [COLORS["accent"] if i < 2 else COLORS["blue"] for i in range(4)]
        ax.bar(xs, w, color=cols, width=0.6)
        ax.axhline(0, color=COLORS["fg"], linewidth=0.8)
        ax.axvline(1.5, color=COLORS["muted"], linestyle=":", linewidth=1)
        for x, v in zip(xs, w):
            ax.text(x, v + (0.02 if v > 0 else -0.02), f"{v:+.3g}", ha="center",
                    va="bottom" if v > 0 else "top", fontsize=9)
        ax.set_xticks(xs)
        ax.set_xticklabels(names, fontsize=9)
        ax.set_title(title, fontsize=10)
        ax.set_ylim(-0.48, 0.48)
    ax1.set_ylabel("Weight (gross = 1)")
    fig.tight_layout()
    save(fig, f"{MOD}/08-sector-demeaning")


if __name__ == "__main__":
    diagram_01(); diagram_02(); diagram_03(); diagram_04()
    diagram_05a(); diagram_05b(); diagram_06a(); diagram_06b()
    diagram_07a(); diagram_07b(); diagram_08()
