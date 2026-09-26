import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch

MOD = "stage-3/rates-credit-and-fixed-income"


def box(ax, x, y, w, h, text, fc=None, fontsize=9.5, ec=None):
    fc = fc or COLORS["grid"]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                                 linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def bond_price(face, coupon_rate, y, years, freq=1):
    n = years * freq
    t = np.arange(1, n + 1)
    cf = np.full(n, face * coupon_rate / freq)
    cf[-1] += face
    return np.sum(cf / (1 + y / freq) ** t)


# ---------------------------------------------------------------------------
# 01: price vs yield — curved, not a straight line; par/premium/discount
# ---------------------------------------------------------------------------
def diagram_01():
    ys = np.linspace(0.01, 0.11, 300)
    prices = [bond_price(100, 0.05, y, 3) for y in ys]

    fig, ax = plt.subplots()
    ax.plot(ys * 100, prices, color=COLORS["accent"], linewidth=2)
    ax.axhline(100, color=COLORS["grid"], linewidth=1)
    ax.axvline(5, color=COLORS["muted"], linewidth=1, linestyle=":")
    for y_pt, label in [(0.04, "102.78 (premium)"), (0.05, "100 (par)"), (0.06, "97.33 (discount)")]:
        p = bond_price(100, 0.05, y_pt, 3)
        ax.plot([y_pt * 100], [p], marker="o", color=COLORS["blue"], markersize=5, zorder=5)
        ax.annotate(label, xy=(y_pt * 100, p), xytext=(y_pt * 100 + 0.3, p + 3),
                    fontsize=8, color=COLORS["fg"])
    ax.fill_between(ys * 100, prices, 100, where=(ys < 0.05), color=COLORS["accent"], alpha=0.08)
    ax.fill_between(ys * 100, prices, 100, where=(ys > 0.05), color=COLORS["blue"], alpha=0.08)
    ax.set_xlabel("Yield (%)")
    ax.set_ylabel("Price")
    ax.set_title("A 3-year 5% bond: price falls as yield rises, and it curves")
    save(fig, f"{MOD}/01-price-vs-yield-curve")


# ---------------------------------------------------------------------------
# 02: spot curve vs forward curve — forwards sit above spots when rates rise
# ---------------------------------------------------------------------------
def diagram_02():
    t = np.array([1, 2, 3])
    spots = np.array([3.0, 3.5, 4.0])
    fwd_starts = np.array([0, 1, 2])
    fwds = np.array([3.0, 4.0024, 5.0073])  # f(0,1)=z1, f(1,2), f(2,3)

    fig, ax = plt.subplots()
    ax.plot(t, spots, color=COLORS["blue"], marker="o", markersize=6, linewidth=2, label="Spot rate $z_t$")
    ax.step(np.concatenate([fwd_starts, [3]]), np.concatenate([fwds, [fwds[-1]]]),
            where="post", color=COLORS["accent"], linewidth=2, label="1-year forward rate")
    ax.set_xlabel("Maturity (years)")
    ax.set_ylabel("Rate (%)")
    ax.set_xticks([0, 1, 2, 3])
    ax.set_title("On an upward-sloping curve, forwards run ahead of spots")
    ax.legend(fontsize=8.5, loc="upper left")
    save(fig, f"{MOD}/02-spot-vs-forward-curve")


