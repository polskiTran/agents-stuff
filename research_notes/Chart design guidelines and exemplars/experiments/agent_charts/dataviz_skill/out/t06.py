"""t06 - Are support tickets keeping pace with revenue growth?

Form: two lines on ONE axis, both indexed to Jan 2023 = 100. Revenue ($M) and
tickets (count) have unrelated units, and a dual-axis chart would invent
whatever crossing its arbitrary scale alignment produces; indexing puts the
question "are they growing at the same rate?" directly on the chart. Slots 1-2
(validated); orange is below 3:1 on white, so both lines are direct-labeled
as well as legended.
"""

import pandas as pd

from chartkit import (
    AXIS, DATA, INK, INK_2, LABEL, MARGIN, MEDIUM, SERIES, SMALL, W,
    add_axes, clean_axes, dot, footer, header, legend_row, new_figure, pt, save, text_block,
)

df = pd.read_csv(DATA / "t06_revenue_tickets.csv", parse_dates=["month"]).set_index("month")
idx = df / df.iloc[0] * 100
per_m = df.support_tickets / (df.revenue_usd / 1e6)  # tickets per $1M of revenue
yearly = df.groupby(df.index.year).sum()
growth = yearly.pct_change().loc[yearly.index.max()]
through_2024 = per_m[per_m.index.year <= 2024]
last = df.index[-1]

REVENUE, TICKETS = SERIES[0], SERIES[1]

fig = new_figure()
top = header(
    fig,
    "Support tickets have outpaced revenue since early 2025",
    f"Monthly revenue and support tickets, indexed to January 2023 = 100. The two grew in step through 2024; "
    f"in 2025 tickets rose {growth.support_tickets:.0%} while revenue rose {growth.revenue_usd:.0%}.",
)
legend_row(fig, MARGIN, top + 16, [("Revenue", REVENUE, "line"), ("Support tickets", TICKETS, "line")])

p_left, p_top, p_bottom = MARGIN + 30, top + 44, 436
p_right = W - MARGIN - 116  # room for the end labels
ax = add_axes(fig, p_left, p_top, p_right - p_left, p_bottom - p_top)
clean_axes(ax, grid="y")
ax.set_xlim(df.index[0], last)
ax.set_ylim(96, 250)
ax.set_yticks([100, 150, 200, 250])
years = pd.to_datetime(["2023-01-01", "2024-01-01", "2025-01-01"])
ax.set_xticks(years)
ax.set_xticklabels([str(y.year) for y in years], ha="left")
ax.axhline(100, color=AXIS, lw=pt(1), zorder=1)  # the index base

for col, color in (("revenue_usd", REVENUE), ("support_tickets", TICKETS)):
    ax.plot(idx.index, idx[col], color=color, lw=pt(2), zorder=3)
    dot(ax, last, idx[col].iloc[-1], color)

end = df.iloc[-1]
labels = [
    ("Support tickets", "support_tickets", f"{end.support_tickets:,.0f} in {last:%b %Y}"),
    ("Revenue", "revenue_usd", f"${end.revenue_usd / 1e6:.1f}M in {last:%b %Y}"),
]
for name, col, raw in labels:
    y = idx[col].iloc[-1]
    ax.annotate(f"{name}  {y:.0f}", (last, y), xytext=(pt(12), pt(1)), textcoords="offset points",
                ha="left", va="bottom", fontsize=pt(LABEL), color=INK, fontweight=MEDIUM, annotation_clip=False)
    ax.annotate(raw, (last, y), xytext=(pt(12), -pt(2)), textcoords="offset points", ha="left", va="top",
                fontsize=pt(SMALL), color=INK_2, annotation_clip=False)

# the ratio behind the gap, stated once in the empty upper-left of the plot
note = (f"Tickets per $1M of revenue held at about {through_2024.mean():.0f} through 2024, "
        f"then climbed to {per_m.iloc[-1]:.0f} by {last:%b %Y} (+{per_m.iloc[-1] / through_2024.mean() - 1:.0%}).")
text_block(fig, p_left + 8, p_top + 8, note, size=SMALL, max_px=310, color=INK)

footer(fig, "Index = value ÷ January 2023 value × 100, so both lines start at 100 and the gap shows relative growth.")
save(fig, "t06")
