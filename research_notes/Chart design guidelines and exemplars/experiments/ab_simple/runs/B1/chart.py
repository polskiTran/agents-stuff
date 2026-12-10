"""Chart contract
reader:      the growth lead, in the Q2 2026 memo; document column, 6.5 in
question:    which signup channels convert free trials to paid plans best?
claim:       Referral's trial-to-paid rate is 13.2%, against 8.3% overall; partner
             webinars, 17.9% on 140 trials
             (referral leads, on 1,250 trials; webinars' rate is given with its base,
             as in "13.9%, on only 180 orders", so it is not read as precise)
comparison:  referral's and partner webinars' trial-to-paid rates against the
             all-channel rate, 8.3%, and against the other channels
quantity:    trial-to-paid rate by signup channel: trials that became a paid plan
             within 30 days / trials started
basis:       % of trials started 1 Apr to 30 Jun 2026, per channel; n = 140 to 4,800
             trials per channel; 95% Wilson intervals
source:      signups and billing tables; trials started 1 Apr to 30 Jun 2026, paid plan
             within 30 days of the trial start
uncertainty: webinars (12.4 to 25.0%) and referral (11.4 to 15.2%) clear 8.3% and every
             other channel's interval (the highest, email, ends at 10.4%). Their own
             intervals overlap (4.7 points apart, z = 1.4), so the claim does not rank
             webinars above referral.
scope:       the claim answers "best"; social ads (5.0%, CI 4.2 to 5.9%) is the one
             channel wholly below 8.3% and is left to the memo's text, not the title
emphasis:    Referral and Partner webinars, in one colour: the claim names both; their CIs
             are printed under their rates, as the claim rests on them
cold read:   three rounds; open findings in notes.md
form:        sorted horizontal bars with 95% intervals and a reference line at the
             all-channel rate; not dots on a cropped axis, because the rates sit near zero
             (5 to 18%) and a bar's length reads as its rate; not a table, because the
             claim is about which two bars stand clear of the rest
"""

import textwrap
from pathlib import Path
from statistics import NormalDist

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import patheffects
from matplotlib.figure import Figure
from matplotlib.ticker import MultipleLocator, StrMethodFormatter

HERE = Path(__file__).parent
DATA = HERE / "data" / "trial_conversion.csv"
OUT_PNG = HERE / "chart.png"
OUT_CSV = HERE / "chart_data.csv"  # the plotted data, handed off beside the image

# What the CSV's rows mean; the file itself carries no dates (see the request).
PERIOD = "1 Apr to 30 Jun 2026"  # when the trials started
# A trial counts as paid if it became a paid plan within this many days of starting.
WINDOW_DAYS = 30
CONF = 0.95  # interval level, used for the maths and the subtitle alike

# Colours from the skill's style.md (Paul Tol's bright scheme); OKLCH noted for each.
INK = "#222222"  # title and labels, oklch(0.25 0 0)
MUTED = "#595959"  # subtitle, source, ticks, context labels, oklch(0.47 0 0)
CONTEXT = "#8C8C8C"  # context marks, oklch(0.64 0 0)
EMPHASIS = "#4477AA"  # 1st emphasis, mark and text, oklch(0.56 0.097 250)
GRID = "#D9D9D9"
ZERO = "#B3B3B3"

plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
    }
)


def frame(
    fig: Figure,
    title: str,
    subtitle: str,
    source: str,
    sizes: tuple[float, float, float] = (11, 8, 7),
) -> None:
    """Title, subtitle and source line on the figure's left edge; the plot is laid out
    between them. Copied from the data-visualization skill's style.md."""
    pt = 1 / (72 * fig.get_figheight())  # one point, as a fraction of the figure height
    title_pt, sub_pt, source_pt = sizes

    def height(text: str, size: float) -> float:  # in points, at default line spacing
        return 1.4 * size * (text.count("\n") + 1) if text else 0

    sub_y = 1 - (6 + height(title, title_pt) + 4) * pt
    top = sub_y - (height(subtitle, sub_pt) + 8) * pt
    bottom = (6 + height(source, source_pt) + 6) * pt
    fig.get_layout_engine().set(rect=(0, bottom, 1, top - bottom))
    fig.text(
        0.01,
        1 - 6 * pt,
        title,
        va="top",
        fontsize=title_pt,
        fontweight="bold",
        color=INK,
    )
    fig.text(0.01, sub_y, subtitle, va="top", fontsize=sub_pt, color=MUTED)
    fig.text(0.01, 6 * pt, source, va="bottom", fontsize=source_pt, color=MUTED)


