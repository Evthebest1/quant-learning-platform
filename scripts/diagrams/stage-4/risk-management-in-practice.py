import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
import math
from matplotlib.patches import FancyBboxPatch

# scipy.stats is blocked on the build machine; closed forms are enough here.
_erfc = np.vectorize(math.erfc)


class norm:
    pdf = staticmethod(lambda x: np.exp(-np.asarray(x) ** 2 / 2) / np.sqrt(2 * np.pi))
    sf = staticmethod(lambda x: 0.5 * _erfc(np.asarray(x) / np.sqrt(2)))
    cdf = staticmethod(lambda x: 1 - norm.sf(x))


def t3_sf(x):
    """Survival function of Student-t with 3 d.o.f. (closed form)."""
    u = np.asarray(x) / np.sqrt(3)
    return 0.5 - (u / (1 + u**2) + np.arctan(u)) / np.pi

MOD = "stage-4/risk-management-in-practice"


def box(ax, x, y, w, h, text, fc=None, fontsize=10, ec=None):
    fc = fc or COLORS["grid"]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                 linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def arrow(ax, xy, xytext, color=None, lw=1.8, rad=0.0):
    ax.annotate("", xy=xy, xytext=xytext,
                arrowprops=dict(arrowstyle="->", color=color or COLORS["accent"], lw=lw,
                                connectionstyle=f"arc3,rad={rad}"))


# ---------------------------------------------------------------------------
# 01a: the trader's bonus is a call option on P&L
# ---------------------------------------------------------------------------
def diagram_01a():
    pnl = np.linspace(-5, 5, 201)
    bonus = 0.10 * np.maximum(pnl, 0)
    fig, ax = plt.subplots()
    ax.plot(pnl, bonus, color=COLORS["accent"], label="Trader's bonus (10% of gains)")
    ax.plot(pnl, pnl - bonus, color=COLORS["blue"], label="Firm's P&L after bonus")
    ax.axhline(0, color=COLORS["muted"], linewidth=0.8)
    ax.axvline(0, color=COLORS["muted"], linewidth=0.8)
    ax.fill_between(pnl, pnl - bonus, 0, where=pnl < 0, color=COLORS["red"], alpha=0.18)
    ax.annotate("kink at zero: losses\ncost the trader nothing", xy=(0, 0), xytext=(-4.8, 1.6),
                fontsize=10, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1))
    ax.text(-2.6, -2.0, "firm holds the\nwhole downside", fontsize=10, color=COLORS["red"], ha="center")
    ax.set_xlabel("Desk P&L (\\$ million)")
    ax.set_ylabel("\\$ million")
    ax.set_title("The bonus has the shape of a call option on the desk's P&L")
    ax.legend(loc="upper left", fontsize=9, bbox_to_anchor=(0.0, 0.62))
    fig.tight_layout()
    save(fig, f"{MOD}/01-trader-option-payoff")


# ---------------------------------------------------------------------------
# 01b: firm VaR vs correlation for desks with VaR 3 and 4, firm limit 6
# ---------------------------------------------------------------------------
def diagram_01b():
    rho = np.linspace(0, 1, 201)
    v = np.sqrt(9 + 16 + 2 * rho * 12)
    breach = (36 - 25) / 24
    fig, ax = plt.subplots()
    ax.plot(rho, v, color=COLORS["accent"], label="Firm VaR")
    ax.axhline(7, color=COLORS["muted"], linestyle=":", linewidth=1.4)
    ax.text(0.02, 7.06, "sum of desk VaRs = 7", fontsize=10, color=COLORS["muted"])
    ax.axhline(6, color=COLORS["red"], linestyle="--", linewidth=1.4)
    ax.text(0.02, 6.06, "firm limit = 6", fontsize=10, color=COLORS["red"])
    ax.axvspan(breach, 1, color=COLORS["red"], alpha=0.10)
    ax.text((breach + 1) / 2, 5.25, "limit breached\n(no new trades)", ha="center", fontsize=10, color=COLORS["red"])
    ax.plot([0.3], [np.sqrt(32.2)], "o", color=COLORS["blue"])
    ax.annotate("normal times: ρ = 0.3\nfirm VaR ≈ 5.67", xy=(0.3, np.sqrt(32.2)), xytext=(0.06, 5.35),
                fontsize=10, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1))
    ax.set_xlim(0, 1)
    ax.set_ylim(4.8, 7.4)
    ax.set_xlabel("Correlation ρ between the two desks")
    ax.set_ylabel("VaR (\\$ million)")
    ax.set_title("Desks at VaR 3 and 4: firm VaR climbs as correlation rises")
    fig.tight_layout()
    save(fig, f"{MOD}/01-firm-var-vs-correlation")


