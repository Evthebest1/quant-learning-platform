import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch

MOD = "stage-2/the-instrument-map"


def box(ax, x, y, w, h, text, fc=None, fontsize=9.5):
    fc = fc or COLORS["grid"]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                                 linewidth=1.2, edgecolor=COLORS["muted"], facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def arrow(ax, xy, xytext, color=None, lw=1.6):
    ax.annotate("", xy=xy, xytext=xytext, arrowprops=dict(arrowstyle="->", color=color or COLORS["accent"], lw=lw))


# ---------------------------------------------------------------------------
# 01: cash vs. derivative — the instrument map's first split
# ---------------------------------------------------------------------------
def diagram_01():
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    ax.axis("off"); ax.grid(False)
    ax.set_xlim(0, 10); ax.set_ylim(0, 5)
    box(ax, 3.4, 3.5, 3.2, 1.0, "Financial instrument", fc=COLORS["bg"])
    box(ax, 0.3, 1.2, 4.2, 1.3, "Cash instrument\nvalue comes from itself\nstock · bond · currency")
    box(ax, 5.5, 1.2, 4.2, 1.3, "Derivative\nvalue derived from an underlying\nforward · future · option · swap",
        fc=COLORS["bg"])
    arrow(ax, (2.4, 2.5), (4.6, 3.5), color=COLORS["accent"])
    arrow(ax, (7.6, 2.5), (5.4, 3.5), color=COLORS["blue"])
    ax.set_title("Every instrument in this module is one of two families", fontsize=10.5)
    save(fig, f"{MOD}/01-cash-vs-derivative-map")


