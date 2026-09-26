import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from math import comb
from matplotlib.patches import FancyBboxPatch, Patch

MOD = "stage-6/how-trading-desks-actually-work"
plt.rcParams["axes.axisbelow"] = True  # grid behind bars


def box(ax, x, y, w, h, text, fc=None, fontsize=10, ec=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc or COLORS["grid"]))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def arrow(ax, xy, xytext, color=None, lw=1.6):
    ax.annotate("", xy=xy, xytext=xytext, arrowprops=dict(arrowstyle="->", color=color or COLORS["accent"], lw=lw))


def blank(ax, w=10, h=5):
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, w); ax.set_ylim(0, h)


def waterfall(ax, labels, deltas, total_idx, colors, fmt):
    """deltas: signed steps; indices in total_idx are drawn from 0 as totals."""
    level = 0
    for i, (lab, d) in enumerate(zip(labels, deltas)):
        if i in total_idx:
            bottom, height, level = 0, d, d
        else:
            bottom, height = (level, d) if d >= 0 else (level + d, -d)
            level += d
        ax.bar(i, height, bottom=bottom, color=colors[i], width=0.62)
        top = bottom + height
        ax.text(i, top, fmt(d), ha="center", va="bottom", fontsize=10, color=COLORS["fg"])
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, fontsize=10)


# ---------------------------------------------------------------------------
# L1 Ex1: "2 and 20" — where the $60m gross profit goes
# ---------------------------------------------------------------------------
def l1_fee_waterfall():
    fig, ax = plt.subplots()
    labels = ["Gross\nprofit", "Mgmt fee\n(2% AUM)", "Perf. fee\n(20%)", "Investors\nkeep"]
    deltas = [60, -10, -10, 40]
    cols = [COLORS["accent"], COLORS["red"], COLORS["red"], COLORS["blue"]]
    waterfall(ax, labels, deltas, {0, 3}, cols, lambda d: f"\\${abs(d)}m")
    ax.set_ylim(0, 70)
    ax.set_ylabel("\\$ millions")
    ax.set_title("\\$500m fund, 12% gross: one third of the profit goes to fees", fontsize=10.5)
    save(fig, f"{MOD}/01-fee-waterfall")


# ---------------------------------------------------------------------------
# L1 Ex3: same $10bn, three fee models, good year vs flat year
# ---------------------------------------------------------------------------
def l1_revenue_compare():
    fig, ax = plt.subplots()
    names = ["Index fund\n0.05%", "Active fund\n0.75%", "Hedge fund\n2 and 20"]
    good = [5, 75, 360]
    flat = [5, 75, 200]
    x = np.arange(3)
    ax.bar(x - 0.2, good, 0.38, color=COLORS["accent"], label="10% gross year")
    ax.bar(x + 0.2, flat, 0.38, color=COLORS["blue"], label="Flat year")
    for i in range(3):
        ax.text(i - 0.2, good[i] + 6, f"{good[i]}", ha="center", fontsize=10)
        ax.text(i + 0.2, flat[i] + 6, f"{flat[i]}", ha="center", fontsize=10)
    ax.set_xticks(x); ax.set_xticklabels(names, fontsize=10)
    ax.set_ylim(0, 400)
    ax.set_ylabel("Annual revenue (\\$ millions)")
    ax.set_title("Revenue on the same \\$10bn of assets", fontsize=10.5)
    ax.legend(fontsize=10, loc="upper left")
    save(fig, f"{MOD}/01-revenue-by-fee-model")


# ---------------------------------------------------------------------------
# L2 Step 8: one client request passes through five roles
# ---------------------------------------------------------------------------
def l2_roles_flow():
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    blank(ax, 10, 6.4)
    steps = [
        ("1  Sales", "hears the client wants cheap downside protection"),
        ("2  Structurer", "proposes a put spread and prices it"),
        ("3  Desk quant", "model values the options off the vol surface"),
        ("4  Trader", "sets the final price, executes, hedges"),
        ("5  Quant dev", "systems book the trade, update risk and P&L"),
    ]
    for i, (role, what) in enumerate(steps):
        y = 5.2 - i * 1.25
        fc = COLORS["accent"] if "Trader" in role else COLORS["grid"]
        box(ax, 0.1, y, 2.6, 0.85, role, fc=fc)
        ax.text(3.0, y + 0.425, what, va="center", fontsize=10, color=COLORS["fg"])
        if i < 4:
            arrow(ax, (1.4, y - 0.38), (1.4, y - 0.02))
    save(fig, f"{MOD}/02-roles-on-one-trade")


