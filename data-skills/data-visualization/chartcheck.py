# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib", "numpy", "scipy"]
# ///
"""chartcheck: lint the matplotlib figures a plotting script saves.

Runs a script with `Figure.savefig` patched, so every figure is inspected at the
moment it is saved (the real file is still written). Checks work on what the
renderer actually draws, so tick labels outside the view and hidden artists are
ignored. Covers matplotlib, seaborn and pandas plots; not plotly or Vega.

Usage (add a --with for each package the chart script imports):
  uv run --with pandas chartcheck.py CHART.py [--medium doc|slide] [--cwd DIR] [--json OUT.json]

--medium is where the chart will be shown: doc, a 6.5 in column (the default),
or slide, a 10 in content area. Text size is judged at that width.

Severities: fail = the chart misleads or cannot be read; warn = likely problem,
needs a look; info = reported for a human or fresh reader to judge.
Exits 1 when any check fails, a figure cannot be checked, or no figure is saved.
"""

from __future__ import annotations

import argparse
import contextlib
import itertools
import json
import os
import re
import runpy
import sys
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import TypedDict, cast

os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_agg import FigureCanvasAgg, RendererAgg
from matplotlib.collections import Collection, LineCollection, PathCollection, QuadMesh
from matplotlib.colors import Normalize, to_hex, to_rgba
from matplotlib.container import BarContainer, ErrorbarContainer
from matplotlib.figure import Figure
from matplotlib.image import AxesImage
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Wedge
from matplotlib.text import Text
from matplotlib.ticker import (
    FormatStrFormatter,
    FuncFormatter,
    PercentFormatter,
    ScalarFormatter,
    StrMethodFormatter,
)
from scipy.ndimage import binary_dilation

# Thresholds, from the research behind the data-visualization skill.
MIN_PT_DOC = 7.0  # effective size when the figure is shown 6.5 in wide (a doc column)
MIN_PT_SLIDE = 14.0  # effective size when shown 10 in wide (a slide's content area)
DOC_WIDTH_IN, SLIDE_WIDTH_IN = 6.5, 10.0
MIN_TEXT_CONTRAST = 4.5  # WCAG 1.4.3 for normal text
MIN_CVD_DE = 6.0  # OKLab x100 under protan/deutan, below which two series collapse
MAX_SERIES_COLOURS = 8

# A tick label that is only a number, once currency signs and spaces are removed:
# sign, digits with thousands commas, decimals, then an optional unit.
TICK_NUMBER = re.compile(r"([+-]?\d[\d,]*(?:\.\d+)?)(%|pp|[kKMB])?")
TICK_UNIT = {"k": 1e3, "K": 1e3, "M": 1e6, "B": 1e9}
# Formatters that write each tick's own value; fixed, category and date labels are
# names, not values, so the tick-rounding check leaves them alone.
VALUE_FORMATTERS = (
    ScalarFormatter,
    PercentFormatter,
    StrMethodFormatter,
    FormatStrFormatter,
    FuncFormatter,
)

# A source note: "Source:" or "Sources:" anywhere in a text line, or "Data:" or
# "Data source:" opening one, so prose such as "the raw data: ..." does not count.
SOURCE_NOTE = re.compile(
    r"\bsources?\s*:|^\s*data(\s+sources?)?\s*:", re.IGNORECASE | re.MULTILINE
)

# Ordinal labels with a known order, matched on their first three letters.
WEEKDAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")
MONTHS = (
    "jan",
    "feb",
    "mar",
    "apr",
    "may",
    "jun",
    "jul",
    "aug",
    "sep",
    "oct",
    "nov",
    "dec",
)

MACHADO = {
    "protan": np.array(
        [
            [0.152286, 1.052583, -0.204868],
            [0.114503, 0.786281, 0.099216],
            [-0.003882, -0.048116, 1.051998],
        ]
    ),
    "deutan": np.array(
        [
            [0.367322, 0.860646, -0.227968],
            [0.280085, 0.672501, 0.047413],
            [-0.011820, 0.042940, 0.968881],
        ]
    ),
}


@dataclass
class Finding:
    check: str
    severity: str  # fail | warn | info
    message: str
    evidence: dict = field(default_factory=dict)


# --- colour helpers ---------------------------------------------------------