# ---------------------------------------------------------------------------
# 02: Kelly growth curve for the 55% coin
# ---------------------------------------------------------------------------
def diagram_02():
    p, q = 0.55, 0.45
    f = np.linspace(0, 0.32, 400)
    g = p * np.log(1 + f) + q * np.log(1 - f)
    fig, ax = plt.subplots()
    ax.plot(f, g * 1000, color=COLORS["accent"])
    ax.axhline(0, color=COLORS["muted"], linewidth=0.9)
    ax.fill_between(f, g * 1000, 0, where=g < 0, color=COLORS["red"], alpha=0.18)
    pts = [(0.05, "half Kelly\n+3.75"), (0.10, "Kelly\n+5.01"), (0.20, "double Kelly\n−0.14"),
           (0.30, "triple Kelly\n−16.2")]
    offs = [(-0.01, 1.8), (0.02, 1.4), (-0.005, 4.0), (-0.075, 1.0)]
    for (x, lab), (dx, dy) in zip(pts, offs):
        y = (p * np.log(1 + x) + q * np.log(1 - x)) * 1000
        ax.plot([x], [y], "o", color=COLORS["blue"])
        ax.annotate(lab, xy=(x, y), xytext=(x + dx, y + dy), fontsize=10, color=COLORS["fg"], ha="center",
                    arrowprops=dict(arrowstyle="-", color=COLORS["muted"], lw=0.8))
    ax.set_xlabel("Fraction of wealth bet, f")
    ax.set_ylabel("Growth per bet, g(f) × 1000")
    ax.set_title("55% coin: over-betting costs far more than under-betting")
    ax.set_ylim(-18, 9)
    fig.tight_layout()
    save(fig, f"{MOD}/02-kelly-growth-curve")


# ---------------------------------------------------------------------------
# 03a: recovery asymmetry
# ---------------------------------------------------------------------------
def diagram_03a():
    d = np.linspace(0, 0.8, 300)
    fig, ax = plt.subplots()
    ax.plot(d * 100, d / (1 - d) * 100, color=COLORS["accent"], label="Gain needed to recover")
    ax.plot(d * 100, d * 100, color=COLORS["muted"], linestyle="--", linewidth=1.3, label="Same size as the loss")
    for dd in [0.10, 0.20, 0.50, 0.75]:
        req = dd / (1 - dd) * 100
        ax.plot([dd * 100], [req], "o", color=COLORS["blue"])
        ax.annotate(f"−{dd*100:.0f}% → +{req:.0f}%", xy=(dd * 100, req), xytext=((dd * 100 - 25, req + 25) if dd >= 0.5 else (dd * 100 - 8, req + (60 if dd < 0.15 else 130))),
                    fontsize=10, color=COLORS["fg"],
                    arrowprops=dict(arrowstyle="-", color=COLORS["muted"], lw=0.8))
    ax.set_xlabel("Drawdown (%)")
    ax.set_ylabel("Gain needed (%)")
    ax.set_ylim(0, 420)
    ax.set_title("Recovery gets explosively harder as the drawdown deepens")
    ax.legend(loc="upper left")
    fig.tight_layout()
    save(fig, f"{MOD}/03-recovery-asymmetry")


