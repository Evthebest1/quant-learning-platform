import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch
from math import erf, exp, log, sqrt, pi

MOD = "stage-3/stochastic-processes"


def box(ax, x, y, w, h, text, fc=None, fontsize=9.5, ec=None):
    fc = fc or COLORS["grid"]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                                 linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def norm_cdf(x):
    return 0.5 * (1 + erf(x / sqrt(2)))


def norm_pdf(x, mu=0.0, var=1.0):
    return np.exp(-(x - mu) ** 2 / (2 * var)) / np.sqrt(2 * pi * var)


# ---------------------------------------------------------------------------
# 01: random walk sample paths + sqrt(n) envelope
# ---------------------------------------------------------------------------
def diagram_01():
    rng = np.random.default_rng(0)
    n_steps, n_show = 100, 40
    steps = rng.choice([-1, 1], size=(n_show, n_steps))
    paths = np.cumsum(steps, axis=1)
    paths = np.hstack([np.zeros((n_show, 1)), paths])
    n = np.arange(n_steps + 1)

    fig, ax = plt.subplots()
    for p in paths:
        ax.plot(n, p, color=COLORS["muted"], linewidth=0.6, alpha=0.5)
    sd = np.sqrt(n)
    ax.plot(n, sd, color=COLORS["accent"], linewidth=1.8, label="±1 SD = ±√n")
    ax.plot(n, -sd, color=COLORS["accent"], linewidth=1.8)
    ax.plot(n, 1.96 * sd, color=COLORS["blue"], linewidth=1.4, linestyle="--", label="±1.96 SD (~95%)")
    ax.plot(n, -1.96 * sd, color=COLORS["blue"], linewidth=1.4, linestyle="--")
    ax.axhline(0, color=COLORS["grid"], linewidth=1)
    ax.set_xlabel("Step n")
    ax.set_ylabel("Position $S_n$")
    ax.set_title("40 random-walk paths: spread grows like √n, not n")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/01-random-walk-fan")


# ---------------------------------------------------------------------------
# 02: Markov chain — Calm/Volatile regime transitions
# ---------------------------------------------------------------------------
def diagram_02():
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.axis("off"); ax.grid(False)
    ax.set_xlim(0, 10); ax.set_ylim(0, 4)

    box(ax, 0.8, 1.2, 2.4, 1.4, "Calm", fc=COLORS["accent"], fontsize=11)
    box(ax, 6.8, 1.2, 2.4, 1.4, "Volatile", fc=COLORS["blue"], fontsize=11)

    # cross transitions
    ax.annotate("", xy=(6.8, 2.3), xytext=(3.2, 2.3),
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=1.6,
                                 connectionstyle="arc3,rad=-0.3"))
    ax.text(5.0, 3.0, "0.1", fontsize=9.5, color=COLORS["fg"], ha="center")
    ax.annotate("", xy=(3.2, 1.5), xytext=(6.8, 1.5),
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=1.6,
                                 connectionstyle="arc3,rad=-0.3"))
    ax.text(5.0, 0.65, "0.3", fontsize=9.5, color=COLORS["fg"], ha="center")

    # self loops
    ax.annotate("", xy=(1.4, 2.62), xytext=(2.6, 2.62),
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=1.4,
                                 connectionstyle="arc3,rad=1.4"))
    ax.text(2.0, 3.55, "0.9", fontsize=9.5, color=COLORS["fg"], ha="center")
    ax.annotate("", xy=(7.4, 2.62), xytext=(8.6, 2.62),
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=1.4,
                                 connectionstyle="arc3,rad=1.4"))
    ax.text(8.0, 3.55, "0.7", fontsize=9.5, color=COLORS["fg"], ha="center")

    ax.set_title("A Markov chain: only today's regime sets tomorrow's odds", fontsize=10.5)
    save(fig, f"{MOD}/02-regime-transition-diagram")


