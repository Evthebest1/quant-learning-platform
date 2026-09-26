import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch

MOD = "stage-6/case-studies"


def box(ax, x, y, w, h, text, fc=None, fontsize=10, ec=None, color=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                                linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc or COLORS["grid"]))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize,
            color=color or COLORS["fg"])


def arrow(ax, xy, xytext, color=None, lw=1.6, rad=0.0):
    ax.annotate("", xy=xy, xytext=xytext,
                arrowprops=dict(arrowstyle="->", color=color or COLORS["accent"], lw=lw,
                                connectionstyle=f"arc3,rad={rad}"))


def blank(ax, xmax=10, ymax=5):
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, xmax); ax.set_ylim(0, ymax)


# ---------------------------------------------------------------------------
# 01 LTCM: leverage rises as equity falls (Example 1: assets 125, equity 4.7)
# ---------------------------------------------------------------------------
def ltcm_leverage():
    loss = np.linspace(0, 3.5, 300)
    lev = (125 - loss) / (4.7 - loss)
    fig, ax = plt.subplots()
    ax.plot(loss, lev, color=COLORS["accent"])
    for x, lab, dx, dy in [(0, "start: 125/4.7 ≈ 26.6x", 0.25, 12), (2.1, "after 2.1 loss: ≈ 47.3x", -1.9, 25)]:
        y = (125 - x) / (4.7 - x)
        ax.scatter([x], [y], color=COLORS["fg"], zorder=3, s=30)
        ax.annotate(lab, xy=(x, y), xytext=(x + dx, y + dy), fontsize=10, color=COLORS["fg"],
                    arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=0.9))
    ax.set_xlabel("Loss on positions (\\$ billion), no assets sold")
    ax.set_ylabel("Leverage (assets / equity)")
    ax.set_ylim(0, 110)
    ax.set_title("Each loss makes the next one more dangerous")
    save(fig, f"{MOD}/01-ltcm-leverage-rises")


# ---------------------------------------------------------------------------
# 01 LTCM: diversification vanishes as correlation rises (Example 3, n = 20)
# ---------------------------------------------------------------------------
def ltcm_correlation():
    n = 20
    rho = np.linspace(0, 1, 200)
    sig = np.sqrt(n + n * (n - 1) * rho)
    fig, ax = plt.subplots()
    ax.plot(rho, sig, color=COLORS["accent"])
    for r, lab, dx, dy in [(0, "calm, ρ = 0: 4.47s", 0.08, 1.5), (0.5, "crisis, ρ = 0.5: 14.49s", -0.47, 1.5)]:
        y = np.sqrt(n + n * (n - 1) * r)
        ax.scatter([r], [y], color=COLORS["fg"], zorder=3, s=30)
        ax.annotate(lab, xy=(r, y), xytext=(r + dx, y + dy), fontsize=10, color=COLORS["fg"])
    ax.axhline(n, color=COLORS["muted"], linewidth=1, linestyle="--")
    ax.text(0.02, n + 0.5, "ρ = 1: no diversification (20s)", fontsize=10, color=COLORS["muted"])
    ax.set_xlabel("Pairwise correlation ρ between the 20 trades")
    ax.set_ylabel("Portfolio std dev (multiples of s)")
    ax.set_ylim(0, 23)
    ax.set_title("Same 20 positions, 3x the risk")
    save(fig, f"{MOD}/01-ltcm-correlation-risk")


# ---------------------------------------------------------------------------
# 02 Quant Quake: the cascade from Example 2's own simulation
# ---------------------------------------------------------------------------
def quake_cascade():
    gross = np.array([8.0, 6.0, 6.0, 5.0, 4.0])
    trigger = np.array([0.00, 0.06, 0.08, 0.10, 0.15])
    impact, equity, cut = 0.004, np.ones(5), np.zeros(5, dtype=bool)
    rounds = []
    while True:
        sellers = (~cut) & ((1 - equity) >= trigger)
        if not sellers.any():
            break
        sold = (0.5 * gross[sellers]).sum()
        gross[sellers] *= 0.5
        cut |= sellers
        equity -= gross * impact * sold
        rounds.append((np.flatnonzero(sellers), sold, impact * sold, (1 - equity).copy()))
    assert [round(r[1], 1) for r in rounds] == [4.0, 6.0, 4.5]

    fig, ax = plt.subplots(figsize=(6.4, 3.9))
    blank(ax, 10, 6)
    y = 5.6
    for i, (who, sold, move, dd) in enumerate(rounds):
        yb = y - 1.25 - i * 1.75
        names = ", ".join(str(k) for k in who)
        label = f"Fund {names} cuts" if len(who) == 1 else f"Funds {names} cut"
        box(ax, 0.1, yb, 2.8, 1.0, f"{label}\nsells {sold:.1f} gross", fc=COLORS["accent"] if i == 0 else COLORS["grid"],
            color=COLORS["bg"] if i == 0 else COLORS["fg"])
        box(ax, 3.45, yb, 3.1, 1.0, f"spread moves\n{move:.1%} against all")
        box(ax, 7.1, yb, 2.8, 1.0, f"drawdowns now\n{dd.min():.1%} to {dd.max():.1%}", fc=COLORS["bg"])
        arrow(ax, (3.45, yb + 0.5), (2.9, yb + 0.5))
        arrow(ax, (7.1, yb + 0.5), (6.55, yb + 0.5))
        if i < len(rounds) - 1:
            arrow(ax, (1.5, yb - 0.75), (8.5, yb), color=COLORS["muted"], rad=-0.12)
    ax.set_title("One forced seller pushes the others through their triggers", fontsize=10.5)
    save(fig, f"{MOD}/02-quake-deleveraging-cascade")


