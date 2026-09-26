import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np

MOD = "stage-3/optimization-methods"


# ---------------------------------------------------------------------------
# 01: the feasible set — a triangle of legal allocations
# ---------------------------------------------------------------------------
def diagram_01():
    fig, ax = plt.subplots()
    triangle = plt.Polygon([(0, 0), (100, 0), (0, 100)], closed=True,
                            facecolor=COLORS["accent"], alpha=0.18, edgecolor=COLORS["accent"], linewidth=2)
    ax.add_patch(triangle)
    ax.plot([60], [30], marker="o", color=COLORS["blue"], markersize=7, zorder=5)
    ax.annotate("(60, 30): feasible\nuses \\$90 of \\$100", xy=(60, 30), xytext=(30, 15),
                fontsize=8.5, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.plot([70], [40], marker="x", color=COLORS["red"], markersize=8, markeredgewidth=2, zorder=5)
    ax.annotate("(70, 40): infeasible\nuses \\$110 of \\$100", xy=(70, 40), xytext=(55, 65),
                fontsize=8.5, color=COLORS["red"], arrowprops=dict(arrowstyle="->", color=COLORS["red"], lw=0.8))
    ax.set_xlim(-5, 105)
    ax.set_ylim(-5, 105)
    ax.set_xlabel("x: dollars in strategy A")
    ax.set_ylabel("y: dollars in strategy B")
    ax.set_title("The feasible set: every legal allocation, and two that aren't")
    save(fig, f"{MOD}/01-feasible-set-triangle")


# ---------------------------------------------------------------------------
# 02a: gradient descent zigzagging down an elongated bowl
# ---------------------------------------------------------------------------
def diagram_02a():
    x = np.linspace(-6, 6, 300)
    y = np.linspace(-1.5, 1.5, 300)
    X, Y = np.meshgrid(x, y)
    Z = X**2 + 5 * Y**2

    k = np.arange(9)
    path_x = 5 * 0.7**k
    path_y = 1 * (-0.5)**k

    fig, ax = plt.subplots()
    ax.contour(X, Y, Z, levels=[0.5, 2, 6, 13.5, 30], colors=COLORS["muted"], linewidths=0.9)
    ax.plot(path_x, path_y, color=COLORS["accent"], linewidth=1.6, marker="o", markersize=4, zorder=5)
    ax.plot([0], [0], marker="*", color=COLORS["blue"], markersize=12, zorder=6)
    ax.set_xlabel("x (shallow direction)")
    ax.set_ylabel("y (steep direction)")
    ax.set_title("Gradient descent zigzags across a narrow valley")
    save(fig, f"{MOD}/02-gradient-descent-zigzag")


# ---------------------------------------------------------------------------
# 02b: step size decides convergence or divergence
# ---------------------------------------------------------------------------
def diagram_02b():
    k = np.arange(0, 11)
    err_converge = 3 * 0.8**k
    err_diverge = 3 * 1.2**k

    fig, ax = plt.subplots()
    ax.plot(k, err_converge, color=COLORS["accent"], marker="o", markersize=5, label="η=0.1 (converges)")
    ax.plot(k, err_diverge, color=COLORS["red"], marker="o", markersize=5, label="η=1.1 (diverges)")
    ax.set_yscale("log")
    ax.set_xlabel("Step k")
    ax.set_ylabel("Distance from the minimum (log scale)")
    ax.set_title("The wrong step size doesn't just slow convergence — it explodes")
    ax.legend(fontsize=8.5)
    save(fig, f"{MOD}/02-step-size-convergence")


# ---------------------------------------------------------------------------
# 03: bisection's linear convergence vs Newton's quadratic convergence
# ---------------------------------------------------------------------------
def diagram_03():
    root = np.sqrt(2)
    n_iter = 7

    bisect_width = 1.0 / 2.0 ** np.arange(n_iter)

    x = 1.0
    newton_err = []
    for _ in range(n_iter):
        newton_err.append(abs(x - root))
        x = x - (x**2 - 2) / (2 * x)
    newton_err = np.array(newton_err)
    newton_err[newton_err < 1e-16] = 1e-16

    fig, ax = plt.subplots()
    ax.plot(np.arange(n_iter), bisect_width, color=COLORS["blue"], marker="o", markersize=5,
            label="Bisection (halves each step)")
    ax.plot(np.arange(n_iter), newton_err, color=COLORS["accent"], marker="o", markersize=5,
            label="Newton (digits double each step)")
    ax.set_yscale("log")
    ax.set_xlabel("Iteration")
    ax.set_ylabel("Error (log scale)")
    ax.set_title("Finding √2: linear convergence vs quadratic convergence")
    ax.legend(fontsize=8.5)
    save(fig, f"{MOD}/03-bisection-vs-newton-convergence")


# ---------------------------------------------------------------------------
# 04: Lagrange tangency — the smallest circle that touches the line
# ---------------------------------------------------------------------------
def diagram_04():
    theta = np.linspace(0, 2 * np.pi, 200)
    fig, ax = plt.subplots()
    for r, style, lbl in [(5, ":", "f=25 (misses the line)"),
                           (np.sqrt(50), "-", "f=50 (tangent — the optimum)"),
                           (np.sqrt(85), "--", "f≈85 (crosses the line twice)")]:
        color = COLORS["accent"] if style == "-" else COLORS["muted"]
        lw = 2.2 if style == "-" else 1.2
        ax.plot(r * np.cos(theta), r * np.sin(theta), color=color, linewidth=lw, linestyle=style, label=lbl)
    line_x = np.linspace(-2, 12, 50)
    ax.plot(line_x, 10 - line_x, color=COLORS["blue"], linewidth=1.8, label="constraint x+y=10")
    ax.plot([5], [5], marker="o", color=COLORS["fg"], markersize=7, zorder=5)
    ax.annotate("(5, 5)", xy=(5, 5), xytext=(5.6, 4.0), fontsize=9, color=COLORS["fg"])
    ax.set_xlim(-6, 12)
    ax.set_ylim(-6, 12)
    ax.set_aspect("equal")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("The optimum is where a level circle just touches the line")
    ax.legend(fontsize=7.5, loc="lower left")
    save(fig, f"{MOD}/04-lagrange-tangency")


# ---------------------------------------------------------------------------
# 05: LP — the objective's level line slides to the last vertex it touches
# ---------------------------------------------------------------------------
def diagram_05():
    verts = [(0, 0), (60, 0), (60, 30), (50, 50), (0, 100)]
    fig, ax = plt.subplots()
    poly = plt.Polygon(verts, closed=True, facecolor=COLORS["accent"], alpha=0.15,
                        edgecolor=COLORS["accent"], linewidth=2)
    ax.add_patch(poly)
    for vx, vy in verts:
        ax.plot([vx], [vy], marker="o", color=COLORS["blue"], markersize=5, zorder=5)
    x = np.linspace(-10, 90, 50)
    for val, style, lw in [(3, ":", 1), (5, ":", 1), (6.5, "-", 2.2)]:
        y = (val - 0.08 * x) / 0.05
        color = COLORS["red"] if style == "-" else COLORS["muted"]
        ax.plot(x, y, color=color, linewidth=lw, linestyle=style)
    ax.annotate("optimum: (50, 50)\nreturn = 6.5", xy=(50, 50), xytext=(55, 75),
                fontsize=8.5, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate("objective lines sliding outward", xy=(10, 40), xytext=(-8, 40), fontsize=7.5,
                color=COLORS["muted"], rotation=58)
    ax.set_xlim(-10, 90)
    ax.set_ylim(-10, 105)
    ax.set_xlabel("x: dollars in strategy A")
    ax.set_ylabel("y: dollars in strategy B")
    ax.set_title("An LP optimum always sits at a vertex of the feasible polygon")
    save(fig, f"{MOD}/05-lp-vertex-optimum")


# ---------------------------------------------------------------------------
# 06: QP — the optimum can land in the middle of an edge, not a corner
# ---------------------------------------------------------------------------
def diagram_06():
    theta = np.linspace(0, 2 * np.pi, 200)
    fig, ax = plt.subplots()
    x_line = np.linspace(-1, 2.2, 50)
    ax.plot(x_line, 1 - x_line, color=COLORS["blue"], linewidth=1.8, label="constraint x+y=1")
    ax.fill_between(x_line, 1 - x_line, -1, color=COLORS["blue"], alpha=0.08)
    for r, style in [(0.3, ":"), (0.5, ":"), (np.sqrt(0.5), "-")]:
        color = COLORS["accent"] if style == "-" else COLORS["muted"]
        lw = 2.2 if style == "-" else 1.1
        ax.plot(1 + r * np.cos(theta), 1 + r * np.sin(theta), color=color, linewidth=lw, linestyle=style)
    ax.plot([1], [1], marker="o", color=COLORS["fg"], markersize=6, zorder=5)
    ax.annotate("unconstrained\noptimum (1, 1)", xy=(1, 1), xytext=(1.3, 1.3), fontsize=8, color=COLORS["fg"])
    ax.plot([0.5], [0.5], marker="o", color=COLORS["red"], markersize=7, zorder=5)
    ax.annotate("QP optimum (0.5, 0.5)\n— the middle of an edge", xy=(0.5, 0.5), xytext=(-0.9, 0.05),
                fontsize=8.5, color=COLORS["red"], arrowprops=dict(arrowstyle="->", color=COLORS["red"], lw=0.8))
    ax.set_xlim(-1, 2.2)
    ax.set_ylim(-1, 2.2)
    ax.set_aspect("equal")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("A QP optimum can sit mid-edge, not at a corner")
    save(fig, f"{MOD}/06-qp-edge-optimum")


# ---------------------------------------------------------------------------
# 07: non-convexity — two valleys, two different answers
# ---------------------------------------------------------------------------
def diagram_07():
    x = np.linspace(-2, 2, 400)
    f = x**4 - 3 * x**2 + x

    starts = [-2.0, -0.5, 0.5, 2.0]
    ends = [-1.3008, -1.3008, 1.1309, 1.1309]

    fig, ax = plt.subplots()
    ax.plot(x, f, color=COLORS["muted"], linewidth=2)
    for s, e in zip(starts, ends):
        color = COLORS["accent"] if e < 0 else COLORS["blue"]
        ax.plot([s], [s**4 - 3 * s**2 + s], marker="x", color=color, markersize=7, markeredgewidth=2)
        ax.plot([e], [e**4 - 3 * e**2 + e], marker="o", color=color, markersize=7, zorder=5)
    ax.annotate("deep valley\n(left starts land here)", xy=(-1.3008, -3.5139), xytext=(-2.0, -2.5),
                fontsize=8, color=COLORS["accent"])
    ax.annotate("shallow valley\n(right starts land here)", xy=(1.1309, -1.0702), xytext=(0.3, -0.3),
                fontsize=8, color=COLORS["blue"])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title("Non-convex: where you start decides where you end (× start, ● end)")
    save(fig, f"{MOD}/07-nonconvex-two-valleys")


# ---------------------------------------------------------------------------
# 08: ridge shrinks smoothly; lasso hits exact zero
# ---------------------------------------------------------------------------
def diagram_08():
    Sxx, Sxy = 5, 7
    lam = np.linspace(0, 40, 300)
    ridge = Sxy / (Sxx + lam)
    lasso = np.maximum(Sxy - lam / 2, 0) / Sxx

    fig, ax = plt.subplots()
    ax.axhline(Sxy / Sxx, color=COLORS["muted"], linewidth=1.2, linestyle=":", label="OLS (λ=0)")
    ax.plot(lam, ridge, color=COLORS["blue"], linewidth=2, label="Ridge")
    ax.plot(lam, lasso, color=COLORS["accent"], linewidth=2, label="Lasso")
    ax.axvline(14, color=COLORS["red"], linewidth=1, linestyle="--")
    ax.annotate("lasso hits exactly 0\nat λ=14", xy=(14, 0), xytext=(17, 0.35), fontsize=8.5, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Penalty strength λ")
    ax.set_ylabel("Fitted slope")
    ax.set_title("Ridge shrinks toward zero; lasso can reach it exactly")
    ax.legend(fontsize=8.5)
    save(fig, f"{MOD}/08-ridge-vs-lasso-shrinkage")


# ---------------------------------------------------------------------------
# 09: SGD jitters around the true coefficient instead of settling exactly
# ---------------------------------------------------------------------------
def diagram_09():
    rng = np.random.default_rng(1)
    n = 10_000
    X = rng.normal(0, 1, size=(n, 2))
    true_beta = np.array([0.5, -0.3])
    y = X @ true_beta + rng.normal(0, 1, n)

    beta = np.zeros(2)
    eta, batch, epochs = 0.05, 32, 3
    trace = []
    for _ in range(epochs):
        order = rng.permutation(n)
        for start in range(0, n, batch):
            idx = order[start:start + batch]
            Xb, yb = X[idx], y[idx]
            grad = 2 * Xb.T @ (Xb @ beta - yb) / len(idx)
            beta = beta - eta * grad
            trace.append(beta[1])
    trace = np.array(trace)

    fig, ax = plt.subplots()
    ax.plot(np.arange(len(trace)), trace, color=COLORS["accent"], linewidth=0.7)
    ax.axhline(true_beta[1], color=COLORS["blue"], linewidth=1.6, linestyle="--", label="True β = -0.3")
    ax.set_xlabel("Mini-batch step")
    ax.set_ylabel("Estimated β (2nd coefficient)")
    ax.set_title("SGD converges fast, then jitters in a noise ball")
    ax.legend(fontsize=8.5, loc="lower right")
    save(fig, f"{MOD}/09-sgd-noise-ball")


if __name__ == "__main__":
    diagram_01()
    diagram_02a()
    diagram_02b()
    diagram_03()
    diagram_04()
    diagram_05()
    diagram_06()
    diagram_07()
    diagram_08()
    diagram_09()
