"""t04 - Checkout experiment readout: primary metric and guardrail.

Form: two side-by-side panels sharing the variant rows and one x-scale
("change vs control"), never a dual axis. Each variant is a point estimate with
its 95% confidence interval. Color is status, not identity: it appears only
when an interval clears zero (good = significant lift on the primary metric,
critical = significant rise on the guardrail), always with an icon + label;
inconclusive results stay gray.

Refund requests are normalised per user, the unit that was randomised, so every
arm is compared on its whole randomised population rather than on its own
post-treatment orders (which the variants themselves change).
"""

import numpy as np
import pandas as pd

from chartkit import (
    DATA, INK, INK_2, LABEL, MARGIN, MEDIUM, SMALL, STATUS, SURFACE, W,
    add_axes, clean_axes, dot, footer, fx, fy, header, icon_label, new_figure, pt, save, signed, text_width,
)

NEUTRAL = "#9c9c9c"  # inconclusive estimate: a gray that still clears 2.5:1 on white

df = pd.read_csv(DATA / "t04_ab_test_results.csv")
control = df.iloc[0]
variants = df.iloc[1:].reset_index(drop=True)


def rel_change(k_t: float, n_t: float, k_c: float, n_c: float) -> tuple[float, float, float]:
    """Relative change in a rate with a 95% CI (delta method on the log rate ratio)."""
    p_t, p_c = k_t / n_t, k_c / n_c
    se = np.sqrt((1 - p_t) / k_t + (1 - p_c) / k_c)
    lr = np.log(p_t / p_c)
    return np.exp(lr) - 1, np.exp(lr - 1.96 * se) - 1, np.exp(lr + 1.96 * se) - 1


metrics = [
    ("Conversion rate", "Primary metric", "conversions", +1),
    ("Refund requests per user", "Guardrail", "refund_requests", -1),
]

fig = new_figure()
top = header(
    fig,
    "Saved cards (B) lifted conversion 18% without raising refund requests",
    "Change vs control with 95% confidence intervals. The urgency banner (C) also lifted conversion, "
    "but raised refund requests 35%, breaching the guardrail.",
)

# -- layout (CSS px) ---------------------------------------------------------------
label_w = max(text_width(v, LABEL, MEDIUM) for v in variants.variant)
panel_gap = 36
p_left = MARGIN + label_w + 24
pw = (W - MARGIN - p_left - panel_gap) / 2
head_y = top + 20
p_top, p_bottom = head_y + 40, 420
xlim = (-0.25, 0.55)
xticks = [-0.2, 0, 0.2, 0.4]
n = len(variants)
row_h = (p_bottom - p_top) / n

for m, (name, role, col, good_dir) in enumerate(metrics):
    left = p_left + m * (pw + panel_gap)
    fig.text(fx(left), fy(head_y), name, ha="left", va="top", fontsize=pt(LABEL), color=INK, fontweight=MEDIUM)
    fig.text(fx(left), fy(head_y + 19), role, ha="left", va="top", fontsize=pt(SMALL), color=INK_2)

    ax = add_axes(fig, left, p_top, pw, p_bottom - p_top)
    clean_axes(ax, grid="x")
    ax.set_xlim(*xlim)
    ax.set_ylim(n - 0.5, -0.5)
    ax.set_yticks([])
    ax.set_xticks(xticks)
    ax.set_xticklabels([signed(100 * t, "{:.0f}", "%") if t else "Control" for t in xticks])
    ax.axvline(0, color=INK, lw=pt(1), zorder=1)  # the control arm is the zero line

    for i, v in variants.iterrows():
        est, lo, hi = rel_change(v[col], v.users, control[col], control.users)
        significant = lo > 0 or hi < 0
        good = significant and np.sign(est) == good_dir
        color = (STATUS["good"] if good else STATUS["critical"]) if significant else NEUTRAL

        ax.plot([lo, hi], [i, i], color=color, lw=pt(2), zorder=2, solid_capstyle="round")
        dot(ax, est, i, color)

        knock = dict(boxstyle="square,pad=0.12", fc=SURFACE, ec="none")
        ax.annotate(signed(100 * est, "{:.1f}", "%"), (est, i), xytext=(0, pt(9)), textcoords="offset points",
                    ha="center", va="bottom", fontsize=pt(LABEL), color=INK, fontweight=MEDIUM,
                    bbox=knock, zorder=5)
        if significant:
            icon, words = ("✓", "Significant lift") if good else ("⚠", "Guardrail breached")
            icon_label(ax, est, i, icon, color, words, dy_px=-10, size=SMALL, color=INK)
        else:
            ax.annotate("No clear difference", (est, i), xytext=(0, -pt(10)), textcoords="offset points",
                        ha="center", va="top", fontsize=pt(SMALL), color=INK_2, bbox=knock, zorder=5)

for i, v in variants.iterrows():
    yc = p_top + (i + 0.5) * row_h
    fig.text(fx(MARGIN), fy(yc - 9), v.variant, ha="left", va="center", fontsize=pt(LABEL), color=INK,
             fontweight=MEDIUM)
    fig.text(fx(MARGIN), fy(yc + 9), f"{v.users:,} users", ha="left", va="center", fontsize=pt(SMALL), color=INK_2)

footer(
    fig,
    f"Control: {control.users:,} users, {control.conversions / control.users:.2%} converted, "
    f"{control.refund_requests / control.users:.2%} requested a refund. Refund requests are measured per user, "
    "the unit that was randomised, so every arm is compared on the same base.",
)
save(fig, "t04")