def wilson(
    k: pd.Series, n: pd.Series, conf: float = CONF
) -> tuple[pd.Series, pd.Series]:
    """Wilson score interval (low, high) for k successes in n trials."""
    z = NormalDist().inv_cdf(0.5 + conf / 2)
    p = k / n
    d = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / d
    half = z * (p * (1 - p) / n + z**2 / (4 * n**2)) ** 0.5 / d
    return centre - half, centre + half


# --- data: one row per channel, sorted so the highest rate is drawn at the top ---
df = pd.read_csv(DATA)
df["rate"] = df.paid / df.trials
df["lo"], df["hi"] = wilson(df.paid, df.trials)
df = df.sort_values("rate").reset_index(drop=True)
overall = df.paid.sum() / df.trials.sum()

# Every number in the chart's text is formatted once, here.
df["rate_txt"] = (100 * df.rate).map("{:.1f}%".format)
df["ci_txt"] = [
    f"{CONF:.0%} CI {100 * lo:.1f} to {100 * hi:.1f}%" for lo, hi in zip(df.lo, df.hi)
]
df["trials_txt"] = df.trials.map("{:,} trials".format)
df["n_txt"] = df.trials_txt + " · " + df.paid.map("{:,} paid".format)
overall_txt = f"{100 * overall:.1f}%"

# The claim names the two highest rates. It holds only while both intervals clear the
# all-channel rate and every other channel's interval.
top, rest = df.tail(2), df.head(-2)
assert (top.lo > overall).all() and top.lo.min() > rest.hi.max(), (
    "claim fails its intervals"
)
emphasised = df.index.isin(top.index)

# The title leads with the better-supported of the pair (more trials, narrower interval)
# and gives the other's rate with its base, so a skimming reader does not take the less
# certain rate as precise.
lead, other = top.sort_values("trials", ascending=False).itertuples()
title = textwrap.fill(
    f"{lead.channel}’s trial-to-paid rate is {lead.rate_txt}, against {overall_txt} "
    f"overall; {other.channel.lower()}, {other.rate_txt} on {other.trials_txt}",
    64,
)
subtitle = (
    f"Trial-to-paid rate: % of free trials started {PERIOD} that became a paid plan\n"
    f"within {WINDOW_DAYS} days of starting, by signup channel. "
    f"Error bars show {CONF:.0%} confidence intervals (CI)."
)
source = (
    f"Source: signups and billing tables, trials started {PERIOD}. "
    f"All channels: {df.paid.sum():,} paid plans from {df.trials.sum():,} trials."
)

# --- plot ---
fig, ax = plt.subplots(figsize=(6.5, 4.4), layout="constrained")
frame(fig, title, subtitle, source)

y = range(len(df))
x = 100 * df.rate
ax.barh(
    y, x, height=0.6, color=[EMPHASIS if e else CONTEXT for e in emphasised], zorder=2
)
ax.errorbar(
    x,
    y,
    xerr=[x - 100 * df.lo, 100 * df.hi - x],
    fmt="none",
    ecolor=INK,
    elinewidth=0.9,
    capsize=2.5,
    capthick=0.9,
    zorder=3,
)