# ---------------------------------------------------------------------------
# 03: Brownian motion sample paths + sqrt(t) envelope
# ---------------------------------------------------------------------------
def diagram_03():
    rng = np.random.default_rng(7)
    T, n_steps, n_show = 4.0, 800, 25
    dt = T / n_steps
    dW = rng.normal(0.0, np.sqrt(dt), size=(n_show, n_steps))
    W = np.hstack([np.zeros((n_show, 1)), np.cumsum(dW, axis=1)])
    t = np.linspace(0, T, n_steps + 1)

    fig, ax = plt.subplots()
    for w in W:
        ax.plot(t, w, color=COLORS["muted"], linewidth=0.6, alpha=0.5)
    sd = np.sqrt(t)
    ax.plot(t, sd, color=COLORS["accent"], linewidth=1.8, label="±1 SD = ±√t")
    ax.plot(t, -sd, color=COLORS["accent"], linewidth=1.8)
    ax.axhline(0, color=COLORS["grid"], linewidth=1)
    ax.set_xlabel("Time t")
    ax.set_ylabel("$W_t$")
    ax.set_title("Brownian motion: the random walk with steps shrunk to zero")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/03-brownian-motion-paths")


# ---------------------------------------------------------------------------
# 04a: GBM sample paths — mean path pulls away from median path
# ---------------------------------------------------------------------------
def diagram_04a():
    rng = np.random.default_rng(2)
    S0, mu, sigma, T, n_steps, n_show = 100.0, 0.08, 0.20, 1.0, 252, 20
    dt = T / n_steps
    Z = rng.normal(0.0, 1.0, size=(n_show, n_steps))
    log_inc = (mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z
    S = S0 * np.exp(np.cumsum(log_inc, axis=1))
    S = np.hstack([np.full((n_show, 1), S0), S])
    t = np.linspace(0, T, n_steps + 1)

    fig, ax = plt.subplots()
    for s in S:
        ax.plot(t, s, color=COLORS["muted"], linewidth=0.6, alpha=0.5)
    ax.plot(t, S0 * np.exp(mu * t), color=COLORS["accent"], linewidth=2, label="Mean path $S_0e^{\\mu t}$")
    ax.plot(t, S0 * np.exp((mu - 0.5 * sigma**2) * t), color=COLORS["blue"], linewidth=2,
            linestyle="--", label="Median path $S_0e^{(\\mu-\\frac{1}{2}\\sigma^2)t}$")
    ax.set_xlabel("Time (years)")
    ax.set_ylabel("Price $S_t$")
    ax.set_title("GBM paths: the mean path outruns the typical (median) path")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/04-gbm-paths-mean-vs-median")


# ---------------------------------------------------------------------------
# 04b: GBM terminal distribution — log-normal, mean above median
# ---------------------------------------------------------------------------
def diagram_04b():
    S0, mu, sigma, T = 100.0, 0.08, 0.20, 1.0
    m_log, v_log = (mu - 0.5 * sigma**2) * T, sigma**2 * T
    s = np.linspace(30, 220, 500)
    with np.errstate(divide="ignore"):
        pdf = norm_pdf(np.log(s / S0), m_log, v_log) / s
    mean_S = S0 * np.exp(mu * T)
    median_S = S0 * np.exp(m_log)

    fig, ax = plt.subplots()
    ax.plot(s, pdf, color=COLORS["accent"])
    ax.fill_between(s, pdf, color=COLORS["accent"], alpha=0.15, linewidth=0)
    ax.axvline(median_S, color=COLORS["blue"], linewidth=1.6, linestyle="--", label=f"Median ≈ {median_S:.0f}")
    ax.axvline(mean_S, color=COLORS["fg"], linewidth=1.6, linestyle=":", label=f"Mean ≈ {mean_S:.0f}")
    ax.annotate("long right tail\npulls the mean up", xy=(160, pdf[np.argmin(np.abs(s - 160))]),
                xytext=(150, pdf.max() * 0.6), fontsize=8, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Price at 1 year ($S_T$)")
    ax.set_ylabel("Probability density")
    ax.set_title("The GBM terminal price is log-normal, not normal")
    ax.legend(fontsize=8, loc="upper right")
    save(fig, f"{MOD}/04-gbm-terminal-distribution")


# ---------------------------------------------------------------------------
# 05: volatility drag — mean vs typical (median) growth rate as sigma rises
# ---------------------------------------------------------------------------
def diagram_05():
    mu = 0.12
    sigma = np.linspace(0, 0.6, 200)
    median_growth = mu - 0.5 * sigma**2

    fig, ax = plt.subplots()
    ax.axhline(mu, color=COLORS["muted"], linewidth=1.6, linestyle=":", label=f"Mean return $\\mu$ = {mu:.0%}")
    ax.plot(sigma, median_growth, color=COLORS["accent"], linewidth=2,
            label="Typical growth $\\mu-\\frac{1}{2}\\sigma^2$")
    for s_pt, name in [(0.40, "Fund A"), (0.15, "Fund B")]:
        g = mu - 0.5 * s_pt**2
        ax.plot([s_pt], [g], marker="o", color=COLORS["blue"], markersize=5, zorder=5)
        ax.annotate(f"{name}\nσ={s_pt:.2f}", xy=(s_pt, g), xytext=(s_pt + 0.02, g - 0.035),
                    fontsize=8, color=COLORS["fg"])
    ax.set_xlabel("Volatility σ")
    ax.set_ylabel("Growth rate per year")
    ax.set_title("Volatility drag: same average return, slower typical compounding")
    ax.legend(fontsize=8, loc="lower left")
    save(fig, f"{MOD}/05-volatility-drag")


# ---------------------------------------------------------------------------
# 06: Euler-Maruyama discretization error shrinks like sqrt(dt)
# ---------------------------------------------------------------------------
def diagram_06():
    rng = np.random.default_rng(11)
    S0, mu, sigma, T = 100.0, 0.08, 0.20, 1.0
    n_paths, n_fine = 10_000, 256
    dW = rng.normal(0.0, np.sqrt(T / n_fine), size=(n_paths, n_fine))
    W_T = dW.sum(axis=1)
    exact = S0 * np.exp((mu - 0.5 * sigma**2) * T + sigma * W_T)

    ns = [4, 16, 64, 256]
    errors = []
    for n in ns:
        dt = T / n
        dW_n = dW.reshape(n_paths, n, n_fine // n).sum(axis=2)
        S = np.full(n_paths, S0)
        for k in range(n):
            S = S + mu * S * dt + sigma * S * dW_n[:, k]
        errors.append(np.mean(np.abs(S - exact)))

    fig, ax = plt.subplots()
    ax.loglog(ns, errors, color=COLORS["accent"], marker="o", markersize=6, label="Euler-Maruyama error")
    ref = errors[0] * np.sqrt(ns[0] / np.array(ns))
    ax.loglog(ns, ref, color=COLORS["blue"], linestyle="--", label="reference slope: error ∝ 1/√n")
    ax.set_xlabel("Steps per year (n)")
    ax.set_ylabel("Average path error ($)")
    ax.set_title("Euler-Maruyama converges slowly: 4x the steps, half the error")
    ax.legend(fontsize=8)
    save(fig, f"{MOD}/06-euler-maruyama-convergence")


# ---------------------------------------------------------------------------
# 07a: OU paths from different starting points, pulled to the mean
# ---------------------------------------------------------------------------
def diagram_07a():
    rng = np.random.default_rng(5)
    theta, m, sigma = 2.0, 0.0, 0.3
    T, n_steps = 1.0, 252
    dt = T / n_steps
    phi = np.exp(-theta * dt)
    sd = sigma * np.sqrt((1 - np.exp(-2 * theta * dt)) / (2 * theta))
    t = np.linspace(0, T, n_steps + 1)
    half_life = np.log(2) / theta

    fig, ax = plt.subplots()
    for X0, color in [(-1.2, COLORS["blue"]), (1.2, COLORS["accent"])]:
        X = np.full(1, X0)
        path = [X0]
        for k in range(n_steps):
            X = m + phi * (X - m) + sd * rng.standard_normal(1)
            path.append(X[0])
        ax.plot(t, path, color=color, linewidth=1.4, alpha=0.85)
        ax.plot(t, m + (X0 - m) * np.exp(-theta * t), color=color, linewidth=1.6, linestyle="--")
    ax.axhline(m, color=COLORS["grid"], linewidth=1)
    ax.axvline(half_life, color=COLORS["muted"], linewidth=1, linestyle=":")
    ax.annotate(f"half-life ≈ {half_life:.2f}y\n(gap halved)", xy=(half_life, 0.6), xytext=(half_life + 0.08, 0.85),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Time (years)")
    ax.set_ylabel("$X_t$")
    ax.set_title("OU process: the spring pulls every path back to the mean")
    save(fig, f"{MOD}/07-ou-mean-reversion-paths")


# ---------------------------------------------------------------------------
# 07b: OU stationary distribution
# ---------------------------------------------------------------------------
def diagram_07b():
    theta, sigma = 2.0, 0.3
    s = sigma / np.sqrt(2 * theta)
    x = np.linspace(-4 * s, 4 * s, 400)
    pdf = norm_pdf(x, 0.0, s**2)

    fig, ax = plt.subplots()
    ax.plot(x, pdf, color=COLORS["accent"], linewidth=2)
    ax.fill_between(x, pdf, color=COLORS["accent"], alpha=0.15, linewidth=0)
    for k, ls in [(1, "--"), (2, ":")]:
        ax.axvline(k * s, color=COLORS["blue"], linewidth=1.2, linestyle=ls)
        ax.axvline(-k * s, color=COLORS["blue"], linewidth=1.2, linestyle=ls)
    ax.annotate(f"stationary SD = σ/√(2θ) ≈ {s:.2f}", xy=(s, pdf.max() * 0.4), xytext=(s + 0.15, pdf.max() * 0.75),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("$X_\\infty$")
    ax.set_ylabel("Probability density")
    ax.set_title("Long-run distribution: the spring caps how far it can wander")
    save(fig, f"{MOD}/07-ou-stationary-distribution")


# ---------------------------------------------------------------------------
# 08a: a diffusion path vs the same path plus jumps
# ---------------------------------------------------------------------------
def diagram_08a():
    # Same underlying diffusion for both paths; one explicit jump inserted at t=0.55
    # so the two paths are identical up to the jump, then run parallel — the clearest
    # way to show "a jump can't be rebalanced away."
    rng = np.random.default_rng(4)
    S0, mu, sigma, muJ = 100.0, 0.05, 0.15, -0.12
    T, n_steps = 1.0, 252
    jump_step = int(0.55 * n_steps)
    dt = T / n_steps
    t = np.linspace(0, T, n_steps + 1)
    Z = rng.standard_normal(n_steps)
    diff_inc = (mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z
    jump_inc = np.zeros(n_steps)
    jump_inc[jump_step] = muJ

    S_diff = S0 * np.exp(np.concatenate([[0], np.cumsum(diff_inc)]))
    S_jump = S0 * np.exp(np.concatenate([[0], np.cumsum(diff_inc + jump_inc)]))
    jump_time = t[jump_step + 1]

    fig, ax = plt.subplots()
    ax.plot(t, S_diff, color=COLORS["blue"], linewidth=1.8, label="Pure diffusion (GBM)")
    ax.plot(t, S_jump, color=COLORS["accent"], linewidth=1.8, label="Diffusion + one jump")
    ax.axvline(jump_time, color=COLORS["red"], linewidth=0.8, linestyle=":", alpha=0.8)
    ax.annotate("jump: price gaps down,\nno chance to rebalance", xy=(jump_time, S_jump[jump_step + 1]),
                xytext=(0.05, S_diff.min() * 0.97), fontsize=8, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Time (years)")
    ax.set_ylabel("Price")
    ax.set_title("Same Brownian path, with and without one jump")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/08-jump-vs-diffusion-paths")


# ---------------------------------------------------------------------------
# 08b: fat tails — jump-diffusion vs matched-variance pure diffusion
# ---------------------------------------------------------------------------
def diagram_08b():
    rng = np.random.default_rng(8)
    n_days, dt = 500_000, 1 / 252
    sigma, lam, muJ, dJ = 0.15, 1.0, -0.10, 0.05

    n_jumps = rng.poisson(lam * dt, size=n_days)
    jumps = rng.normal(muJ * n_jumps, dJ * np.sqrt(n_jumps))
    r_jd = sigma * np.sqrt(dt) * rng.standard_normal(n_days) + jumps
    total_vol = np.sqrt(sigma**2 + lam * (muJ**2 + dJ**2))
    r_gbm = total_vol * np.sqrt(dt) * rng.standard_normal(n_days)

    fig, ax = plt.subplots()
    bins = np.linspace(-0.15, 0.10, 80)
    ax.hist(r_gbm, bins=bins, color=COLORS["blue"], alpha=0.6, density=True, label="Pure diffusion (same volatility)")
    ax.hist(r_jd, bins=bins, color=COLORS["accent"], alpha=0.6, density=True, label="Diffusion + jumps")
    ax.set_yscale("log")
    ax.set_ylim(bottom=1e-2)
    ax.axvline(-0.05, color=COLORS["red"], linewidth=1, linestyle="--")
    ax.annotate("−5% day: ~once a year\nwith jumps, ~never without", xy=(-0.05, 0.3), xytext=(-0.145, 3),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Daily log return")
    ax.set_ylabel("Density (log scale)")
    ax.set_title("Same volatility, very different tails")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/08-fat-tails-histogram")


# ---------------------------------------------------------------------------
# 09a: Monte Carlo convergence — estimate + 95% CI narrows as N grows
# ---------------------------------------------------------------------------
def diagram_09a():
    rng = np.random.default_rng(42)
    S0, K, r, sigma, T = 100.0, 100.0, 0.05, 0.20, 1.0
    N_max = 100_000
    Z = rng.standard_normal(N_max)
    ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)
    disc_payoff = np.exp(-r * T) * np.maximum(ST - K, 0.0)

    Ns = np.unique(np.geomspace(50, N_max, 40).astype(int))
    running_mean = np.array([disc_payoff[:n].mean() for n in Ns])
    running_se = np.array([disc_payoff[:n].std(ddof=1) / np.sqrt(n) for n in Ns])
    bs_price = 10.4506

    fig, ax = plt.subplots()
    ax.plot(Ns, running_mean, color=COLORS["accent"], linewidth=1.8, label="Monte Carlo estimate")
    ax.fill_between(Ns, running_mean - 1.96 * running_se, running_mean + 1.96 * running_se,
                     color=COLORS["accent"], alpha=0.2, linewidth=0, label="95% confidence interval")
    ax.axhline(bs_price, color=COLORS["muted"], linewidth=1.4, linestyle="--", label=f"Black-Scholes = {bs_price}")
    ax.set_xscale("log")
    ax.set_xlabel("Number of simulated paths (N)")
    ax.set_ylabel("Call price estimate")
    ax.set_title("Monte Carlo error shrinks like 1/√N")
    ax.legend(fontsize=8, loc="upper right")
    save(fig, f"{MOD}/09-monte-carlo-convergence")


# ---------------------------------------------------------------------------
# 09b: path simulation — Asian payoff uses the average, not the endpoint
# ---------------------------------------------------------------------------
def diagram_09b():
    rng = np.random.default_rng(7)
    S0, mu, sigma, T, n_steps = 100.0, 0.05, 0.20, 1.0, 252
    dt = T / n_steps
    Z = rng.standard_normal((6, n_steps))
    log_inc = (mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z
    S = S0 * np.exp(np.cumsum(log_inc, axis=1))
    S = np.hstack([np.full((6, 1), S0), S])
    t = np.linspace(0, T, n_steps + 1)

    fig, ax = plt.subplots()
    for s in S[1:]:
        ax.plot(t, s, color=COLORS["muted"], linewidth=0.7, alpha=0.5)
    highlight = S[0]
    running_avg = np.cumsum(highlight) / np.arange(1, len(highlight) + 1)
    ax.plot(t, highlight, color=COLORS["blue"], linewidth=1.8, label="One simulated path")
    ax.plot(t, running_avg, color=COLORS["accent"], linewidth=1.8, label="Running average of that path")
    ax.annotate(f"terminal price\n{highlight[-1]:.0f}", xy=(1, highlight[-1]), xytext=(0.75, highlight[-1] + 12),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate(f"average price\n{running_avg[-1]:.0f}", xy=(1, running_avg[-1]), xytext=(0.78, running_avg[-1] - 18),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Time (years)")
    ax.set_ylabel("Price")
    ax.set_title("An Asian option needs the whole path, not just $S_T$")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/09-path-simulation-averaging")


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
    diagram_08a()
    diagram_08b()
    diagram_09a()
    diagram_09b()
