import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import Polygon, FancyBboxPatch

MOD = "stage-1/linear-algebra-essentials"


# ---------------------------------------------------------------------------
# 01a: portfolio concentration — concentrated vs equal-weight (Herfindahl)
# ---------------------------------------------------------------------------
def diagram_01a():
    assets = ["A", "B", "C"]
    concentrated = [0.6, 0.3, 0.1]
    equal = [1 / 3, 1 / 3, 1 / 3]
    hhi_c = sum(w**2 for w in concentrated)
    hhi_e = sum(w**2 for w in equal)

    x = np.arange(3)
    width = 0.35
    fig, ax = plt.subplots()
    ax.bar(x - width / 2, concentrated, width, color=COLORS["accent"], label=f"Concentrated (‖w‖²={hhi_c:.2f})")
    ax.bar(x + width / 2, equal, width, color=COLORS["blue"], label=f"Equal-weight (‖w‖²={hhi_e:.2f})")
    ax.set_xticks(x)
    ax.set_xticklabels(assets)
    ax.set_ylabel("Weight")
    ax.set_title("Squared norm as a concentration measure")
    ax.legend(fontsize=8, loc="upper right")
    save(fig, f"{MOD}/01-portfolio-concentration")


# ---------------------------------------------------------------------------
# 01b: dollar-neutral long/short book (orthogonality with the all-ones vector)
# ---------------------------------------------------------------------------
def diagram_01b():
    names = ["Name 1", "Name 2", "Name 3", "Name 4"]
    p = [100, 60, -80, -80]
    colors = [COLORS["accent"] if v > 0 else COLORS["blue"] for v in p]

    fig, ax = plt.subplots()
    ax.bar(names, p, color=colors)
    ax.axhline(0, color=COLORS["grid"], linewidth=1)
    ax.set_ylabel("Position ($ thousands)")
    ax.set_title("A dollar-neutral book: longs and shorts cancel")
    ax.annotate(f"sum = {sum(p)} → dollar-neutral", xy=(1.5, 0), xytext=(1.2, -60),
                fontsize=9, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=COLORS["accent"], label="Long"), Patch(color=COLORS["blue"], label="Short")],
              fontsize=8, loc="upper right")
    save(fig, f"{MOD}/01-dollar-neutral-book")


# ---------------------------------------------------------------------------
# 02a: a diagonal matrix stretches/shrinks the unit square, no mixing
# ---------------------------------------------------------------------------
def diagram_02a():
    square = np.array([[0, 0], [1, 0], [1, 1], [0, 1]])
    S = np.array([[2, 0], [0, 0.5]])
    transformed = square @ S.T

    fig, ax = plt.subplots()
    ax.add_patch(Polygon(square, closed=True, fill=False, edgecolor=COLORS["muted"], linestyle="--", linewidth=1.5))
    ax.add_patch(Polygon(transformed, closed=True, fill=True, facecolor=COLORS["accent"], alpha=0.35,
                          edgecolor=COLORS["accent"], linewidth=2))
    ax.annotate("unit square", xy=(0.5, 1), xytext=(0.5, 1.4), fontsize=9, color=COLORS["muted"], ha="center")
    ax.annotate("S = diag(2, 0.5)\nstretches x₁, shrinks x₂", xy=(2, 0.5), xytext=(1.1, 1.9),
                fontsize=9, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlim(-0.5, 2.5)
    ax.set_ylim(-0.3, 2.2)
    ax.set_aspect("equal")
    ax.axhline(0, color=COLORS["grid"], linewidth=0.8)
    ax.axvline(0, color=COLORS["grid"], linewidth=0.8)
    ax.set_xlabel("x₁")
    ax.set_ylabel("x₂")
    ax.set_title("A diagonal matrix scales axes independently")
    save(fig, f"{MOD}/02-diagonal-stretch-transform")


# ---------------------------------------------------------------------------
# 02b: rotation matrix preserves length
# ---------------------------------------------------------------------------
def diagram_02b():
    v = np.array([5, 2])
    Rv = np.array([-2, 5])
    norm = np.linalg.norm(v)

    fig, ax = plt.subplots()
    theta = np.linspace(0, 2 * np.pi, 200)
    ax.plot(norm * np.cos(theta), norm * np.sin(theta), color=COLORS["grid"], linewidth=1, linestyle=":")
    ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=COLORS["blue"], lw=2))
    ax.annotate("", xy=Rv, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=2))
    ax.annotate("v = (5, 2)", xy=v, xytext=(v[0] + 0.3, v[1]), fontsize=9, color=COLORS["blue"])
    ax.annotate("Rv = (−2, 5)", xy=Rv, xytext=(Rv[0] - 3.5, Rv[1] + 0.4), fontsize=9, color=COLORS["accent"])
    ax.annotate(f"‖v‖ = ‖Rv‖ = √29 ≈ {norm:.2f}", xy=(0, -5.8), fontsize=8, color=COLORS["muted"], ha="center")
    ax.set_xlim(-6, 6)
    ax.set_ylim(-6.5, 6)
    ax.set_aspect("equal")
    ax.axhline(0, color=COLORS["grid"], linewidth=0.8)
    ax.axvline(0, color=COLORS["grid"], linewidth=0.8)
    ax.set_title("A 90° rotation reshuffles direction, not length")
    save(fig, f"{MOD}/02-rotation-preserves-length")


