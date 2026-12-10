"""t08: Customer survey agreement (diverging stacked bars, neutral shown separately).

Run from the job folder:
    uv run --with pandas --with matplotlib python out/t08.py
"""

import logging
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)  # silence fallback-font noise

# ---- House style (same block in every chart script) -------------------------
def oklch(L: float, C: float, h: float) -> str:
    """OKLCH -> sRGB hex, clipped to gamut."""
    a, b = C * np.cos(np.radians(h)), C * np.sin(np.radians(h))
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_**3, m_**3, s_**3
    lin = np.array([
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    ])
    srgb = np.where(lin <= 0.0031308, 12.92 * lin, 1.055 * np.abs(lin) ** (1 / 2.4) - 0.055)
    return "#" + "".join(f"{round(v * 255):02x}" for v in np.clip(srgb, 0, 1))


INK = oklch(0.25, 0.012, 265)
TEXT2 = oklch(0.47, 0.012, 265)
TEXT3 = oklch(0.60, 0.010, 265)
GRID = oklch(0.93, 0.004, 265)
RULE = oklch(0.72, 0.008, 265)
MUTED = oklch(0.85, 0.008, 265)
BLUE = oklch(0.50, 0.135, 258)
ORANGE = oklch(0.66, 0.155, 45)
ORANGE_TEXT = oklch(0.54, 0.150, 40)

plt.rcParams.update({
    "font.family": ["Avenir Next", "Helvetica Neue", "Arial", "DejaVu Sans"],
    "font.size": 9,
    "text.color": INK,
    "axes.edgecolor": RULE,
    "axes.labelcolor": TEXT2,
    "axes.linewidth": 0.8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.color": RULE,
    "ytick.color": RULE,
    "xtick.labelcolor": TEXT2,
    "ytick.labelcolor": TEXT2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "grid.color": GRID,
    "grid.linewidth": 0.8,
    "savefig.dpi": 200,
    "text.parse_math": False,  # "$" is currency here, never mathtext
})
LEFT = 0.04  # shared left edge for title, subtitle and footer


def frame(title: str, subtitle: str, note: str) -> plt.Figure:
    """1600 x 1000 px canvas with headline, subtitle and footnote."""
    fig = plt.figure(figsize=(8, 5), dpi=200)
    fig.text(LEFT, 0.95, title, size=14.5, weight=600, va="top")
    fig.text(LEFT, 0.878, subtitle, size=9.5, color=TEXT2, va="top", linespacing=1.15)
    fig.text(LEFT, 0.03, note, size=7.5, color=TEXT3, va="bottom", linespacing=1.1)
    return fig
# -----------------------------------------------------------------------------



SCALE = ["Strongly disagree", "Disagree", "Neither agree nor disagree", "Agree", "Strongly agree"]
COLORS = {
    "Strongly disagree": oklch(0.60, 0.160, 42),
    "Disagree": oklch(0.82, 0.075, 50),
    "Neither agree nor disagree": MUTED,
    "Agree": oklch(0.80, 0.065, 252),
    "Strongly agree": BLUE,
}
DARK = {"Strongly disagree", "Strongly agree"}  # segments that need white labels

df = pd.read_csv(ROOT / "data" / "t08_survey_likert.csv")
counts = df.pivot(index="statement", columns="response", values="respondents")[SCALE]
pct = counts.div(counts.sum(axis=1), axis=0) * 100
pct["agree"] = pct.Agree + pct["Strongly agree"]
pct["disagree"] = pct.Disagree + pct["Strongly disagree"]
pct = pct.sort_values("agree")  # most agreement ends up on top
n = counts.sum(axis=1)
worst = pct.disagree.idxmax()

top3 = pct.agree.nlargest(3)
fig = frame(
    "Most customers find the new pricing hard to understand",
    f"Agreement with six statements, {n.min():,} respondents each. {pct.disagree[worst]:.0f}% "
    "disagree that the new pricing is easy to understand,\nwhile delivery, app navigation and "
    f"recommending the service each draw about {top3.mean():.0f}% agreement.",
    "Percentages may not sum to 100 because of rounding.   Data: t08_survey_likert.csv",
)
ax = fig.add_axes([0.35, 0.12, 0.47, 0.6])
nax = fig.add_axes([0.865, 0.12, 0.095, 0.6], sharey=ax)  # neutral answers, kept off the axis
y = np.arange(len(pct))


def segment(axis, left: np.ndarray, width: np.ndarray, response: str) -> None:
    axis.barh(y, width, left=left, height=0.64, color=COLORS[response], lw=0)
    for yi, (l, w) in enumerate(zip(left, width)):
        if w >= 5:  # label only segments wide enough to hold the number
            axis.text(l + w / 2, yi, f"{w:.0f}", ha="center", va="center", size=7.5,
                      color="white" if response in DARK else INK)


# Disagree stacks leftwards from zero, agree stacks rightwards.
segment(ax, -pct.Disagree.to_numpy(), pct.Disagree.to_numpy(), "Disagree")
segment(ax, -pct.disagree.to_numpy(), pct["Strongly disagree"].to_numpy(), "Strongly disagree")
segment(ax, np.zeros(len(pct)), pct.Agree.to_numpy(), "Agree")
segment(ax, pct.Agree.to_numpy(), pct["Strongly agree"].to_numpy(), "Strongly agree")
segment(nax, np.zeros(len(pct)), pct["Neither agree nor disagree"].to_numpy(),
        "Neither agree nor disagree")

for yi, (_, r) in enumerate(pct.iterrows()):
    ax.text(-r.disagree - 1.5, yi, f"{r.disagree:.0f}%", ha="right", va="center", size=9,
            weight=600, color=ORANGE_TEXT)
    ax.text(r.agree + 1.5, yi, f"{r.agree:.0f}%", ha="left", va="center", size=9, weight=600,
            color=BLUE)

ax.axvline(0, color=INK, lw=1)
ax.set_xlim(-72, 86)
ax.set_ylim(-0.5, len(pct) - 0.45)
ax.set_yticks(y, [textwrap.fill(s, 30) for s in pct.index], size=8.5, color=INK,
              linespacing=1.05)
ax.tick_params(axis="y", length=0, pad=10)
nax.set_xlim(0, 32)
nax.tick_params(axis="y", left=False, labelleft=False)
for a in (ax, nax):
    a.set_xticks([])
    a.spines[["left", "bottom"]].set_visible(False)

# Legend under the subtitle, in scale order; the neutral panel carries its own header.
fig.legend(
    handles=[Patch(color=COLORS[r], label=r) for r in SCALE if r != "Neither agree nor disagree"],
    loc="upper left", bbox_to_anchor=(LEFT - 0.012, 0.795), ncol=4, frameon=False, fontsize=8,
    handlelength=1.0, handleheight=0.9, handletextpad=0.5, columnspacing=1.6, labelcolor=TEXT2,
)
nax.text(0, len(pct) - 0.3, "Neither agree\nnor disagree", va="bottom", size=7.5, color=TEXT2,
         linespacing=1.05)

fig.savefig(ROOT / "out" / "t08.png", facecolor="white")
