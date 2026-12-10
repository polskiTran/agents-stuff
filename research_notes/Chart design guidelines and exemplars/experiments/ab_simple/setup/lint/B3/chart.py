"""Chart contract
reader:      the growth lead, in the Q2 memo; document column, 6.5 in
question:    which signup channels convert free trials to paid plans best?
claim:       Partner webinars and referral convert best: 17.9% of 140 trials and 13.2% of 1,250
comparison:  each channel's trial-to-paid rate against every other channel's, and against the
             all-channel rate, 8.3%
quantity:    trial-to-paid rate by signup channel: trials that became a paid plan within 30 days of
             starting / trials started
basis:       % of trials started; n = trials per channel, 140 to 4,800; 95% Wilson intervals;
             trials started 1 Apr to 30 Jun 2026, so the last 30-day windows closed 30 Jul 2026
source:      signups and billing tables, trials started 1 Apr to 30 Jun 2026
uncertainty: partner webinars' interval, 12.4 to 25.0%, and referral's, 11.4 to 15.2%, both clear every
             other channel's (the highest upper end is email's, 10.4%) and the all-channel rate. The two
             overlap each other, and the gap is not significant (webinars minus referral +4.7 points;
             pooled two-proportion z = 1.5, p = 0.13), so the claim names both and ranks neither above
             the other, and the subtitle says so. Webinars rests on 140 trials and 25 paid plans, so
             the title carries each channel's trials.
emphasis:    Partner webinars, Referral
form:        sorted horizontal bars with 95% intervals and a reference line at the all-channel rate;
             not a table, because the claim is about which two bars stand clear of the rest; not dots on
             a cropped axis, because the rates sit near zero and a bar's length from zero is the rate.
checks:      rate against total: by paid plans, organic search leads (422) and partner webinars is last
             (25), so the title names the rate. Window: the data holds one quarter's totals, so the
             widened-window and last-period-dropped re-renders cannot be run.
"""

from datetime import date, timedelta
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter, MultipleLocator

HERE = Path(__file__).parent
Z95 = 1.959964  # two-sided 95% normal quantile
FIRST_TRIAL, LAST_TRIAL = date(2026, 4, 1), date(2026, 6, 30)  # trials started in this span
WINDOW_DAYS = 30  # a trial counts as paid if it became a paid plan within this many days
WINDOW_CLOSED = LAST_TRIAL + timedelta(days=WINDOW_DAYS)  # the last trial's window closed here

GREY, BLUE = "#8C8C8C", "#4477AA"  # context mark; 1st emphasis, mark and text
INK, MUTED = "#222222", "#595959"  # title and labels; subtitle, source and ticks
EMPHASIS = ("Partner webinars", "Referral")  # the marks the claim names, in chart order

plt.rcParams["font.family"] = "Arial"


def frame(fig, title, subtitle, source, sizes=(11, 8, 7)):
    """Title, subtitle and source line on the figure's left edge; the plot is laid out between them.

    sizes: the title, subtitle and source in points. On a slide the slide's own title
    carries the claim, so pass title="" and sizes=(16, 16, 14).
    """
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


def wilson(paid: pd.Series, trials: pd.Series, z: float = Z95) -> tuple[pd.Series, pd.Series]:
    """Wilson score interval for paid / trials, as fractions."""
    p = paid / trials
    den = 1 + z**2 / trials
    centre = (p + z**2 / (2 * trials)) / den
    half = z * np.sqrt(p * (1 - p) / trials + z**2 / (4 * trials**2)) / den
    return centre - half, centre + half


def pct(value: float) -> str:
    """Every rate in the chart's text goes through here, so title and labels round alike."""
    return f"{value:.1f}%"


def day(d: date, year: bool = True) -> str:
    """Dates in words, '30 Jul 2026'."""
    return f"{d.day} {d:%b %Y}" if year else f"{d.day} {d:%b}"


# ---- data: one row per channel, highest trial-to-paid rate first --------------------------------
raw = pd.read_csv(HERE / "data" / "trial_conversion.csv")
lo, hi = wilson(raw["paid"], raw["trials"])
df = raw.assign(
    rate=100 * raw["paid"] / raw["trials"], lo=100 * lo, hi=100 * hi
).sort_values("rate", ascending=False, ignore_index=True)
total_paid, total_trials = raw["paid"].sum(), raw["trials"].sum()
overall = 100 * total_paid / total_trials
by = df.set_index("channel")
emphasised = df["channel"].isin(EMPHASIS)
first, second = (by.loc[c] for c in EMPHASIS)  # rows as float Series, hence :,.0f below