# ---------------------------------------------------------------------------
# 02: ex-dividend date — the mechanical price drop
# ---------------------------------------------------------------------------
def diagram_02():
    days = ["Thu", "Fri", "Mon\n(ex-div)", "Tue"]
    price = [40.0, 40.0, 39.4, 39.4]
    fig, ax = plt.subplots()
    ax.step(range(4), price, where="post", color=COLORS["accent"], linewidth=2)
    ax.scatter(range(4), price, color=COLORS["accent"], zorder=3)
    ax.set_xticks(range(4)); ax.set_xticklabels(days)
    ax.set_ylabel("Provence Utilities, price (€)")
    ax.axvline(1.5, color=COLORS["muted"], linewidth=1, linestyle="--")
    ax.annotate("€0.60 dividend commits to\nleave the company here", xy=(1.9, 39.7), xytext=(0.15, 39.15),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_title("Price drops by ~the dividend on the ex-dividend date")
    save(fig, f"{MOD}/02-ex-dividend-price-drop")


# ---------------------------------------------------------------------------
# 03: priority order — bondholders paid before shareholders (residual claim)
# ---------------------------------------------------------------------------
def diagram_03():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.bar(["Bondholders\n(owed 50)"], [45], color=COLORS["blue"], label="Paid")
    ax.bar(["Bondholders\n(owed 50)"], [5], bottom=[45], color=COLORS["red"], alpha=0.5,
           hatch="//", edgecolor=COLORS["red"], label="Shortfall")
    ax.bar(["Shareholders"], [0], color=COLORS["accent"])
    ax.annotate("shareholders receive €0 —\nnothing is left over", xy=(1, 0), xytext=(0.55, 20),
                fontsize=8.5, color=COLORS["fg"], ha="center",
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_ylabel("€ millions")
    ax.set_title("Nordholm Shipping: 45M in assets, 50M owed to bondholders")
    ax.legend(fontsize=8, loc="upper right")
    save(fig, f"{MOD}/03-priority-order-residual-claim")


# ---------------------------------------------------------------------------
# 04: bond price vs. current yield — the inverse relationship
# ---------------------------------------------------------------------------
def diagram_04():
    coupon = 50
    price = np.linspace(700, 1300, 300)
    yield_ = coupon / price * 100
    fig, ax = plt.subplots()
    ax.plot(price, yield_, color=COLORS["accent"])
    for p, label in [(1000, "face value"), (900, "trading below par")]:
        y = coupon / p * 100
        ax.plot([p], [y], marker="o", color=COLORS["blue"], markersize=5)
        ax.annotate(f"price {p} → yield {y:.2f}%", xy=(p, y), xytext=(p + 15, y + 0.3),
                    fontsize=8, color=COLORS["fg"])
    ax.set_xlabel("Bond price"); ax.set_ylabel("Current yield (%)")
    ax.set_title("Price and yield move in opposite directions (fixed 50 coupon)")
    save(fig, f"{MOD}/04-bond-price-yield-inverse")


# ---------------------------------------------------------------------------
# 05: bid-ask spread on a number line
# ---------------------------------------------------------------------------
def diagram_05():
    fig, ax = plt.subplots(figsize=(6.4, 2.4))
    bid, ask = 1.1050, 1.1052
    ax.hlines(0, bid - 0.0006, ask + 0.0006, color=COLORS["grid"], linewidth=2)
    ax.scatter([bid], [0], color=COLORS["blue"], zorder=3, s=60)
    ax.scatter([ask], [0], color=COLORS["accent"], zorder=3, s=60)
    ax.annotate(f"bid {bid}\ndealer buys EUR from you", xy=(bid, 0), xytext=(bid - 0.00055, 0.55),
                fontsize=8, color=COLORS["fg"], ha="center",
                arrowprops=dict(arrowstyle="->", color=COLORS["blue"], lw=0.8))
    ax.annotate(f"ask {ask}\ndealer sells EUR to you", xy=(ask, 0), xytext=(ask + 0.00005, -0.75),
                fontsize=8, color=COLORS["fg"], ha="center",
                arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=0.8))
    ax.annotate("spread = 0.0002", xy=((bid + ask) / 2, 0), xytext=((bid + ask) / 2, 0.9),
                fontsize=8, color=COLORS["muted"], ha="center")
    ax.set_ylim(-1.2, 1.2); ax.set_yticks([])
    ax.set_xlabel("EUR/USD")
    ax.set_title("The bid-ask spread is the cost of trading")
    save(fig, f"{MOD}/05-bid-ask-spread")


# ---------------------------------------------------------------------------
# 06: cross-rate triangle — triangular arbitrage
# ---------------------------------------------------------------------------
def diagram_06():
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    ax.axis("off"); ax.grid(False)
    ax.set_xlim(0, 10); ax.set_ylim(0, 9)
    box(ax, 0.4, 5.6, 2.2, 1.1, "EUR")
    box(ax, 7.4, 5.6, 2.2, 1.1, "USD", fc=COLORS["bg"])
    box(ax, 3.9, 0.6, 2.2, 1.1, "JPY", fc=COLORS["bg"])
    arrow(ax, (7.4, 6.15), (2.6, 6.15), color=COLORS["accent"])
    ax.text(5, 6.55, "×1.10 (EUR/USD)", ha="center", fontsize=8.5, color=COLORS["accent"])
    arrow(ax, (5.3, 1.7), (7.9, 5.6), color=COLORS["accent"])
    ax.text(7.4, 3.2, "×150\n(USD/JPY)", ha="center", fontsize=8.5, color=COLORS["accent"])
    arrow(ax, (1.3, 5.6), (4.4, 1.7), color=COLORS["blue"])
    ax.text(0.3, 3.0, "market quote:\n168 (vs. 165\ncalculated)", ha="left", fontsize=8.5, color=COLORS["blue"])
    ax.set_title("A quoted rate that beats the calculated chain = arbitrage", fontsize=10)
    save(fig, f"{MOD}/06-cross-rate-triangular-arbitrage")


# ---------------------------------------------------------------------------
# 07: physical vs. financial layers of a commodity market
# ---------------------------------------------------------------------------
def diagram_07():
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.axis("off"); ax.grid(False)
    ax.set_xlim(0, 10); ax.set_ylim(0, 5)
    box(ax, 0.6, 2.7, 8.8, 1.6, "Financial layer: futures, funds — hedgers & speculators\n(far higher trading volume)",
        fc=COLORS["bg"])
    box(ax, 0.6, 0.4, 8.8, 1.6, "Physical layer: real oil, wheat, storage tanks\nproducers & consumers who use the actual good")
    arrow(ax, (5, 2.6), (5, 2.05), color=COLORS["muted"])
    ax.text(5.4, 2.32, "prices flow up", fontsize=8, color=COLORS["muted"])
    ax.set_title("Two layers stacked on the same underlying good", fontsize=10.5)
    save(fig, f"{MOD}/07-physical-vs-financial-layers")


# ---------------------------------------------------------------------------
# 08: carrying cost eats into the naive price gain
# ---------------------------------------------------------------------------
def diagram_08():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    labels = ["Price gain\n(75 → 80)", "Storage\ncost", "Net expected\nprofit"]
    ax.bar(labels[0], 5, color=COLORS["accent"])
    ax.bar(labels[1], 3, bottom=2, color=COLORS["red"], alpha=0.6, hatch="//", edgecolor=COLORS["red"])
    ax.bar(labels[2], 2, color=COLORS["blue"])
    for i, v in enumerate([5, -3, 2]):
        top = [5, 5, 2][i]
        ax.annotate(f"{v:+d}", xy=(i, top), xytext=(0, 4), textcoords="offset points",
                    ha="center", fontsize=8.5, color=COLORS["fg"])
    ax.set_ylabel("$ per barrel")
    ax.set_title("Storage cost turns a \\$5 price gain into a \\$2 real profit")
    save(fig, f"{MOD}/08-carry-cost-waterfall")


# ---------------------------------------------------------------------------
# 09: forward payoff — symmetric, straight-line exposure (long vs. short)
# ---------------------------------------------------------------------------
def diagram_09():
    F = 100
    S = np.linspace(70, 130, 300)
    fig, ax = plt.subplots()
    ax.plot(S, S - F, color=COLORS["accent"], label="Long forward: S − F")
    ax.plot(S, F - S, color=COLORS["blue"], label="Short forward: F − S")
    ax.axhline(0, color=COLORS["grid"], linewidth=1)
    ax.axvline(F, color=COLORS["muted"], linewidth=1, linestyle="--")
    ax.annotate("forward price F=100", xy=(F, 0), xytext=(F + 5, -22), fontsize=8, color=COLORS["muted"],
                arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=0.8))
    ax.set_xlabel("Spot price at delivery (S)"); ax.set_ylabel("Payoff")
    ax.set_title("Forwards: unlimited, symmetric gain or loss both ways")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/09-forward-payoff-symmetric")


