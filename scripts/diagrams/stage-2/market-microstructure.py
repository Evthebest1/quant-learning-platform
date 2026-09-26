import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch

MOD = "stage-2/market-microstructure"


def box(ax, x, y, w, h, text, fc=None, fontsize=9.5, ec=None):
    fc = fc or COLORS["grid"]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                                 linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def arrow(ax, xy, xytext, color=None, lw=1.6, style="->"):
    ax.annotate("", xy=xy, xytext=xytext, arrowprops=dict(arrowstyle=style, color=color or COLORS["accent"], lw=lw))


# ---------------------------------------------------------------------------
# 01: price-time priority — time breaks ties, price always wins
# ---------------------------------------------------------------------------
def diagram_01():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 4.6))
    for ax in (ax1, ax2):
        ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 3.0)

    box(ax1, 0.2, 0.3, 2.0, 1.3, "C\n9:30:01\n$50.10", fc=COLORS["accent"])
    box(ax1, 2.6, 0.3, 2.0, 1.3, "D\n9:30:02\n$50.10")
    box(ax1, 5.0, 0.3, 2.0, 1.3, "E\n9:30:03\n$50.10")
    box(ax1, 7.8, 0.3, 2.0, 1.3, "Buyer F\nwants 100", fc=COLORS["bg"])
    ax1.annotate("", xy=(1.2, 1.7), xytext=(8.8, 1.7),
                 arrowprops=dict(arrowstyle="<-", color=COLORS["accent"], lw=1.6,
                                  connectionstyle="arc3,rad=-0.18"))
    ax1.set_title("Same price → earliest order (C) wins the tie", fontsize=10)

    box(ax2, 0.2, 0.3, 2.0, 1.3, "C\n9:30:01\n$50.10")
    box(ax2, 2.6, 0.3, 2.0, 1.3, "D\n9:30:02\n$50.05", fc=COLORS["accent"])
    box(ax2, 5.0, 0.3, 2.0, 1.3, "E\n9:30:03\n$50.10")
    box(ax2, 7.8, 0.3, 2.0, 1.3, "Buyer F\nwants 100", fc=COLORS["bg"])
    ax2.annotate("", xy=(3.6, 1.7), xytext=(8.8, 1.7),
                 arrowprops=dict(arrowstyle="<-", color=COLORS["accent"], lw=1.6,
                                  connectionstyle="arc3,rad=-0.25"))
    ax2.set_title("Better price → D wins despite arriving later", fontsize=10)

    fig.tight_layout()
    save(fig, f"{MOD}/01-price-time-priority")


# ---------------------------------------------------------------------------
# 02a: order book depth — bids vs asks at each price level
# ---------------------------------------------------------------------------
def diagram_02a():
    bid_p, bid_s = [24.50, 24.48, 24.45], [500, 800, 1200]
    ask_p, ask_s = [24.55, 24.58, 24.60], [300, 600, 900]
    fig, ax = plt.subplots()
    # rows from bottom to top: worst bid .. best bid, gap, best ask .. worst ask
    rows = bid_p[::-1] + [None] + ask_p
    sizes = bid_s[::-1] + [0] + ask_s
    colors = [COLORS["blue"]] * 3 + [COLORS["bg"]] + [COLORS["accent"]] * 3
    y = np.arange(len(rows))
    signed = [-s for s in bid_s[::-1]] + [0] + ask_s
    ax.barh(y, signed, color=colors)
    ax.set_yticks(y)
    ax.set_yticklabels([f"${p:.2f}" for p in rows[:3]] + [""] + [f"${p:.2f}" for p in rows[4:]])
    ax.axvline(0, color=COLORS["grid"], linewidth=1)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=COLORS["blue"], label="Bids"), Patch(color=COLORS["accent"], label="Asks")],
              fontsize=8, loc="lower right")
    ax.set_xlabel("Shares (bids left, asks right)")
    ax.set_title("NUVA order book: depth at each price level")
    save(fig, f"{MOD}/02-order-book-depth")


# ---------------------------------------------------------------------------
# 02b: walking down the book — a 1,000-share order across three levels
# ---------------------------------------------------------------------------
def diagram_02b():
    levels = ["$24.55", "$24.58", "$24.60"]
    shares = [300, 600, 100]
    fig, ax = plt.subplots()
    ax.bar(levels, shares, color=COLORS["accent"])
    for i, s in enumerate(shares):
        ax.annotate(f"{s}", xy=(i, s), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5)
    ax.axhline(300, color=COLORS["muted"], linewidth=1, linestyle="--")
    ax.set_ylabel("Shares filled")
    ax.set_title("A 1,000-share order walks through 3 levels — avg $24.573")
    save(fig, f"{MOD}/03-walking-the-book")


