"""t07 - NPS by segment, 2024 vs 2025.

Form: dumbbell (before -> after per item): one hue, two shades - 2024 light,
2025 dark - validated as an ordinal pair. Rows are sorted by change so the two
declines lead. A text column gives the exact scores and change, because a
static image has no hover or table view.

Caveat in the footer: NPS on a few hundred respondents moves several points by
chance. The ~95% margin for a year-over-year change is approximated assuming a
per-respondent standard deviation of 0.78 on the -1/0/+1 NPS scale (typical
for scores in this range; the file has no promoter/detractor split).
"""

import numpy as np
import pandas as pd

from chartkit import (
    AXIS, BLUE, DATA, INK, INK_2, LABEL, MARGIN, MEDIUM, SMALL, W,
    add_axes, clean_axes, dot, footer, fx, fy, header, legend_row, new_figure, pt, save, signed, text_width,
)

C24, C25 = BLUE[250], BLUE[600]  # validated: monotone L, dL >= 0.06, light end 2.06:1, one hue
SD = 0.78  # assumed per-respondent SD of the NPS score (see docstring)

df = pd.read_csv(DATA / "t07_nps_by_segment.csv")
df["change"] = df.nps_2025 - df.nps_2024
df = df.sort_values(["change", "nps_2025"], ascending=[True, False]).reset_index(drop=True)
moe = 1.96 * SD * 100 * np.sqrt(1 / df.respondents_2024 + 1 / df.respondents_2025)
n_lo = int(min(df.respondents_2024.min(), df.respondents_2025.min()))
n_hi = int(max(df.respondents_2024.max(), df.respondents_2025.max()))

fig = new_figure()
top = header(
    fig,
    "Enterprise EMEA and Public sector lost 9–12 NPS points; other segments edged up",
    "Net Promoter Score by customer segment, 2024 → 2025, sorted by change.",
)
legend_row(fig, MARGIN, top + 16, [("2024", C24, "dot"), ("2025", C25, "dot")])

# -- layout (CSS px) ---------------------------------------------------------------
label_right = MARGIN + max(text_width(s, LABEL) for s in df.segment)
p_left = label_right + 20
chg_right = W - MARGIN
pair_right = chg_right - 62
p_right = pair_right - 92
head_y = top + 46
p_top, p_bottom = head_y + 14, 424
n = len(df)
row_h = (p_bottom - p_top) / n

ax = add_axes(fig, p_left, p_top, p_right - p_left, p_bottom - p_top)
clean_axes(ax, grid="x")
ax.set_xlim(18, 48)
ax.set_ylim(n - 0.5, -0.5)
ax.set_xticks([20, 30, 40])
ax.set_yticks([])
ax.tick_params(axis="x", labeltop=True, labelbottom=False)  # scale above the rows, next to the legend

for i, r in df.iterrows():
    ax.plot([r.nps_2024, r.nps_2025], [i, i], color=AXIS, lw=pt(2), zorder=2, solid_capstyle="butt")
    dot(ax, r.nps_2024, i, C24)
    dot(ax, r.nps_2025, i, C25, zorder=5)

    yc = p_top + (i + 0.5) * row_h
    decline = r.change < 0
    fig.text(fx(label_right), fy(yc), r.segment, ha="right", va="center", fontsize=pt(LABEL), color=INK)
    fig.text(fx(pair_right), fy(yc), f"{r.nps_2024} → {r.nps_2025}", ha="right", va="center",
             fontsize=pt(SMALL), color=INK_2)
    fig.text(fx(chg_right), fy(yc), signed(r.change), ha="right", va="center", fontsize=pt(LABEL),
             color=INK, fontweight=MEDIUM if decline else "normal")

fig.text(fx(pair_right), fy(head_y), "2024 → 2025", ha="right", va="center", fontsize=pt(SMALL), color=INK_2)
fig.text(fx(chg_right), fy(head_y), "Change", ha="right", va="center", fontsize=pt(SMALL), color=INK_2)

footer(
    fig,
    f"Each segment-year has {n_lo}–{n_hi} respondents, so a year-over-year change needs to exceed roughly "
    f"±{moe.min():.0f}–{moe.max():.0f} points (95%) to stand out from sampling noise: Enterprise EMEA's drop does; "
    "Public sector's and the small gains do not.",
)
save(fig, "t07")
