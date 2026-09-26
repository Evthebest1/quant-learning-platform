import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch

MOD = "stage-1/calculus-for-trading"


def box(ax, x, y, w, h, text, fc=None):
    fc = fc or COLORS["grid"]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                                 linewidth=1.2, edgecolor=COLORS["muted"], facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=10, color=COLORS["fg"])


# ---------------------------------------------------------------------------
# 01a: secant lines converging to the tangent line (limit definition)
# ---------------------------------------------------------------------------
def diagram_01a():
    f = lambda x: x**2
    a = 3.0
    x = np.linspace(1, 5.2, 300)

    fig, ax = plt.subplots()
    ax.plot(x, f(x), color=COLORS["muted"], linewidth=1.5)

    for h, color, label in [(1.5, COLORS["blue"], "secant (h=1.5)"), (0.4, COLORS["accent"], "secant (h=0.4)")]:
        b = a + h
        slope = (f(b) - f(a)) / h
        xs = np.array([a - 0.3, b + 0.3])
        ax.plot(xs, f(a) + slope * (xs - a), color=color, label=label)

    tangent_slope = 6  # f'(3) = 2*3
    xt = np.array([a - 0.9, a + 0.9])
    ax.plot(xt, f(a) + tangent_slope * (xt - a), color=COLORS["fg"], linestyle="--", label="tangent (limit, slope=6)")
    ax.plot([a], [f(a)], marker="o", color=COLORS["fg"], markersize=5)
    ax.annotate("as h shrinks,\nsecant slope → 6", xy=(4.1, f(a) + tangent_slope * (4.1 - a)),
                xytext=(1.2, 20), fontsize=8, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("x")
    ax.set_ylabel("f(x) = x²")
    ax.set_title("Secant slopes converge to the tangent slope at x=3")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/01-secant-to-tangent-limit")


# ---------------------------------------------------------------------------
# 01b: digital option payoff — a genuine discontinuity
# ---------------------------------------------------------------------------
def diagram_01b():
    K = 100
    fig, ax = plt.subplots()
    ax.plot([70, K], [0, 0], color=COLORS["accent"], linewidth=2.5)
    ax.plot([K, 130], [10, 10], color=COLORS["accent"], linewidth=2.5)
    ax.plot([K], [0], marker="o", color=COLORS["accent"], markersize=7, zorder=5)
    ax.plot([K], [10], marker="o", markerfacecolor=COLORS["bg"], markeredgecolor=COLORS["accent"],
             markeredgewidth=2, markersize=7, zorder=5)
    ax.axvline(K, color=COLORS["grid"], linewidth=1, linestyle=":")
    ax.annotate("jump of \\$10 — the two\none-sided limits disagree", xy=(K, 5), xytext=(103, 3),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Terminal stock price (S)")
    ax.set_ylabel("Payoff ($)")
    ax.set_title("A digital option's payoff is discontinuous at K=100")
    ax.set_ylim(-2, 13)
    save(fig, f"{MOD}/01-digital-option-discontinuity")


# ---------------------------------------------------------------------------
# 02a: |x| — continuous but not differentiable at the corner
# ---------------------------------------------------------------------------
def diagram_02a():
    x = np.linspace(-2, 2, 300)
    fig, ax = plt.subplots()
    ax.plot(x, np.abs(x), color=COLORS["accent"], linewidth=2.5)
    xr = np.linspace(0, 1.3, 10)
    ax.plot(xr, xr, color=COLORS["muted"], linestyle="--", linewidth=1)
    xl = np.linspace(-1.3, 0, 10)
    ax.plot(xl, -xl, color=COLORS["muted"], linestyle="--", linewidth=1)
    ax.plot([0], [0], marker="o", color=COLORS["fg"], markersize=5, zorder=5)
    ax.annotate("slope +1", xy=(1, 1), xytext=(1.1, 0.6), fontsize=8, color=COLORS["fg"])
    ax.annotate("slope −1", xy=(-1, 1), xytext=(-1.9, 0.6), fontsize=8, color=COLORS["fg"])
    ax.annotate("no single tangent\nline fits the corner", xy=(0, 0), xytext=(-1.6, 1.6),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("x")
    ax.set_ylabel("f(x) = |x|")
    ax.set_title("Continuous at x=0, but not differentiable there")
    save(fig, f"{MOD}/02-kink-not-differentiable")


# ---------------------------------------------------------------------------
# 02b: concavity vs convexity for f(x) = x^3 - 6x^2 + 9x
# ---------------------------------------------------------------------------
def diagram_02b():
    f = lambda x: x**3 - 6 * x**2 + 9 * x
    x = np.linspace(-0.3, 4.3, 300)
    fig, ax = plt.subplots()
    ax.plot(x, f(x), color=COLORS["accent"])
    ax.axvline(2, color=COLORS["grid"], linewidth=1, linestyle=":")
    for pt in (1, 3):
        ax.plot([pt], [f(pt)], marker="o", color=COLORS["fg"], markersize=5, zorder=5)
    ax.annotate("f''(1) < 0\nconcave (dome)", xy=(1, f(1)), xytext=(-0.15, 6.6),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("f''(3) > 0\nconvex (bowl)", xy=(3, f(3)), xytext=(3.1, -3),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("inflection\nat x=2", xy=(2, f(2)), xytext=(1.55, 3),
                fontsize=8, color=COLORS["muted"])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Curvature flips sign at the inflection point")
    save(fig, f"{MOD}/02-concavity-convexity-cubic")


# ---------------------------------------------------------------------------
# 03a: composite function as a two-layer chain
# ---------------------------------------------------------------------------
def diagram_03a():
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    ax.axis("off")
    ax.grid(False)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    box(ax, 0.3, 1.3, 2.0, 1.2, "x")
    box(ax, 3.6, 1.3, 2.8, 1.2, "u = g(x) = x²", fc=COLORS["bg"])
    box(ax, 7.5, 1.3, 2.2, 1.2, "y = f(u) = u+5", fc=COLORS["bg"])
    ax.annotate("", xy=(3.6, 1.9), xytext=(2.3, 1.9), arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=1.6))
    ax.annotate("", xy=(7.5, 1.9), xytext=(6.4, 1.9), arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=1.6))
    ax.text(5, 0.3, r"$\frac{dy}{dx} = \frac{dy}{du}\cdot\frac{du}{dx}$", ha="center", fontsize=12, color=COLORS["fg"])
    ax.set_title("A composite function is two layers, chained", fontsize=11)
    save(fig, f"{MOD}/03-composite-function-chain")


# ---------------------------------------------------------------------------
# 03b: skew-adjusted delta — direct vs indirect path
# ---------------------------------------------------------------------------
def diagram_03b():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.axis("off")
    ax.grid(False)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    box(ax, 0.3, 1.9, 1.8, 1.2, "S")
    box(ax, 4.0, 3.2, 1.8, 1.2, "σ", fc=COLORS["bg"])
    box(ax, 7.9, 1.9, 1.8, 1.2, "V", fc=COLORS["bg"])
    ax.annotate("", xy=(7.9, 2.3), xytext=(2.1, 2.3), arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=1.6))
    ax.text(5, 1.9, "direct: ∂V/∂S (raw delta)", ha="center", fontsize=8.5, color=COLORS["accent"])
    ax.annotate("", xy=(4.0, 3.6), xytext=(2.1, 2.8), arrowprops=dict(arrowstyle="->", color=COLORS["blue"], lw=1.6))
    ax.text(2.1, 3.95, "dσ/dS\n(skew slope)", ha="center", fontsize=8, color=COLORS["blue"])
    ax.annotate("", xy=(7.9, 2.8), xytext=(5.9, 3.6), arrowprops=dict(arrowstyle="->", color=COLORS["blue"], lw=1.6))
    ax.text(7.6, 3.95, "∂V/∂σ\n(vega)", ha="center", fontsize=8, color=COLORS["blue"])
    ax.set_title("Skew-adjusted delta = direct effect + indirect (via vol) effect", fontsize=10)
    save(fig, f"{MOD}/03-skew-adjusted-delta-flow")


# ---------------------------------------------------------------------------
# 04a: tangent-line (first-order) approximation of sqrt(x) near a=100
# ---------------------------------------------------------------------------
def diagram_04a():
    f = lambda x: np.sqrt(x)
    a = 100
    x = np.linspace(90, 112, 300)
    fig, ax = plt.subplots()
    ax.plot(x, f(x), color=COLORS["blue"], label="f(x) = √x")
    tangent = f(a) + 0.05 * (x - a)
    ax.plot(x, tangent, color=COLORS["accent"], linestyle="--", label="tangent at x=100")
    ax.plot([101], [f(101)], marker="o", color=COLORS["blue"], markersize=5, zorder=5)
    ax.plot([101], [10.05], marker="o", color=COLORS["accent"], markersize=5, zorder=5)
    ax.annotate("true √101 ≈ 10.0499", xy=(101, f(101)), xytext=(103, 9.7),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("approx. 10.05", xy=(101, 10.05), xytext=(103, 10.5),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Linear approximation: the tangent line stands in for the curve")
    ax.legend(fontsize=8, loc="lower right")
    save(fig, f"{MOD}/04-tangent-line-approximation")


# ---------------------------------------------------------------------------
# 04b: Taylor approximation order — true e^x vs linear vs quadratic
# ---------------------------------------------------------------------------
def diagram_04b():
    x = np.linspace(-1, 1.3, 300)
    true = np.exp(x)
    linear = 1 + x
    quad = 1 + x + x**2 / 2

    fig, ax = plt.subplots()
    ax.plot(x, true, color=COLORS["muted"], linestyle="--", label="true: e^x")
    ax.plot(x, linear, color=COLORS["blue"], label="linear: 1+x")
    ax.plot(x, quad, color=COLORS["accent"], label="quadratic: 1+x+x²/2")
    for xm in (0.2, 1.0):
        ax.axvline(xm, color=COLORS["grid"], linewidth=0.8, linestyle=":")
    ax.annotate("x=1: linear error ≈ 0.72,\nquadratic error ≈ 0.22", xy=(1, np.exp(1)), xytext=(-0.95, 2.1),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("x")
    ax.set_ylabel("value")
    ax.set_title("More Taylor terms track the true curve further from center")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/04-taylor-approximation-orders")


# ---------------------------------------------------------------------------
# 05a: partial derivative as "freeze the other variable"
# ---------------------------------------------------------------------------
def diagram_05a():
    x = np.linspace(-2, 2, 300)
    y_fixed = 3
    f = 3 * x**2  # f(x,y)=x^2*y at y=3
    fig, ax = plt.subplots()
    ax.plot(x, f, color=COLORS["accent"])
    slope_at_1 = 2 * 1 * y_fixed  # d/dx[x^2*3] = 6x, at x=1 -> 6
    xt = np.array([0.4, 1.6])
    ax.plot(xt, f[np.argmin(np.abs(x - 1))] + slope_at_1 * (xt - 1), color=COLORS["fg"], linestyle="--")
    ax.plot([1], [3], marker="o", color=COLORS["fg"], markersize=5, zorder=5)
    ax.annotate("slope here = ∂f/∂x = 6x\n(y held fixed at 3)", xy=(1, 3), xytext=(-1.9, 8),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("x")
    ax.set_ylabel("f(x, 3) = 3x²")
    ax.set_title("Freezing y=3 turns f(x,y)=x²y into an ordinary curve in x")
    save(fig, f"{MOD}/05-partial-derivative-slice")


# ---------------------------------------------------------------------------
# 05b: Greeks-based P&L attribution bars
# ---------------------------------------------------------------------------
def diagram_05b():
    labels = ["Delta\neffect", "Vega\neffect", "Theta\neffect", "Total"]
    values = [0.675, -0.24, -0.03, 0.405]
    colors = [COLORS["accent"] if v >= 0 else COLORS["red"] for v in values[:-1]] + [COLORS["blue"]]
    fig, ax = plt.subplots()
    bars = ax.barh(labels, values, color=colors)
    ax.axvline(0, color=COLORS["grid"], linewidth=1)
    ax.set_xlim(-0.42, 0.86)
    for b, v in zip(bars, values):
        ax.text(v + (0.04 if v >= 0 else -0.04), b.get_y() + b.get_height() / 2, f"{v:+.3f}",
                va="center", ha="left" if v >= 0 else "right", fontsize=8.5, color=COLORS["fg"])
    ax.set_xlabel("Contribution to option price change ($)")
    ax.set_title("Total differential: each Greek's effect adds up")
    ax.invert_yaxis()
    save(fig, f"{MOD}/05-pnl-attribution-bars")


# ---------------------------------------------------------------------------
# 06a: critical points of a cubic — local max and local min
# ---------------------------------------------------------------------------
def diagram_06a():
    f = lambda x: x**3 - 3 * x**2 - 9 * x + 5
    x = np.linspace(-3.2, 5.2, 300)
    fig, ax = plt.subplots()
    ax.plot(x, f(x), color=COLORS["accent"])
    ax.plot([-1], [f(-1)], marker="o", color=COLORS["fg"], markersize=5, zorder=5)
    ax.plot([-1.8, -0.2], [f(-1), f(-1)], color=COLORS["muted"], linestyle="--", linewidth=1)
    ax.annotate("local max\n(slope = 0)", xy=(-1, f(-1)), xytext=(-3.0, 2),
                fontsize=8, color=COLORS["fg"], ha="center",
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.plot([3], [f(3)], marker="o", color=COLORS["fg"], markersize=5, zorder=5)
    ax.plot([2.2, 3.8], [f(3), f(3)], color=COLORS["muted"], linestyle="--", linewidth=1)
    ax.annotate("local min\n(slope = 0)", xy=(3, f(3)), xytext=(3, f(3) - 20),
                fontsize=8, color=COLORS["fg"], ha="center",
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Zero slope, classified by the second derivative")
    save(fig, f"{MOD}/06-critical-points-cubic")


# ---------------------------------------------------------------------------
# 06b: optimal position size — concave profit function
# ---------------------------------------------------------------------------
def diagram_06b():
    pi = lambda n: 50 * n - 0.02 * n**2
    n = np.linspace(0, 2500, 300)
    fig, ax = plt.subplots()
    ax.plot(n, pi(n), color=COLORS["accent"])
    ax.axvline(1250, color=COLORS["grid"], linewidth=1, linestyle=":")
    ax.plot([1250], [pi(1250)], marker="o", color=COLORS["fg"], markersize=5, zorder=5)
    ax.annotate("n=1,250:\nmax profit $31,250", xy=(1250, pi(1250)), xytext=(1350, 15000),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Position size n (lots)")
    ax.set_ylabel("Expected daily P&L ($)")
    ax.set_title("Impact costs cap the profit-maximizing size")
    save(fig, f"{MOD}/06-optimal-position-size")


# ---------------------------------------------------------------------------
# 06c: constrained optimum on a convex risk function
# ---------------------------------------------------------------------------
def diagram_06c():
    r = lambda w: 4 * w**2 - 12 * w + 20
    w = np.linspace(0, 2, 300)
    fig, ax = plt.subplots()
    ax.plot(w, r(w), color=COLORS["accent"])
    ax.axvspan(0, 1, color=COLORS["blue"], alpha=0.15, linewidth=0)
    ax.axvline(1.5, color=COLORS["muted"], linewidth=1, linestyle="--")
    ax.plot([1], [r(1)], marker="o", color=COLORS["fg"], markersize=6, zorder=5)
    ax.plot([1.5], [r(1.5)], marker="x", color=COLORS["muted"], markersize=7, zorder=5)
    ax.annotate("unconstrained min\nat w=1.5 (infeasible)", xy=(1.5, r(1.5)), xytext=(1.55, r(1.5) + 3),
                fontsize=8, color=COLORS["muted"], arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=0.8))
    ax.annotate("feasible region [0,1]:\nstill decreasing → min at w=1", xy=(1, r(1)), xytext=(1.05, 16.5),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Portfolio weight w")
    ax.set_ylabel("Risk penalty R(w)")
    ax.set_title("A convex function's true optimum can sit outside your constraints")
    save(fig, f"{MOD}/06-constrained-convex-minimum")


# ---------------------------------------------------------------------------
# 07a: area under a P&L rate curve = accumulated total
# ---------------------------------------------------------------------------
def diagram_07a():
    r = lambda t: 500 - 40 * t
    t = np.linspace(0, 8, 300)
    fig, ax = plt.subplots()
    ax.plot(t, r(t), color=COLORS["accent"])
    t_fill = np.linspace(0, 6, 200)
    ax.fill_between(t_fill, r(t_fill), 0, color=COLORS["blue"], alpha=0.3, linewidth=0)
    ax.axhline(0, color=COLORS["grid"], linewidth=1)
    ax.axvline(6, color=COLORS["muted"], linewidth=1, linestyle=":")
    ax.annotate("shaded area = total P&L\nover 6 hours = $2,280", xy=(3, 150), xytext=(3.6, 320),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Hours since open (t)")
    ax.set_ylabel("P&L rate ($/hour)")
    ax.set_title("The integral is the area under the rate curve")
    save(fig, f"{MOD}/07-area-under-pnl-rate")


# ---------------------------------------------------------------------------
# 07b: expected value as an area under a density
# ---------------------------------------------------------------------------
def diagram_07b():
    p = lambda x: 2 * x
    x = np.linspace(0, 1, 300)
    fig, ax = plt.subplots()
    ax.plot(x, p(x), color=COLORS["accent"])
    ax.fill_between(x, p(x), 0, color=COLORS["blue"], alpha=0.3, linewidth=0)
    ax.axvline(2 / 3, color=COLORS["fg"], linewidth=1, linestyle="--")
    ax.annotate("E[X] = 2/3", xy=(2 / 3, p(2 / 3)), xytext=(0.72, 1.7),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("total shaded area = 1\n(a valid density)", xy=(0.3, 0.4), xytext=(0.05, 1.6),
                fontsize=8, color=COLORS["fg"])
    ax.set_xlabel("x")
    ax.set_ylabel("p(x) = 2x")
    ax.set_title("Expected value: outcome weighted by probability, integrated")
    save(fig, f"{MOD}/07-expected-value-density")


# ---------------------------------------------------------------------------
# 08a: exponential growth solving dy/dt = ky
# ---------------------------------------------------------------------------
def diagram_08a():
    y = lambda t: 10000 * np.exp(0.05 * t)
    t = np.linspace(0, 10, 300)
    fig, ax = plt.subplots()
    ax.plot(t, y(t), color=COLORS["accent"])
    ax.plot([0, 10], [y(0), y(10)], marker="o", color=COLORS["fg"], markersize=5, linestyle="none", zorder=5)
    ax.annotate(f"y(10) ≈ \\${y(10):,.0f}", xy=(10, y(10)), xytext=(6.2, y(10) - 500),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Years (t)")
    ax.set_ylabel("Balance ($)")
    ax.set_title("dy/dt = ky: growth compounds on itself")
    save(fig, f"{MOD}/08-exponential-growth")


# ---------------------------------------------------------------------------
# 08b: mean reversion solving dy/dt = a(mu - y)
# ---------------------------------------------------------------------------
def diagram_08b():
    mu, a, r0 = 0.03, 0.4, 0.06
    r = lambda t: mu + (r0 - mu) * np.exp(-a * t)
    t = np.linspace(0, 12, 300)
    fig, ax = plt.subplots()
    ax.plot(t, r(t) * 100, color=COLORS["accent"])
    ax.axhline(mu * 100, color=COLORS["muted"], linewidth=1, linestyle="--")
    ax.plot([0, 2], [r(0) * 100, r(2) * 100], marker="o", color=COLORS["fg"], markersize=5, linestyle="none", zorder=5)
    ax.annotate("long-run level μ=3%", xy=(9, mu * 100), xytext=(6, 3.9),
                fontsize=8, color=COLORS["muted"], arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=0.8))
    ax.annotate("r(2) ≈ 4.35%", xy=(2, r(2) * 100), xytext=(3.2, 5.3),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Years (t)")
    ax.set_ylabel("Rate (%)")
    ax.set_title("dy/dt = a(μ−y): pulled back toward the long-run mean")
    save(fig, f"{MOD}/08-mean-reversion")


if __name__ == "__main__":
    diagram_01a()
    diagram_01b()
    diagram_02a()
    diagram_02b()
    diagram_03a()
    diagram_03b()
    diagram_04a()
    diagram_04b()
    diagram_05a()
    diagram_05b()
    diagram_06a()
    diagram_06b()
    diagram_06c()
    diagram_07a()
    diagram_07b()
    diagram_08a()
    diagram_08b()
