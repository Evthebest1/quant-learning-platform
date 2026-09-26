import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch

MOD = "stage-2/exotic-and-structured-products"


def box(ax, x, y, w, h, text, fc=None, fontsize=9.0, ec=None):
    fc = fc or COLORS["grid"]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                                 linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def arrow(ax, xy, xytext, color=None, lw=1.6):
    ax.annotate("", xy=xy, xytext=xytext, arrowprops=dict(arrowstyle="->", color=color or COLORS["accent"], lw=lw))


# ---------------------------------------------------------------------------
# 01: the three families of departure from vanilla
# ---------------------------------------------------------------------------
def diagram_01():
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 5)
    box(ax, 3.4, 3.5, 3.2, 1.0, "Vanilla option", fc=COLORS["accent"])
    box(ax, 0.1, 1.2, 3.1, 1.6, "Path dependence\nbarriers, Asians,\nlookbacks", fontsize=8.5)
    box(ax, 3.5, 1.2, 3.0, 1.6, "Payoff shape\ndigital / binary\noptions", fc=COLORS["bg"], fontsize=8.5)
    box(ax, 6.9, 1.2, 3.0, 1.6, "Combination / wrapper\nstructured notes,\nconvertible bonds", fontsize=8.5)
    arrow(ax, (1.65, 2.8), (4.2, 3.5), color=COLORS["blue"])
    arrow(ax, (5.0, 2.8), (5.0, 3.5), color=COLORS["blue"])
    arrow(ax, (8.4, 2.8), (5.8, 3.5), color=COLORS["blue"])
    ax.set_title("Every exotic breaks one of three vanilla assumptions", fontsize=10.5)
    save(fig, f"{MOD}/01-three-families-map")


# ---------------------------------------------------------------------------
# 02a: a barrier path — one path survives, one dies
# ---------------------------------------------------------------------------
def diagram_02a():
    t = np.linspace(0, 12, 300)
    # Path A: wanders 90-111, never reaches the barrier at 80
    waypoints_a = [(0, 100), (3, 111), (6, 95), (9, 92), (12, 115)]
    ta, pa = zip(*waypoints_a)
    alive = np.interp(t, ta, pa)
    # Path B: dips to 78 (through the barrier) around t=5, then rallies hard to 130
    waypoints_b = [(0, 100), (2, 105), (5, 78), (7, 95), (12, 130)]
    tb, pb = zip(*waypoints_b)
    dead = np.interp(t, tb, pb)
    fig, ax = plt.subplots()
    ax.plot(t, alive, color=COLORS["accent"], label="Path A: never touches 80 → alive, pays 15")
    ax.plot(t, dead, color=COLORS["blue"], label="Path B: touches 78 → dead forever, pays 0")
    ax.axhline(80, color=COLORS["red"], linewidth=1.3, linestyle="--", label="Barrier B = 80")
    ax.axhline(100, color=COLORS["grid"], linewidth=1, linestyle=":")
    ax.set_xlabel("Time"); ax.set_ylabel("Stock price")
    ax.set_title("Down-and-out call, K=100: the barrier check happens first")
    ax.legend(fontsize=7.5, loc="lower left")
    save(fig, f"{MOD}/02-barrier-path-outcomes")


# ---------------------------------------------------------------------------
# 02b: barrier distance from spot vs. option price
# ---------------------------------------------------------------------------
def diagram_02b():
    labels = ["B=95\n(close)", "B=80\n(medium)", "B=50\n(far)", "Vanilla\nput"]
    prices = [2.0, 6.5, 9.5, 10.0]
    colors = [COLORS["blue"], COLORS["blue"], COLORS["blue"], COLORS["accent"]]
    fig, ax = plt.subplots()
    ax.bar(labels, prices, color=colors)
    for i, v in enumerate(prices):
        ax.annotate(f"{v:.1f}", xy=(i, v), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5)
    ax.set_ylabel("Down-and-out put price (illustrative)")
    ax.set_title("A closer barrier destroys more value, non-linearly")
    save(fig, f"{MOD}/03-barrier-distance-vs-price")


# ---------------------------------------------------------------------------
# 03a: Asian averaging — four observations smooth into one number
# ---------------------------------------------------------------------------
def diagram_03a():
    months = ["Month 1", "Month 2", "Month 3", "Month 4"]
    obs = [90, 95, 105, 110]
    fig, ax = plt.subplots()
    ax.bar(months, obs, color=COLORS["blue"])
    ax.axhline(100, color=COLORS["accent"], linewidth=2, label="Average A = 100")
    for i, v in enumerate(obs):
        ax.annotate(f"{v}", xy=(i, v), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8.5)
    ax.set_ylabel("Observed price")
    ax.set_title("Averaging smooths four observations into one number")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/04-asian-averaging")


