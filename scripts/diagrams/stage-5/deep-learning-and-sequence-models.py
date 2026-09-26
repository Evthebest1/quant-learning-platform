import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle, Patch
from matplotlib.colors import LinearSegmentedColormap

MOD = "stage-5/deep-learning-and-sequence-models"


def box(ax, x, y, w, h, text, fc=None, fontsize=10, ec=None, color=None):
    fc = fc or COLORS["grid"]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                                linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=color or COLORS["fg"])


def arrow(ax, xy, xytext, color=None, lw=1.6, style="->"):
    ax.annotate("", xy=xy, xytext=xytext,
                arrowprops=dict(arrowstyle=style, color=color or COLORS["accent"], lw=lw, shrinkA=0, shrinkB=0))


def blank(ax, xlim, ylim):
    ax.axis("off"); ax.grid(False); ax.set_xlim(*xlim); ax.set_ylim(*ylim)


# ---------------------------------------------------------------------------
# Lesson 1
# ---------------------------------------------------------------------------
def diagram_01a():
    z = np.linspace(-4, 4, 400)
    fig, ax = plt.subplots()
    ax.plot(z, np.maximum(z, 0), color=COLORS["accent"], label="ReLU: max(z, 0)")
    ax.plot(z, 1 / (1 + np.exp(-z)), color=COLORS["blue"], label="sigmoid: range (0, 1)")
    ax.plot(z, np.tanh(z), color=COLORS["muted"], label="tanh: range (-1, 1)")
    ax.axhline(0, color=COLORS["grid"], linewidth=1); ax.axvline(0, color=COLORS["grid"], linewidth=1)
    ax.scatter([0], [0.5], color=COLORS["blue"], zorder=3)
    ax.annotate("σ(0) = 0.5", xy=(0, 0.5), xytext=(0.6, 0.15), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_ylim(-1.3, 3.2)
    ax.set_xlabel("Pre-activation z"); ax.set_ylabel("Output g(z)")
    ax.set_title("The three standard activations")
    ax.legend(fontsize=10, loc="upper left")
    save(fig, f"{MOD}/01-activation-functions")


def diagram_01b():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    blank(ax, (0, 10), (0, 6))
    inp = [(1.2, 4.2), (1.2, 1.6)]
    hid = [(5.0, 4.2), (5.0, 1.6)]
    out = (8.6, 2.9)
    r = 0.62
    # edges first (drawn under nodes)
    w1 = [[0.5, -0.4], [0.3, 0.2]]
    for j, (hx, hy) in enumerate(hid):
        for i, (ix, iy) in enumerate(inp):
            ax.plot([ix + r, hx - r], [iy, hy], color=COLORS["muted"], linewidth=1, zorder=1)
            t = 0.28 if i == j else 0.22
            lx, ly = ix + r + t * (hx - ix - 2 * r), iy + t * (hy - iy)
            ax.text(lx, ly + (0.28 if i == 0 else -0.28), f"{w1[j][i]:+.1f}", fontsize=10,
                    ha="center", va="center", color=COLORS["fg"])
    for j, (hx, hy) in enumerate(hid):
        ax.plot([hx + r, out[0] - r], [hy, out[1]], color=COLORS["muted"], linewidth=1, zorder=1)
    ax.text(6.75, 4.05, "+0.7", fontsize=10, ha="center"); ax.text(6.75, 1.55, "-0.5", fontsize=10, ha="center")

    for (x, y), lab in zip(inp, ["x₁ = 1.0\nmomentum", "x₂ = 2.0\nvolume"]):
        ax.add_patch(Circle((x, y), r, facecolor=COLORS["grid"], edgecolor=COLORS["muted"], zorder=2))
        ax.text(x, y, lab, ha="center", va="center", fontsize=10, zorder=3)
    ax.add_patch(Circle(hid[0], r, facecolor=COLORS["bg"], edgecolor=COLORS["muted"], linestyle="--", zorder=2))
    ax.text(*hid[0], "h₁ = 0\n(off)", ha="center", va="center", fontsize=10, color=COLORS["muted"], zorder=3)
    ax.text(hid[0][0], hid[0][1] + 0.95, "z₁ = -0.2", ha="center", fontsize=10, color=COLORS["muted"])
    ax.add_patch(Circle(hid[1], r, facecolor=COLORS["accent"], edgecolor=COLORS["accent"], zorder=2))
    ax.text(*hid[1], "h₂\n= 0.6", ha="center", va="center", fontsize=10, color=COLORS["bg"], zorder=3)
    ax.text(hid[1][0], hid[1][1] - 1.1, "z₂ = 0.6", ha="center", fontsize=10)
    ax.add_patch(Circle(out, r, facecolor=COLORS["blue"], edgecolor=COLORS["blue"], zorder=2))
    ax.text(*out, "p =\n0.438", ha="center", va="center", fontsize=10, color=COLORS["bg"], zorder=3)
    ax.text(out[0], out[1] + 0.95, "σ(-0.25)", ha="center", fontsize=10)
    for x, lab in [(1.2, "Input"), (5.0, "Hidden (ReLU)"), (8.6, "Output (sigmoid)")]:
        ax.text(x, 5.65, lab, ha="center", fontsize=10, color=COLORS["muted"])
    save(fig, f"{MOD}/01-forward-pass-network")


# ---------------------------------------------------------------------------
# Lesson 2
# ---------------------------------------------------------------------------
def diagram_02a():
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    blank(ax, (0, 10), (0, 5))
    xs = [0.1, 2.6, 5.1, 7.6]
    labels = ["z = w₁x + b₁", "h = ReLU(z)", "ŷ = w₂h + b₂", "L = (ŷ - y)²"]
    fwd = ["1.0", "1.0", "1.6", "0.36"]
    for x, lab, v in zip(xs, labels, fwd):
        box(ax, x, 2.0, 2.2, 1.0, lab)
        ax.text(x + 1.1, 3.35, v, ha="center", fontsize=11, color=COLORS["accent"])
    ax.text(0.1, 4.5, "Forward: values", fontsize=10, color=COLORS["accent"])
    ax.text(0.1, 0.1, "Backward: gradients ∂L/∂(·)", fontsize=10, color=COLORS["blue"])
    for a, b in zip(xs[:-1], xs[1:]):
        arrow(ax, (b, 2.75), (a + 2.2, 2.75), color=COLORS["accent"])
        arrow(ax, (a + 2.2, 2.25), (b, 2.25), color=COLORS["blue"])
    # backward values under boxes: dL/dz, dL/dh, dL/dyhat
    for x, g in zip(xs[:3], ["∂z: 1.8", "∂h: 1.8", "∂ŷ: 1.2"]):
        ax.text(x + 1.1, 1.45, g, ha="center", fontsize=10.5, color=COLORS["blue"])
    ax.text(xs[0] + 1.1, 0.85, "∂w₁ = 3.6, ∂b₁ = 1.8", ha="center", fontsize=9, color=COLORS["blue"])
    ax.text(xs[2] + 1.1, 0.85, "∂w₂ = 1.2, ∂b₂ = 1.2", ha="center", fontsize=9, color=COLORS["blue"])
    ax.text(xs[1] + 1.1, 0.5, "slope 1 (z > 0)", ha="center", fontsize=10, color=COLORS["muted"])
    save(fig, f"{MOD}/02-backprop-chain")


def diagram_02b():
    # Exactly Example 2 of the lesson, recording every step.
    rng = np.random.default_rng(1)
    n_tr, n_te, d = 200, 5000, 10

    def make(n):
        X = rng.standard_normal((n, d))
        y = 0.1 * X[:, 0] + rng.standard_normal(n)
        return X, y
    Xtr, ytr = make(n_tr)
    Xte, yte = make(n_te)
    H = 64
    W1 = rng.standard_normal((d, H)) * np.sqrt(2 / d); b1 = np.zeros(H)
    w2 = rng.standard_normal(H) * np.sqrt(1 / H); b2 = 0.0
    params = [W1, b1, w2, b2]
    m = [np.zeros_like(q) for q in params]; v = [np.zeros_like(q) for q in params]
    lr, beta1, beta2 = 0.01, 0.9, 0.999

    def forward(X):
        Z = X @ W1 + b1
        A = np.maximum(Z, 0)
        return Z, A, A @ w2 + b2
    steps, trs, tes = [], [], []
    for t in range(1, 2001):
        Z, A, yhat = forward(Xtr)
        g = 2 * (yhat - ytr) / n_tr
        gw2, gb2 = A.T @ g, g.sum()
        gZ = np.outer(g, w2) * (Z > 0)
        gW1, gb1 = Xtr.T @ gZ, gZ.sum(0)
        for i, gr in enumerate([gW1, gb1, gw2, gb2]):
            m[i] = beta1 * m[i] + (1 - beta1) * gr
            v[i] = beta2 * v[i] + (1 - beta2) * gr**2
            step = lr * (m[i] / (1 - beta1**t)) / (np.sqrt(v[i] / (1 - beta2**t)) + 1e-8)
            if i == 3: b2 -= step
            else: params[i] -= step
        steps.append(t)
        trs.append(np.mean((forward(Xtr)[2] - ytr) ** 2))
        tes.append(np.mean((forward(Xte)[2] - yte) ** 2))
    for t in (1, 25, 100, 500, 2000):
        print(f"  check step {t}: train {trs[t-1]:.3f} test {tes[t-1]:.3f}")
    best = int(np.argmin(tes))

    fig, ax = plt.subplots()
    ax.plot(steps, trs, color=COLORS["blue"], label="Training MSE")
    ax.plot(steps, tes, color=COLORS["accent"], label="Test MSE")
    ax.axhline(0.995, color=COLORS["muted"], linestyle="--", linewidth=1)
    ax.text(1.1, 0.87, "predict zero: 0.995", fontsize=10, color=COLORS["muted"])
    ax.scatter([steps[best]], [tes[best]], color=COLORS["accent"], zorder=3)
    ax.annotate(f"best test MSE ≈ {tes[best]:.2f}\n(step {steps[best]}), still worse\nthan predicting zero",
                xy=(steps[best], tes[best]), xytext=(80, 1.9), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xscale("log")
    ax.set_ylim(-0.05, 2.8)
    ax.set_xlabel("Training step (log scale)"); ax.set_ylabel("Mean squared error")
    ax.set_title("Training error falls to zero while test error doubles")
    ax.legend(fontsize=10, loc="lower left")
    save(fig, f"{MOD}/02-overfitting-train-vs-test")


# ---------------------------------------------------------------------------
# Lesson 3
# ---------------------------------------------------------------------------
def diagram_03a():
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    blank(ax, (0, 10), (0, 5))
    xs_in = [0.1, -0.2, 0.3]
    hs = [0.0997, -0.1490, 0.2217]
    cx = [2.3, 5.0, 7.7]
    ax.text(0.45, 2.55, "h₀ = 0", ha="center", fontsize=10.5)
    arrow(ax, (cx[0] - 0.8, 2.6), (1.05, 2.6), color=COLORS["accent"])
    for t, (x, xi, hv) in enumerate(zip(cx, xs_in, hs), start=1):
        box(ax, x - 0.8, 2.1, 1.6, 1.0, "tanh(·)", fc=COLORS["grid"])
        ax.text(x, 0.35, f"x{'₁₂₃'[t-1]} = {xi:+.1f}", ha="center", fontsize=10.5)
        arrow(ax, (x, 2.1), (x, 0.8), color=COLORS["blue"])
        ax.text(x + 0.12, 1.4, "wₓ", fontsize=10, color=COLORS["blue"])
        arrow(ax, (x, 4.3), (x, 3.1), color=COLORS["muted"])
        ax.text(x, 4.45, "ŷ" + "₁₂₃"[t-1], ha="center", fontsize=10.5, color=COLORS["muted"])
        nx = cx[t] - 0.8 if t < 3 else 9.7
        arrow(ax, (nx, 2.6), (x + 0.8, 2.6), color=COLORS["accent"])
        ax.text((x + 0.8 + nx) / 2, 2.8, f"h{'₁₂₃'[t-1]}={hv:.3f}".replace("=-", "=−"), ha="center", fontsize=10,
                color=COLORS["accent"])
        ax.text((x + 0.8 + nx) / 2 - 0.05, 2.25, "wₕ" if t < 3 else "", ha="center", fontsize=10, color=COLORS["accent"])
    ax.set_title("Unrolled RNN: the same weights (wₕ = 0.5, wₓ = 1) at every step", fontsize=10.5)
    save(fig, f"{MOD}/03-rnn-unrolled")


def diagram_03b():
    rng = np.random.default_rng(3)
    x = rng.standard_normal(60) * 0.5
    fig, ax = plt.subplots()
    for w, c in [(0.5, COLORS["accent"]), (1.0, COLORS["blue"]), (2.0, COLORS["muted"])]:
        h, grad, gs = 0.0, 1.0, []
        for t in range(60):
            h = np.tanh(w * h + x[t])
            grad *= w * (1 - h**2)
            gs.append(abs(grad))
        ax.plot(np.arange(1, 61), gs, color=c, label=f"wₕ = {w}")
        print(f"  check w={w}: T=5 {gs[4]:.2e} T=20 {gs[19]:.2e} T=60 {gs[59]:.2e}")
    ax.set_yscale("log")
    ax.axhline(0.01, color=COLORS["grid"], linewidth=1)
    ax.set_xlabel("Steps back in time T")
    ax.set_ylabel("|∂h_T / ∂h_0| (log scale)")
    ax.set_title("A tanh RNN's memory decays geometrically, whatever wₕ is")
    ax.legend(fontsize=10)
    save(fig, f"{MOD}/03-vanishing-gradient")


def diagram_03c():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    blank(ax, (0, 10), (0, 5.2))
    # cell-state highway
    ax.plot([0.3, 9.7], [4.2, 4.2], color=COLORS["accent"], linewidth=2.5)
    arrow(ax, (9.8, 4.2), (9.3, 4.2), color=COLORS["accent"], lw=2.5)
    ax.text(0.3, 4.5, "cₜ₋₁", fontsize=11, color=COLORS["accent"])
    ax.text(9.2, 4.5, "cₜ", fontsize=11, color=COLORS["accent"])
    for x, s in [(2.8, "×"), (5.3, "+")]:
        ax.add_patch(Circle((x, 4.2), 0.32, facecolor=COLORS["bg"], edgecolor=COLORS["accent"], lw=1.5, zorder=3))
        ax.text(x, 4.2, s, ha="center", va="center", fontsize=13, zorder=4)
    # gates
    box(ax, 2.1, 1.8, 1.4, 0.9, "forget\nfₜ", fc=COLORS["grid"])
    box(ax, 4.0, 1.8, 1.4, 0.9, "input\niₜ × gₜ", fc=COLORS["grid"])
    box(ax, 6.6, 1.8, 1.4, 0.9, "output\noₜ", fc=COLORS["grid"])
    arrow(ax, (2.8, 3.88), (2.8, 2.7), color=COLORS["blue"])
    arrow(ax, (5.3, 3.88), (4.9, 2.7), color=COLORS["blue"])
    # hidden output: tanh(c) * o
    ax.plot([7.9, 7.9], [4.2, 3.4], color=COLORS["muted"], linewidth=1.2)
    ax.add_patch(Circle((7.9, 3.1), 0.3, facecolor=COLORS["bg"], edgecolor=COLORS["muted"], zorder=3))
    ax.text(7.9, 3.1, "×", ha="center", va="center", fontsize=12, zorder=4)
    arrow(ax, (7.65, 2.95), (7.4, 2.7), color=COLORS["blue"])
    arrow(ax, (9.7, 3.1), (8.2, 3.1), color=COLORS["muted"])
    ax.text(8.4, 3.35, "hₜ = oₜ tanh(cₜ)", fontsize=10, color=COLORS["fg"])
    # inputs
    ax.plot([0.8, 7.3], [0.9, 0.9], color=COLORS["muted"], linewidth=1.2)
    for x in (2.8, 4.7, 7.3):
        arrow(ax, (x, 1.8), (x, 0.9), color=COLORS["muted"], lw=1.2)
    ax.text(0.3, 0.35, "[hₜ₋₁, xₜ] feed every gate (sigmoids between 0 and 1)", fontsize=10, color=COLORS["muted"])
    ax.text(3.95, 4.7, "cₜ = fₜ cₜ₋₁ + iₜ gₜ   (additive: gradient ≈ fₜ per step)", ha="center", fontsize=10)
    save(fig, f"{MOD}/03-lstm-cell")


# ---------------------------------------------------------------------------
# Lesson 4
# ---------------------------------------------------------------------------
def diagram_04a():
    x = [1.0, -2.0, 0.5, 3.0, -1.0]
    fig, axes = plt.subplots(2, 1, figsize=(6.4, 4.2))
    cases = [
        ("Causal: output at day 3 reads days 1, 2, 3 → 1.25", {1: 0.2, 2: 0.3, 3: 0.5}, False),
        ("Centred \"same\" padding: day 3 reads day 4, tomorrow", {2: 0.2, 3: 0.3, 4: 0.5}, True),
    ]
    for ax, (title, win, leak) in zip(axes, cases):
        blank(ax, (-0.3, 10), (0, 2.6))
        for d, v in enumerate(x):
            px = 0.2 + d * 1.9
            used = d in win
            fut = d > 3
            ec = COLORS["red"] if (fut and used) else (COLORS["accent"] if used else COLORS["muted"])
            box(ax, px, 0.9, 1.5, 0.8, f"day {d}\n{v:+.1f}", fc=COLORS["grid"] if used else COLORS["bg"], ec=ec)
            if used:
                ax.text(px + 0.75, 0.45, f"× {win[d]}", ha="center", fontsize=10,
                        color=COLORS["red"] if fut else COLORS["accent"])
        # marker on day 3 (the output time)
        ax.text(0.2 + 3 * 1.9 + 0.75, 1.95, "output t = 3", ha="center", fontsize=10, color=COLORS["fg"])
        ax.set_title(title, fontsize=10.5, color=COLORS["red"] if leak else COLORS["fg"])
    fig.tight_layout()
    save(fig, f"{MOD}/04-causal-vs-same-padding")


def diagram_04b():
    T = 16
    fig, axes = plt.subplots(2, 1, figsize=(6.4, 4.8))
    for ax, dil, title in [
        (axes[0], [1, 1, 1, 1], "No dilation (k = 2, 4 layers): sees 5 days"),
        (axes[1], [1, 2, 4, 8], "Dilations 1, 2, 4, 8 (k = 2, 4 layers): sees 16 days"),
    ]:
        blank(ax, (-0.8, T), (-0.6, 4.6))
        # which nodes feed the last output: walk down from top
        active = {4: {T - 1}}
        for layer in range(4, 0, -1):
            d = dil[layer - 1]
            active[layer - 1] = set()
            for t in active[layer]:
                for s in (t, t - d):
                    if s >= 0:
                        active[layer - 1].add(s)
                        ax.plot([s, t], [layer - 1, layer], color=COLORS["accent"], linewidth=1, zorder=1)
        for layer in range(5):
            for t in range(T):
                on = t in active[layer]
                ax.scatter([t], [layer], s=28 if on else 12, zorder=2,
                           color=COLORS["accent"] if on else COLORS["grid"])
        ax.text(-0.8, -0.05, "input", fontsize=10, color=COLORS["muted"], ha="right", va="center")
        ax.text(-0.8, 4, "output", fontsize=10, color=COLORS["muted"], ha="right", va="center")
        ax.set_title(title, fontsize=10.5)
    fig.tight_layout()
    save(fig, f"{MOD}/04-dilated-receptive-field")


# ---------------------------------------------------------------------------
# Lesson 5
# ---------------------------------------------------------------------------
def diagram_05a():
    K = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
    V = np.array([[1.0, 0.0], [0.0, 2.0], [3.0, 1.0]])
    q = np.array([1.0, 0.0])
    s = K @ q / np.sqrt(2)
    a = np.exp(s) / np.exp(s).sum()
    out = a @ V
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    blank(ax, (0, 10), (0, 5.2))
    ax.text(1.2, 4.85, "key / value", ha="center", fontsize=10, color=COLORS["muted"])
    ax.text(4.0, 4.85, "score q·k/√2", ha="center", fontsize=10, color=COLORS["muted"])
    ax.text(6.0, 4.85, "weight", ha="center", fontsize=10, color=COLORS["muted"])
    ys = [3.7, 2.35, 1.0]
    for i, y in enumerate(ys):
        box(ax, 0.1, y - 0.45, 2.2, 0.9, f"k=({K[i,0]:.0f},{K[i,1]:.0f})\nv=({V[i,0]:.0f},{V[i,1]:.0f})")
        ax.text(4.0, y, f"{s[i]:.2f}", ha="center", va="center", fontsize=11)
        arrow(ax, (3.5, y), (2.4, y), color=COLORS["muted"], lw=1.2)
        arrow(ax, (5.4, y), (4.5, y), color=COLORS["muted"], lw=1.2)
        ax.text(6.0, y, f"{a[i]:.2f}", ha="center", va="center", fontsize=11, color=COLORS["accent"])
        ax.annotate("", xy=(7.6, 2.35), xytext=(6.5, y),
                    arrowprops=dict(arrowstyle="->", color=COLORS["accent"], lw=1 + 8 * a[i] ** 2 * 2))
    box(ax, 7.7, 1.75, 2.2, 1.2, f"output\n({out[0]:.2f}, {out[1]:.2f})", fc=COLORS["accent"], color=COLORS["bg"])
    ax.text(0.1, 0.05, "Query q = (1, 0), day 3.   Softmax turns scores into weights that sum to 1.",
            fontsize=10, color=COLORS["muted"])
    save(fig, f"{MOD}/05-attention-weighted-average")


def diagram_05b():
    Q = np.array([[0.0, 1.0], [1.0, 1.0], [1.0, 0.0]])
    K = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
    S = Q @ K.T / np.sqrt(2)
    cmap = LinearSegmentedColormap.from_list("acc", [COLORS["bg"], COLORS["accent"]])
    fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.4))
    for ax, causal, title in [(axes[0], False, "No mask"), (axes[1], True, "Causal mask")]:
        Sm = np.where(np.triu(np.ones_like(S), k=1) == 1, -np.inf, S) if causal else S
        A = np.exp(Sm - Sm.max(axis=1, keepdims=True)); A /= A.sum(axis=1, keepdims=True)
        ax.imshow(A, cmap=cmap, vmin=0, vmax=1)
        ax.grid(False)
        for i in range(3):
            for j in range(3):
                if causal and j > i:
                    ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=COLORS["grid"], hatch="//",
                                           edgecolor=COLORS["muted"], linewidth=0))
                    ax.text(j, i, "0", ha="center", va="center", fontsize=11, color=COLORS["muted"])
                else:
                    ax.text(j, i, f"{A[i, j]:.2f}", ha="center", va="center", fontsize=11,
                            color=COLORS["bg"] if A[i, j] > 0.55 else COLORS["fg"])
                if not causal and j > i:
                    ax.add_patch(Rectangle((j - 0.48, i - 0.48), 0.96, 0.96, fill=False,
                                           edgecolor=COLORS["red"], linewidth=1.5))
        ax.set_xticks(range(3)); ax.set_yticks(range(3))
        ax.set_xticklabels(["day 1", "day 2", "day 3"]); ax.set_yticklabels(["day 1", "day 2", "day 3"])
        ax.set_xlabel("attends to (key)"); ax.tick_params(length=0)
        for sp in ax.spines.values(): sp.set_visible(False)
        ax.set_title(title, fontsize=10.5)
    axes[0].set_ylabel("query day")
    fig.text(0.5, 0.01, "Red boxes: weight on future days, which the causal mask sets to 0",
             ha="center", fontsize=10, color=COLORS["muted"])
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    save(fig, f"{MOD}/05-attention-matrix-mask")