def _lin(rgb: np.ndarray) -> np.ndarray:
    return np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)


def _oklab(lin: np.ndarray) -> np.ndarray:
    m1 = np.array(
        [
            [0.4122214708, 0.5363325363, 0.0514459929],
            [0.2119034982, 0.6806995451, 0.1073969566],
            [0.0883024619, 0.2817188376, 0.6299787005],
        ]
    )
    m2 = np.array(
        [
            [0.2104542553, 0.7936177850, -0.0040720468],
            [1.9779984951, -2.4285922050, 0.4505937099],
            [0.0259040371, 0.7827717662, -0.8086757660],
        ]
    )
    return m2 @ np.cbrt(m1 @ lin)


def oklab(rgb: tuple[float, ...], kind: str | None = None) -> np.ndarray:
    lin = _lin(np.asarray(rgb[:3], dtype=float))
    if kind:
        lin = np.clip(MACHADO[kind] @ lin, 0, 1)
    return _oklab(lin)


def cvd_de(a, b) -> float:
    return 100 * min(float(np.linalg.norm(oklab(a, k) - oklab(b, k))) for k in MACHADO)


def chroma(rgb) -> float:
    _, a, b = oklab(rgb)
    return float(np.hypot(a, b))


def rel_lum(rgb) -> float:
    r, g, b = _lin(np.asarray(rgb[:3], dtype=float))
    return float(0.2126 * r + 0.7152 * g + 0.0722 * b)


def wcag(a, b) -> float:
    hi, lo = sorted([rel_lum(a), rel_lum(b)], reverse=True)
    return (hi + 0.05) / (lo + 0.05)


class CmapProfile(TypedDict):
    kind: str  # sequential | diverging | non-monotonic (rainbow-like)
    lightness_turns: int
    extreme_at: float  # where along the map lightness peaks or bottoms out, 0 to 1
    chroma_at_extreme: float
    L_range: list[float]