# ---------------------------------------------------------------------------
# 03a: an order is three independent choices
# ---------------------------------------------------------------------------
def diagram_03a():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 5)
    box(ax, 0.2, 3.2, 3.0, 1.3, "Trigger?\nimmediate vs. stop price", fontsize=8.8)
    box(ax, 3.5, 3.2, 3.0, 1.3, "Price limit?\nnone (market) vs. limit", fc=COLORS["bg"], fontsize=8.8)
    box(ax, 6.8, 3.2, 3.0, 1.3, "Duration?\nday / GTC / IOC / FOK", fontsize=8.8)
    box(ax, 3.0, 0.6, 4.0, 1.3, "Every order = a combination\nof these three choices", fc=COLORS["bg"])
    arrow(ax, (2.5, 1.9), (1.7, 3.2), color=COLORS["muted"])
    arrow(ax, (4.5, 1.9), (5.0, 3.2), color=COLORS["muted"])
    arrow(ax, (6.5, 1.9), (8.3, 3.2), color=COLORS["muted"])
    ax.set_title("An order type is three independent decisions", fontsize=10.5)
    save(fig, f"{MOD}/04-order-type-decision-tree")


# ---------------------------------------------------------------------------
# 03b: stop-market gap during a fast drop
# ---------------------------------------------------------------------------
def diagram_03b():
    t = [0, 1, 2, 3, 4]
    price = [60.00, 59.00, 58.50, 58.00, 57.40]
    fig, ax = plt.subplots()
    ax.plot(t, price, color=COLORS["accent"], marker="o")
    ax.axhline(58.00, color=COLORS["muted"], linewidth=1, linestyle="--", label="Stop price $58.00")
    ax.scatter([4], [57.40], color=COLORS["red"], zorder=3, s=60)
    ax.annotate("trigger touched here", xy=(3, 58.00), xytext=(0.2, 58.7),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("actual fill: $57.40\n(60¢ worse than the stop)", xy=(4, 57.40), xytext=(0.9, 57.55),
                fontsize=8, color=COLORS["red"], ha="left",
                arrowprops=dict(arrowstyle="->", color=COLORS["red"], lw=0.8,
                                 connectionstyle="arc3,rad=0.25"))
    ax.set_xticks(t); ax.set_xlabel("Ticks as news breaks"); ax.set_ylabel("Price")
    ax.set_title("A stop price is a trigger, not a guaranteed fill")
    ax.legend(fontsize=8, loc="upper right")
    save(fig, f"{MOD}/05-stop-order-gap")


# ---------------------------------------------------------------------------
# 04: spread as % of price — dollar spread can mislead
# ---------------------------------------------------------------------------
def diagram_04():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.4))
    ax1.bar(["LOWP", "HIGHP"], [0.10, 0.40], color=[COLORS["accent"], COLORS["blue"]])
    ax1.set_title("Dollar spread", fontsize=9.5)
    ax1.set_ylabel("$")
    for i, v in enumerate([0.10, 0.40]):
        ax1.annotate(f"${v:.2f}", xy=(i, v), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5)

    ax2.bar(["LOWP", "HIGHP"], [2.02, 0.20], color=[COLORS["accent"], COLORS["blue"]])
    ax2.set_title("Spread as % of mid-price", fontsize=9.5)
    ax2.set_ylabel("%")
    for i, v in enumerate([2.02, 0.20]):
        ax2.annotate(f"{v:.2f}%", xy=(i, v), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5)
    fig.suptitle("HIGHP looks pricier in dollars, but is 10x cheaper to trade", fontsize=10, y=1.02)
    fig.tight_layout()
    save(fig, f"{MOD}/06-spread-pct-comparison")