# ---------------------------------------------------------------------------
# Lesson 6
# ---------------------------------------------------------------------------
def diagram_06a():
    rng = np.random.default_rng(0)
    r = 0.01 * rng.standard_normal(1000)
    price = 100 * np.exp(np.cumsum(r))
    actual = price[1:]; naive = price[:-1]
    days = np.arange(1, 1000)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.4))
    ax1.plot(days, actual, color=COLORS["blue"], linewidth=1.2, label="actual")
    ax1.plot(days, naive, color=COLORS["accent"], linewidth=1.0, label="forecast")
    ax1.set_title("All 1,000 days: R² = 0.993", fontsize=10.5)
    ax1.set_xlabel("Day"); ax1.set_ylabel("Price")
    ax1.axvspan(600, 630, color=COLORS["grid"], alpha=0.9)
    ax1.legend(fontsize=10, loc="upper left")
    sl = slice(599, 630)
    ax2.plot(days[sl], actual[sl], color=COLORS["blue"], marker="o", markersize=3.5, linewidth=1.4)
    ax2.plot(days[sl], naive[sl], color=COLORS["accent"], marker="o", markersize=3.5, linewidth=1.4)
    ax2.set_title("Zoom (days 600-630): one day late", fontsize=10.5)
    ax2.set_xlabel("Day")
    fig.tight_layout()
    save(fig, f"{MOD}/06-persistence-trap")


