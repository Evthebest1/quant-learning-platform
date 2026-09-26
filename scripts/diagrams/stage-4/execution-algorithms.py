import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch

MOD = "stage-4/execution-algorithms"
plt.rcParams["axes.axisbelow"] = True  # grid behind bars
PROFILE = np.array([12, 9, 7, 6, 5, 4.5, 4.5, 5, 5.5, 6, 7, 9.5, 19]) / 100
BUCKETS = ["09:30", "10:00", "10:30", "11:00", "11:30", "12:00", "12:30",
           "13:00", "13:30", "14:00", "14:30", "15:00", "15:30"]


def box(ax, x, y, w, h, text, fc=None, fontsize=10, ec=None):
    fc = fc or COLORS["grid"]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                                 linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def arrow(ax, xy, xytext, color=None, lw=1.6, rad=0.0):
    ax.annotate("", xy=xy, xytext=xytext,
                arrowprops=dict(arrowstyle="->", color=color or COLORS["accent"], lw=lw,
                                connectionstyle=f"arc3,rad={rad}"))


# ---------------------------------------------------------------------------
# 01a: implementation shortfall waterfall (Lesson 1, Example 1)
# ---------------------------------------------------------------------------
def diagram_01a():
    names = ["Delay", "Execution", "Opportunity", "Fees", "Total IS"]
    vals = [9.60, 17.20, 24.00, 0.32]
    fig, ax = plt.subplots()
    bottom = 0.0
    for i, v in enumerate(vals):
        ax.bar(i, v, bottom=bottom, color=COLORS["accent"], width=0.6)
        ax.text(i, bottom + v + 1.2, f"{v:.2f}", ha="center", fontsize=10)
        if i < len(vals) - 1:
            ax.plot([i + 0.3, i + 0.7], [bottom + v] * 2, color=COLORS["muted"], linewidth=1)
        bottom += v
    ax.bar(4, bottom, color=COLORS["blue"], width=0.6)
    ax.text(4, bottom + 1.2, f"{bottom:.2f}", ha="center", fontsize=10)
    ax.set_xticks(range(5)); ax.set_xticklabels(names, fontsize=10)
    ax.set_ylabel("Cost (bps of paper notional)")
    ax.set_ylim(0, 60)
    ax.grid(axis="x", visible=False)
    ax.set_title("Where the 51 bps went: the unfilled shares cost the most")
    save(fig, f"{MOD}/01-is-waterfall")


# ---------------------------------------------------------------------------
# 01b: impact vs timing risk as a function of horizon (Lesson 4 numbers)
# ---------------------------------------------------------------------------
def diagram_01b():
    X, eta, sigma = 1_000_000, 2.5e-7, 1.0
    T = np.linspace(0.1, 3, 300)
    impact = eta * X**2 / T / 1e3
    risk = sigma * X * np.sqrt(T / 3) / 1e3
    fig, ax = plt.subplots()
    ax.plot(T, impact, color=COLORS["accent"], label="Expected impact cost")
    ax.plot(T, risk, color=COLORS["blue"], label="Timing risk (std dev)")
    ax.set_xlabel("Time taken to trade the order (days)")
    ax.set_ylabel("Thousands of dollars")
    ax.set_ylim(0, 1500)
    ax.text(0.15, 1350, "trade fast:\nimpact dominates", fontsize=10, color=COLORS["accent"], va="top")
    ax.text(2.95, 1350, "trade slow:\nrisk dominates", fontsize=10, color=COLORS["blue"], va="top", ha="right")
    ax.legend(fontsize=10, loc="center right")
    ax.set_title("Sell 1M shares: no speed makes both costs small")
    save(fig, f"{MOD}/01-impact-vs-risk")


# ---------------------------------------------------------------------------
# 02: TWAP vs VWAP schedule over the U-shaped volume profile
# ---------------------------------------------------------------------------
def diagram_02():
    order = 200_000
    vwap = order * PROFILE / 1e3
    twap = order / 13 / 1e3
    x = np.arange(13)
    fig, ax = plt.subplots()
    ax.bar(x, vwap, color=COLORS["accent"], width=0.7, label="VWAP schedule (follows volume)")
    ax.axhline(twap, color=COLORS["blue"], linewidth=2, label="TWAP schedule (flat 15.4k)")
    ax.set_xticks(x[::2]); ax.set_xticklabels(BUCKETS[::2], fontsize=10)
    ax.set_xlabel("Half-hour bucket")
    ax.set_ylabel("Shares traded (thousands)")
    ax.text(0, vwap[0] + 0.8, "24k", ha="center", fontsize=10)
    ax.text(5.5, vwap[5] + 0.8, "9k", ha="center", fontsize=10)
    ax.text(12, vwap[12] + 0.8, "38k", ha="center", fontsize=10)
    ax.set_ylim(0, 44)
    ax.legend(fontsize=10, loc="upper center")
    ax.set_title("200,000 shares: VWAP trades the U, TWAP ignores it")
    save(fig, f"{MOD}/02-twap-vs-vwap-schedule")