# ---------------------------------------------------------------------------
# 10: daily mark-to-market on a margin account
# ---------------------------------------------------------------------------
def diagram_10():
    days = [0, 1, 2]
    balance = [5000, 5020, 4990]
    fig, ax = plt.subplots()
    ax.step(days, balance, where="post", color=COLORS["accent"], linewidth=2, marker="o")
    ax.axhline(5000, color=COLORS["muted"], linewidth=1, linestyle="--", label="Initial margin")
    ax.annotate("+20 gain, credited", xy=(0.5, 5010), fontsize=8, color=COLORS["fg"])
    ax.annotate("−30 loss, debited", xy=(1.4, 4995), fontsize=8, color=COLORS["fg"])
    ax.set_xticks(days); ax.set_xlabel("Day"); ax.set_ylabel("Margin account balance")
    ax.set_title("Futures settle gains and losses in cash, every day")
    ax.legend(fontsize=8, loc="lower left")
    save(fig, f"{MOD}/10-margin-mark-to-market")


# ---------------------------------------------------------------------------
# 11: call and put payoff/profit, with breakeven marked
# ---------------------------------------------------------------------------
def diagram_11():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.6))
    K1, p1 = 100, 4
    S1 = np.linspace(80, 120, 300)
    ax1.plot(S1, np.maximum(S1 - K1, 0), color=COLORS["muted"], linestyle="--", label="Payoff")
    ax1.plot(S1, np.maximum(S1 - K1, 0) - p1, color=COLORS["accent"], label="Profit")
    ax1.axhline(0, color=COLORS["grid"], linewidth=1)
    ax1.axvline(K1 + p1, color=COLORS["blue"], linewidth=1, linestyle=":")
    ax1.annotate(f"breakeven\n{K1+p1}", xy=(K1 + p1, 0), xytext=(K1 + p1 + 2, -8), fontsize=7.5, color=COLORS["blue"])
    ax1.set_title(f"Call, K={K1}, premium={p1}", fontsize=9.5)
    ax1.set_xlabel("Stock price (S)", fontsize=9); ax1.tick_params(labelsize=8)
    ax1.legend(fontsize=7.5, loc="upper left")

    K2, p2 = 55, 3
    S2 = np.linspace(35, 75, 300)
    ax2.plot(S2, np.maximum(K2 - S2, 0), color=COLORS["muted"], linestyle="--", label="Payoff")
    ax2.plot(S2, np.maximum(K2 - S2, 0) - p2, color=COLORS["blue"], label="Profit")
    ax2.axhline(0, color=COLORS["grid"], linewidth=1)
    ax2.axvline(K2 - p2, color=COLORS["accent"], linewidth=1, linestyle=":")
    ax2.annotate(f"breakeven\n{K2-p2}", xy=(K2 - p2, 0), xytext=(K2 - p2 - 18, 6), fontsize=7.5, color=COLORS["accent"])
    ax2.set_title(f"Put, K={K2}, premium={p2}", fontsize=9.5)
    ax2.set_xlabel("Stock price (S)", fontsize=9); ax2.tick_params(labelsize=8)
    ax2.legend(fontsize=7.5, loc="upper right")
    fig.suptitle("Payoff vs. profit: the premium shifts breakeven away from the strike", fontsize=10, y=1.02)
    fig.tight_layout()
    save(fig, f"{MOD}/11-call-put-payoff-breakeven")