# ---------------------------------------------------------------------------
# 03b: equity curve and underwater plot (Example 2, same seed)
# ---------------------------------------------------------------------------
def diagram_03b():
    rng = np.random.default_rng(11)
    mu, sigma, days = 0.10, 0.20, 252 * 10
    r = rng.normal(mu / 252, sigma / np.sqrt(252), size=days)
    wealth = np.exp(np.cumsum(r))
    peak = np.maximum.accumulate(wealth)
    dd = 1 - wealth / peak
    yrs = np.arange(days) / 252
    i = dd.argmax()

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 4.8), sharex=True,
                                   gridspec_kw={"height_ratios": [1.3, 1]})
    ax1.plot(yrs, wealth, color=COLORS["accent"], linewidth=1.2, label="Equity")
    ax1.plot(yrs, peak, color=COLORS["blue"], linewidth=1.2, linestyle="--", label="High-water mark")
    ax1.set_ylabel("Wealth")
    ax1.legend(loc="upper left")
    ax1.set_title(f"Ends at {wealth[-1]:.2f}× the start, yet spends years under water")
    ax2.fill_between(yrs, -dd * 100, 0, color=COLORS["red"], alpha=0.5, linewidth=0)
    ax2.axhline(-10, color=COLORS["muted"], linestyle=":", linewidth=1)
    ax2.annotate(f"max drawdown {dd.max()*100:.1f}%", xy=(yrs[i], -dd[i] * 100),
                 xytext=(yrs[i] + 1.0, -dd[i] * 100 + 3), fontsize=10, color=COLORS["fg"],
                 arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1))
    ax2.set_ylabel("Drawdown (%)")
    ax2.set_xlabel("Year")
    fig.tight_layout()
    save(fig, f"{MOD}/03-equity-and-drawdown")


# ---------------------------------------------------------------------------
# 03c: what a stop-loss does to the P&L distribution (Example 3, same seed)
# ---------------------------------------------------------------------------
def diagram_03c():
    rng = np.random.default_rng(3)
    n_paths, days = 20000, 252
    r = rng.normal(0.0, 0.01, size=(n_paths, days))
    pnl = np.cumsum(r, axis=1)
    hit = pnl <= -0.05
    first = np.where(hit.any(axis=1), hit.argmax(axis=1), days - 1)
    pnl_stop = pnl[np.arange(n_paths), first]
    bins = np.linspace(-0.45, 0.45, 91)
    fig, ax = plt.subplots()
    ax.hist(pnl[:, -1] * 100, bins=bins * 100, color=COLORS["blue"], alpha=0.75, label="Hold to year end")
    ax.hist(pnl_stop * 100, bins=bins * 100, color=COLORS["accent"], alpha=0.75, label="Stop at −5%")
    ax.set_yscale("log")
    ax.annotate(f"{hit.any(axis=1).mean()*100:.1f}% of paths\nstopped out near −5%", xy=(-5.5, 9000),
                xytext=(-44, 2500), fontsize=10, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1))
    ax.text(-44, 3, "big losses\ncut off", fontsize=10, color=COLORS["fg"])
    ax.text(22, 300, "upside kept only\nby paths that\nnever hit the stop", fontsize=10, color=COLORS["fg"])
    ax.set_xlabel("One-year P&L (%)")
    ax.set_ylabel("Number of paths (log scale)")
    ax.set_title("Same mean P&L, very different shape")
    ax.legend(loc="upper right", fontsize=9)
    fig.tight_layout()
    save(fig, f"{MOD}/03-stop-loss-distribution")


# ---------------------------------------------------------------------------
# 04a: short straddle — full revaluation vs Taylor (Example 1/2 numbers)
# ---------------------------------------------------------------------------
def bs(S, K, T, vol, kind):
    d1 = (np.log(S / K) + 0.5 * vol**2 * T) / (vol * np.sqrt(T))
    d2 = d1 - vol * np.sqrt(T)
    if kind == "call":
        return S * norm.cdf(d1) - K * norm.cdf(d2)
    return K * norm.cdf(-d2) - S * norm.cdf(-d1)


