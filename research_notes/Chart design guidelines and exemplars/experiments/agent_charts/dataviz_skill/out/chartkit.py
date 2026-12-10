"""Shared house style for the tNN.py chart scripts.

Every chart is laid out on an 800 x 500 "CSS px" canvas and rendered at 2x
(figsize 8 x 5 in, 200 dpi -> 1600 x 1000 PNG), so the dataviz skill's pixel
specs (2px lines, 24px bar cap, 4px corners, 2px surface gaps) apply as written.
Layout helpers therefore take positions in CSS px measured from the top-left.

Colors are the skill's reference palette (references/palette.md). The red arm
of the diverging scale is derived in OKLCH: each step copies the lightness and
chroma of the matching blue step at the red slot's hue, so both arms are equally
loud and the gray midpoint reads as "nothing".
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Iterable, Literal, Sequence

import matplotlib

matplotlib.use("Agg")
# The fallback font is variable (no Medium face); matplotlib warns per glyph lookup. Harmless.
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.colors import ListedColormap
from matplotlib.figure import Figure
from matplotlib.font_manager import FontProperties
from matplotlib.patches import PathPatch, Rectangle
from matplotlib.path import Path as MplPath
from matplotlib.textpath import TextToPath

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "out"

# -- canvas -----------------------------------------------------------------------
W, H = 800, 500  # CSS px
DPI = 200  # 2x render -> 1600 x 1000 px
PT_PER_PX = 0.72  # 1 CSS px = 1/100 in = 0.72 pt


def pt(px: float) -> float:
    """CSS px -> points (line widths, marker sizes, font sizes)."""
    return px * PT_PER_PX


# -- palette (light mode, references/palette.md) -------------------------------------
SURFACE = "#ffffff"
INK = "#191919"  # primary ink
INK_2 = "#666666"  # secondary ink: axis ticks, legend, subtitle, notes
GRID = "#e7e7e7"  # hairline gridline
AXIS = "#c2c2c2"  # baseline / axis
DEEMPH = "#c2c2c2"  # de-emphasis gray for context marks
ON_DARK = "#ffffff"  # label inside a dark fill
ON_LIGHT = "#0b0b0b"  # label inside a light fill
MIDPOINT = "#efefef"  # diverging neutral midpoint

SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]

STATUS = {"good": "#0aac23", "warning": "#fbb315", "serious": "#f18a59", "critical": "#dc3c3d"}

BLUE = {
    100: "#cce3fd", 150: "#b6d5f8", 200: "#9dc8f7", 250: "#84b9f3", 300: "#6aabf1",
    350: "#519ced", 400: "#338ced", 450: "#257de0", 500: "#2370cd", 550: "#1b64be",
    600: "#1757ac", 650: "#0f4a96", 700: "#0e3d7e",
}
# Same OKLCH L and C as the BLUE step of the same number, at the red slot's hue (24.8 deg).
RED = {
    100: "#fcd6d2", 150: "#f6c3be", 200: "#f4b0aa", 250: "#ee9b94", 300: "#ea8780",
    350: "#e3726b", 400: "#de5955", 450: "#d04947", 500: "#be403f", 550: "#af3535",
    600: "#9d2b2c", 650: "#892223", 700: "#721c1d",
}

# -- type scale (CSS px) -------------------------------------------------------------
TITLE, SUB, LABEL, SMALL, NOTE = 19, 14, 13, 12, 11
FONT = ["Helvetica Neue", "System Font"]  # system sans; the second covers arrows/triangles
MEDIUM = 500

plt.rcParams.update({
    "font.family": FONT,
    "font.size": pt(LABEL),
    "text.parse_math": False,  # labels carry "$"; never let a pair of them turn into mathtext
    "text.color": INK,
    "axes.unicode_minus": True,
    "axes.facecolor": SURFACE,
    "figure.facecolor": SURFACE,
    "savefig.facecolor": SURFACE,
    "axes.edgecolor": AXIS,
    "axes.linewidth": pt(1),
    "xtick.color": INK_2,
    "ytick.color": INK_2,
    "xtick.labelcolor": INK_2,
    "ytick.labelcolor": INK_2,
    "xtick.labelsize": pt(SMALL),
    "ytick.labelsize": pt(SMALL),
    "lines.solid_capstyle": "round",
    "lines.solid_joinstyle": "round",
    "path.simplify": False,
})


# -- figure & layout --------------------------------------------------------------
def new_figure() -> Figure:
    return plt.figure(figsize=(W / 100, H / 100), dpi=DPI)


def fx(x: float) -> float:
    return x / W


def fy(y: float) -> float:
    """Top-down CSS px -> figure fraction."""
    return 1 - y / H


def add_axes(fig: Figure, left: float, top: float, width: float, height: float) -> Axes:
    """Axes placed in CSS px from the canvas's top-left corner."""
    return fig.add_axes((fx(left), fy(top + height), width / W, height / H))


