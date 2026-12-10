"""t03: Order value by customer segment (log-scale strip plot with median and IQR).

Run from the job folder:
    uv run --with pandas --with matplotlib python out/t03.py
"""

import logging
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)  # silence fallback-font noise

# ---- House style (same block in every chart script) -------------------------
def oklch(L: float, C: float, h: float) -> str:
    """OKLCH -> sRGB hex, clipped to gamut."""
    a, b = C * np.cos(np.radians(h)), C * np.sin(np.radians(h))
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_**3, m_**3, s_**3
    lin = np.array([
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    ])
    srgb = np.where(lin <= 0.0031308, 12.92 * lin, 1.055 * np.abs(lin) ** (1 / 2.4) - 0.055)
    return "#" + "".join(f"{round(v * 255):02x}" for v in np.clip(srgb, 0, 1))


INK = oklch(0.25, 0.012, 265)
TEXT2 = oklch(0.47, 0.012, 265)
TEXT3 = oklch(0.60, 0.010, 265)
GRID = oklch(0.93, 0.004, 265)
RULE = oklch(0.72, 0.008, 265)
MUTED = oklch(0.85, 0.008, 265)
BLUE = oklch(0.50, 0.135, 258)
ORANGE = oklch(0.66, 0.155, 45)
ORANGE_TEXT = oklch(0.54, 0.150, 40)

plt.rcParams.update({
    "font.family": ["Avenir Next", "Helvetica Neue", "Arial", "DejaVu Sans"],
    "font.size": 9,
    "text.color": INK,
    "axes.edgecolor": RULE,
    "axes.labelcolor": TEXT2,
    "axes.linewidth": 0.8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.color": RULE,
    "ytick.color": RULE,
    "xtick.labelcolor": TEXT2,
    "ytick.labelcolor": TEXT2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "grid.color": GRID,
    "grid.linewidth": 0.8,
    "savefig.dpi": 200,
    "text.parse_math": False,  # "$" is currency here, never mathtext
})
LEFT = 0.04  # shared left edge for title, subtitle and footer


def frame(title: str, subtitle: str, note: str) -> plt.Figure:
    """1600 x 1000 px canvas with headline, subtitle and footnote."""
    fig = plt.figure(figsize=(8, 5), dpi=200)
    fig.text(LEFT, 0.95, title, size=14.5, weight=600, va="top")
    fig.text(LEFT, 0.878, subtitle, size=9.5, color=TEXT2, va="top", linespacing=1.15)
    fig.text(LEFT, 0.03, note, size=7.5, color=TEXT3, va="bottom", linespacing=1.1)
    return fig
# -----------------------------------------------------------------------------



df = pd.read_csv(ROOT / "data" / "t03_order_values.csv")
SEGMENTS = ["Consumer", "SMB", "Enterprise"]  # top to bottom, smallest to largest orders
stats = df.groupby("segment").order_value_usd.describe(percentiles=[0.25, 0.5, 0.75]).loc[SEGMENTS]
med = stats["50%"]


def usd(v: float) -> str:
    return f"${v:,.0f}"


fig = frame(
    f"Enterprise orders run {med.Enterprise / med.SMB:.0f}× larger than SMB, and SMB "
    f"{med.SMB / med.Consumer:.0f}× larger than Consumer",
    "Order value by customer segment, log scale. Each dot is one order; the shaded band holds\n"
    "the middle 50% of orders and the dark line marks the median.",
    "Means are higher than medians because of long tails of large orders: "
    + ", ".join(f"{s} {usd(stats.loc[s, 'mean'])}" for s in SEGMENTS)
    + ".\nData: t03_order_values.csv",
)
ax = fig.add_axes([0.2, 0.165, 0.76, 0.585])
label_x = (LEFT - 0.2) / 0.76  # axes fraction that lands on the shared left edge

rng = np.random.default_rng(7)  # fixed seed: jitter is cosmetic and should be reproducible
BAND = oklch(0.93, 0.025, 258)
for i, seg in enumerate(SEGMENTS):
    y = len(SEGMENTS) - 1 - i
    values = df.loc[df.segment == seg, "order_value_usd"].to_numpy()
    q1, q2, q3 = stats.loc[seg, ["25%", "50%", "75%"]]
    ax.fill_between([q1, q3], y - 0.36, y + 0.36, color=BAND, lw=0, zorder=1)
    ax.scatter(values, y + rng.uniform(-0.3, 0.3, len(values)), s=5, color=BLUE, alpha=0.32,
               lw=0, zorder=2)
    ax.plot([q2, q2], [y - 0.42, y + 0.42], color=INK, lw=2, solid_capstyle="butt", zorder=3)
    ax.text(q2, y + 0.47, f"Median {usd(q2)}", ha="center", va="bottom", size=8.5, weight=600)

    # Row label (aligned with the title's left edge): segment name over its order count.
    ax.text(label_x, y + 0.07, seg, transform=ax.get_yaxis_transform(), ha="left", va="bottom",
            size=10, weight=600)
    ax.text(label_x, y - 0.03, f"{len(values):,} orders", transform=ax.get_yaxis_transform(),
            ha="left", va="top", size=8.5, color=TEXT3)

ax.set_xscale("log")
ax.set_xlim(3, 15_000)
ticks = [5, 10, 20, 50, 100, 200, 500, 1_000, 2_000, 5_000, 10_000]
ax.set_xticks(ticks, [f"${t / 1000:.0f}k" if t >= 1000 else f"${t}" for t in ticks])
ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
ax.grid(axis="x")
ax.set_axisbelow(True)
ax.tick_params(axis="x", length=0, pad=6)
ax.set_yticks([])
ax.set_ylim(-0.55, len(SEGMENTS) - 0.3)
ax.spines[["left"]].set_visible(False)

fig.savefig(ROOT / "out" / "t03.png", facecolor="white")
