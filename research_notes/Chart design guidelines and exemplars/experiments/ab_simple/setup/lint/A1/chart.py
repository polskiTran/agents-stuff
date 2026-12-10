"""Trial-to-paid conversion by signup channel, Q2 2026: the chart for the growth-lead memo.

A sorted dot-and-interval chart: each dot is a channel's conversion rate, its line the 95%
confidence interval, so the one small channel (partner webinars) reads as uncertain.

Reads data/trial_conversion.csv and writes chart.png exactly 6.5 in wide (the memo's text
column), so the type prints at the point sizes set here when the PNG is dropped in as is.

    uv run --with matplotlib --with pandas python chart.py
"""

from math import cos, radians, sin
from pathlib import Path
from statistics import NormalDist

import matplotlib as mpl
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.transforms import Affine2D, blended_transform_factory

HERE = Path(__file__).resolve().parent


def oklch(l: float, c: float, h: float) -> str:
    """OKLCH to sRGB hex (matplotlib has no OKLCH parser). Raises if the colour is out of gamut."""
    a, b = c * cos(radians(h)), c * sin(radians(h))
    lms = (
        (l + 0.3963377774 * a + 0.2158037573 * b) ** 3,
        (l - 0.1055613458 * a - 0.0638541728 * b) ** 3,
        (l - 0.0894841775 * a - 1.2914855480 * b) ** 3,
    )
    to_rgb = (
        (4.0767416621, -3.3077115913, 0.2309699292),
        (-1.2684380046, 2.6097574011, -0.3413193965),
        (-0.0041960863, -0.7034186147, 1.7076147010),
    )
    linear = [sum(k * v for k, v in zip(row, lms)) for row in to_rgb]
    if not all(-1e-4 <= v <= 1 + 1e-4 for v in linear):
        raise ValueError(f"oklch({l} {c} {h}) is outside sRGB")

    def encode(v: float) -> int:
        v = 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055
        return round(min(max(v, 0.0), 1.0) * 255)

    return "#" + "".join(f"{encode(v):02x}" for v in linear)


# One cool-grey ramp plus a single blue accent for the channels the title names.
INK = oklch(0.22, 0.012, 260)  # title, leading channel names
TEXT = oklch(0.34, 0.012, 260)  # channel names, numbers
MUTED = oklch(0.53, 0.012, 260)  # subtitle, headers, axis, notes
GRID = oklch(0.925, 0.004, 260)
REST, REST_RANGE = oklch(0.60, 0.012, 260), oklch(0.84, 0.008, 260)
LEAD, LEAD_RANGE = oklch(0.50, 0.17, 262), oklch(0.80, 0.07, 262)

mpl.rcParams["font.family"] = "sans-serif"
mpl.rcParams["font.sans-serif"] = ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"]

# --- Data -------------------------------------------------------------------------------
df = pd.read_csv(HERE / "data" / "trial_conversion.csv")

# 95% Wilson score interval: stays honest at small counts (partner webinars is 25 of 140).
z = NormalDist().inv_cdf(0.975)
n, p = df["trials"], df["paid"] / df["trials"]
centre = (p + z**2 / (2 * n)) / (1 + z**2 / n)
half = z * (p * (1 - p) / n + z**2 / (4 * n**2)) ** 0.5 / (1 + z**2 / n)
df = df.assign(rate=100 * p, lo=100 * (centre - half), hi=100 * (centre + half)).sort_values(
    "rate", ascending=False, ignore_index=True
)
overall = 100 * df["paid"].sum() / df["trials"].sum()

# Highlight channels whose whole interval clears the all-channel rate. The title names them,
# so fail rather than ship a stale headline if the data changes.
df["lead"] = df["lo"] > overall
leaders = set(df.loc[df["lead"], "channel"])
assert leaders == {"Referral", "Partner webinars"}, f"title no longer matches data: {leaders}"
small = df.loc[df["trials"].idxmin()]  # the channel whose wide interval needs a word

# --- Layout: inches from the top-left corner, like a page -------------------------------
W = 6.5  # the memo's text column
PAD = 0.02  # side inset so edge glyphs are not clipped
ROW = 0.33  # row pitch
TRIALS_RIGHT, RATE_RIGHT = 1.60, 2.24  # right edges of the two number columns
PLOT_LEFT = 2.46
ROWS_TOP = 0.86
ROWS_BOTTOM = ROWS_TOP + ROW * len(df)
HEADER = ROWS_TOP - 0.05  # baseline of the column headers
NOTES_TOP = ROWS_BOTTOM + 0.30
H = NOTES_TOP + 0.34