_t2p = TextToPath()


def text_width(s: str, size: float, weight: int | str = "normal") -> float:
    """Rendered width of a single-line string, in CSS px."""
    prop = FontProperties(family=FONT, size=pt(size), weight=weight)
    w, _, _ = _t2p.get_text_width_height_descent(s, prop, ismath=False)
    return w / PT_PER_PX


def wrap(s: str, max_px: float, size: float, weight: int | str = "normal") -> list[str]:
    """Greedy word wrap by measured width."""
    lines: list[str] = []
    for para in s.split("\n"):
        cur = ""
        for word in para.split(" "):
            trial = f"{cur} {word}".strip()
            if cur and text_width(trial, size, weight) > max_px:
                lines.append(cur)
                cur = word
            else:
                cur = trial
        lines.append(cur)
    return lines


def text_block(
    fig: Figure, x: float, y: float, s: str, *, size: float, max_px: float,
    color: str = INK, weight: int | str = "normal", line_height: float = 1.32,
) -> float:
    """Wrapped text whose first line's top sits at y (CSS px). Returns the y below the block."""
    lines = wrap(s, max_px, size, weight)
    step = size * line_height
    for i, line in enumerate(lines):
        fig.text(fx(x), fy(y + i * step), line, ha="left", va="top",
                 fontsize=pt(size), color=color, fontweight=weight)
    return y + len(lines) * step


MARGIN = 32  # canvas side margin, CSS px


def header(fig: Figure, title: str, subtitle: str, *, max_px: float = W - 2 * MARGIN) -> float:
    """Title (takeaway) + subtitle (what is plotted). Returns the y where content can start."""
    y = text_block(fig, MARGIN, 24, title, size=TITLE, max_px=max_px, weight=MEDIUM, line_height=1.22)
    y = text_block(fig, MARGIN, y + 6, subtitle, size=SUB, max_px=max_px, color=INK_2)
    return y


def footer(fig: Figure, note: str, *, max_px: float = W - 2 * MARGIN) -> None:
    """Notes anchored to the bottom margin, growing upward."""
    lines = wrap(note, max_px, NOTE)
    step = NOTE * 1.32
    top = H - 16 - len(lines) * step
    text_block(fig, MARGIN, top, note, size=NOTE, max_px=max_px, color=INK_2)


def save(fig: Figure, name: str) -> Path:
    path = OUT / f"{name}.png"
    fig.savefig(path, dpi=DPI)  # no bbox_inches: keep the exact 1600 x 1000 canvas
    plt.close(fig)
    return path


# -- axes chrome -------------------------------------------------------------------
def clean_axes(ax: Axes, grid: Literal["x", "y", "none"] = "y") -> None:
    """Recessive chrome: no box, solid hairline grid, quiet ticks."""
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0, pad=pt(6))
    if grid != "none":
        ax.grid(True, axis=grid, color=GRID, linewidth=pt(1), linestyle="-")
        ax.set_axisbelow(True)


def px_to_data(ax: Axes) -> tuple[float, float]:
    """Data units per CSS px along x and y (call after limits are final)."""
    bbox = ax.get_position()
    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    return abs(x1 - x0) / (bbox.width * W), abs(y1 - y0) / (bbox.height * H)


# -- marks --------------------------------------------------------------------------
Corner = Literal["tl", "tr", "br", "bl"]
_K = 0.5522847498  # cubic Bezier quarter-circle constant