def diagram_06b():
    M = np.arange(1, 31)
    fig, ax = plt.subplots()
    for rho, c in [(0.3, COLORS["accent"]), (0.1, COLORS["blue"])]:
        ax.plot(M, rho + (1 - rho) / M, color=c, marker="o", markersize=3, label=f"ρ = {rho}")
        ax.axhline(rho, color=c, linestyle="--", linewidth=1)
    ax.annotate("M = 10, ρ = 0.3: 0.37", xy=(10, 0.37), xytext=(13, 0.62), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.text(30, 0.315, "floor = ρ", ha="right", va="bottom", fontsize=10, color=COLORS["accent"])
    ax.set_ylim(0, 1.05)
    ax.set_xlabel("Number of models averaged, M")
    ax.set_ylabel("Error variance of the average")
    ax.set_title("Averaging removes the private part; the shared part stays")
    ax.legend(fontsize=10)
    save(fig, f"{MOD}/06-ensemble-variance")


def diagram_06c():
    fig, axes = plt.subplots(2, 1, figsize=(6.4, 3.8))
    n = 40
    rng = np.random.default_rng(2)
    shuffled = rng.random(n) < 0.8
    shuffled[20] = False  # the highlighted test day
    chrono = np.array([i < 30 for i in range(n)])
    for ax, lab, is_tr, title in [
        (axes[0], "shuffled", shuffled, "Shuffled split: test day t sits among its training neighbours"),
        (axes[1], "chrono", chrono, "Chronological split with a gap: no overlap"),
    ]:
        blank(ax, (-0.5, n), (-1.3, 1.6))
        for i in range(n):
            if lab == "chrono" and 30 <= i < 34:
                fc = COLORS["bg"]; ec = COLORS["muted"]
            else:
                fc = COLORS["blue"] if is_tr[i] else COLORS["accent"]; ec = fc
            ax.add_patch(Rectangle((i, 0), 0.85, 0.85, facecolor=fc, edgecolor=ec, linewidth=0.8))
        if lab == "shuffled":
            ax.annotate("", xy=(20.4, 0.95), xytext=(20.4, 1.5),
                        arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=1))
            ax.text(21, 1.25, "test day t", fontsize=10)
            ax.plot([21, 29.8], [-0.35, -0.35], color=COLORS["accent"], lw=3)
            ax.plot([22, 30.8], [-0.8, -0.8], color=COLORS["blue"], lw=3)
            ax.text(10.5, -0.62, "labels of t and t+1:\n19 of 20 days shared", fontsize=10, ha="left", va="center")
        else:
            ax.text(32, -0.55, "gap", ha="center", fontsize=10, color=COLORS["muted"])
            ax.text(15, -0.55, "train", ha="center", fontsize=10, color=COLORS["blue"])
            ax.text(37, -0.55, "test", ha="center", fontsize=10, color=COLORS["accent"])
        ax.set_title(title, fontsize=10.5)
    fig.legend(handles=[Patch(color=COLORS["blue"], label="train"), Patch(color=COLORS["accent"], label="test")],
               fontsize=10, loc="lower center", ncol=2)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    save(fig, f"{MOD}/06-shuffled-vs-chronological-split")


