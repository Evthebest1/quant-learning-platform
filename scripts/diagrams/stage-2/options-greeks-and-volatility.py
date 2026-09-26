import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from math import erf, exp, log, pi, sqrt

MOD = "stage-2/options-greeks-and-volatility"


def norm_cdf(x):
    return 0.5 * (1 + erf(x / sqrt(2)))


def norm_pdf(x):
    return exp(-x * x / 2) / sqrt(2 * pi)


def d1d2(S, K, T, r, sigma):
    d1 = (log(S / K) + (r + sigma**2 / 2) * T) / (sigma * sqrt(T))
    return d1, d1 - sigma * sqrt(T)


def bs_call(S, K, T, r, sigma):
    d1, d2 = d1d2(S, K, T, r, sigma)
    return S * norm_cdf(d1) - K * exp(-r * T) * norm_cdf(d2)


def call_delta(S, K, T, r, sigma):
    d1, _ = d1d2(S, K, T, r, sigma)
    return norm_cdf(d1)


def gamma(S, K, T, r, sigma):
    d1, _ = d1d2(S, K, T, r, sigma)
    return norm_pdf(d1) / (S * sigma * sqrt(T))


def vega(S, K, T, r, sigma):
    d1, _ = d1d2(S, K, T, r, sigma)
    return S * norm_pdf(d1) * sqrt(T) / 100  # per 1 vol point


def theta_call(S, K, T, r, sigma):
    d1, d2 = d1d2(S, K, T, r, sigma)
    return (-S * norm_pdf(d1) * sigma / (2 * sqrt(T)) - r * K * exp(-r * T) * norm_cdf(d2)) / 365


# ---------------------------------------------------------------------------
# 01: long/short call/put profit diagrams
# ---------------------------------------------------------------------------
def diagram_01():
    K, prem_c, prem_p = 50, 4.0, 3.5
    S = np.linspace(20, 80, 400)
    call_profit = np.maximum(S - K, 0) - prem_c
    put_profit = np.maximum(K - S, 0) - prem_p

    fig, axes = plt.subplots(2, 2, figsize=(6.4, 5.6), sharex=True)
    specs = [
        ("Long call", call_profit, prem_c),
        ("Short call", -call_profit, -prem_c),
        ("Long put", put_profit, prem_p),
        ("Short put", -put_profit, -prem_p),
    ]
    for ax, (title, profit, cap) in zip(axes.flat, specs):
        color = COLORS["accent"] if "Long" in title else COLORS["blue"]
        ax.plot(S, profit, color=color)
        ax.axhline(0, color=COLORS["grid"], linewidth=1)
        ax.axvline(K, color=COLORS["muted"], linewidth=1, linestyle="--")
        ax.set_title(title, fontsize=10)
        ax.set_ylim(-15, 15)
        ax.tick_params(labelsize=8)
    axes[0, 0].annotate(f"strike K={K}", xy=(K, 0), xytext=(K + 3, -12),
                         fontsize=8, color=COLORS["muted"],
                         arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=0.8))
    for ax in axes[1]:
        ax.set_xlabel("Stock price at expiration (S)", fontsize=9)
    for ax in axes[:, 0]:
        ax.set_ylabel("Profit", fontsize=9)
    fig.suptitle("The four basic option positions", fontsize=11, color=COLORS["fg"])
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    save(fig, f"{MOD}/01-four-payoff-shapes")


