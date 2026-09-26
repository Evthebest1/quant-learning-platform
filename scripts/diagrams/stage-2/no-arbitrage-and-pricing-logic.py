import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch

MOD = "stage-2/no-arbitrage-and-pricing-logic"


def box(ax, x, y, w, h, text, fc=None, fontsize=9.2, ec=None):
    fc = fc or COLORS["grid"]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                                 linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def arrow(ax, xy, xytext, color=None, lw=1.6, style="->"):
    ax.annotate("", xy=xy, xytext=xytext, arrowprops=dict(arrowstyle=style, color=color or COLORS["accent"], lw=lw))


# ---------------------------------------------------------------------------
# 01: arbitrage trading forces two prices for the same payoff to converge
# ---------------------------------------------------------------------------
def diagram_01():
    steps = np.arange(6)
    ny = 52.00 - (52.00 - 51.70) * (1 - np.exp(-steps / 2))
    eu = 51.40 + (51.70 - 51.40) * (1 - np.exp(-steps / 2))
    fig, ax = plt.subplots()
    ax.plot(steps, ny, color=COLORS["accent"], marker="o", label="New York listing")
    ax.plot(steps, eu, color=COLORS["blue"], marker="o", label="European listing (same shares)")
    ax.axhline(51.70, color=COLORS["muted"], linewidth=1, linestyle="--")
    ax.annotate("traders buy the cheap side,\nsell the expensive side", xy=(1.0, 51.9), xytext=(1.0, 51.9),
                fontsize=8, color=COLORS["fg"], ha="center")
    ax.set_xlabel("Time as arbitrage trading occurs")
    ax.set_ylabel("Price ($)")
    ax.set_title("Identical payoffs converge to one price")
    ax.legend(fontsize=8, loc="lower right")
    save(fig, f"{MOD}/01-price-convergence")


# ---------------------------------------------------------------------------
# 02a: Type 1 vs Type 2 arbitrage — when you collect the free money
# ---------------------------------------------------------------------------
def diagram_02a():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.4))
    for ax, title, today, later in [
        (ax1, "Type 1: money for nothing", "+cash\ntoday", "$0\nguaranteed"),
        (ax2, "Type 2: free lottery ticket", "$0\ntoday", "≥ $0\n(maybe positive)"),
    ]:
        ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 4)
        box(ax, 0.3, 1.2, 4.0, 1.8, today, fc=COLORS["accent"] if "cash" in today else COLORS["bg"])
        box(ax, 5.7, 1.2, 4.0, 1.8, later, fc=COLORS["bg"])
        arrow(ax, (5.7, 2.1), (4.3, 2.1), color=COLORS["muted"])
        ax.set_title(title, fontsize=9.5)
        ax.text(2.3, 3.4, "today", fontsize=8, color=COLORS["muted"], ha="center")
        ax.text(7.7, 3.4, "future", fontsize=8, color=COLORS["muted"], ha="center")
    fig.tight_layout()
    save(fig, f"{MOD}/02-arbitrage-types-timeline")


# ---------------------------------------------------------------------------
# 02b: a two-market arbitrage trade's cash flows
# ---------------------------------------------------------------------------
def diagram_02b():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.6), gridspec_kw={"width_ratios": [2, 1]})
    ax1.bar(["Buy on\nMarket 1", "Sell on\nMarket 2"], [1950, 1956], color=[COLORS["blue"], COLORS["accent"]])
    ax1.set_ylim(1930, 1970)
    for i, v in enumerate([1950, 1956]):
        ax1.annotate(f"${v:,}", xy=(i, v), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5)
    ax1.set_ylabel("$ per ounce of gold")
    ax1.set_title("Both legs", fontsize=9.5)

    ax2.bar(["Net profit"], [6], color=COLORS["blue"])
    ax2.annotate("$6", xy=(0, 6), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5)
    ax2.set_title("Locked in today", fontsize=9.5)
    fig.suptitle("Buy cheap, sell expensive, pocket the gap — today", fontsize=10.5, y=1.02)
    fig.tight_layout()
    save(fig, f"{MOD}/03-two-market-arbitrage")


