"""t08 - Customer survey agreement statements (insights report).

Form: diverging stacked bars centred on the neutral response (the skill's form
for an ordered agree <-> disagree scale). Color job is diverging: blue arm for
agreement, red arm for disagreement, each two steps with identical OKLCH
lightness and chroma (red derived from the blue ramp in chartkit), and the
neutral gray midpoint split evenly across the centre line. Both arms passed
the ordinal checks. Statements are sorted by net agreement. Only the totals are
printed - disagree at the left end, agree at the right, neutral in its block -
so the bars stay readable; the legend names the five responses.
"""

import pandas as pd

from chartkit import (
    BLUE, DATA, INK, INK_2, LABEL, MARGIN, MEDIUM, MIDPOINT, RED, SMALL, W,
    add_axes, clean_axes, footer, fx, fy, hbar, header, label_on, legend_row, new_figure, pt,
    px_to_data, save, text_width,
)

SCALE = ["Strongly disagree", "Disagree", "Neither agree nor disagree", "Agree", "Strongly agree"]
SHORT = ["Strongly disagree", "Disagree", "Neither", "Agree", "Strongly agree"]
COLORS = [RED[550], RED[250], MIDPOINT, BLUE[250], BLUE[550]]

df = pd.read_csv(DATA / "t08_survey_likert.csv")
wide = df.pivot(index="statement", columns="response", values="respondents")[SCALE]
n_resp = wide.sum(axis=1)
pct = wide.div(n_resp, axis=0) * 100
pct["agree"] = pct["Agree"] + pct["Strongly agree"]
pct["disagree"] = pct["Disagree"] + pct["Strongly disagree"]
pct = pct.assign(net=pct.agree - pct.disagree).sort_values("net", ascending=False)
pricing = pct.loc["The new pricing is easy to understand"]

fig = new_figure()
top = header(
    fig,
    f"Pricing is the outlier: {pricing.disagree:.0f}% disagree that the new pricing is easy to understand",
    f"Agreement with each survey statement, % of {int(n_resp.iloc[0]):,} respondents, sorted by net agreement. "
    "Bars are centred on the neutral response.",
)
legend_row(fig, MARGIN, top + 16, [(s, c, "rect") for s, c in zip(SHORT, COLORS, strict=True)])

# -- layout (CSS px) ---------------------------------------------------------------
label_w = max(text_width(st, LABEL) for st in pct.index)  # every statement on one line
p_left = MARGIN + label_w + 16
p_top, p_bottom = top + 52, 420
ax = add_axes(fig, p_left, p_top, W - MARGIN - p_left, p_bottom - p_top)
clean_axes(ax, grid="x")
n = len(pct)
ax.set_xlim(-78, 92)
ax.set_ylim(n - 0.5, -0.5)
ticks = [-60, -40, -20, 0, 20, 40, 60, 80]
ax.set_xticks(ticks)
ax.set_xticklabels([f"{abs(t)}%" if t else "0" for t in ticks])
ax.set_yticks([])
ax.axvline(0, color=INK, lw=pt(1), zorder=1)  # the neutral centre, behind the bars so labels stay clean

dx, _ = px_to_data(ax)
gap = 2 * dx  # 2px surface gap between segments
row_h = (p_bottom - p_top) / n
for i, (statement, r) in enumerate(pct.iterrows()):
    left = -(r["Strongly disagree"] + r["Disagree"] + r["Neither agree nor disagree"] / 2)
    edges = [left]
    for resp in SCALE:
        edges.append(edges[-1] + r[resp])
    for k, color in enumerate(COLORS):
        x0 = edges[k] + (gap / 2 if k > 0 else 0)
        x1 = edges[k + 1] - (gap / 2 if k < len(COLORS) - 1 else 0)
        if k == 0:  # outer ends are data ends: rounded; inner joins square
            hbar(ax, i, x1, x0, 22, color)
        elif k == len(COLORS) - 1:
            hbar(ax, i, x0, x1, 22, color)
        else:
            hbar(ax, i, x0, x1, 22, color, round_end=False)

    neutral = r["Neither agree nor disagree"]
    ax.annotate(f"{neutral:.0f}%", (0, i), ha="center", va="center", fontsize=pt(SMALL),
                color=label_on(MIDPOINT), zorder=4)
    ax.annotate(f"{r.disagree:.0f}%", (edges[0], i), xytext=(-pt(6), 0), textcoords="offset points",
                ha="right", va="center", fontsize=pt(LABEL), color=INK, annotation_clip=False)
    ax.annotate(f"{r.agree:.0f}%", (edges[-1], i), xytext=(pt(6), 0), textcoords="offset points",
                ha="left", va="center", fontsize=pt(LABEL), color=INK, fontweight=MEDIUM, annotation_clip=False)

    yc = p_top + (i + 0.5) * row_h
    fig.text(fx(MARGIN), fy(yc), statement, ha="left", va="center", fontsize=pt(LABEL), color=INK)

# axis captions under the scale
fig.text(fx(p_left), fy(p_bottom + 30), "← Disagree", ha="left", va="center", fontsize=pt(SMALL), color=INK_2)
fig.text(fx(W - MARGIN), fy(p_bottom + 30), "Agree →", ha="right", va="center", fontsize=pt(SMALL), color=INK_2)

footer(
    fig,
    "End labels total both levels on each side (strongly + somewhat); the centre label is the neutral share, "
    "split evenly across the centre line.",
)
save(fig, "t08")