def cmap_profile(cmap) -> CmapProfile:
    """Classify a colormap by its lightness profile, so renamed maps still classify."""
    xs = np.linspace(0, 1, 101)
    L = np.array([oklab(cmap(x))[0] for x in xs])
    d = np.diff(L)
    signs = np.sign(d[np.abs(d) > 0.002])
    turns = int(np.sum(signs[1:] != signs[:-1])) if len(signs) else 0
    ext = (
        int(np.argmax(L)) if L[len(L) // 2] > (L[0] + L[-1]) / 2 else int(np.argmin(L))
    )
    pos = xs[ext]
    mid_chroma = chroma(cmap(pos))
    if turns == 0:
        kind = "sequential"
    elif turns == 1 and 0.3 <= pos <= 0.7 and mid_chroma < 0.1:
        kind = "diverging"  # dark-light-dark (or the reverse) through a near-neutral middle
    else:
        kind = "non-monotonic (rainbow-like)"
    return {
        "kind": kind,
        "lightness_turns": turns,
        "extreme_at": round(float(pos), 2),
        "chroma_at_extreme": round(mid_chroma, 3),
        "L_range": [round(float(L.min()), 2), round(float(L.max()), 2)],
    }


# --- rendering helpers --------------------------------------------------------


class _Recorder:
    """Patch Text.draw to learn which Text artists the figure draws.

    Axes draw only the tick labels inside the view, so labels a reader never sees are
    left out. Hooked at Text.draw because the renderer's draw_text is not told which
    artist a multi-line text belongs to.
    """

    def __init__(self):
        self.drawn: list[Text] = []

    def __enter__(self):
        self._orig = Text.draw
        rec = self

        def draw(text, renderer):
            if text not in rec.drawn:
                rec.drawn.append(text)
            return rec._orig(text, renderer)

        Text.draw = draw  # ty: ignore[invalid-assignment]
        return self

    def __exit__(self, *exc):
        Text.draw = self._orig


def _mask(fig: Figure, artists) -> np.ndarray:
    """Pixels the artists cover, drawn alone on a blank canvas the figure's size."""
    w, h = fig.canvas.get_width_height()
    r = RendererAgg(w, h, fig.dpi)
    for a in artists:
        # Some artists cannot draw outside their figure's own draw pass; they add no pixels.
        with contextlib.suppress(Exception):
            a.draw(r)
    return np.asarray(r.buffer_rgba())[..., 3] > 0


def _rgb(fig: Figure) -> np.ndarray:
    """The figure as last drawn, as RGB floats; check_figure gives every figure an Agg canvas."""
    canvas = cast("FigureCanvasAgg", fig.canvas)
    return np.asarray(canvas.buffer_rgba())[..., :3] / 255.0


def _is_colorbar(ax) -> bool:
    return hasattr(ax, "_colorbar") or ax.get_label() == "<colorbar>"


def _is_scale_strip(ax) -> bool:
    """A hand-made colour scale: an axes showing a 1-by-N (or N-by-1) monotonic ramp image."""
    for im in ax.get_images():
        a = np.asarray(im.get_array(), dtype=float)
        if a.ndim == 2 and min(a.shape) == 1 and max(a.shape) >= 8:
            d = np.diff(a.ravel())
            if np.all(d >= 0) or np.all(d <= 0):
                return True
    return False


def _data_artists(ax):
    """The visible marks of an axes: lines, bars and other patches, collections, images."""
    return [
        c
        for c in ax.get_children()
        if c.get_visible()
        and (
            (isinstance(c, Line2D) and len(np.atleast_1d(c.get_xdata())) > 1)
            or (
                isinstance(c, Patch)
                and c is not ax.patch
                and c not in ax.spines.values()
            )
            or isinstance(c, (Collection, AxesImage))
        )
    ]


# --- the checks -------------------------------------------------------------


MEDIUM = "doc"  # doc | slide: the size the chart will be shown at decides the text-size verdict


def check_figure(fig: Figure, save_kwargs: dict) -> dict:
    findings: list[Finding] = []
    if not isinstance(fig.canvas, FigureCanvasAgg):
        FigureCanvasAgg(
            fig
        )  # a Figure made without pyplot has no pixel canvas until saved
    with _Recorder() as rec:
        fig.canvas.draw()
    full = _rgb(fig)
    H, W = full.shape[:2]

    # 0. A layout that moves on every draw, such as a constrained layout chasing text
    # anchored to the figure, saves a different image from the one checked here.
    fig.canvas.draw()
    stable = np.abs(_rgb(fig) - full).max() <= 0.02
    if not stable:
        findings.append(
            Finding(
                "layout_unstable",
                "warn",
                "the layout moves each time the figure is drawn, so the saved image differs "
                "from the one checked; anchor text to the plot, or to a fixed frame",
            )
        )
    texts = [t for t in rec.drawn if t.get_text().strip() and t.get_visible()]

    # Text masks (glyph pixels), used for overlap, contrast and clipping
    masks = {id(t): _mask(fig, [t]) for t in texts}

    # 1. Overlapping text
    boxes = {id(t): t.get_window_extent() for t in texts}
    overlaps = []
    for a, b in itertools.combinations(texts, 2):
        if not boxes[id(a)].overlaps(boxes[id(b)]):
            continue
        inter = binary_dilation(masks[id(a)], iterations=1) & masks[id(b)]
        n = int(inter.sum())
        if n > 3:
            overlaps.append(
                {"a": a.get_text()[:40], "b": b.get_text()[:40], "pixels": n}
            )
    if overlaps:
        findings.append(
            Finding(
                "text_overlap",
                "fail",
                f"{len(overlaps)} pairs of text overlap",
                {"pairs": overlaps[:8]},
            )
        )

    # 2. Text cut off at the figure edge (unless saved with bbox_inches='tight')
    tight = (
        save_kwargs.get("bbox_inches") == "tight"
        or matplotlib.rcParams.get("savefig.bbox") == "tight"
    )
    cut = [
        t.get_text()[:40]
        for t in texts
        if (bb := boxes[id(t)]).x0 < -1 or bb.y0 < -1 or bb.x1 > W + 1 or bb.y1 > H + 1
    ]
    if cut and not tight:
        findings.append(
            Finding(
                "text_clipped",
                "fail",
                "text runs past the figure edge and is cut off",
                {"texts": cut[:8]},
            )
        )

    # 3. Small text at the size the chart will be shown
    fw = fig.get_figwidth()
    sizes = sorted({round(t.get_fontsize(), 1) for t in texts})
    if sizes:
        smallest = sizes[0]
        doc_pt, slide_pt = smallest * DOC_WIDTH_IN / fw, smallest * SLIDE_WIDTH_IN / fw
        ev = {
            "smallest_pt": smallest,
            "fig_width_in": round(fw, 2),
            "doc_pt": round(doc_pt, 1),
            "slide_pt": round(slide_pt, 1),
            "all_sizes_pt": sizes,
        }
        if MEDIUM == "doc" and doc_pt < MIN_PT_DOC:
            findings.append(
                Finding(
                    "small_text",
                    "fail",
                    f"smallest text is {doc_pt:.1f} pt when the figure fills a 6.5 in column",
                    ev,
                )
            )
        elif MEDIUM == "slide" and slide_pt < MIN_PT_SLIDE:
            findings.append(
                Finding(
                    "small_text",
                    "fail",
                    f"smallest text is {slide_pt:.1f} pt on a slide (10 in wide)",
                    ev,
                )
            )
        else:
            findings.append(Finding("small_text", "info", "text sizes", ev))

    # 4. Rotated tick labels
    rotated = [
        t
        for t in texts
        if abs(((t.get_rotation() + 90) % 180) - 90) not in (0, 90)
        or (t.get_rotation() % 180 == 90 and t in _ticklabels(fig, "x"))
    ]
    if rotated:
        findings.append(
            Finding(
                "rotated_labels",
                "warn",
                f"{len(rotated)} rotated labels; horizontal bars or fewer ticks read better",
                {"examples": [t.get_text()[:30] for t in rotated[:4]]},
            )
        )

    # 5. Text contrast against what is actually behind it
    low = []
    all_text = np.zeros_like(next(iter(masks.values()))) if masks else None
    for m in masks.values():
        all_text |= m
    for t in texts:
        m = masks[id(t)]
        if m.sum() < 4:
            continue
        ring = binary_dilation(m, iterations=4) & ~binary_dilation(
            all_text, iterations=1
        )
        if ring.sum() < 4:
            continue
        bg = np.median(full[ring], axis=0)
        c = wcag(to_rgba(t.get_color()), bg)
        if c < MIN_TEXT_CONTRAST:
            low.append(
                {
                    "text": t.get_text()[:30],
                    "color": to_hex(t.get_color()),
                    "background": to_hex(bg),
                    "ratio": round(c, 2),
                }
            )
    if low:
        sev = "fail" if any(x["ratio"] < 3 for x in low) else "warn"
        findings.append(
            Finding(
                "text_contrast",
                sev,
                f"{len(low)} text items below {MIN_TEXT_CONTRAST}:1 contrast",
                {"items": low[:8]},
            )
        )

    scale_axes = [ax for ax in fig.axes if _is_colorbar(ax) or _is_scale_strip(ax)]
    axes = [ax for ax in fig.axes if ax not in scale_axes]

    # 5b. Text drawn across a line: data and reference lines, interval whiskers and other
    # line collections (gridlines excluded). Only line pixels that show in the render count,
    # found by re-rendering without the lines, so a label on an opaque "knockout" box, or
    # one sitting on a bar drawn over the line, passes.
    strokes: list[Line2D | LineCollection] = [
        l
        for ax in axes
        for l in ax.get_lines()
        if l.get_visible() and l.get_linestyle() not in ("None", "")
    ]
    strokes += [
        c
        for ax in axes
        for c in ax.collections
        if isinstance(c, LineCollection) and c.get_visible()
    ]
    crossed = []
    if (
        strokes and stable
    ):  # the before-and-after comparison needs a layout that holds still
        for s in strokes:
            s.set_visible(False)
        fig.canvas.draw()
        no_lines = _rgb(fig)
        for s in strokes:
            s.set_visible(True)
        fig.canvas.draw()
        line_shows = np.abs(full - no_lines).max(axis=-1) > 0.02
        for t in texts:
            k = int((binary_dilation(masks[id(t)], iterations=1) & line_shows).sum())
            if k > 6:
                crossed.append({"text": t.get_text()[:30], "pixels": k})
    if crossed:
        findings.append(
            Finding(
                "text_on_line",
                "warn",
                f"{len(crossed)} text items are drawn across a line",
                {"items": crossed[:8]},
            )
        )

    # 5c. Known ordinal labels (weekdays, months) out of calendar order
    cal = (WEEKDAYS, MONTHS)
    for ax in axes:
        for which, labs in (("x", ax.get_xticklabels()), ("y", ax.get_yticklabels())):
            keys = [
                t.get_text().strip().lower()[:3] for t in labs if t.get_text().strip()
            ]
            for seq in cal:
                idx = [seq.index(k) for k in keys if k in seq]
                if len(idx) >= 3 and len(idx) == len(keys):
                    steps = [(b - a) % len(seq) for a, b in itertools.pairwise(idx)]
                    # calendar order in either direction, at any regular step (monthly, quarterly, Jan/Jul)
                    if len(set(steps)) != 1:
                        findings.append(
                            Finding(
                                "ordinal_order",
                                "fail",
                                f"{which}-axis {'weekdays' if len(seq) == 7 else 'months'} are out of calendar order",
                                {"labels": keys},
                            )
                        )

    # 5d. Numeric tick labels rounded so they misstate where their ticks sit: evenly spaced
    # ticks labelled 0%, 2%, 5%, 8% (a 2.5 step shown without decimals). Rounding moves a
    # label by at most half a unit of its shown precision, so the label steps differ by at
    # most two units; wider spreads are deliberate scales (1, 10, 100 on a log10 axis).
    for ax in axes:
        for which, axis in (("x", ax.xaxis), ("y", ax.yaxis)):
            if axis.get_scale() != "linear" or not isinstance(
                axis.get_major_formatter(), VALUE_FORMATTERS
            ):
                continue
            lo, hi = sorted(axis.get_view_interval())
            pad = 1e-9 * max(abs(lo), abs(hi), 1.0)
            all_locs = axis.get_majorticklocs()
            shown = [
                # matplotlib draws negatives with a Unicode minus
                (
                    float(loc),
                    re.sub(r"[$€£\s]", "", label.get_text()).replace("\u2212", "-"),
                )
                for loc, label in zip(
                    all_locs,
                    [t.label1 for t in axis.get_major_ticks(len(all_locs))],
                    strict=True,
                )
                if lo - pad <= loc <= hi + pad
                and label.get_visible()
                and label.get_text().strip()
            ]
            nums = [m for _, text in shown if (m := TICK_NUMBER.fullmatch(text))]
            if len(shown) < 3 or len(nums) < len(shown):
                continue  # too few ticks, or not every label is a plain number
            locs = np.array([loc for loc, _ in shown])
            units = [TICK_UNIT.get(m.group(2), 1.0) for m in nums]
            vals = np.array(
                [
                    float(m.group(1).replace(",", "")) * u
                    for m, u in zip(nums, units, strict=True)
                ]
            )
            # one unit in the last shown digit, the most a rounded label can be off by twice
            prec = max(
                10.0 ** -len(m.group(1).partition(".")[2]) * u
                for m, u in zip(nums, units, strict=True)
            )
            if np.all(vals >= 0) and np.any(locs < 0):
                vals = np.where(
                    locs < 0, -vals, vals
                )  # diverging axis labelled by size
            loc_steps = np.diff(locs)
            spread = float(np.ptp(np.diff(vals)))
            tol = 1e-9 * max(float(np.abs(vals).max()), 1.0)
            even_locs = np.allclose(loc_steps, loc_steps[0], rtol=1e-6)
            if even_locs and tol < spread <= 2 * prec + tol:
                findings.append(
                    Finding(
                        "tick_rounding",
                        "fail",
                        f"{which}-axis tick labels are rounded unevenly, so some misstate where their tick sits",
                        {
                            "labels": [text for _, text in shown],
                            "positions": locs.tolist(),
                        },
                    )
                )

    # 6. Dual axes
    for a, b in itertools.combinations(axes, 2):
        same_place = np.allclose(
            a.get_position().bounds, b.get_position().bounds, atol=1e-3
        )
        if same_place and (
            a.get_shared_x_axes().joined(a, b) or a.get_shared_y_axes().joined(a, b)
        ):
            findings.append(
                Finding(
                    "dual_axis",
                    "fail",
                    "two value scales share one plot area (twin axes)",
                    {"ylabels": [a.get_ylabel(), b.get_ylabel()]},
                )
            )

    series_colours: list[tuple] = []
    for ax in axes:
        if ax.name == "3d":
            findings.append(Finding("three_d", "fail", "3-D axes"))
        # 7. Bars: zero baseline, log scale, sort order
        for cont in [c for c in ax.containers if isinstance(c, BarContainer)]:
            vals = np.asarray(
                getattr(cont, "datavalues", [p.get_height() for p in cont.patches]),
                dtype=float,
            )
            horiz = getattr(cont, "orientation", None) == "horizontal"
            lo = min(ax.get_xlim() if horiz else ax.get_ylim())
            scale = ax.get_xscale() if horiz else ax.get_yscale()
            bases = np.array([p.get_x() if horiz else p.get_y() for p in cont.patches])
            stacked = np.any(np.abs(bases) > 1e-9) and not np.allclose(bases, bases[0])
            if scale == "log":
                findings.append(
                    Finding(
                        "bar_log_scale",
                        "warn",
                        "bars on a log scale: bar length has no meaning",
                    )
                )
            elif not stacked and np.all(vals[np.isfinite(vals)] >= 0) and lo > 1e-9:
                findings.append(
                    Finding(
                        "bar_baseline",
                        "fail",
                        f"bars start at {lo:g}, not zero, so lengths exaggerate differences",
                        {"axis_min": lo},
                    )
                )
            if len(vals) > 5 and not stacked and len(ax.containers) == 1:
                order = np.argsort(
                    [p.get_y() if horiz else p.get_x() for p in cont.patches]
                )
            else:
                order = None
            if order is not None:
                v = vals[order]
                if not (np.all(np.diff(v) >= 0) or np.all(np.diff(v) <= 0)):
                    findings.append(
                        Finding(
                            "bar_order",
                            "warn",
                            "bars are not sorted by value (fine only if the categories have a natural order)",
                            {"n_bars": len(v)},
                        )
                    )
            for p in cont.patches:
                series_colours.append(to_rgba(p.get_facecolor()))
        # 8. Colour maps
        for art in [
            c
            for c in ax.get_children()
            if isinstance(c, (AxesImage, QuadMesh))
            or (isinstance(c, Collection) and c.get_array() is not None)
        ]:
            arr = art.get_array()
            if arr is None:
                continue
            data = np.asarray(arr, dtype=float)
            data = data[np.isfinite(data)]
            if data.size == 0:
                continue
            prof = cmap_profile(art.get_cmap())
            vmin, vmax = art.norm.vmin, art.norm.vmax
            ev = {
                "cmap": art.get_cmap().name,
                **prof,
                "vmin": vmin,
                "vmax": vmax,
                "data_min": float(data.min()),
                "data_max": float(data.max()),
            }
            if prof["kind"].startswith("non-monotonic"):
                findings.append(
                    Finding(
                        "colormap_rainbow",
                        "fail",
                        "colour map's lightness goes up and down, so it invents bands and fails for colour-blind readers",
                        ev,
                    )
                )
            elif prof["kind"] == "diverging":
                two_signed = data.min() < 0 < data.max()
                norm = art.norm
                if isinstance(norm, Normalize) and norm.scaled():
                    # Map positions back to data values through the norm, so a TwoSlopeNorm
                    # or CenteredNorm around zero counts as centred.
                    at = [0.0, prof["extreme_at"], 1.0]
                    lo, mid_value, hi = np.asarray(norm.inverse(at), dtype=float)
                    if two_signed and abs(mid_value) > 0.05 * (hi - lo):
                        findings.append(
                            Finding(
                                "colormap_not_centred",
                                "fail",
                                f"diverging map's neutral colour sits at {mid_value:.2f}, not zero",
                                ev,
                            )
                        )
                if not two_signed:
                    findings.append(
                        Finding(
                            "colormap_diverging_one_sign",
                            "warn",
                            "diverging map on data with one sign; a sequential map fits",
                            ev,
                        )
                    )
            elif prof["kind"] == "sequential" and data.min() < 0 < data.max():
                findings.append(
                    Finding(
                        "colormap_sequential_two_sign",
                        "warn",
                        "sequential map on data with both signs; zero has no neutral colour",
                        ev,
                    )
                )
            if not scale_axes:
                findings.append(
                    Finding(
                        "colormap_no_scale",
                        "warn",
                        "colour encodes values but there is no colour scale",
                        ev,
                    )
                )
        # 9. Lines: legend vs direct labels, legend order
        err = set()
        for c in ax.containers:
            if isinstance(c, ErrorbarContainer):
                data_line, caps, bars = c.lines
                err |= {
                    id(a)
                    for a in ([data_line] if data_line is not None else [])
                    + list(caps)
                    + list(bars)
                }
        lines = [
            l
            for l in ax.get_lines()
            if id(l) not in err
            and len(np.atleast_1d(l.get_xdata())) > 2
            and not str(l.get_label()).startswith("_")
        ]
        for l in ax.get_lines():
            if id(l) not in err and len(np.atleast_1d(l.get_xdata())) > 2:
                series_colours.append(to_rgba(l.get_color()))
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            labels = [t.get_text() for t in leg.get_texts()]
            if lines and len(labels) <= 6:
                findings.append(
                    Finding(
                        "legend_for_few_lines",
                        "info",
                        f"legend for {len(labels)} lines; direct labels at line ends read faster",
                        {"labels": labels},
                    )
                )
            if len(lines) >= 2:
                ends = {}
                for l in lines:
                    y = np.asarray(l.get_ydata(), dtype=float)
                    y = y[np.isfinite(y)]
                    if y.size:
                        ends[l.get_label()] = y[-1]
                in_legend = [lab for lab in labels if lab in ends]
                by_end = sorted(in_legend, key=lambda k: -ends[k])
                if len(in_legend) >= 3 and in_legend != by_end:
                    findings.append(
                        Finding(
                            "legend_order",
                            "warn",
                            "legend order differs from the order of the lines at the right edge",
                            {"legend": in_legend, "lines_top_to_bottom": by_end},
                        )
                    )
            # legend covering data
            lb = leg.get_window_extent()
            data_mask = _mask(fig, _data_artists(ax))
            x0, x1 = max(int(lb.x0), 0), min(int(lb.x1), W)
            y0, y1 = max(int(H - lb.y1), 0), min(int(H - lb.y0), H)
            if x1 > x0 and y1 > y0:
                frac = float(data_mask[y0:y1, x0:x1].mean())
                if frac > 0.02:
                    findings.append(
                        Finding(
                            "legend_covers_data",
                            "warn",
                            f"legend box sits on top of data ({frac:.0%} of its area)",
                            {"fraction": round(frac, 3)},
                        )
                    )
        # 10. Scatter overplotting
        for col in [c for c in ax.collections if isinstance(c, PathCollection)]:
            n = len(np.asarray(col.get_offsets()))
            fc = np.asarray(col.get_facecolor())
            alpha = col.get_alpha()
            if alpha is None:
                alpha = float(np.median(fc[:, 3])) if len(fc) else 1.0
            if n > 300 and alpha > 0.8:
                findings.append(
                    Finding(
                        "overplotting",
                        "warn",
                        f"{n} opaque points; use transparency, smaller marks or binning",
                        {"n": n, "alpha": alpha},
                    )
                )
            if col.get_array() is None and len(fc):
                series_colours += [tuple(c) for c in np.unique(np.round(fc, 3), axis=0)]
        # 11. Pies and offset text
        wedges = [p for p in ax.patches if isinstance(p, Wedge)]
        if len(wedges) > 5:
            findings.append(
                Finding(
                    "pie_slices",
                    "warn",
                    f"pie with {len(wedges)} slices; bars compare parts more exactly",
                )
            )
        for axis in (ax.xaxis, ax.yaxis):
            off = axis.get_offset_text()
            if off.get_visible() and off.get_text().strip():
                findings.append(
                    Finding(
                        "offset_text",
                        "warn",
                        f"axis uses an offset or scientific multiplier '{off.get_text()}' that readers miss",
                    )
                )

    # 12. Series colours that collapse for colour-blind readers
    chromatic = []
    for c in series_colours:
        if c[3] < 0.2 or chroma(c) < 0.04:
            continue
        hx = to_hex(c)
        if hx not in [to_hex(x) for x in chromatic]:
            chromatic.append(c)
    if len(chromatic) > MAX_SERIES_COLOURS:
        findings.append(
            Finding(
                "too_many_colours", "warn", f"{len(chromatic)} distinct series colours"
            )
        )
    worst = None
    for a, b in itertools.combinations(chromatic, 2):
        d = cvd_de(a, b)
        if worst is None or d < worst[0]:
            worst = (d, to_hex(a), to_hex(b))
    if worst and worst[0] < MIN_CVD_DE:
        findings.append(
            Finding(
                "cvd_collapse",
                "warn",
                f"two series colours differ by only {worst[0]:.1f} for colour-blind readers",
                {"pair": worst[1:]},
            )
        )

    # 12b. A source note: a missing source or period was the most common gap in tested
    # agent charts. Only the label form counts, so a note such as "Data check: ..." does not.
    if not any(SOURCE_NOTE.search(t.get_text()) for t in texts):
        findings.append(
            Finding(
                "no_source",
                "warn",
                "no source note (text with 'Source:' or 'Data:')",
            )
        )

    # 13. What a reader sees first (for the fresh-reader step, not judged here)
    titles = [t.get_text() for t in texts if t in _titles(fig)]
    findings.append(
        Finding(
            "titles",
            "info",
            "title and axis text",
            {
                "titles": titles,
                "xlabels": [a.get_xlabel() for a in axes],
                "ylabels": [a.get_ylabel() for a in axes],
            },
        )
    )

    w_px, h_px = fig.canvas.get_width_height()
    return {
        "size_px": [w_px, h_px],
        "dpi": fig.dpi,
        "findings": [asdict(f) for f in findings],
    }


def _ticklabels(fig, which):
    out = []
    for ax in fig.axes:
        out += ax.get_xticklabels() if which == "x" else ax.get_yticklabels()
    return out


def _titles(fig):
    out = []
    if getattr(fig, "_suptitle", None) is not None:
        out.append(fig._suptitle)
    for ax in fig.axes:
        out += [ax.title, ax._left_title, ax._right_title]
    return out


# --- runner ------------------------------------------------------------------


def run(script: Path, cwd: Path) -> list[dict]:
    reports: list[dict] = []
    orig_savefig = Figure.savefig

    def savefig(self, fname, *args, **kwargs):
        try:
            rep = check_figure(self, kwargs)
        except Exception as e:  # noqa: BLE001 -- a lint crash must not hide the chart
            rep = {"error": repr(e), "findings": []}
        rep["file"] = str(fname)
        reports.append(rep)
        return orig_savefig(self, fname, *args, **kwargs)

    # Patch savefig to inspect each figure as it is saved, and show so the script never blocks.
    Figure.savefig = savefig  # ty: ignore[invalid-assignment]
    plt.show = lambda *a, **k: None  # ty: ignore[invalid-assignment]
    old = Path.cwd()
    os.chdir(cwd)
    sys.argv = [str(script)]
    # As `python CHART.py` would, so the script can import helper modules beside it.
    sys.path.insert(0, str(script.parent))
    try:
        runpy.run_path(str(script), run_name="__main__")
    finally:
        os.chdir(old)
        Figure.savefig = orig_savefig
        plt.close("all")
    return reports


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("script", type=Path)
    ap.add_argument("--cwd", type=Path, default=None)
    ap.add_argument("--json", type=Path, default=None)
    ap.add_argument("--medium", choices=["doc", "slide"], default="doc")
    args = ap.parse_args()
    script = args.script.resolve()
    global MEDIUM
    MEDIUM = args.medium
    reports = run(script, (args.cwd or script.parent).resolve())
    out = {"script": str(script), "figures": reports}
    if args.json:
        args.json.write_text(json.dumps(out, indent=1, default=str))
    for rep in reports:
        print(f"== {rep.get('file')} {rep.get('size_px')}")
        if "error" in rep:
            print("  lint error:", rep["error"])
        for f in rep["findings"]:
            if f["severity"] != "info" or f["check"] in ("small_text",):
                print(f"  [{f['severity']}] {f['check']}: {f['message']}")
    if not reports:
        print("no figure was saved: the checks run when the script calls savefig")
    sev = Counter(f["severity"] for rep in reports for f in rep["findings"])
    errors = sum("error" in rep for rep in reports)
    print(
        f"{len(reports)} figures: {sev['fail']} fail, {sev['warn']} warn, {errors} not checked"
    )
    sys.exit(1 if sev["fail"] or errors or not reports else 0)


if __name__ == "__main__":
    main()