# ---------------------------------------------------------------------------
# 03: the multi-factor covariance model as a flow, Σ = BΩBᵀ + D
# ---------------------------------------------------------------------------
def box(ax, xy, w, h, label, color):
    x, y = xy
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.08",
                                 linewidth=1.5, edgecolor=color, facecolor=color, alpha=0.18))
    ax.text(x, y, label, ha="center", va="center", fontsize=9, color=COLORS["fg"])


def arrow(ax, p1, p2, label=""):
    ax.annotate("", xy=p2, xytext=p1, arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=1.3))
    if label:
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2 + 0.35
        ax.text(mx, my, label, ha="center", fontsize=9, color=COLORS["accent"])


def diagram_03():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    y_top = 4.2
    box(ax, (1.1, y_top), 1.8, 1.0, "Assets\n(returns)", COLORS["blue"])
    box(ax, (4.0, y_top), 1.8, 1.0, "Factors\n(f)", COLORS["accent"])
    box(ax, (6.9, y_top), 1.8, 1.0, "Assets\n(BΩBᵀ)", COLORS["blue"])
    arrow(ax, (2.0, y_top), (3.1, y_top), "Bᵀ")
    arrow(ax, (4.9, y_top), (6.0, y_top), "Ω, then B")

    box(ax, (4.0, 1.3), 1.6, 1.0, "D\n(idiosyncratic)", COLORS["muted"])
    box(ax, (6.9, 1.3), 1.8, 1.0, "Σ\n(full covariance)", COLORS["accent"])
    arrow(ax, (6.9, y_top - 0.55), (6.9, 1.85))
    arrow(ax, (4.8, 1.3), (6.0, 1.3), "+")

    ax.set_xlim(0, 8.2)
    ax.set_ylim(0.3, 5.1)
    ax.axis("off")
    ax.grid(False)
    ax.set_title("Building the covariance matrix: Σ = BΩBᵀ + D", fontsize=11, color=COLORS["fg"])
    save(fig, f"{MOD}/03-factor-model-flow")


