import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch

MOD = "stage-5/crypto-defi-and-new-market-structures"


def box(ax, x, y, w, h, text, fc=None, fontsize=10, ec=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc or COLORS["grid"]))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def arrow(ax, xy, xytext, color=None, lw=1.6, style="->", rad=0.0, ls="-"):
    ax.annotate("", xy=xy, xytext=xytext,
                arrowprops=dict(arrowstyle=style, color=color or COLORS["accent"], lw=lw,
                                linestyle=ls, connectionstyle=f"arc3,rad={rad}"))


def blank(ax, w=10, h=5):
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, w); ax.set_ylim(0, h)


def buy_y(x, y, dx, fee=0.003):
    dxe = dx * (1 - fee)
    dy = y * dxe / (x + dxe)
    return dy, x + dx, y - dy


# --------------------------------------------------------------------------- lesson 1
def l1_chain():
    fig, ax = plt.subplots(figsize=(6.4, 2.8))
    blank(ax, 10, 4)
    for i, n in enumerate([100, 101, 102]):
        x0 = 0.3 + i * 3.4
        box(ax, x0, 1.0, 2.6, 2.2, f"Block {n}\n\nhash of {n - 1}\ntransactions", fc=COLORS["bg"])
        if i:
            arrow(ax, (x0 - 0.8, 2.1), (x0 + 0.05, 2.1), color=COLORS["accent"])
    ax.text(5, 0.35, "Edit a transaction in block 100 and its hash changes,\nso 101 and 102 no longer point to it",
            ha="center", va="center", fontsize=10, color=COLORS["muted"])
    ax.set_title("Each block stores the previous block's fingerprint", fontsize=11)
    save(fig, f"{MOD}/01-hash-chain")


def l1_catch_up():
    z = np.arange(1, 11)
    fig, ax = plt.subplots()
    for q, c in [(0.1, COLORS["blue"]), (0.3, COLORS["accent"]), (0.4, COLORS["muted"])]:
        ax.semilogy(z, (q / (1 - q)) ** z, marker="o", ms=4, color=c, label=f"attacker share q = {q}")
    ax.axhline(0.01, color=COLORS["fg"], lw=1, ls="--")
    ax.text(10, 0.0055, "1% target", ha="right", va="top", fontsize=10, color=COLORS["fg"])
    ax.annotate("q = 0.3: 6 blocks\n→ 0.62%", xy=(6, (3 / 7) ** 6), xytext=(7.0, 3e-6),
                fontsize=10, color=COLORS["accent"],
                arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=0.9))
    ax.set_xticks(z)
    ax.set_xlabel("Confirmations z (blocks behind)")
    ax.set_ylabel("P(attacker ever catches up)")
    ax.set_title("Each confirmation multiplies the risk by q/p")
    ax.legend(fontsize=10, loc="lower left")
    save(fig, f"{MOD}/01-confirmations")


# --------------------------------------------------------------------------- lesson 2
def l2_prepositioned():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    blank(ax, 10, 5)
    box(ax, 0.2, 2.4, 3.8, 1.9, "Exchange A\nholds stablecoins\nbuy 1 BTC at 30,000", fc=COLORS["bg"])
    box(ax, 6.0, 2.4, 3.8, 1.9, "Exchange B\nholds BTC\nsell 1 BTC at 30,090", fc=COLORS["bg"])
    ax.text(5, 3.85, "both legs\nat the same\nmoment", ha="center", va="center", fontsize=10, color=COLORS["accent"])
    arrow(ax, (4.1, 3.0), (5.9, 3.0), style="<->")
    arrow(ax, (7.9, 1.2), (2.1, 1.2), color=COLORS["muted"], ls="--", style="<->")
    ax.text(5, 0.55, "rebalance later via the blockchain\n(minutes to an hour, withdrawal fees)",
            ha="center", va="center", fontsize=10, color=COLORS["muted"])
    ax.set_title("Pre-positioned inventory: trade now, move coins later", fontsize=11)
    save(fig, f"{MOD}/02-prepositioned-arbitrage")


