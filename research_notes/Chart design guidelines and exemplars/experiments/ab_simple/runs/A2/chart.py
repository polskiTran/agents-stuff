"""Q2 2026 trial-to-paid conversion by signup channel, for the growth memo.

Run:  uv run --with matplotlib --with pandas python chart.py
Reads data/trial_conversion.csv and writes chart.png at exactly 6.5 in wide, the memo's
text column, so it can be placed at 100% and its type stays at true print size.

Layout is a table-chart: channel names on the left, a dot plot of conversion rate with
95% confidence ranges in the middle, exact numbers on the right, and an all-channels row
whose rate runs up through the plot as the reference line.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager
from matplotlib.patches import Rectangle
from matplotlib.ticker import PercentFormatter
from matplotlib.transforms import blended_transform_factory

HERE = Path(__file__).resolve().parent
Color = tuple[float, float, float]


def oklch(l: float, c: float, h: float) -> Color:
    """Convert an OKLCH colour to the sRGB triple matplotlib expects (clipped to gamut)."""
    a, b = c * np.cos(np.radians(h)), c * np.sin(np.radians(h))
    lms = np.array([
        l + 0.3963377774 * a + 0.2158037573 * b,
        l - 0.1055613458 * a - 0.0638541728 * b,
        l - 0.0894841775 * a - 1.2914855480 * b,
    ]) ** 3
    linear = np.array([
        [4.0767416621, -3.3077115913, 0.2309699292],
        [-1.2684380046, 2.6097574011, -0.3413193965],
        [-0.0041960863, -0.7034186147, 1.7076147010],
    ]) @ lms
    linear = linear.clip(0, 1)
    r, g, b_ = np.where(linear <= 0.0031308, 12.92 * linear, 1.055 * linear ** (1 / 2.4) - 0.055)
    return float(r), float(g), float(b_)


def wilson(paid: pd.Series, trials: pd.Series, z: float = 1.96) -> tuple[pd.Series, pd.Series]:
    """95% Wilson score interval: honest at small counts (Partner webinars has 140 trials)."""
    p = paid / trials
    centre = (p + z**2 / (2 * trials)) / (1 + z**2 / trials)
    half = z / (1 + z**2 / trials) * np.sqrt(p * (1 - p) / trials + z**2 / (4 * trials**2))
    return centre - half, centre + half


# --- Data: one row per channel plus an all-channels total, all with rate and 95% range ---
df = pd.read_csv(HERE / "data" / "trial_conversion.csv")
df.loc[len(df)] = {"channel": "All channels", **df[["trials", "paid"]].sum()}
df["rate"] = df["paid"] / df["trials"]
df["lo"], df["hi"] = wilson(df["paid"], df["trials"])

total = df.iloc[-1]
channels = df.iloc[:-1].sort_values("rate", ascending=False, ignore_index=True)
# Highlight the channels whose entire 95% range sits above the all-channels rate:
# the ones we can say convert better than average, not just ones that look higher.
channels["best"] = channels["lo"] > total["rate"]

# --- Style ------------------------------------------------------------------------------
INK = oklch(0.25, 0.012, 260)          # title, channel names, numbers
MUTED = oklch(0.52, 0.012, 260)        # subtitle, headers, ticks, footnote, trial counts
RULE = oklch(0.80, 0.008, 260)         # table rules
GRID = oklch(0.93, 0.005, 260)         # vertical gridlines
GREY = oklch(0.62, 0.01, 260)          # dots for the other channels
GREY_BAND = oklch(0.90, 0.006, 260)
ACCENT = oklch(0.50, 0.16, 262)        # best-converting channels
ACCENT_BAND = oklch(0.87, 0.055, 262)
TOTAL_BAND = oklch(0.83, 0.008, 260)

available = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams["font.family"] = next(
    (name for name in ("Helvetica Neue", "Helvetica", "Arial") if name in available), "DejaVu Sans"
)

# --- Layout (inches; x from the left edge, TOP from the top edge) -------------------------
W, H = 6.5, 3.7
X0 = 0.02                       # shared left edge: title, channel names, footnote
PLOT_L, PLOT_R = 1.30, 4.95     # dot-plot column
RATE_X, TRIALS_X = 5.62, 6.46   # right edges of the two number columns
TOP = 0.86                      # top of the plot, below title, subtitle and header row
ROW = 0.32                      # row pitch
BAND = 0.26                     # confidence band thickness, in rows
DOT = 6.5                       # marker size, points
TOTAL_Y = len(channels) + 0.3   # all-channels row sits a little apart from the channels
Y_TOP, Y_BOTTOM = -0.5, TOTAL_Y + 0.5
HEADER_Y = Y_TOP - 0.55

plot_h = (Y_BOTTOM - Y_TOP) * ROW
fig = plt.figure(figsize=(W, H), dpi=300, facecolor="white")
ax = fig.add_axes((PLOT_L / W, 1 - (TOP + plot_h) / H, (PLOT_R - PLOT_L) / W, plot_h / H))
ax.set_xlim(0, 0.265)
ax.set_ylim(Y_BOTTOM, Y_TOP)  # inverted: row 0 (highest rate) at the top
table = blended_transform_factory(fig.dpi_scale_trans, ax.transData)  # x in inches, y in rows

ax.xaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
ax.set_xticks(np.arange(0, 0.26, 0.05))
ax.tick_params(axis="x", length=0, pad=5, labelsize=7.5, labelcolor=MUTED)
ax.set_yticks([])
ax.grid(axis="x", color=GRID, linewidth=0.6, zorder=0)
for spine in ax.spines.values():
    spine.set_visible(False)


def rule(y: float) -> None:
    """Horizontal table rule spanning every column."""
    ax.plot([X0, TRIALS_X], [y, y], transform=table, clip_on=False, color=RULE, lw=0.8)


def draw_row(y: float, r: pd.Series, dot: Color, band: Color, text: Color, rate_weight: str) -> None:
    """One table row: name, rate dot on its 95% range, then the rate and trial count."""
    ax.barh(y, r["hi"] - r["lo"], left=r["lo"], height=BAND, color=band, zorder=2)
    ax.plot(r["rate"], y, "o", ms=DOT, color=dot, mec="white", mew=1, zorder=3)
    cell = dict(transform=table, va="center", fontsize=9)
    ax.text(X0, y, r["channel"], ha="left", color=text, **cell)
    ax.text(RATE_X, y, f"{r['rate']:.1%}", ha="right", color=text, fontweight=rate_weight, **cell)
    ax.text(TRIALS_X, y, f"{r['trials']:,}", ha="right", color=MUTED, **cell)


# --- Title block --------------------------------------------------------------------------
fig.text(X0 / W, 1 - 0.05 / H, "Referral and partner webinars convert trials to paid best",
         va="top", fontsize=12, fontweight="bold", color=INK)
fig.text(X0 / W, 1 - 0.33 / H,
         "Share of free trials started 1 Apr–30 Jun 2026 that became a paid plan "
         "within 30 days, by signup channel",
         va="top", fontsize=8.5, color=MUTED)

# --- Header row: column labels, with the plot column's header doubling as its legend -----
header = dict(transform=table, va="center", fontsize=7.5, color=MUTED)
ax.text(X0, HEADER_Y, "Channel", ha="left", **header)
ax.add_patch(Rectangle((PLOT_L, HEADER_Y - BAND / 2), 0.30, BAND, transform=table,
                       color=GREY_BAND, clip_on=False))
ax.plot([PLOT_L + 0.15], [HEADER_Y], "o", transform=table, clip_on=False,
        ms=DOT, color=GREY, mec="white", mew=1)
ax.text(PLOT_L + 0.38, HEADER_Y, "Conversion rate, with 95% confidence range", ha="left", **header)
ax.text(RATE_X, HEADER_Y, "Converted", ha="right", **header)
ax.text(TRIALS_X, HEADER_Y, "Trials", ha="right", **header)
rule(Y_TOP)

# --- Channel rows, then the all-channels row every channel is read against ---------------
for i, ch in channels.iterrows():
    if ch["best"]:
        draw_row(i, ch, dot=ACCENT, band=ACCENT_BAND, text=ACCENT, rate_weight="bold")
    else:
        draw_row(i, ch, dot=GREY, band=GREY_BAND, text=INK, rate_weight="normal")

rule((len(channels) - 1 + TOTAL_Y) / 2)
ax.vlines(total["rate"], Y_TOP, TOTAL_Y, color=MUTED, lw=0.8, linestyles=(0, (2.5, 2)), zorder=1)
draw_row(TOTAL_Y, total, dot=INK, band=TOTAL_BAND, text=INK, rate_weight="normal")
rule(Y_BOTTOM)

# --- Footnote -----------------------------------------------------------------------------
fig.text(X0 / W, 0.05 / H,
         "Ranges are 95% Wilson score intervals; they are wider where a channel had fewer trials.  "
         "Source: signups and billing tables.",
         va="bottom", fontsize=7, color=MUTED)

fig.savefig(HERE / "chart.png", dpi=300, facecolor="white")
print(f"Wrote {HERE / 'chart.png'} using {plt.rcParams['font.family'][0]}")