# ---------------------------------------------------------------------------
# 04: Ax=b geometrically — unique, no, and infinite solutions
# ---------------------------------------------------------------------------
def diagram_04():
    x1 = np.linspace(-2, 8, 200)
    fig, axes = plt.subplots(3, 1, figsize=(6.4, 7.2))

    ax = axes[0]
    ax.plot(x1, (16 - 3 * x1) / 2, color=COLORS["accent"], label="3x₁+2x₂=16")
    ax.plot(x1, x1 + 2, color=COLORS["blue"], label="x₁−x₂=−2")
    ax.plot(2.4, 4.4, "o", color=COLORS["fg"], markersize=6)
    ax.annotate("(2.4, 4.4)\none solution", xy=(2.4, 4.4), xytext=(3.5, 1),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_title("Unique solution: lines cross once", fontsize=10)
    ax.legend(fontsize=7, loc="upper right")

    ax = axes[1]
    ax.plot(x1, (4 - x1) / 2, color=COLORS["accent"], label="x₁+2x₂=4")
    ax.plot(x1, (9 - 2 * x1) / 4, color=COLORS["blue"], label="2x₁+4x₂=9")
    ax.annotate("parallel — no solution", xy=(3, -0.7), fontsize=8, color=COLORS["fg"])
    ax.set_title("No solution: parallel lines never meet", fontsize=10)
    ax.legend(fontsize=7, loc="upper right")

    ax = axes[2]
    ax.plot(x1, (10 - 2 * x1) / 6, color=COLORS["accent"], linewidth=3, alpha=0.6, label="2x₁+6x₂=10")
    ax.plot(x1, (5 - x1) / 3, color=COLORS["blue"], linewidth=1.5, linestyle="--", label="x₁+3x₂=5")
    ax.annotate("same line — infinitely\nmany solutions", xy=(3, -0.9), fontsize=8, color=COLORS["fg"])
    ax.set_title("Infinitely many solutions: the same line twice", fontsize=10)
    ax.legend(fontsize=7, loc="upper right")

    for ax in axes:
        ax.set_xlabel("x₁", fontsize=9)
        ax.set_ylabel("x₂", fontsize=9)
        ax.set_ylim(-1, 6)
        ax.tick_params(labelsize=8)
    fig.tight_layout()
    save(fig, f"{MOD}/04-lines-unique-none-infinite")


# ---------------------------------------------------------------------------
# 05: determinant as area scaling — non-singular vs singular
# ---------------------------------------------------------------------------
def diagram_05():
    square = np.array([[0, 0], [1, 0], [1, 1], [0, 1]])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.6))

    A = np.array([[4, 2], [3, 5]])
    transformed = square @ A.T
    ax1.add_patch(Polygon(square, closed=True, fill=False, edgecolor=COLORS["muted"], linestyle="--", linewidth=1.2))
    ax1.add_patch(Polygon(transformed, closed=True, facecolor=COLORS["accent"], alpha=0.35,
                           edgecolor=COLORS["accent"], linewidth=2))
    ax1.set_xlim(-1, 7)
    ax1.set_ylim(-1, 9)
    ax1.set_title("det(A)=14: area scales,\nshape survives", fontsize=9)
    ax1.annotate("area = 14", xy=(3, 4), fontsize=8, color=COLORS["fg"])

    B = np.array([[2, 4], [1, 2]])
    seg = square @ B.T  # all points collinear since det(B)=0
    ax2.add_patch(Polygon(square, closed=True, fill=False, edgecolor=COLORS["muted"], linestyle="--", linewidth=1.2))
    ax2.plot(seg[:, 0], seg[:, 1], color=COLORS["blue"], linewidth=3, marker="o", markersize=4)
    ax2.set_xlim(-1, 7)
    ax2.set_ylim(-1, 4)
    ax2.set_title("det(B)=0: collapses to\na line — no area", fontsize=9)
    ax2.annotate("area = 0\n(singular)", xy=(3, 1.5), fontsize=8, color=COLORS["fg"])

    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axhline(0, color=COLORS["grid"], linewidth=0.6)
        ax.axvline(0, color=COLORS["grid"], linewidth=0.6)
        ax.tick_params(labelsize=7)
    fig.suptitle("The determinant measures how much area survives", fontsize=10, color=COLORS["fg"])
    fig.tight_layout(rect=[0, 0, 1, 0.90])
    save(fig, f"{MOD}/05-determinant-area-scaling")


