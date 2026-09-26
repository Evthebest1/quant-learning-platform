import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np

MOD = "stage-3/portfolio-theory-and-risk"


# ---------------------------------------------------------------------------
# 01: portfolio volatility vs correlation — the diversification gap
# ---------------------------------------------------------------------------
def diagram_01():
    rho = np.linspace(-1, 1, 200)
    sigma_p = np.sqrt(0.0288 * (1 + rho))
    naive = 0.24

    fig, ax = plt.subplots()
    ax.plot(rho, sigma_p, color=COLORS["accent"], linewidth=2, label="Actual $\\sigma_p$")
    ax.axhline(naive, color=COLORS["muted"], linewidth=1.4, linestyle="--", label="Naive weighted average (24%)")
    for r_pt in [1, 0.3, 0, -0.5]:
        s = np.sqrt(0.0288 * (1 + r_pt))
        ax.plot([r_pt], [s], marker="o", color=COLORS["blue"], markersize=5, zorder=5)
    ax.set_xlabel("Correlation ρ between A and B")
    ax.set_ylabel("Portfolio volatility $\\sigma_p$")
    ax.set_title("A 60/40 portfolio: only ρ=1 matches the naive average")
    ax.legend(fontsize=8.5, loc="upper left")
    save(fig, f"{MOD}/01-volatility-vs-correlation")


# ---------------------------------------------------------------------------
# 02: the diversification curve — volatility falls toward a systematic floor
# ---------------------------------------------------------------------------
def diagram_02():
    N = np.arange(1, 101)
    sigma = 0.30
    rho = 0.2
    sigma_p = np.sqrt(sigma**2 / N + (1 - 1 / N) * rho * sigma**2)
    sigma_p_indep = sigma / np.sqrt(N)
    floor = np.sqrt(rho) * sigma

    fig, ax = plt.subplots()
    ax.plot(N, sigma_p_indep, color=COLORS["blue"], linewidth=1.6, linestyle="--", label="Uncorrelated (ρ=0)")
    ax.plot(N, sigma_p, color=COLORS["accent"], linewidth=2, label="Real stocks (ρ=0.2)")
    ax.axhline(floor, color=COLORS["muted"], linewidth=1.2, linestyle=":", label=f"Systematic floor = {floor:.3f}")
    ax.set_xlabel("Number of stocks (N)")
    ax.set_ylabel("Portfolio volatility")
    ax.set_title("Idiosyncratic risk diversifies away; systematic risk doesn't")
    ax.legend(fontsize=8.5, loc="upper right")
    save(fig, f"{MOD}/02-diversification-curve")


# ---------------------------------------------------------------------------
# 03a: the efficient frontier — dominated vs efficient portfolios
# ---------------------------------------------------------------------------
def diagram_03a():
    mu_a, sigma_a = 0.08, 0.20
    mu_b, sigma_b = 0.12, 0.30
    rho = 0.3
    cov_ab = rho * sigma_a * sigma_b
    w = np.linspace(-0.3, 1.3, 400)
    mu_p = w * mu_a + (1 - w) * mu_b
    var_p = w**2 * sigma_a**2 + (1 - w)**2 * sigma_b**2 + 2 * w * (1 - w) * cov_ab
    sigma_p = np.sqrt(var_p)
    w_mvp = (sigma_b**2 - cov_ab) / (sigma_a**2 + sigma_b**2 - 2 * cov_ab)
    mu_mvp = w_mvp * mu_a + (1 - w_mvp) * mu_b
    sigma_mvp = np.sqrt(w_mvp**2 * sigma_a**2 + (1 - w_mvp)**2 * sigma_b**2 + 2 * w_mvp * (1 - w_mvp) * cov_ab)

    efficient = w <= w_mvp
    fig, ax = plt.subplots()
    ax.plot(sigma_p[~efficient], mu_p[~efficient], color=COLORS["muted"], linewidth=1.6, linestyle="--",
            label="Dominated")
    ax.plot(sigma_p[efficient], mu_p[efficient], color=COLORS["accent"], linewidth=2.2, label="Efficient frontier")
    ax.plot([sigma_a], [mu_a], marker="o", color=COLORS["blue"], markersize=6, zorder=5)
    ax.annotate("A", xy=(sigma_a, mu_a), xytext=(sigma_a - 0.012, mu_a - 0.008), fontsize=9, color=COLORS["fg"])
    ax.plot([sigma_b], [mu_b], marker="o", color=COLORS["blue"], markersize=6, zorder=5)
    ax.annotate("B", xy=(sigma_b, mu_b), xytext=(sigma_b + 0.006, mu_b), fontsize=9, color=COLORS["fg"])
    ax.plot([sigma_mvp], [mu_mvp], marker="o", color=COLORS["fg"], markersize=6, zorder=5)
    ax.annotate("MVP", xy=(sigma_mvp, mu_mvp), xytext=(sigma_mvp - 0.01, mu_mvp - 0.010),
                fontsize=8.5, color=COLORS["fg"])
    ax.set_xlabel("Volatility $\\sigma_p$")
    ax.set_ylabel("Expected return $\\mu_p$")
    ax.set_title("The efficient frontier: only the upper branch isn't dominated")
    ax.legend(fontsize=8.5, loc="lower right")
    save(fig, f"{MOD}/03-efficient-frontier")


