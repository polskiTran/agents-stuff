"""t06: Monthly revenue vs support tickets (both indexed to Jan 2023 = 100 on one axis).

Run from the job folder:
    uv run --with pandas --with matplotlib python out/t06.py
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



df = pd.read_csv(ROOT / "data" / "t06_revenue_tickets.csv", parse_dates=["month"]).set_index("month")
# One shared axis instead of a dual axis: index both series to their January 2023 value.
idx = df / df.iloc[0] * 100
per_m = df.support_tickets / (df.revenue_usd / 1e6)  # tickets per $1M of revenue
start, end = df.index[0], df.index[-1]

# Shade the gap only for the latest unbroken stretch where tickets run ahead of revenue.
ahead = (idx.support_tickets > idx.revenue_usd).to_numpy()
gap_from = len(ahead) - int(np.argmin(ahead[::-1])) if not ahead.all() else 0

fig = frame(
    "Support tickets have outgrown revenue since early 2025",
    "Monthly revenue and support tickets, indexed to January 2023 = 100. Tickets per $1M of revenue "
    f"held near {round(per_m[:'2024'].mean(), -1):.0f}\nthrough 2024, then climbed to {per_m.iloc[-1]:.0f} by "
    f"{end:%B %Y}.",
    f"Revenue: ${df.revenue_usd.iloc[0] / 1e6:.1f}M in {start:%b %Y}, "
    f"${df.revenue_usd.iloc[-1] / 1e6:.1f}M in {end:%b %Y}. Support tickets: "
    f"{df.support_tickets.iloc[0]:,} in {start:%b %Y}, {df.support_tickets.iloc[-1]:,} in {end:%b %Y}.\n"
    "Data: t06_revenue_tickets.csv",
)
ax = fig.add_axes([0.085, 0.19, 0.69, 0.565])

ax.fill_between(idx.index[gap_from:], idx.revenue_usd[gap_from:], idx.support_tickets[gap_from:],
                color=ORANGE, alpha=0.12, lw=0)
SERIES = {"support_tickets": ("Support tickets", ORANGE, ORANGE_TEXT),
          "revenue_usd": ("Revenue", BLUE, BLUE)}
for col, (name, color, text_color) in SERIES.items():
    ax.plot(idx.index, idx[col], color=color, lw=2.4, solid_capstyle="round", zorder=3)
    ax.plot(idx.index[-1], idx[col].iloc[-1], "o", ms=4.5, color=color, zorder=4)
    growth = idx[col].iloc[-1] - 100
    ax.text(1.02, idx[col].iloc[-1] + 4, name, transform=ax.get_yaxis_transform(), size=9.5,
            weight=600, color=text_color, va="bottom")
    ax.text(1.02, idx[col].iloc[-1] + 3, f"+{growth:.0f}% since {start:%b %Y}",
            transform=ax.get_yaxis_transform(), size=8.5, color=TEXT2, va="top")

mid = gap_from + 8  # label the shaded gap where it is wide
ax.text(idx.index[mid], idx.iloc[mid].mean(), "Tickets\nahead of\nrevenue", ha="center",
        va="center", size=7.5, color=ORANGE_TEXT, linespacing=1.05)

ax.axhline(100, color=RULE, lw=1)
ax.text(idx.index[-1], 101.5, f"{start:%b %Y} = 100", size=7.5, color=TEXT3, ha="right",
        va="bottom")
ax.set_ylim(80, 250)
ax.set_yticks([100, 150, 200, 250])
ax.grid(axis="y")
ax.spines[["left"]].set_visible(False)
ax.tick_params(axis="y", length=0, pad=6)
ax.set_xlim(start - pd.Timedelta(days=12), end + pd.Timedelta(days=12))
ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 4, 7, 10]))
ax.xaxis.set_major_formatter(
    lambda v, _: mdates.num2date(v).strftime("%b\n%Y" if mdates.num2date(v).month == 1 else "%b")
)
ax.tick_params(axis="x", length=3, pad=4)

fig.savefig(ROOT / "out" / "t06.png", facecolor="white")
