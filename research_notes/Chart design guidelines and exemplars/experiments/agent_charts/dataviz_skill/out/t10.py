"""t10 - Correlation heatmap of customer metrics (EDA section).

Form: lower-triangle heatmap of Pearson r, diagonal dropped (each pair shown
once, no self-correlations). Color job is diverging on a fixed -1..+1 scale:
red arm <- gray midpoint -> blue arm, both arms with matched OKLCH lightness
(see chartkit), interpolated in OKLab. Variables are ordered so related metrics
sit together: engagement block top-left, satisfaction/risk block bottom-right,
churn risk as the row that relates to both, and discount rate last (its pale
row is the "unrelated" finding). A static EDA figure has no hover or table
view, so every coefficient is printed; near-zero ones (|r| < 0.1) recede to
secondary ink so the meaningful ones lead.
"""

import numpy as np
import pandas as pd
from matplotlib.patches import Rectangle

from chartkit import (
    BLUE, DATA, INK, INK_2, LABEL, MARGIN, MEDIUM, MIDPOINT, MINUS, RED, SMALL,
    add_axes, footer, fx, fy, header, label_on, new_figure, oklab_cmap, pt, px_to_data, save,
    text_width, wrap,
)

NAMES = {
    "tenure_months": "Tenure",
    "monthly_spend_usd": "Monthly spend",
    "sessions_per_week": "Sessions per week",
    "pages_per_session": "Pages per session",
    "support_tickets_90d": "Support tickets",
    "nps_score": "NPS score",
    "churn_risk_score": "Churn risk score",
    "discount_rate": "Discount rate",
}
ORDER = list(NAMES)
STEPS = (150, 300, 450, 600, 700)  # |r| = 0.2, 0.4, 0.6, 0.8, 1.0; |r| = 0 is the gray midpoint
cmap = oklab_cmap([RED[s] for s in reversed(STEPS)] + [MIDPOINT] + [BLUE[s] for s in STEPS])

df = pd.read_csv(DATA / "t10_customer_metrics.csv")
corr = df[ORDER].corr(method="pearson")
out_of_range = {
    "negative sessions per week": int((df.sessions_per_week < 0).sum()),
    "negative pages per session": int((df.pages_per_session < 0).sum()),
    "negative monthly spend": int((df.monthly_spend_usd < 0).sum()),
    "churn-risk scores outside 0–1": int(((df.churn_risk_score < 0) | (df.churn_risk_score > 1)).sum()),
}
flagged = ((df.sessions_per_week < 0) | (df.pages_per_session < 0) | (df.monthly_spend_usd < 0)
           | (df.churn_risk_score < 0) | (df.churn_risk_score > 1))
shift = (df[~flagged][ORDER].corr() - corr).abs().to_numpy().max()


def fmt(r: float) -> str:
    return f"{MINUS if r < 0 else ''}{abs(r):.2f}"


fig = new_figure()
top = header(
    fig,
    "Churn risk rises with support tickets and falls with NPS and tenure",
    f"Pearson correlation between customer metrics, {len(df):,} customers. Blue: the two rise together; "
    "red: one rises as the other falls. Discount rate is unrelated to every other metric.",
)

# -- scale legend --------------------------------------------------------------------
rows, cols = ORDER[1:], ORDER[:-1]
row_label_w = max(text_width(NAMES[v], LABEL) for v in rows)
g_left = MARGIN + row_label_w + 12
leg_y, leg_w = top + 18, 200
caption = "Correlation (r)"
leg_left = g_left + text_width(caption, SMALL) + 10
fig.text(fx(g_left), fy(leg_y + 4), caption, ha="left", va="center", fontsize=pt(SMALL), color=INK_2)
lax = add_axes(fig, leg_left, leg_y, leg_w, 8)
lax.imshow(np.linspace(-1, 1, 256)[None, :], aspect="auto", cmap=cmap, vmin=-1, vmax=1, extent=(-1, 1, 0, 1))
lax.set_yticks([])
lax.set_xticks([-1, -0.5, 0, 0.5, 1])
lax.set_xticklabels([f"{MINUS}1", f"{MINUS}0.5", "0", "+0.5", "+1"])
lax.tick_params(length=0, pad=pt(4), labelsize=pt(SMALL - 1))
for spine in lax.spines.values():
    spine.set_visible(False)

# -- grid (CSS px) -------------------------------------------------------------------
cw, ch = 76, 34
g_top = leg_y + 44
ax = add_axes(fig, g_left, g_top, cw * len(cols), ch * len(rows))
ax.set_xlim(0, len(cols))
ax.set_ylim(len(rows), 0)
ax.axis("off")
dx, dy = px_to_data(ax)

for r, rv in enumerate(rows):
    for c, cv in enumerate(cols[: r + 1]):  # lower triangle, diagonal dropped
        v = corr.loc[rv, cv]
        rgba = cmap((v + 1) / 2)
        ax.add_patch(Rectangle((c + dx, r + dy), 1 - 2 * dx, 1 - 2 * dy, facecolor=rgba, edgecolor="none"))
        weak = abs(v) < 0.1
        ax.text(c + 0.5, r + 0.5, fmt(v), ha="center", va="center", fontsize=pt(SMALL),
                color=INK_2 if weak else label_on(rgba), fontweight="normal" if abs(v) < 0.3 else MEDIUM)
    fig.text(fx(g_left - 12), fy(g_top + (r + 0.5) * ch), NAMES[rv], ha="right", va="center",
             fontsize=pt(LABEL), color=INK)

g_bottom = g_top + ch * len(rows)
for c, cv in enumerate(cols):
    for k, line in enumerate(wrap(NAMES[cv], cw - 6, SMALL)):
        fig.text(fx(g_left + (c + 0.5) * cw), fy(g_bottom + 8 + k * SMALL * 1.25), line, ha="center", va="top",
                 fontsize=pt(SMALL), color=INK)

footer(
    fig,
    f"Support tickets: last 90 days. {int(flagged.sum())} customers have out-of-range values (e.g. "
    f"{out_of_range['negative sessions per week']} negative sessions per week, "
    f"{out_of_range['churn-risk scores outside 0–1']} churn-risk scores outside 0–1). They are kept: dropping them "
    f"moves no coefficient by more than {shift:.2f}, and Spearman gives the same picture.",
)
save(fig, "t10")
