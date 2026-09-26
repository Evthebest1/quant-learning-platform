import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np

MOD = "stage-4/market-making-mechanics"
plt.rcParams["axes.axisbelow"] = True  # grid behind bars


def waterfall(ax, labels, values, total_label="Net", fmt="{:+,.0f}", scale=1.0):
    """Bars that float from the running total; last bar is the total from zero."""
    run = 0.0
    for i, v in enumerate(values):
        color = COLORS["red"] if v < 0 else COLORS["accent"]
        ax.bar(i, v, bottom=run, color=color, width=0.62)
        top = run + max(v, 0)
        ax.annotate(fmt.format(v * scale), xy=(i, top), xytext=(0, 3), textcoords="offset points",
                    ha="center", fontsize=9.5)
        if i < len(values) - 1:
            ax.plot([i + 0.31, i + 0.69], [run + v] * 2, color=COLORS["muted"], lw=0.8)
        run += v
    n = len(values)
    ax.plot([n - 1 + 0.31, n - 0.31], [run] * 2, color=COLORS["muted"], lw=0.8)
    ax.bar(n, run, color=COLORS["blue"], width=0.62)
    ax.annotate(fmt.format(run * scale), xy=(n, max(run, 0)), xytext=(0, 3), textcoords="offset points",
                ha="center", fontsize=9.5, fontweight="bold")
    ax.set_axisbelow(True)
    ax.set_xticks(range(n + 1))
    ax.set_xticklabels(labels + [total_label], fontsize=9.5)
    ax.axhline(0, color=COLORS["muted"], lw=0.8)
    ax.grid(axis="x", visible=False)


# ---------------------------------------------------------------------------
# 01: per-share economics waterfall
# ---------------------------------------------------------------------------
def diagram_01():
    fig, ax = plt.subplots()
    vals = [0.0050, 0.0020, -0.0040, -0.0005]
    waterfall(ax, ["Half-\nspread", "Rebate", "Adverse\nselection", "Fees"], vals,
              fmt="{:+.2f}¢", scale=100)
    ax.set_ylabel("Cents per share")
    ax.set_yticks([0, 0.002, 0.004, 0.006, 0.008])
    ax.set_yticklabels(["0", "0.2", "0.4", "0.6", "0.8"])
    ax.set_ylim(0, 0.0082)
    ax.set_title("One share: adverse selection eats most of the gross spread")
    save(fig, f"{MOD}/01-per-share-waterfall")


