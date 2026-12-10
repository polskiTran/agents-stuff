"""t05: Revenue mix by channel since 2022 (share-of-revenue line chart).

Run from the job folder:
    uv run --with pandas --with matplotlib python out/t05.py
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



df = pd.read_csv(ROOT / "data" / "t05_channel_revenue.csv")
revenue = df.pivot(index="quarter", columns="channel", values="revenue_usd").sort_index()
share = revenue.div(revenue.sum(axis=1), axis=0) * 100
total = revenue.sum(axis=1)
first, last = share.index[0], share.index[-1]

HIGHLIGHT = {"Social": BLUE, "Paid search": ORANGE}
LABEL_TONE = {"Social": BLUE, "Paid search": ORANGE_TEXT}


def millions(v: float) -> str:
    return f"${v / 1e6:.1f}M"


fig = frame(
    f"Social now brings in {share.Social[last]:.0f}% of revenue, up from "
    f"{share.Social[first]:.0f}% in 2022",
    f"Share of quarterly revenue by channel, Q1 2022 to Q4 2025. Total revenue grew from "
    f"{millions(total[first])} to {millions(total[last])} a quarter.\n"
    f"Paid search slid from {share['Paid search'][first]:.0f}% to "
    f"{share['Paid search'][last]:.0f}% of the mix, and its revenue also shrank in dollars "
    f"({millions(revenue['Paid search'][first])} to {millions(revenue['Paid search'][last])}).",
    "Data: t05_channel_revenue.csv",
)
ax = fig.add_axes([0.085, 0.165, 0.71, 0.6])
x = np.arange(len(share))

for channel in share.columns.drop(list(HIGHLIGHT)):
    ax.plot(x, share[channel], color=RULE, lw=1.4, solid_capstyle="round")
for channel, color in HIGHLIGHT.items():
    ax.plot(x, share[channel], color=color, lw=2.6, solid_capstyle="round", zorder=3)
    ax.plot([x[0], x[-1]], share[channel].iloc[[0, -1]], "o", ms=4.5, color=color, zorder=4)

# Direct labels at the right end, nudged apart where lines finish close together.
ends = share.iloc[-1].sort_values()
label_y = ends.copy()
for i in range(1, len(label_y)):
    label_y.iloc[i] = max(label_y.iloc[i], label_y.iloc[i - 1] + 2.6)
for channel, yv in label_y.items():
    hot = channel in HIGHLIGHT
    ax.text(x[-1] + 0.45, yv, f"{channel}  {ends[channel]:.0f}%", va="center", size=9,
            weight=600 if hot else 400, color=LABEL_TONE.get(channel, TEXT2))

# Mark the quarter Social overtook Paid search.
cross = int(np.argmax((share.Social > share["Paid search"]).to_numpy()))
ax.annotate(
    f"Social overtakes paid search\nin Q{share.index[cross][-1]} {share.index[cross][:4]}",
    xy=(x[cross], share.Social.iloc[cross]), xytext=(x[cross] - 1.9, 25),
    ha="center", va="bottom", size=8, color=TEXT2, linespacing=1.1,
    arrowprops=dict(arrowstyle="-", color=TEXT3, lw=0.7, shrinkA=2, shrinkB=5),
)

ax.set_ylim(0, 40)
ax.set_yticks(range(0, 41, 10), [f"{v}%" for v in range(0, 41, 10)])
ax.grid(axis="y")
ax.spines[["left"]].set_visible(False)
ax.tick_params(axis="y", length=0, pad=6)

# Time axis: a tick per quarter, year labels centred under each year's four quarters.
ax.set_xlim(-0.4, len(x) - 0.6)
ax.set_xticks(x, minor=True)
ax.set_xticks(np.arange(1.5, len(x), 4), sorted({q[:4] for q in share.index}))
ax.tick_params(axis="x", which="major", length=0, pad=8)
ax.tick_params(axis="x", which="minor", length=3, color=RULE)

fig.savefig(ROOT / "out" / "t05.png", facecolor="white")
