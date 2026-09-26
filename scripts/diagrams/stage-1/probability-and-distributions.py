import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from math import erf, exp, log, pi, sqrt, comb, factorial
from matplotlib.patches import Circle

MOD = "stage-1/probability-and-distributions"


def norm_pdf(z):
    return exp(-z * z / 2) / sqrt(2 * pi)


def norm_cdf(z):
    return 0.5 * (1 + erf(z / sqrt(2)))


def lognormal_pdf(s, mu, sigma):
    if s <= 0:
        return 0.0
    return exp(-((log(s) - mu) ** 2) / (2 * sigma ** 2)) / (s * sigma * sqrt(2 * pi))


# ---------------------------------------------------------------------------
# 01: addition rule Venn diagram
# ---------------------------------------------------------------------------
def diagram_01_addition_rule():
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    ax.add_patch(Circle((0.40, 0.5), 0.32, color=COLORS["accent"], alpha=0.45, lw=0))
    ax.add_patch(Circle((0.65, 0.5), 0.32, color=COLORS["blue"], alpha=0.45, lw=0))
    ax.text(0.20, 0.5, "A\nP(A)=0.5", ha="center", va="center", fontsize=10, color=COLORS["fg"])
    ax.text(0.85, 0.5, "B\nP(B)=0.5", ha="center", va="center", fontsize=10, color=COLORS["fg"])
    ax.text(0.525, 0.5, "A∩B\n0.2", ha="center", va="center", fontsize=9, color=COLORS["fg"])
    ax.annotate("counted twice if you\njust add P(A)+P(B)", xy=(0.525, 0.35), xytext=(0.525, 0.05),
                fontsize=8, ha="center", color=COLORS["muted"],
                arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=0.8))
    ax.set_title("P(A∪B) = P(A) + P(B) − P(A∩B) = 0.5+0.5−0.2 = 0.8")
    ax.set_xlim(0, 1.05)
    ax.set_ylim(0, 1)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.grid(False)
    save(fig, f"{MOD}/01-addition-rule-venn")


# ---------------------------------------------------------------------------
# 02: Bayes base-rate neglect (Step 8: regime-shift signal, P(A)=0.02)
# ---------------------------------------------------------------------------
def diagram_02_bayes_base_rate():
    true_pos, false_pos = 18.0, 78.4  # 1000 days * 0.02 * 0.9, and * 0.98 * 0.08
    total = true_pos + false_pos
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    ax.barh(0, true_pos, color=COLORS["accent"], label=f"Genuine regime shift ({true_pos:.0f} of 1,000 days)")
    ax.barh(0, false_pos, left=true_pos, color=COLORS["blue"], label=f"False alarm ({false_pos:.1f} of 1,000 days)")
    ax.set_xlim(0, total)
    ax.set_yticks([])
    ax.set_xlabel("Days the signal fired, out of 1,000 simulated days")
    ax.set_title(f"Signal fires on {total:.1f} days — only {true_pos/total:.0%} are real regime shifts")
    ax.legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=1)
    ax.grid(False)
    save(fig, f"{MOD}/02-bayes-base-rate-fires")