def diagram_04a():
    S0, K, T, vol, qty = 100.0, 100.0, 0.25, 0.20, -100

    def book(S, v=vol):
        return qty * (bs(S, K, T, v, "call") + bs(S, K, T, v, "put"))

    base = book(S0)
    d1 = 0.5 * vol * np.sqrt(T)
    delta = qty * (2 * norm.cdf(d1) - 1)
    gamma = qty * 2 * norm.pdf(d1) / (S0 * vol * np.sqrt(T))
    S = np.linspace(80, 120, 300)
    full = book(S) - base
    taylor = delta * (S - S0) + 0.5 * gamma * (S - S0) ** 2
    fig, ax = plt.subplots()
    ax.plot(S, full, color=COLORS["accent"], label="Full revaluation (true)")
    ax.plot(S, taylor, color=COLORS["blue"], linestyle="--", label="Delta + gamma estimate")
    ax.plot(S, book(S, 0.30) - base, color=COLORS["muted"], linewidth=1.4, label="Full, vol up to 30%")
    ax.axhline(0, color=COLORS["muted"], linewidth=0.8)
    for s in (90, 110):
        ax.plot([s], [book(s) - base], "o", color=COLORS["accent"])
        ax.plot([s], [delta * (s - S0) + 0.5 * gamma * (s - S0) ** 2], "o", color=COLORS["blue"])
    ax.annotate(f"spot 110: true {book(110)-base:.0f}\nestimate {delta*10+0.5*gamma*100:.0f}",
                xy=(110, book(110) - base), xytext=(103, -1450), fontsize=10, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1))
    ax.set_xlabel("Spot price")
    ax.set_ylabel("Book P&L")
    ax.set_title("Short 100 straddles: losses in both directions, worse with vol up")
    ax.legend(loc="lower left", fontsize=9)
    ax.set_ylim(-2300, 300)
    fig.tight_layout()
    save(fig, f"{MOD}/04-short-straddle-full-vs-taylor")


# ---------------------------------------------------------------------------
# 04b: ATM gamma vs days to expiry
# ---------------------------------------------------------------------------
def diagram_04b():
    S, sigma = 100.0, 0.20
    days = np.linspace(1, 63, 400)
    g = norm.pdf(0) / (S * sigma * np.sqrt(days / 252))
    fig, ax = plt.subplots()
    ax.plot(days, g, color=COLORS["accent"])
    g63 = norm.pdf(0) / (S * sigma * np.sqrt(63 / 252))
    g1 = norm.pdf(0) / (S * sigma * np.sqrt(1 / 252))
    ax.plot([63, 1], [g63, g1], "o", color=COLORS["blue"])
    ax.annotate(f"3 months left: Γ ≈ {g63:.3f}", xy=(63, g63), xytext=(38, g63 + 0.06),
                fontsize=10, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1))
    ax.annotate(f"1 day left: Γ ≈ {g1:.3f}\n(≈ {g1/g63:.1f}× larger)", xy=(1, g1), xytext=(10, g1 - 0.03),
                fontsize=10, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1))
    ax.invert_xaxis()
    ax.set_xlabel("Trading days to expiry (time runs left → right)")
    ax.set_ylabel("ATM gamma (spot 100, vol 20%)")
    ax.set_title("At-the-money gamma explodes like 1/√T into expiry")
    fig.tight_layout()
    save(fig, f"{MOD}/04-gamma-near-expiry")


# ---------------------------------------------------------------------------
# 05: liquidation-horizon VaR multiplier
# ---------------------------------------------------------------------------
def diagram_05():
    h = np.arange(1, 31)
    naive = np.sqrt(h)
    steady = np.sqrt((h + 1) * (2 * h + 1) / (6 * h))
    fig, ax = plt.subplots()
    ax.plot(h, naive, color=COLORS["blue"], marker="o", markersize=3, label="Hold everything for h days: √h")
    ax.plot(h, steady, color=COLORS["accent"], marker="o", markersize=3, label="Sell equal amounts each day")
    ax.annotate(f"h = 20: {np.sqrt(20):.2f}", xy=(20, np.sqrt(20)), xytext=(21.5, 3.6), fontsize=10,
                color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1))
    s20 = np.sqrt(21 * 41 / 120)
    ax.annotate(f"h = 20: {s20:.2f}", xy=(20, s20), xytext=(21.5, 1.7), fontsize=10,
                color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1))
    ax.set_xlabel("Days to liquidate, h")
    ax.set_ylabel("Multiplier on 1-day VaR")
    ax.set_title("Selling steadily carries far less horizon risk than holding")
    ax.legend(loc="upper left")
    fig.tight_layout()
    save(fig, f"{MOD}/05-liquidation-horizon-var")