# ---------------------------------------------------------------------------
# Lesson 7
# ---------------------------------------------------------------------------
def diagram_07a():
    emb = {"beat": (0.9, 0.1), "exceeded": (0.8, 0.2), "missed": (-0.8, 0.1),
           "revenue": (0.0, 0.9), "guidance": (0.1, 0.7)}
    col = {"beat": COLORS["accent"], "exceeded": COLORS["accent"], "missed": COLORS["blue"],
           "revenue": COLORS["muted"], "guidance": COLORS["muted"]}
    off = {"beat": (0.03, -0.1), "exceeded": (0.03, 0.04), "missed": (-0.05, 0.05),
           "revenue": (0.03, 0.03), "guidance": (0.03, -0.08)}
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    for w, (a, b) in emb.items():
        ax.annotate("", xy=(a, b), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=col[w], lw=1.8))
        ax.text(a + off[w][0], b + off[w][1], w, fontsize=10.5, color=col[w],
                ha="right" if a < 0 else "left")
    ax.axhline(0, color=COLORS["grid"]); ax.axvline(0, color=COLORS["grid"])
    ax.text(0.45, 0.42, "cos(beat, exceeded) = +0.99", fontsize=10)
    ax.text(-1.1, 0.42, "cos(beat, missed) = −0.87", fontsize=10)
    ax.set_xlim(-1.15, 1.25); ax.set_ylim(-0.2, 1.05)
    ax.set_aspect("equal")
    ax.set_xlabel("coordinate 1: good vs bad outcome")
    ax.set_ylabel("coordinate 2:\nrevenue / guidance")
    ax.set_title("Toy embeddings (first two coordinates)")
    save(fig, f"{MOD}/07-word-embeddings")


