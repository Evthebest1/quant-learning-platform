import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np

MOD = "stage-7/building-your-track-record"


# 01: measured Sharpe band narrows as 1/sqrt(T); true SR 1 clears zero at T = 4 years
def diagram_01():
    T = np.linspace(0.25, 10, 400)
    sr = 1.0
    lo, hi = sr - 2 / np.sqrt(T), sr + 2 / np.sqrt(T)
    fig, ax = plt.subplots()
    ax.fill_between(T, lo, hi, color=COLORS["blue"], alpha=0.25, linewidth=0, label="Likely measured Sharpe (±2 SE)")
    ax.plot(T, np.full_like(T, sr), color=COLORS["accent"], label="True Sharpe = 1")
    ax.axhline(0, color=COLORS["muted"], linewidth=1, linestyle="--")
    ax.axvline(4, color=COLORS["muted"], linewidth=1, linestyle=":")
    ax.annotate("After 4 years the band\nfinally clears zero (t = 2)", xy=(4, 0), xytext=(5.2, -1.6),
                fontsize=9.5, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"]))
    ax.annotate("1 year: anywhere\nfrom −1 to 3", xy=(1, -1), xytext=(1.6, -2.6),
                fontsize=9.5, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"]))
    ax.set_ylim(-3.2, 5.2)
    ax.set_xlim(0, 10)
    ax.set_xlabel("Length of record T (years)")
    ax.set_ylabel("Measured Sharpe")
    ax.legend(fontsize=9, loc="upper right")
    ax.set_title("Short records are mostly noise")
    save(fig, f"{MOD}/01-sharpe-noise-vs-record-length")


# 03a: public vs private leaderboard for 200 zero-skill models
def diagram_03a():
    rng = np.random.default_rng(1)
    n_models, rows = 200, 1000
    pub = rng.binomial(rows, 0.5, n_models) / rows * 100
    priv = rng.binomial(rows, 0.5, n_models) / rows * 100
    best = np.argmax(pub)
    fig, ax = plt.subplots()
    ax.scatter(pub, priv, s=14, color=COLORS["muted"], alpha=0.7)
    ax.scatter(pub[best], priv[best], s=60, color=COLORS["accent"], zorder=3)
    ax.axhline(50, color=COLORS["grid"], linewidth=1)
    ax.axvline(50, color=COLORS["grid"], linewidth=1)
    ax.annotate(f"Best public score {pub[best]:.1f}%\n→ private {priv[best]:.1f}%",
                xy=(pub[best], priv[best]), xytext=(pub[best] - 3.4, 54.2), fontsize=9.5, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"]))
    ax.set_xlim(45, 56)
    ax.set_ylim(45, 56)
    ax.set_xlabel("Public leaderboard accuracy (%)")
    ax.set_ylabel("Private leaderboard accuracy (%)")
    ax.set_title("200 zero-skill models: the public winner is just the luckiest")
    save(fig, f"{MOD}/03-leaderboard-shake-up")
    print("best public", pub[best], "private", priv[best])


# 03b: safe players vs one gamble in a winner-take-all contest
def diagram_03b():
    x = np.linspace(-45, 45, 2000)
    pdf = lambda m, s: np.exp(-0.5 * ((x - m) / s) ** 2) / (s * np.sqrt(2 * np.pi))
    fig, ax = plt.subplots()
    ax.plot(x, pdf(2, 1), color=COLORS["blue"], label="Safe player: mean 2%, sd 1%")
    ax.fill_between(x, pdf(0, 20) * 8, where=x >= 4.2, color=COLORS["accent"], alpha=0.35, linewidth=0)
    ax.plot(x, pdf(0, 20) * 8, color=COLORS["accent"], label="Gamble: mean 0%, sd 20% (height ×8)")
    ax.axvline(4.2, color=COLORS["fg"], linewidth=1, linestyle="--")
    ax.annotate("Best of 49 safe\nplayers ≈ 4.2%", xy=(4.2, 0.3), xytext=(12, 0.3),
                fontsize=9.5, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"]))
    ax.text(30, 0.2, "Shaded: gamble beats\nthem ≈ 41% of the time", fontsize=9.5, color=COLORS["fg"], ha="center")
    ax.set_xlabel("Final return (%)")
    ax.set_yticks([])
    ax.set_ylabel("Likelihood")
    ax.legend(fontsize=9, loc="upper left")
    ax.set_title("Winner-take-all: the wide gamble beats the safe crowd")
    save(fig, f"{MOD}/03-winner-take-all-gamble")


# 04: distribution of realized 1-year Sharpe when the true Sharpe is 1 (Example 3 code)
def diagram_04():
    rng = np.random.default_rng(7)
    n_paths, days = 10_000, 252
    mu, sigma = 0.10 / 252, 0.10 / np.sqrt(252)
    r = rng.normal(mu, sigma, size=(n_paths, days))
    sharpe = r.mean(axis=1) / r.std(axis=1, ddof=1) * np.sqrt(252)
    p5, p95 = np.percentile(sharpe, [5, 95])
    fig, ax = plt.subplots()
    ax.set_axisbelow(True)
    ax.hist(sharpe, bins=60, color=COLORS["accent"])
    for v in (p5, p95):
        ax.axvline(v, color=COLORS["blue"], linewidth=1.4, linestyle="--")
    ax.axvline(1, color=COLORS["fg"], linewidth=1.2)
    ymax = ax.get_ylim()[1] * 1.2
    ax.set_ylim(0, ymax)
    ax.text(p5 - 0.1, ymax * 0.9, f"5th pct\n{p5:.2f}", ha="right", fontsize=9.5, color=COLORS["blue"])
    ax.text(p95 + 0.1, ymax * 0.9, f"95th pct\n{p95:.2f}", ha="left", fontsize=9.5, color=COLORS["blue"])
    ax.text(1, ymax * 0.97, "true = 1", ha="center", va="top", bbox=dict(fc=COLORS["bg"], ec="none", pad=1), fontsize=9.5, color=COLORS["fg"])
    ax.set_xlabel("Measured Sharpe after one year")
    ax.set_ylabel("Number of simulated years")
    ax.set_title("Same true skill, very different one-year results")
    save(fig, f"{MOD}/04-realized-sharpe-distribution")
    print("p5 p95", p5, p95)


# 05: application funnel, 60 applications -> 1.08 expected offers
def diagram_05():
    stages = ["Applications", "Pass CV (30%)", "Pass test (50%)", "Pass 1st interview (40%)", "Offer (30%)"]
    vals = [60, 18, 9, 3.6, 1.08]
    fig, ax = plt.subplots()
    y = np.arange(len(stages))[::-1]
    ax.barh(y, vals, left=[-v / 2 for v in vals], color=COLORS["accent"], height=0.7)
    for yi, v in zip(y, vals):
        ax.text(v / 2 + 1, yi, f"{v:g}", va="center", fontsize=10, color=COLORS["fg"])
    ax.set_yticks(y)
    ax.set_yticklabels(stages)
    ax.set_xticks([])
    ax.set_xlim(-32, 36)
    ax.grid(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="y", length=0, labelsize=10)
    ax.set_title("Expected survivors at each stage: 60 applications → about 1 offer")
    save(fig, f"{MOD}/05-application-funnel")


if __name__ == "__main__":
    diagram_01()
    diagram_03a()
    diagram_03b()
    diagram_04()
    diagram_05()
