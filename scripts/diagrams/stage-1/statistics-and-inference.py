import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from math import erf, exp, log, pi, sqrt, gamma

MOD = "stage-1/statistics-and-inference"


def norm_pdf(x, mu=0.0, sigma=1.0):
    return exp(-((x - mu) ** 2) / (2 * sigma ** 2)) / (sigma * sqrt(2 * pi))


def t_pdf(x, df):
    coef = gamma((df + 1) / 2) / (sqrt(df * pi) * gamma(df / 2))
    return coef * (1 + x ** 2 / df) ** (-(df + 1) / 2)


# ---------------------------------------------------------------------------
# 01a: mean vs median, pulled apart by one outlier day (Lesson 1, Example 1)
# ---------------------------------------------------------------------------
def diagram_01a():
    returns = [1.2, -0.5, 0.8, 2.1, -1.0, 0.3, -0.2, 15.0, 0.6, -0.4]
    mean, median = 1.79, 0.45

    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    normal_pts = [r for r in returns if r != 15.0]
    ax.scatter(normal_pts, [0] * len(normal_pts), color=COLORS["muted"], s=45, zorder=3)
    ax.scatter([15.0], [0], color=COLORS["accent"], s=60, zorder=3)
    ax.annotate("earnings gap: +15.0%", xy=(15.0, 0), xytext=(11.5, 0.55),
                fontsize=8, color=COLORS["accent"], ha="center",
                arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=0.8))
    ax.axvline(mean, color=COLORS["accent"], linestyle="--", linewidth=1.3, label=f"mean = {mean}%")
    ax.axvline(median, color=COLORS["blue"], linestyle="--", linewidth=1.3, label=f"median = {median}%")
    ax.set_yticks([])
    for spine in ("left", "top", "right"):
        ax.spines[spine].set_visible(False)
    ax.set_ylim(-0.3, 0.9)
    ax.set_xlabel("Daily return (%)")
    ax.set_title("One outlier day drags the mean well above the median")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/01-mean-median-outlier")


