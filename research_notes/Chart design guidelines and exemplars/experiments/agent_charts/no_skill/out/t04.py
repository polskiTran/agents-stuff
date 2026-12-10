"""t04: Checkout experiment readout (dot-and-interval chart of change vs control).

Run from the job folder:
    uv run --with pandas --with matplotlib python out/t04.py
"""

import logging
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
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



df = pd.read_csv(ROOT / "data" / "t04_ab_test_results.csv").set_index("variant")
control, variants = df.loc["Control"], df.drop("Control")


def lift(events: str) -> pd.DataFrame:
    """Relative change of events-per-user vs control, 95% CI via the log rate ratio."""
    p, p0 = variants[events] / variants.users, control[events] / control.users
    se = np.sqrt((1 - p) / variants[events] + (1 - p0) / control[events])
    log_rr = np.log(p / p0)
    return pd.DataFrame({
        "est": np.exp(log_rr) - 1,
        "lo": np.exp(log_rr - 1.96 * se) - 1,
        "hi": np.exp(log_rr + 1.96 * se) - 1,
    }) * 100


# Each panel: metric column, title, control baseline text, and which direction is "good".
PANELS = [
    ("conversions", "Conversion rate", "Primary metric", "converted", +1),
    ("refund_requests", "Refund requests per user", "Guardrail", "requested a refund", -1),
]
results = {col: lift(col) for col, *_ in PANELS}
b, c = results["conversions"].loc["B: saved cards"], results["refund_requests"].loc["C: urgency banner"]

fig = frame(
    f"Saved cards lifted conversion {b.est:.0f}% with no rise in refund requests",
    f"Change vs control with 95% confidence intervals, about {variants.users.mean() / 1000:.0f},000 "
    "users per arm.\nThe urgency banner also lifted conversion, but refund requests rose "
    f"{c.est:.0f}%, breaching the guardrail.",
    "Blue: significant improvement. Orange: significant harm. Gray: no detectable change. "
    "Refund requests are counted per user exposed,\nso the guardrail isn’t skewed by changes in "
    "conversion. Conclusions hold after a Bonferroni correction.   Data: t04_ab_test_results.csv",
)

labels = [v.split(": ")[0] + ": " + v.split(": ")[1].capitalize() for v in variants.index]
rows = np.arange(len(variants))[::-1]  # A on top
XLIM = (-22, 70)
for k, (col, name, role, verb, good) in enumerate(PANELS):
    left = 0.255 + k * 0.365
    ax = fig.add_axes([left, 0.2, 0.33, 0.445])
    res = results[col]
    base = control[col] / control.users

    for y, (variant, r) in zip(rows, res.iterrows()):
        significant = r.lo > 0 or r.hi < 0
        tone = (BLUE if np.sign(r.est) == good else ORANGE) if significant else RULE
        text_tone = {BLUE: BLUE, ORANGE: ORANGE_TEXT}.get(tone, TEXT2)
        ax.plot([r.lo, r.hi], [y, y], color=tone, lw=5, alpha=0.35, solid_capstyle="round")
        ax.plot(r.est, y, "o", ms=7.5, color=tone, mec="white", mew=1.2, zorder=3)
        note = "" if significant else ", not significant"
        backing = dict(boxstyle="square,pad=0.15", fc="white", ec="none")  # hides gridlines
        ax.text(r.hi + 2.2, y, f"{r.est:+.1f}%".replace("-", "−"), va="center", size=9,
                weight=600, color=text_tone, bbox=backing)
        ax.text(r.hi + 2.2, y - 0.3, f"{r.lo:+.0f}% to {r.hi:+.0f}%{note}".replace("-", "−"),
                va="center", size=7, color=TEXT3, bbox=backing)

    ax.axvline(0, color=INK, lw=1)
    ax.set_xlim(*XLIM)
    ax.set_ylim(-0.6, len(variants) - 0.4)
    ax.set_xticks([-20, 0, 20, 40], ["−20%", "0", "+20%", "+40%"])
    ax.grid(axis="x")
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0, pad=6)
    ax.set_xlabel("Change vs control", size=8, labelpad=6)
    ax.spines[["left"]].set_visible(False)
    ax.set_yticks(rows, labels if k == 0 else [], size=9.5, color=INK)
    ax.tick_params(axis="y", length=0, pad=10)
    if k == 0:  # align variant labels with the shared left edge
        for t in ax.get_yticklabels():
            t.set_horizontalalignment("left")
        ax.tick_params(axis="y", pad=(left - LEFT) * 8 * 72)

    # Panel header: metric name, its role, and the control baseline.
    fig.text(left, 0.725, name, size=10, weight=600, va="bottom")
    fig.text(left, 0.69, f"{role.upper()}  ·  Control: {base:.2%} of users {verb}", size=7.5,
             color=TEXT3, va="bottom")

fig.savefig(ROOT / "out" / "t04.png", facecolor="white")