# ---------------------------------------------------------------------------
# 03a: a replicating portfolio's payoff line sits exactly on the target's
# ---------------------------------------------------------------------------
def diagram_03a():
    S = np.linspace(20, 70, 200)
    target = S + 20
    fig, ax = plt.subplots()
    ax.plot(S, target, color=COLORS["accent"], linewidth=3, label="Target contract: $S_T + 20$")
    ax.plot(S[::12], target[::12], "o", color=COLORS["blue"], markersize=6,
            label="Replicating portfolio: 1 share + cash deposit", zorder=3)
    ax.set_xlabel("Stock price at year-end ($S_T$)")
    ax.set_ylabel("Payoff")
    ax.set_title("A correct replication sits exactly on the target payoff")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/04-replicating-portfolio-match")


# ---------------------------------------------------------------------------
# 03b: a curved payoff can't be matched by a fixed stock+bond line
# ---------------------------------------------------------------------------
def diagram_03b():
    S = np.linspace(0, 10, 200)
    target = S ** 2
    # best straight-line attempt, tangent-ish at S=5
    line = 10 * S - 25
    fig, ax = plt.subplots()
    ax.plot(S, target, color=COLORS["accent"], label=r"Target payoff: $S_T^2$ (a curve)")
    ax.plot(S, line, color=COLORS["blue"], linestyle="--", label="Best fixed stock + bond mix (a line)")
    ax.axvline(5, color=COLORS["grid"], linewidth=1, linestyle=":")
    ax.annotate("only touches at one point —\nmismatched everywhere else", xy=(8, 64), xytext=(3.2, 70),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Stock price at year-end ($S_T$)")
    ax.set_ylabel("Payoff")
    ax.set_title("A fixed stock+bond mix can never replicate a curved payoff")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/05-straight-line-vs-curve")


# ---------------------------------------------------------------------------
# 04: long call, short put = S_T - K, a straight line with no kink
# ---------------------------------------------------------------------------
def diagram_04():
    K = 100
    S = np.linspace(60, 140, 300)
    call = np.maximum(S - K, 0)
    put = np.maximum(K - S, 0)
    combined = call - put
    fig, ax = plt.subplots()
    ax.plot(S, call, color=COLORS["blue"], linestyle="--", linewidth=2.0, label="Call payoff (owned)")
    ax.plot(S, put, color=COLORS["blue"], linestyle="-.", linewidth=2.0, label="Put payoff (owed, since sold)")
    ax.plot(S, combined, color=COLORS["accent"], linewidth=2.5, label=r"Net: call $-$ put $= S_T - K$")
    ax.axvline(K, color=COLORS["grid"], linewidth=1)
    ax.axhline(0, color=COLORS["grid"], linewidth=1)
    ax.set_xlabel("Stock price at expiration ($S_T$)")
    ax.set_ylabel("Payoff")
    ax.set_title("Long call + short put = owning the stock, financed by K")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/06-call-minus-put-equals-forward")


# ---------------------------------------------------------------------------
# 05: cost-of-carry buildup — spot, adjusted for dividends, grown to forward
# ---------------------------------------------------------------------------
def diagram_05():
    fig, ax = plt.subplots(figsize=(6.0, 3.8))
    ax.bar(["Spot\nprice"], [100], color=COLORS["muted"])
    ax.bar(["− PV(dividend)"], [98], color=COLORS["blue"])
    ax.bar(["Forward price\n(×1.05)"], [102.90], color=COLORS["accent"])
    for i, v in enumerate([100, 98, 102.90]):
        ax.annotate(f"${v:.2f}", xy=(i, v), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5)
    ax.set_ylabel("$")
    ax.set_title("Dividends lower the base before financing grows it forward")
    save(fig, f"{MOD}/07-cost-of-carry-buildup")


# ---------------------------------------------------------------------------
# 06: compounding vs. simple interest diverge over time
# ---------------------------------------------------------------------------
def diagram_06():
    years = np.linspace(0, 10, 200)
    compound = 1000 * (1.08) ** years
    simple = 1000 * (1 + 0.08 * years)
    fig, ax = plt.subplots()
    ax.plot(years, compound, color=COLORS["accent"], label="Compound: $1000(1.08)^t$")
    ax.plot(years, simple, color=COLORS["blue"], linestyle="--", label="Simple (wrong): $1000(1+0.08t)$")
    ax.scatter([3], [1000 * 1.08 ** 3], color=COLORS["accent"], zorder=3)
    ax.annotate("year 3: $1,259.71\nvs $1,240 — $19.71 gap", xy=(3, 1259.71), xytext=(3.3, 1100),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Years"); ax.set_ylabel("Future value ($)")
    ax.set_title("Interest-on-interest makes compounding pull away from simple interest")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/08-compound-vs-simple-interest")


# ---------------------------------------------------------------------------
# 07: bond cash flows — nominal payments vs. their discounted present values
# ---------------------------------------------------------------------------
def diagram_07():
    years = ["Year 1", "Year 2", "Year 3", "Year 4"]
    discount_factor = [1 / 1.05 ** t * 100 for t in (1, 2, 3, 4)]
    fig, ax = plt.subplots()
    ax.bar(years, discount_factor, color=COLORS["accent"])
    for i, v in enumerate(discount_factor):
        ax.annotate(f"{v:.1f}%", xy=(i, v), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5)
    ax.set_ylim(0, 100)
    ax.set_ylabel("$1 due that year, worth today (%)")
    ax.set_title("Every extra year of waiting shrinks a cash flow's present value")
    save(fig, f"{MOD}/09-bond-cashflow-discounting")


# ---------------------------------------------------------------------------
# 08: the unifying chain — one argument, applied three times
# ---------------------------------------------------------------------------
def diagram_08():
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 6.2)
    box(ax, 0.3, 4.8, 4.4, 1.0, "Law of One Price\n(the destination)", fc=COLORS["accent"], fontsize=8.8)
    box(ax, 5.3, 4.8, 4.4, 1.0, "Arbitrage\n(the enforcement mechanism)", fc=COLORS["bg"], fontsize=8.8)
    box(ax, 3.0, 3.1, 4.0, 1.0, "Replication\n(the technique)", fontsize=8.8)
    box(ax, 0.1, 0.9, 3.0, 1.2, "Put-call\nparity", fontsize=8.8)
    box(ax, 3.6, 0.9, 3.0, 1.2, "Forward\npricing", fc=COLORS["bg"], fontsize=8.8)
    box(ax, 7.1, 0.9, 2.8, 1.2, "Discounting\ncash flows", fontsize=8.8)
    arrow(ax, (5.3, 5.3), (4.7, 5.3), color=COLORS["muted"])
    arrow(ax, (5.0, 4.1), (5.8, 4.8), color=COLORS["muted"])
    arrow(ax, (1.6, 2.1), (4.0, 3.1), color=COLORS["muted"])
    arrow(ax, (5.1, 2.1), (5.1, 3.1), color=COLORS["muted"])
    arrow(ax, (8.5, 2.1), (6.2, 3.1), color=COLORS["muted"])
    ax.set_title("Every formula in this module is the same argument, applied once", fontsize=10)
    save(fig, f"{MOD}/10-unification-map")


if __name__ == "__main__":
    diagram_01()
    diagram_02a()
    diagram_02b()
    diagram_03a()
    diagram_03b()
    diagram_04()
    diagram_05()
    diagram_06()
    diagram_07()
    diagram_08()