def rounded_rect(
    x0: float, y0: float, x1: float, y1: float, rx: float, ry: float, corners: Iterable[Corner],
) -> MplPath:
    """Rectangle with circular-looking corners (rx, ry in data units) on the named corners only."""
    xl, xr = min(x0, x1), max(x0, x1)
    yb, yt = min(y0, y1), max(y0, y1)
    rx = min(rx, (xr - xl) / 2)
    ry = min(ry, (yt - yb) / 2)
    cs = set(corners)
    verts: list[tuple[float, float]] = []
    codes: list[int] = []

    def move(p: tuple[float, float]) -> None:
        verts.append(p)
        codes.append(MplPath.MOVETO)

    def line(p: tuple[float, float]) -> None:
        verts.append(p)
        codes.append(MplPath.LINETO)

    def arc(c1: tuple[float, float], c2: tuple[float, float], p: tuple[float, float]) -> None:
        verts.extend([c1, c2, p])
        codes.extend([MplPath.CURVE4] * 3)

    # walk counter-clockwise from bottom-left
    if "bl" in cs:
        move((xl, yb + ry))
        arc((xl, yb + ry * (1 - _K)), (xl + rx * (1 - _K), yb), (xl + rx, yb))
    else:
        move((xl, yb))
    if "br" in cs:
        line((xr - rx, yb))
        arc((xr - rx * (1 - _K), yb), (xr, yb + ry * (1 - _K)), (xr, yb + ry))
    else:
        line((xr, yb))
    if "tr" in cs:
        line((xr, yt - ry))
        arc((xr, yt - ry * (1 - _K)), (xr - rx * (1 - _K), yt), (xr - rx, yt))
    else:
        line((xr, yt))
    if "tl" in cs:
        line((xl + rx, yt))
        arc((xl + rx * (1 - _K), yt), (xl, yt - ry * (1 - _K)), (xl, yt - ry))
    else:
        line((xl, yt))
    verts.append(verts[0])
    codes.append(MplPath.CLOSEPOLY)
    return MplPath(verts, codes)


def add_shape(ax: Axes, path: MplPath, color: str, zorder: float = 2) -> PathPatch:
    patch = PathPatch(path, facecolor=color, edgecolor="none", linewidth=0, zorder=zorder)
    ax.add_patch(patch)
    return patch


def hbar(ax: Axes, y: float, x0: float, x1: float, thick_px: float, color: str,
         round_end: bool = True, zorder: float = 2) -> None:
    """Horizontal bar: square at the baseline x0, 4px rounded data end at x1."""
    dx, dy = px_to_data(ax)
    h = thick_px * dy / 2
    corners: list[Corner] = (["tr", "br"] if x1 >= x0 else ["tl", "bl"]) if round_end else []
    add_shape(ax, rounded_rect(x0, y - h, x1, y + h, 4 * dx, 4 * dy, corners), color, zorder)


def vbar(ax: Axes, x: float, y0: float, y1: float, thick_px: float, color: str,
         round_end: bool = True, zorder: float = 2) -> None:
    """Column: square at the baseline y0, 4px rounded data end at y1."""
    dx, dy = px_to_data(ax)
    w = thick_px * dx / 2
    corners: list[Corner] = (["tl", "tr"] if y1 >= y0 else ["bl", "br"]) if round_end else []
    add_shape(ax, rounded_rect(x - w, y0, x + w, y1, 4 * dx, 4 * dy, corners), color, zorder)


def dot(ax: Axes, x: float | Sequence[float], y: float | Sequence[float], color: str,
        fill_px: float = 8, zorder: float = 4) -> None:
    """Marker with an 8px fill and a 2px surface ring (ring drawn outside the fill)."""
    ring = 2
    ax.plot(x, y, "o", ms=pt(fill_px + ring), mfc=color, mec=SURFACE, mew=pt(ring),
            zorder=zorder, clip_on=False, linestyle="none")


def icon_label(ax: Axes, x: float, y: float, icon: str, icon_color: str, text: str, *,
               dy_px: float, size: float, color: str) -> None:
    """Status icon (colored) + label (ink), centred as one unit under/over (x, y).

    The words never wear the status color; the icon beside them does. A surface
    knockout keeps gridlines from running through the text.
    """
    gap = 4
    iw, tw = text_width(icon, size), text_width(text, size)
    start = -(iw + gap + tw) / 2
    knock = dict(boxstyle="square,pad=0.15", fc=SURFACE, ec="none")
    ax.annotate(text, (x, y), xytext=(pt(start + iw + gap), pt(dy_px)), textcoords="offset points",
                ha="left", va="top", fontsize=pt(size), color=color, zorder=5, bbox=knock,
                annotation_clip=False)
    ax.annotate(icon, (x, y), xytext=(pt(start), pt(dy_px)), textcoords="offset points",
                ha="left", va="top", fontsize=pt(size), color=icon_color, zorder=6, bbox=knock,
                annotation_clip=False)


# -- legends ------------------------------------------------------------------------
Key = Literal["rect", "line", "dot"]