# ---------------------------------------------------------------------------
# 03: price-yield curve with the duration tangent line
# ---------------------------------------------------------------------------
def diagram_03():
    y0 = 0.06
    P0 = bond_price(100, 0.05, y0, 3)
    D_mod = 2.6956
    ys = np.linspace(0.02, 0.10, 300)
    prices = [bond_price(100, 0.05, y, 3) for y in ys]
    tangent = P0 - D_mod * P0 * (ys - y0)

    fig, ax = plt.subplots()
    ax.plot(ys * 100, prices, color=COLORS["accent"], linewidth=2, label="True price")
    ax.plot(ys * 100, tangent, color=COLORS["blue"], linewidth=1.6, linestyle="--",
            label="Duration's straight-line guess")
    ax.plot([y0 * 100], [P0], marker="o", color=COLORS["fg"], markersize=5, zorder=5)
    ax.annotate("today: y=6%, P=97.33", xy=(y0 * 100, P0), xytext=(6.3, 101),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_ylim(85, 108)
    ax.set_xlabel("Yield (%)")
    ax.set_ylabel("Price")
    ax.set_title("Duration is the tangent line — good nearby, wrong further out")
    ax.legend(fontsize=8.5, loc="upper right")
    save(fig, f"{MOD}/03-duration-tangent-line")


# ---------------------------------------------------------------------------
# 04a: convexity closes the gap that duration alone leaves
# ---------------------------------------------------------------------------
def diagram_04a():
    y0 = 0.05
    c, n = 0.05, 10
    P0 = bond_price(100, c, y0, n)
    D_mod, C = 7.7217, 74.9977
    ys = np.linspace(0.0, 0.10, 300)
    exact = [bond_price(100, c, y, n) for y in ys]
    dy = ys - y0
    duration_only = P0 - D_mod * P0 * dy
    dur_plus_cvx = P0 - D_mod * P0 * dy + 0.5 * C * P0 * dy**2

    fig, ax = plt.subplots()
    ax.plot(ys * 100, exact, color=COLORS["accent"], linewidth=2.2, label="Exact price")
    ax.plot(ys * 100, duration_only, color=COLORS["blue"], linewidth=1.4, linestyle="--", label="Duration only")
    ax.plot(ys * 100, dur_plus_cvx, color=COLORS["fg"], linewidth=1.4, linestyle=":", label="Duration + convexity")
    ax.set_ylim(0, 220)
    ax.axvline(5, color=COLORS["grid"], linewidth=1)
    ax.set_xlabel("Yield (%)")
    ax.set_ylabel("Price")
    ax.set_title("A 10-year par bond: convexity closes the gap duration leaves")
    ax.legend(fontsize=8.5, loc="upper right")
    save(fig, f"{MOD}/04-duration-vs-convexity-approximation")


# ---------------------------------------------------------------------------
# 04b: bullet vs barbell — same duration, different convexity
# ---------------------------------------------------------------------------
def diagram_04b():
    labels = ["Bullet\n(10y zero)", "Barbell\n(2y + 20y zero)"]
    convexities = [101.70, 175.67]

    fig, ax = plt.subplots()
    bars = ax.bar(labels, convexities, color=[COLORS["blue"], COLORS["accent"]], width=0.5)
    for b, v in zip(bars, convexities):
        ax.annotate(f"{v:.1f}", xy=(b.get_x() + b.get_width() / 2, v), xytext=(0, 4),
                    textcoords="offset points", ha="center", fontsize=9)
    ax.set_ylabel("Convexity")
    ax.set_title("Same modified duration (9.62), very different convexity")
    save(fig, f"{MOD}/04-bullet-vs-barbell-convexity")


# ---------------------------------------------------------------------------
# 05: bootstrapped discount factors and the zero curve they imply
# ---------------------------------------------------------------------------
def diagram_05():
    t = np.array([1, 2, 3, 4])
    dfs = np.array([0.972549, 0.938664, 0.896684, 0.848464])
    zeros = np.array([2.8226, 3.2155, 3.7019, 4.1938])

    fig, ax1 = plt.subplots()
    ax1.bar(t, dfs, color=COLORS["blue"], width=0.5, alpha=0.85, label="Discount factor")
    ax1.set_ylim(0.8, 1.0)
    ax1.set_xlabel("Maturity (years)")
    ax1.set_ylabel("Discount factor", color=COLORS["blue"])
    ax1.set_xticks(t)
    ax2 = ax1.twinx()
    ax2.plot(t, zeros, color=COLORS["accent"], marker="o", markersize=6, linewidth=2)
    ax2.set_ylabel("Zero rate (%)", color=COLORS["accent"])
    ax2.grid(False)
    ax1.set_title("Bootstrapped from bond prices: DFs fall as zero rates rise")
    save(fig, f"{MOD}/05-bootstrapped-discount-factors")


# ---------------------------------------------------------------------------
# 06: the par swap rate is a discount-factor-weighted average of forwards
# ---------------------------------------------------------------------------
def diagram_06():
    years = np.array([1, 2, 3, 4, 5])
    fwds = np.array([3.00, 4.0024, 5.0073, 5.0036, 5.5060])
    swap_rate = 4.4468

    fig, ax = plt.subplots()
    ax.bar(years, fwds, color=COLORS["blue"], width=0.5, label="1-year forward rate")
    ax.axhline(swap_rate, color=COLORS["accent"], linewidth=2, linestyle="--",
               label=f"5y par swap rate = {swap_rate}%")
    ax.set_xlabel("Year")
    ax.set_ylabel("Rate (%)")
    ax.set_xticks(years)
    ax.set_title("The swap rate: a weighted average of the forwards it spans")
    ax.legend(fontsize=8.5, loc="lower right")
    save(fig, f"{MOD}/06-swap-rate-as-forward-average")


# ---------------------------------------------------------------------------
# 07a: Vasicek short-rate paths, mean-reverting to b
# ---------------------------------------------------------------------------
def diagram_07a():
    rng = np.random.default_rng(6)
    a, b, sigma, r0 = 0.3, 0.04, 0.01, 0.02
    T, n_steps, n_show = 10.0, 500, 15
    dt = T / n_steps
    t = np.linspace(0, T, n_steps + 1)

    fig, ax = plt.subplots()
    for _ in range(n_show):
        r = np.full(1, r0)
        path = [r0]
        for _k in range(n_steps):
            r = r + a * (b - r) * dt + sigma * np.sqrt(dt) * rng.standard_normal(1)
            path.append(r[0])
        ax.plot(t, path, color=COLORS["muted"], linewidth=0.6, alpha=0.6)
    ax.plot(t, b + (r0 - b) * np.exp(-a * t), color=COLORS["accent"], linewidth=2, label="Expected path")
    ax.axhline(b, color=COLORS["blue"], linewidth=1.4, linestyle="--", label="Long-run mean b=4%")
    ax.set_xlabel("Time (years)")
    ax.set_ylabel("Short rate")
    ax.set_title("Vasicek: rates pulled back toward the long-run mean")
    ax.legend(fontsize=8.5, loc="lower right")
    save(fig, f"{MOD}/07-vasicek-short-rate-paths")


# ---------------------------------------------------------------------------
# 07b: the model-implied yield curve rises toward a level below b
# ---------------------------------------------------------------------------
def diagram_07b():
    T = np.array([1, 2, 5, 10, 30])
    yields = np.array([2.27, 2.49, 2.95, 3.34, 3.73])
    long_run = 3.94

    fig, ax = plt.subplots()
    ax.plot(T, yields, color=COLORS["accent"], marker="o", markersize=6, linewidth=2)
    ax.axhline(long_run, color=COLORS["muted"], linewidth=1.2, linestyle="--",
               label=f"Limit as T→∞ ≈ {long_run}%")
    ax.set_xlabel("Maturity (years)")
    ax.set_ylabel("Model yield (%)")
    ax.set_title("Starting below the mean, the model curve rises and levels off")
    ax.legend(fontsize=8.5, loc="lower right")
    save(fig, f"{MOD}/07-vasicek-model-yield-curve")


# ---------------------------------------------------------------------------
# 08: survival probability decays, default probability accumulates
# ---------------------------------------------------------------------------
def diagram_08():
    lam = 0.02
    t = np.linspace(0, 15, 300)
    surv = np.exp(-lam * t)

    fig, ax = plt.subplots()
    ax.plot(t, surv * 100, color=COLORS["accent"], linewidth=2, label="Survival $S(t)=e^{-\\lambda t}$")
    ax.fill_between(t, surv * 100, 100, color=COLORS["red"], alpha=0.15, label="Cumulative default probability")
    for t_pt in [1, 5, 10]:
        s = np.exp(-lam * t_pt) * 100
        ax.plot([t_pt], [s], marker="o", color=COLORS["blue"], markersize=5, zorder=5)
        ax.annotate(f"{s:.1f}%", xy=(t_pt, s), xytext=(t_pt + 0.3, s + 3), fontsize=8, color=COLORS["fg"])
    ax.set_ylim(75, 104)
    ax.set_xlabel("Years")
    ax.set_ylabel("Probability (%)")
    ax.set_title("A constant 2% hazard rate: survival decays, default risk builds")
    ax.legend(fontsize=8.5, loc="lower left")
    save(fig, f"{MOD}/08-survival-probability-curve")


# ---------------------------------------------------------------------------
# 09: the structure of a CDS — regular premiums, one contingent payment
# ---------------------------------------------------------------------------
def diagram_09():
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 4)

    box(ax, 0.2, 2.6, 2.4, 1.0, "Protection\nbuyer", fc=COLORS["blue"])
    box(ax, 7.4, 2.6, 2.4, 1.0, "Protection\nseller", fc=COLORS["blue"])

    for x in [3.0, 4.4, 5.8]:
        ax.annotate("", xy=(x + 1.0, 2.55), xytext=(x, 2.9),
                    arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1.2,
                                     connectionstyle="arc3,rad=-0.15"))
    ax.text(4.4, 3.15, "quarterly premium (s × N)", fontsize=8, color=COLORS["fg"], ha="center")

    ax.axvline(5.4, color=COLORS["red"], linewidth=1.2, linestyle=":", ymin=0.05, ymax=0.55)
    ax.text(5.4, 0.75, "default event", fontsize=8, color=COLORS["red"], ha="center")
    ax.annotate("", xy=(2.6, 1.3), xytext=(7.4, 1.3),
                arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=1.8,
                                 connectionstyle="arc3,rad=0.2"))
    ax.text(5.0, 0.35, "protection payment (1−R) × N, paid once", fontsize=8, color=COLORS["fg"], ha="center")

    ax.set_title("A CDS: small regular premiums against one contingent payout", fontsize=10.5)
    save(fig, f"{MOD}/09-cds-structure")


if __name__ == "__main__":
    diagram_01()
    diagram_02()
    diagram_03()
    diagram_04a()
    diagram_04b()
    diagram_05()
    diagram_06()
    diagram_07a()
    diagram_07b()
    diagram_08()
    diagram_09()
