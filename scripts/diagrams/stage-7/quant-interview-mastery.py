import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from math import erf, log, sqrt
from matplotlib.patches import Circle, Arc

MOD = "stage-7/quant-interview-mastery"


# 04: distribution of the max of two dice (Example 2)
def diagram_04():
    k = np.arange(1, 7)
    p = (2 * k - 1) / 36
    fig, ax = plt.subplots()
    ax.bar(k, p, color=COLORS["accent"], width=0.6)
    for kk, pp in zip(k, p):
        ax.text(kk, pp + 0.007, f"{2 * kk - 1}/36", ha="center", fontsize=9.5)
    ax.axvline(161 / 36, color=COLORS["blue"], ls="--", lw=1.5)
    ax.text(161 / 36 - 0.08, 0.3, "E[max] = 161/36 ≈ 4.47", ha="right", fontsize=10, color=COLORS["blue"])
    ax.set_xticks(k); ax.set_ylim(0, 0.36)
    ax.set_xlabel("Larger of the two dice"); ax.set_ylabel("Probability")
    ax.set_title("P(max = k) = (2k − 1)/36: the maximum leans high")
    save(fig, f"{MOD}/04-max-of-two-dice")


# 05a: HH state diagram (Steps 1-2)
def diagram_05a():
    fig, ax = plt.subplots(figsize=(6.4, 2.8))
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 4); ax.set_aspect("equal")
    pos = {"S0": (1.6, 1.8), "S1": (5.0, 1.8), "S2": (8.4, 1.8)}
    labels = {"S0": "S₀\nno progress", "S1": "S₁\nlast was H", "S2": "S₂\nHH done"}
    for s, (x, y) in pos.items():
        ax.add_patch(Circle((x, y), 0.95, facecolor=COLORS["accent"] if s == "S2" else COLORS["grid"],
                            edgecolor=COLORS["muted"], lw=1.2))
        ax.text(x, y, labels[s], ha="center", va="center", fontsize=9.5)
    kw = dict(arrowstyle="->", color=COLORS["accent"], lw=1.5)
    ax.annotate("", xy=(4.05, 2.1), xytext=(2.55, 2.1), arrowprops=kw)
    ax.text(3.3, 2.3, "H ½", ha="center", fontsize=10, color=COLORS["accent"])
    ax.annotate("", xy=(7.45, 1.8), xytext=(5.95, 1.8), arrowprops=kw)
    ax.text(6.7, 2.0, "H ½", ha="center", fontsize=10, color=COLORS["accent"])
    kw2 = dict(arrowstyle="->", color=COLORS["blue"], lw=1.5, connectionstyle="arc3,rad=-0.5")
    ax.annotate("", xy=(2.3, 1.1), xytext=(4.3, 1.1), arrowprops=kw2)
    ax.text(3.3, 0.2, "T ½ (back to start)", ha="center", fontsize=10, color=COLORS["blue"])
    ax.annotate("", xy=(1.1, 2.62), xytext=(0.75, 2.3),
                arrowprops=dict(arrowstyle="->", color=COLORS["blue"], lw=1.5, connectionstyle="arc3,rad=-2.2"))
    ax.text(0.35, 3.25, "T ½", ha="center", fontsize=10, color=COLORS["blue"])
    ax.set_title("Flipping until HH: three states are all the memory you need", fontsize=10)
    save(fig, f"{MOD}/05-hh-states")