# ---------------------------------------------------------------------------
# 03 Flash Crash: hot-potato feedback loop (Step 4)
# ---------------------------------------------------------------------------
def flash_loop():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    blank(ax, 10, 5.4)
    box(ax, 0.1, 3.6, 4.0, 1.2, "1. Algorithm sells\n9% of recent volume", fc=COLORS["accent"], color=COLORS["bg"])
    box(ax, 5.9, 3.6, 4.0, 1.2, "2. HFTs buy, then\nresell to each other")
    box(ax, 5.9, 0.6, 4.0, 1.2, "3. Volume bursts\n27,000 traded, net 200")
    box(ax, 0.1, 0.6, 4.0, 1.2, "4. Algorithm sees volume,\nsells faster")
    arrow(ax, (5.9, 4.2), (4.1, 4.2))
    arrow(ax, (7.9, 1.8), (7.9, 3.6))
    arrow(ax, (4.1, 1.2), (5.9, 1.2))
    arrow(ax, (2.2, 3.6), (2.2, 1.8))
    ax.text(5.0, 2.7, "no price or time limit\n→ price falls to find\nreal buyers", ha="center", va="center",
            fontsize=10, color=COLORS["red"])
    ax.set_title("Volume rises, real depth doesn't: the hot-potato loop", fontsize=10.5)
    save(fig, f"{MOD}/03-flash-hot-potato-loop")


