"""t01: Refund rate by product category (ranked bars with 95% intervals).

Run from the job folder:
    uv run --with pandas --with matplotlib python out/t01.py
"""

import logging
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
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


df = pd.read_csv(ROOT / "data" / "t01_refund_rates.csv")
df["category"] = df.category.str.replace("'", "’")
df["rate"] = df.refunds / df.orders

# 95% Wilson score interval: honest for small categories (smart home has 180 orders).
z = 1.96
n, p = df.orders, df.rate
centre = (p + z**2 / (2 * n)) / (1 + z**2 / n)
half = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / (1 + z**2 / n)
df["lo"], df["hi"] = centre - half, centre + half

df = df.sort_values("rate").reset_index(drop=True)  # highest ends up on top
overall = df.refunds.sum() / df.orders.sum()
above = df.rate > overall

fig = frame(
    "Smart home and women’s apparel have the highest refund rates",
    "Share of orders refunded, by product category. Orange categories are above the "
    f"all-category rate of {overall:.1%}.",
    "Whiskers show 95% confidence intervals (Wilson). All categories: "
    f"{df.refunds.sum():,} refunds on {df.orders.sum():,} orders.\n"
    "Data: t01_refund_rates.csv",
)
ax = fig.add_axes([0.335, 0.175, 0.45, 0.6])
y = np.arange(len(df))
top_y = len(df) - 1

ax.barh(y, df.rate * 100, height=0.64, color=np.where(above, ORANGE, MUTED), zorder=2)
whisker = dict(color=INK, lw=0.9, alpha=0.55, zorder=3)
ax.hlines(y, df.lo * 100, df.hi * 100, **whisker)
ax.vlines(df.lo * 100, y - 0.13, y + 0.13, **whisker)
ax.vlines(df.hi * 100, y - 0.13, y + 0.13, **whisker)

# All-category reference line; value labels below get a white backing so it never cuts text.
ax.axvline(overall * 100, ymax=0.985, color=INK, lw=0.8, ls=(0, (3, 2.5)), zorder=4)
for yi, row in df.iterrows():
    ax.text(row.hi * 100 + 0.3, yi, f"{row.rate:.1%}", va="center", size=8.5, zorder=5,
            weight=600 if above[yi] else 400, color=ORANGE_TEXT if above[yi] else TEXT2,
            bbox=dict(boxstyle="square,pad=0.22", fc="white", ec="none"))

header_y = top_y + 0.75  # one row of headroom above the top bar for column headers
ax.text(overall * 100, header_y, f"All categories {overall:.1%}", ha="center", va="bottom",
        size=7.5, color=INK)

# Category labels (left) and volume columns (right) align like a table.
ax.set_yticks(y, df.category, size=8.5, color=INK)
ax.tick_params(axis="y", length=0, pad=8)
ax.set_xticks([])
ax.spines[["left", "bottom"]].set_visible(False)
ax.set_xlim(0, 21.5)
ax.set_ylim(-0.6, top_y + 0.6)

cols = {"Refunds": 1.178, "Orders": 1.378}  # axes-fraction x of each right-aligned column
for name, x in cols.items():
    ax.text(x, header_y, name, transform=ax.get_yaxis_transform(), ha="right", va="bottom",
            size=7.5, color=TEXT3)
for yi, row in df.iterrows():
    for x, v in zip(cols.values(), (row.refunds, row.orders)):
        ax.text(x, yi, f"{v:,}", transform=ax.get_yaxis_transform(), ha="right", va="center",
                size=8.5, color=TEXT2)

# Flag the small-sample category so nobody over-reads its rate: a leader drops from its bar.
small = df.iloc[-1]
ax.plot([12.6, 12.6], [top_y - 0.36, top_y - 3.3], color=TEXT3, lw=0.7, zorder=1)
ax.text(12.3, top_y - 3.45,
        f"Smart home’s rate rests on only\n{small.orders} orders: the true rate is likely\n"
        f"between {small.lo:.0%} and {small.hi:.0%}.",
        va="top", ha="left", size=7.5, color=TEXT2, linespacing=1.1)

fig.savefig(ROOT / "out" / "t01.png", facecolor="white")