# Reference line at the all-channel rate, labelled above the top bar.
top_y = len(df) - 0.5
ax.plot([100 * overall] * 2, [-0.5, top_y], color=INK, lw=0.9, ls=(0, (3, 2)), zorder=4)
ax.annotate(
    f"All channels {overall_txt}",
    xy=(100 * overall, top_y),
    xytext=(0, 3),
    textcoords="offset points",
    ha="center",
    va="bottom",
    fontsize=8,
    color=INK,
    annotation_clip=False,
)

# Rate labels. The claim's pair: rate at the bar's end just above its error bar, and the
# CI in words just below it. The rest: rate past the end of the error bar.
# Channel name and n to the left of each bar.
# A thin white halo keeps gridlines from running through the rate labels.
halo = [patheffects.withStroke(linewidth=2.5, foreground="white")]
names = ax.get_yaxis_transform()  # x in axes fraction, y in data
for yi, row, emph in zip(y, df.itertuples(), emphasised, strict=True):
    label = {"textcoords": "offset points", "path_effects": halo}
    if emph:
        at_bar_end = (100 * row.rate, yi)
        ax.annotate(
            row.rate_txt,
            xy=at_bar_end,
            xytext=(3, 3.5),  # clear of the cap, which reaches 2.5 pt up
            va="bottom",
            fontsize=9,
            fontweight="bold",
            color=EMPHASIS,
            **label,
        )
        ax.annotate(
            row.ci_txt,
            xy=at_bar_end,
            xytext=(3, -5),  # clear of the cap, which reaches 2.5 pt down
            va="top",
            fontsize=7.5,
            color=MUTED,
            **label,
        )
    else:
        ax.annotate(
            row.rate_txt,
            xy=(100 * row.hi, yi),
            xytext=(4, 0),
            va="center",
            fontsize=9,
            color=MUTED,
            **label,
        )
    ax.annotate(
        row.channel,
        xy=(0, yi),
        xycoords=names,
        xytext=(-8, 0.5),
        textcoords="offset points",
        ha="right",
        va="bottom",
        fontsize=9,
        color=INK,
    )
    ax.annotate(
        row.n_txt,
        xy=(0, yi),
        xycoords=names,
        xytext=(-8, -0.5),
        textcoords="offset points",
        ha="right",
        va="top",
        fontsize=8,
        color=MUTED,
    )

ax.set_ylim(-0.5, top_y)
ax.set_yticks([])
ax.set_xlim(0, 26.5)  # just past the widest error bar
ax.xaxis.set_major_locator(MultipleLocator(5))
ax.xaxis.set_major_formatter(StrMethodFormatter("{x:.0f}%"))
ax.tick_params(axis="x", length=0, labelsize=8, labelcolor=MUTED, pad=4)
ax.grid(axis="x", color=GRID, lw=0.75)
ax.set_axisbelow(True)
ax.axvline(0, color=ZERO, lw=1.1, zorder=2.5)
for spine in ax.spines.values():
    spine.set_visible(False)

fig.savefig(OUT_PNG, dpi=200)

# --- hand-off: the plotted data, and alt text formatted from it ---
plotted = df.iloc[::-1].assign(  # top bar first, as on the chart
    rate_pct=100 * df.rate, ci_low_pct=100 * df.lo, ci_high_pct=100 * df.hi
)
columns = ["channel", "trials", "paid", "rate_pct", "ci_low_pct", "ci_high_pct"]
plotted[columns].round(2).to_csv(OUT_CSV, index=False)

lowest = df.iloc[0]
print(
    f"Alt text: Bar chart of the share of free trials that became a paid plan within "
    f"{WINDOW_DAYS} days, by signup channel, for trials started {PERIOD}. "
    f"{lead.channel} converts {lead.rate_txt} of {lead.trials:,} trials and "
    f"{other.channel.lower()} {other.rate_txt} of {other.trials:,}, against "
    f"{overall_txt} across all channels; {lowest.channel.lower()} is lowest at "
    f"{lowest.rate_txt}. The {CONF:.0%} confidence intervals of the top two overlap "
    f"each other but clear every other channel."
)
