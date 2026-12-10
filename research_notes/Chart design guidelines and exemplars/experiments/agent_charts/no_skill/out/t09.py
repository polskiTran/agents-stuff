"""t09: Orders by day of week and hour (annotated sequential heatmap).

Run from the job folder:
    uv run --with pandas --with matplotlib python out/t09.py
"""

import logging
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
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



DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
df = pd.read_csv(ROOT / "data" / "t09_hourly_orders.csv")
grid = df.pivot(index="day_of_week", columns="hour", values="orders").reindex(DAYS)
assert grid.notna().all().all(), "every day x hour cell should be present"

# Sequential single-hue ramp built in OKLCH: lightness falls evenly, so darker = more orders.
t = np.linspace(0, 1, 256)
ramp = [oklch(L, C, h) for L, C, h in zip(0.975 - 0.645 * t,             # lightness: even steps
                                         0.012 + 0.125 * np.sin(t * 2.5),  # chroma: rises, eases off
                                         255 + 10 * t)]                    # hue: blue, slight drift
cmap = ListedColormap(ramp)
vmax = 450

day_totals = grid.sum(axis=1)
peak_day, peak_hour = grid.stack().idxmax()


def hour_label(h: int) -> str:
    return f"{(h - 1) % 12 + 1} {'am' if h < 12 else 'pm'}"


quietest = day_totals.idxmin()
others = day_totals.drop(quietest)
fig = frame(
    "Orders peak at weekday lunchtime and on Sunday evenings",
    f"Orders by day of week and hour of day. {peak_day} {hour_label(peak_hour)} is the busiest "
    f"hour of the week ({grid.loc[peak_day, peak_hour]} orders).\nWeekends have no lunchtime "
    f"peak, and {quietest} is the quietest day ({day_totals[quietest]:,} orders vs "
    f"{others.min():,}–{others.max():,} on other days).",
    "Each cell shows the number of orders placed in that hour.   Data: t09_hourly_orders.csv",
)
ax = fig.add_axes([0.13, 0.15, 0.72, 0.52])
mesh = ax.pcolormesh(np.arange(25), np.arange(8), grid.to_numpy(), cmap=cmap, vmin=0, vmax=vmax,
                     edgecolor="white", linewidth=1.2)
ax.invert_yaxis()  # Monday on top

for d, day in enumerate(DAYS):
    for h in range(24):
        v = grid.loc[day, h]
        tone = "white" if v >= 250 else INK if v >= 120 else TEXT2  # legible on each shade
        ax.text(h + 0.5, d + 0.5, f"{v}", ha="center", va="center", size=6.5, color=tone)

# Outline the two peaks the title calls out.
lunch_cols = [12, 13]
for x0, y0, w, h, text, where in [
    (lunch_cols[0], 0, len(lunch_cols), 5, "Weekday lunch, 12–2 pm", "top"),
    (19, 6, 3, 1, "Sunday\n7–10 pm", "right"),
]:
    ax.add_patch(plt.Rectangle((x0, y0), w, h, fill=False, ec=INK, lw=1.4, zorder=5,
                               clip_on=False))
    if where == "top":
        ax.text(x0 + w / 2, -0.18, text, ha="center", va="bottom", size=8, weight=600)
    else:  # label in the margin to the right of its row
        ax.text(24.35, y0 + h / 2, text, ha="left", va="center", size=8, weight=600,
                linespacing=1.1)

ax.set_xticks(np.arange(0, 24, 3) + 0.5, [hour_label(h) for h in range(0, 24, 3)])
ax.set_xticks(np.arange(24) + 0.5, minor=True)
ax.tick_params(axis="x", which="both", length=0, pad=6)
ax.set_yticks(np.arange(7) + 0.5, DAYS, size=8.5, color=INK)
ax.tick_params(axis="y", length=0, pad=8)
for side in ("left", "bottom"):
    ax.spines[side].set_visible(False)

# Compact color key, top right, above the grid.
cax = fig.add_axes([0.65, 0.735, 0.2, 0.018])
cb = fig.colorbar(mesh, cax=cax, orientation="horizontal", ticks=[0, 100, 200, 300, 400])
cb.outline.set_visible(False)
cax.tick_params(length=0, labelsize=7.5, pad=3)
cax.set_title("Orders per hour", size=7.5, color=TEXT2, loc="left", pad=4)

fig.savefig(ROOT / "out" / "t09.png", facecolor="white")