fig = Figure(figsize=(W, H), facecolor="white")
page = Affine2D().scale(1, -1).translate(0, H) + fig.dpi_scale_trans

ax = fig.add_axes(
    (PLOT_LEFT / W, 1 - ROWS_BOTTOM / H, (W - PAD - PLOT_LEFT) / W, (ROWS_BOTTOM - ROWS_TOP) / H)
)
ax.set(xlim=(-0.5, 26), ylim=(len(df) - 0.5, -0.5), yticks=[])
ax.set_xticks(range(0, 26, 5), [f"{t}%" for t in range(0, 26, 5)])
ax.tick_params(axis="x", length=0, pad=5, labelsize=7.5, labelcolor=MUTED)
ax.grid(axis="x", color=GRID, linewidth=0.7)
ax.set_axisbelow(True)
for spine in ax.spines.values():
    spine.set_visible(False)

# --- Marks: interval line under the rate dot --------------------------------------------
for lead, dot, band in ((False, REST, REST_RANGE), (True, LEAD, LEAD_RANGE)):
    d = df[df["lead"] == lead]
    ax.hlines(d.index, d["lo"], d["hi"], color=band, linewidth=3.2, capstyle="round", zorder=2)
    ax.scatter(d["rate"], d.index, s=46, color=dot, edgecolor="white", linewidth=1, zorder=3)

# All-channel reference line, labelled in the header row.
ax.axvline(overall, color=MUTED, linewidth=0.8, dashes=(2.5, 2), zorder=1)
ax.text(
    overall,
    HEADER,
    f"All channels {overall:.1f}%",
    transform=blended_transform_factory(ax.transData, page),
    ha="center",
    va="bottom",
    fontsize=7.5,
    color=MUTED,
)

# Why the small channel's line is long: a note hung under its right end, knocked out of the
# gridlines so it reads cleanly.
ax.text(
    small["hi"],
    small.name + 0.25,
    f"Only {small['trials']:,} trials, so the true\n"
    f"rate could be {small['lo']:.0f}% to {small['hi']:.0f}%",
    ha="right",
    multialignment="left",
    va="top",
    fontsize=7,
    color=MUTED,
    linespacing=1.35,
    bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5},
)

# --- Row labels: channel, trials, conversion rate ---------------------------------------
cell = {"transform": blended_transform_factory(page, ax.transData), "va": "center_baseline"}
for i, r in df.iterrows():
    lead = bool(r["lead"])
    ax.text(PAD, i, r["channel"], fontsize=9, color=INK if lead else TEXT,
            fontweight="medium" if lead else "normal", **cell)
    ax.text(TRIALS_RIGHT, i, f"{r['trials']:,}", ha="right", fontsize=8.5, color=TEXT, **cell)
    ax.text(RATE_RIGHT, i, f"{r['rate']:.1f}%", ha="right", fontsize=8.5,
            color=LEAD if lead else TEXT, fontweight="bold" if lead else "normal", **cell)
for x, label in ((TRIALS_RIGHT, "Trials"), (RATE_RIGHT, "Converted")):
    fig.text(x, HEADER, label, transform=page, ha="right", va="bottom", fontsize=7.5, color=MUTED)

# --- Title block and notes --------------------------------------------------------------
fig.text(PAD, 0.08, "Referral and partner webinars lead trial-to-paid conversion",
         transform=page, va="top", fontsize=12.5, fontweight="bold", color=INK)
fig.text(PAD, 0.36,
         "Share of free trials started 1 Apr–30 Jun 2026 that converted to a paid plan "
         "within 30 days",
         transform=page, va="top", fontsize=9, color=MUTED)
fig.text(PAD, NOTES_TOP,
         "Dots show each channel's conversion rate; lines show its 95% confidence interval.\n"
         f"All channels: {df['paid'].sum():,} paid of {df['trials'].sum():,} trials. "
         "Source: signups and billing tables.",
         transform=page, va="top", fontsize=7, color=MUTED, linespacing=1.45)

# No bbox_inches="tight": it would change the 6.5 in width the type sizes are set for.
fig.savefig(HERE / "chart.png", dpi=300, facecolor="white")
