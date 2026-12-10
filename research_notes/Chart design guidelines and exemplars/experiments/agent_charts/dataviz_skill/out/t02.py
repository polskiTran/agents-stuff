"""t02 - Weekly active users by region, Jan 2024 - Dec 2025 (QBR deck).

Form: small multiples on one shared y-scale. Seven converging, crossing weekly
series are past the point where direct labels on one plot work, so each panel
highlights one region (accent) against the other six (gray context). The spare
eighth cell holds a stat tile for the all-region total.
"""

import pandas as pd

from chartkit import (
    AXIS, DATA, DEEMPH, INK, INK_2, LABEL, MARGIN, MEDIUM, SERIES, SMALL, W,
    add_axes, clean_axes, compact, dot, footer, fx, fy, header, new_figure, pt, save, signed,
)

SUCCESS_TEXT = "#006c10"  # palette.md: "Delta up good (success text)"

df = pd.read_csv(DATA / "t02_weekly_active_users.csv", parse_dates=["week"])
wide = df.pivot(index="week", columns="region", values="weekly_active_users")
month = wide.index.to_period("M")
first_m, last_m = month.min(), month.max()
start = wide[month == first_m].mean()  # Jan 2024 average of weekly values
end = wide[month == last_m].mean()  # Dec 2025 average
change = end / start - 1
order = end.sort_values(ascending=False).index.tolist()
total_start, total_end = start.sum(), end.sum()

fig = new_figure()
top = header(
    fig,
    "Southeast Asia's weekly active users tripled while North America stalled",
    f"Weekly active users by region, {first_m.strftime('%b %Y')} – {last_m.strftime('%b %Y')}.\n"
    "Each panel highlights one region (blue) against the other six (gray), on one shared scale.",
)

# -- grid (CSS px) -----------------------------------------------------------------
cols, gutter_x = 4, 22
grid_left = MARGIN + 34  # room for the shared y tick labels
pw = (W - MARGIN - grid_left - gutter_x * (cols - 1)) / cols
panel_head, ph, tick_band, gutter_y = 36, 114, 18, 14
row_top = [top + 14, top + 14 + panel_head + ph + tick_band + gutter_y]
ymax = 450_000

for k, region in enumerate(order + ["__total__"]):
    r, c = divmod(k, cols)
    left = grid_left + c * (pw + gutter_x)
    head_top = row_top[r]

    if region == "__total__":  # stat tile: label, value, delta - no plot
        fig.text(fx(left), fy(head_top), "All regions", ha="left", va="top", fontsize=pt(LABEL),
                 color=INK, fontweight=MEDIUM)
        fig.text(fx(left), fy(head_top + 30), f"{total_end / 1e6:.2f}M", ha="left", va="top",
                 fontsize=pt(34), color=INK, fontweight=MEDIUM)
        fig.text(fx(left), fy(head_top + 78), f"▲ {signed(100 * (total_end / total_start - 1), '{:.0f}', '%')}",
                 ha="left", va="top", fontsize=pt(LABEL), color=SUCCESS_TEXT, fontweight=MEDIUM)
        fig.text(fx(left), fy(head_top + 98), f"weekly active users, {last_m.strftime('%b %Y')}\n"
                 f"vs {total_start / 1e6:.2f}M in {first_m.strftime('%b %Y')}", ha="left", va="top",
                 fontsize=pt(SMALL), color=INK_2, linespacing=1.35)
        continue

    fig.text(fx(left), fy(head_top), region, ha="left", va="top", fontsize=pt(LABEL), color=INK,
             fontweight=MEDIUM)
    fig.text(fx(left), fy(head_top + 18), f"{compact(end[region])}  ·  {signed(100 * change[region], '{:.0f}', '%')}",
             ha="left", va="top", fontsize=pt(SMALL), color=INK_2)

    ax = add_axes(fig, left, head_top + panel_head, pw, ph)
    clean_axes(ax, grid="y")
    ax.set_ylim(0, ymax)
    ax.set_xlim(wide.index.min(), wide.index.max())
    ax.set_yticks([0, 200_000, 400_000])
    ax.set_yticklabels(["0", "200K", "400K"] if c == 0 else [])
    years = pd.to_datetime(["2024-01-01", "2025-01-01"])
    ax.set_xticks(years)
    ax.set_xticklabels(["2024", "2025"], ha="left")
    ax.axhline(0, color=AXIS, lw=pt(1), zorder=1)

    for other in order:  # gray context first, accent on top
        if other != region:
            ax.plot(wide.index, wide[other], color=DEEMPH, lw=pt(1), zorder=2)
    ax.plot(wide.index, wide[region], color=SERIES[0], lw=pt(2), zorder=3)
    dot(ax, wide.index[-1], wide[region].iloc[-1], SERIES[0])

footer(fig, f"Figures under each region: {last_m.strftime('%b %Y')} average of weekly values and change "
            f"since the {first_m.strftime('%b %Y')} average.")
save(fig, "t02")