# ---------------------------------------------------------------------------
# 03 Flash Crash: fill price along a 20,000-share market sell (Example 2)
# ---------------------------------------------------------------------------
def flash_book():
    shares = np.arange(1, 20001)
    normal = 40.00 - 0.01 * ((shares - 1) // 5000)
    evap = np.where(shares <= 4000, 40.00 - 0.01 * ((shares - 1) // 200), 0.01)
    fig, ax = plt.subplots()
    ax.plot(shares, normal, color=COLORS["blue"], label="Normal book: avg \\$39.985")
    ax.plot(shares, evap, color=COLORS["accent"], label="Evaporated book: avg \\$7.99")
    ax.annotate("depth runs out after 4,000 shares:\nthe rest fills at the \\$0.01 stub", xy=(4000, 0.5),
                xytext=(6500, 14), fontsize=10, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=0.9))
    ax.set_xlabel("Shares of the sell order filled so far")
    ax.set_ylabel("Fill price (\\$)")
    ax.set_ylim(-1, 45)
    ax.legend(loc="center right", fontsize=10)
    ax.set_title("Same quote (\\$40), same order, very different fills")
    save(fig, f"{MOD}/03-flash-evaporated-book")


# ---------------------------------------------------------------------------
# 04 Knight: 8 servers, deployment miss, rollback spreads the fault
# ---------------------------------------------------------------------------
def knight_servers():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    blank(ax, 10, 5)
    rows = [(3.1, "9:30 am", [True] * 7 + [False], "1 server runs Power Peg"),
            (0.6, "After rollback", [False] * 8, "all 8 run Power Peg")]
    for y, title, new, note in rows:
        ax.text(0.0, y + 1.3, title, fontsize=10.5, color=COLORS["fg"], fontweight="bold")
        ax.text(10.0, y + 1.3, note, fontsize=10, color=COLORS["red"], ha="right")
        for i, ok in enumerate(new):
            box(ax, 0.05 + i * 1.25, y, 1.05, 1.0, "new" if ok else "old",
                fc=COLORS["blue"] if ok else COLORS["red"], ec=COLORS["bg"], color=COLORS["bg"])
    ax.text(5.0, 2.6, "reused flag arrives at every server", fontsize=10, color=COLORS["muted"], ha="center")
    ax.set_title("A missed server, then a rollback that spread the fault", fontsize=10.5)
    save(fig, f"{MOD}/04-knight-servers")


# ---------------------------------------------------------------------------
# 05 Volmageddon: 24 months of +5%, then -90% in one day (Example 3)
# ---------------------------------------------------------------------------
def vol_profile():
    m = np.arange(25)
    w = 1.05 ** m
    fig, ax = plt.subplots()
    ax.plot(m, w, color=COLORS["accent"], marker="o", markersize=3)
    ax.plot([24, 24.4], [w[-1], w[-1] * 0.10], color=COLORS["red"], linewidth=2.5)
    ax.scatter([24.4], [w[-1] * 0.10], color=COLORS["red"], zorder=3, s=30)
    ax.axhline(1, color=COLORS["muted"], linewidth=1, linestyle="--")
    ax.annotate(f"peak {w[-1]:.2f}", xy=(24, w[-1]), xytext=(15.5, 3.0), fontsize=10, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=0.9))
    ax.annotate("one day, −90%: 0.32", xy=(24.4, w[-1] * 0.10), xytext=(15.0, 0.25), fontsize=10,
                color=COLORS["red"], arrowprops=dict(arrowstyle="->", color=COLORS["red"], lw=0.9))
    ax.set_xlabel("Month")
    ax.set_ylabel("Value of \\$1 invested")
    ax.set_xlim(-0.5, 26)
    ax.set_ylim(0, 3.6)
    ax.set_title("Short volatility: 24 steady gains, then one day")
    save(fig, f"{MOD}/05-short-vol-profile")


# ---------------------------------------------------------------------------
# 06 Archegos: one client, five partial views (Example 2)
# ---------------------------------------------------------------------------
def archegos_views():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    blank(ax, 10, 5.4)
    for i in range(5):
        x = 0.1 + i * 2.0
        box(ax, x, 3.7, 1.8, 1.3, f"Bank {'ABCDE'[i]}\n48M shares\n8%, 4.8 days", fontsize=8.5)
        arrow(ax, (5.0, 1.9), (x + 0.9, 3.7), color=COLORS["muted"], lw=1.2)
    box(ax, 2.6, 0.4, 4.8, 1.5, "Archegos, in total\n240M shares = 40% of company\n24 days of volume",
        fc=COLORS["accent"], color=COLORS["bg"])
    ax.set_title("Each bank sees a slice; nobody sees the whole", fontsize=10.5)
    save(fig, f"{MOD}/06-archegos-partial-views")


# ---------------------------------------------------------------------------
# 06 Archegos: race to sell (Example 3) — price path by bank, margin line at 48
# ---------------------------------------------------------------------------
def archegos_race():
    fig, ax = plt.subplots()
    colors = [COLORS["blue"], COLORS["accent"], COLORS["red"]]
    for i, (bank, c) in enumerate(zip("ABC", colors)):
        q = np.linspace(0, 30, 50)
        p = 60 - 0.24 * (30 * i + q)
        ax.plot(30 * i + q, p, color=c, linewidth=3)
        avg = p.mean()
        ax.text(30 * i + 15, p[0] + (3.4 if i == 2 else 2.2), f"Bank {bank}\navg \\${avg:.1f}", ha="center", fontsize=10, color=c)
    ax.axhline(48, color=COLORS["muted"], linewidth=1, linestyle="--")
    ax.text(1, 46.4, "margin covers down to \\$48", ha="left", fontsize=10, color=COLORS["muted"])
    ax.fill_between(np.linspace(60, 90, 50), 48, 60 - 0.24 * np.linspace(60, 90, 50),
                    where=60 - 0.24 * np.linspace(60, 90, 50) < 48, color=COLORS["red"], alpha=0.15)
    ax.text(75, 40.5, "C's loss\n\\$180M", ha="center", fontsize=10, color=COLORS["fg"])
    ax.set_xlabel("Hedge shares sold so far (millions)")
    ax.set_ylabel("Stock price (\\$)")
    ax.set_ylim(35, 66)
    ax.set_title("First seller escapes, last seller pays")
    save(fig, f"{MOD}/06-archegos-race-to-sell")


if __name__ == "__main__":
    ltcm_leverage()
    ltcm_correlation()
    quake_cascade()
    flash_loop()
    flash_book()
    knight_servers()
    vol_profile()
    archegos_views()
    archegos_race()
