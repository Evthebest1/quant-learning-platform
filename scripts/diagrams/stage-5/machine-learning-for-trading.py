import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch

MOD = "stage-5/machine-learning-for-trading"


def box(ax, x, y, w, h, text, fc=None, fontsize=9, ec=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                                linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc or COLORS["grid"]))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def arrow(ax, xy, xytext, color=None):
    ax.annotate("", xy=xy, xytext=xytext, arrowprops=dict(arrowstyle="->", color=color or COLORS["accent"], lw=1.6))


# 01: consecutive 20-day labels share 19 of their 20 days
def diagram_01():
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    for i in range(5):
        ax.barh(i, 20, left=i, height=0.6, color=COLORS["blue"] if i else COLORS["accent"])
        ax.text(i + 20.4, i, f"label on day {i}", va="center", fontsize=9.5, color=COLORS["muted"])
    ax.axvspan(4, 20, color=COLORS["fg"], alpha=0.08)
    ax.text(12, 4.75, "days shared by all five labels", ha="center", fontsize=9.5, color=COLORS["fg"])
    ax.set_ylim(-0.6, 5.2); ax.invert_yaxis(); ax.set_yticks([]); ax.set_xlim(0, 30)
    ax.set_xlabel("Trading day")
    ax.set_title("Next-20-day labels on consecutive days: 19 of 20 days overlap")
    save(fig, f"{MOD}/01-overlapping-labels")


# 02: triple barrier by hand (Example 1), plus the day-3 = 48.4 variant
def diagram_02():
    days = np.arange(6)
    path = [50, 50.8, 49.6, 48.7, 51.5, 52.3]
    alt = [50, 50.8, 49.6, 48.4]
    fig, ax = plt.subplots()
    ax.axhline(52, color=COLORS["blue"], lw=1.2, ls="--")
    ax.axhline(48.5, color=COLORS["red"], lw=1.2, ls="--")
    ax.axvline(5, color=COLORS["muted"], lw=1.2, ls="--")
    ax.text(0.1, 52.15, "upper 52 → +1", color=COLORS["blue"], fontsize=9.5)
    ax.text(0.1, 48.15, "lower 48.5 → −1", color=COLORS["red"], fontsize=9.5)
    ax.text(4.9, 50.2, "vertical\nday 5", ha="right", color=COLORS["muted"], fontsize=9.5)
    ax.plot(days, path, color=COLORS["accent"], marker="o", label="closes: label +1, exit day 5")
    ax.plot(range(4), alt, color=COLORS["red"], marker="o", ls=":", label="day 3 = 48.4: label −1, exit day 3")
    ax.set_xlim(-0.2, 5.6); ax.set_ylim(47.8, 52.8)
    ax.set_xlabel("Day"); ax.set_ylabel("Price")
    ax.set_title("Triple barrier: the first barrier touched sets the label")
    ax.text(4.9, 52.45, "hit day 5: +1", ha="right", fontsize=9.5, color=COLORS["accent"])
    ax.text(3.12, 47.95, "if day 3 = 48.4: −1", fontsize=9.5, color=COLORS["red"])
    save(fig, f"{MOD}/02-triple-barrier")


# 04: the best single split on six points (Example 1)
def diagram_04():
    x = np.array([-1.2, -0.8, -0.3, 0.4, 0.9, 1.5])
    y = np.array([0.4, 0.2, 0.3, -0.5, -0.1, -0.6])
    fig, ax = plt.subplots()
    ax.axhline(0, color=COLORS["muted"], lw=0.8)
    ax.scatter(x, y, color=COLORS["fg"], s=40, zorder=3)
    ax.axvline(0.05, color=COLORS["muted"], ls="--", lw=1.2)
    ax.plot([-1.5, 0.05], [0.3, 0.3], color=COLORS["accent"], lw=2.5)
    ax.plot([0.05, 1.8], [-0.4, -0.4], color=COLORS["blue"], lw=2.5)
    ax.text(-1.45, 0.5, "calm (x < 0.05): predict +0.3%", color=COLORS["accent"], fontsize=9.5)
    ax.text(0.15, -0.28, "turbulent: predict −0.4%", color=COLORS["blue"], fontsize=9.5)
    ax.text(0.2, 0.15, "split: total SSE\n0.895 → 0.16", fontsize=9.5)
    ax.set_xlim(-1.5, 1.8); ax.set_ylim(-0.75, 0.6)
    ax.set_xlabel("Volatility z-score x"); ax.set_ylabel("Next-day return y (%)")
    ax.set_title("A tree's first split: two flat predictions, one per side")
    save(fig, f"{MOD}/04-tree-split")