# ---------------------------------------------------------------------------
# 05a: inventory risk wipes out a day's spread profit
# ---------------------------------------------------------------------------
def diagram_05a():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    labels = ["Spread\nprofit", "Inventory\nloss", "Net\nresult"]
    ax.bar(labels[0], 1200, color=COLORS["accent"])
    ax.bar(labels[1], 75000, color=COLORS["red"], alpha=0.6, hatch="//", edgecolor=COLORS["red"])
    ax.bar(labels[2], 73800, color=COLORS["blue"])
    for i, (v, top) in enumerate([(1200, 1200), (-75000, 75000), (-73800, 73800)]):
        ax.annotate(f"{v:+,}", xy=(i, top), xytext=(0, 4), textcoords="offset points",
                    ha="center", fontsize=8.5, color=COLORS["fg"])
    ax.set_ylabel("$")
    ax.set_title("One unbalanced overnight position erases the day's spread profit")
    save(fig, f"{MOD}/07-inventory-risk-wipeout")


# ---------------------------------------------------------------------------
# 05b: liquid vs. illiquid depth near the best price
# ---------------------------------------------------------------------------
def diagram_05b():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.4), sharey=False)
    ax1.bar(["best ask\n(within 1¢)"], [5000], color=COLORS["accent"])
    ax1.set_title("LIQD (heavily market-made)", fontsize=9)
    ax1.set_ylabel("Shares available")
    ax1.set_ylim(0, 5500)
    ax1.annotate("5,000", xy=(0, 5000), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5)

    ax2.bar(["best ask", "next level\n(+20¢)"], [100, 900], color=[COLORS["blue"], COLORS["muted"]])
    ax2.set_title("THIN (barely market-made)", fontsize=9)
    ax2.set_ylim(0, 5500)
    for i, v in enumerate([100, 900]):
        ax2.annotate(f"{v}", xy=(i, v), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5)
    fig.suptitle("Same 2,000-share order, very different depth to walk through", fontsize=10, y=1.03)
    fig.tight_layout()
    save(fig, f"{MOD}/08-liquid-vs-illiquid-depth")


# ---------------------------------------------------------------------------
# 06: order book re-pricing before a single trade happens
# ---------------------------------------------------------------------------
def diagram_06():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    old_asks = [40.05, 40.10, 40.15]
    new_asks = [44.00, 44.50, 45.00]
    old_bid, new_bid = 40.00, 43.75
    for o, n in zip(old_asks, new_asks):
        ax.annotate("", xy=(1, n), xytext=(0, o), arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=1.4))
    ax.annotate("", xy=(1, new_bid), xytext=(0, old_bid), arrowprops=dict(arrowstyle="->", color=COLORS["blue"], lw=1.6))
    ax.scatter([0] * 3, old_asks, color=COLORS["muted"], zorder=3, s=25)
    ax.scatter([1] * 3, new_asks, color=COLORS["accent"], zorder=3, s=25)
    ax.scatter([0], [old_bid], color=COLORS["muted"], zorder=3, s=25)
    ax.scatter([1], [new_bid], color=COLORS["blue"], zorder=3, s=25)
    ax.set_xlim(-0.4, 1.4); ax.set_xticks([0, 1]); ax.set_xticklabels(["Before earnings", "After earnings"])
    ax.set_ylabel("Price")
    ax.set_title("Good news: sellers pull asks up, buyers push bids up — before one trade")
    save(fig, f"{MOD}/09-book-repricing-on-news")


# ---------------------------------------------------------------------------
# 07: order routing across a fragmented, lit + dark landscape
# ---------------------------------------------------------------------------
def diagram_07():
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 5)
    box(ax, 3.6, 3.4, 2.8, 1.1, "Your broker", fc=COLORS["bg"])
    box(ax, 0.2, 0.6, 2.6, 1.3, "Exchange A (lit)\nask $67.24", fontsize=8.5)
    box(ax, 3.2, 0.6, 2.6, 1.3, "Exchange B (lit)\nask $67.25", fontsize=8.5)
    box(ax, 6.6, 0.6, 3.2, 1.3, "Dark pool\nhidden, mid-priced", fc=COLORS["bg"], fontsize=8.5)
    arrow(ax, (1.5, 1.9), (4.3, 3.4), color=COLORS["accent"])
    ax.text(2.6, 2.7, "best price\n(NBBO)", fontsize=8, color=COLORS["accent"], ha="center")
    arrow(ax, (4.5, 1.9), (4.9, 3.4), color=COLORS["muted"])
    arrow(ax, (8.2, 1.9), (5.6, 3.4), color=COLORS["muted"])
    ax.set_title("A broker routes to whichever venue offers the best price now", fontsize=10)
    save(fig, f"{MOD}/10-venue-routing-map")


