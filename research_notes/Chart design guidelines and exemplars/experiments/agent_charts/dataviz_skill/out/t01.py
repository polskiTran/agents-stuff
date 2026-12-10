"""t01 - Refund rate by product category (memo to the ops lead).

Form: ranked horizontal bars (long category names), one hue. Emphasis: bars
above the all-category rate wear the accent, the rest recede to gray, so the
answer to "which are highest" reads at a glance. Every bar carries its value
at the tip (static image: no hover or table view), plus refunds / orders so
the ops lead sees volume and the one small-sample category.
"""

import numpy as np
import pandas as pd

from chartkit import (
    DATA, DEEMPH, INK, INK_2, LABEL, MARGIN, MEDIUM, SERIES, SMALL, SURFACE, W,
    add_axes, clean_axes, footer, fx, fy, header, hbar, new_figure, pt, save, text_width,
)

df = pd.read_csv(DATA / "t01_refund_rates.csv")
df["rate"] = df.refunds / df.orders
df = df.sort_values("rate", ascending=False).reset_index(drop=True)
overall = df.refunds.sum() / df.orders.sum()


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for a proportion."""
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return centre - half, centre + half


small = df.loc[df.orders.idxmin()]
lo, hi = wilson(int(small.refunds), int(small.orders))
top_volume = df.loc[df.refunds.idxmax()]

fig = new_figure()
top = header(
    fig,
    "Smart home devices and women's apparel have the highest refund rates",
    f"Refunds ÷ orders by product category. Blue bars are above the {overall:.1%} rate across all categories.",
)

# -- layout (CSS px) ---------------------------------------------------------------
label_right = MARGIN + max(text_width(c, LABEL) for c in df.category)
bar_left = label_right + 12
count_right = W - MARGIN
bar_right = count_right - text_width("Refunds / orders", SMALL) - 56
head_y = top + 14
rows_top, rows_bottom = head_y + 12, 420
n = len(df)
row_h = (rows_bottom - rows_top) / n

ax = add_axes(fig, bar_left, rows_top, bar_right - bar_left, rows_bottom - rows_top)
ax.set_xlim(0, df.rate.max())
ax.set_ylim(n - 0.5, -0.5)  # first row at the top
clean_axes(ax, grid="none")
ax.set_xticks([])
ax.set_yticks([])

ax.axvline(overall, color=INK_2, lw=pt(1), zorder=1)
for i, r in df.iterrows():
    above = r.rate > overall
    hbar(ax, i, 0, r.rate, 14, SERIES[0] if above else DEEMPH)
    # surface knockout so the reference line never runs through a value
    ax.annotate(f"{r.rate:.1%}", (r.rate, i), xytext=(pt(5), 0), textcoords="offset points",
                ha="left", va="center", fontsize=pt(LABEL), color=INK,
                fontweight=MEDIUM if above else "normal", annotation_clip=False, zorder=3,
                bbox=dict(boxstyle="square,pad=0.12", fc=SURFACE, ec="none"))

# category names and the refunds / orders column, aligned to the row centres
for i, r in df.iterrows():
    yc = rows_top + (i + 0.5) * row_h
    fig.text(fx(label_right), fy(yc), r.category, ha="right", va="center", fontsize=pt(LABEL), color=INK)
    fig.text(fx(count_right), fy(yc), f"{r.refunds:,} / {r.orders:,}", ha="right", va="center",
             fontsize=pt(SMALL), color=INK_2)

fig.text(fx(bar_left), fy(head_y), "Refund rate", ha="left", va="center", fontsize=pt(SMALL), color=INK_2)
fig.text(fx(count_right), fy(head_y), "Refunds / orders", ha="right", va="center",
         fontsize=pt(SMALL), color=INK_2)

# reference-line label under the last row
ref_x = bar_left + overall / df.rate.max() * (bar_right - bar_left)
fig.text(fx(ref_x), fy(rows_bottom + 6), f"All categories {overall:.1%}", ha="center", va="top",
         fontsize=pt(SMALL), color=INK_2)

footer(
    fig,
    f"Smart home devices had only {int(small.orders)} orders and {int(small.refunds)} refunds, so its rate "
    f"is less certain (95% interval {lo:.0%}–{hi:.0%}); even the low end is above every other category. "
    f"{top_volume.category} has the most refunds by volume ({int(top_volume.refunds):,}).",
)

save(fig, "t01")