# ---------------------------------------------------------------------------
# 03b: adding cash — the capital allocation line to the tangency portfolio
# ---------------------------------------------------------------------------
def diagram_03b():
    mu_a, sigma_a = 0.08, 0.20
    mu_b, sigma_b = 0.12, 0.30
    rho = 0.3
    cov_ab = rho * sigma_a * sigma_b
    w_mvp = (sigma_b**2 - cov_ab) / (sigma_a**2 + sigma_b**2 - 2 * cov_ab)
    w = np.linspace(0, w_mvp, 200)  # efficient branch only (B to MVP)
    mu_p = w * mu_a + (1 - w) * mu_b
    sigma_p = np.sqrt(w**2 * sigma_a**2 + (1 - w)**2 * sigma_b**2 + 2 * w * (1 - w) * cov_ab)

    rf = 0.03
    mu_tan, sigma_tan = 0.0994, 0.2018
    sr = (mu_tan - rf) / sigma_tan
    s_line = np.linspace(0, 0.32, 50)

    fig, ax = plt.subplots()
    ax.plot(sigma_p, mu_p, color=COLORS["muted"], linewidth=1.6, label="Efficient frontier (risky assets)")
    ax.plot(s_line, rf + sr * s_line, color=COLORS["accent"], linewidth=2, label="Capital allocation line")
    ax.plot([0], [rf], marker="o", color=COLORS["blue"], markersize=6, zorder=5)
    ax.annotate(f"cash, $r_f$={rf:.0%}", xy=(0, rf), xytext=(0.01, rf - 0.012), fontsize=8.5, color=COLORS["fg"])
    ax.plot([sigma_tan], [mu_tan], marker="o", color=COLORS["fg"], markersize=6, zorder=5)
    ax.annotate("tangency\nportfolio", xy=(sigma_tan, mu_tan), xytext=(sigma_tan + 0.025, mu_tan - 0.005),
                fontsize=8.5, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Volatility")
    ax.set_ylabel("Expected return")
    ax.set_title("Every investor mixes cash with the same tangency portfolio")
    ax.legend(fontsize=8.5, loc="lower right")
    save(fig, f"{MOD}/03-capital-allocation-line")


# ---------------------------------------------------------------------------
# 04: the security market line and alpha
# ---------------------------------------------------------------------------
def diagram_04():
    rf, erm = 0.03, 0.08
    beta = np.linspace(-0.5, 2.0, 100)
    sml = rf + beta * (erm - rf)

    fig, ax = plt.subplots()
    ax.plot(beta, sml, color=COLORS["accent"], linewidth=2, label="Security market line")
    ax.plot([0, 1], [rf, erm], marker="o", color=COLORS["blue"], markersize=6, linestyle="none", zorder=5)
    ax.annotate("cash (β=0)", xy=(0, rf), xytext=(-0.4, rf - 0.006), fontsize=8, color=COLORS["fg"])
    ax.annotate("market (β=1)", xy=(1, erm), xytext=(1.05, erm - 0.004), fontsize=8, color=COLORS["fg"])

    beta_fund, actual = 1.5, 0.15
    predicted = rf + beta_fund * (erm - rf)
    ax.plot([beta_fund], [actual], marker="o", color=COLORS["fg"], markersize=6, zorder=5)
    ax.plot([beta_fund, beta_fund], [predicted, actual], color=COLORS["red"], linewidth=1.6, linestyle=":")
    ax.annotate(f"alpha = {actual-predicted:.1%}", xy=(beta_fund, (predicted + actual) / 2),
                xytext=(beta_fund + 0.08, (predicted + actual) / 2), fontsize=8.5, color=COLORS["red"])
    ax.set_xlabel("Beta")
    ax.set_ylabel("Expected return")
    ax.set_title("Alpha is the vertical gap above (or below) the SML")
    ax.legend(fontsize=8.5, loc="upper left")
    save(fig, f"{MOD}/04-security-market-line")


# ---------------------------------------------------------------------------
# 05: a factor model needs far fewer parameters than the full matrix
# ---------------------------------------------------------------------------
def diagram_05():
    labels = ["Full covariance\n(500 stocks)", "10-factor model\n(500 stocks)"]
    counts = [125250, 5555]

    fig, ax = plt.subplots()
    bars = ax.bar(labels, counts, color=[COLORS["blue"], COLORS["accent"]], width=0.5)
    ax.set_yscale("log")
    for b, v in zip(bars, counts):
        ax.annotate(f"{v:,}", xy=(b.get_x() + b.get_width() / 2, v), xytext=(0, 4),
                    textcoords="offset points", ha="center", fontsize=9)
    ax.set_ylabel("Parameters to estimate (log scale)")
    ax.set_title("A factor model cuts the parameter count by ~23x")
    save(fig, f"{MOD}/05-factor-model-parameter-count")


# ---------------------------------------------------------------------------
# 06: a NAV path and its drawdown from peak
# ---------------------------------------------------------------------------
def diagram_06():
    nav = np.array([100, 110, 105, 120, 90, 95, 125, 118])
    months = np.arange(len(nav))
    peak = np.maximum.accumulate(nav)

    fig, ax = plt.subplots()
    ax.plot(months, nav, color=COLORS["accent"], marker="o", markersize=5, linewidth=2, label="NAV")
    ax.plot(months, peak, color=COLORS["muted"], linewidth=1.2, linestyle="--", label="Running peak")
    ax.fill_between(months, nav, peak, color=COLORS["red"], alpha=0.15)
    trough_i = np.argmin(nav / peak)
    ax.annotate(f"max drawdown\n{(nav[trough_i]/peak[trough_i]-1):.0%}", xy=(trough_i, nav[trough_i]),
                xytext=(trough_i + 0.3, nav[trough_i] - 8), fontsize=8.5, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Month")
    ax.set_ylabel("NAV")
    ax.set_title("Maximum drawdown: the worst fall from a running peak")
    ax.legend(fontsize=8.5, loc="upper left")
    save(fig, f"{MOD}/06-nav-and-drawdown")


# ---------------------------------------------------------------------------
# 07: VaR as a cutoff in the loss distribution's tail
# ---------------------------------------------------------------------------
def diagram_07():
    V, sigma = 10_000_000, 0.012
    dollar_sd = V * sigma
    var99 = 2.326 * dollar_sd
    x = np.linspace(-4 * dollar_sd, 4 * dollar_sd, 400)
    pdf = np.exp(-x**2 / (2 * dollar_sd**2)) / (dollar_sd * np.sqrt(2 * np.pi))

    fig, ax = plt.subplots()
    ax.plot(x / 1000, pdf, color=COLORS["accent"], linewidth=2)
    mask = x >= var99
    ax.fill_between(x[mask] / 1000, pdf[mask], color=COLORS["red"], alpha=0.4)
    ax.axvline(var99 / 1000, color=COLORS["red"], linewidth=1.4, linestyle="--")
    ax.annotate(f"99% VaR ≈ ${var99/1000:.0f}k\n(worst 1% of days)", xy=(var99 / 1000, pdf.max() * 0.05),
                xytext=(var99 / 1000 + 60, pdf.max() * 0.35), fontsize=8.5, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Loss ($ thousands)")
    ax.set_ylabel("Probability density")
    ax.set_title("VaR: the loss level exceeded on only 1% of days")
    save(fig, f"{MOD}/07-var-tail-cutoff")


# ---------------------------------------------------------------------------
# 08: Expected Shortfall — the average loss beyond VaR
# ---------------------------------------------------------------------------
def diagram_08():
    V, sigma = 10_000_000, 0.012
    dollar_sd = V * sigma
    var99 = 2.326 * dollar_sd
    es99 = 2.665 * dollar_sd
    x = np.linspace(-4 * dollar_sd, 4 * dollar_sd, 400)
    pdf = np.exp(-x**2 / (2 * dollar_sd**2)) / (dollar_sd * np.sqrt(2 * np.pi))

    fig, ax = plt.subplots()
    ax.plot(x / 1000, pdf, color=COLORS["accent"], linewidth=2)
    mask = x >= var99
    ax.fill_between(x[mask] / 1000, pdf[mask], color=COLORS["red"], alpha=0.4, label="Tail averaged by ES")
    ax.axvline(var99 / 1000, color=COLORS["blue"], linewidth=1.4, linestyle="--", label=f"VaR ≈ ${var99/1000:.0f}k")
    ax.axvline(es99 / 1000, color=COLORS["red"], linewidth=1.6, linestyle="--", label=f"ES ≈ ${es99/1000:.0f}k")
    ax.set_xlabel("Loss ($ thousands)")
    ax.set_ylabel("Probability density")
    ax.set_title("VaR is the door to the tail; ES is the average room behind it")
    ax.legend(fontsize=8.5, loc="upper left")
    save(fig, f"{MOD}/08-es-vs-var")


# ---------------------------------------------------------------------------
# 09a: sample covariance eigenvalues spread out even when the truth is flat
# ---------------------------------------------------------------------------
def diagram_09a():
    rng = np.random.default_rng(1)
    N, T = 100, 250
    true_cov = np.eye(N)
    returns = rng.multivariate_normal(np.zeros(N), true_cov, size=T)
    S = np.cov(returns, rowvar=False)
    eig_S = np.sort(np.linalg.eigvalsh(S))
    idx = np.arange(1, N + 1)
    lo, hi = (1 - np.sqrt(N / T)) ** 2, (1 + np.sqrt(N / T)) ** 2

    fig, ax = plt.subplots()
    ax.fill_between(idx, lo, hi, color=COLORS["muted"], alpha=0.15,
                     label="Marchenko-Pastur range\n(expected from noise alone)")
    ax.axhline(1.0, color=COLORS["blue"], linewidth=1.8, label="True eigenvalues (all = 1)")
    ax.plot(idx, eig_S, color=COLORS["accent"], linewidth=1.8, label="Sample eigenvalues")
    ax.set_ylim(0, hi + 0.3)
    ax.set_xlabel("Eigenvalue rank")
    ax.set_ylabel("Eigenvalue")
    ax.set_title("With N close to T, noise alone spreads the eigenvalues out")
    ax.legend(fontsize=8, loc="lower right")
    save(fig, f"{MOD}/09-sample-eigenvalue-spread")


# ---------------------------------------------------------------------------
# 09b: EWMA weight decays geometrically, with a short half-life
# ---------------------------------------------------------------------------
def diagram_09b():
    lam = 0.94
    k = np.arange(0, 61)
    weight = (1 - lam) * lam ** k
    half_life = np.log(0.5) / np.log(lam)

    fig, ax = plt.subplots()
    ax.plot(k, weight * 100, color=COLORS["accent"], linewidth=2)
    ax.axvline(half_life, color=COLORS["muted"], linewidth=1.2, linestyle="--")
    ax.annotate(f"half-life ≈ {half_life:.1f} days", xy=(half_life, weight[int(half_life)] * 100),
                xytext=(half_life + 5, weight[int(half_life)] * 100 + 1.5), fontsize=8.5, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Days in the past (lag k)")
    ax.set_ylabel("Weight on that day's return (%)")
    ax.set_title("EWMA (λ=0.94): recent days dominate, old ones fade fast")
    save(fig, f"{MOD}/09-ewma-weight-decay")


if __name__ == "__main__":
    diagram_01()
    diagram_02()
    diagram_03a()
    diagram_03b()
    diagram_04()
    diagram_05()
    diagram_06()
    diagram_07()
    diagram_08()
    diagram_09a()
    diagram_09b()