# ---------------------------------------------------------------------------
# L2 Ex2: structurer's margin — what the client's $10m buys
# ---------------------------------------------------------------------------
def l2_structurer_margin():
    fig, ax = plt.subplots()
    parts = [("Zero-coupon bond", 9.60, COLORS["blue"]),
             ("Index calls (60% part.)", 0.33, COLORS["accent"]),
             ("Bank margin", 0.07, COLORS["muted"])]
    left = 0
    for name, v, c in parts:
        ax.barh(0, v, left=left, color=c, height=0.5, label=f"{name}: \\${v:.2f}m")
        left += v
    ax.axvline(10, color=COLORS["fg"], lw=1, ls="--")
    ax.text(10, 0.42, "client pays \\$10m", ha="right", fontsize=10)
    ax.set_xlim(9.0, 10.1)
    ax.set_ylim(-0.6, 0.6)
    ax.set_yticks([])
    ax.set_xlabel("\\$ millions (axis starts at 9)")
    ax.set_title("Capital-protected note: bond + calls + margin = price", fontsize=10.5)
    ax.legend(fontsize=10, loc="lower left", bbox_to_anchor=(0, -0.02))
    save(fig, f"{MOD}/02-structurer-margin")


# ---------------------------------------------------------------------------
# L3: trade lifecycle across the three offices, T to T+1
# ---------------------------------------------------------------------------
def l3_trade_lifecycle():
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    blank(ax, 10, 6)
    lanes = [("Front", 4.6), ("Middle", 2.9), ("Back", 1.2)]
    for name, y in lanes:
        ax.axhline(y - 0.75, color=COLORS["grid"], lw=1, xmin=0.0, xmax=1.0)
        ax.text(0.05, y, name, fontsize=10, color=COLORS["muted"], va="center")
    w, h = 1.85, 0.95
    nodes = {
        "exec": (1.2, 4.6, "Pre-trade\ncheck + execute", COLORS["accent"]),
        "book": (3.2, 4.6, "Book the\ntrade", None),
        "conf": (3.2, 1.2, "Confirm with\ncounterparty", None),
        "clear": (5.2, 1.2, "Clear\n(CCP, margin)", None),
        "settle": (7.2, 1.2, "Settle DvP\n(T+1)", COLORS["blue"]),
        "val": (5.2, 2.9, "Mark + IPV,\nofficial P&L", None),
        "rec": (7.2, 2.9, "Reconcile\nvs custodian", None),
    }
    for k, (x, y, t, fc) in nodes.items():
        box(ax, x, y - h / 2, w, h, t, fc=fc, fontsize=8.5)

    def link(a, b):
        xa, ya = nodes[a][:2]; xb, yb = nodes[b][:2]
        if ya == yb:
            arrow(ax, (xb, yb), (xa + w, ya))
        else:
            arrow(ax, (xb + w / 2, yb + (h / 2 if yb < ya else -h / 2)), (xa + w / 2, ya - h / 2 if yb < ya else ya + h / 2))
    link("exec", "book"); link("book", "conf"); link("conf", "clear"); link("clear", "settle")
    arrow(ax, (5.2 + w / 2, 2.9 + h / 2), (3.2 + w, 4.6 - 0.2), color=COLORS["muted"])
    link("val", "rec")
    arrow(ax, (7.2 + w / 2, 2.9 - h / 2), (7.2 + w / 2, 1.2 + h / 2), color=COLORS["muted"])
    ax.text(2.0, 5.55, "Trade date T", fontsize=10, ha="center", color=COLORS["fg"])
    ax.text(8.0, 5.55, "Settlement T+1", fontsize=10, ha="center", color=COLORS["fg"])
    arrow(ax, (7.0, 5.55), (3.0, 5.55), color=COLORS["muted"], lw=1.2)
    save(fig, f"{MOD}/03-trade-lifecycle")