# 05b: gambler's ruin, win prob 2/3 vs fair, target 4 (Example 2)
def diagram_05b():
    i = np.arange(5)
    edge = (1 - 0.5 ** i) / (1 - 0.5 ** 4)
    fig, ax = plt.subplots()
    ax.plot(i, i / 4, color=COLORS["muted"], marker="o", ls="--", label="fair coin: i/4")
    ax.plot(i, edge, color=COLORS["accent"], marker="o", label="win prob 2/3")
    ax.annotate("start at 2: 4/5", xy=(2, 0.8), xytext=(2.4, 0.55), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xticks(i); ax.set_ylim(-0.05, 1.05)
    ax.set_xlabel("Starting bankroll i (stop at 0 or 4)"); ax.set_ylabel("P(reach 4 before 0)")
    ax.set_title("Gambler's ruin: a 2/3 edge lifts every starting point")
    ax.legend(fontsize=9.5, loc="upper left")
    save(fig, f"{MOD}/05-gamblers-ruin")


# 07: clock at 3:40 (Example 2)
def diagram_07():
    fig, ax = plt.subplots(figsize=(4.2, 4.2))
    ax.axis("off"); ax.grid(False); ax.set_aspect("equal"); ax.set_xlim(-1.4, 1.4); ax.set_ylim(-1.4, 1.4)
    ax.add_patch(Circle((0, 0), 1, fill=False, edgecolor=COLORS["muted"], lw=1.5))
    for h in range(12):
        a = np.radians(90 - 30 * h)
        ax.text(1.15 * np.cos(a), 1.15 * np.sin(a), str(h or 12), ha="center", va="center", fontsize=10,
                color=COLORS["muted"])
    def hand(deg, length, color, lw):
        a = np.radians(90 - deg)
        ax.plot([0, length * np.cos(a)], [0, length * np.sin(a)], color=color, lw=lw, solid_capstyle="round")
    hand(110, 0.55, COLORS["blue"], 4)
    hand(240, 0.85, COLORS["accent"], 2.5)
    # angle arc from the hour hand (110°) clockwise to the minute hand (240°)
    ax.add_patch(Arc((0, 0), 0.6, 0.6, theta1=90 - 240, theta2=90 - 110, color=COLORS["fg"], lw=1.2))
    ax.text(0.05, -0.42, "130°", ha="center", fontsize=11)
    ax.text(0, -1.38, "hour hand 110°, minute hand 240°", ha="center", fontsize=9.5, color=COLORS["fg"])
    ax.set_title("3:40", fontsize=11)
    save(fig, f"{MOD}/07-clock-340")


# 08: sum of two dice, with the quote (Example 1)
def diagram_08():
    s = np.arange(2, 13)
    p = (6 - np.abs(s - 7)) / 36
    fig, ax = plt.subplots()
    ax.bar(s, p, color=COLORS["grid"], edgecolor=COLORS["muted"], width=0.7)
    ax.axvline(7, color=COLORS["fg"], lw=1.2)
    ax.axvline(6.5, color=COLORS["blue"], ls="--", lw=1.5)
    ax.axvline(7.5, color=COLORS["accent"], ls="--", lw=1.5)
    ax.text(6.4, 0.178, "bid 6.5", ha="right", fontsize=10, color=COLORS["blue"])
    ax.text(7.6, 0.178, "ask 7.5", fontsize=10, color=COLORS["accent"])
    ax.text(7, 0.197, "fair 7", ha="center", fontsize=10, bbox=dict(fc=COLORS["bg"], ec="none", pad=1))
    ax.set_xticks(s); ax.set_ylim(0, 0.215)
    ax.set_xlabel("Sum of two dice"); ax.set_ylabel("Probability")
    ax.set_title("Make a market: centre on fair value 7, quote 6.5 at 7.5")
    save(fig, f"{MOD}/08-dice-sum-market")


# 09: regressing both ways (Example 1): slopes 0.8 and 0.45, rho = 0.6
def diagram_09():
    rng = np.random.default_rng(3)
    sx, sy, rho = 1.0, 4 / 3, 0.6
    x = rng.normal(0, sx, 300)
    y = rho * sy / sx * x + rng.normal(0, sy * np.sqrt(1 - rho ** 2), 300)
    g = np.linspace(-3, 3, 10)
    fig, ax = plt.subplots()
    ax.scatter(x, y, s=8, color=COLORS["muted"], alpha=0.6)
    ax.plot(g, 0.8 * g, color=COLORS["accent"], label="y on x: slope 0.8")
    ax.plot(g, g / 0.45, color=COLORS["blue"], label="x on y: slope 0.45 (drawn as 1/0.45 ≈ 2.2)")
    ax.set_xlim(-3, 3); ax.set_ylim(-4, 4)
    ax.set_xlabel("x"); ax.set_ylabel("y")
    ax.set_title("Two regressions, two lines: 0.8 × 0.45 = ρ² = 0.36")
    ax.legend(fontsize=9, loc="upper left")
    save(fig, f"{MOD}/09-two-regressions")


# 11: call price vs strike, inside the no-arbitrage bounds (Step 4)
def diagram_11():
    S, sig, T = 100.0, 0.2, 1.0
    N = lambda z: 0.5 * (1 + erf(z / sqrt(2)))
    K = np.linspace(40, 180, 300)
    C = []
    for k in K:
        d1 = (log(S / k) + 0.5 * sig ** 2 * T) / (sig * sqrt(T))
        C.append(S * N(d1) - k * N(d1 - sig * sqrt(T)))
    fig, ax = plt.subplots()
    ax.plot(K, [S] * len(K), color=COLORS["red"], ls="--", lw=1.2)
    ax.plot(K, np.maximum(S - K, 0), color=COLORS["blue"], ls="--", lw=1.2)
    ax.plot(K, C, color=COLORS["accent"])
    ax.text(178, 95, "upper bound: C ≤ S", ha="right", fontsize=10, color=COLORS["red"])
    ax.text(42, 3, "lower bound:\nmax(S − K, 0)", fontsize=10, color=COLORS["blue"])
    ax.text(118, 18, "call price: falling\nand convex in K", fontsize=10, color=COLORS["accent"])
    ax.set_xlabel("Strike K (spot 100, r = 0)"); ax.set_ylabel("Call price")
    ax.set_title("Call prices must lie between the bounds, falling and convex")
    save(fig, f"{MOD}/11-call-vs-strike")


for f in [diagram_04, diagram_05a, diagram_05b, diagram_07, diagram_08, diagram_09, diagram_11]:
    f()