# ---------------------------------------------------------------------------
# 02: Glosten-Milgrom learning — quotes converge to the true value
# ---------------------------------------------------------------------------
def diagram_02():
    V_L, V_H, mu, p = 99.0, 101.0, 0.2, 0.5
    rng = np.random.default_rng(3)
    bids, asks = [], []
    for t in range(61):
        pb_H, pb_L = mu + (1 - mu) / 2, (1 - mu) / 2
        p_buy = p * pb_H + (1 - p) * pb_L
        ph_b = p * pb_H / p_buy
        ph_s = p * (1 - pb_H) / (1 - p_buy)
        asks.append(V_L + 2 * ph_b); bids.append(V_L + 2 * ph_s)
        informed = rng.random() < mu
        buy = True if informed else (rng.random() < 0.5)
        p = ph_b if buy else ph_s
    assert abs(asks[20] - 100.767) < 1e-3 and abs(bids[60] - 100.977) < 1e-3
    t = np.arange(61)
    fig, ax = plt.subplots()
    ax.fill_between(t, bids, asks, step="post", color=COLORS["accent"], alpha=0.18, linewidth=0)
    ax.step(t, asks, where="post", color=COLORS["accent"], label="Ask")
    ax.step(t, bids, where="post", color=COLORS["blue"], label="Bid")
    ax.axhline(101, color=COLORS["muted"], ls="--", lw=1)
    ax.text(1, 101.03, "true value 101", fontsize=9.5, color=COLORS["muted"])
    ax.annotate("spread 0.40 at the start", xy=(3, 100.2), xytext=(8, 99.55), fontsize=9.5,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("0.013 by trade 60", xy=(60, 100.98), xytext=(41, 100.2), fontsize=9.5,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_ylim(99.5, 101.2)
    ax.set_xlabel("Trade number"); ax.set_ylabel("Quote")
    ax.set_title("Order flow teaches the market maker: quotes close in on 101")
    ax.legend(fontsize=9.5, loc="lower right")
    save(fig, f"{MOD}/02-quotes-converge")


# ---------------------------------------------------------------------------
# 03a: uncontrolled inventory is a random walk
# 03b: distribution of daily PnL with no inventory control
# ---------------------------------------------------------------------------
def diagram_03():
    rng = np.random.default_rng(11)
    n_paths, n_min, lot, h, sigma = 20_000, 390, 100, 0.01, 0.02
    fills = rng.choice([-1, 1], size=(n_paths, n_min)) * lot
    inv = np.cumsum(fills, axis=1)
    dS = rng.normal(0, sigma, size=(n_paths, n_min))
    pnl = n_min * lot * h + (inv * dS).sum(axis=1)
    frac_neg = (pnl < 0).mean()
    assert abs(frac_neg - 0.179) < 0.002, frac_neg

    t = np.arange(1, n_min + 1)
    fig, ax = plt.subplots()
    for i, c in enumerate([COLORS["accent"], COLORS["blue"], COLORS["muted"], COLORS["accent"], COLORS["blue"]]):
        ax.plot(t, inv[i], color=c, lw=1.1, alpha=0.9)
    band = lot * np.sqrt(2 * t / np.pi)
    ax.plot(t, band, color=COLORS["fg"], ls="--", lw=1.2)
    ax.plot(t, -band, color=COLORS["fg"], ls="--", lw=1.2)
    ax.text(392, 1576, "typical |q|\n≈ 1,576", fontsize=9.5, va="center")
    ax.axhline(0, color=COLORS["muted"], lw=0.8)
    ax.set_xlim(0, 450)
    ax.set_xlabel("Fills (one per minute)"); ax.set_ylabel("Inventory (shares)")
    ax.set_title("Nobody chose these positions: random fills make inventory wander")
    save(fig, f"{MOD}/03-inventory-random-walk")

    fig, ax = plt.subplots()
    bins = np.arange(-2200, 2800, 100)
    ax.hist(pnl[pnl >= 0], bins=bins, color=COLORS["accent"])
    ax.hist(pnl[pnl < 0], bins=bins, color=COLORS["red"])
    ax.axvline(390, color=COLORS["fg"], ls="--", lw=1.2)
    ax.set_axisbelow(True)
    ax.annotate("spread income \\$390\n(same every day)", xy=(390, 1900), xytext=(1150, 1650), fontsize=9.5,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.text(-2100, ax.get_ylim()[1] * 0.55, f"losing days\n{frac_neg:.0%}", fontsize=10, color=COLORS["red"])
    ax.set_xlabel("Day's total PnL (\\$)"); ax.set_ylabel("Number of days")
    ax.set_title("20,000 simulated days: inventory noise swamps the spread")
    save(fig, f"{MOD}/03-daily-pnl-histogram")


# ---------------------------------------------------------------------------
# 04a: quotes shift with inventory (Avellaneda-Stoikov)
# 04b: symmetric vs skewed PnL distributions
# ---------------------------------------------------------------------------
def diagram_04a():
    g, sig, tau, k, s = 0.1, 2.0, 1.0, 1.5, 100.0
    half = 0.5 * (g * sig**2 * tau + (2 / g) * np.log(1 + g / k))
    qs = [-2, 0, 3]
    fig, ax = plt.subplots()
    for i, q in enumerate(qs):
        r = s - q * g * sig**2 * tau
        bid, ask = r - half, r + half
        ax.plot([i, i], [bid, ask], color=COLORS["grid"], lw=10, solid_capstyle="butt")
        ax.scatter([i], [ask], color=COLORS["accent"], s=70, zorder=3)
        ax.scatter([i], [bid], color=COLORS["blue"], s=70, zorder=3)
        ax.scatter([i], [r], color=COLORS["fg"], marker="_", s=300, zorder=3, lw=2)
        ax.text(i + 0.1, ask, f"ask {ask:.3f}", va="center", fontsize=9.5, color=COLORS["accent"])
        ax.text(i + 0.1, bid, f"bid {bid:.3f}", va="center", fontsize=9.5, color=COLORS["blue"])
        ax.text(i + 0.12, r, f"r = {r:.1f}", va="center", ha="left", fontsize=9.5)
    ax.axhline(s, color=COLORS["muted"], ls="--", lw=1)
    ax.text(2.95, s + 0.07, "mid 100", fontsize=9.5, color=COLORS["muted"], ha="right")
    ax.set_xticks(range(3))
    ax.set_xticklabels(["short 2\n(q = −2)", "flat\n(q = 0)", "long 3\n(q = +3)"], fontsize=10)
    ax.set_xlim(-0.75, 3.0)
    ax.set_ylabel("Price")
    ax.grid(axis="x", visible=False)
    ax.set_title("Quotes centre on the reservation price r, not the mid")
    save(fig, f"{MOD}/04-quotes-vs-inventory")


def diagram_04b():
    S0, T, sigma, dt = 100.0, 1.0, 2.0, 0.005
    gamma, k, A = 0.1, 1.5, 140.0
    n_steps, n_paths = int(T / dt), 1000

    def run(skew, seed=1):
        rng = np.random.default_rng(seed)
        pnl = np.zeros(n_paths)
        for i in range(n_paths):
            S, q, cash = S0, 0, 0.0
            for n in range(n_steps):
                tau = T - n * dt
                half = 0.5 * gamma * sigma**2 * tau + np.log(1 + gamma / k) / gamma
                r = S - q * gamma * sigma**2 * tau if skew else S
                bid, ask = r - half, r + half
                if rng.random() < A * np.exp(-k * (S - bid)) * dt:
                    q += 1; cash -= bid
                if rng.random() < A * np.exp(-k * (ask - S)) * dt:
                    q -= 1; cash += ask
                S += sigma * np.sqrt(dt) * rng.choice([-1, 1])
            pnl[i] = cash + q * S
        return pnl

    sym, skw = run(False), run(True)
    assert abs(sym.mean() - 68.35) < 0.01 and abs(skw.std() - 6.67) < 0.01, (sym.mean(), skw.std())
    fig, ax = plt.subplots()
    bins = np.arange(20, 116, 3)
    ax.hist(sym, bins=bins, color=COLORS["blue"], alpha=0.6, label=f"Symmetric: mean {sym.mean():.1f}, sd {sym.std():.1f}")
    ax.hist(skw, bins=bins, color=COLORS["accent"], alpha=0.75, label=f"Skewed: mean {skw.mean():.1f}, sd {skw.std():.1f}")
    ax.set_ylim(0, 225)
    ax.set_xlabel("PnL over the horizon"); ax.set_ylabel("Number of paths")
    ax.set_title("Skewing trades a little mean for half the spread of outcomes")
    ax.legend(fontsize=9.5, loc="upper left")
    save(fig, f"{MOD}/04-skew-pnl-distribution")


# ---------------------------------------------------------------------------
# 05a: markout curves, benign vs toxic
# 05b: VPIN volume buckets
# ---------------------------------------------------------------------------
def diagram_05a():
    h = np.linspace(0, 300, 600)
    benign = np.full_like(h, 0.01)
    toxic = 0.01 - 0.03 * (1 - np.exp(-h / 10))
    fig, ax = plt.subplots()
    x = np.log1p(h)  # log-like axis that still includes 0s
    ax.plot(x, benign * 100, color=COLORS["blue"], label="Benign (retail)")
    ax.plot(x, toxic * 100, color=COLORS["accent"], label="Toxic (informed)")
    ax.axhline(0, color=COLORS["muted"], lw=0.8)
    ax.fill_between(x, toxic * 100, 0, where=toxic < 0, color=COLORS["red"], alpha=0.15, linewidth=0)
    ticks = [0, 1, 10, 60, 300]
    ax.set_xticks(np.log1p(ticks)); ax.set_xticklabels([f"{t}s" for t in ticks])
    ax.annotate("both start at the\nhalf-spread, +1¢", xy=(0, 1.0), xytext=(0.3, 0.1), fontsize=9.5,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.text(np.log1p(40), -1.75, "settles at 1¢ − 3¢ = −2¢", fontsize=9.5, color=COLORS["red"])
    ax.set_xlabel("Horizon after the fill"); ax.set_ylabel("Average markout (¢ per share)")
    ax.set_ylim(-2.4, 1.6)
    ax.set_title("Markout curves: same fill price, very different outcomes")
    ax.legend(fontsize=9.5, loc="lower left")
    save(fig, f"{MOD}/05-markout-curves")


def diagram_05b():
    V = 10_000
    buys = np.array([5200, 6100, 7800, 8500, 9000])
    sells = V - buys
    x = np.arange(1, 6)
    fig, ax = plt.subplots()
    ax.bar(x, buys, color=COLORS["accent"], width=0.6, label="Buyer-initiated")
    ax.bar(x, sells, bottom=buys, color=COLORS["blue"], width=0.6, label="Seller-initiated")
    for xi, b in zip(x, buys):
        ax.text(xi, V + 250, f"|imb| {abs(2 * b - V):,}", ha="center", fontsize=9.5)
    ax.axhline(V / 2, color=COLORS["fg"], ls="--", lw=1)
    ax.text(5.42, V / 2, "balanced", va="center", fontsize=9.5, color=COLORS["fg"])
    ax.set_xticks(x); ax.set_xticklabels([f"Bucket {i}" for i in x], fontsize=9.5)
    ax.set_xlim(0.5, 6.1)
    ax.set_ylim(0, 13_000)
    ax.set_ylabel("Shares (bucket = 10,000)")
    ax.grid(axis="x", visible=False)
    ax.set_title("Flow turns one-sided: VPIN = 23,200 / 50,000 = 0.464")
    ax.legend(fontsize=9.5, loc="upper left", ncol=2)
    save(fig, f"{MOD}/05-vpin-buckets")


# ---------------------------------------------------------------------------
# 06: one day of a delta-hedged short option: theta minus gamma loss
# ---------------------------------------------------------------------------
def diagram_06():
    G, vol, S, dt = 0.0398, 0.20, 100.0, 1 / 252
    theta = 0.5 * G * vol**2 * S**2 * dt
    be = vol * S * np.sqrt(dt)
    dS = np.linspace(-2.6, 2.6, 400)
    pnl = theta - 0.5 * G * dS**2
    fig, ax = plt.subplots()
    ax.plot(dS, pnl, color=COLORS["accent"])
    ax.fill_between(dS, pnl, 0, where=pnl < 0, color=COLORS["red"], alpha=0.15, linewidth=0)
    ax.fill_between(dS, pnl, 0, where=pnl > 0, color=COLORS["accent"], alpha=0.15, linewidth=0)
    ax.axhline(0, color=COLORS["muted"], lw=0.8)
    for b in (-be, be):
        ax.axvline(b, color=COLORS["muted"], ls="--", lw=1)
    ax.text(be + 0.05, 0.045, f"breakeven ±{be:.2f}", fontsize=9.5)
    ax.annotate(f"no move: keep theta +{theta:.4f}", xy=(0, theta), xytext=(-1.0, 0.075), fontsize=9.5,
                ha="center", arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    p2 = theta - 0.5 * G * 4
    ax.scatter([2.0], [p2], color=COLORS["red"], zorder=3, s=40)
    ax.annotate(f"2.00 move: {p2:+.3f}", xy=(2.0, p2), xytext=(0.6, -0.1), fontsize=9.5, color=COLORS["red"],
                arrowprops=dict(arrowstyle="->", color=COLORS["red"], lw=0.8))
    ax.set_ylim(-0.12, 0.1)
    ax.set_xlabel("Stock move over the day, ΔS"); ax.set_ylabel("PnL per option")
    ax.set_title("Short gamma: small moves pay theta, big moves cost")
    save(fig, f"{MOD}/06-short-gamma-daily-pnl")


# ---------------------------------------------------------------------------
# 07: PnL decomposition waterfall (Example 1 output)
# ---------------------------------------------------------------------------
def diagram_07():
    labels = ["Spread\ncapture", "Rebates", "Hedging", "Adverse\nselection", "Inventory\nnoise"]
    vals = [5925.00, 1185.00, -308.10, -2092.80, 1116.08]
    assert abs(sum(vals) - 5825.18) < 0.01
    fig, ax = plt.subplots()
    waterfall(ax, labels, vals, total_label="Total")
    ax.set_ylim(0, 8000)
    ax.set_ylabel("PnL (\\$)")
    ax.set_title("Every dollar in one bucket: the lines sum to 5,825")
    save(fig, f"{MOD}/07-pnl-waterfall")


# ---------------------------------------------------------------------------
# 08: fill probability and filling-order size vs queue position (Example 2)
# ---------------------------------------------------------------------------
def diagram_08():
    ahead = [0, 500, 1000, 2000, 4000]
    pfill = [0.998, 0.931, 0.768, 0.372, 0.031]
    size = [301, 548, 627, 692, 796]
    labels = [f"{a:,}" for a in ahead]
    x = np.arange(len(ahead))
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.4))
    ax1.bar(x, [p * 100 for p in pfill], color=COLORS["accent"], width=0.62)
    for xi, p in zip(x, pfill):
        ax1.text(xi, p * 100 + 2, f"{p:.0%}", ha="center", fontsize=9)
    ax1.set_ylim(0, 115)
    ax1.set_title("P(fill within 60s)", fontsize=10)
    ax1.set_ylabel("%")
    ax2.bar(x, size, color=COLORS["blue"], width=0.62)
    for xi, s in zip(x, size):
        ax2.text(xi, s + 15, f"{s}", ha="center", fontsize=9)
    ax2.set_ylim(0, 920)
    ax2.set_title("Avg size of the order that fills you", fontsize=10)
    ax2.set_ylabel("Shares")
    for ax in (ax1, ax2):
        ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=9)
        ax.set_xlabel("Shares ahead in queue")
        ax.grid(axis="x", visible=False)
    fig.suptitle("Back of the queue: fewer fills, and bigger (more toxic) ones", fontsize=10.5, y=1.02)
    fig.tight_layout()
    save(fig, f"{MOD}/08-queue-position")


if __name__ == "__main__":
    diagram_01(); diagram_02(); diagram_03(); diagram_04a(); diagram_04b()
    diagram_05a(); diagram_05b(); diagram_06(); diagram_07(); diagram_08()
