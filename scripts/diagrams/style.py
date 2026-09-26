"""Shared dark theme for lesson charts. Usage:
    from style import plt, COLORS, save
    fig, ax = plt.subplots()
    ...
    save(fig, "stage-2/options-greeks-and-volatility/call-payoff")
"""
from pathlib import Path
import matplotlib

matplotlib.use("svg")
import matplotlib.pyplot as plt  # noqa: E402

# Site tokens (src/app/globals.css). Orange/blue is the series pair (CVD-safe);
# red is reserved for losses/danger, never "series 3".
COLORS = {
    "bg": "#131313",
    "fg": "#e8e8e6",
    "muted": "#8a8a85",
    "grid": "#262626",
    "accent": "#f0a03c",
    "blue": "#4ea1d3",
    "red": "#d9534f",
}

plt.rcParams.update({
    "figure.figsize": (6.4, 3.6),
    "figure.facecolor": COLORS["bg"],
    "axes.facecolor": COLORS["bg"],
    "axes.edgecolor": COLORS["grid"],
    "axes.labelcolor": COLORS["fg"],
    "axes.titlecolor": COLORS["fg"],
    "axes.grid": True,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.prop_cycle": matplotlib.cycler(color=[COLORS["accent"], COLORS["blue"], COLORS["muted"]]),
    "grid.color": COLORS["grid"],
    "grid.linewidth": 0.8,
    "xtick.color": COLORS["muted"],
    "ytick.color": COLORS["muted"],
    "text.color": COLORS["fg"],
    "legend.frameon": False,
    "lines.linewidth": 2,
    "font.size": 10,
    "font.family": "sans-serif",
    "svg.fonttype": "none",  # keep text as text: smaller files, crisp
})

ROOT = Path(__file__).resolve().parents[2] / "public" / "diagrams"
PREVIEW = Path(__file__).resolve().parent / ".preview"  # gitignored PNGs to eyeball


def save(fig, name: str):
    path = ROOT / f"{name}.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, bbox_inches="tight", pad_inches=0.15, metadata={"Date": None})
    preview = PREVIEW / f"{name}.png"
    preview.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(preview, bbox_inches="tight", pad_inches=0.15, dpi=80)
    plt.close(fig)
    print("wrote", path.relative_to(ROOT.parent.parent))
