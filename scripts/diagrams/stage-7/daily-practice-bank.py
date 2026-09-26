import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle

MOD = "stage-7/daily-practice-bank"


def box(ax, x, y, w, h, text, fc=None, fontsize=10, ec=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc or COLORS["grid"]))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def arrow(ax, xy, xytext, label=None, color=None):
    ax.annotate("", xy=xy, xytext=xytext, arrowprops=dict(arrowstyle="->", color=color or COLORS["muted"], lw=1.4))
    if label:
        mx, my = (xy[0] + xytext[0]) / 2, (xy[1] + xytext[1]) / 2
        ax.text(mx, my + 0.12, label, ha="center", va="bottom", fontsize=10, color=COLORS["muted"])


# 02: two-dice grid, prime sums highlighted
def dice_prime_grid():
    primes = {2, 3, 5, 7, 11}
    fig, ax = plt.subplots(figsize=(4.6, 4.6))
    ax.grid(False)
    for d1 in range(1, 7):
        for d2 in range(1, 7):
            s = d1 + d2
            hit = s in primes
            ax.add_patch(Rectangle((d1 - 0.5, d2 - 0.5), 0.94, 0.94, facecolor=COLORS["accent"] if hit else COLORS["grid"],
                                   edgecolor="none"))
            ax.text(d1 - 0.03, d2 - 0.03, str(s), ha="center", va="center", fontsize=11,
                    color=COLORS["bg"] if hit else COLORS["muted"], fontweight="bold" if hit else "normal")
    ax.set_xlim(0.4, 6.6); ax.set_ylim(0.4, 6.6)
    ax.set_xticks(range(1, 7)); ax.set_yticks(range(1, 7))
    ax.set_xlabel("First die"); ax.set_ylabel("Second die")
    ax.set_aspect("equal")
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_title("Prime sums: 15 of 36 cells", fontsize=11)
    save(fig, f"{MOD}/02-dice-prime-sums")


# 02: Bayes on 1,000 ideas
def bayes_ideas_tree():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 5)
    box(ax, 0.1, 2.0, 1.8, 1.0, "1,000\nideas")
    box(ax, 3.2, 3.3, 2.0, 1.0, "50 real", fc=COLORS["bg"])
    box(ax, 3.2, 0.7, 2.0, 1.0, "950 no edge", fc=COLORS["bg"])
    arrow(ax, (3.2, 3.8), (1.9, 2.7), "5%")
    arrow(ax, (3.2, 1.2), (1.9, 2.3), "95%")
    box(ax, 6.6, 3.9, 3.2, 0.8, "40 flagged", fc=COLORS["accent"], ec=COLORS["accent"])
    box(ax, 6.6, 2.9, 3.2, 0.8, "10 missed")
    box(ax, 6.6, 1.3, 3.2, 0.8, "95 flagged", fc=COLORS["blue"], ec=COLORS["blue"])
    box(ax, 6.6, 0.3, 3.2, 0.8, "855 not flagged")
    arrow(ax, (6.6, 4.3), (5.2, 3.9), "80%")
    arrow(ax, (6.6, 3.3), (5.2, 3.7))
    arrow(ax, (6.6, 1.7), (5.2, 1.3), "10%")
    arrow(ax, (6.6, 0.7), (5.2, 1.1))
    ax.text(5.0, -0.2, "P(real | flagged) = 40 / (40 + 95) ≈ 0.30", ha="center", fontsize=11, color=COLORS["fg"])
    save(fig, f"{MOD}/02-bayes-flagged-ideas")