def l2_triangle():
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    blank(ax, 10, 6)
    pos = {"USDT": (5, 5.1), "BTC": (1.6, 0.9), "ETH": (8.4, 0.9)}
    for k, (cx, cy) in pos.items():
        box(ax, cx - 0.9, cy - 0.45, 1.8, 0.9, k, fc=COLORS["bg"], fontsize=11)
    arrow(ax, (1.9, 1.4), (4.3, 4.65))
    ax.text(1.9, 3.4, "30,000 USDT\n→ 1 BTC", ha="center", fontsize=10)
    arrow(ax, (7.45, 0.9), (2.55, 0.9))
    ax.text(5, 0.05, "1 BTC → 15.1515 ETH  (at 0.0660)", ha="center", fontsize=10)
    arrow(ax, (5.7, 4.65), (8.1, 1.4))
    ax.text(8.1, 3.4, "15.1515 ETH\n→ 30,303 USDT", ha="center", fontsize=10)
    ax.text(5, 2.5, "+1.01% before fees\n+0.71% after 3 × 0.1%", ha="center", va="center",
            fontsize=10.5, color=COLORS["accent"])
    ax.set_title("Triangular arbitrage: ETH is cheap when bought with BTC", fontsize=11)
    save(fig, f"{MOD}/02-triangular-arbitrage")


# --------------------------------------------------------------------------- lesson 3
def l3_funding_direction():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 3.8))
    for ax, title, left, right in [
        (a1, "Perp above index (premium > 0)", "Longs", "Shorts"),
        (a2, "Perp below index (premium < 0)", "Shorts", "Longs"),
    ]:
        blank(ax, 10, 2.4)
        box(ax, 0.5, 0.3, 2.6, 1.3, f"{left}\npay", fc=COLORS["bg"])
        box(ax, 6.9, 0.3, 2.6, 1.3, f"{right}\nreceive", fc=COLORS["bg"])
        arrow(ax, (6.8, 0.95), (3.2, 0.95))
        ax.text(5, 1.25, "funding = N × rate", ha="center", fontsize=10, color=COLORS["accent"])
        ax.set_title(title, fontsize=10.5)
    fig.suptitle("The crowded side pays rent, pulling the perp back to the index", fontsize=11, y=1.02)
    fig.tight_layout()
    save(fig, f"{MOD}/03-funding-direction")


