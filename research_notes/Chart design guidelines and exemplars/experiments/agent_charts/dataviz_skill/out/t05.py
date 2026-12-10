"""t05 - Revenue mix by channel, Q1 2022 - Q4 2025.

Form: 100% stacked columns, one per quarter (the skill's part-to-whole-over-time
form). The two channels that moved sit on the two straight edges - Social on
the 0% baseline, Paid search under the 100% line - so their shares read against
a fixed edge; the three stable channels fill the middle. Categorical slots 1-5
are assigned in stack order, which is the adjacency the validator checked
(worst adjacent CVD dE 11.8, normal-vision 20.5). Orange, aqua, yellow and
magenta sit below 3:1 on white, so every segment is direct-labeled as well as
legended (the relief rule).
"""

import numpy as np
import pandas as pd

from chartkit import (
    DATA, INK, INK_2, LABEL, MARGIN, MEDIUM, SERIES, SMALL, W,
    add_axes, clean_axes, footer, header, legend_row, new_figure, pt, px_to_data, save,
    signed, vbar,
)

df = pd.read_csv(DATA / "t05_channel_revenue.csv")
wide = df.pivot(index="quarter", columns="channel", values="revenue_usd")
share = wide.div(wide.sum(axis=1), axis=0)
stack = ["Social", "Direct", "Email", "Affiliates", "Paid search"]  # bottom -> top
color = dict(zip(stack, SERIES[: len(stack)], strict=True))  # slots 1..5 in stack order
first, last = share.index[0], share.index[-1]
total_growth = wide.sum(axis=1).iloc[-1] / wide.sum(axis=1).iloc[0] - 1
paid_dollars = wide["Paid search"].iloc[-1] / wide["Paid search"].iloc[0] - 1

fig = new_figure()
top = header(
    fig,
    f"Social rose from {share.loc[first, 'Social']:.0%} to {share.loc[last, 'Social']:.0%} of revenue as "
    f"paid search fell from {share.loc[first, 'Paid search']:.0%} to {share.loc[last, 'Paid search']:.0%}",
    f"Share of quarterly revenue by channel, Q1 2022 – Q4 2025. Total revenue grew {total_growth:.0%} over the "
    f"period, so paid search shrank in dollars too ({signed(100 * paid_dollars, '{:.0f}', '%')}).",
)
legend_row(fig, MARGIN, top + 16, [(c, color[c], "rect") for c in reversed(stack)])

# -- plot (CSS px) ------------------------------------------------------------------
p_left, p_top, p_bottom = MARGIN + 34, top + 44, 428
p_right = W - MARGIN - 112  # room for the end labels
ax = add_axes(fig, p_left, p_top, p_right - p_left, p_bottom - p_top)
clean_axes(ax, grid="y")
n = len(share)
ax.set_xlim(-0.6, n - 0.4)
ax.set_ylim(0, 1)
ax.set_yticks([0, 0.25, 0.5, 0.75, 1])
ax.set_yticklabels(["0", "25%", "50%", "75%", "100%"])
ax.set_xticks([])

_, dy = px_to_data(ax)
gap = 2 * dy  # 2px surface gap between stacked segments
for x, q in enumerate(share.index):
    base = 0.0
    for k, ch in enumerate(stack):
        v = share.loc[q, ch]
        y0 = base + (gap / 2 if k > 0 else 0)
        y1 = base + v - (gap / 2 if k < len(stack) - 1 else 0)
        vbar(ax, x, y0, y1, 24, color[ch], round_end=(k == len(stack) - 1))
        base += v

# year labels centred under each year's four quarters
years = share.index.str[:4]
for yr in years.unique():
    xs = np.flatnonzero(years == yr)
    ax.annotate(yr, (xs.mean(), 0), xytext=(0, -pt(8)), textcoords="offset points", ha="center", va="top",
                fontsize=pt(SMALL), color=INK_2, annotation_clip=False)

# direct labels at the last column: name + first -> last share
base = 0.0
for ch in stack:
    v = share.loc[last, ch]
    yc = base + v / 2
    base += v
    ax.annotate(ch, (n - 1, yc), xytext=(pt(22), pt(1)), textcoords="offset points", ha="left", va="bottom",
                fontsize=pt(LABEL), color=INK, fontweight=MEDIUM, annotation_clip=False)
    ax.annotate(f"{share.loc[first, ch]:.0%} → {v:.0%}", (n - 1, yc), xytext=(pt(22), -pt(2)),
                textcoords="offset points", ha="left", va="top", fontsize=pt(SMALL), color=INK_2,
                annotation_clip=False)

def musd(v: float) -> str:
    return f"${v / 1e6:.1f}M"


footer(
    fig,
    f"Labels: share in Q1 2022 → Q4 2025. Quarterly revenue over the same span: Social "
    f"{musd(wide.loc[first, 'Social'])} → {musd(wide.loc[last, 'Social'])}, Paid search "
    f"{musd(wide.loc[first, 'Paid search'])} → {musd(wide.loc[last, 'Paid search'])}.",
)
save(fig, "t05")