def diagram_07b():
    ev = [("A", 9 + 10 / 60, 0.8), ("A", 13 + 20 / 60, 0.4), ("B", 11 + 5 / 60, 0.1),
          ("C", 8.5, -0.2), ("D", 14 + 55 / 60, -0.5), ("C", 16 + 10 / 60, -0.9)]
    rows = {"A": 3, "B": 2, "C": 1, "D": 0}
    fig, ax = plt.subplots()
    ax.axvspan(7.5, 15.75, color=COLORS["grid"], alpha=0.6)
    ax.axvline(15.75, color=COLORS["accent"], linewidth=1.5)
    ax.text(15.68, 3.65, "15:45 cutoff", ha="right", fontsize=10, color=COLORS["accent"])
    ax.axvline(16, color=COLORS["muted"], linewidth=1, linestyle=":")
    ax.text(16.08, 3.65, "16:00\nclose", fontsize=10, color=COLORS["muted"], va="center")
    for s, t, v in ev:
        late = t > 15.75
        c = COLORS["red"] if late else (COLORS["accent"] if v > 0 else COLORS["blue"])
        ax.scatter([t], [rows[s]], color=c, s=50, zorder=3, marker="X" if late else "o")
        ax.text(t, rows[s] + 0.22, f"{v:+.1f}", ha="center", fontsize=10, color=c)
    ax.text(16.25, 0.55, "tomorrow's\nwindow", fontsize=10, color=COLORS["red"])
    ax.set_yticks(list(rows.values())); ax.set_yticklabels([f"Stock {k}" for k in rows])
    ax.set_xticks([8, 10, 12, 14, 16]); ax.set_xticklabels(["08:00", "10:00", "12:00", "14:00", "16:00"])
    ax.set_xlim(7.5, 17.6); ax.set_ylim(-0.5, 4.0)
    ax.set_xlabel("Day t (shaded: today's window, from 15:45 yesterday)")
    ax.set_title("Only headlines before the cutoff enter today's signal")
    ax.grid(axis="y", visible=False)
    save(fig, f"{MOD}/07-news-timestamp-window")