# ---------------------------------------------------------------------------
# 01b: positive vs negative skew shapes (Lesson 1, Step 5 / Example 3)
# ---------------------------------------------------------------------------
def diagram_01b():
    np.random.seed(0)
    pos = np.random.exponential(scale=1.0, size=3000) - 1.0  # long right tail
    neg = -np.random.exponential(scale=1.0, size=3000) + 1.0  # long left tail

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.2))
    for ax, data, title in [(ax1, pos, "Positive skew\n(long-option payoffs)"),
                             (ax2, neg, "Negative skew\n(covered-call overlay)")]:
        ax.hist(data, bins=40, color=COLORS["blue"], alpha=0.7, density=True)
        m, med = np.mean(data), np.median(data)
        ax.axvline(m, color=COLORS["accent"], linestyle="--", linewidth=1.2)
        ax.axvline(med, color=COLORS["fg"], linestyle=":", linewidth=1.2)
        ax.set_title(title, fontsize=9)
        ax.set_yticks([])
        ax.tick_params(labelsize=8)
        ax.set_xlabel("Return", fontsize=9)
    ax1.annotate("mean > median", xy=(pos.mean(), 0), xytext=(1.5, 0.35), fontsize=8,
                 color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax2.annotate("mean < median", xy=(neg.mean(), 0), xytext=(-4.5, 0.35), fontsize=8,
                 color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    fig.suptitle("Skew: which tail is long tells you where the rare moves hide", fontsize=10, color=COLORS["fg"])
    fig.tight_layout(rect=[0, 0, 1, 0.88])
    save(fig, f"{MOD}/01-skew-shapes")


# ---------------------------------------------------------------------------
# 02: sampling distribution of the mean narrows as n grows (Lesson 2, Step 4)
# ---------------------------------------------------------------------------
def diagram_02():
    mu = 0.10
    se_100 = 2.0 / sqrt(100)   # 0.20
    se_400 = 2.0 / sqrt(400)   # 0.10
    xs = np.linspace(mu - 0.7, mu + 0.7, 400)
    y100 = [norm_pdf(x, mu, se_100) for x in xs]
    y400 = [norm_pdf(x, mu, se_400) for x in xs]

    fig, ax = plt.subplots()
    ax.plot(xs, y100, color=COLORS["accent"], label=f"n=100 (SE={se_100:.2f}%)")
    ax.plot(xs, y400, color=COLORS["blue"], label=f"n=400 (SE={se_400:.2f}%)")
    ax.axvline(mu, color=COLORS["grid"], linewidth=1, linestyle=":")
    ax.set_xlabel("Sample mean return (%)")
    ax.set_ylabel("Density")
    ax.set_title("4x the data halves the standard error, not doubles it")
    ax.legend(fontsize=8)
    save(fig, f"{MOD}/02-sampling-distribution-narrowing")


# ---------------------------------------------------------------------------
# 03: confidence interval narrowing and crossing zero (Lesson 3, Examples 1-2)
# ---------------------------------------------------------------------------
def diagram_03():
    xbar = 0.06
    se_400 = 0.8 / sqrt(400)
    se_1000 = 0.8 / sqrt(1000)
    margin_400 = 1.96 * se_400
    margin_1000 = 1.96 * se_1000

    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.errorbar([xbar], [1], xerr=[[margin_400], [margin_400]], fmt="o",
                color=COLORS["accent"], capsize=4, markersize=6)
    ax.errorbar([xbar], [0], xerr=[[margin_1000], [margin_1000]], fmt="o",
                color=COLORS["blue"], capsize=4, markersize=6)
    ax.axvline(0, color=COLORS["muted"], linestyle="--", linewidth=1)
    ax.annotate("contains zero", xy=(xbar + margin_400, 1), xytext=(xbar + margin_400 + 0.01, 1.15),
                fontsize=8, color=COLORS["accent"])
    ax.annotate("excludes zero", xy=(xbar + margin_1000, 0), xytext=(xbar + margin_1000 + 0.01, 0.15),
                fontsize=8, color=COLORS["blue"])
    ax.set_yticks([1, 0])
    ax.set_yticklabels(["n=400\n(Example 1)", "n=1,000\n(Example 2)"], fontsize=8)
    ax.set_ylim(-0.5, 1.6)
    ax.set_xlabel("95% CI for mean daily return (%)")
    ax.set_title("Same point estimate, but more data excludes zero")
    save(fig, f"{MOD}/03-confidence-interval-narrowing")


# ---------------------------------------------------------------------------
# 04: rejection region under H0, with the observed t marked (Lesson 4, Ex 1-2)
# ---------------------------------------------------------------------------
def diagram_04():
    xs = np.linspace(-4, 6, 400)
    ys = [norm_pdf(x) for x in xs]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.2), sharey=True)
    for ax, t_stat, verdict in [(ax1, 1.25, "fail to reject $H_0$"), (ax2, 5.0, "reject $H_0$")]:
        ax.plot(xs, ys, color=COLORS["fg"], linewidth=1.5)
        left_tail = [x for x in xs if x <= -1.96]
        right_tail = [x for x in xs if x >= 1.96]
        ax.fill_between(left_tail, [norm_pdf(x) for x in left_tail], color=COLORS["blue"], alpha=0.35)
        ax.fill_between(right_tail, [norm_pdf(x) for x in right_tail], color=COLORS["blue"], alpha=0.35)
        marker_x = min(t_stat, 5.6)
        ax.axvline(marker_x, color=COLORS["accent"], linewidth=1.5)
        ax.annotate(f"t={t_stat}", xy=(marker_x, 0.32), fontsize=8, color=COLORS["accent"], ha="center")
        ax.set_title(verdict, fontsize=9)
        ax.tick_params(labelsize=8)
        ax.set_xlabel("t", fontsize=9)
    ax1.set_ylabel("Density", fontsize=9)
    fig.suptitle("Shaded = rejection region at $\\alpha=0.05$ (|t| > 1.96)", fontsize=10, color=COLORS["fg"])
    fig.tight_layout(rect=[0, 0, 1, 0.88])
    save(fig, f"{MOD}/04-hypothesis-test-rejection-region")