# ---------------------------------------------------------------------------
# 06a: tail probabilities, normal vs rescaled t(3)
# ---------------------------------------------------------------------------
def diagram_06a():
    nu = 3
    scale = np.sqrt(nu / (nu - 2))
    k = np.linspace(0, 6, 300)
    pn = 2 * norm.sf(k)
    pt = 2 * t3_sf(k * scale)
    fig, ax = plt.subplots()
    ax.semilogy(k, pn, color=COLORS["blue"], label="Normal")
    ax.semilogy(k, pt, color=COLORS["accent"], label="Student-t(3), same variance")
    for kk in (3, 4, 5):
        a, b = 2 * norm.sf(kk), 2 * t3_sf(kk * scale)
        ax.plot([kk, kk], [a, b], color=COLORS["muted"], linewidth=1, linestyle=":")
        ax.text(kk + 0.08, np.sqrt(a * b), f"×{b/a:,.0f}", fontsize=10, color=COLORS["fg"], va="center")
    ax.set_ylim(1e-9, 1.5)
    ax.set_xlabel("Size of move, k (standard deviations)")
    ax.set_ylabel("P(|move| > k), log scale")
    ax.set_title("Same variance, wildly different tails")
    ax.legend(loc="lower left")
    fig.tight_layout()
    save(fig, f"{MOD}/06-normal-vs-fat-tails")


# ---------------------------------------------------------------------------
# 06b: calm vs crisis days (Example 2, same seed)
# ---------------------------------------------------------------------------
def diagram_06b():
    rng = np.random.default_rng(8)
    days = 5000
    crisis = rng.random(days) < 0.05
    rho = np.where(crisis, 0.8, 0.2)
    vol = np.where(crisis, 0.03, 0.01)
    z_common = rng.standard_normal(days)
    z_a, z_b = rng.standard_normal(days), rng.standard_normal(days)
    a = vol * (np.sqrt(rho) * z_common + np.sqrt(1 - rho) * z_a)
    b = vol * (np.sqrt(rho) * z_common + np.sqrt(1 - rho) * z_b)
    c_calm = np.corrcoef(a[~crisis], b[~crisis])[0, 1]
    c_cris = np.corrcoef(a[crisis], b[crisis])[0, 1]
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    ax.scatter(a[~crisis] * 100, b[~crisis] * 100, s=4, color=COLORS["blue"], alpha=0.35,
               label=f"Calm days (95%): corr {c_calm:.2f}")
    ax.scatter(a[crisis] * 100, b[crisis] * 100, s=9, color=COLORS["accent"], alpha=0.85,
               label=f"Crisis days (5%): corr {c_cris:.2f}")
    ax.set_xlabel("Asset A daily return (%)")
    ax.set_ylabel("Asset B daily return (%)")
    ax.set_title(f"Full-sample corr {np.corrcoef(a, b)[0, 1]:.2f} describes neither regime")
    ax.legend(loc="upper left", fontsize=9, markerscale=2.5)
    ax.set_aspect("equal")
    fig.tight_layout()
    save(fig, f"{MOD}/06-calm-vs-crisis-correlation")