# Gap between the two named channels: pooled two-proportion z-test
pooled = (first["paid"] + second["paid"]) / (first["trials"] + second["trials"])
se_gap = np.sqrt(pooled * (1 - pooled) * (1 / first["trials"] + 1 / second["trials"]))
z_gap = (first["rate"] - second["rate"]) / 100 / se_gap
print(f"gap {first['rate'] - second['rate']:.2f} points, z = {z_gap:.2f}")

# The title and subtitle rest on these facts; fail loudly if new data breaks them
assert min(first["lo"], second["lo"]) > df.loc[~emphasised, "hi"].max(), "a named channel no longer clears"
assert abs(z_gap) < Z95, "the gap between the named channels is now statistically significant"

# The plotted data, beside the image
all_row = pd.DataFrame(
    {"channel": ["All channels"], "trials": [total_trials], "paid": [total_paid], "rate": [overall]}
)
pd.concat([df, all_row], ignore_index=True).rename(
    columns={"rate": "rate_pct", "lo": "lo95_pct", "hi": "hi95_pct"}
).round(2).to_csv(HERE / "chart_data.csv", index=False)

# ---- words ---------------------------------------------------------------------------------------
title = (
    f"Partner webinars and referral convert best: {pct(first['rate'])} of "
    f"{first['trials']:,.0f} trials and {pct(second['rate'])} of {second['trials']:,.0f}"
)
period = f"{day(FIRST_TRIAL, year=False)} to {day(LAST_TRIAL)}"
subtitle = (
    f"Trial-to-paid rate: % of free trials started {period} that became a paid plan within "
    f"{WINDOW_DAYS} days, by signup channel.\nHorizontal lines show 95% confidence intervals. "
    "The gap between partner webinars and referral is not statistically significant."
)
source = (
    f"Source: signups and billing tables. Trials started {period}, so the last {WINDOW_DAYS}-day "
    f"windows closed {day(WINDOW_CLOSED)}.\n"
    f"All channels: {total_paid:,} paid plans from {total_trials:,} trials."
)

# ---- plot ----------------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.5, 4.4), layout="constrained")
frame(fig, title, subtitle, source)

y = np.arange(len(df))[::-1]  # highest rate on top
top_edge = len(df) - 0.5  # upper edge of the top row

ax.barh(y, df["rate"], height=0.6, color=np.where(emphasised, BLUE, GREY), zorder=2)
ax.errorbar(
    df["rate"], y, xerr=[df["rate"] - df["lo"], df["hi"] - df["rate"]],
    fmt="none", ecolor=INK, elinewidth=0.9, capsize=2.5, capthick=0.9, zorder=4,
)

for yi, row, em in zip(y, df.itertuples(), emphasised):
    # Value label just past the interval, so the whisker never runs through it
    ax.annotate(
        pct(row.rate), xy=(row.hi, yi), xytext=(4, 0), textcoords="offset points",
        va="center", fontsize=9, color=BLUE if em else INK, fontweight="bold" if em else "normal",
    )
    # Channel name over its counts, right-aligned to the axis
    left = dict(xy=(0, yi), xycoords=("axes fraction", "data"), textcoords="offset points", ha="right")
    ax.annotate(row.channel, xytext=(-8, 1), va="bottom", fontsize=9, color=INK, **left)
    ax.annotate(
        f"{row.trials:,} trials, {row.paid:,} paid", xytext=(-8, -1), va="top", fontsize=8,
        color=MUTED, **left,
    )

# All-channel reference: over the bars so it reads unbroken, under the intervals so their caps stay clear
ax.vlines(overall, -0.6, top_edge + 0.1, color=INK, lw=0.9, linestyles=(0, (3, 2)), zorder=3)
ax.annotate(
    f"All channels {pct(overall)}", xy=(overall, top_edge + 0.1), xytext=(0, 2),
    textcoords="offset points", ha="center", va="bottom", fontsize=8, color=INK,
    bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"),  # masks the gridline behind it
)

ax.set_ylim(-0.6, top_edge + 0.6)
ax.set_xlim(0, 28)
ax.xaxis.set_major_locator(MultipleLocator(5))
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f}%"))
ax.set_yticks([])
ax.tick_params(axis="x", length=0, labelsize=8, labelcolor=MUTED)
ax.grid(axis="x", color="#D9D9D9", lw=0.75, zorder=0)
ax.axvline(0, color="#B3B3B3", lw=1.1, zorder=1)
for spine in ax.spines.values():
    spine.set_visible(False)

fig.savefig(HERE / "chart.png", dpi=200)

# Alt text, formatted from the same numbers
print(
    f"ALT: Bar chart of the trial-to-paid rate by signup channel, trials started {period}. "
    f"{title}, against {pct(overall)} across all channels. Partner webinars' 95% interval runs "
    f"{first['lo']:.1f} to {first['hi']:.1f}%; social ads is lowest at "
    f"{pct(by.at['Social ads', 'rate'])}."
)