# ---------------------------------------------------------------------------
# 05: t-distribution has fatter tails than the normal at low df (Lesson 5)
# ---------------------------------------------------------------------------
def diagram_05():
    xs = np.linspace(-4, 4, 400)
    y_norm = [norm_pdf(x) for x in xs]
    y_t = [t_pdf(x, 5) for x in xs]

    fig, ax = plt.subplots()
    ax.plot(xs, y_norm, color=COLORS["blue"], label="Normal")
    ax.plot(xs, y_t, color=COLORS["accent"], label="t-distribution (df=5)")
    ax.annotate("fatter tails: extreme\nvalues more likely", xy=(2.7, t_pdf(2.7, 5)), xytext=(2.9, 0.16),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("t")
    ax.set_ylabel("Density")
    ax.set_title("Low degrees of freedom means a fatter-tailed distribution")
    ax.legend(fontsize=8)
    save(fig, f"{MOD}/05-t-distribution-fat-tails")


# ---------------------------------------------------------------------------
# 06: scatter + fitted OLS line + residuals (Lesson 6, Example 1: beta ~ 1.5)
# ---------------------------------------------------------------------------
def diagram_06():
    np.random.seed(0)
    n = 24
    x = np.random.normal(0.007, sqrt(0.0012), n)
    beta0, beta1 = -0.0005, 1.5
    eps = np.random.normal(0, 0.018, n)
    y = beta0 + beta1 * x + eps
    b1, b0 = np.polyfit(x, y, 1)
    y_fit = b0 + b1 * x

    fig, ax = plt.subplots()
    ax.scatter(x * 100, y * 100, color=COLORS["accent"], s=25, zorder=3, label="Monthly observations")
    order = np.argsort(x)
    ax.plot(x[order] * 100, y_fit[order] * 100, color=COLORS["blue"], linewidth=2, label=f"OLS fit ($\\hat\\beta_1$={b1:.2f})")
    for i in [2, 10, 18]:
        ax.plot([x[i] * 100, x[i] * 100], [y[i] * 100, y_fit[i] * 100], color=COLORS["muted"], linewidth=1, linestyle=":")
    ax.annotate("residual", xy=(x[10] * 100, (y[10] + y_fit[10]) / 2 * 100), xytext=(x[10] * 100 + 0.4, (y[10] + y_fit[10]) / 2 * 100),
                fontsize=8, color=COLORS["muted"])
    ax.set_xlabel("Market monthly return (%)")
    ax.set_ylabel("Stock monthly return (%)")
    ax.set_title("OLS fits the line that minimizes squared residuals")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/06-regression-scatter-and-residuals")


# ---------------------------------------------------------------------------
# 08: three residual-plot patterns and what each one tells you (Lesson 8)
# ---------------------------------------------------------------------------
def diagram_08():
    np.random.seed(0)
    fitted = np.linspace(1, 10, 60)
    good = np.random.normal(0, 1, 60)
    nonlinear = 0.6 * (fitted - 5.5) ** 2 - 3 + np.random.normal(0, 1, 60)
    hetero = np.random.normal(0, 1, 60) * (fitted / 4)

    fig, axes = plt.subplots(1, 3, figsize=(6.4, 3.0), sharey=False)
    specs = [("Well-specified", good), ("Nonlinearity\n(U-shape)", nonlinear), ("Heteroscedasticity\n(fan)", hetero)]
    for ax, (title, resid) in zip(axes, specs):
        ax.scatter(fitted, resid, color=COLORS["accent"], s=12, alpha=0.8)
        ax.axhline(0, color=COLORS["muted"], linewidth=1, linestyle="--")
        ax.set_title(title, fontsize=8.5)
        ax.tick_params(labelsize=7)
        ax.set_xlabel("Fitted value", fontsize=8)
    axes[0].set_ylabel("Residual", fontsize=8)
    fig.suptitle("What a residuals-vs-fitted plot is telling you", fontsize=10, color=COLORS["fg"])
    fig.tight_layout(rect=[0, 0, 1, 0.86])
    save(fig, f"{MOD}/08-residual-diagnostic-patterns")


# ---------------------------------------------------------------------------
# 09: spurious correlation from shared trend, gone once you use returns (L9)
# ---------------------------------------------------------------------------
def diagram_09():
    np.random.seed(4)
    n = 60
    retA = np.random.normal(0.012, 0.025, n)
    retB = np.random.normal(0.010, 0.03, n)
    priceA = 100 * np.cumprod(1 + retA)
    priceB = 100 * np.cumprod(1 + retB)
    corr_levels = np.corrcoef(priceA, priceB)[0, 1]
    corr_returns = np.corrcoef(retA, retB)[0, 1]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.2))
    ax1.plot(range(n), priceA, color=COLORS["accent"], label="Stock A")
    ax1.plot(range(n), priceB, color=COLORS["blue"], label="Stock B")
    ax1.set_title(f"Price levels: r ≈ {corr_levels:.2f}", fontsize=9)
    ax1.set_xlabel("Month", fontsize=9)
    ax1.set_ylabel("Price", fontsize=9)
    ax1.legend(fontsize=7, loc="upper left")
    ax1.tick_params(labelsize=8)

    ax2.scatter(retA * 100, retB * 100, color=COLORS["accent"], s=20)
    ax2.set_title(f"Monthly returns: r ≈ {corr_returns:.2f}", fontsize=9)
    ax2.set_xlabel("Stock A return (%)", fontsize=9)
    ax2.set_ylabel("Stock B return (%)", fontsize=9)
    ax2.tick_params(labelsize=8)

    fig.suptitle("Two unrelated stocks: trending levels look linked, returns don't", fontsize=10, color=COLORS["fg"])
    fig.tight_layout(rect=[0, 0, 1, 0.88])
    save(fig, f"{MOD}/09-spurious-correlation-price-vs-returns")


if __name__ == "__main__":
    diagram_01a()
    diagram_01b()
    diagram_02()
    diagram_03()
    diagram_04()
    diagram_05()
    diagram_06()
    diagram_08()
    diagram_09()
