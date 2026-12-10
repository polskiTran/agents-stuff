"""t07: NPS by segment, 2024 vs 2025 (dumbbell chart grouped by tier).

Run from the job folder:
    uv run --with pandas --with matplotlib python out/t07.py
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



df = pd.read_csv(ROOT / "data" / "t07_nps_by_segment.csv")
df["change"] = df.nps_2025 - df.nps_2024
# "SMB - EMEA" -> tier "SMB", region "EMEA"; "Public sector" has no regional split.
parts = df.segment.str.split(" - ", n=1, expand=True)
df["tier"], df["region"] = parts[0], parts[1].fillna("")

# Rows top to bottom, with a little extra space between tiers.
y, ys, prev = 0.0, [], None
for tier in df.tier:
    y -= 1.0 if prev in (None, tier) else 1.55
    ys.append(y)
    prev = tier
df["y"] = ys

down = df[df.change < 0]
WORDS = "zero one two three four five six seven eight nine ten".split()
fig = frame(
    " and ".join(down.segment.str.replace(" - ", " ")) + f" NPS dropped {-down.change.max():.0f}"
    f"–{-down.change.min():.0f} points",
    f"Net Promoter Score by segment, 2024 vs 2025. The other {WORDS[len(df) - len(down)]} segments rose "
    f"{df.change[df.change > 0].min():.0f} to {df.change.max():.0f} points.",
    f"Respondents per segment and year range from {df.filter(like='respondents').min().min()} to "
    f"{df.filter(like='respondents').max().max()}, so moves smaller than about ±10 points may be "
    "sampling noise.\nData: t07_nps_by_segment.csv",
)
AX_LEFT, AX_WIDTH = 0.27, 0.48
ax = fig.add_axes([AX_LEFT, 0.2, AX_WIDTH, 0.55])
CHANGE_X, N_X = 1.15, (0.96 - AX_LEFT) / AX_WIDTH  # right-aligned columns, axes fraction
row = ax.get_yaxis_transform()

for _, r in df.iterrows():
    up = r.change > 0
    tone, text_tone = (BLUE, BLUE) if up else (ORANGE, ORANGE_TEXT)
    ax.plot([r.nps_2024, r.nps_2025], [r.y, r.y], color=tone, lw=2.2, alpha=0.45,
            solid_capstyle="butt")
    ax.plot(r.nps_2024, r.y, "o", ms=7, mfc="white", mec=TEXT3, mew=1.3, zorder=3)
    ax.plot(r.nps_2025, r.y, "o", ms=7.5, color=tone, mec="white", mew=1, zorder=4)
    # Values sit on the outside of each end so they never collide with the connector.
    side = 1 if up else -1
    ax.text(r.nps_2025 + side * 1.1, r.y, f"{r.nps_2025}", ha="left" if up else "right",
            va="center", size=8.5, weight=600, color=text_tone)
    ax.text(r.nps_2024 - side * 1.1, r.y, f"{r.nps_2024}", ha="right" if up else "left",
            va="center", size=8, color=TEXT3)

    # Label columns: tier (once per group) and region on the left; change and n on the right.
    first_in_tier = r.y == df.y[df.tier == r.tier].max()
    if first_in_tier:
        ax.text((LEFT - AX_LEFT) / AX_WIDTH, r.y, r.tier, transform=row, va="center", size=9,
                weight=600)
    ax.text(-0.03, r.y, r.region, transform=row, va="center", ha="right", size=9, color=INK)
    ax.text(CHANGE_X, r.y, f"{r.change:+d}".replace("-", "−"), transform=row, va="center",
            ha="right", size=9, weight=600, color=text_tone)
    ax.text(N_X, r.y, f"{r.respondents_2024:,}  /  {r.respondents_2025:,}", transform=row,
            va="center", ha="right", size=8, color=TEXT3)

top = df.y.max() + 0.95
ax.text(CHANGE_X, top, "Change", transform=row, ha="right", va="bottom", size=7.5, color=TEXT3)
ax.text(N_X, top, "Respondents\n2024  /  2025", transform=row, ha="right", va="bottom",
        size=7.5, color=TEXT3, linespacing=1.05)

# Legend for the two dot styles, top-left of the plot.
ax.plot(0.0, top + 0.05, "o", ms=6, mfc="white", mec=TEXT3, mew=1.2, transform=row, clip_on=False)
ax.text(0.025, top + 0.05, "2024", transform=row, va="center", size=8, color=TEXT2)
ax.plot(0.12, top + 0.05, "o", ms=6.5, color=BLUE, transform=row, clip_on=False)
ax.plot(0.152, top + 0.05, "o", ms=6.5, color=ORANGE, transform=row, clip_on=False)
ax.text(0.177, top + 0.05, "2025, colored by direction of change", transform=row, va="center",
        size=8, color=TEXT2)

ax.set_xlim(17, 50)
ax.set_xticks([20, 30, 40, 50])
ax.grid(axis="x")
ax.set_axisbelow(True)
ax.tick_params(axis="x", length=0, pad=6)
ax.set_xlabel("Net Promoter Score", size=8, labelpad=6)
ax.set_yticks([])
ax.set_ylim(df.y.min() - 0.7, top + 0.6)
ax.spines[["left"]].set_visible(False)

fig.savefig(ROOT / "out" / "t07.png", facecolor="white")
