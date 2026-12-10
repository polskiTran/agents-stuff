"""Chart contract
reader:      the growth lead, in a Q2 memo; document column, 6.5 in
question:    which signup channels convert free trials to paid plans best?
claim:       Partner webinars and referral convert best: 17.9% of 140 trials and 13.2% of 1,250 trials
comparison:  each channel's trial conversion against the other channels'; the overall rate, 8.3%, as reference
quantity:    trial conversion by signup channel: trials that became a paid plan within 30 days / trials started
basis:       % of trials started; n trials and paid per channel; 95% Wilson intervals; trials started 1 Apr to
             30 Jun 2026, each followed for 30 days (the last window closed 30 Jul 2026)
source:      signups and billing tables, trials started 1 Apr to 30 Jun 2026
uncertainty: partner webinars' interval, 12.4 to 25.0%, and referral's, 11.4 to 15.2%, both clear the highest
             other upper bound (email, 10.4%) and the overall rate; they overlap each other, so the claim does
             not rank one above the other, and the title gives each one's n
emphasis:    Partner webinars, Referral
rate/total:  by paid count the order changes (organic search 422 paid, partner webinars 25), so the title
             names the measure as a share of trials, and each row prints its paid count
form:        sorted horizontal bars with 95% intervals and a reference line at the overall rate; values sit in
             each bar's base, because the intervals cross the bar ends; the named bars print their interval ends;
             not a table, because the claim is about which channels stand clear of the rest, which the intervals
             show at a glance; not dots, because the rates sit near zero, so bar length reads as the rate
"""

from datetime import date, timedelta
from pathlib import Path
from statistics import NormalDist

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import PercentFormatter

HERE = Path(__file__).parent
START, END = date(2026, 4, 1), date(2026, 6, 30)  # trial start dates, from the brief
WINDOW_DAYS = 30  # a trial counts as paid when it became a paid plan within this many days of starting
CONFIDENCE = 0.95
EMPHASIS = ["Partner webinars", "Referral"]  # the marks the claim names, in chart order

INK, MUTED, CONTEXT, BLUE = "#222222", "#595959", "#8C8C8C", "#4477AA"
GRID, ZERO = "#D9D9D9", "#B3B3B3"


def frame(fig, title, subtitle, source, sizes=(11, 8, 7)):
    """Title, subtitle and source line on the figure's left edge; the plot is laid out between them."""
    pt = 1 / (72 * fig.get_figheight())  # one point, as a fraction of the figure height
    title_pt, sub_pt, source_pt = sizes

    def height(text, size):  # in points, at matplotlib's default line spacing
        return 1.4 * size * (text.count("\n") + 1) if text else 0

    sub_y = 1 - (6 + height(title, title_pt) + 4) * pt
    top = sub_y - (height(subtitle, sub_pt) + 8) * pt
    bottom = (6 + height(source, source_pt) + 6) * pt
    fig.get_layout_engine().set(rect=(0, bottom, 1, top - bottom))
    fig.text(0.01, 1 - 6 * pt, title, va="top", fontsize=title_pt, fontweight="bold", color=INK)
    fig.text(0.01, sub_y, subtitle, va="top", fontsize=sub_pt, color=MUTED)
    fig.text(0.01, 6 * pt, source, va="bottom", fontsize=source_pt, color=MUTED)


def wilson(k, n, confidence=CONFIDENCE):
    """Wilson score interval for k successes in n trials; works elementwise on Series."""
    z = NormalDist().inv_cdf(0.5 + confidence / 2)
    p = k / n
    denom = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / denom
    half = z * (p * (1 - p) / n + z**2 / (4 * n**2)) ** 0.5 / denom
    return centre - half, centre + half


df = pd.read_csv(HERE / "data" / "trial_conversion.csv")
df["rate"] = df.paid / df.trials
df["lo"], df["hi"] = wilson(df.paid, df.trials)
df = df.sort_values("rate").reset_index(drop=True)  # barh draws row 0 at the bottom
paid, trials = df.paid.sum(), df.trials.sum()
overall = paid / trials

# The claim holds only while each named channel's interval clears every other channel's and the overall rate.
# The subtitle also says the two named intervals overlap, so the chart does not rank them.
named = df.channel.isin(EMPHASIS)
assert df.lo[named].min() > max(df.hi[~named].max(), overall), "claim no longer survives its intervals"
assert df.lo[named].max() < df.hi[named].min(), "the named intervals no longer overlap; revise the subtitle"

pct = "{:.1%}".format  # one rounding for the title, the labels and the reference line
day = "{0.day} {0:%b %Y}".format  # "30 Jul 2026"
period = f"{START.day} {START:%b} to {day(END)}"
last_window_closed = END + timedelta(days=WINDOW_DAYS)
by_channel = df.set_index("channel")
first, second = (by_channel.loc[c] for c in EMPHASIS)  # numeric rows, so counts come back as floats
title = (
    f"{EMPHASIS[0]} and {EMPHASIS[1].lower()} convert best:\n"
    f"{pct(first.rate)} of {first.trials:,.0f} trials and {pct(second.rate)} of {second.trials:,.0f} trials"
)
subtitle = (
    f"Share of free trials started {period} that became a paid plan within {WINDOW_DAYS} days, by signup channel.\n"
    f"Black lines show {CONFIDENCE:.0%} confidence intervals. "
    "Those on the blue bars overlap, and both sit above every grey bar's."
)
source = (
    f"Source: signups and billing tables, trials started {period}.\n"
    f"Each trial is followed for {WINDOW_DAYS} days from its start; the last window closed {day(last_window_closed)}.\n"
    f"Overall: all {len(df)} channels together, {paid:,} paid of {trials:,} trials."
)

