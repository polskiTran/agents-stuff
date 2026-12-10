"""t10: Correlations between customer metrics (lower-triangle diverging heatmap).

Run from the job folder:
    uv run --with pandas --with matplotlib python out/t10.py
"""

import logging
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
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



# Order groups related metrics: engagement block, then churn risk, then the experience block.
NAMES = {
    "tenure_months": "Tenure (months)",
    "monthly_spend_usd": "Monthly spend",
    "sessions_per_week": "Sessions per week",
    "pages_per_session": "Pages per session",
    "churn_risk_score": "Churn risk score",
    "support_tickets_90d": "Support tickets (90 days)",
    "nps_score": "NPS",
    "discount_rate": "Discount rate",
}
df = pd.read_csv(ROOT / "data" / "t10_customer_metrics.csv")[list(NAMES)]
corr = df.corr()  # Pearson, all rows

# Data check: impossible negatives, and churn scores outside the 0-1 range.
impossible = (df[["monthly_spend_usd", "sessions_per_week", "pages_per_session"]] < 0).any(axis=1)
churn_out = ~df.churn_risk_score.between(0, 1)
shift = (df[~impossible].corr() - corr).abs().to_numpy().max()

# Diverging OKLCH scale: equal lightness for equal |r|, orange below zero, blue above.
r = np.linspace(-1, 1, 257)
ramp = [oklch(0.975 - 0.42 * abs(v), 0.01 + 0.15 * abs(v), 45 if v < 0 else 258) for v in r]
cmap = ListedColormap(ramp)

c = corr["churn_risk_score"]
engagement = corr.loc["tenure_months", ["monthly_spend_usd", "sessions_per_week"]]
disc = corr["discount_rate"].drop("discount_rate").abs().max()


def fmt(v: float) -> str:
    return "0.00" if round(v, 2) == 0 else f"{v:+.2f}".replace("-", "−")


fig = frame(
    "Churn risk tracks support tickets, NPS and tenure, not discounts",
    f"Pearson correlations between eight customer metrics, {len(df):,} customers. Blue: the two "
    "metrics rise together.\nOrange: one rises as the other falls. Paler cells are weaker "
    "relationships.",
    f"Data check: {impossible.sum()} customers have impossible negative spend, sessions or pages "
    f"per session, and {churn_out.sum()} have a churn risk score outside 0–1. All rows are\n"
    f"included; dropping the {impossible.sum()} impossible rows moves no coefficient by more "
    f"than {np.ceil(shift * 100) / 100:.2f}.   Data: t10_customer_metrics.csv",
)

k = len(NAMES)
ax = fig.add_axes([0.235, 0.14, 0.375, 0.6])
grid = np.ma.masked_where(np.triu(np.ones((k, k), bool)), corr.to_numpy())[1:, :-1]
mesh = ax.pcolormesh(grid, cmap=cmap, vmin=-1, vmax=1, edgecolor="white", linewidth=1.5)
ax.invert_yaxis()
for i in range(k - 1):
    for j in range(i + 1):
        v = grid[i, j]
        # Dark text reads on every cell (the darkest cell is still mid-tone); near-zero recedes.
        ax.text(j + 0.5, i + 0.5, fmt(v), ha="center", va="center", size=7.5,
                color=INK if abs(v) >= 0.1 else TEXT3, weight=600 if abs(v) >= 0.3 else 400)

labels = list(NAMES.values())
ax.set_yticks(np.arange(k - 1) + 0.5, labels[1:], size=8.5, color=INK)
ax.set_xticks([])
ax.tick_params(length=0, pad=6)
# Column names sit on the empty diagonal, each just above its column's first cell.
for j, name in enumerate(labels[:-1]):
    ax.text(j + 0.08, j - 0.1, textwrap.fill(name, 18), ha="left", va="bottom", size=7.5,
            color=TEXT2, linespacing=1.05)
for side in ax.spines.values():
    side.set_visible(False)

# Color key heads the notes column on the right.
cax = fig.add_axes([0.665, 0.69, 0.2, 0.02])
cb = fig.colorbar(mesh, cax=cax, orientation="horizontal", ticks=[-1, -0.5, 0, 0.5, 1])
cb.outline.set_visible(False)
cax.set_xticklabels(["−1", "−0.5", "0", "+0.5", "+1"])
cax.tick_params(length=0, labelsize=7, pad=3)
cax.set_title("Correlation (r)", size=7.5, color=TEXT2, loc="left", pad=4)

# Reading notes, right of the matrix.
notes = [
    ("Churn risk", f"rises with support tickets ({fmt(c.support_tickets_90d)}) and falls with "
                   f"NPS ({fmt(c.nps_score)}), tenure ({fmt(c.tenure_months)}) and spend "
                   f"({fmt(c.monthly_spend_usd)})."),
    ("Engagement", f"metrics move together: tenure with spend ({fmt(engagement.monthly_spend_usd)}) "
                   f"and sessions ({fmt(engagement.sessions_per_week)})."),
    ("Discount rate", "is unrelated to every other metric, churn risk included "
                      f"(all within ±{disc:.2f})."),
]
y = 0.6
for head, body in notes:
    fig.text(0.665, y, head, size=8.5, weight=600, va="top")
    body_text = fig.text(0.665, y - 0.035, textwrap.fill(body, 44), size=8, color=TEXT2,
                         va="top", linespacing=1.1)
    y -= 0.075 + 0.033 * body_text.get_text().count("\n")

fig.savefig(ROOT / "out" / "t10.png", facecolor="white")
