"""t09 - Orders by day of week and hour of day.

Form: heatmap (magnitude on a grid) with the sequential blue ramp, light ->
dark, interpolated in OKLab through the documented 100-700 steps (monotone
lightness verified with the validator's ordinal checks; the pale end is meant
to recede toward the surface for near-zero hours). Cells are separated by the
2px surface gap. A scale legend sits above the grid; only the peak cells carry
their value, and day totals run down the right edge.
"""

import numpy as np
import pandas as pd
from matplotlib.patches import Rectangle

from chartkit import (
    BLUE, DATA, INK, INK_2, LABEL, MARGIN, MEDIUM, SMALL, W,
    add_axes, footer, fx, fy, header, label_on, new_figure, oklab_cmap, pt, px_to_data, save, text_width,
)

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
cmap = oklab_cmap([BLUE[s] for s in (100, 200, 300, 400, 500, 600, 700)])

df = pd.read_csv(DATA / "t09_hourly_orders.csv")
grid = df.pivot(index="day_of_week", columns="hour", values="orders").loc[DAYS, range(24)]
vmax = 450
peak_day, peak_hour = grid.stack().idxmax()
day_totals = grid.sum(axis=1)


def hour_label(h: int) -> str:
    return f"{(h % 12) or 12} {'am' if h < 12 else 'pm'}"


fig = new_figure()
top = header(
    fig,
    "Orders peak at weekday lunchtime and on Sunday evenings",
    "Orders by day of week and hour of day. Weekdays spike from 12 to 2 pm; Sunday 7–10 pm is the busiest "
    "stretch of the week, and Saturday has no lunch peak at all.",
)

# -- grid geometry (CSS px) ------------------------------------------------------------
day_w = max(text_width(d, LABEL) for d in DAYS)
g_left = MARGIN + day_w + 12

# -- scale legend, left-aligned above the grid ------------------------------------------
leg_w, leg_y = 180, top + 18
leg_caption = "Orders per hour"
leg_left = g_left + text_width(leg_caption, SMALL) + 10
fig.text(fx(g_left), fy(leg_y + 4), leg_caption, ha="left", va="center", fontsize=pt(SMALL), color=INK_2)
lax = add_axes(fig, leg_left, leg_y, leg_w, 8)
lax.imshow(np.linspace(0, vmax, 256)[None, :], aspect="auto", cmap=cmap, vmin=0, vmax=vmax,
           extent=(0, vmax, 0, 1))
lax.set_yticks([])
lax.set_xticks([0, 100, 200, 300, 400])
lax.tick_params(length=0, pad=pt(4), labelsize=pt(SMALL - 1))
for spine in lax.spines.values():
    spine.set_visible(False)

# -- grid ---------------------------------------------------------------------------
tot_w = text_width("Day total", SMALL) + 4
g_right = W - MARGIN - tot_w - 14
g_top, row_px = leg_y + 46, 36
g_bottom = g_top + row_px * len(DAYS)
ax = add_axes(fig, g_left, g_top, g_right - g_left, g_bottom - g_top)
ax.set_xlim(0, 24)
ax.set_ylim(len(DAYS), 0)
ax.axis("off")
dx, dy = px_to_data(ax)

for r, day in enumerate(DAYS):
    for h in range(24):
        v = grid.loc[day, h]
        rgba = cmap(min(v / vmax, 1))
        # 2px surface gap: 1px trimmed from every side of every cell
        ax.add_patch(Rectangle((h + dx, r + dy), 1 - 2 * dx, 1 - 2 * dy, facecolor=rgba, edgecolor="none"))
        if v >= 300:  # label only the peak cells
            ax.text(h + 0.5, r + 0.5, f"{v}", ha="center", va="center", fontsize=pt(SMALL - 1),
                    color=label_on(rgba), fontweight=MEDIUM)
    yc = g_top + (r + 0.5) * row_px
    fig.text(fx(g_left - 12), fy(yc), day, ha="right", va="center", fontsize=pt(LABEL), color=INK)
    fig.text(fx(W - MARGIN), fy(yc), f"{day_totals[day]:,}", ha="right", va="center", fontsize=pt(SMALL),
             color=INK_2)

fig.text(fx(W - MARGIN), fy(g_top - 12), "Day total", ha="right", va="center", fontsize=pt(SMALL), color=INK_2)
col_px = (g_right - g_left) / 24
for h in range(0, 24, 3):
    fig.text(fx(g_left + (h + 0.5) * col_px), fy(g_bottom + 14), hour_label(h), ha="center", va="center",
             fontsize=pt(SMALL), color=INK_2)

footer(
    fig,
    f"Busiest hour: {peak_day} {hour_label(peak_hour)} ({grid.loc[peak_day, peak_hour]} orders). Each cell counts "
    f"every order placed in that day-and-hour slot ({grid.values.sum():,} orders in total).",
)
save(fig, "t09")