# ---------------------------------------------------------------------------
# Lesson 8
# ---------------------------------------------------------------------------
def diagram_08a():
    bid_px = [100.00, 99.99, 99.98]; bid_sz = [500, 800, 1200]
    ask_px = [100.01, 100.02, 100.03]; ask_sz = [200, 600, 900]
    mid, micro = 100.005, (100.01 * 500 + 100.00 * 200) / 700
    fig, ax = plt.subplots()
    ax.bar(bid_px, bid_sz, width=0.0065, color=COLORS["blue"], label="bids")
    ax.bar(ask_px, ask_sz, width=0.0065, color=COLORS["accent"], label="asks")
    ax.axvline(mid, color=COLORS["muted"], linestyle="--", linewidth=1)
    ax.axvline(micro, color=COLORS["fg"], linewidth=1.2)
    ax.text(mid - 0.0005, 1150, "mid\n100.005", ha="right", fontsize=10, color=COLORS["muted"])
    ax.text(micro + 0.0005, 1150, "microprice\n100.00714", ha="left", fontsize=10)
    for p, s in zip(bid_px[:1] + ask_px[:1], bid_sz[:1] + ask_sz[:1]):
        ax.text(p, s + 30, f"{s}", ha="center", fontsize=10)
    ax.set_xticks(bid_px[::-1] + ask_px)
    ax.set_xticklabels([f"{p:.2f}" for p in bid_px[::-1] + ask_px])
    ax.set_ylim(0, 1400)
    ax.set_xlabel("Price"); ax.set_ylabel("Shares")
    ax.set_title("Thick bid (500) vs thin ask (200): the microprice leans up, I = 0.43", fontsize=10.5)
    ax.legend(fontsize=10, loc="upper right")
    save(fig, f"{MOD}/08-book-imbalance-microprice")