# ---------------------------------------------------------------------------
# 03b: lookback path — the payoff uses only the extreme point
# ---------------------------------------------------------------------------
def diagram_03b():
    t = np.array([0, 1, 2, 3])
    price = [100, 85, 130, 120]
    fig, ax = plt.subplots()
    ax.plot(t, price, color=COLORS["accent"], marker="o", linewidth=2)
    ax.axhline(85, color=COLORS["blue"], linewidth=1, linestyle="--", label="$S_{min}$ = 85")
    ax.annotate("payoff = $S_T - S_{min}$\n= 120 − 85 = 35", xy=(3, 120), xytext=(1.6, 108),
                fontsize=8.5, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xticks(t); ax.set_xticklabels(["Start", "Dip", "Rally", "End"])
    ax.set_ylabel("Stock price")
    ax.set_title("A lookback call uses only the path's lowest point")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/05-lookback-path-extreme")


# ---------------------------------------------------------------------------
# 04a: digital payoff cliff vs. vanilla's smooth kink
# ---------------------------------------------------------------------------
def diagram_04a():
    K = 100
    S = np.linspace(80, 120, 400)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.4))
    ax1.plot(S, np.maximum(S - K, 0), color=COLORS["accent"])
    ax1.set_title("Vanilla call: smooth kink", fontsize=9.5)
    ax1.set_xlabel("$S_T$", fontsize=9); ax1.set_ylabel("Payoff", fontsize=9)
    ax1.tick_params(labelsize=8)

    digital = np.where(S > K, 1000, 0)
    ax2.plot(S, digital, color=COLORS["blue"])
    ax2.axvline(K, color=COLORS["grid"], linewidth=1, linestyle=":")
    ax2.set_title("Digital call: a discontinuous cliff", fontsize=9.5)
    ax2.set_xlabel("$S_T$", fontsize=9)
    ax2.tick_params(labelsize=8)
    fig.suptitle("Same strike, completely different payoff shape", fontsize=10, y=1.02)
    fig.tight_layout()
    save(fig, f"{MOD}/06-digital-vs-vanilla-cliff")


# ---------------------------------------------------------------------------
# 04b: a vanilla call decomposed into two digital payoffs
# ---------------------------------------------------------------------------
def diagram_04b():
    K = 100
    S = np.linspace(80, 130, 400)
    asset_or_nothing = np.where(S > K, S, 0)
    k_cash = np.where(S > K, K, 0)
    vanilla = np.maximum(S - K, 0)
    fig, ax = plt.subplots()
    ax.plot(S, asset_or_nothing, color=COLORS["blue"], linestyle="--", label="Asset-or-nothing call (pays $S_T$)")
    ax.plot(S, k_cash, color=COLORS["blue"], linestyle="-.", label="$K$ × cash-or-nothing call (pays $K$)")
    ax.plot(S, vanilla, color=COLORS["accent"], linewidth=2.5, label="Difference = vanilla call")
    ax.set_xlabel("$S_T$"); ax.set_ylabel("Payoff")
    ax.set_title("A vanilla call is two digital payoffs, netted")
    ax.legend(fontsize=7.5, loc="upper left")
    save(fig, f"{MOD}/07-vanilla-as-digitals")


# ---------------------------------------------------------------------------
# 05a: a principal-protected note's capital split
# ---------------------------------------------------------------------------
def diagram_05a():
    fig, ax = plt.subplots(figsize=(5.6, 3.8))
    ax.bar(["Investor's\n100,000 EUR"], [82000], color=COLORS["blue"], label="Zero-coupon bond (guarantee)")
    ax.bar(["Investor's\n100,000 EUR"], [18000], bottom=[82000], color=COLORS["accent"], label="Call options (upside)")
    ax.annotate("82,000", xy=(0, 41000), ha="center", fontsize=8.5, color=COLORS["fg"])
    ax.annotate("18,000", xy=(0, 91000), ha="center", fontsize=8.5, color=COLORS["fg"])
    ax.set_ylabel("EUR")
    ax.set_title("Where the investor's capital actually goes")
    ax.legend(fontsize=8, loc="upper right", bbox_to_anchor=(1.65, 1))
    save(fig, f"{MOD}/08-note-capital-split")