fig, ax = plt.subplots(figsize=(6.5, 4.5), layout="constrained")
frame(fig, title, subtitle, source, sizes=(11, 8, 7.5))

rows = range(len(df))
ax.barh(rows, df.rate * 100, height=0.6, color=[BLUE if named[i] else CONTEXT for i in rows], zorder=2)
ax.errorbar(
    df.rate * 100,
    rows,
    xerr=[(df.rate - df.lo) * 100, (df.hi - df.rate) * 100],
    fmt="none",
    ecolor=INK,
    elinewidth=1,
    capsize=2.5,
    capthick=1,
    zorder=3,
)

# Overall rate as a reference line, labelled just above the plot's top edge, where no gridline runs.
# The label is offset in points from the axes, so the constrained layout settles in one pass.
ax.set_ylim(-0.55, len(df) - 0.45)
ax.axvline(overall * 100, color=INK, lw=0.9, ls=(0, (3, 2)), zorder=2.5)  # over the bars, under the intervals
ax.annotate(
    f"Overall {pct(overall)}",
    xy=(overall * 100, 1),
    xycoords=("data", "axes fraction"),
    xytext=(0, 3),
    textcoords="offset points",
    ha="center",
    va="bottom",
    fontsize=8,
    color=INK,
)

for i, row in enumerate(df.itertuples()):
    emphasised = bool(named[i])
    # Value label inside the bar's base: every interval starts well past it, so no label sits on a line.
    # White on blue and black on grey are the higher-contrast choices for those fills.
    ax.annotate(
        pct(row.rate),
        xy=(0, i),
        xytext=(4, 0),
        textcoords="offset points",
        ha="left",
        va="center",
        fontsize=9,
        color="white" if emphasised else "black",
        fontweight="bold" if emphasised else "normal",
    )
    if emphasised:  # the claim rests on these intervals, so print their ends
        ax.annotate(
            f"{row.lo * 100:.1f}–{pct(row.hi)}",
            xy=(row.hi * 100, i),
            xytext=(4, 0),
            textcoords="offset points",
            ha="left",
            va="center",
            fontsize=8,
            color=MUTED,
        )
    # Channel name over its volume (trials started, trials paid), as a two-line row label.
    label = {"xy": (0, i), "xycoords": ("axes fraction", "data"), "textcoords": "offset points", "ha": "right"}
    ax.annotate(row.channel, xytext=(-8, 1), va="bottom", fontsize=9, color=INK, **label)
    ax.annotate(f"{row.trials:,} trials, {row.paid:,} paid", xytext=(-8, -1), va="top", fontsize=8, color=MUTED, **label)

ax.set_xlim(0, 30)  # room for the webinar interval label inside the plot, so the layout settles
ax.set_xticks(range(0, 26, 5))  # no tick past the last interval; the space beyond holds its label
ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
ax.set_yticks([])
ax.tick_params(axis="x", length=0, labelsize=8, labelcolor=MUTED)
ax.grid(axis="x", color=GRID, lw=0.75)
ax.set_axisbelow(True)
ax.axvline(0, color=ZERO, lw=1.1, zorder=1)
for spine in ax.spines.values():
    spine.set_visible(False)

fig.savefig(HERE / "chart.png", dpi=200)

# The plotted data, beside the image.
plotted = df.assign(rate_pct=df.rate * 100, ci95_low_pct=df.lo * 100, ci95_high_pct=df.hi * 100)
plotted = plotted[["channel", "trials", "paid", "rate_pct", "ci95_low_pct", "ci95_high_pct"]].iloc[::-1]
plotted = pd.concat([plotted, pd.DataFrame([{"channel": "Overall", "trials": trials, "paid": paid, "rate_pct": overall * 100}])])
plotted.round(2).to_csv(HERE / "chart_data.csv", index=False)

# Alt text for the memo: the claim and its key numbers, from the same variables as the chart.
lowest = df.iloc[0]  # sorted by rate, ascending
print(
    f"Bar chart of the share of free trials started {period} that became a paid plan within {WINDOW_DAYS} days, "
    f"by signup channel. {EMPHASIS[0]} ({pct(first.rate)} of {first.trials:,.0f} trials) and {EMPHASIS[1].lower()} "
    f"({pct(second.rate)} of {second.trials:,.0f}) convert best: their {CONFIDENCE:.0%} intervals overlap each other "
    f"and sit above every other channel's. The overall rate is {pct(overall)}; {lowest.channel.lower()} is lowest at "
    f"{pct(lowest.rate)}."
)