# ---------------------------------------------------------------------------
# 12: time value — same intrinsic value, different premium
# ---------------------------------------------------------------------------
def diagram_12():
    fig, ax = plt.subplots()
    labels = ["Option A\n(1 week left)", "Option B\n(6 months left)"]
    intrinsic = [5, 5]
    time_val = [1, 6]
    ax.bar(labels, intrinsic, color=COLORS["blue"], label="Intrinsic value")
    ax.bar(labels, time_val, bottom=intrinsic, color=COLORS["accent"], label="Time value")
    for i, (iv, tv) in enumerate(zip(intrinsic, time_val)):
        ax.annotate(f"premium {iv+tv}", xy=(i, iv + tv), xytext=(0, 4), textcoords="offset points",
                    ha="center", fontsize=8.5, color=COLORS["fg"])
    ax.set_ylabel("Option premium")
    ax.set_title("Same intrinsic value, more time left → more time value")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/12-time-value-vs-time-to-expiry")


# ---------------------------------------------------------------------------
# 13: an interest rate swap — two cash flow legs, notional never moves
# ---------------------------------------------------------------------------
def diagram_13():
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    ax.axis("off"); ax.grid(False)
    ax.set_xlim(0, 10); ax.set_ylim(0, 5)
    box(ax, 0.3, 2.6, 3.4, 1.3, "Fixed-rate payer\npays 3.5% × notional")
    box(ax, 6.3, 2.6, 3.4, 1.3, "Floating-rate payer\npays 5% × notional", fc=COLORS["bg"])
    box(ax, 3.2, 0.3, 3.6, 1.3, "Notional principal: 15M\n(reference only — never exchanged)", fc=COLORS["bg"],
        fontsize=8.5)
    arrow(ax, (3.7, 3.55), (6.3, 3.55), color=COLORS["blue"])
    ax.text(5, 3.75, "net 225,000 (floating owes more)", ha="center", fontsize=7.5, color=COLORS["blue"])
    ax.set_title("A swap: two cash-flow legs on a notional that itself never moves", fontsize=10)
    save(fig, f"{MOD}/13-interest-rate-swap-legs")


if __name__ == "__main__":
    diagram_01()
    diagram_02()
    diagram_03()
    diagram_04()
    diagram_05()
    diagram_06()
    diagram_07()
    diagram_08()
    diagram_09()
    diagram_10()
    diagram_11()
    diagram_12()
    diagram_13()