def l3_funding_curve():
    interest, c = 0.0001, 0.0005
    prem = np.linspace(-0.004, 0.004, 801)
    rate = prem + np.clip(interest - prem, -c, c)
    fig, ax = plt.subplots()
    ax.plot(prem * 100, prem * 100, color=COLORS["muted"], lw=1, ls="--", label="rate = premium")
    ax.plot(prem * 100, rate * 100, color=COLORS["accent"], label="funding rate")
    ax.scatter([0.3], [0.25], color=COLORS["accent"], zorder=3)
    ax.annotate("Example 3: premium 0.30%\n→ rate 0.25%", xy=(0.3, 0.25), xytext=(0.02, 0.27),
                fontsize=10, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("flat at the 0.01%\ninterest term", xy=(0.01, 0.01), xytext=(-0.12, -0.2),
                fontsize=10, color=COLORS["fg"], ha="left",
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.axhline(0, color=COLORS["grid"], lw=1); ax.axvline(0, color=COLORS["grid"], lw=1)
    ax.set_xlabel("Premium of perp over index (%)")
    ax.set_ylabel("8-hour funding rate (%)")
    ax.set_title("Small premium: fixed baseline. Large premium: rate tracks it")
    ax.legend(fontsize=10, loc="upper left")
    save(fig, f"{MOD}/03-funding-vs-premium")


def l3_liq_distance():
    m = 0.005
    L = np.linspace(2, 100, 500)
    dist = (1 - (1 - 1 / L) / (1 - m)) * 100
    fig, ax = plt.subplots()
    ax.plot(L, dist, color=COLORS["accent"])
    ax.axhline(4, color=COLORS["red"], lw=1, ls="--")
    ax.text(2.1, 5.0, "one typical day (4% vol)", ha="left", va="bottom", fontsize=10, color=COLORS["red"])
    for Li in [10, 20, 100]:
        d = (1 - (1 - 1 / Li) / (1 - m)) * 100
        ax.scatter([Li], [d], color=COLORS["accent"], zorder=3, s=25)
        ax.annotate(f"{Li}x: {d:.2f}%", xy=(Li, d), xytext=(6, 6), textcoords="offset points", fontsize=10)
    ax.set_xscale("log")
    ax.set_xticks([2, 5, 10, 20, 50, 100]); ax.set_xticklabels(["2x", "5x", "10x", "20x", "50x", "100x"])
    ax.set_xlabel("Leverage")
    ax.set_ylabel("Adverse move to liquidation (%)")
    ax.set_title("Distance to liquidation ≈ 1/L − m  (long, m = 0.5%)")
    save(fig, f"{MOD}/03-liquidation-distance")


# --------------------------------------------------------------------------- lesson 4
def l4_curve():
    k = 1000 * 2_000_000
    xs = np.linspace(850, 1250, 400)
    fig, ax = plt.subplots()
    ax.plot(xs, k / xs / 1e6, color=COLORS["accent"], label="x · y = k")
    x0, y0 = 1000, 2_000_000
    x1, y1 = 1100, k / 1100
    ax.scatter([x0, x1], [y0 / 1e6, y1 / 1e6], color=COLORS["fg"], zorder=3, s=25)
    t = np.array([920, 1080])
    ax.plot(t, (y0 - 2000 * (t - x0)) / 1e6, color=COLORS["blue"], lw=1.2, ls="--")
    ax.plot([x0, x1], [y0 / 1e6, y1 / 1e6], color=COLORS["muted"], lw=1.2)
    ax.annotate("before: spot 2,000\n(slope of tangent)", xy=(x0, y0 / 1e6), xytext=(1030, 2.12),
                fontsize=10, color=COLORS["blue"], arrowprops=dict(arrowstyle="->", color=COLORS["blue"], lw=0.8))
    ax.annotate("sell 100 ETH:\navg price 1,818 (chord)", xy=(1050, (y0 + y1) / 2e6), xytext=(860, 1.72),
                fontsize=10, color=COLORS["muted"], arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=0.8))
    ax.annotate("after: spot 1,653", xy=(x1, y1 / 1e6), xytext=(1130, 1.95),
                fontsize=10, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("ETH in pool (x)")
    ax.set_ylabel("Stablecoins in pool (y, millions)")
    ax.set_title("Price = steepness of the curve; every trade slides along it")
    save(fig, f"{MOD}/04-constant-product-curve")


def l4_value():
    r = np.linspace(0, 4, 400)
    fig, ax = plt.subplots()
    ax.plot(r, 1 + r, color=COLORS["blue"], label="hold the tokens: 1 + r")
    ax.plot(r, 2 * np.sqrt(r), color=COLORS["accent"], label="LP in the pool: 2√r")
    ax.fill_between(r, 2 * np.sqrt(r), 1 + r, color=COLORS["red"], alpha=0.18, lw=0)
    ax.scatter([1], [2], color=COLORS["fg"], zorder=3, s=25)
    ax.annotate("equal only at r = 1", xy=(1, 2), xytext=(1.3, 1.1), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("r = 4: 4 vs 5\n(IL = −20%)", xy=(4, 4.5), xytext=(2.6, 4.6), fontsize=10, color=COLORS["red"],
                arrowprops=dict(arrowstyle="->", color=COLORS["red"], lw=0.8))
    ax.set_xlabel("Price ratio r = p / p₀")
    ax.set_ylabel("Value (units of y₀)")
    ax.set_title("The pool's value is concave: it lags holding both ways")
    ax.legend(fontsize=10, loc="upper left")
    save(fig, f"{MOD}/04-lp-vs-hold")


def l4_il():
    r = np.exp(np.linspace(np.log(0.25), np.log(4), 400))
    il = 2 * np.sqrt(r) / (1 + r) - 1
    fig, ax = plt.subplots()
    ax.plot(r, il * 100, color=COLORS["accent"], label="exact IL")
    ax.plot(r, -np.log(r) ** 2 / 8 * 100, color=COLORS["blue"], lw=1.3, ls="--", label="−u²/8 approximation")
    for ri in [0.25, 0.5, 2, 4]:
        v = (2 * np.sqrt(ri) / (1 + ri) - 1) * 100
        ax.scatter([ri], [v], color=COLORS["accent"], zorder=3, s=22)
        ax.annotate(f"{v:.2f}%", xy=(ri, v), xytext=(0, -15 if ri in (0.25, 4) else 8),
                    textcoords="offset points", ha="center", fontsize=10)
    ax.set_xscale("log"); ax.minorticks_off()
    ax.set_xticks([0.25, 0.5, 1, 2, 4]); ax.set_xticklabels(["0.25", "0.5", "1", "2", "4"])
    ax.set_ylim(-27, 2)
    ax.set_xlabel("Price ratio r (log scale)")
    ax.set_ylabel("Impermanent loss (%)")
    ax.set_title("Halving and doubling cost the same; small moves cost little")
    ax.legend(fontsize=10, loc="lower center")
    save(fig, f"{MOD}/04-impermanent-loss")


# --------------------------------------------------------------------------- lesson 5
def l5_cascade():
    collateral = np.array([10.0, 12.0, 8.0, 15.0, 20.0])
    debt = np.array([15_000.0, 17_000.0, 11_000.0, 19_000.0, 24_000.0])
    LT, bonus, impact = 0.80, 0.05, 0.006
    price = 2000.0 * 0.92
    path = [2000.0, price]
    liquidated = np.zeros(5, dtype=bool)
    while True:
        hit = (collateral * price * LT / debt < 1) & ~liquidated
        if not hit.any():
            break
        seized = (debt[hit] * (1 + bonus) / price).sum()
        liquidated |= hit
        price *= (1 - impact) ** seized
        path.append(price)
    liq = debt / (collateral * LT)
    fig, ax = plt.subplots()
    steps = np.arange(len(path))
    ax.step(steps, path, where="post", color=COLORS["accent"], marker="o", ms=4)
    for lp in liq:
        ax.axhline(lp, color=COLORS["blue"], lw=0.9, ls="--", alpha=0.8)
    ax.text(len(path) - 1, liq.max() + 15, "liquidation prices\nof the 5 loans", ha="right",
            fontsize=10, color=COLORS["blue"])
    ax.annotate("8% shock", xy=(1, path[1]), xytext=(1.3, 1950), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate(f"final {path[-1]:,.0f}\n(−34%)", xy=(len(path) - 1, path[-1]), xytext=(4.1, 1340),
                fontsize=10, color=COLORS["red"], ha="right",
                arrowprops=dict(arrowstyle="->", color=COLORS["red"], lw=0.8))
    ax.set_xticks(steps); ax.set_xticklabels(["start", "shock"] + [f"R{i}" for i in range(1, len(path) - 1)])
    ax.set_xlabel("Liquidation round")
    ax.set_ylabel("ETH price")
    ax.set_title("Each forced sale pushes the price through the next loan's line")
    save(fig, f"{MOD}/05-liquidation-cascade")


def l5_rates():
    s1, Us, s2, rf = 0.04, 0.8, 0.60, 0.10
    U = np.linspace(0, 1, 500)
    rb = np.where(U <= Us, s1 * U / Us, s1 + s2 * (U - Us) / (1 - Us))
    rs = rb * U * (1 - rf)
    fig, ax = plt.subplots()
    ax.plot(U * 100, rb * 100, color=COLORS["accent"], label="borrow rate")
    ax.plot(U * 100, rs * 100, color=COLORS["blue"], label="supply rate")
    ax.axvline(80, color=COLORS["muted"], lw=1, ls="--")
    ax.text(79, 50, "kink U* = 80%", ha="right", fontsize=10, color=COLORS["muted"])
    ax.scatter([50, 90], [2.5, 34], color=COLORS["accent"], zorder=3, s=25)
    ax.annotate("50%: 2.5%", xy=(50, 2.5), xytext=(35, 14), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("90%: 34%", xy=(90, 34), xytext=(62, 34), fontsize=10, va="center",
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Utilization U (%)")
    ax.set_ylabel("Annual rate (%)")
    ax.set_title("Gentle slope up to the kink, then a cliff")
    ax.legend(fontsize=10, loc="upper left")
    save(fig, f"{MOD}/05-kinked-rate-curve")


# --------------------------------------------------------------------------- lesson 6
def l6_band():
    fig, ax = plt.subplots()
    ax.axhspan(0.999, 1.001, color=COLORS["accent"], alpha=0.18, lw=0)
    ax.axhline(1.0, color=COLORS["accent"], lw=1)
    for v in (0.999, 1.001):
        ax.axhline(v, color=COLORS["accent"], lw=1, ls="--")
    ax.text(0.03, 1.0003, "no-arbitrage band [1 − f, 1 + f]", fontsize=10, color=COLORS["accent"])
    ax.annotate("", xy=(0.5, 1.0015), xytext=(0.5, 1.0045),
                arrowprops=dict(arrowstyle="->", color=COLORS["blue"], lw=1.6))
    ax.text(0.55, 1.004, "P > 1.001: mint at 1.001,\nsell on market → P falls", fontsize=10, va="center")
    ax.annotate("", xy=(0.5, 0.9985), xytext=(0.5, 0.9952),
                arrowprops=dict(arrowstyle="->", color=COLORS["blue"], lw=1.6))
    ax.scatter([0.5], [0.995], color=COLORS["red"], zorder=3, s=30)
    ax.text(0.55, 0.9958, "P = 0.995: buy on market,\nredeem for 0.999 → P rises", fontsize=10, va="center")
    ax.set_xlim(0, 1.2); ax.set_ylim(0.993, 1.007)
    ax.set_xticks([])
    ax.set_ylabel("Market price (dollars)")
    ax.set_title("Mint/redeem arbitrage pins the price inside the band (f = 0.1%)")
    save(fig, f"{MOD}/06-peg-band")


def l6_spiral():
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    blank(ax, 10, 6)
    box(ax, 3.0, 4.5, 4.0, 1.1, "Holders redeem\nstablecoins", fc=COLORS["bg"])
    box(ax, 6.2, 2.45, 3.6, 1.1, "New governance\ntokens minted")
    box(ax, 3.0, 0.4, 4.0, 1.1, "Minted tokens sold:\ngov token price falls", ec=COLORS["red"])
    box(ax, 0.2, 2.45, 3.6, 1.1, "Next redemption\nmints even more")
    arrow(ax, (8.0, 3.6), (7.0, 5.0), rad=-0.2)
    arrow(ax, (6.3, 1.0), (8.0, 2.4), rad=-0.2)
    arrow(ax, (2.0, 2.4), (3.7, 1.0), rad=-0.2)
    arrow(ax, (3.0, 5.0), (2.0, 3.6), rad=-0.2)
    ax.text(5, 3.0, "backing shrinks\nas the need grows", ha="center", va="center", fontsize=9,
            color=COLORS["red"])
    ax.set_title("The algorithmic stablecoin death spiral", fontsize=11)
    save(fig, f"{MOD}/06-death-spiral")


# --------------------------------------------------------------------------- lesson 7
def l7_supply_chain():
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    blank(ax, 10, 4)
    labels = ["User\nsigns tx", "Mempool\n(public)", "Searchers\nbundle", "Builders\nbuild block", "Validator\npicks best"]
    w, gap = 1.7, 0.35
    for i, t in enumerate(labels):
        x0 = 0.05 + i * (w + gap)
        box(ax, x0, 1.6, w, 1.3, t, fc=COLORS["bg"] if i == 1 else None, fontsize=10)
        if i:
            arrow(ax, (x0 - 0.02, 2.25), (x0 - gap + 0.02, 2.25))
    ax.text(5, 0.8, "tips flow the other way: the highest-paying ordering wins",
            ha="center", fontsize=10, color=COLORS["accent"])
    ax.set_title("Who sees your trade, and who decides its place in the block", fontsize=11)
    save(fig, f"{MOD}/07-mev-supply-chain")


def l7_sandwich():
    x, y = 5_000_000.0, 2_500.0
    a, v = 200_000.0, 100_000.0
    eth_a, x1, y1 = buy_y(x, y, a)
    eth_v, x2, y2 = buy_y(x1, y1, v)
    _, y3, x3 = buy_y(y2, x2, eth_a)
    prices = [x / y, x1 / y1, x2 / y2, x3 / y3]
    clean_avg = v / buy_y(x, y, v)[0]
    victim_avg = v / eth_v
    fig, ax = plt.subplots()
    labels = ["start", "1. attacker\nbuys", "2. victim\nbuys", "3. attacker\nsells"]
    cols = [COLORS["muted"], COLORS["accent"], COLORS["blue"], COLORS["accent"]]
    ax.bar(labels, prices, color=cols, width=0.55)
    for i, p in enumerate(prices):
        ax.annotate(f"{p:,.0f}", xy=(i, p), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=10)
    ax.set_ylim(1900, 2400)
    ax.text(3.35, 2360, f"victim's avg price: {victim_avg:,.0f}\ninstead of {clean_avg:,.0f} (7.5% less ETH)",
            ha="right", va="top", fontsize=10, color=COLORS["red"])
    ax.set_ylabel("Pool price (USDC per ETH)")
    ax.set_title("Sandwich: buy before the victim, sell after")
    save(fig, f"{MOD}/07-sandwich-prices")


def l7_front_run_size():
    x, y, v = 5_000_000.0, 2_500.0, 100_000.0
    min_out = 0.99 * buy_y(x, y, v)[0]
    a = np.linspace(0, 200_000, 2001)
    prof, ok = [], []
    for ai in a:
        eth_a, x1, y1 = buy_y(x, y, ai)
        eth_v, x2, y2 = buy_y(x1, y1, v)
        back, _, _ = buy_y(y2, x2, eth_a)
        prof.append(back - ai)
        ok.append(eth_v >= min_out)
    prof, ok = np.array(prof), np.array(ok)
    a_max = a[ok].max()
    fig, ax = plt.subplots()
    ax.plot(a / 1000, prof, color=COLORS["muted"], lw=1.5, ls="--", label="profit if victim had no limit")
    ax.plot(a[ok] / 1000, prof[ok], color=COLORS["accent"], lw=2.5, label="allowed with 1% tolerance")
    ax.axvspan(a_max / 1000, 200, color=COLORS["red"], alpha=0.12, lw=0)
    ax.text(110, 800, "victim's trade\nwould revert", ha="center", fontsize=10, color=COLORS["red"])
    p_best = prof[ok][-1]
    ax.scatter([a_max / 1000], [p_best], color=COLORS["accent"], zorder=3)
    ax.annotate(f"best: {a_max/1000:.0f}k front-run\nprofit {p_best:,.0f}", xy=(a_max / 1000, p_best),
                xytext=(40, 3000), fontsize=10, arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.scatter([200], [prof[-1]], color=COLORS["muted"], zorder=3, s=20)
    ax.annotate(f"{prof[-1]:,.0f}", xy=(200, prof[-1]), xytext=(-10, 6), textcoords="offset points",
                ha="right", fontsize=10, color=COLORS["muted"])
    ax.set_xlabel("Attacker's front-run size (thousand USDC)")
    ax.set_ylabel("Attacker profit (USDC, before gas)")
    ax.set_title("The slippage tolerance caps the sandwich")
    ax.legend(fontsize=10, loc="upper left")
    save(fig, f"{MOD}/07-front-run-size")


if __name__ == "__main__":
    l1_chain(); l1_catch_up()
    l2_prepositioned(); l2_triangle()
    l3_funding_direction(); l3_funding_curve(); l3_liq_distance()
    l4_curve(); l4_value(); l4_il()
    l5_cascade(); l5_rates()
    l6_band(); l6_spiral()
    l7_supply_chain(); l7_sandwich(); l7_front_run_size()