# ---------------------------------------------------------------------------
# L4 Ex1: P&L explain waterfall
# ---------------------------------------------------------------------------
def l4_pnl_explain():
    fig, ax = plt.subplots()
    labels = ["Delta", "Gamma", "Vega", "Theta", "Predicted", "Unexpl.", "Actual"]
    d = [100, 4, -30, -15, 59, 5, 64]
    level = 0
    for i, v in enumerate(d):
        if labels[i] in ("Predicted", "Actual"):
            b, hgt, c = 0, v, COLORS["blue"]
            level = v
        else:
            b, hgt = (level, v) if v >= 0 else (level + v, -v)
            c = COLORS["accent"] if v >= 0 else COLORS["red"]
            if labels[i] == "Unexpl.":
                c = COLORS["muted"]
            level += v
        ax.bar(i, hgt, bottom=b, color=c, width=0.62)
        sign = "+" if v > 0 and labels[i] not in ("Predicted", "Actual") else ("−" if v < 0 else "")
        ax.text(i, b + hgt + 1.5, f"{sign}{abs(v)}", ha="center", fontsize=10)
    ax.set_xticks(range(len(labels))); ax.set_xticklabels(labels, fontsize=10)
    ax.set_ylim(0, 115)
    ax.set_ylabel("\\$ thousands")
    ax.set_title("Stock +\\$2, vol −1 pt: long delta drove the day", fontsize=10.5)
    save(fig, f"{MOD}/04-pnl-explain")


# ---------------------------------------------------------------------------
# L4 Step 4 / Ex3: Basel traffic light on the binomial exception count
# ---------------------------------------------------------------------------
def l4_traffic_light():
    n, p = 250, 0.01
    k = np.arange(0, 13)
    pmf = np.array([comb(n, int(i)) * p**i * (1 - p)**(n - i) for i in k])
    cols = ["#5cb85c" if i <= 4 else ("#e5c14b" if i <= 9 else COLORS["red"]) for i in k]
    fig, ax = plt.subplots()
    ax.bar(k, pmf * 100, color=cols, width=0.75)
    ax.annotate("Example 3:\n7 exceptions", xy=(7, pmf[7] * 100 + 0.3), xytext=(8.3, 12),
                fontsize=10, arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.9))
    ax.axvline(2.5, color=COLORS["fg"], lw=1, ls="--")
    ax.text(2.6, 25.5, "expected 2.5", fontsize=10)
    ax.set_xticks(k)
    ax.set_xlabel("VaR exceptions in 250 days (99% model that is correct)")
    ax.set_ylabel("Probability (%)")
    ax.set_ylim(0, 28)
    ax.legend(handles=[Patch(color="#5cb85c", label="Green 0–4"), Patch(color="#e5c14b", label="Yellow 5–9"),
                       Patch(color=COLORS["red"], label="Red 10+")], fontsize=10, loc="upper right")
    ax.set_title("A correct model almost never shows 7+ exceptions", fontsize=10.5)
    save(fig, f"{MOD}/04-var-traffic-light")


# ---------------------------------------------------------------------------
# L5 Step 1 / Ex1: research funnel 200 -> 3
# ---------------------------------------------------------------------------
def l5_funnel():
    stages = ["Ideas", "Pass backtest\n(10%)", "Pass review\n(30%)", "Survive\nincubation (50%)"]
    vals = [200, 20, 6, 3]
    fig, ax = plt.subplots()
    y = np.arange(len(stages))[::-1]
    ax.barh(y, vals, color=[COLORS["muted"], COLORS["blue"], COLORS["blue"], COLORS["accent"]], height=0.6)
    for yi, v in zip(y, vals):
        ax.text(v + 3, yi, f"{v}", va="center", fontsize=10)
    ax.set_yticks(y); ax.set_yticklabels(stages, fontsize=10)
    ax.set_xlim(0, 220)
    ax.set_xlabel("Number of ideas left")
    ax.grid(axis="y", visible=False)
    ax.set_title("200 ideas in, 3 live strategies out", fontsize=10.5)
    save(fig, f"{MOD}/05-research-funnel")


