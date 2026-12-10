"""t03 - Order value by customer segment.

Form: a sina-style strip plot on a log axis. The segments differ by two orders
of magnitude and are right-skewed, and Enterprise has only 40 orders, so a bar
of means would mislead. Every order is a dot (jitter width follows the local
density, so each cloud also shows its distribution's shape); a dark tick marks
each median, the summary compared in the title. One series -> one hue.
"""

import numpy as np
import pandas as pd
from matplotlib.ticker import NullLocator

from chartkit import (
    DATA, INK, INK_2, LABEL, MARGIN, MEDIUM, SERIES, SMALL, SURFACE, W,
    add_axes, clean_axes, footer, fx, fy, header, new_figure, pt, save, text_width,
)

df = pd.read_csv(DATA / "t03_order_values.csv")
segments = ["Consumer", "SMB", "Enterprise"]
stats = df.groupby("segment").order_value_usd.agg(["count", "median", "mean"]).loc[segments]
ratio_smb = stats.loc["Enterprise", "median"] / stats.loc["SMB", "median"]
ratio_con = stats.loc["Enterprise", "median"] / stats.loc["Consumer", "median"]


def money(v: float) -> str:
    return f"${v:,.0f}"


def sina_offsets(values: np.ndarray, half_width: float, rng: np.random.Generator) -> np.ndarray:
    """Vertical jitter bounded by a Gaussian KDE of log10(value), scaled to half_width at the mode."""
    lv = np.log10(values)
    bw = 1.06 * lv.std() * len(lv) ** (-1 / 5)  # Silverman's rule
    dens = np.exp(-0.5 * ((lv[:, None] - lv[None, :]) / bw) ** 2).sum(axis=1)
    return rng.uniform(-1, 1, len(lv)) * half_width * dens / dens.max()


fig = new_figure()
top = header(
    fig,
    f"A typical enterprise order is worth {ratio_smb:.0f}× an SMB order and {ratio_con:.0f}× a consumer order",
    "Value of each order by customer segment, log scale. Each dot is one order; the dark tick marks the median.",
)

label_w = max(text_width(s, LABEL, MEDIUM) for s in segments + ["2,000 orders"]) + 4
plot_left = MARGIN + label_w + 16
plot_top, plot_bottom = top + 22, 404
ax = add_axes(fig, plot_left, plot_top, W - MARGIN - plot_left, plot_bottom - plot_top)
clean_axes(ax, grid="x")
ax.set_xscale("log")
ax.set_xlim(3, 15_000)
ax.set_ylim(len(segments) - 0.5, -0.5)
ticks = [5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000]
ax.set_xticks(ticks)
ax.set_xticklabels([f"${t / 1000:.0f}K" if t >= 1000 else f"${t}" for t in ticks])
ax.xaxis.set_minor_locator(NullLocator())
ax.set_yticks([])

rng = np.random.default_rng(7)
row_px = (plot_bottom - plot_top) / len(segments)
for i, seg in enumerate(segments):
    v = df.loc[df.segment == seg, "order_value_usd"].to_numpy()
    y = i + sina_offsets(v, 0.30, rng)
    ax.scatter(v, y, s=pt(5) ** 2, color=SERIES[0], alpha=0.32 if len(v) > 200 else 0.75,
               linewidths=0, zorder=2)
    med = stats.loc[seg, "median"]
    ax.plot([med, med], [i - 0.36, i + 0.36], color=INK, lw=pt(2.5), solid_capstyle="butt", zorder=3)
    ax.annotate(f"Median {money(med)}", (med, i - 0.36), xytext=(0, pt(4)), textcoords="offset points",
                ha="center", va="bottom", fontsize=pt(SMALL), color=INK, fontweight=MEDIUM,
                bbox=dict(boxstyle="square,pad=0.1", fc=SURFACE, ec="none"), zorder=4)

    yc = plot_top + (i + 0.5) * row_px
    fig.text(fx(MARGIN), fy(yc - 9), seg, ha="left", va="center", fontsize=pt(LABEL), color=INK,
             fontweight=MEDIUM)
    fig.text(fx(MARGIN), fy(yc + 9), f"{int(stats.loc[seg, 'count']):,} orders", ha="left", va="center",
             fontsize=pt(SMALL), color=INK_2)

footer(
    fig,
    "Order values are right-skewed, so medians are compared; means are pulled up by a few large orders "
    f"(Consumer {money(stats.loc['Consumer', 'mean'])}, SMB {money(stats.loc['SMB', 'mean'])}, "
    f"Enterprise {money(stats.loc['Enterprise', 'mean'])}). Enterprise rests on only "
    f"{int(stats.loc['Enterprise', 'count'])} orders.",
)
save(fig, "t03")