# ---------------------------------------------------------------------------
# 08a: decomposing slippage into spread + market impact
# ---------------------------------------------------------------------------
def diagram_08a():
    fig, ax = plt.subplots(figsize=(5.2, 3.8))
    ax.bar(["Total slippage\n$0.17"], [0.05], color=COLORS["blue"], label="Spread cost")
    ax.bar(["Total slippage\n$0.17"], [0.12], bottom=[0.05], color=COLORS["accent"], label="Market impact")
    ax.annotate("$0.05", xy=(0, 0.025), ha="center", fontsize=8.5, color=COLORS["fg"])
    ax.annotate("$0.12", xy=(0, 0.11), ha="center", fontsize=8.5, color=COLORS["fg"])
    ax.set_ylabel("$ per share")
    ax.set_title("Impact is more than 2x the spread cost here")
    ax.legend(fontsize=8, loc="upper right", bbox_to_anchor=(1.5, 1))
    save(fig, f"{MOD}/11-slippage-decomposition")


# ---------------------------------------------------------------------------
# 08b: market impact grows with order size
# ---------------------------------------------------------------------------
def diagram_08b():
    fig, ax = plt.subplots()
    sizes = ["1,000 shares", "4,000 shares"]
    avg_price = [60.00, 60.05]
    ax.bar(sizes, avg_price, color=[COLORS["blue"], COLORS["accent"]])
    ax.set_ylim(59.95, 60.10)
    for i, v in enumerate(avg_price):
        ax.annotate(f"${v:.2f}", xy=(i, v), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5)
    ax.annotate("4x the shares, but the extra 5¢\napplies to all 4,000 = $200 impact", xy=(1, 60.05),
                xytext=(0.15, 60.08), fontsize=8, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_ylabel("Average execution price")
    ax.set_title("Bigger orders walk further into the book")
    save(fig, f"{MOD}/12-impact-vs-order-size")


# ---------------------------------------------------------------------------
# 09a: novation — the clearinghouse steps into the middle
# ---------------------------------------------------------------------------
def diagram_09a():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.2))
    for ax in (ax1, ax2):
        ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 5)

    box(ax1, 0.3, 1.8, 3.0, 1.3, "Buyer")
    box(ax1, 6.7, 1.8, 3.0, 1.3, "Seller")
    ax1.annotate("", xy=(6.7, 2.45), xytext=(3.3, 2.45),
                 arrowprops=dict(arrowstyle="<->", color=COLORS["red"], lw=1.4, linestyle="--"))
    ax1.text(5, 2.9, "direct exposure\nto a stranger", fontsize=8, color=COLORS["red"], ha="center")
    ax1.set_title("Without a clearinghouse", fontsize=9.5)

    box(ax2, 0.1, 1.8, 2.6, 1.3, "Buyer")
    box(ax2, 3.7, 1.8, 2.6, 1.3, "Clearing-\nhouse", fc=COLORS["bg"])
    box(ax2, 7.3, 1.8, 2.6, 1.3, "Seller")
    ax2.annotate("", xy=(3.7, 2.45), xytext=(2.7, 2.45), arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=1.4))
    ax2.annotate("", xy=(7.3, 2.45), xytext=(6.3, 2.45), arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=1.4))
    ax2.set_title("With novation", fontsize=9.5)
    fig.tight_layout()
    save(fig, f"{MOD}/13-novation")


# ---------------------------------------------------------------------------
# 09b: T+1 settlement timeline
# ---------------------------------------------------------------------------
def diagram_09b():
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 3)
    box(ax, 0.3, 0.6, 4.2, 1.6, "Monday\nExecution + clearing\n(match confirmed, novation)", fontsize=8.8)
    box(ax, 5.3, 0.6, 4.2, 1.6, "Tuesday (T+1)\nSettlement\nshares & cash actually move", fc=COLORS["bg"],
        fontsize=8.8)
    arrow(ax, (5.3, 1.4), (4.5, 1.4), color=COLORS["accent"])
    ax.set_title("A trade is agreed on T, but only finishes on T+1", fontsize=10.5)
    save(fig, f"{MOD}/14-settlement-timeline")


if __name__ == "__main__":
    diagram_01()
    diagram_02a()
    diagram_02b()
    diagram_03a()
    diagram_03b()
    diagram_04()
    diagram_05a()
    diagram_05b()
    diagram_06()
    diagram_07()
    diagram_08a()
    diagram_08b()
    diagram_09a()
    diagram_09b()