# ---------------------------------------------------------------------------
# 06: eigenvectors keep their direction; other vectors don't
# ---------------------------------------------------------------------------
def diagram_06():
    A = np.array([[4, 1], [1, 4]])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.4))

    for v, color, lbl in [(np.array([1, 1]), COLORS["accent"], "λ=5"), (np.array([1, -1]), COLORS["blue"], "λ=3")]:
        Av = A @ v
        ax1.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=color, lw=1.3, linestyle="--"))
        ax1.annotate("", xy=Av, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=color, lw=2.2))
        ax1.annotate(lbl, xy=Av, xytext=(Av[0] * 1.05, Av[1] * 1.05), fontsize=8, color=color)
    ax1.set_title("Eigenvectors: A only\nscales them", fontsize=9)

    u = np.array([1, 0])
    Au = A @ u
    ax2.annotate("", xy=u, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=1.3, linestyle="--"))
    ax2.annotate("", xy=Au, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=COLORS["muted"], lw=2.2))
    ax2.annotate("u", xy=u, xytext=(u[0] + 0.2, u[1] - 0.5), fontsize=8, color=COLORS["muted"])
    ax2.annotate("Au — a new direction", xy=Au, xytext=(Au[0] - 3.8, Au[1] + 0.3), fontsize=8, color=COLORS["fg"],
                 arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax2.set_title("A generic vector:\nrotated AND scaled", fontsize=9)

    for ax in (ax1, ax2):
        ax.set_xlim(-6, 6)
        ax.set_ylim(-6, 6)
        ax.set_aspect("equal")
        ax.axhline(0, color=COLORS["grid"], linewidth=0.6)
        ax.axvline(0, color=COLORS["grid"], linewidth=0.6)
        ax.tick_params(labelsize=7)
    fig.tight_layout()
    save(fig, f"{MOD}/06-eigenvectors-unchanged-direction")


# ---------------------------------------------------------------------------
# 07a: PCA finds the axis of maximum variance in a scatter of points
# ---------------------------------------------------------------------------
def diagram_07a():
    Sigma = np.array([[3, 2], [2, 3]])
    rng = np.random.default_rng(7)
    pts = rng.multivariate_normal([0, 0], Sigma, size=250)

    v1 = np.array([1, 1]) / np.sqrt(2)
    v2 = np.array([1, -1]) / np.sqrt(2)
    lam1, lam2 = 5, 1

    fig, ax = plt.subplots()
    ax.scatter(pts[:, 0], pts[:, 1], s=8, color=COLORS["muted"], alpha=0.5, linewidths=0)
    ax.annotate("", xy=np.sqrt(lam1) * 1.8 * v1, xytext=(0, 0),
                arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=2.5))
    ax.annotate("", xy=np.sqrt(lam2) * 1.8 * v2, xytext=(0, 0),
                arrowprops=dict(arrowstyle="->", color=COLORS["blue"], lw=2.5))
    ax.annotate("PC1 (83% of variance)", xy=np.sqrt(lam1) * 1.8 * v1, xytext=(0.3, 4.5),
                fontsize=8, color=COLORS["accent"])
    ax.annotate("PC2 (17%)", xy=np.sqrt(lam2) * 1.8 * v2, xytext=(1.8, -2.6),
                fontsize=8, color=COLORS["blue"])
    ax.set_aspect("equal")
    ax.set_ylim(-5, 5.2)
    ax.set_xlabel("Asset 1 return")
    ax.set_ylabel("Asset 2 return")
    ax.set_title("PC1 points along the axis of maximum spread")
    save(fig, f"{MOD}/07-pca-scatter-max-variance")