# ---------------------------------------------------------------------------
# 03: POV completion on busy / normal / quiet days (Lesson 3, Example 1, no noise)
# ---------------------------------------------------------------------------
def diagram_03():
    adv, order, rate = 2_000_000, 220_000, 0.10
    x = np.arange(14)
    fig, ax = plt.subplots()
    styles = [(1.3, COLORS["accent"], "-", "busy day (x1.3)"),
              (1.0, COLORS["blue"], "-", "normal day"),
              (0.7, COLORS["muted"], "--", "quiet day (x0.7)")]
    for f, c, ls, lab in styles:
        vol = PROFILE * adv * f
        cum = np.minimum(np.concatenate([[0], np.cumsum(rate / (1 - rate) * vol)]), order)
        ax.plot(x, cum / 1e3, color=c, linestyle=ls, label=lab)
    ax.axhline(order / 1e3, color=COLORS["red"], linewidth=1.2, linestyle=":")
    ax.text(0.2, order / 1e3 + 5, "order size 220k", fontsize=10, color=COLORS["red"])
    ax.annotate("quiet day ends ~70%\ndone at the close", xy=(13, 155.6), xytext=(8.6, 30),
                fontsize=10, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xticks([0, 4, 8, 13]); ax.set_xticklabels(["09:30", "11:30", "13:30", "16:00"], fontsize=10)
    ax.set_ylabel("Shares filled (thousands)")
    ax.set_ylim(0, 250)
    ax.legend(fontsize=10, loc="upper left", bbox_to_anchor=(0, 0.9))
    ax.set_title("10% POV: the finish time depends on how busy the day is")
    save(fig, f"{MOD}/03-pov-completion")


# ---------------------------------------------------------------------------
# 04a/b: Almgren-Chriss trajectories and the efficient frontier (Lesson 4, Example 1)
# ---------------------------------------------------------------------------
X, T, N, SIG, ETA = 1_000_000, 1.0, 10, 1.0, 2.5e-7


def ac_traj(lam, t):
    if lam == 0:
        return X * (1 - t / T)
    k = np.sqrt(lam * SIG**2 / ETA)
    return X * np.sinh(k * (T - t)) / np.sinh(k * T)


def ac_cost_risk(lam):
    x = ac_traj(lam, np.linspace(0, T, N + 1))
    n = -np.diff(x)
    tau = T / N
    return ETA * np.sum(n**2) / tau, SIG * np.sqrt(tau * np.sum(x[1:]**2))


def diagram_04a():
    t = np.linspace(0, 1, 200)
    fig, ax = plt.subplots()
    series = [(0, COLORS["muted"], "--", "λ = 0 (TWAP)"),
              (1e-6, COLORS["blue"], "-", "λ = 1e-6"),
              (1e-5, COLORS["accent"], "-", "λ = 1e-5"),
              (1e-4, COLORS["accent"], ":", "λ = 1e-4")]
    for lam, c, ls, lab in series:
        ax.plot(t, 100 * ac_traj(lam, t) / X, color=c, linestyle=ls, label=lab)
    ax.set_xlabel("Time (fraction of the trading day)")
    ax.set_ylabel("Position still held (%)")
    ax.set_ylim(0, 102)
    ax.legend(fontsize=10, loc="upper right")
    ax.set_title("More risk aversion → sell earlier (front-load)")
    save(fig, f"{MOD}/04-ac-trajectories")


def diagram_04b():
    lams = np.logspace(-8, -3.7, 200)
    pts = np.array([ac_cost_risk(l) for l in lams]) / 1e3
    fig, ax = plt.subplots()
    ax.plot(pts[:, 1], pts[:, 0], color=COLORS["accent"])
    marks = [(0, "TWAP", (560, 900)), (1e-6, "λ = 1e-6", (400, 800)),
             (1e-5, "λ = 1e-5", (230, 1450)), (1e-4, "λ = 1e-4", (130, 1900))]
    for lam, lab, pos in marks:
        c, r = np.array(ac_cost_risk(lam)) / 1e3
        ax.scatter([r], [c], color=COLORS["blue"], zorder=3, s=36)
        ax.annotate(f"{lab}\ncost {c:,.0f}k\nrisk {r:,.0f}k", xy=(r, c), xytext=pos,
                    fontsize=10, va="center", ha="left",
                    arrowprops=dict(arrowstyle="-", color=COLORS["muted"], lw=0.8))
    ax.set_xlabel("Risk: std dev of cost (thousands of dollars)")
    ax.set_ylabel("Expected impact cost (thousands of dollars)")
    ax.set_xlim(0, 720); ax.set_ylim(0, 2200)
    ax.set_title("Execution frontier: flat near TWAP, steep near zero risk")
    save(fig, f"{MOD}/04-efficient-frontier")


# ---------------------------------------------------------------------------
# 05a: temporary vs permanent impact (Lesson 5, Step 2 numbers)
# ---------------------------------------------------------------------------
def diagram_05a():
    t_trade = np.linspace(0, 60, 100)
    during = 40 * np.sqrt(t_trade / 60)
    t_after = np.linspace(60, 180, 200)
    after = 25 + 15 * 0.5 ** ((t_after - 60) / 20)
    fig, ax = plt.subplots()
    ax.plot(t_trade, during, color=COLORS["accent"])
    ax.plot(t_after, after, color=COLORS["accent"])
    ax.axvspan(0, 60, color=COLORS["grid"], alpha=0.6)
    ax.axhline(25, color=COLORS["blue"], linestyle="--", linewidth=1.4)
    ax.annotate("", xy=(175, 25), xytext=(175, 0),
                arrowprops=dict(arrowstyle="<->", color=COLORS["blue"], lw=1.2))
    ax.text(171, 12, "permanent\n25 bps", ha="right", va="center", fontsize=10, color=COLORS["blue"])
    ax.annotate("", xy=(62, 40), xytext=(62, 25),
                arrowprops=dict(arrowstyle="<->", color=COLORS["accent"], lw=1.2))
    ax.text(80, 38, "temporary 15 bps\n(reverts)", va="center", fontsize=10, color=COLORS["accent"])
    ax.text(30, 44, "buying", ha="center", fontsize=10, color=COLORS["muted"])
    ax.set_xlabel("Minutes since the metaorder started")
    ax.set_ylabel("Price move vs arrival (bps)")
    ax.set_ylim(0, 48); ax.set_xlim(0, 180)
    ax.set_title("Impact peaks at the end of buying, then partly reverts")
    save(fig, f"{MOD}/05-temporary-vs-permanent")


# ---------------------------------------------------------------------------
# 05b: square-root law vs linear (sigma 2%, Y 0.8)
# ---------------------------------------------------------------------------
def diagram_05b():
    frac = np.linspace(0, 0.10, 300)
    sqrt_imp = 1e4 * 0.8 * 0.02 * np.sqrt(frac)
    lin = 16 * frac / 0.01
    fig, ax = plt.subplots()
    ax.plot(100 * frac, sqrt_imp, color=COLORS["accent"], label="square-root law")
    ax.plot(100 * frac, lin, color=COLORS["blue"], linestyle="--", label="linear (same at 1%)")
    for f, v in [(1, 16), (4, 32)]:
        ax.scatter([f], [v], color=COLORS["accent"], zorder=3, s=36)
        ax.annotate(f"{f}% ADV → {v} bps", xy=(f, v), xytext=(8, -14), textcoords="offset points", fontsize=10)
    ax.set_xlabel("Order size (% of ADV)")
    ax.set_ylabel("Peak impact (bps)")
    ax.set_ylim(0, 80)
    ax.legend(fontsize=10, loc="upper left")
    ax.set_title("4x the size, only 2x the impact (σ = 2%, Y = 0.8)")
    save(fig, f"{MOD}/05-square-root-law")


# ---------------------------------------------------------------------------
# 06a: three layers of an execution system
# ---------------------------------------------------------------------------
def diagram_06a():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    rows = [(4.6, "1. Strategy", "WHAT: buy 200k shares", COLORS["grid"]),
            (2.9, "2. Execution algorithm", "WHEN / HOW MUCH: 3,000 in 2 min", COLORS["grid"]),
            (1.2, "3. Smart order router", "WHERE / HOW: venue, price, order type", None)]
    for y, head, sub, fc in rows:
        box(ax, 1.2, y, 7.6, 1.1, f"{head}\n{sub}", fc=fc or COLORS["grid"], fontsize=10.5,
            ec=COLORS["accent"] if fc is None else None)
    arrow(ax, (5, 4.0), (5, 4.6), color=COLORS["muted"])
    arrow(ax, (5, 2.3), (5, 2.9), color=COLORS["muted"])
    for i, v in enumerate(["Lit A", "Lit B", "Dark pool"]):
        x = 1.6 + i * 2.6
        ax.text(x + 1.0, 0.25, v, ha="center", fontsize=10, color=COLORS["fg"])
        arrow(ax, (x + 1.0, 0.55), (5, 1.2), color=COLORS["accent"], lw=1.2)
    save(fig, f"{MOD}/06-execution-layers")


# ---------------------------------------------------------------------------
# 06b: post vs take as a function of fill probability (Lesson 6, Example 2)
# ---------------------------------------------------------------------------
def diagram_06b():
    p = np.linspace(0, 1, 100)
    post = 2.3 - 3.5 * p
    fig, ax = plt.subplots()
    ax.plot(100 * p, post, color=COLORS["accent"], label="post at bid (expected)")
    ax.axhline(1.3, color=COLORS["blue"], label="take the ask (certain)")
    ax.axhline(0, color=COLORS["muted"], linewidth=0.8)
    ax.scatter([28.6], [1.3], color=COLORS["fg"], zorder=3, s=36)
    ax.annotate("break-even ≈ 29%", xy=(28.6, 1.3), xytext=(34, 2.0), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.scatter([60], [0.2], color=COLORS["accent"], zorder=3, s=36)
    ax.annotate("p = 60%: 0.20¢", xy=(60, 0.2), xytext=(64, 0.8), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Fill probability of the passive order (%)")
    ax.set_ylabel("Cost vs mid (cents/share)")
    ax.legend(fontsize=10, loc="lower left")
    ax.set_title("Posting beats taking only if it fills often enough")
    save(fig, f"{MOD}/06-post-vs-take")


# ---------------------------------------------------------------------------
# 07a: TCA feedback loop
# ---------------------------------------------------------------------------
def diagram_07a():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    box(ax, 0.2, 4.2, 3.4, 1.3, "Pre-trade TCA\nforecast cost,\npick algo/urgency", fontsize=10)
    box(ax, 6.4, 4.2, 3.4, 1.3, "Execution\n+ intraday TCA\n(on schedule?)", fontsize=10)
    box(ax, 6.4, 0.5, 3.4, 1.3, "Post-trade TCA\nmeasure vs\nbenchmark, attribute", fontsize=10)
    box(ax, 0.2, 0.5, 3.4, 1.3, "Recalibrate models\nimpact Y, volume\nprofiles, venues", ec=COLORS["accent"], fontsize=10)
    arrow(ax, (6.3, 4.85), (3.7, 4.85))
    arrow(ax, (8.1, 1.9), (8.1, 4.1))
    arrow(ax, (3.7, 1.15), (6.3, 1.15))
    arrow(ax, (1.9, 4.1), (1.9, 1.9))
    save(fig, f"{MOD}/07-tca-loop")


# ---------------------------------------------------------------------------
# 07b: same orders, two benchmarks (Lesson 7, Example 1)
# ---------------------------------------------------------------------------
def diagram_07b():
    ids = ["o1 buy", "o2 sell", "o3 buy", "o4 sell"]
    is_bps = [15.00, 10.67, 18.29, 15.38]
    vw_bps = [-2.50, -2.67, 6.09, 7.70]
    x = np.arange(4)
    fig, ax = plt.subplots()
    ax.bar(x - 0.2, is_bps, width=0.4, color=COLORS["accent"], label="vs arrival (IS)")
    ax.bar(x + 0.2, vw_bps, width=0.4, color=COLORS["blue"], label="vs interval VWAP")
    ax.axhline(0, color=COLORS["muted"], linewidth=0.8)
    for xi, a, b in zip(x, is_bps, vw_bps):
        ax.text(xi - 0.2, a + 0.5, f"{a:.1f}", ha="center", fontsize=10)
        ax.text(xi + 0.2, b + (0.5 if b > 0 else -1.8), f"{b:.1f}", ha="center", fontsize=10)
    ax.set_xticks(x); ax.set_xticklabels(ids, fontsize=10)
    ax.set_ylabel("Cost (bps, positive = worse)")
    ax.set_ylim(-5, 26)
    ax.legend(fontsize=10, loc="upper left", ncol=2)
    ax.set_title("Same fills, two benchmarks, two different stories")
    save(fig, f"{MOD}/07-benchmarks-compared")


if __name__ == "__main__":
    for fn in [diagram_01a, diagram_01b, diagram_02, diagram_03, diagram_04a, diagram_04b,
               diagram_05a, diagram_05b, diagram_06a, diagram_06b, diagram_07a, diagram_07b]:
        fn()