# 05: purging variable-length labels (Example 1)
def diagram_05():
    t1 = [3, 2, 6, 4, 5, 9, 7, 8, 11, 10, 12, 13]
    role = {5: "test", 6: "test", 7: "test", 2: "purged", 4: "purged", 8: "purged", 9: "purged", 10: "embargo"}
    col = {"train": COLORS["blue"], "test": COLORS["accent"], "purged": COLORS["red"], "embargo": COLORS["muted"]}
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    for i, end in enumerate(t1):
        r = role.get(i, "train")
        ax.barh(i, end - i, left=i, height=0.6, color=col[r])
    ax.axvspan(5, 9, color=COLORS["accent"], alpha=0.1)
    ax.text(7, -1.0, "test labels span days 5–9", ha="center", fontsize=9.5, color=COLORS["accent"])
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=col[r], label=r) for r in col], fontsize=9, loc="upper right")
    ax.set_yticks(range(12)); ax.invert_yaxis(); ax.set_ylim(11.6, -1.6)
    ax.set_xlabel("Day (bar runs from start to exit time)"); ax.set_ylabel("Row")
    ax.set_title("Purging is not one block: rows 2, 4, 8, 9 go; row 3 stays")
    save(fig, f"{MOD}/05-purging-variable-labels")


# 07: reliability diagram (Example 2)
def diagram_07():
    raw = [0.127, 0.306, 0.502, 0.694, 0.881]
    cal = [0.380, 0.462, 0.493, 0.539, 0.626]
    act = [0.377, 0.450, 0.509, 0.504, 0.583]
    fig, ax = plt.subplots()
    ax.plot([0, 1], [0, 1], color=COLORS["muted"], ls="--", lw=1, label="perfect calibration")
    ax.plot(raw, act, color=COLORS["red"], marker="o", label="raw model")
    ax.plot(cal, act, color=COLORS["accent"], marker="o", label="after isotonic calibration")
    ax.annotate("says 0.88,\nwins 58%", xy=(0.881, 0.583), xytext=(0.72, 0.25), fontsize=9.5, color=COLORS["red"],
                arrowprops=dict(arrowstyle="->", color=COLORS["red"], lw=0.8))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_aspect("equal")
    ax.set_xlabel("Predicted win probability"); ax.set_ylabel("Actual win rate")
    ax.set_title("Overconfident raw model vs calibrated")
    ax.legend(fontsize=9, loc="upper left")
    save(fig, f"{MOD}/07-reliability-diagram")


# 08: meta-labeling splits side from size
def diagram_08():
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 3)
    box(ax, 0.1, 1.0, 2.2, 1.1, "Features\nat time t", fc=COLORS["bg"])
    box(ax, 2.9, 1.0, 2.2, 1.1, "Primary model\nside: long/short", ec=COLORS["blue"])
    box(ax, 5.7, 1.0, 2.2, 1.1, "Secondary model\nP(trade wins)", ec=COLORS["accent"])
    box(ax, 8.4, 1.0, 1.5, 1.1, "Size\n(0 = skip)", fc=COLORS["accent"])
    arrow(ax, (2.9, 1.55), (2.3, 1.55)); arrow(ax, (5.7, 1.55), (5.1, 1.55)); arrow(ax, (8.4, 1.55), (7.9, 1.55))
    ax.text(4.0, 0.55, "which way?", ha="center", fontsize=9.5, color=COLORS["blue"])
    ax.text(6.8, 0.55, "how much?", ha="center", fontsize=9.5, color=COLORS["accent"])
    ax.set_title("Meta-labeling: one model picks the side, another the size", fontsize=10)
    save(fig, f"{MOD}/08-meta-labeling-flow")


# 09: population stability index (Example 1)
def diagram_09():
    bins = np.arange(4)
    e = [0.25] * 4
    a = [0.10, 0.20, 0.30, 0.40]
    fig, ax = plt.subplots()
    ax.bar(bins - 0.2, e, 0.4, color=COLORS["muted"], label="training (expected)")
    ax.bar(bins + 0.2, a, 0.4, color=COLORS["accent"], label="last month (live)")
    for i, v in enumerate(a):
        ax.text(i + 0.2, v + 0.01, f"{v:.2f}", ha="center", fontsize=9.5)
    ax.set_xticks(bins, ["Q1 (low vol)", "Q2", "Q3", "Q4 (high vol)"])
    ax.set_ylabel("Share of observations"); ax.set_ylim(0, 0.5)
    ax.set_title("Live volatility drifts to the top bins: PSI ≈ 0.228")
    ax.legend(fontsize=9, loc="upper left")
    save(fig, f"{MOD}/09-psi-bins")


for f in [diagram_01, diagram_02, diagram_04, diagram_05, diagram_07, diagram_08, diagram_09]:
    f()
