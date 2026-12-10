"""Trial-to-paid conversion by signup channel, Q2 2026 (chart for the growth-lead memo).

Run:  uv run --with matplotlib --with pandas python chart.py
Reads data/trial_conversion.csv (channel, trials, paid) and writes chart.png at
6.5 x 3.35 in, 300 dpi: placed at 100% in the memo's 6.5 in text column, the type
sizes below are the printed sizes.
"""

from math import cos, radians, sin
from pathlib import Path
from statistics import NormalDist

import matplotlib as mpl
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.ticker import MultipleLocator, PercentFormatter
from matplotlib.transforms import blended_transform_factory

HERE = Path(__file__).resolve().parent

# The story: the highlighted bars and the title must agree (asserted against the data below).
HIGHLIGHT = {"Partner webinars", "Referral"}
TITLE = "Referral and partner webinars convert free trials to paid plans best"
SUBTITLE = (
    "Share of free trials started in Q2 2026 (1 Apr – 30 Jun) that became a paid plan"
    " within 30 days of starting"
)
SOURCE = "Source: signups and billing tables."


def oklch(L: float, C: float, h: float) -> str:
    """OKLCH -> sRGB hex via OKLab (Ottosson's matrices); out-of-gamut channels are clipped."""
    a, b = C * cos(radians(h)), C * sin(radians(h))
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    linear_rgb = (
        +4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )

    def encode(x: float) -> int:  # linear light -> 8-bit sRGB
        x = min(max(x, 0.0), 1.0)
        return round(
            255 * (12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055)
        )

    return "#" + "".join(f"{encode(x):02x}" for x in linear_rgb)


INK = oklch(0.25, 0.012, 260)  # title, labels, interval lines
MUTED = oklch(0.48, 0.010, 260)  # subtitle, secondary numbers, reference line
FAINT = oklch(0.55, 0.008, 260)  # column headers, ticks, notes (>= 4.5:1 on white)
GRID = oklch(0.93, 0.004, 260)
BAR = oklch(0.82, 0.006, 260)  # the other channels
ACCENT = oklch(0.53, 0.15, 256)  # the channels the title names

mpl.rcParams.update(
    {
        "font.family": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
        "text.color": INK,
    }
)

# ---- data ----------------------------------------------------------------------
df = pd.read_csv(HERE / "data" / "trial_conversion.csv")
df["rate"] = df["paid"] / df["trials"]

# 95% Wilson score interval: stays honest at small n (partner webinars had 140 trials).
z = NormalDist().inv_cdf(0.975)
n, p = df["trials"], df["rate"]
centre = (p + z**2 / (2 * n)) / (1 + z**2 / n)
half = z / (1 + z**2 / n) * (p * (1 - p) / n + z**2 / (4 * n**2)) ** 0.5
df["lo"], df["hi"] = centre - half, centre + half

overall = df["paid"].sum() / df["trials"].sum()
df = df.sort_values("rate", ascending=False, ignore_index=True)  # row 0 = best
assert set(df["channel"].head(len(HIGHLIGHT))) == HIGHLIGHT, (
    "title no longer matches the data"
)
smallest = df.loc[df["trials"].idxmin()]

# ---- layout: inches, x from the left edge, y from the top edge -------------------
W, H = 6.5, 3.35
X_NAME, X_TRIALS, X_RATE = 0.02, 1.72, 2.45  # text columns (left, right, right aligned)
X_BARS, X_END = 2.58, 6.40  # bar area
Y_ROWS, ROW = 0.86, 0.30  # top of the first row, row pitch

# A bare Figure (no pyplot): nothing is shown, so no GUI backend is involved.
fig = Figure(figsize=(W, H), facecolor="white")
rows_h = ROW * len(df)
ax = fig.add_axes(
    (X_BARS / W, 1 - (Y_ROWS + rows_h) / H, (X_END - X_BARS) / W, rows_h / H)
)
ax.set_ylim(len(df) - 0.5, -0.5)  # row i sits at y = i, top to bottom

# Table cells: x in figure inches, y in rows, so text lines up with its bar.
to_row = blended_transform_factory(fig.transFigure, ax.transData)


def cell(x: float, row: float, text: str, **style) -> None:
    ax.text(x / W, row, text, transform=to_row, va="center", **style)


HEADER = -1.0
header = {"size": 8, "color": FAINT}
cell(X_NAME, HEADER, "Signup channel", ha="left", **header)
cell(X_TRIALS, HEADER, "Trials", ha="right", **header)
cell(X_RATE, HEADER, "Converted", ha="right", **header)

for i, r in df.iterrows():
    top = r["channel"] in HIGHLIGHT
    cell(X_NAME, i, r["channel"], ha="left", size=9.5)
    cell(X_TRIALS, i, f"{r['trials']:,}", ha="right", size=9, color=MUTED)
    cell(
        X_RATE,
        i,
        f"{r['rate']:.1%}",
        ha="right",
        size=9.5,
        weight="bold",
        color=ACCENT if top else INK,
    )

# ---- bars, intervals, all-channel reference ---------------------------------------
ax.barh(
    df.index,
    df["rate"],
    height=0.6,
    zorder=2,
    color=[ACCENT if c in HIGHLIGHT else BAR for c in df["channel"]],
)
ax.errorbar(
    df["rate"],
    df.index,
    xerr=(df["rate"] - df["lo"], df["hi"] - df["rate"]),
    fmt="none",
    ecolor=INK,
    elinewidth=0.8,
    capsize=2,
    capthick=0.8,
    zorder=3,
)
ax.vlines(
    overall,
    -0.72,
    len(df) - 0.5,
    color=MUTED,
    lw=0.8,
    ls=(0, (2.5, 2)),
    zorder=4,
    clip_on=False,
)
ax.text(
    overall,
    HEADER,
    f"All channels {overall:.1%}",
    ha="center",
    va="center",
    size=8,
    color=MUTED,
)

ax.set_xlim(0, df["hi"].max() + 0.01)
ax.xaxis.set_major_locator(MultipleLocator(0.05))
ax.xaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
ax.tick_params(axis="x", length=0, pad=5, labelsize=8, labelcolor=FAINT)
ax.tick_params(axis="y", left=False, labelleft=False)
ax.grid(axis="x", color=GRID, lw=0.8)
ax.set_axisbelow(True)
ax.spines[:].set_visible(False)
ax.axvline(0, color=INK, lw=0.8, zorder=3)

# ---- title and notes ------------------------------------------------------------
fig.text(X_NAME / W, 1 - 0.06 / H, TITLE, va="top", size=12.5, weight="bold")
fig.text(X_NAME / W, 1 - 0.33 / H, SUBTITLE, va="top", size=9, color=MUTED)
notes = (
    f"Error bars show 95% confidence intervals. {smallest['channel']} had only {smallest['trials']:,} "
    f"trials ({smallest['paid']} converted), so its interval is wide.\n{SOURCE}"
)
fig.text(
    X_NAME / W, 0.06 / H, notes, va="bottom", size=7.5, color=FAINT, linespacing=1.45
)

fig.savefig(HERE / "chart.png", dpi=300, facecolor="white")