def legend_row(fig: Figure, x: float, y: float, items: Sequence[tuple[str, str, Key]],
               size: float = SMALL, gap: float = 18) -> float:
    """One-row legend; y is the row's vertical center (CSS px). Returns the right edge."""
    for label, color, key in items:
        if key == "rect":
            fig.patches.append(Rectangle((fx(x), fy(y + 5)), 10 / W, 10 / H, transform=fig.transFigure,
                                         facecolor=color, edgecolor="none"))
            kw = 10
        elif key == "line":
            fig.add_artist(plt.Line2D([fx(x), fx(x + 16)], [fy(y), fy(y)], transform=fig.transFigure,
                                      color=color, lw=pt(2), solid_capstyle="round"))
            kw = 16
        else:
            fig.add_artist(plt.Line2D([fx(x + 5)], [fy(y)], transform=fig.transFigure, marker="o",
                                      ms=pt(10), mfc=color, mec=SURFACE, mew=pt(2), linestyle="none"))
            kw = 10
        fig.text(fx(x + kw + 6), fy(y), label, ha="left", va="center_baseline", fontsize=pt(size), color=INK_2)
        x += kw + 6 + text_width(label, size) + gap
    return x - gap


# -- color math ---------------------------------------------------------------------
def _hex_rgb(h: str) -> np.ndarray:
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])


def _to_lin(c: np.ndarray) -> np.ndarray:
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def _to_srgb(c: np.ndarray) -> np.ndarray:
    c = np.clip(c, 0, 1)
    return np.where(c <= 0.0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - 0.055)


_M1 = np.array([[0.4122214708, 0.5363325363, 0.0514459929],
                [0.2119034982, 0.6806995451, 0.1073969566],
                [0.0883024619, 0.2817188376, 0.6299787005]])
_M2 = np.array([[0.2104542553, 0.7936177850, -0.0040720468],
                [1.9779984951, -2.4285922050, 0.4505937099],
                [0.0259040371, 0.7827717662, -0.8086757660]])


def oklab(h: str) -> np.ndarray:
    return _M2 @ np.cbrt(_M1 @ _to_lin(_hex_rgb(h)))


def _oklab_to_srgb(lab: np.ndarray) -> np.ndarray:
    lms = np.linalg.solve(_M2, lab) ** 3
    return _to_srgb(np.linalg.solve(_M1, lms))


def oklab_cmap(stops: Sequence[str], n: int = 256) -> ListedColormap:
    """Continuous colormap through `stops`, interpolated in OKLab (even spacing)."""
    labs = np.array([oklab(s) for s in stops])
    t = np.linspace(0, len(stops) - 1, n)
    i = np.minimum(t.astype(int), len(stops) - 2)
    f = (t - i)[:, None]
    mixed = labs[i] * (1 - f) + labs[i + 1] * f
    return ListedColormap([_oklab_to_srgb(m) for m in mixed])


def _apca_y(rgb: np.ndarray) -> float:
    y = float(np.dot([0.2126729, 0.7151522, 0.072175], rgb ** 2.4))
    return y if y >= 0.022 else y + (0.022 - y) ** 1.414


def apca(text_rgb: np.ndarray, bg_rgb: np.ndarray) -> float:
    """APCA Lc (0.0.98G), ported from the skill's validator; sign = polarity."""
    t, b = _apca_y(text_rgb), _apca_y(bg_rgb)
    if abs(b - t) < 0.0005:
        return 0.0
    c = 1.14 * (b ** 0.56 - t ** 0.57 if b > t else b ** 0.65 - t ** 0.62)
    return 0.0 if abs(c) < 0.1 else (c - np.sign(c) * 0.027) * 100


def label_on(fill_rgb: Sequence[float] | str) -> str:
    """White or near-black label for text set inside a fill, whichever APCA rates higher."""
    bg = _hex_rgb(fill_rgb) if isinstance(fill_rgb, str) else np.asarray(fill_rgb[:3], dtype=float)
    dark = abs(apca(_hex_rgb(ON_LIGHT), bg))
    light = abs(apca(_hex_rgb(ON_DARK), bg))
    return ON_LIGHT if dark >= light else ON_DARK


# -- number formats -------------------------------------------------------------------
MINUS = "−"


def signed(v: float, fmt: str = "{:.0f}", suffix: str = "") -> str:
    s = fmt.format(abs(v)) + suffix
    return ("+" if v > 0 else MINUS if v < 0 else "") + s


def compact(v: float) -> str:
    """1,284 / 12.9K / 4.2M style for axis ticks that reach 10,000."""
    a = abs(v)
    if a >= 1e6:
        return f"{v / 1e6:.1f}M".replace(".0M", "M")
    if a >= 1e4:
        return f"{v / 1e3:.0f}K"
    return f"{v:,.0f}"