# ---------------------------------------------------------------------------
# 07a: equity vs asset fall at different leverage
# ---------------------------------------------------------------------------
def diagram_07a():
    x = np.linspace(0, 0.5, 300)
    fig, ax = plt.subplots()
    for L in (1, 2, 4, 8):
        eq = np.clip(1 - L * x, 0, None) * 100
        c = COLORS["accent"] if L == 4 else COLORS["muted"]
        ax.plot(x * 100, eq, color=c, linewidth=2.2 if L == 4 else 1.5)
        if L > 1:
            ax.plot([100 / L], [0], "o", color=COLORS["red"])
            ax.text(100 / L + 0.8, 3, f"{L}x: wiped out\nat −{100/L:.1f}%".replace(".0%", "%"),
                    fontsize=10, color=c if L == 4 else COLORS["fg"])
        else:
            ax.text(40, 64, "1x", fontsize=10, color=COLORS["fg"])
    ax.plot([15], [40], "o", color=COLORS["blue"])
    ax.annotate("4x: a 15% fall\nleaves 40% of equity", xy=(15, 40), xytext=(22, 55), fontsize=10,
                color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1))
    ax.set_xlim(0, 50)
    ax.set_ylim(0, 105)
    ax.set_xlabel("Fall in asset price (%)")
    ax.set_ylabel("Equity remaining (%)")
    ax.set_title("Leverage L: equity hits zero after a fall of 1/L")
    fig.tight_layout()
    save(fig, f"{MOD}/07-leverage-ruin-threshold")


# ---------------------------------------------------------------------------
# 07b: the margin / haircut spiral
# ---------------------------------------------------------------------------
def diagram_07b():
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    ax.axis("off"); ax.grid(False)
    ax.set_xlim(0, 10); ax.set_ylim(0, 6.2)
    w, h = 3.4, 1.1
    box(ax, 3.3, 4.8, w, h, "Prices fall", fc=COLORS["accent"])
    box(ax, 6.4, 2.55, w - 0.2, h, "Equity falls\n(× leverage)")
    box(ax, 3.3, 0.3, w, h, "Margin calls;\nhaircuts rise")
    box(ax, 0.2, 2.55, w - 0.2, h, "Forced selling\ninto the market")
    arrow(ax, (7.9, 3.7), (6.75, 5.3), rad=-0.25)
    arrow(ax, (6.75, 0.85), (7.9, 2.5), rad=-0.25)
    arrow(ax, (1.7, 2.5), (3.25, 0.85), rad=-0.25)
    arrow(ax, (3.25, 5.3), (1.7, 3.7), rad=-0.25)
    ax.text(5.0, 3.1, "each turn\nforces\nmore selling", ha="center", va="center", fontsize=10,
            color=COLORS["muted"])
    ax.set_title("The leverage spiral: losses create forced sales create losses", fontsize=10.5)
    save(fig, f"{MOD}/07-margin-spiral")


# ---------------------------------------------------------------------------
# 08: kill switch vs human detection (Example 2)
# ---------------------------------------------------------------------------
def diagram_08():
    m = np.linspace(0, 50, 501)
    rate = 0.15  # $ million per minute
    manual = np.minimum(m, 45) * rate
    auto = np.minimum(m * rate, 1.0)
    fig, ax = plt.subplots()
    ax.plot(m, manual, color=COLORS["red"], label="Human detection (45 min)")
    ax.plot(m, auto, color=COLORS["accent"], label="Kill switch at \\$1M loss")
    ax.axhline(1.0, color=COLORS["muted"], linestyle=":", linewidth=1)
    ax.annotate("\\$6.75M", xy=(45, 6.75), xytext=(36, 6.2), fontsize=10, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1))
    ax.annotate("fires at ≈ 6.7 min, \\$1M", xy=(1 / rate, 1.0), xytext=(12, 2.2), fontsize=10,
                color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1))
    ax.set_xlabel("Minutes since the algorithm went wrong")
    ax.set_ylabel("Cumulative loss (\\$ million)")
    ax.set_title("Runaway algo losing \\$150,000 per minute")
    ax.legend(loc="upper left")
    ax.set_xlim(0, 50)
    ax.set_ylim(0, 7.5)
    fig.tight_layout()
    save(fig, f"{MOD}/08-kill-switch-loss")


if __name__ == "__main__":
    for fn in (diagram_01a, diagram_01b, diagram_02, diagram_03a, diagram_03b, diagram_03c,
               diagram_04a, diagram_04b, diagram_05, diagram_06a, diagram_06b, diagram_07a,
               diagram_07b, diagram_08):
        fn()
