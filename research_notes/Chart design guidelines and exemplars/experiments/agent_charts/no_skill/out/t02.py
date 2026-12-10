"""t02: Weekly active users by region, Jan 2024 - Dec 2025 (highlighted line chart).

Run from the job folder:
    uv run --with pandas --with matplotlib python out/t02.py
"""

import logging
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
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


df = pd.read_csv(ROOT / "data" / "t02_weekly_active_users.csv", parse_dates=["week"])
wau = df.pivot(index="week", columns="region", values="weekly_active_users")

# Two-year change, smoothing the endpoints with four-week averages.
change = wau.iloc[-4:].mean() / wau.iloc[:4].mean() - 1
FOCUS = "Southeast Asia"
others = change.drop(FOCUS)

fig = frame(
    f"{FOCUS} tripled its weekly active users in 2025",
    "Weekly active users by region, January 2024 to December 2025.\n"
    "Every other region grew by a third or less over the two years; North America was flat "
    f"({change['North America']:+.0%}).".replace("-", "−"),
    "Change compares the average of the first four weeks of January 2024 with the last four "
    "weeks of December 2025.\nData: t02_weekly_active_users.csv",
)
ax = fig.add_axes([0.085, 0.2, 0.655, 0.565])

for region in others.index:
    ax.plot(wau.index, wau[region], color=RULE, lw=1.1, solid_joinstyle="round")
ax.plot(wau.index, wau[FOCUS], color=BLUE, lw=2.4, solid_joinstyle="round", zorder=3)

# Direct labels at the line ends (nudged apart so none overlap), plus a change column.
ends = wau.iloc[-1].sort_values()
min_gap = 28_000  # ~one label height in data units
label_y = ends.copy()
for i in range(1, len(label_y)):
    label_y.iloc[i] = max(label_y.iloc[i], label_y.iloc[i - 1] + min_gap)
name_x, change_x = 1.025, (0.96 - 0.085) / 0.655  # axes fraction; change column ends at 0.96
row = ax.get_yaxis_transform()
for region, yv in label_y.items():
    style = dict(va="center", size=8.5, transform=row, weight=600 if region == FOCUS else 400)
    ax.text(name_x, yv, region, color=BLUE if region == FOCUS else TEXT2, **style)
    ax.text(change_x, yv, f"{change[region]:+.0%}".replace("-", "−"), ha="right",
            color=BLUE if region == FOCUS else TEXT3, **style)
ax.text(change_x, 445_000, "2-yr change", transform=row, ha="right", va="bottom", size=7.5,
        color=TEXT3)

# Axes: zero-based, light grid, quarter ticks with the year on January.
ax.set_ylim(0, 450_000)
ax.set_yticks(range(0, 450_001, 100_000))
ax.yaxis.set_major_formatter(lambda v, _: "0" if v == 0 else f"{v / 1000:.0f}k")
ax.grid(axis="y")
ax.spines[["left"]].set_visible(False)
ax.tick_params(axis="y", length=0, pad=6)
ax.set_xlim(wau.index[0] - pd.Timedelta(days=4), wau.index[-1] + pd.Timedelta(days=4))
ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 4, 7, 10]))
ax.xaxis.set_major_formatter(
    lambda v, _: mdates.num2date(v).strftime("%b\n%Y" if mdates.num2date(v).month == 1 else "%b")
)
ax.tick_params(axis="x", length=3, pad=4)

fig.savefig(ROOT / "out" / "t02.png", facecolor="white")