def diagram_08b():
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    blank(ax, (0, 10), (0, 3))
    steps = [("Raw book\n100 × 40", COLORS["bg"]), ("Conv\nacross\nlevels", COLORS["grid"]),
             ("Conv\nacross\ntime", COLORS["grid"]), ("LSTM\nmemory", COLORS["grid"]),
             ("Softmax\nup / flat\n/ down", COLORS["bg"])]
    w, gap = 1.6, 0.45
    for i, (t, fc) in enumerate(steps):
        x = 0.05 + i * (w + gap)
        box(ax, x, 0.75, w, 1.5, t, fc=fc)
        if i:
            arrow(ax, (x, 1.5), (x - gap, 1.5))
    ax.text(0.05 + 1 * (w + gap) + w / 2, 0.3, "Lesson 4", ha="center", fontsize=10, color=COLORS["muted"])
    ax.text(0.05 + 2 * (w + gap) + w / 2, 0.3, "Lesson 4", ha="center", fontsize=10, color=COLORS["muted"])
    ax.text(0.05 + 3 * (w + gap) + w / 2, 0.3, "Lesson 3", ha="center", fontsize=10, color=COLORS["muted"])
    ax.set_title("DeepLOB: the module's building blocks in one model", fontsize=10.5)
    save(fig, f"{MOD}/08-deeplob-pipeline")