# ---------------------------------------------------------------------------
# 05b: principal-protected note payoff vs. pure equity and pure bond
# ---------------------------------------------------------------------------
def diagram_05b():
    ret = np.linspace(-0.5, 0.5, 200)
    equity = 100000 * (1 + ret)
    bond = np.full_like(ret, 100000)
    note = np.where(ret > 0, 100000 + 0.6 * ret * 100000, 100000)
    fig, ax = plt.subplots()
    ax.plot(ret * 100, equity, color=COLORS["muted"], linestyle="--", label="Pure equity")
    ax.plot(ret * 100, bond, color=COLORS["blue"], linestyle=":", label="Pure bond")
    ax.plot(ret * 100, note, color=COLORS["accent"], linewidth=2.5, label="Structured note (60% participation)")
    ax.set_xlabel("Index return (%)"); ax.set_ylabel("Value at maturity (EUR)")
    ax.set_title("The note trades full downside for partial upside")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/09-note-payoff-vs-alternatives")


# ---------------------------------------------------------------------------
# 06: convertible bond payoff = plain bond + embedded call
# ---------------------------------------------------------------------------
def diagram_06():
    n, face, conv_price = 25, 1000, 40
    S = np.linspace(0, 80, 300)
    plain_bond = np.full_like(S, face)
    stock_value = n * S
    convertible = np.maximum(face, n * S)
    fig, ax = plt.subplots()
    ax.plot(S, plain_bond, color=COLORS["blue"], linestyle=":", label="Plain bond (face value)")
    ax.plot(S, stock_value, color=COLORS["muted"], linestyle="--", label="$n \\times S_T$ (converted value)")
    ax.plot(S, convertible, color=COLORS["accent"], linewidth=2.5, label="Convertible bond payoff")
    ax.axvline(conv_price, color=COLORS["grid"], linewidth=1)
    ax.annotate(f"conversion price = {conv_price}", xy=(conv_price, 200), xytext=(conv_price + 5, 200),
                fontsize=8, color=COLORS["fg"])
    ax.set_xlabel("Stock price at maturity ($S_T$)"); ax.set_ylabel("Payoff")
    ax.set_title("A convertible bond always pays the better of the two")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/10-convertible-bond-payoff")


# ---------------------------------------------------------------------------
# 07: variance swap payoff accelerates faster than a volatility swap's
# ---------------------------------------------------------------------------
def diagram_07():
    K_var, K_vol = 400, 20
    vol = np.linspace(10, 45, 200)
    var_payoff = vol ** 2 - K_var
    vol_payoff = (vol - K_vol) * 20  # scaled for visual comparability on twin axis conceptually
    fig, ax1 = plt.subplots()
    ax1.plot(vol, vol ** 2 - K_var, color=COLORS["accent"], label="Variance swap (per unit notional)")
    ax1.set_xlabel("Realized volatility (%)")
    ax1.set_ylabel("Variance swap payoff", color=COLORS["accent"])
    ax1.tick_params(axis="y", labelcolor=COLORS["accent"])
    ax2 = ax1.twinx()
    ax2.plot(vol, vol - K_vol, color=COLORS["blue"], linestyle="--", label="Volatility swap (per unit notional)")
    ax2.set_ylabel("Volatility swap payoff", color=COLORS["blue"])
    ax2.tick_params(axis="y", labelcolor=COLORS["blue"])
    ax2.spines["top"].set_visible(False)
    for v in (30, 40):
        ax1.axvline(v, color=COLORS["grid"], linewidth=0.8, linestyle=":")
    ax1.set_title("Variance swaps reward large volatility spikes disproportionately")
    save(fig, f"{MOD}/11-variance-vs-volatility-convexity")


# ---------------------------------------------------------------------------
# 08: the three-motive diagnostic
# ---------------------------------------------------------------------------
def diagram_08():
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 5.6)
    box(ax, 3.2, 4.2, 3.6, 1.0, "New exotic product", fc=COLORS["accent"], fontsize=9)
    box(ax, 0.1, 1.7, 3.1, 1.6, "Existing risk\nbeing hedged?\n→ Hedging", fontsize=8.3)
    box(ax, 3.5, 1.7, 3.0, 1.6, "Compensated for\naccepting risk?\n→ Yield enhancement", fc=COLORS["bg"],
        fontsize=8.3)
    box(ax, 6.9, 1.7, 3.0, 1.6, "Pure belief,\nno existing position?\n→ View expression", fontsize=8.3)
    arrow(ax, (1.65, 3.3), (4.4, 4.2), color=COLORS["blue"])
    arrow(ax, (5.0, 3.3), (5.0, 4.2), color=COLORS["blue"])
    arrow(ax, (8.4, 3.3), (5.6, 4.2), color=COLORS["blue"])
    ax.set_title("Three questions diagnose why any exotic exists", fontsize=10.5)
    save(fig, f"{MOD}/12-three-motives-diagnostic")


if __name__ == "__main__":
    diagram_01()
    diagram_02a()
    diagram_02b()
    diagram_03a()
    diagram_03b()
    diagram_04a()
    diagram_04b()
    diagram_05a()
    diagram_05b()
    diagram_06()
    diagram_07()
    diagram_08()