# ---------------------------------------------------------------------------
# L5 Ex3: capacity — profit(Q) = 100 Q (10 - 0.4 Q)
# ---------------------------------------------------------------------------
def l5_capacity():
    Q = np.linspace(0, 27, 300)
    prof = 100 * Q * (10 - 0.4 * Q)
    fig, ax = plt.subplots()
    ax.plot(Q, prof, color=COLORS["accent"])
    ax.axhline(0, color=COLORS["muted"], lw=1)
    ax.scatter([5, 12.5, 25], [4000, 6250, 0], color=COLORS["fg"], zorder=3, s=25)
    ax.annotate("max \\$6,250/day\nat \\$12.5m", xy=(12.5, 6250), xytext=(14.5, 6600), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("\\$4,000 at \\$5m", xy=(5, 4000), xytext=(1.0, 5400), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("edge gone\nat \\$25m", xy=(25, 0), xytext=(20.5, 2000), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_ylim(-800, 7600)
    ax.set_xlabel("Daily trading size Q (\\$ millions)")
    ax.set_ylabel("Daily profit (\\$)")
    ax.set_title("Beyond \\$12.5m a day, extra size costs more impact than it earns", fontsize=10.5)
    save(fig, f"{MOD}/05-capacity-curve")


# ---------------------------------------------------------------------------
# L6: the rhythm of a desk day
# ---------------------------------------------------------------------------
def l6_day_timeline():
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    blank(ax, 10, 4.2)
    phases = [
        ("Pre-open", "news, P&L,\nlimits"),
        ("Morning\nmeeting", "the plan"),
        ("Open", "busiest,\nriskiest"),
        ("Intraday", "monitor,\nexceptions"),
        ("Close / EOD", "flash P&L,\nmarks, batch"),
    ]
    w, gap = 1.8, 0.2
    for i, (name, what) in enumerate(phases):
        x = 0.1 + i * (w + gap)
        fc = COLORS["accent"] if name == "Open" else COLORS["grid"]
        box(ax, x, 2.2, w, 1.1, name, fc=fc)
        ax.text(x + w / 2, 1.35, what, ha="center", va="center", fontsize=9, color=COLORS["muted"])
    arrow(ax, (9.9, 3.75), (0.1, 3.75), color=COLORS["muted"], lw=1.2)
    ax.text(5, 3.95, "time", ha="center", fontsize=10, color=COLORS["muted"])
    ax.text(5, 0.35, "Most of the day nothing needs doing; the skill is spotting the one thing that does",
            ha="center", fontsize=9, color=COLORS["fg"])
    save(fig, f"{MOD}/06-day-timeline")


# ---------------------------------------------------------------------------
# L6 Ex2: loss = rate x time to stop
# ---------------------------------------------------------------------------
def l6_kill_switch():
    t = np.linspace(0, 130, 200)
    fig, ax = plt.subplots()
    ax.plot(t, 12_000 * t / 1e6, color=COLORS["red"])
    ax.scatter([10, 120], [0.12, 1.44], color=[COLORS["blue"], COLORS["accent"]], zorder=3, s=40)
    ax.annotate("automated stop, 10 s:\n\\$0.12m", xy=(10, 0.12), xytext=(18, 0.55), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["blue"], lw=0.9))
    ax.annotate("human notices (90 s)\n+ stops (30 s): \\$1.44m", xy=(120, 1.44), xytext=(38, 1.2), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=0.9))
    ax.set_xlabel("Time to stop (seconds)")
    ax.set_ylabel("Loss (\\$ millions)")
    ax.set_ylim(0, 1.65)
    ax.set_title("At \\$12,000/s, every second of delay costs money", fontsize=10.5)
    save(fig, f"{MOD}/06-kill-switch-loss")


if __name__ == "__main__":
    l1_fee_waterfall(); l1_revenue_compare()
    l2_roles_flow(); l2_structurer_margin()
    l3_trade_lifecycle()
    l4_pnl_explain(); l4_traffic_light()
    l5_funnel(); l5_capacity()
    l6_day_timeline(); l6_kill_switch()