# ---------------------------------------------------------------------------
# 03: Jensen's inequality (Example 3: convex call payoff)
# ---------------------------------------------------------------------------
def diagram_03_jensen():
    S = np.linspace(70, 140, 300)
    g = np.maximum(S - 100, 0)
    fig, ax = plt.subplots()
    ax.plot(S, g, color=COLORS["accent"], label="Call payoff g(S)=max(S−100,0)")
    ax.plot([80, 130], [0, 30], color=COLORS["blue"], linestyle="--", linewidth=1.5,
            label="Chord between S=80 and S=130")
    ax.plot([80, 130], [0, 30], "o", color=COLORS["blue"], markersize=5)
    ax.plot(105, 15, "o", color=COLORS["blue"], markersize=6)
    ax.plot(105, 5, "o", color=COLORS["accent"], markersize=6)
    ax.annotate("E[g(S)] = 15", xy=(105, 15), xytext=(116, 17), fontsize=8, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("g(E[S]) = 5", xy=(105, 5), xytext=(120, 9), fontsize=8, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.axvline(105, color=COLORS["grid"], linewidth=1, linestyle=":")
    ax.set_ylim(-3, 40)
    ax.set_xlabel("Stock price at expiration (S)")
    ax.set_ylabel("Payoff")
    ax.set_title("Jensen's inequality: E[g(S)] > g(E[S]) for convex g")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/03-jensens-inequality-convex-payoff")


# ---------------------------------------------------------------------------
# 04a: covariance sign scatter
# ---------------------------------------------------------------------------
def diagram_04a_correlation_sign():
    rng = np.random.default_rng(0)
    n = 300
    fig, axes = plt.subplots(1, 3, figsize=(6.4, 2.6), sharex=True, sharey=True)
    specs = [(0.8, "Positive covariance\n(ρ ≈ +0.8)"), (0.0, "No linear relationship\n(ρ ≈ 0)"),
             (-0.8, "Negative covariance\n(ρ ≈ -0.8)")]
    for ax, (rho, title) in zip(axes, specs):
        cov = [[1, rho], [rho, 1]]
        x, y = rng.multivariate_normal([0, 0], cov, n).T
        ax.scatter(x, y, s=6, color=COLORS["accent"], alpha=0.6)
        ax.axhline(0, color=COLORS["grid"], linewidth=0.8)
        ax.axvline(0, color=COLORS["grid"], linewidth=0.8)
        ax.set_title(title, fontsize=9)
        ax.set_xticks([])
        ax.set_yticks([])
    fig.suptitle("Covariance sign: how X−μₓ and Y−μᵧ move together", fontsize=10, color=COLORS["fg"])
    fig.tight_layout(rect=[0, 0, 1, 0.86])
    save(fig, f"{MOD}/04-covariance-sign-scatter")


# ---------------------------------------------------------------------------
# 04b: diversification benefit vs correlation (Example 2)
# ---------------------------------------------------------------------------
def diagram_04b_diversification_curve():
    rho = np.linspace(-1, 1, 200)
    sigma_combo = np.sqrt(np.maximum(0.005 + 0.005 * rho, 0)) * 100
    fig, ax = plt.subplots()
    ax.plot(rho, sigma_combo, color=COLORS["accent"])
    ax.axhline(10, color=COLORS["muted"], linestyle="--", linewidth=1)
    sig0 = sqrt(0.005) * 100
    ax.plot(1.0, 10, "o", color=COLORS["blue"], markersize=5)
    ax.plot(0.0, sig0, "o", color=COLORS["blue"], markersize=5)
    ax.set_ylim(0, 12.5)
    ax.annotate("ρ=1: volatility just\naverages (no benefit)", xy=(1.0, 10), xytext=(0.05, 8.7),
                fontsize=8, color=COLORS["fg"], ha="left",
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate(f"ρ=0: {sig0:.2f}%\n(lower risk, same return)", xy=(0.0, sig0), xytext=(-0.98, 3.6),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Correlation between the two strategies (ρ)")
    ax.set_ylabel("Combined 50/50 portfolio volatility (%)")
    ax.set_title("Two 10%-vol strategies: lower ρ means lower combined risk")
    save(fig, f"{MOD}/04-diversification-vs-correlation")


# ---------------------------------------------------------------------------
# 05a: binomial PMF (Example 1: n=20, p=0.55)
# ---------------------------------------------------------------------------
def diagram_05a_binomial_pmf():
    n, p = 20, 0.55
    ks = np.arange(0, n + 1)
    pmf = np.array([comb(n, k) * p ** k * (1 - p) ** (n - k) for k in ks])
    colors = [COLORS["accent"] if k >= 15 else COLORS["blue"] for k in ks]
    fig, ax = plt.subplots()
    ax.bar(ks, pmf, color=colors)
    ax.annotate(f"P(X≥15) ≈ {pmf[ks>=15].sum():.3f}", xy=(16, pmf[16]), xytext=(11.5, max(pmf) * 0.75),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Number of winning trades out of 20 (k)")
    ax.set_ylabel("P(X = k)")
    ax.set_title("Binomial(n=20, p=0.55): wins out of 20 trades")
    save(fig, f"{MOD}/05-binomial-pmf-win-rate")


# ---------------------------------------------------------------------------
# 05b: Poisson PMF (Example 2: lambda=3)
# ---------------------------------------------------------------------------
def diagram_05b_poisson_pmf():
    lam = 3
    ks = np.arange(0, 13)
    pmf = np.array([exp(-lam) * lam ** k / factorial(k) for k in ks])
    colors = [COLORS["accent"] if k == 5 else (COLORS["blue"] if k == 0 else COLORS["muted"]) for k in ks]
    fig, ax = plt.subplots()
    ax.bar(ks, pmf, color=colors)
    ax.annotate(f"P(X=5) ≈ {pmf[5]:.3f}", xy=(5, pmf[5]), xytext=(7, pmf[5] + 0.035),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate(f"P(X=0) ≈ {pmf[0]:.3f}", xy=(0, pmf[0]), xytext=(1.3, pmf[0] + 0.06),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Block orders arriving in the next hour (k)")
    ax.set_ylabel("P(X = k)")
    ax.set_title("Poisson(λ=3): block-order arrivals per hour")
    save(fig, f"{MOD}/05-poisson-pmf-order-arrivals")


# ---------------------------------------------------------------------------
# 06a: 68-95-99.7 rule
# ---------------------------------------------------------------------------
def diagram_06a_normal_68_95_99():
    z = np.linspace(-4, 4, 400)
    pdf = np.array([norm_pdf(zz) for zz in z])
    fig, ax = plt.subplots()
    ax.plot(z, pdf, color=COLORS["fg"], linewidth=1.5)
    bands = [(3, COLORS["muted"], 0.35, "99.7% within ±3σ"),
             (2, COLORS["blue"], 0.45, "95% within ±2σ"),
             (1, COLORS["accent"], 0.65, "68% within ±1σ")]
    for k, color, alpha, label in bands:
        mask = (z >= -k) & (z <= k)
        ax.fill_between(z[mask], pdf[mask], color=color, alpha=alpha, label=label)
    ax.set_xlabel("Standard deviations from the mean (z)")
    ax.set_ylabel("Density")
    ax.set_title("The 68-95-99.7 rule for a normal distribution")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/06-normal-68-95-99-rule")


# ---------------------------------------------------------------------------
# 06b: tail probability (Example 1: N(0.0005, 0.02^2), return < -3%)
# ---------------------------------------------------------------------------
def diagram_06b_tail_probability_example():
    mu, sigma = 0.0005, 0.02
    x = np.linspace(mu - 4 * sigma, mu + 4 * sigma, 400)
    pdf = np.array([norm_pdf((xx - mu) / sigma) / sigma for xx in x])
    fig, ax = plt.subplots()
    ax.plot(x * 100, pdf, color=COLORS["fg"])
    mask = x <= -0.03
    ax.fill_between(x[mask] * 100, pdf[mask], color=COLORS["red"], alpha=0.5, label="P(return < −3%) ≈ 6.4%")
    ax.axvline(-3, color=COLORS["muted"], linewidth=1, linestyle="--")
    ax.set_xlabel("Daily return (%)")
    ax.set_ylabel("Density")
    ax.set_title("N(0.05%, 2%²): probability of a return below −3%")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/06-return-tail-probability")


# ---------------------------------------------------------------------------
# 06c: CLT convergence of the sample mean
# ---------------------------------------------------------------------------
def diagram_06c_clt_convergence():
    rng = np.random.default_rng(0)
    reps = 20000

    def sample_means(n):
        data = rng.exponential(scale=1.0, size=(reps, n)) - 1.0
        return data.mean(axis=1)

    fig, axes = plt.subplots(1, 3, figsize=(6.4, 2.8))
    for ax, n in zip(axes, [1, 5, 30]):
        means = sample_means(n)
        ax.hist(means, bins=40, color=COLORS["accent"], density=True)
        ax.set_title(f"n = {n}", fontsize=9)
        ax.set_yticks([])
        ax.set_xlim(-2, 3)
    fig.suptitle("Sample mean of a skewed variable looks more normal as n grows", fontsize=10, color=COLORS["fg"])
    fig.tight_layout(rect=[0, 0, 1, 0.86])
    save(fig, f"{MOD}/06-clt-convergence-sample-mean")


# ---------------------------------------------------------------------------
# 07: lognormal mean vs median (Example 1)
# ---------------------------------------------------------------------------
def diagram_07_lognormal_mean_median():
    mu, sigma = 0.06, 0.25
    s = np.linspace(0.01, 3, 500)
    pdf = np.array([lognormal_pdf(ss, mu, sigma) for ss in s])
    median = exp(mu)
    mean = exp(mu + sigma ** 2 / 2)
    fig, ax = plt.subplots()
    ax.plot(s, pdf, color=COLORS["accent"])
    ax.axvline(median, color=COLORS["blue"], linestyle="--", linewidth=1.2, label=f"Median = {median:.3f}")
    ax.axvline(mean, color=COLORS["red"], linestyle="--", linewidth=1.2, label=f"Mean = {mean:.3f}")
    ax.set_xlabel("Price relative $S_T/S_0$")
    ax.set_ylabel("Density")
    ax.set_title("Lognormal is right-skewed: mean > median")
    ax.legend(fontsize=8, loc="upper right")
    save(fig, f"{MOD}/07-lognormal-mean-vs-median")


# ---------------------------------------------------------------------------
# 08a: skewness shapes
# ---------------------------------------------------------------------------
def diagram_08a_skew_shapes():
    mu, sigma = 0.0, 0.5
    s = np.linspace(0.01, 5, 400)
    pdf = np.array([lognormal_pdf(ss, mu, sigma) for ss in s])
    x_pos = s - exp(mu + sigma ** 2 / 2)
    x_neg = -x_pos

    fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.0))
    axes[0].plot(x_neg[::-1], pdf[::-1], color=COLORS["blue"])
    axes[0].axvline(0, color=COLORS["grid"], linewidth=1, linestyle=":")
    axes[0].set_title("Negative skew\n(long left tail — rare big losses)", fontsize=9)
    axes[1].plot(x_pos, pdf, color=COLORS["accent"])
    axes[1].axvline(0, color=COLORS["grid"], linewidth=1, linestyle=":")
    axes[1].set_title("Positive skew\n(long right tail — rare big gains)", fontsize=9)
    for ax in axes:
        ax.set_xlabel("Return, centered at 0", fontsize=9)
        ax.set_xlim(-3, 3)
        ax.set_yticks([])
    fig.suptitle("Skewness: which side has the long tail", fontsize=10, color=COLORS["fg"])
    fig.tight_layout(rect=[0, 0, 1, 0.86])
    save(fig, f"{MOD}/08-skewness-shapes")


# ---------------------------------------------------------------------------
# 08b: fat tails on a log scale (Example 2)
# ---------------------------------------------------------------------------
def diagram_08b_fat_tails_logscale():
    x = np.linspace(0, 6, 400)
    normal_pdf = np.array([norm_pdf(xx) for xx in x])
    mixture_pdf = 0.9 * normal_pdf + 0.1 * np.array([norm_pdf(xx / 3) / 3 for xx in x])
    fig, ax = plt.subplots()
    ax.plot(x, normal_pdf, color=COLORS["blue"], label="Normal")
    ax.plot(x, mixture_pdf, color=COLORS["accent"], label="Volatility mixture (fat tail)")
    ax.set_yscale("log")
    ax.set_ylim(1e-8, 1)
    idx4 = np.argmin(np.abs(x - 4))
    ratio = mixture_pdf[idx4] / normal_pdf[idx4]
    ax.axvline(4, color=COLORS["muted"], linewidth=1, linestyle="--")
    ax.annotate(f"~{ratio:.0f}x more density\nat 4σ", xy=(4, mixture_pdf[idx4]), xytext=(4.3, 3e-3),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Standard deviations from the mean (σ)")
    ax.set_ylabel("Density (log scale)")
    ax.set_title("Fat tails: a normal badly underestimates rare extreme moves")
    ax.legend(fontsize=8, loc="upper right")
    save(fig, f"{MOD}/08-fat-tails-log-scale")


# ---------------------------------------------------------------------------
# 09: correlation vs tail dependence (Example 3)
# ---------------------------------------------------------------------------
def diagram_09_tail_dependence():
    rng = np.random.default_rng(0)
    n = 1500
    cov = [[1, 0.3], [0.3, 1]]
    gx, gy = rng.multivariate_normal([0, 0], cov, n).T

    bx = rng.normal(0, 1, n)
    by = 0.05 * bx + np.sqrt(1 - 0.05 ** 2) * rng.normal(0, 1, n)
    crash = rng.random(n) < 0.05
    shock = rng.exponential(1.6, n)
    bx = np.where(crash, bx - shock, bx)
    by = np.where(crash, by - shock, by)

    thresh = -2
    fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.6), sharex=True, sharey=True)
    pairs = [(gx, gy, f"Gaussian copula (ρ≈{np.corrcoef(gx,gy)[0,1]:.2f})\nno tail clustering"),
             (bx, by, f"Tail-dependent (ρ≈{np.corrcoef(bx,by)[0,1]:.2f})\ncrashes together")]
    for ax, (x, y, title) in zip(axes, pairs):
        ax.scatter(x, y, s=6, color=COLORS["blue"], alpha=0.5)
        both = (x < thresh) & (y < thresh)
        ax.scatter(x[both], y[both], s=10, color=COLORS["red"])
        ax.axvline(thresh, color=COLORS["grid"], linewidth=0.8, linestyle=":")
        ax.axhline(thresh, color=COLORS["grid"], linewidth=0.8, linestyle=":")
        ax.set_title(f"{title}\n{both.sum()} of {n} in the crash zone", fontsize=9)
        ax.set_xticks([])
        ax.set_yticks([])
    fig.suptitle("Same correlation, very different tail behavior", fontsize=10, color=COLORS["fg"])
    fig.tight_layout(rect=[0, 0, 1, 0.86])
    save(fig, f"{MOD}/09-tail-dependence-scatter")


# ---------------------------------------------------------------------------
# 10: LLN convergence of the running average
# ---------------------------------------------------------------------------
def diagram_10_lln_convergence():
    rng = np.random.default_rng(0)
    n_max = 5000
    flips = rng.choice([1.0, -1.0], size=n_max)
    running_avg = np.cumsum(flips) / np.arange(1, n_max + 1)
    n = np.arange(1, n_max + 1)
    envelope = 1 / np.sqrt(n)
    fig, ax = plt.subplots()
    ax.plot(n, running_avg, color=COLORS["accent"], linewidth=1, label="Running average payoff")
    ax.plot(n, envelope, color=COLORS["blue"], linestyle="--", linewidth=1, label="±1 standard error (1/√n)")
    ax.plot(n, -envelope, color=COLORS["blue"], linestyle="--", linewidth=1)
    ax.axhline(0, color=COLORS["grid"], linewidth=1)
    ax.set_xlabel("Number of flips (n)")
    ax.set_ylabel("Running average payoff")
    ax.set_title("LLN: the running average settles toward the true mean (0)")
    ax.legend(fontsize=8, loc="upper right")
    save(fig, f"{MOD}/10-lln-running-average-convergence")


if __name__ == "__main__":
    diagram_01_addition_rule()
    diagram_02_bayes_base_rate()
    diagram_03_jensen()
    diagram_04a_correlation_sign()
    diagram_04b_diversification_curve()
    diagram_05a_binomial_pmf()
    diagram_05b_poisson_pmf()
    diagram_06a_normal_68_95_99()
    diagram_06b_tail_probability_example()
    diagram_06c_clt_convergence()
    diagram_07_lognormal_mean_median()
    diagram_08a_skew_shapes()
    diagram_08b_fat_tails_logscale()
    diagram_09_tail_dependence()
    diagram_10_lln_convergence()
