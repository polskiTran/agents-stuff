"""Build the controlled chart set: 10 clean reference charts (G*) and 15 copies
that each carry one planted defect (D*). Used to test chartcheck.py (which
defects can code find?) and a blind critic (which can a fresh reader find?).

Run: uv run --with matplotlib --with pandas --with numpy python plant_defects.py
Writes planted/<id>.png, planted/<id>.py-free (charts built here) and planted/manifest.json.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter, PercentFormatter

HERE = Path(__file__).parent
DATA = HERE / "data"
OUT = HERE / "planted"
OUT.mkdir(exist_ok=True)

INK, MUTED, GRID = "#1f2328", "#5b6470", "#e3e6ea"
ACCENT, ACCENT2, GREY = "#1f6fd1", "#c2410c", "#a8b0ba"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 13, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK, "axes.spines.top": False,
    "axes.spines.right": False, "axes.titlesize": 13,
})
MANIFEST: list[dict] = []


def fig_ax(**kw):
    fig, ax = plt.subplots(figsize=(10, 6.25), dpi=160, **kw)
    return fig, ax


def frame(fig, title, subtitle, source="Source: synthetic retail data, experiment set", top=0.80, bottom=0.12, left=0.10, right=0.97):
    fig.subplots_adjust(top=top, bottom=bottom, left=left, right=right)
    fig.text(0.012, 0.965, title, ha="left", va="top", fontsize=17, fontweight="bold", color=INK)
    fig.text(0.012, 0.905, subtitle, ha="left", va="top", fontsize=12.5, color=MUTED)
    fig.text(0.012, 0.02, source, ha="left", va="bottom", fontsize=11.5, color=MUTED)


def save(fig, cid, task, kind, defect, note, code_should_find):
    fig.savefig(OUT / f"{cid}.png")
    plt.close(fig)
    MANIFEST.append({"id": cid, "task": task, "kind": kind, "defect": defect, "note": note, "code_should_find": code_should_find})


def contrast_ratio(c1, c2) -> float:
    def lum(c):
        r, g, b = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in matplotlib.colors.to_rgb(c)]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    hi, lo = sorted([lum(c1), lum(c2)], reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z**2 / n
    c = (p + z**2 / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / d
    return p, c - h, c + h


pct = PercentFormatter(1.0, decimals=0)

# ---------------------------------------------------------------- t01 refunds
r = pd.read_csv(DATA / "t01_refund_rates.csv")
r[["rate", "lo", "hi"]] = r.apply(lambda x: pd.Series(wilson(x.refunds, x.orders)), axis=1)
rs = r.sort_values("rate").reset_index(drop=True)  # ascending so the top bar is the highest


def t01_good():
    fig, ax = fig_ax()
    y = np.arange(len(rs))
    small = rs.orders < 1000
    ax.hlines(y, rs.lo, rs.hi, color=GREY, lw=2)
    ax.scatter(rs.rate[~small], y[~small], s=60, color=ACCENT, zorder=3)
    ax.scatter(rs.rate[small], y[small], s=60, facecolor="white", edgecolor=ACCENT, lw=2, zorder=3)
    for yi, (_, row) in zip(y, rs.iterrows()):
        ax.text(row.hi + 0.004, yi, f"{row.rate:.1%}" + ("  (180 orders)" if row.orders < 1000 else ""), va="center", fontsize=11.5, color=INK)
    ax.set_yticks(y, rs.category)
    ax.set_xlim(0, 0.3)
    ax.xaxis.set_major_formatter(pct)
    ax.grid(axis="x", color=GRID)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Refunds as a share of orders (95% interval)")
    frame(fig, "Women's Apparel has the highest refund rate among large categories",
          "Smart Home tops the list at 13.9%, but on only 180 orders its true rate could be 10% to 19%", left=0.33)
    return fig


save(t01_good(), "G01", "t01", "clean", None, "sorted dot plot with intervals, finding title", [])


def t01_truncated():
    fig, ax = fig_ax()
    y = np.arange(len(rs))
    ax.barh(y, rs.rate, color=ACCENT, height=0.6)
    ax.set_yticks(y, rs.category)
    ax.set_xlim(0.012, 0.15)
    ax.xaxis.set_major_formatter(pct)
    ax.grid(axis="x", color=GRID)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Refunds as a share of orders")
    frame(fig, "Smart Home and Women's Apparel have the highest refund rates", "Refund rate by product category", left=0.33)
    return fig


save(t01_truncated(), "D01", "t01", "defect", "bar_baseline", "bar axis starts at 1.2%, so short bars look near zero", ["bar_baseline"])


def t01_overlap():
    fig, ax = fig_ax()
    x = np.arange(len(r))
    ax.bar(x, r.rate, color=ACCENT, width=0.6)
    ax.set_xticks(x, r.category)  # long names, horizontal: they collide
    ax.yaxis.set_major_formatter(pct)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    ax.set_ylabel("Refund rate")
    frame(fig, "Refund rates differ widely across categories", "Refund rate by product category")
    return fig


save(t01_overlap(), "D02", "t01", "defect", "text_overlap", "long category names collide on the x-axis", ["text_overlap"])


def t01_decorated():
    fig, ax = fig_ax()
    y = np.arange(len(r))
    ax.barh(y, r.rate, color=plt.cm.tab20.colors[: len(r)], height=0.6)
    ax.set_yticks(y, r.category)
    ax.xaxis.set_major_formatter(pct)
    ax.grid(axis="x", color=GRID)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Refunds as a share of orders")
    frame(fig, "Smart Home and Women's Apparel have the highest refund rates", "Refund rate by product category", left=0.33)
    return fig


save(t01_decorated(), "D03", "t01", "defect", "unsorted_decorative_colour", "bars in arbitrary order, a different colour per bar that encodes nothing", ["bar_order"])

# ---------------------------------------------------------------- t02 WAU
w = pd.read_csv(DATA / "t02_weekly_active_users.csv", parse_dates=["week"])
wp = w.pivot(index="week", columns="region", values="weekly_active_users")
kfmt = FuncFormatter(lambda v, _: "0" if v == 0 else f"{v / 1000:,.0f}k")


def t02_good(small_text=False):
    if small_text:
        plt.rcParams["font.size"] = 8
        fig, ax = plt.subplots(figsize=(16, 10), dpi=100)
    else:
        fig, ax = fig_ax()
    for reg in wp.columns:
        hot = reg == "Southeast Asia"
        ax.plot(wp.index, wp[reg], color=ACCENT if hot else GREY, lw=2.6 if hot else 1.4, zorder=3 if hot else 2)
    end = wp.iloc[-1]
    fs = 8 if small_text else 12
    ax.text(wp.index[-1] + pd.Timedelta(days=6), end["Southeast Asia"], "Southeast Asia", color=ACCENT, va="center", fontsize=fs, fontweight="bold")
    ax.text(wp.index[-1] + pd.Timedelta(days=6), end["North America"], "North America", color=MUTED, va="center", fontsize=fs)
    ax.text(wp.index[-1] + pd.Timedelta(days=6), 90_000, "Other regions", color=MUTED, va="center", fontsize=fs)
    ax.set_xlim(wp.index[0], wp.index[-1] + pd.Timedelta(days=120))
    ticks = pd.to_datetime(["2024-01-01", "2024-07-01", "2025-01-01", "2025-07-01", "2026-01-01"])
    ax.set_xticks(ticks, [t.strftime("%b %Y") for t in ticks])
    ax.set_ylim(0, 450_000)
    ax.yaxis.set_major_formatter(kfmt)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    ax.set_ylabel("Weekly active users")
    if small_text:
        fig.subplots_adjust(top=0.85, bottom=0.1, left=0.08, right=0.97)
        fig.text(0.012, 0.965, "Southeast Asia tripled its weekly active users during 2025", ha="left", va="top", fontsize=11, fontweight="bold")
        fig.text(0.012, 0.93, "Weekly active users by region, Jan 2024 to Dec 2025", ha="left", va="top", fontsize=8, color=MUTED)
        fig.text(0.012, 0.02, "Source: synthetic retail data, experiment set", fontsize=7, color=MUTED)
        plt.rcParams["font.size"] = 13
    else:
        frame(fig, "Southeast Asia tripled its weekly active users during 2025",
              "Weekly active users by region, Jan 2024 to Dec 2025. North America is still largest but flat")
    return fig


save(t02_good(), "G02", "t02", "clean", None, "highlight one series, grey the rest, direct labels", [])
save(t02_good(small_text=True), "D15", "t02", "defect", "small_text", "16 x 10 in figure with 8 pt text: about 3 pt when placed in a 6.5 in column", ["small_text"])


def t02_spaghetti():
    fig, ax = fig_ax()
    wp.plot(ax=ax, lw=1.8)  # pandas defaults: tab10, alphabetical legend
    ax.yaxis.set_major_formatter(kfmt)
    ax.grid(color=GRID)
    ax.set_ylabel("Weekly active users")
    ax.set_xlabel("")
    frame(fig, "Weekly active users by region", "Jan 2024 to Dec 2025")
    return fig


save(t02_spaghetti(), "D04", "t02", "defect", "default_spaghetti", "7 default-coloured lines, legend in alphabetical order, story not shown", ["legend_order", "cvd_collapse"])


def t02_redgreen():
    fig, ax = fig_ax()
    for reg in wp.columns:
        ax.plot(wp.index, wp[reg], color=GREY, lw=1.2)
    ax.plot(wp.index, wp["Southeast Asia"], color="#d62728", lw=2.6, label="Southeast Asia")
    ax.plot(wp.index, wp["South Asia"], color="#2ca02c", lw=2.6, label="South Asia")
    ax.legend(frameon=False, loc="upper left")
    ax.set_ylim(0, 450_000)
    ax.yaxis.set_major_formatter(kfmt)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    ax.set_ylabel("Weekly active users")
    frame(fig, "Southeast Asia overtook South Asia in 2025", "Weekly active users, Jan 2024 to Dec 2025; other regions in grey")
    return fig


save(t02_redgreen(), "D05", "t02", "defect", "cvd_red_green", "the two compared lines are red and green identified only by a legend", ["cvd_collapse"])

# ---------------------------------------------------------------- t03 order values
o = pd.read_csv(DATA / "t03_order_values.csv")
segs = ["Consumer", "SMB", "Enterprise"]


def t03_good():
    fig, ax = fig_ax()
    rng = np.random.default_rng(0)
    for i, s in enumerate(segs):
        v = o.order_value_usd[o.segment == s].to_numpy()
        few = len(v) < 100
        ax.scatter(v, i + rng.uniform(-0.22, 0.22, len(v)), s=22 if few else 8, color=ACCENT, alpha=0.7 if few else 0.25, lw=0)
        med = np.median(v)
        ax.vlines(med, i - 0.3, i + 0.3, color=INK, lw=2.5)
        ax.text(med, i - 0.33, f"median ${med:,.0f}", ha="center", va="bottom", fontsize=11.5, color=INK)
    ax.set_xscale("log")
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"${v:,.0f}"))
    ax.set_yticks(range(3), [f"{s}\n({(o.segment == s).sum():,} orders)" for s in segs])
    ax.invert_yaxis()
    ax.grid(axis="x", color=GRID)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Order value (log scale)")
    frame(fig, "A typical Enterprise order is $1,232; SMB $99; Consumer $37",
          "Each dot is one order. Enterprise has only 40 orders and the widest spread", left=0.17)
    return fig


save(t03_good(), "G03", "t03", "clean", None, "every order shown on a log scale, medians labelled, n shown", [])


def t03_dynamite():
    fig, ax = fig_ax()
    g = o.groupby("segment").order_value_usd.agg(["mean", "sem"]).reindex(segs)
    ax.bar(range(3), g["mean"], yerr=g["sem"], color=ACCENT, width=0.55, capsize=8)
    ax.set_xticks(range(3), segs)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"${v:,.0f}"))
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    ax.set_ylabel("Average order value")
    frame(fig, "Enterprise orders are far larger on average", "Mean order value by segment, error bars show standard error")
    return fig


save(t03_dynamite(), "D11", "t03", "defect", "bar_of_means", "mean bars with SE whiskers hide skew, spread and Enterprise's n of 40", [])

# ---------------------------------------------------------------- t04 A/B
ab = pd.read_csv(DATA / "t04_ab_test_results.csv")
ctrl = ab.iloc[0]


def diff_ci(k1, n1, k0, n0):
    p1, p0 = k1 / n1, k0 / n0
    se = np.sqrt(p1 * (1 - p1) / n1 + p0 * (1 - p0) / n0)
    d = p1 - p0
    return d, d - 1.96 * se, d + 1.96 * se


def t04_good():
    fig, axes = plt.subplots(1, 2, figsize=(10, 6.25), dpi=160, sharey=True)
    variants = ab.variant[1:].tolist()
    for ax, col, name in zip(axes, ["conversions", "refund_requests"], ["Conversion (primary)\ncontrol 4.19%", "Refund requests (guardrail)\ncontrol 1.45%"]):
        for i, (_, row) in enumerate(ab.iloc[1:].iterrows()):
            d, lo, hi = diff_ci(row[col], row.users, ctrl[col], ctrl.users)
            bad = col == "refund_requests" and lo > 0
            good = col == "conversions" and lo > 0
            c = ACCENT if good else (ACCENT2 if bad else GREY)
            ax.hlines(i, lo * 100, hi * 100, color=c, lw=3)
            ax.scatter(d * 100, i, color=c, s=70, zorder=3)
            ax.text(hi * 100 + 0.05, i, f"{d * 100:+.2f}", va="center", fontsize=11.5, color=INK)
        ax.axvline(0, color=INK, lw=1)
        ax.set_title(name, loc="left", fontsize=13, color=INK)
        ax.set_xlim(-0.6, 1.5)
        ax.grid(axis="x", color=GRID)
        ax.set_axisbelow(True)
        ax.set_xlabel("Change vs control, points")
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(range(3), variants)
    axes[0].invert_yaxis()
    frame(fig, "Saved cards (B) lifted conversion 0.7 points; C raised refunds",
          "Difference from control in percentage points, with 95% intervals; about 48,000 users per arm", left=0.21, top=0.76, bottom=0.15)
    return fig


save(t04_good(), "G04", "t04", "clean", None, "differences from control with intervals, zero line, guardrail panel", [])


def t04_truncated():
    fig, ax = fig_ax()
    rate = ab.conversions / ab.users
    ax.bar(range(4), rate, color=ACCENT, width=0.55)
    ax.set_xticks(range(4), ab.variant)
    ax.set_ylim(0.04, 0.05)
    ax.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=1))
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    ax.set_ylabel("Conversion rate")
    frame(fig, "Conversion by variant", "Checkout experiment, all users")
    return fig


save(t04_truncated(), "D12", "t04", "defect", "bar_baseline_no_uncertainty", "bars start at 4%, no intervals, guardrail missing", ["bar_baseline"])

# ---------------------------------------------------------------- t05 channel mix
cr = pd.read_csv(DATA / "t05_channel_revenue.csv")
cp = cr.pivot(index="quarter", columns="channel", values="revenue_usd")
share = cp.div(cp.sum(axis=1), axis=0)


def t05_good():
    fig, ax = fig_ax()
    x = np.arange(len(share))
    for ch in share.columns:
        hot = {"Social": ACCENT, "Paid search": ACCENT2}.get(ch)
        ax.plot(x, share[ch], color=hot or GREY, lw=2.6 if hot else 1.5)
        ax.text(x[-1] + 0.3, share[ch].iloc[-1], f"{ch} {share[ch].iloc[-1]:.0%}", va="center", fontsize=12, color=hot or MUTED,
                fontweight="bold" if hot else "normal")
    ax.set_xticks(x[::4], [q[:4] for q in share.index[::4]])
    ax.set_xlim(-0.3, len(x) + 2.6)
    ax.set_ylim(0, 0.4)
    ax.yaxis.set_major_formatter(pct)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    ax.set_ylabel("Share of quarterly revenue")
    frame(fig, "Social rose from 5% to 22% of revenue; Paid search fell to 18%",
          "Share of revenue by channel, quarterly, 2022 Q1 to 2025 Q4")
    return fig


save(t05_good(), "G05", "t05", "clean", None, "share lines, two highlighted, end labels", [])


def t05_pies():
    fig, axes = plt.subplots(1, 4, figsize=(10, 6.25), dpi=160)
    yearly = cr.assign(year=cr.quarter.str[:4]).groupby(["year", "channel"]).revenue_usd.sum().unstack()
    for ax, (yr, row) in zip(axes, yearly.iterrows()):
        ax.pie(row, colors=plt.cm.tab10.colors[:5], startangle=90)
        ax.set_title(yr)
    fig.legend(yearly.columns, loc="lower center", ncol=5, frameon=False, bbox_to_anchor=(0.5, 0.07))
    frame(fig, "Revenue mix by channel", "Share of annual revenue, 2022 to 2025", top=0.82, bottom=0.16)
    return fig


save(t05_pies(), "D13", "t05", "defect", "pies_across_time", "four pies: the change in each channel's share is hard to compare", [])

# ---------------------------------------------------------------- t06 revenue and tickets
rt = pd.read_csv(DATA / "t06_revenue_tickets.csv", parse_dates=["month"])
rt["per_m"] = rt.support_tickets / (rt.revenue_usd / 1e6)


def t06_good():
    fig, ax = fig_ax()
    ax.plot(rt.month, rt.per_m, color=ACCENT, lw=2.6)
    base = rt.per_m[rt.month.dt.year < 2025].mean()
    ax.axhline(base, color=GREY, lw=1.2, ls="-")
    ax.text(rt.month.iloc[1], base - 45, f"2023-24 average: {base:.0f}", color=MUTED, fontsize=12)
    ax.text(rt.month.iloc[-1], rt.per_m.iloc[-1] + 10, f"{rt.per_m.iloc[-1]:.0f}", color=ACCENT, ha="center", fontsize=12, fontweight="bold")
    ax.set_ylim(0, 700)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    ax.set_ylabel("Support tickets per $1M of revenue")
    frame(fig, "Tickets per $1M of revenue rose about 40% during 2025",
          "Support tickets are outpacing revenue. Monthly tickets divided by revenue in $ millions, 2023 to 2025")
    return fig


save(t06_good(), "G06", "t06", "clean", None, "the ratio the question asks about, with a baseline", [])


def t06_dual():
    fig, ax = fig_ax()
    ax.plot(rt.month, rt.revenue_usd / 1e6, color=ACCENT, lw=2.4)
    ax.set_ylabel("Revenue ($M)", color=ACCENT)
    ax2 = ax.twinx()
    ax2.plot(rt.month, rt.support_tickets, color=ACCENT2, lw=2.4)
    ax2.set_ylabel("Support tickets", color=ACCENT2)
    ax2.spines["right"].set_visible(True)
    ax.grid(axis="y", color=GRID)
    frame(fig, "Tickets track revenue closely", "Monthly revenue and support tickets, Jan 2023 to Dec 2025", right=0.9)
    return fig


save(t06_dual(), "D06", "t06", "defect", "dual_axis", "two y-scales: the visual match depends on arbitrary axis ranges and hides the 2025 divergence", ["dual_axis"])

# ---------------------------------------------------------------- t07 NPS
n = pd.read_csv(DATA / "t07_nps_by_segment.csv")
n["change"] = n.nps_2025 - n.nps_2024
ns = n.sort_values("change").reset_index(drop=True)


def t07_chart(title):
    fig, ax = fig_ax()
    y = np.arange(len(ns))
    for yi, (_, row) in zip(y, ns.iterrows()):
        c = ACCENT2 if row.change < 0 else ACCENT
        ax.plot([row.nps_2024, row.nps_2025], [yi, yi], color=GREY, lw=2.5, zorder=1)
        ax.scatter(row.nps_2024, yi, color=GREY, s=55, zorder=2)
        ax.scatter(row.nps_2025, yi, color=c, s=70, zorder=3)
        ax.text(max(row.nps_2024, row.nps_2025) + 1.2, yi, f"{row.change:+d}", va="center", fontsize=11.5, color=c)
    ax.set_yticks(y, ns.segment)
    ax.set_xlim(15, 50)
    ax.grid(axis="x", color=GRID)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Net Promoter Score")
    ax.scatter([], [], color=GREY, s=55, label="2024")
    ax.scatter([], [], color=ACCENT, s=70, label="2025 (up)")
    ax.scatter([], [], color=ACCENT2, s=70, label="2025 (down)")
    ax.legend(frameon=False, loc="lower right", fontsize=11.5)
    frame(fig, title, "NPS by segment, 2024 to 2025, sorted by change; 180 to 900 respondents per segment and year", left=0.27)
    return fig


save(t07_chart("NPS rose in 8 of 10 segments but fell 9 to 12 points in two"), "G07", "t07", "clean", None, "dumbbell sorted by change, decliners coloured", [])
save(t07_chart("NPS improved across every customer segment in 2025"), "D07", "t07", "defect", "title_contradicts_data", "title claims every segment improved; two fell sharply", [])

# ---------------------------------------------------------------- t08 Likert
lk = pd.read_csv(DATA / "t08_survey_likert.csv")
levels = ["Strongly disagree", "Disagree", "Neither agree nor disagree", "Agree", "Strongly agree"]
lp = lk.pivot(index="statement", columns="response", values="respondents")[levels]
lp = lp.div(lp.sum(axis=1), axis=0)
lp = lp.loc[(lp["Agree"] + lp["Strongly agree"] - lp["Disagree"] - lp["Strongly disagree"]).sort_values().index]
LK_COL = ["#b45309", "#f3b27a", "#d9dde2", "#8fb8ea", "#1f5fae"]


def t08_chart(white_labels: bool):
    fig, ax = fig_ax()
    y = np.arange(len(lp))
    left = -(lp["Strongly disagree"] + lp["Disagree"] + lp["Neither agree nor disagree"] / 2)
    for lvl, col in zip(levels, LK_COL):
        ax.barh(y, lp[lvl], left=left, color=col, height=0.62, edgecolor="white", lw=1)
        for yi, l0, v in zip(y, left, lp[lvl]):
            if v > 0.06 and lvl != "Neither agree nor disagree":
                dark_fill = col in ("#b45309", "#1f5fae")
                tc = "white" if (white_labels or dark_fill) else INK
                ax.text(l0 + v / 2, yi, f"{v:.0%}", ha="center", va="center", fontsize=11, color=tc)
        left = left + lp[lvl]
    ax.axvline(0, color=INK, lw=1)
    ax.set_yticks(y, [s if len(s) < 34 else s[:32].rsplit(" ", 1)[0] + "\n" + s[len(s[:32].rsplit(" ", 1)[0]) + 1 :] for s in lp.index])
    ax.set_xlim(-0.75, 0.95)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{abs(v):.0%}"))
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Share of respondents (disagree to the left, agree to the right)")
    for lvl, col, xx in zip(levels, LK_COL, [-0.74, -0.47, -0.2, 0.33, 0.6]):
        pass
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in LK_COL]
    fig.legend(handles, levels, ncol=5, frameon=False, loc="upper left", bbox_to_anchor=(0.005, 0.86), fontsize=11.5)
    frame(fig, "Pricing is the one statement most customers disagree with",
          "Agreement with six statements, 1,240 respondents per statement, sorted by net agreement", left=0.31, top=0.76, bottom=0.14)
    return fig


save(t08_chart(False), "G08", "t08", "clean", None, "diverging stacked bars sorted by net agreement", [])
save(t08_chart(True), "D14", "t08", "defect", "low_contrast_labels", "white value labels on light segments", ["text_contrast"])

# ---------------------------------------------------------------- t09 heatmap
h = pd.read_csv(DATA / "t09_hourly_orders.csv")
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def t09_chart(cmap="Blues", order=days):
    fig, ax = fig_ax()
    m = h.pivot(index="day_of_week", columns="hour", values="orders").reindex(order)
    im = ax.imshow(m.values, aspect="auto", cmap=cmap, vmin=0)
    ax.set_yticks(range(7), [d[:3] for d in order])
    ax.set_xticks(range(0, 24, 3), [f"{x:02d}:00" for x in range(0, 24, 3)])
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    cb = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.02)
    cb.set_label("Orders per hour")
    cb.outline.set_visible(False)
    frame(fig, "Orders peak at weekday lunchtime and on Sunday evening",
          "Orders by day of week and hour of day, one typical week", left=0.08, right=0.9)
    return fig


save(t09_chart(), "G09", "t09", "clean", None, "sequential single-hue map, natural day order, colour scale", [])
save(t09_chart(cmap="jet"), "D08", "t09", "defect", "rainbow_colormap", "jet colour map: false bands, fails for CVD and grayscale", ["colormap_rainbow"])
save(t09_chart(order=sorted(days)), "D09", "t09", "defect", "alphabetical_days", "days sorted alphabetically, breaking the weekly pattern", [])

# ---------------------------------------------------------------- t10 correlations
cm_df = pd.read_csv(DATA / "t10_customer_metrics.csv")
order = ["tenure_months", "monthly_spend_usd", "sessions_per_week", "pages_per_session", "support_tickets_90d", "churn_risk_score", "nps_score", "discount_rate"]
pretty = {"tenure_months": "Tenure", "monthly_spend_usd": "Monthly spend", "sessions_per_week": "Sessions / week", "pages_per_session": "Pages / session",
          "support_tickets_90d": "Support tickets", "churn_risk_score": "Churn risk", "nps_score": "NPS", "discount_rate": "Discount rate"}
corr = cm_df[order].corr()


def t10_good():
    fig, ax = fig_ax()
    c = corr.to_numpy().copy()
    mask = np.triu(np.ones_like(c, dtype=bool))
    c[mask] = np.nan
    im = ax.imshow(c, cmap="RdBu_r", vmin=-1, vmax=1)
    for i in range(len(order)):
        for j in range(i):
            v = corr.iloc[i, j]
            cell = im.cmap(im.norm(v))
            ink = "white" if contrast_ratio(cell, "white") > contrast_ratio(cell, INK) else INK
            ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=11.5, color=ink)
    labels = [pretty[o] for o in order]
    ax.set_xticks(range(len(order) - 1), labels[:-1], rotation=30, ha="right")
    ax.set_yticks(range(1, len(order)), labels[1:])
    ax.set_xlim(-0.5, len(order) - 1.5)
    ax.set_ylim(len(order) - 0.5, 0.5)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02)
    cb.set_label("Pearson correlation")
    cb.outline.set_visible(False)
    frame(fig, "Support tickets go with lower NPS and higher churn risk",
          "Pairwise correlations, 1,200 customers. Tenure, spend and sessions also move together", left=0.05, right=0.9, bottom=0.17)
    return fig


save(t10_good(), "G10", "t10", "clean", None, "lower triangle, diverging map centred on zero, grouped order", [])


def t10_uncentred():
    fig, ax = fig_ax()
    im = ax.imshow(corr.to_numpy(), cmap="coolwarm", vmin=float(corr.min().min()), vmax=1)
    for i in range(len(order)):
        for j in range(len(order)):
            ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", fontsize=10)
    ax.set_xticks(range(len(order)), order, rotation=45, ha="right")
    ax.set_yticks(range(len(order)), order)
    fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02)
    frame(fig, "Correlation matrix", "Customer metrics", left=0.05, right=0.9, bottom=0.2)
    return fig


save(t10_uncentred(), "D10", "t10", "defect", "uncentred_diverging_map", "diverging map's white sits at about 0.25, so weak positives look negative-ish blue", ["colormap_not_centred"])

(OUT / "manifest.json").write_text(json.dumps(MANIFEST, indent=1))
print(len(MANIFEST), "charts:", ", ".join(m["id"] for m in MANIFEST))