# 03: Kelly growth curve, even money, p = 0.55
def kelly_growth():
    p = 0.55
    f = np.linspace(0, 0.3, 400)
    g = p * np.log1p(f) + (1 - p) * np.log1p(-f)
    fig, ax = plt.subplots()
    ax.plot(f * 100, g, color=COLORS["accent"])
    ax.axhline(0, color=COLORS["muted"], lw=1)
    gk = p * np.log(1.1) + (1 - p) * np.log(0.9)
    g25 = p * np.log(1.25) + (1 - p) * np.log(0.75)
    ax.scatter([10], [gk], color=COLORS["accent"], zorder=3)
    ax.scatter([25], [g25], color=COLORS["red"], zorder=3)
    ax.annotate(f"Kelly 10%: g ≈ {gk:.4f}", xy=(10, gk), xytext=(1, -0.006), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate(f"25%: g ≈ {g25:.4f}", xy=(25, g25), xytext=(13, -0.009), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.fill_between(f * 100, g, 0, where=g < 0, color=COLORS["red"], alpha=0.2)
    ax.set_xlabel("Fraction of bankroll bet (%)")
    ax.set_ylabel("Expected log growth per bet")
    ax.set_title("Even-money bet, p = 0.55: growth peaks at Kelly", fontsize=11)
    save(fig, f"{MOD}/03-kelly-growth-curve")


# 04: geometric vs arithmetic mean on a log scale
def geometric_mean_logscale():
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    ax.set_xscale("log")
    ax.set_xlim(5e3, 2e6); ax.set_ylim(-1, 1.4)
    ax.grid(False); ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.hlines(0, 1e4, 1e6, color=COLORS["muted"], lw=3)
    pts = [(1e4, "lower\n10,000", COLORS["muted"]), (1e6, "upper\n1,000,000", COLORS["muted"]),
           (1e5, "geometric mean\n100,000", COLORS["accent"]), (505_000, "ordinary average\n505,000", COLORS["blue"])]
    for x, lab, c in pts:
        ax.scatter([x], [0], s=80, color=c, zorder=3)
        up = c != COLORS["muted"]
        ax.text(x, 0.35 if up else -0.35, lab, ha="center", va="bottom" if up else "top", fontsize=10, color=c if up else COLORS["fg"])
    ax.text(3.16e4, -0.18, "×10", ha="center", va="top", fontsize=10, color=COLORS["muted"])
    ax.text(3.16e5, -0.18, "×10", ha="center", va="top", fontsize=10, color=COLORS["muted"])
    ax.set_xlabel("Value (log scale)")
    ax.set_title("On a log scale, the geometric mean sits in the middle", fontsize=11)
    save(fig, f"{MOD}/04-geometric-mean-log-scale")


# 06: Simpson's paradox win rates
def simpsons_bars():
    groups = ["Calm", "Volatile", "Overall"]
    a = [60.0, 30.0, 37.5]
    b = [170 / 3, 25.0, 48.75]
    x = np.arange(3); w = 0.36
    fig, ax = plt.subplots()
    ba = ax.bar(x - w / 2, a, w, color=COLORS["accent"], label="A (mostly volatile days)")
    bb = ax.bar(x + w / 2, b, w, color=COLORS["blue"], label="B (mostly calm days)")
    labels = (["60%", "30%", "37.5%"], ["56.7%", "25%", "48.75%"])
    for bars, labs in zip((ba, bb), labels):
        for r, lab in zip(bars, labs):
            ax.text(r.get_x() + r.get_width() / 2, r.get_height() + 1, lab, ha="center", fontsize=10)
    ax.set_xticks(x); ax.set_xticklabels(groups)
    ax.set_ylabel("Win rate (%)"); ax.set_ylim(0, 75)
    ax.legend(fontsize=10, loc="upper right")
    ax.set_title("A wins in each regime, B wins overall", fontsize=11)
    save(fig, f"{MOD}/06-simpsons-paradox")


# 06: diversification floor
def diversification_floor():
    sigma, rho = 0.30, 0.3
    n = np.arange(1, 51)
    vol = np.sqrt(sigma**2 * (rho + (1 - rho) / n))
    floor = np.sqrt(sigma**2 * rho)
    fig, ax = plt.subplots()
    ax.plot(n, vol * 100, color=COLORS["accent"])
    ax.axhline(floor * 100, color=COLORS["muted"], lw=1, ls="--")
    ax.text(50, floor * 100 - 0.4, f"floor ≈ {floor*100:.1f}%", ha="right", va="top", fontsize=10, color=COLORS["muted"])
    v20 = vol[19] * 100
    ax.scatter([20], [v20], color=COLORS["accent"], zorder=3)
    ax.annotate(f"20 stocks: {v20:.1f}%", xy=(20, v20), xytext=(24, 22), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Number of stocks (equal weight)")
    ax.set_ylabel("Portfolio volatility (%)")
    ax.set_ylim(14, 31)
    ax.set_title("σ = 30%, ρ = 0.3: volatility flattens toward a floor", fontsize=11)
    save(fig, f"{MOD}/06-diversification-floor")


# 08: long straddle P&L at expiry, S=120, cost 6
def straddle_pnl():
    S = np.linspace(100, 140, 400)
    pnl = np.abs(S - 120) - 6
    fig, ax = plt.subplots()
    ax.plot(S, pnl, color=COLORS["accent"])
    ax.fill_between(S, pnl, 0, where=pnl < 0, color=COLORS["red"], alpha=0.25)
    ax.axhline(0, color=COLORS["muted"], lw=1)
    for be in (114, 126):
        ax.scatter([be], [0], color=COLORS["fg"], zorder=3)
        ax.annotate(f"breakeven {be}", xy=(be, 0), xytext=(be, 5), ha="center", fontsize=10,
                    arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("max loss 6 at 120", xy=(120, -6), xytext=(128, -5), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Stock price at expiry"); ax.set_ylabel("P&L per share")
    ax.set_title("Long 120 straddle bought for 6", fontsize=11)
    save(fig, f"{MOD}/08-straddle-breakevens")


# 08: short 100/105 call spread sold at 5.30
def call_spread_arb():
    S = np.linspace(90, 115, 400)
    payout = np.clip(S - 100, 0, 5)
    pnl = 5.30 - payout
    fig, ax = plt.subplots()
    ax.plot(S, pnl, color=COLORS["accent"])
    ax.axhline(0, color=COLORS["muted"], lw=1)
    ax.fill_between(S, pnl, 0, color=COLORS["accent"], alpha=0.15)
    ax.annotate("keep 5.30 below 100", xy=(95, 5.30), xytext=(92, 3.2), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("still +0.30 above 105", xy=(110, 0.30), xytext=(106.5, 2.0), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    for k in (100, 105):
        ax.axvline(k, color=COLORS["grid"], lw=1, ls="--")
    ax.set_ylim(-0.8, 6.2)
    ax.set_xlabel("Stock price at expiry"); ax.set_ylabel("P&L per spread")
    ax.set_title("Sell the 100/105 call spread at 5.30: P&L never below 0", fontsize=11)
    save(fig, f"{MOD}/08-call-spread-arbitrage")


if __name__ == "__main__":
    dice_prime_grid()
    bayes_ideas_tree()
    kelly_growth()
    geometric_mean_logscale()
    simpsons_bars()
    diversification_floor()
    straddle_pnl()
    call_spread_arb()