# ---------------------------------------------------------------------------
# 07b: cumulative variance explained (scree-style)
# ---------------------------------------------------------------------------
def diagram_07b():
    eigs = np.array([12, 5, 2, 0.5, 0.3, 0.2])
    frac = 100 * eigs / eigs.sum()
    cum = np.cumsum(frac)
    labels = [f"PC{i+1}" for i in range(len(eigs))]

    fig, ax = plt.subplots()
    ax.bar(labels, frac, color=COLORS["accent"], label="Individual")
    ax.plot(labels, cum, color=COLORS["blue"], marker="o", markersize=4, label="Cumulative")
    ax.axhline(90, color=COLORS["muted"], linestyle="--", linewidth=1)
    ax.annotate("90% threshold\n(3 components needed)", xy=(2, 95), xytext=(2.3, 55),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_ylabel("% of total variance")
    ax.set_title("Cumulative variance explained by component")
    ax.legend(fontsize=8, loc="center right")
    save(fig, f"{MOD}/07-cumulative-variance-explained")


# ---------------------------------------------------------------------------
# 08a: portfolio variance as a quadratic-form contour (ellipse)
# ---------------------------------------------------------------------------
def diagram_08a():
    Sigma = np.array([[4, 1], [1, 9]])
    w1 = np.linspace(-0.4, 1.3, 200)
    w2 = np.linspace(-0.4, 1.1, 200)
    W1, W2 = np.meshgrid(w1, w2)
    Z = Sigma[0, 0] * W1**2 + 2 * Sigma[0, 1] * W1 * W2 + Sigma[1, 1] * W2**2

    fig, ax = plt.subplots()
    cs = ax.contour(W1, W2, Z, levels=[0.5, 1.5, 3.36, 6, 9], colors=COLORS["accent"], linewidths=1.2)
    ax.clabel(cs, inline=True, fontsize=7, fmt=lambda v: f"{v:g}")
    ax.plot(0.6, 0.4, "o", color=COLORS["fg"], markersize=6)
    ax.annotate("w=(0.6, 0.4)\nσ²ₚ = 3.36", xy=(0.6, 0.4), xytext=(0.75, -0.25),
                fontsize=8, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("w₁")
    ax.set_ylabel("w₂")
    ax.set_title("Portfolio variance wᵀΣw traces out ellipses")
    save(fig, f"{MOD}/08-portfolio-variance-contour")


# ---------------------------------------------------------------------------
# 08b: PSD check — scan the eigenvalues for a negative one
# ---------------------------------------------------------------------------
def diagram_08b():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.4))

    valid = np.linalg.eigvalsh(np.array([[4, 1], [1, 9]]))[::-1]
    ax1.bar(["λ₁", "λ₂"], valid, color=COLORS["accent"])
    ax1.axhline(0, color=COLORS["grid"], linewidth=1)
    ax1.set_title("Valid Σ:\nall eigenvalues ≥ 0", fontsize=9)
    ax1.tick_params(labelsize=8)

    invalid = np.array([5, -1])
    colors = [COLORS["accent"], COLORS["red"]]
    ax2.bar(["λ₁", "λ₂"], invalid, color=colors)
    ax2.axhline(0, color=COLORS["grid"], linewidth=1)
    ax2.set_title("Invalid Σ:\nnegative eigenvalue", fontsize=9)
    ax2.annotate("impossible\nvariance", xy=(1, -1), xytext=(0.3, -3),
                 fontsize=8, color=COLORS["red"], arrowprops=dict(arrowstyle="->", color=COLORS["red"], lw=0.8))
    ax2.tick_params(labelsize=8)

    fig.suptitle("Sanity-check a covariance matrix: scan its eigenvalues", fontsize=10, color=COLORS["fg"])
    fig.tight_layout(rect=[0, 0, 1, 0.88])
    save(fig, f"{MOD}/08-psd-vs-not-eigenvalues")


if __name__ == "__main__":
    diagram_01a()
    diagram_01b()
    diagram_02a()
    diagram_02b()
    diagram_03()
    diagram_04()
    diagram_05()
    diagram_06()
    diagram_07a()
    diagram_07b()
    diagram_08a()
    diagram_08b()