# ---------------------------------------------------------------------------
# 02: intrinsic value vs time value
# ---------------------------------------------------------------------------
def diagram_02():
    K, T, r, sigma = 60, 60 / 365, 0.04, 0.30
    S = np.linspace(35, 85, 300)
    intrinsic = np.maximum(S - K, 0)
    premium = np.array([bs_call(s, K, T, r, sigma) for s in S])

    fig, ax = plt.subplots()
    ax.plot(S, intrinsic, color=COLORS["muted"], linestyle="--", label="Intrinsic value")
    ax.plot(S, premium, color=COLORS["accent"], label="Premium (intrinsic + time value)")
    ax.fill_between(S, intrinsic, premium, color=COLORS["blue"], alpha=0.25, linewidth=0)
    atm_idx = np.argmin(np.abs(S - K))
    ax.annotate("time value\n(peaks at-the-money)", xy=(K, (intrinsic[atm_idx] + premium[atm_idx]) / 2),
                xytext=(K + 10, premium[atm_idx] + 3), fontsize=8, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.axvline(K, color=COLORS["grid"], linewidth=1, linestyle=":")
    ax.set_xlabel("Stock price (S)")
    ax.set_ylabel("Value")
    ax.set_title("A call's premium = intrinsic value + time value")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/02-intrinsic-vs-time-value")


# ---------------------------------------------------------------------------
# 03: Black-Scholes price vs payoff at expiration
# ---------------------------------------------------------------------------
def diagram_03():
    K, r, sigma = 100, 0.05, 0.20
    S = np.linspace(60, 140, 300)
    payoff = np.maximum(S - K, 0)
    price_3m = np.array([bs_call(s, K, 0.25, r, sigma) for s in S])

    fig, ax = plt.subplots()
    ax.plot(S, payoff, color=COLORS["muted"], linestyle="--", label="Payoff at expiration ($T=0$)")
    ax.plot(S, price_3m, color=COLORS["accent"], label="Black-Scholes price ($T=0.25$)")
    ax.axvline(K, color=COLORS["grid"], linewidth=1, linestyle=":")
    ax.annotate("model price sits above the kinked\npayoff — that gap is time value,\npriced in probabilistically",
                xy=(100, bs_call(100, K, 0.25, r, sigma)), xytext=(95, 20),
                fontsize=8, color=COLORS["fg"], ha="center",
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Stock price (S)")
    ax.set_ylabel("Call value")
    ax.set_title("Black-Scholes smooths the kinked payoff into a curve")
    ax.legend(fontsize=8, loc="upper left", bbox_to_anchor=(0, 0.88))
    save(fig, f"{MOD}/03-bs-price-vs-payoff")


# ---------------------------------------------------------------------------
# 04: delta vs spot for call and put
# ---------------------------------------------------------------------------
def diagram_04():
    K, T, r, sigma = 100, 0.25, 0.05, 0.25
    S = np.linspace(50, 150, 300)
    dc = np.array([call_delta(s, K, T, r, sigma) for s in S])
    dp = dc - 1

    fig, ax = plt.subplots()
    ax.plot(S, dc, color=COLORS["accent"], label="Call delta: 0 to 1")
    ax.plot(S, dp, color=COLORS["blue"], label="Put delta: −1 to 0")
    ax.axhline(0, color=COLORS["grid"], linewidth=1)
    ax.axvline(K, color=COLORS["muted"], linewidth=1, linestyle="--")
    ax.annotate("K (at-the-money,\ndelta near ±0.5)", xy=(K, 0.5), xytext=(105, 0.15),
                fontsize=8, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Stock price (S)")
    ax.set_ylabel("Delta")
    ax.set_title("Delta runs from 0 to 1 (call) or −1 to 0 (put)")
    ax.legend(fontsize=8, loc="center left")
    save(fig, f"{MOD}/04-delta-vs-spot")


# ---------------------------------------------------------------------------
# 05a: gamma vs spot, peak at strike
# ---------------------------------------------------------------------------
def diagram_05a():
    K, T, r, sigma = 100, 0.25, 0.05, 0.25
    S = np.linspace(60, 140, 300)
    g = np.array([gamma(s, K, T, r, sigma) for s in S])

    fig, ax = plt.subplots()
    ax.plot(S, g, color=COLORS["accent"])
    ax.axvline(K, color=COLORS["muted"], linewidth=1, linestyle="--")
    peak = g.max()
    ax.annotate("gamma peaks at-the-money", xy=(K, peak), xytext=(105, peak * 0.85),
                fontsize=8, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Stock price (S)")
    ax.set_ylabel("Gamma")
    ax.set_title("Gamma is largest at-the-money, near zero far from it")
    save(fig, f"{MOD}/05-gamma-vs-spot")


# ---------------------------------------------------------------------------
# 05b: gamma vs spot, short-dated vs longer-dated (sharpens near expiry)
# ---------------------------------------------------------------------------
def diagram_05b():
    K, r, sigma = 100, 0.05, 0.25
    S = np.linspace(70, 130, 300)
    g_long = np.array([gamma(s, K, 60 / 365, r, sigma) for s in S])
    g_short = np.array([gamma(s, K, 5 / 365, r, sigma) for s in S])

    fig, ax = plt.subplots()
    ax.plot(S, g_long, color=COLORS["blue"], label="60 days to expiration")
    ax.plot(S, g_short, color=COLORS["accent"], label="5 days to expiration")
    ax.axvline(K, color=COLORS["grid"], linewidth=1, linestyle=":")
    ax.set_xlabel("Stock price (S)")
    ax.set_ylabel("Gamma")
    ax.set_title("Gamma's ATM peak sharpens as expiration nears")
    ax.legend(fontsize=8)
    save(fig, f"{MOD}/05-gamma-vs-time-to-expiry")


# ---------------------------------------------------------------------------
# 06: gamma/theta vs vega, opposite behavior across time to expiration
# ---------------------------------------------------------------------------
def diagram_06():
    K, S, r, sigma = 100, 100, 0.05, 0.25
    days = np.linspace(5, 365, 200)
    T = days / 365
    g = np.array([gamma(S, K, t, r, sigma) for t in T])
    th = np.array([-theta_call(S, K, t, r, sigma) for t in T])  # decay magnitude
    v = np.array([vega(S, K, t, r, sigma) for t in T])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.2))
    ax1.plot(days, g, color=COLORS["accent"], label="Gamma")
    ax1b = ax1.twinx()
    ax1b.plot(days, th, color=COLORS["blue"], label="|Theta|")
    ax1.set_xlabel("Days to expiration")
    ax1.set_ylabel("Gamma", color=COLORS["accent"])
    ax1b.set_ylabel("|Theta| ($/day)", color=COLORS["blue"])
    ax1b.spines["top"].set_visible(False)
    ax1.set_title("Gamma & theta:\nlargest short-dated", fontsize=9)
    ax1.tick_params(labelsize=8)
    ax1b.tick_params(labelsize=8)

    ax2.plot(days, v, color=COLORS["accent"])
    ax2.set_xlabel("Days to expiration")
    ax2.set_ylabel("Vega ($ per vol pt)")
    ax2.set_title("Vega:\nlargest long-dated", fontsize=9)
    ax2.tick_params(labelsize=8)
    fig.suptitle("ATM Greeks move opposite ways as expiration nears", fontsize=10, color=COLORS["fg"], y=1.04)
    fig.tight_layout(rect=[0, 0, 1, 0.86])
    save(fig, f"{MOD}/06-gamma-theta-vega-vs-time")


# ---------------------------------------------------------------------------
# 07: solving for implied volatility by iteration
# ---------------------------------------------------------------------------
def diagram_07():
    S, K, T, r = 50, 50, 0.25, 0.04
    sigmas = np.linspace(0.05, 0.45, 200)
    prices = np.array([bs_call(S, K, T, r, s) for s in sigmas])
    market_price = 2.98
    guesses = [0.20, 0.28, 0.275]

    fig, ax = plt.subplots()
    ax.plot(sigmas, prices, color=COLORS["accent"])
    ax.axhline(market_price, color=COLORS["muted"], linestyle="--", linewidth=1,
               label=f"observed market price (${market_price})")
    for g in guesses:
        ax.plot([g], [bs_call(S, K, T, r, g)], marker="o", color=COLORS["blue"], markersize=5)
    ax.annotate("0.20 → too low", xy=(0.20, bs_call(S, K, T, r, 0.20)), xytext=(0.06, 1.2),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("0.275 → matches\n(implied vol)", xy=(0.275, bs_call(S, K, T, r, 0.275)), xytext=(0.30, 1.6),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Volatility guess (σ)")
    ax.set_ylabel("Black-Scholes call price")
    ax.set_title("Implied vol: find the σ that matches the market price")
    ax.legend(fontsize=8, loc="lower right")
    save(fig, f"{MOD}/07-solving-implied-volatility")


# ---------------------------------------------------------------------------
# 08: smile vs skew
# ---------------------------------------------------------------------------
def diagram_08():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.4), sharey=False)

    strikes = [85, 95, 100, 105, 115]
    ivs = [32, 26, 22, 20, 19]
    ax1.plot(strikes, ivs, color=COLORS["accent"], marker="o", markersize=4)
    ax1.axvline(100, color=COLORS["grid"], linewidth=1, linestyle=":")
    ax1.set_xlabel("Strike", fontsize=9)
    ax1.set_ylabel("Implied volatility (%)", fontsize=9)
    ax1.set_title("Equity skew\n(downside costs more)", fontsize=9)
    ax1.tick_params(labelsize=8)

    moneyness = [-1, 0, 1]
    fx_ivs = [12, 9, 11.5]
    ax2.plot(moneyness, fx_ivs, color=COLORS["blue"], marker="o", markersize=4)
    ax2.set_xticks(moneyness)
    ax2.set_xticklabels(["OTM put", "ATM", "OTM call"], fontsize=8)
    ax2.set_ylabel("Implied volatility (%)", fontsize=9)
    ax2.set_title("FX smile\n(both tails elevated)", fontsize=9)
    ax2.tick_params(labelsize=8)

    fig.suptitle("Two shapes implied volatility takes across strikes", fontsize=10, color=COLORS["fg"])
    fig.tight_layout(rect=[0, 0, 1, 0.88])
    save(fig, f"{MOD}/08-smile-vs-skew")


# ---------------------------------------------------------------------------
# 09: delta-hedge rebalancing cycle (buy high, sell low)
# ---------------------------------------------------------------------------
def diagram_09():
    stock = [100, 103, 100]
    shares = [500, 610, 500]
    t = [0, 1, 2]

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 4.2), sharex=True)
    ax1.plot(t, stock, color=COLORS["accent"], marker="o")
    ax1.set_ylabel("Stock price", fontsize=9)
    ax1.tick_params(labelsize=8)
    ax1.set_title("Delta-hedge rebalancing: short options force\nbuying after a rise, selling after it reverses", fontsize=9)

    ax2.step(t, shares, color=COLORS["blue"], marker="o", where="post")
    ax2.annotate("buy 110\nmore shares", xy=(0.5, 555), fontsize=8, color=COLORS["fg"])
    ax2.annotate("sell 110 shares\nback, at a lower price", xy=(1.3, 555), fontsize=8, color=COLORS["fg"])
    ax2.set_ylabel("Hedge shares held", fontsize=9)
    ax2.set_xlabel("Day", fontsize=9)
    ax2.set_xticks(t)
    ax2.tick_params(labelsize=8)
    fig.tight_layout()
    save(fig, f"{MOD}/09-delta-hedge-rebalancing")


if __name__ == "__main__":
    diagram_01()
    diagram_02()
    diagram_03()
    diagram_04()
    diagram_05a()
    diagram_05b()
    diagram_06()
    diagram_07()
    diagram_08()
    diagram_09()