def diagram_08c():
    p = np.linspace(0.5, 1.0, 100)
    fig, ax = plt.subplots()
    ax.axhspan(-1.1, 0, color=COLORS["red"], alpha=0.08)
    for d, c in [(0.5, COLORS["accent"]), (2.0, COLORS["blue"])]:
        ax.plot(p, (2 * p - 1) * d - 1.0, color=c, label=f"move Δ = {d} ticks")
    ax.axhline(0, color=COLORS["muted"], linewidth=1)
    ax.scatter([0.649, 0.783], [-0.851, -0.717], color=COLORS["red"], zorder=3)
    ax.annotate("Example 3: 65% and 78% hit rates,\nboth lose 0.7-0.85 ticks", xy=(0.783, -0.717),
                xytext=(0.62, -0.35), fontsize=10, arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.scatter([0.75], [0], color=COLORS["blue"], zorder=3)
    ax.annotate("break-even 75%", xy=(0.75, 0), xytext=(0.78, 0.45), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_ylim(-1.05, 1.1); ax.set_xlim(0.5, 1.0)
    ax.set_xlabel("Hit rate p"); ax.set_ylabel("Profit per trade (ticks)")
    ax.set_title("Taker profit (2p - 1)Δ - c with a 1-tick spread c")
    ax.legend(fontsize=10, loc="upper left")
    save(fig, f"{MOD}/08-profit-vs-hit-rate")


if __name__ == "__main__":
    diagram_01a(); diagram_01b()
    diagram_02a(); diagram_02b()
    diagram_03a(); diagram_03b(); diagram_03c()
    diagram_04a(); diagram_04b()
    diagram_05a(); diagram_05b()
    diagram_06a(); diagram_06b(); diagram_06c()
    diagram_07a(); diagram_07b()
    diagram_08a(); diagram_08b(); diagram_08c()
